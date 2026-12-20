"""Assign the signed existing pale stone facets a shared, straight slab finish."""
from pathlib import Path
import hashlib
import json
import re
import struct
import bpy

ASSET = "广场外浅石坪直向拼缝_原位.blend"
GROUP = "广场外浅石坪 · 直向石板与旧底色"
STATE = "v261_plaza_outer_straight_pavers"
SPECS = {'GroundSurface_000005__b3899fdb': {'mesh': '16ff18b10a886e11b8571bc0af0467de23c0cced83a4af39ac1ca05ea0f22b41', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12'], 'indices': '5a314d59dfe9ba42c2a25b887a6d358f9384ba85dba0adce90520c4ccc0b8d74', 'ranges': {'0:0': [[4, 2], [12, 2], [20, 2], [28, 2], [36, 2], [44, 2], [52, 2], [60, 2], [68, 2], [76, 2], [84, 2], [92, 2], [100, 2], [108, 2], [116, 2], [124, 2], [132, 2], [140, 2], [148, 2], [156, 2], [164, 2], [172, 2], [180, 2], [188, 2], [196, 2], [204, 2], [212, 2], [220, 2], [228, 2], [236, 2], [244, 2], [252, 2], [260, 2], [268, 2], [276, 2], [284, 2], [292, 2], [300, 2], [725, 1], [732, 2], [740, 2], [748, 2], [756, 2], [764, 2], [772, 2], [780, 2], [788, 2], [796, 2], [804, 2], [812, 2], [820, 2], [828, 2], [836, 2], [844, 2], [852, 2], [860, 2], [868, 2], [876, 2], [884, 2], [892, 2], [900, 2], [908, 2], [916, 2], [924, 2], [932, 2], [940, 2], [948, 2], [956, 2], [964, 2], [972, 2], [980, 2], [988, 2], [996, 2], [1004, 2], [1012, 2], [1020, 2]]}}, 'GroundSurface_000006__9f638e5e': {'mesh': 'f2c97839a352d0481bf2656b021372030f109905055c61c523ab7767be19ffa3', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'dcd9fd94ac3d176b261c021753ce9b6fdd02d288ecdd00f551e8da679f41ce4a'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'GroundSurface_000007__3b81b219': {'mesh': 'cf1dd1f6c39aff78bcad1b405404742b8ba0e9e19fbfc683a75d148fae9fc91f', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '9959af296ae92ff15cfba4da9b0eb0be602b20e9c4ae32d84b312aaec7245a6d'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'GroundSurface_000008__566a3342': {'mesh': 'a72a8a9694c3f4ed785f4065a9e8635425d4746d6d3b30763c469d177c2dfe62', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'dcd9fd94ac3d176b261c021753ce9b6fdd02d288ecdd00f551e8da679f41ce4a'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'GroundSurface_000009__bd32f823': {'mesh': '418c0cbf456a3bf0c37a96b086ff6d0bbec8bf089006067fb78c0f6096c933ff', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '9959af296ae92ff15cfba4da9b0eb0be602b20e9c4ae32d84b312aaec7245a6d'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'GroundSurface_000010__e67e26a6': {'mesh': '423b098f80a418182fdd55cb4798a4aa6b1fe17ff5f8a458658f02e77790844d', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'dcd9fd94ac3d176b261c021753ce9b6fdd02d288ecdd00f551e8da679f41ce4a'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'GroundSurface_000011__0a55e331': {'mesh': 'f689e69eb36aac24bc793799f40ca525dfec4f248087d04bdb683d87ad28a4df', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[0, 60]]}}, 'GroundSurface_000012__712952d6': {'mesh': '9bc6192c26e6d71df5022ce14705fe4ebd98df37dd4adb740463e7e1537823c4', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[0, 60]]}}, 'GroundSurface_000013__a786b4f7': {'mesh': '4c2c2b74a2c8e9dbe3c18be5c219fafebec1f86fe6f37085f58eced15b07b2d0', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[0, 60]]}}, 'GroundSurface_000014__5780a975': {'mesh': 'e686103bc021865daf30f9bf27012a5a9d9095a25e42119c7f3dad8103c83613', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[0, 60]]}}, 'GroundSurface_000029__880284cc': {'mesh': 'dd985f09264fb00304562f3300def1ddde994fc30b9d5ca4f6b0bb3016aa15bf', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[0, 60]]}}, 'GroundSurface_000030__52a419fe': {'mesh': '554f79dcafddc3e4b595e4d6af67c63e7c1190d7dba1305da315d0fee17b6e54', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[0, 60]]}}, 'GroundSurface_000031__6df008e8': {'mesh': '12b1ae9261f91e91c3de35052eaca90ae747a3d014527d973af76b5be51dfdef', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[0, 60]]}}, 'GroundSurface_000032__33f167bd': {'mesh': '28b8f37d0a1552325bde4238bfdf5ea5212fb3bed98ab1217d432349cd321c2f', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[0, 60]]}}, 'GroundSurface_000033__af551c3d': {'mesh': 'c774be3875388cb56dd82e30396cf679896a7fd3729fa707177adc777c4bc6e7', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '9959af296ae92ff15cfba4da9b0eb0be602b20e9c4ae32d84b312aaec7245a6d'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'GroundSurface_000034__4b141cbf': {'mesh': '1d347ddbc0b3e504a152ba7bf53d51a3a74c25667939ee37fedc985b7f38dda9', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'dcd9fd94ac3d176b261c021753ce9b6fdd02d288ecdd00f551e8da679f41ce4a'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'GroundSurface_000035__2765f229': {'mesh': '974fd9ce9105f9070f09aca442c6113c3791d96b5db2bf43cb263b5bb7f99e12', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '9959af296ae92ff15cfba4da9b0eb0be602b20e9c4ae32d84b312aaec7245a6d'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'GroundSurface_000036__dbb6a21c': {'mesh': 'bbd321a55c09ba33bed36fecc6c3176c6407f3e52bfb39d9aa7829f45cf90498', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'dcd9fd94ac3d176b261c021753ce9b6fdd02d288ecdd00f551e8da679f41ce4a'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'GroundSurface_000037__998aa2ba': {'mesh': '62a04384572b68949cef538652125c4e5c3e6256e4697a5d36001490a1d387bc', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '9959af296ae92ff15cfba4da9b0eb0be602b20e9c4ae32d84b312aaec7245a6d'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'GroundSurface_000079__d1738923': {'mesh': '98a589fd600a93bcfa62638c170163f5dba8fe65be4be5b869e02127a873539e', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000080__6fc2ae32': {'mesh': '5ac71e8a1c78422c99659bd0346797dc0ec91b38048ec4125e955240c9d69ef6', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000081__533d7abb': {'mesh': 'c5b427dfc8298acaafee13a161a10398f06c8a7745be38db94cffbf989bfaabf', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000082__89d83228': {'mesh': '34eb9e4733c9c8a1d27f50aa36ee288220f8d928be3bb706be59962ad5c22476', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000083__0243e258': {'mesh': '050f0720631566fb6337fbaf4523b40ef3dc39cc64a7d898a443d68585c0e33a', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000084__f5363cfb': {'mesh': '803da053f8c0c0080dae59685f0e04b0ee7bb189cd33c056b2c3b5b13e7a5713', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000085__c9125962': {'mesh': 'd28e6a115d8ee9b5d9fd8aa74fdcc44d720666b85b69f7344f32bf4ec77bfe6c', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000086__6384bfd0': {'mesh': '075928948fdbf0ac0b4e06337e1d817a5103db7e2e2cfd55bfa064e518b8d8ee', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000087__4e1a309b': {'mesh': 'f3e61e364cd32ac748744aada696aebda60662a3e15d0bf54236b4966d5adb84', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000088__e0e26f64': {'mesh': 'ff892635261c8ffe2dd8ce3179f1f5b140563da907e4141d3ee4548e07bad79f', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000089__83625887': {'mesh': 'bd3d51b1f53d0aa2f5a1fa4eba718a7e6c1e1ae41225b5e2774a42acd7c05d75', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000090__2999ec78': {'mesh': 'ec59900234b87937ecff239f47902637ba049e25b9fbe52b2ca87a0edcb2ba32', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000091__bb5ee569': {'mesh': '7cd55059e9906af983d5d2afdcdea88ff23b82b10cb702fff464ab2c401d6aab', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000092__b719752a': {'mesh': '9cd1c05a46e866f84fa8f985e3a97000d066bf66dcde179debe59ee0153cbcbc', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:0': [[0, 12]]}}, 'GroundSurface_000114__d3eadc8e': {'mesh': '499e68f56cc0981684645892f198003e3ee99d304cd14fd69d8a2b63de508b78', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:0': [[0, 12]]}}, 'GroundSurface_000115__e2f6d8ad': {'mesh': '4a2688cf593f71d9b4373291b66edcac74f40ffacc15466176d17d6876cb8476', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000116__19376f4e': {'mesh': '658e55347f587426b956548de7a8b57219ff61e82656f6f3529f03da362a8bcf', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000117__67d994e2': {'mesh': 'aaeebc4ac2db0c2d22aa2492af9e1fa585a39bf6a34bb90ecb1ced25250982d9', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000118__340c91d1': {'mesh': '9728d9cae345b37e4658aebd1dafb9f5066d4bf4ae88f89d143f37b0e8efc449', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000119__c836182f': {'mesh': 'f484bf2ed4b872c0baac65b2d6b5dce06a83593cb12d1f43c75878cec895a475', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000120__50f3c741': {'mesh': '8e413866cce628388a41668c47cdcdf58aa4504a355162b0e69deeaffcca6e93', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000121__941503c4': {'mesh': '951e66f2c6989e8c6639f7694ebcdddae3513adff07083bf3a17748b8cd17cbe', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000122__88412868': {'mesh': '95bce667ea88fc207582bb84595ad96e282c15cbfe007567465eeaefe4a483a7', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000123__03ec07e3': {'mesh': '96e8c20a6f9a18ac3dc76927f07014b4877590e86a9f1fb8b936178d7fc36626', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000124__5110ce6b': {'mesh': '3b4ae60589d13532f06265da3f877e60eeb53a5615741faa695bcacdccae6796', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000125__364bc7b3': {'mesh': 'dc9427cbccb7ae5a73369e2445ebdb7f93ce4fecc93ad66a90a77441c6607173', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000126__f3801c10': {'mesh': 'f287156e5165fe3576ae41ed4f79543440384a2095a3ed7a239111509747d96c', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '901ec97c904834add800efc99ed2a576546678983d5217690d6f1a3c759ac91f', 'ranges': {'0:1': [[0, 12]]}}, 'GroundSurface_000127__82dde79a': {'mesh': '88ff7bd8fb9415c1f3e866d008909f17183c610d47fbc676ce547b0725a58a9b', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '5a314d59dfe9ba42c2a25b887a6d358f9384ba85dba0adce90520c4ccc0b8d74', 'ranges': {'0:0': [[256, 40], [728, 40]], '0:1': [[0, 256], [768, 256]]}}, 'GroundSurface_000128__83325b4f': {'mesh': '537a7caa2e6afed242484e60bca384f9696d8365556b6cf10adb2ff1a3bd44ef', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '5a314d59dfe9ba42c2a25b887a6d358f9384ba85dba0adce90520c4ccc0b8d74', 'ranges': {'0:0': [[256, 40], [728, 40]], '0:1': [[0, 256], [768, 256]]}}, 'GroundSurface_000129__029dd527': {'mesh': 'faa45096eeb207bd1de955521881d7948f0d8cd15d1367906305eb88412acd8f', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '5a314d59dfe9ba42c2a25b887a6d358f9384ba85dba0adce90520c4ccc0b8d74', 'ranges': {'0:0': [[256, 40], [728, 40]], '0:1': [[0, 256], [768, 256]]}}, 'GroundSurface_000130__52375aee': {'mesh': '56011bda781d4fc232b8bec378dae672583a3e2e0878b20fb9a705231fc9f9fa', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '5a314d59dfe9ba42c2a25b887a6d358f9384ba85dba0adce90520c4ccc0b8d74', 'ranges': {'0:0': [[256, 32], [736, 32]], '0:1': [[0, 256], [768, 256]]}}, 'Slab_000001__d787c89e': {'mesh': '069b33112d5872a2ff8cd4a7d579df7f1bfe662432ac9b353346b0711f2eb229', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'ae214a1d1c38ef7bca57808e3c295e005b59b8a2ea4ea6581430124e4b9b6247'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'Slab_000002__5eabcf15': {'mesh': '0caf50b7703bd1fcce29cf6abd3a4759a68eb0176fe1ac972d878cbb645b43e0', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'ae214a1d1c38ef7bca57808e3c295e005b59b8a2ea4ea6581430124e4b9b6247'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'Slab_000003__91101d06': {'mesh': '4689b4eb3e547b6cd594f420d839a57863674c88a08b60d51aef2ff9fc716042', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'ae214a1d1c38ef7bca57808e3c295e005b59b8a2ea4ea6581430124e4b9b6247'], 'indices': '4865c85a41255e1033a2d2ab2c2eb24429a18518f20eb3b00eb18feaa05de076', 'ranges': {'0:0': [[0, 24], [28, 32]], '1:0': [[24, 4]]}}, 'Slab_000004__08627400': {'mesh': '6fc308a92861062ce182e03f25f8036f5191eba7c449b75edc13aec11fc46456', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[0, 60]]}}, 'Slab_000005__e6f5792b': {'mesh': '6531d7e07da3a208b162c055af73886957e3688e0dacf04912e965a97545e7c6', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[1, 13], [15, 13], [32, 2], [36, 2], [40, 2], [44, 16]]}}, 'Slab_000012__5769dc8a': {'mesh': 'afcfd102dbd0e2982f067e05a1ea2bf50f4f3487ea2d03cddfa16b371eec9da6', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[1, 13], [15, 13], [32, 18], [52, 4]]}}, 'Slab_000013__df59e546': {'mesh': 'a5555a8f2f9741b8d12be02963c51fc83999b486888e08c2e7e1f43f5b5475bb', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328'], 'indices': 'cef8cb28a7164ff5ca369420d252cdec8012bf8d87cb378967a3b52f7b00f313', 'ranges': {'0:0': [[0, 60]]}}, 'Slab_000014__56520340': {'mesh': 'b94bdaa386e04f7f6ef7cf50d120fc07fcfa8a5a36d7c49b9291f29f2cf96ac9', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'ae214a1d1c38ef7bca57808e3c295e005b59b8a2ea4ea6581430124e4b9b6247'], 'indices': '5ad62ca32fb5038289a310a0ac20cb7bfbe2439ff273616495eff261ff6864c3', 'ranges': {'0:0': [[0, 15], [19, 41]], '1:0': [[15, 4]]}}, 'Slab_000015__3cd1d139': {'mesh': '71e074e3c71c0b75f41278bdcd528385073d3cdc6b661dba16b0c26f25aba934', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'ae214a1d1c38ef7bca57808e3c295e005b59b8a2ea4ea6581430124e4b9b6247'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}, 'Slab_000016__c76de20e': {'mesh': '21728734947e0e6fc9675fbaa679224a076fa7bf3e40a35e2cab6a7667796cbd', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'ae214a1d1c38ef7bca57808e3c295e005b59b8a2ea4ea6581430124e4b9b6247'], 'indices': '52e79ddb83f4e8508e78f37ea1d4e7becd421b4a4b116f25f6503e08f42dbadf', 'ranges': {'0:0': [[0, 14], [28, 32]], '1:0': [[14, 14]]}}}
NODE_SEAL = "b9057d6489cdd95d606328463812187aa4d453b204edaf5af57c60b4aad2da56"


def canonical(name):
    return re.sub(r"\.\d{3}$", "", name)


def digest(row):
    return hashlib.sha256(json.dumps(row, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def world_mesh(obj):
    mesh = obj.data
    h = hashlib.sha256()
    h.update(struct.pack("<2I", len(mesh.vertices), len(mesh.polygons)))
    for vert in mesh.vertices:
        h.update(struct.pack("<3f", *(obj.matrix_world @ vert.co)))
    for face in mesh.polygons:
        h.update(struct.pack("<" + ("I" * (len(face.vertices) + 1)), len(face.vertices), *face.vertices))
    return h.hexdigest()


def val(sock):
    if not hasattr(sock, "default_value"):
        return None
    v = sock.default_value
    if isinstance(v, (str, int)):
        return v
    if isinstance(v, float):
        return round(v, 7)
    return tuple(round(q, 7) for q in v)


def node_seal(nodes):
    return digest((
        sorted((n.name, n.bl_idname, getattr(n, "operation", ""),
                getattr(n, "blend_type", ""), getattr(n, "interpolation_type", ""),
                getattr(n, "clamp", None), getattr(n, "use_clamp", None),
                getattr(getattr(n, "node_tree", None), "name", None),
                tuple((s.identifier, val(s)) for s in n.inputs)) for n in nodes.nodes),
        sorted((k.from_node.name, k.from_socket.identifier, k.to_node.name, k.to_socket.identifier)
               for k in nodes.links),
    ))


def mat_seal(mat):
    return digest((canonical(mat.name), tuple(round(x, 7) for x in mat.diffuse_color),
                   round(mat.roughness, 7), round(mat.metallic, 7),
                   node_seal(mat.node_tree) if mat.use_nodes else None))


def indices(mesh):
    return [int(p.material_index) for p in mesh.polygons]


def by_slot(src):
    return [(int(slot.split(":")[0]), slot.endswith(":1"), [i for start,n in spans for i in range(start,start+n)])
            for slot, spans in src["ranges"].items()]


def check(scene, active):
    encoded = scene.get(STATE)
    if bool(encoded) != active:
        raise ValueError("外浅石坪已装配或状态不一致")
    gate = json.loads(encoded) if active else {}
    group = bpy.data.node_groups.get(GROUP)
    if ((group is not None) != active) or (active and node_seal(group) != NODE_SEAL):
        raise ValueError("原外浅石坪表面节点已改")
    bpy.context.view_layer.update()
    jobs = []
    for name, spec in SPECS.items():
        obj = scene.objects.get(name)
        if (not obj or obj.type != "MESH" or obj.hide_render or obj.hide_viewport or obj.data.users != 1
                or world_mesh(obj) != spec["mesh"] or any(slot.link != "DATA" for slot in obj.material_slots)):
            raise ValueError("外浅石坪源面并非指定原对象：" + name)
        data = obj.data
        parts = by_slot(spec)
        raw = len(spec["materials"])
        if (len(data.materials) != raw + (len(parts) if active else 0)
                or [mat_seal(data.materials[i]) for i in range(raw)] != spec["materials"]):
            raise ValueError("原外浅石坪材质已改：" + name)
        current = indices(data)
        for j, (old, cut, ids) in enumerate(parts):
            if active:
                mat = data.materials[raw + j]
                if mat_seal(mat) != gate[mat.name] or any(current[i] != raw + j for i in ids):
                    raise ValueError("外浅石坪导入的饰材已有修改：" + name)
            elif any(current[i] != old for i in ids):
                raise ValueError("原外浅石坪面分组已改：" + name)
            for i in ids:
                current[i] = old
        if digest(current) != spec["indices"]:
            raise ValueError("原外浅石坪余面已有修改：" + name)
        jobs.append((obj, raw, parts))
    return jobs


def create_finish(source, group, name, cut=False):
    if cut:
        mat = bpy.data.materials.new(name)
        mat.diffuse_color = (0.0, 0.0, 0.0, 0.0)
        mat.use_nodes = True
        mat.node_tree.nodes.clear()
        out = mat.node_tree.nodes.new("ShaderNodeOutputMaterial")
        node = mat.node_tree.nodes.new("ShaderNodeBsdfTransparent")
        mat.node_tree.links.new(node.outputs[0], out.inputs["Surface"])
        return mat
    mat = source.copy()
    mat.name = name
    mat.use_fake_user = False
    tree = mat.node_tree
    output = next(n for n in tree.nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output)
    link = output.inputs["Surface"].links
    if len(link) != 1 or link[0].from_node.type != "BSDF_PRINCIPLED":
        raise ValueError("此原外坪不是可核验的原石材")
    stone = link[0].from_node
    prev_c = stone.inputs["Base Color"]
    prev_n = stone.inputs["Normal"]
    patch = tree.nodes.new("ShaderNodeGroup")
    patch.name = "共同直向石板饰面"
    patch.node_tree = group
    patch.location = (stone.location.x - 285, stone.location.y + 8)
    if prev_c.links:
        tree.links.new(prev_c.links[0].from_socket, patch.inputs["Old Color"])
    else:
        patch.inputs["Old Color"].default_value = prev_c.default_value
    if prev_n.links:
        tree.links.new(prev_n.links[0].from_socket, patch.inputs["Old Normal"])
    else:
        g = tree.nodes.new("ShaderNodeNewGeometry")
        g.name = "外石坪既有法线"
        g.location = (patch.location.x - 200, patch.location.y - 165)
        tree.links.new(g.outputs["Normal"], patch.inputs["Old Normal"])
    tree.links.new(patch.outputs["Color"], prev_c)
    tree.links.new(patch.outputs["Normal"], prev_n)
    return mat


def add_v261_plaza_outer_straight_pavers(scene, asset_dir=None):
    try:
        jobs = check(scene, False)
    except Exception:
        return False
    material_clones = {}
    group = None
    patched = []
    try:
        src = Path(asset_dir or Path(__file__).resolve().parent) / ASSET
        with bpy.data.libraries.load(str(src), link=False) as (available, wanted):
            if GROUP not in available.node_groups:
                raise ValueError("没有原位石板节点")
            wanted.node_groups = [GROUP]
        group = wanted.node_groups[0]
        if not group or group.name != GROUP or node_seal(group) != NODE_SEAL:
            raise ValueError("原位石板节点与已核版本不同")
        group.use_fake_user = False
        for obj, _, parts in jobs:
            for old, cut, _ in parts:
                m = obj.data.materials[old]
                key = "hidden" if cut else mat_seal(m)
                if key not in material_clones:
                    name = "V261 · 外浅石坪 原错误凸缝停显" if cut else ("V261 · 外浅石坪 " + canonical(m.name) + " " + key[:7])
                    if name in bpy.data.materials:
                        raise ValueError("已存在同名外坪材质")
                    material_clones[key] = create_finish(m, group, name, cut)
        for obj, raw, parts in jobs:
            patched.append((obj, raw, parts))
            for j, (old, cut, ids) in enumerate(parts):
                m = material_clones["hidden" if cut else mat_seal(obj.data.materials[old])]
                obj.data.materials.append(m)
                for i in ids:
                    obj.data.polygons[i].material_index = raw + j
        scene[STATE] = json.dumps({m.name: mat_seal(m) for m in material_clones.values()}, sort_keys=True)
        check(scene, True)
        return True
    except Exception as exc:
        for obj, raw, parts in reversed(patched):
            while len(obj.data.materials) > raw:
                obj.data.materials.pop(index=len(obj.data.materials) - 1)
            for old, cut, ids in parts:
                for i in ids:
                    obj.data.polygons[i].material_index = old
        if STATE in scene:
            del scene[STATE]
        for m in material_clones.values():
            if not m.users:
                bpy.data.materials.remove(m)
        if group and not group.users:
            bpy.data.node_groups.remove(group)
        print("保留原广场外浅石坪：", exc, flush=True)
        return False


def restore_v261_plaza_outer_straight_pavers(scene, asset_dir=None):
    try:
        jobs = check(scene, True)
    except Exception:
        return False
    group = bpy.data.node_groups[GROUP]
    names = list(json.loads(scene[STATE]))
    mat = [bpy.data.materials[m] for m in names]
    for obj, raw, parts in jobs:
        while len(obj.data.materials) > raw:
            obj.data.materials.pop(index=len(obj.data.materials) - 1)
        for old, cut, ids in parts:
            for i in ids:
                obj.data.polygons[i].material_index = old
    del scene[STATE]
    for m in mat:
        if not m.users:
            bpy.data.materials.remove(m)
    if not group.users:
        bpy.data.node_groups.remove(group)
    check(scene, False)
    return True
