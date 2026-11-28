$ErrorActionPreference = 'Stop'

try {
    $inputPath = Join-Path $PSScriptRoot 'index.html'
    if (-not [IO.File]::Exists($inputPath)) {
        throw 'Put index.html in the same folder as convert.bat.'
    }

    $html = [IO.File]::ReadAllText($inputPath)
    $payloadPattern = '(?m)^\s*const[ \t]+GLB_GZIP_B64[ \t]*=[ \t]*([''"])(?<base64>[A-Za-z0-9+/=\r\n]+)\1[ \t]*;[ \t]*\r?\n'
    $payload = [regex]::Matches($html, $payloadPattern)
    if ($payload.Count -ne 1) {
        throw 'Expected one inline GLB_GZIP_B64 payload. Use the original campus HTML.'
    }
    $model = [Convert]::FromBase64String($payload[0].Groups['base64'].Value)
    if ($model.Length -lt 18 -or $model[0] -ne 31 -or $model[1] -ne 139 -or $model[2] -ne 8) {
        throw 'The embedded model is not a gzip file.'
    }
    $html = $html.Remove($payload[0].Index, $payload[0].Length)

    $sourcePattern = 'new\s+Blob\s*\(\s*\[\s*decodeB64\s*\(\s*GLB_GZIP_B64\s*\)\s*\]\s*\)\s*\.\s*stream\s*\(\s*\)'
    $source = [regex]::Matches($html, $sourcePattern)
    if ($source.Count -ne 1) {
        throw 'The model-loading code has changed. Expected new Blob([decodeB64(GLB_GZIP_B64)]).stream().'
    }

    $partLimit = 9500000
    $partCount = [int][Math]::Ceiling($model.Length / $partLimit)
    if ($partCount -eq 1) {
        $modelNames = @('campus-model.bin')
        $loader = @'
await (async () => {
    const response = await fetch('./assets/campus-model.bin');
    if (!response.ok) throw new Error('assets/campus-model.bin (HTTP ' + response.status + ')');
    return response.body;
  })()
'@
    } else {
        $modelNames = @(for ($part = 1; $part -le $partCount; $part++) {
            'campus-model-{0:D3}.bin' -f $part
        })
        $quotedNames = ($modelNames | ForEach-Object { "'" + $_ + "'" }) -join ', '
        $loader = @'
await (async () => {
    const parts = [];
    for (const name of [MODEL_NAMES]) {
      const path = './assets/' + name;
      const response = await fetch(path);
      if (!response.ok) throw new Error(path + ' (HTTP ' + response.status + ')');
      parts.push(await response.arrayBuffer());
    }
    return new Blob(parts).stream();
  })()
'@
        $loader = $loader.Replace('MODEL_NAMES', $quotedNames)
    }

    $html = $html.Remove($source[0].Index, $source[0].Length).Insert($source[0].Index, '(' + $loader + ')')
    $html = [regex]::Replace($html, '(?m)^function decodeB64\([^\r\n]+\r?\n', '')
    if ($html.Contains('GLB_GZIP_B64')) {
        throw 'The page has additional references to GLB_GZIP_B64.'
    }
    $utf8 = New-Object System.Text.UTF8Encoding
    if ($utf8.GetByteCount($html) -ge 1000000) {
        throw 'The output HTML exceeds the VPanel 1 MB limit after extracting the model.'
    }

    $outputPath = Join-Path $PSScriptRoot 'output'
    $assetsPath = Join-Path $outputPath 'assets'
    [IO.Directory]::CreateDirectory($assetsPath) | Out-Null
    for ($index = 0; $index -lt $modelNames.Count; $index++) {
        $offset = $index * $partLimit
        $length = [Math]::Min($partLimit, $model.Length - $offset)
        $partPath = Join-Path $assetsPath ($modelNames[$index])
        $stream = [IO.File]::Create($partPath)
        try {
            $stream.Write($model, $offset, $length)
        } finally {
            $stream.Dispose()
        }
    }
    [IO.File]::WriteAllText((Join-Path $outputPath 'index_fixed.html'), $html, $utf8)
    foreach ($path in [IO.Directory]::GetFiles($assetsPath, 'campus-model*.bin')) {
        $name = [IO.Path]::GetFileName($path)
        if ($name -match '^campus-model(?:-[0-9]{3,})?\.bin$' -and $name -notin $modelNames) {
            [IO.File]::Delete($path)
        }
    }

    Write-Host ('Created: ' + (Join-Path $outputPath 'index_fixed.html'))
    Write-Host ('Model files: ' + ($modelNames -join ', '))
    exit 0
} catch {
    [Console]::Error.WriteLine('Conversion failed: ' + $_.Exception.Message)
    exit 1
}
