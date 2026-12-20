from pathlib import Path
import subprocess as sp,base64,html
from playwright.sync_api import sync_playwright
d=Path('Scene13');d.mkdir(exist_ok=True)
for k,file in enumerate(sorted(Path('generated_images').glob('*.png'))):
 for j in range(9):
  n=k*9+j+1
  sp.run(['convert',str(file),'-crop',f'342x464+{10+362*(j%3)}+{10+482*(j//3)}','+repage','-resize','720x','-background','#191930','-gravity','center','-extent','720x1280',str(d/f'P{n:02}.png')],check=True)
rows=[x.split('|') for x in Path('data13').read_text().splitlines()]
for idx,cut,name in [(11,'STOP!', 'Selak entek!'),(10,' / Ayah','Candaan Ayah'),(8,' / Alya','Aku yo kate takon')]:
 r=rows[idx];a,b=r[2].split(cut,1);r[2]=a
 nr=[name,r[1].split()[-1],(cut+b).strip(' /'),r[-2],r[-1]]
 if idx==11:r[1]='17';r.pop(-2);r[-1]='Gitar mereda. Jeda sebelum Rima menjawab.';nr[2]='Rima · '+nr[2]+' / Ayah · Ya Allah… Bocah loro iki…'
 if idx==10:r[3]='Close on both friends. Rima laughs in disbelief. Alya answers softly. Dad listens.';nr[2]='Ayah · Ya Allah… Arek loro iki… '+nr[2].split('·')[1];nr[3]='Dad jokes and chuckles. Both girls turn, exchange embarrassed smiles and laugh.'
 if idx==8:r[3]='Rima teases Alya, tilts her head and waits for a reply. Alya rolls her eyes.';nr[3]='Slow reverse push on Alya as she laughs then admits she is visiting with Dad. Rima stares back silently.'
 rows.insert(idx+1,nr)
s="""<!doctype html><meta charset=utf-8><title>Alya • Lho, kok kowe?</title><style>@page{size:A4 landscape;margin:0}*{box-sizing:border-box}body{margin:0;background:#dedbeb;color:#191930;font:16px Arial}section{background:#fffaf2;margin:auto auto 15px;padding:36px;width:1120px;height:790px;break-after:page}main,header{display:flex;gap:14px}header{justify-content:space-between;font:bold 16px monospace;color:#744597}h1{font:bold 38px Arial;margin:15px 0 24px}img{width:278px;height:494px}article{flex:1;padding-left:12px}b{color:#744597;font: bold 14px monospace}p{line-height:1.35;margin:7px 0 18px}small{display:block;line-height:1.4;margin-top:14px}button{background:#523476;color:white;border:none;padding:7px;cursor:pointer}footer{border-top:1px solid #bbb;margin-top:20px;padding-top:14px;font-size:14px}@media print{section{margin:0}button{display:none}}</style><script>function copy(b){let t=document.createElement('textarea');t.value=b.dataset.p;document.body.append(t);t.select();document.execCommand('copy');t.remove();b.innerText='Tersalin'}</script>"""
master='Vertical 9:16. Animate only the visible characters. Match the reference flat 2D block avatars, navy outlines, warm Malang morning, red roof and lavender Alya, pink Rima, tan Dad. Maintain faces, hair and bags. No added lettering, extra limbs, 3D or borders. No generated speech. '
def tm(n):return f'{n//60:02}:{n%60:02}'
for i,(title,ids,vo,*other) in enumerate(rows):
 fx=other.pop();pics=body='';time=tm(i*10)+' – '+tm(i*10+10);txt=time+' '+title+'\n'+vo+'\nSFX • '+fx+'\n'
 for j,(id,p) in enumerate(zip(ids.split(),other)):
  tag=f'P{int(id):02}';dur=10 if len(other)==1 else ([7,3][j] if id in ['10','11'] else 5)
  prompt=master+str(dur)+' seconds. '+p
  pics+='<img src="data:image/png;base64,'+base64.b64encode((d/(tag+'.png')).read_bytes()).decode()+'">'
  body+=f'<small><b>{tag} • {dur} dtk</b> {p}</small><button onclick="copy(this)" data-p="{html.escape(prompt)}">Salin prompt {tag}</button>'
  txt+='\n'+tag+' '+prompt+'\n'
 (d/f'Klip_{i+1:02}.txt').write_text(txt)
 s+=f"""<section><header><span>ALYA / 13 &nbsp; LHO, KOK KOWE?!</span><span>{time} &nbsp; • &nbsp; {i+1:02} / 15</span></header><h1>{title}</h1><main>{pics}<article><b>DIALOG • AREKAN</b><p>{vo.replace(' / ','<br>')}</p><b>SUARA</b><p>{fx}</p><b>GERAK & KAMERA</b>{body}</article></main><footer>{master}<br>Gunakan gambar sebagai acuan. Potong antarangle sesuai durasi di atas. Waktu sementara mengikuti naskah, belum dikunci ke audio.</footer></section>"""
Path('Scene13.html').write_text(s)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page();page.goto(Path('Scene13.html').resolve().as_uri());print(page.evaluate('Math.max(...Array.from(document.querySelectorAll("footer"),e=>e.getBoundingClientRect().bottom-e.parentElement.getBoundingClientRect().top))'));page.pdf(path='Scene13.pdf',prefer_css_page_size=True,print_background=True)
