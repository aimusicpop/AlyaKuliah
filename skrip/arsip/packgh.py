from pathlib import Path
import hashlib,json,subprocess
files={'Alya_Sinkron.mp4':'awal/Alya_Sinkron.mp4','revisi/Scene13.pdf':'scene13/Scene13.pdf','Scene13.html':'scene13/Scene13.html','Scene14_v2.pdf':'scene14/v2/Scene14_v2.pdf','Scene13.pdf':'scene13/arsip/Scene13_awal.pdf','upload/Scene13.pdf':'scene13/arsip/Scene13_dialog.pdf'}
mapping={}
manifest={}
def sha(b):return hashlib.sha256(b).hexdigest()
for i,(name,dest) in enumerate(files.items()):
 b=Path(name).read_bytes()
 chunks=[]
 for j in range(0,len(b),11900000):
  p=f'parts/f{i}_{j//11900000:02}'
  mapping[p]=dest+'.part%02d'%(j//11900000+1)
  c=b[j:j+11900000];Path(p).write_bytes(c);chunks.append([mapping[p],sha(c)])
 manifest[dest]=[sha(b),chunks]
Path('manifest.json').write_text(json.dumps(manifest,indent=2))
print(json.dumps(mapping))
