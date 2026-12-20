"""Pulihkan berkas produksi ke folder terpisah menggunakan Python 3.9+."""
from pathlib import Path
import csv,hashlib,base64,json,zipfile,runpy
root=Path(__file__).resolve().parent
def local(base,name):
    p=(base/name).resolve()
    if base not in p.parents:
        raise ValueError('Lokasi tidak sah: '+name)
    return p
def digest(data):
    return hashlib.sha256(data).hexdigest()
def main():
    runpy.run_path(str(root/'gabung.py'),run_name='__main__')
    out=local(root,'hasil_workspace')
    out.mkdir(exist_ok=True)
    target=local(root,'awal/klip')
    data=bytearray()
    previous=None
    for gap,name,a,b in json.loads((target/'potongan.json').read_text()):
        data.extend(base64.b64decode(gap))
        if name:
            if previous != name:
                clip=local(target,name).read_bytes()
                previous=name
            data.extend(clip[a:b])
    with (root/'inventaris.csv').open(encoding='utf-8',newline='') as f:
        items=list(csv.DictReader(f))
    for item in items:
        dest=local(out,item['workspace'])
        path,_,member=item['lokasi'].partition('!')
        if path=='@visual':
            content=data
        elif member:
            with zipfile.ZipFile(local(root,path)) as z:
                content=z.read(member)
        else:
            content=local(root,path).read_bytes()
        if digest(content)!=item['sha256']:
            raise ValueError('Isi sumber berbeda: '+item['lokasi'])
        if dest.exists():
            if digest(dest.read_bytes())!=item['sha256']:
                raise FileExistsError('Tidak menimpa perubahan lokal: '+str(dest))
        else:
            dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open('xb') as f:
                f.write(content)
    print(len(items),'file terverifikasi dalam',out)
if __name__=='__main__':
    main()
