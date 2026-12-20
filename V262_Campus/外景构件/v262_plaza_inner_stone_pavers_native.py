"""Assign the signed existing pale stone facets a shared, straight slab finish."""
from pathlib import Path
import hashlib
import json
import re
import struct
import bpy

ASSET = "广场中央浅米石环细拼缝_原位.blend"
GROUP = "广场中央浅米石环 · 细拼缝与原底色"
STATE = "v262_plaza_inner_stone_pavers"
SPECS = {'GroundSurface_000038__531e4292': {'mesh': '4b3bce6b0af14edb1d6c9a1884f9ea75ae43f03a67389bc62e8bcccd75536c29', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000039__6ce89bb4': {'mesh': '6ce7277dc173776c7fc4701449dcbd6570dd489b7f0c1cb5c1d363bf710cc0ad', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'f9c953719e1b6b90af6f757064cb758b138d669b8048b834822b98a3023084ad', 'acc0aea6528fdea78de4477f945a2ce85ff55dc19f0ddf0ba7274b1744143128'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000040__d0f86d8d': {'mesh': 'ee301374b6c555339b19d6d974b960098b322ae257891cee9ca6141719690237', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000041__c882dd28': {'mesh': '8aff322f5becc24f3cd95c5936be51728be5feedc6e03e48c56c14748f895a59', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'f9c953719e1b6b90af6f757064cb758b138d669b8048b834822b98a3023084ad', 'acc0aea6528fdea78de4477f945a2ce85ff55dc19f0ddf0ba7274b1744143128'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000042__481ab3aa': {'mesh': 'c552d99c6d6523dcc76323d2e590b1da417daad69c49aaae13c392e5ba2bb266', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000043__90a86c67': {'mesh': 'b400a6901f70a4c8a9131419b57758bb418af9174ca4a60bc6c23f9e84509121', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'f9c953719e1b6b90af6f757064cb758b138d669b8048b834822b98a3023084ad', 'acc0aea6528fdea78de4477f945a2ce85ff55dc19f0ddf0ba7274b1744143128'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000044__51343d52': {'mesh': '4a57865ece0e072172e67c40624d550b28d1d2622fee503be544ab794d1c49e5', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000045__642e2303': {'mesh': '27a4ec61abd49459bd9bd61823f3240b47c52e39a36d587ba31bdbc3c68b45e0', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'f9c953719e1b6b90af6f757064cb758b138d669b8048b834822b98a3023084ad', 'acc0aea6528fdea78de4477f945a2ce85ff55dc19f0ddf0ba7274b1744143128'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000046__65d5c529': {'mesh': 'a5578cb03700e3ba6f03e28ba6965a12a16e23c2b06fc04b9be447488b0d6b08', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000047__a7bc3d66': {'mesh': '02345b5c72395041ee65f7e4da51ba6323f03fac9b35d9cfdb35aaea40eb1754', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'f9c953719e1b6b90af6f757064cb758b138d669b8048b834822b98a3023084ad', 'acc0aea6528fdea78de4477f945a2ce85ff55dc19f0ddf0ba7274b1744143128'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000048__5f57a12d': {'mesh': '0efb79f35cf128777b4455b15c0c500ca895d3066b44213c226a5a459a1daa8b', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000049__6d9939df': {'mesh': 'fc671a3cea49da55b8533609a528a32cfa65f65276e613e9762f7aba500c8cb2', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'f9c953719e1b6b90af6f757064cb758b138d669b8048b834822b98a3023084ad', 'acc0aea6528fdea78de4477f945a2ce85ff55dc19f0ddf0ba7274b1744143128'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000050__2170abc8': {'mesh': '519f33d981a502b244805267f8e0487c4e1ae993b7a89cb6807eb4792365104a', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000051__9ffe86e7': {'mesh': 'a288de917c231ddbc789c3acf3bf8d31f6c98caf45d8d05473a797c04457fddf', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'f9c953719e1b6b90af6f757064cb758b138d669b8048b834822b98a3023084ad', 'acc0aea6528fdea78de4477f945a2ce85ff55dc19f0ddf0ba7274b1744143128'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000052__e4a89880': {'mesh': 'b215e7bf55299650104417aa8ecc4950bdf544bcfb12859b7684e168d0859f61', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000053__3cbe1291': {'mesh': '42a7abb4ebc427530f0efc40415e73f5f852c711e42258660f6ba7043114921b', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'f9c953719e1b6b90af6f757064cb758b138d669b8048b834822b98a3023084ad', 'acc0aea6528fdea78de4477f945a2ce85ff55dc19f0ddf0ba7274b1744143128'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000054__cb08b682': {'mesh': 'ecdcb0cd727a6c2bdb7a021c31881da0ba775f90d7626c9c7ff9a84e4f6144c5', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000055__fc86ed9f': {'mesh': '3c0626e6ace0ede2a5920baea1e7b852c464a3542c3a3cf203b736417b0c311d', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'f9c953719e1b6b90af6f757064cb758b138d669b8048b834822b98a3023084ad', 'acc0aea6528fdea78de4477f945a2ce85ff55dc19f0ddf0ba7274b1744143128'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000056__78b266d0': {'mesh': '3017c486b92ff8fd05e28e0258db9331caf74691b2e7f2b69e8ae5f8dfab6b20', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000057__b05377e0': {'mesh': 'a989a27a7c7817a335d3b85186d164922abb3fb08ee98a52ca9998c289a1a11c', 'materials': ['f6804e066e46ac8c522b6d9143d3c027ce3839b6f8e7cb1f0a8430d4124c8c12', 'f9c953719e1b6b90af6f757064cb758b138d669b8048b834822b98a3023084ad', 'acc0aea6528fdea78de4477f945a2ce85ff55dc19f0ddf0ba7274b1744143128'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000058__2a1faceb': {'mesh': '03f3a76ef451fb24868c7217b744beea6325de3ea6b037d6075cc4db1f151341', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '32cf89ccb25e4a00fab59d1c3ce9c8e374f97754c4ff81bace9cd5c13e529c53', '90fca85e122ab4e6748286ea70dcaf262b3681572e8f313b5db97d1f38a21574'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000017__58a99850': {'mesh': '1d46ea497dec3dacf4ff07a5d892376c5ac41039753092670523ca983f0e3499', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000018__b1f20783': {'mesh': 'fc74a23b47781d385b1d6bd89a7c81e94e6e0b095567a229c1ee199c851533ad', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000019__59138d76': {'mesh': '1fd96d85d9c3d9a65e19355d46cc0079bce195cef8d4dbc4524a7504aef6845e', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000020__ce9582a2': {'mesh': '9ba9f3f2a9fd19255a42e94f3d9ab56877a9d7a8fe8787783f7a6d1e440753c6', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000021__e58ebde7': {'mesh': 'd6dded0b17d5dd7949bc651b2526c9c0975543c4ee60e91d8bf9f2e3fa10465f', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000022__a04eb57b': {'mesh': '994a3b2e9ad17126177f427bdf5ae5983c84e596bff012fd58507868a06c213a', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000023__ae337cde': {'mesh': 'c017521539c7437f8c5be681fc3abab60f0db72be559abef9c5d5b89e57e8503', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000024__b145a194': {'mesh': '86aeff0938b277b4ed770e3ff59f7683e953a18138a970c9b5e062a1d2bdccde', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000025__51b021e2': {'mesh': 'df96ffe253d4e109aa879e345c134fa0d0d3a7e76e5071c8b69a1e773d2a5770', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000026__7f46abf4': {'mesh': 'b616a271c82893f6d99bab1c2655fa2cee0c83355c7c50f02edf282c1fc80c56', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'Slab_000027__8924ddd0': {'mesh': 'b3b6abbe6586e3e93f9fc38c42cdc41fb8a46b6bb0b76d03853405d641efe80a', 'materials': ['4409d329d38664e2950009a17d731513c9cc4083508a49b5db8d7a5ef42e8328', 'd740c50cf0979cc4f3d667bfcb6b08b301fde6ceb382474fb727bbb44f54202d', '1ed851b6cc3e34076ad1cacd7f5bc4374d6169f13b8b24e4fe9e028c8bcb255c'], 'indices': 'dfaf2abdf41aad30e9f4a34777fbd8bff974ea65f5966595f51906b8204c5b66', 'ranges': {'0:1': [[0, 12], [24, 28]], '2:0': [[12, 12]]}}, 'GroundSurface_000003__ad500623': {'mesh': '5a98c4aa681822ea137f6bf3841daca87fec7f9e3b974f409444cb91d96f45ad', 'materials': ['8a8b5e1956f40a92e89d7fe225f05b48688b4ad38517f86c16850f1cc032678f', '7004ff99e9024d5b3da3aa34888f55b2788570a1fa58b8f87b6e7987caa52676'], 'indices': 'e93240ab4d8ed31c01969e8bcf8e24097bbb84c769572a1d341c8e17896c7449', 'ranges': {'1:1': [[4, 2], [12, 2], [20, 2], [28, 2], [36, 2], [44, 2], [52, 2], [60, 2], [68, 2], [76, 2], [84, 2], [92, 2], [100, 2], [108, 2], [116, 2], [124, 2], [132, 2], [140, 2], [148, 2], [156, 2], [164, 2], [172, 2], [180, 2], [188, 2], [196, 2], [204, 2], [212, 2], [220, 2], [228, 2], [236, 2], [244, 2], [252, 2], [260, 2], [268, 2], [276, 2], [284, 2], [292, 2], [300, 2], [308, 2], [316, 2], [324, 2], [332, 2], [340, 2], [348, 2], [356, 2], [364, 2], [372, 2], [380, 2], [388, 2], [396, 2], [404, 2], [412, 2], [420, 2], [428, 2], [436, 2], [444, 2], [452, 2], [460, 2], [468, 2], [476, 2], [484, 2], [492, 2], [500, 2], [508, 2], [516, 2], [524, 2], [532, 2], [540, 2], [548, 2], [556, 2], [564, 2], [572, 2], [580, 2], [588, 2], [596, 2], [604, 2], [612, 2], [620, 2], [628, 2], [636, 2], [644, 2], [652, 2], [660, 2], [668, 2], [676, 2], [684, 2], [692, 2], [700, 2], [708, 2], [716, 2], [724, 2], [732, 2], [740, 2], [748, 2], [756, 2], [764, 2], [772, 2], [780, 2], [788, 2], [796, 2], [804, 2], [812, 2], [820, 2], [828, 2], [836, 2], [844, 2], [852, 2], [860, 2], [868, 2], [876, 2], [884, 2], [892, 2], [900, 2], [908, 2], [916, 2], [924, 2], [932, 2], [940, 2], [948, 2], [956, 2], [964, 2], [972, 2], [980, 2], [988, 2], [996, 2], [1004, 2], [1012, 2], [1020, 2]]}}}
SEAMS = {'GroundSurface_000131__328a9458': {'mesh': '5f644038f04d70a929e39b8e3b9bd94bd937d0c34e755373182cf9e172730730', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '5a314d59dfe9ba42c2a25b887a6d358f9384ba85dba0adce90520c4ccc0b8d74'}, 'GroundSurface_000132__dca737e8': {'mesh': 'b83c48cb4b08a8d8f073791e4f4f61d926a8941ae82f6222d0f6dc110d42d97f', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '5a314d59dfe9ba42c2a25b887a6d358f9384ba85dba0adce90520c4ccc0b8d74'}, 'GroundSurface_000133__5115818a': {'mesh': 'd850c5cc853f3e8e0d7ae471ee029d01a4b0f6156b3a606866e7d61fc8c28560', 'materials': ['cc73c5ed1502445106739ff89a66a23fddc16cf3cdb316ea4b5ab2b4f97bad08'], 'indices': '5a314d59dfe9ba42c2a25b887a6d358f9384ba85dba0adce90520c4ccc0b8d74'}}
NODE_SEAL = "edcf3564dd7b6bf14ad5f2ea0c552b889cbc4fa283614f48ec093a0ab59374be"


def canonical(name):
    return re.sub(r"\.\d{3}$", "", name)


def digest(row):
    return hashlib.sha256(json.dumps(row, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def object_matrix(obj):
    if obj.parent is None:
        return obj.matrix_basis.copy()
    return object_matrix(obj.parent) @ obj.matrix_parent_inverse @ obj.matrix_basis


def world_mesh(obj):
    mesh = obj.data
    matrix = object_matrix(obj)
    h = hashlib.sha256()
    h.update(struct.pack("<2I", len(mesh.vertices), len(mesh.polygons)))
    for vert in mesh.vertices:
        h.update(struct.pack("<3f", *(matrix @ vert.co)))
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
        raise ValueError("内浅米石环已装配或状态不一致")
    gate = json.loads(encoded) if active else {}
    group = bpy.data.node_groups.get(GROUP)
    if ((group is not None) != active) or (active and node_seal(group) != NODE_SEAL):
        raise ValueError("原内浅米石环表面节点已改")
    bpy.context.view_layer.update()
    for name, old in SEAMS.items():
        o = scene.objects.get(name)
        if (not o or o.type != "MESH" or o.modifiers or o.constraints or world_mesh(o) != old["mesh"]
                or bool(o.hide_render) != active or bool(o.hide_viewport) != active
                or [mat_seal(m) for m in o.data.materials] != old["materials"]
                or digest(indices(o.data)) != old["indices"]
                or any(x.link != "DATA" for x in o.material_slots)):
            raise ValueError("原内浅米石环凸圈源面已变：" + name)
    jobs = []
    for name, spec in SPECS.items():
        obj = scene.objects.get(name)
        if (not obj or obj.type != "MESH" or obj.hide_render or obj.hide_viewport or obj.data.users != 1
                or world_mesh(obj) != spec["mesh"] or any(slot.link != "DATA" for slot in obj.material_slots)):
            raise ValueError("内浅米石环源面并非指定原对象：" + name)
        data = obj.data
        parts = by_slot(spec)
        raw = len(spec["materials"])
        if (len(data.materials) != raw + (len(parts) if active else 0)
                or [mat_seal(data.materials[i]) for i in range(raw)] != spec["materials"]):
            raise ValueError("原内浅米石环材质已改：" + name)
        current = indices(data)
        for j, (old, cut, ids) in enumerate(parts):
            if active:
                mat = data.materials[raw + j]
                if mat_seal(mat) != gate[mat.name] or any(current[i] != raw + j for i in ids):
                    raise ValueError("内浅米石环导入的饰材已有修改：" + name)
            elif any(current[i] != old for i in ids):
                raise ValueError("原内浅米石环面分组已改：" + name)
            for i in ids:
                current[i] = old
        if digest(current) != spec["indices"]:
            raise ValueError("原内浅米石环余面已有修改：" + name)
        jobs.append((obj, raw, parts))
    return jobs


def create_finish(source, group, name, match_base=False):
    mat = source.copy()
    mat.name = name
    mat.use_fake_user = False
    tree = mat.node_tree
    output = next(n for n in tree.nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output)
    link = output.inputs["Surface"].links
    if len(link) != 1 or link[0].from_node.type != "BSDF_PRINCIPLED":
        raise ValueError("此原内浅米石环不是可核验的原石材")
    stone = link[0].from_node
    prev_c = stone.inputs["Base Color"]
    prev_n = stone.inputs["Normal"]
    patch = tree.nodes.new("ShaderNodeGroup")
    patch.name = "共同直向石板饰面"
    patch.node_tree = group
    patch.inputs["Match Existing Base"].default_value = float(match_base)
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


def add_v262_plaza_inner_stone_pavers(scene, asset_dir=None):
    try:
        jobs = check(scene, False)
    except Exception:
        return False
    material_clones = {}
    group = None
    patched = []
    hidden = []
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
                key = ("base:" if cut else "top:") + mat_seal(m)
                if key not in material_clones:
                    name = ("V262 · 内浅米石环 基面 " if cut else "V262 · 内浅米石环 原顶 ") + canonical(m.name) + " " + key.split(":")[1][:7]
                    if name in bpy.data.materials:
                        raise ValueError("已存在同名内浅米石环材质")
                    material_clones[key] = create_finish(m, group, name, cut)
        for obj, raw, parts in jobs:
            patched.append((obj, raw, parts))
            for j, (old, cut, ids) in enumerate(parts):
                m = material_clones[("base:" if cut else "top:") + mat_seal(obj.data.materials[old])]
                obj.data.materials.append(m)
                for i in ids:
                    obj.data.polygons[i].material_index = raw + j
        for name in SEAMS:
            o = scene.objects[name]
            hidden.append(o)
            o.hide_render = True
            o.hide_viewport = True
        scene[STATE] = json.dumps({m.name: mat_seal(m) for m in material_clones.values()}, sort_keys=True)
        check(scene, True)
        return True
    except Exception as exc:
        for o in hidden:
            o.hide_render = False
            o.hide_viewport = False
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
        print("保留原广场内浅米石环：", exc, flush=True)
        return False


def restore_v262_plaza_inner_stone_pavers(scene, asset_dir=None):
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
    for name in SEAMS:
        o = scene.objects[name]
        o.hide_render = False
        o.hide_viewport = False
    del scene[STATE]
    for m in mat:
        if not m.users:
            bpy.data.materials.remove(m)
    if not group.users:
        bpy.data.node_groups.remove(group)
    check(scene, False)
    return True
