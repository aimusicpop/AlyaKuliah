"""Gabungkan aset Alya Kuliah di folder masing-masing. Python 3.8+."""
import json, hashlib, os
from pathlib import Path
root = Path(__file__).resolve().parent

def local(rel):
    path = (root / rel).resolve()
    if root not in path.parents:
        raise ValueError(rel)
    return path

def checked(data, digest, name):
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('Data tidak cocok: ' + str(name))

for rel, (digest, parts) in json.loads((root / 'manifest.json').read_text()).items():
    dest = local(rel)
    if dest.exists():
        checked(dest.read_bytes(), digest, dest)
    else:
        buf = bytearray()
        for name, sha in parts:
            part = local(name).read_bytes()
            checked(part, sha, name)
            buf.extend(part)
        checked(buf, digest, dest)
        with dest.open('xb') as f:
            f.write(buf)
    print('OK', rel)
