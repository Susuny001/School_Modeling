"""Reuse the repeated gzip/Base64 embedding step with file-path arguments."""
from pathlib import Path
import argparse,base64,gzip,re

def embed_model(template,glb,output):
 text=Path(template).read_text(encoding='utf-8')
 if re.search(r'(?m)^(?:<{7}(?: .*)?|={7}|>{7}(?: .*)?)\r?$',text):
  raise ValueError('Template contains unresolved Git merge conflict markers')
 if sum(1 for _ in re.finditer(r"const GLB_GZIP_B64='[^']*';",text))!=1:
  raise ValueError('Template must contain exactly one embedded model declaration')
 raw=Path(glb).read_bytes();compressed=gzip.compress(raw,compresslevel=9,mtime=0)
 assert gzip.decompress(compressed)==raw
 text,n=re.subn(r"const GLB_GZIP_B64='[^']*';",lambda _:"const GLB_GZIP_B64='"+base64.b64encode(compressed).decode()+"';",text,count=1)
 if n!=1:raise ValueError('Template model placeholder missing')
 target=Path(output)
 if target.resolve()in[Path(template).resolve(),Path(glb).resolve()]or target.exists():raise ValueError('Choose a new output file')
 target.parent.mkdir(parents=True,exist_ok=True);target.write_text(text,encoding='utf-8')

def embed_deployment(deployment, output, exterior=None):
 """Inline deployment data without adding preview links to the user interface."""
 root=Path(deployment).resolve()
 source=root/'index.html'
 model=root/'assets'/'campus-model.bin'
 target=Path(output)
 if target.exists() or target.resolve() in (source,model):
  raise ValueError('Choose a new output file')
 text=source.read_text(encoding='utf-8')
 if re.search(r'(?m)^(?:<{7}(?: .*)?|={7}|>{7}(?: .*)?)\r?$',text):
  raise ValueError('Deployment HTML contains unresolved Git merge conflict markers')
 token="""(await (async () => {
    const response = await fetch('./assets/campus-model.bin');
    if (!response.ok) throw new Error('assets/campus-model.bin (HTTP ' + response.status + ')');
    return response.body;
  })())"""
 if text.count(token)!=1:
  raise ValueError('Deployment loader layout changed; refusing to edit unrelated script')
 packed=model.read_bytes()
 with gzip.open(model,'rb') as chk:
  if chk.read(4)!=b'glTF':
   raise ValueError('Deployment asset is not a gzip-packed GLB')
 payload=base64.b64encode(packed).decode('ascii')
 stream="(()=>{const s=atob('"+payload+"'),v=new Uint8Array(s.length);for(let i=0;i<s.length;i++)v[i]=s.charCodeAt(i);return new Blob([v]).stream()})()"
 text=text.replace(token,stream,1)
 # Archive commands may still pass exterior, but keep comparisons outside the viewer.
 snapshot_link = r'<a\b(?=[^>]*(?:\bdata-exterior-snapshot="[^"]*"|\bhref="\./exterior/"))[^>]*>[^<]*</a>'
 text=re.sub(snapshot_link,'',text)
 target.parent.mkdir(parents=True,exist_ok=True)
 with target.open('x',encoding='utf-8') as out:
  out.write(text)

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('input',help='GLB, or htdocs folder with --from-deployment')
 p.add_argument('output');p.add_argument('--from-deployment',action='store_true')
 p.add_argument('--exterior',help=argparse.SUPPRESS)  # legacy command-line compatibility
 a=p.parse_args()
 if a.from_deployment:
  embed_deployment(a.input,a.output,a.exterior)
 else:
  if a.exterior:p.error('--exterior is only used with --from-deployment')
  embed_model(Path(__file__).with_name('campus.template.html'),a.input,a.output)
