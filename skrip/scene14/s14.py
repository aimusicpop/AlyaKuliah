exec(open('mix.py').read().split("page('Tiga")[0].replace('revisi/Scene13','Scene14').replace('Lho… Kok Kowe?!','Cilok disik, Rek!').replace('13      •      LHO… KOK KOWE?!','14      •      CILOK DISIK, REK!'))
from PIL import Image
a=Image.open(next(Path('generated_images').glob('exec-608*')))
X=[0,242,483,755,a.width];Y=[0,364,725,1087,a.height]
d=Path('Produksi14');d.mkdir(exist_ok=True)
page('Cilok disik, Rek!','32 KLIP    /    05:20')
for i,(name,style) in enumerate([('Alya','Soft young Malang voice, natural Arekan vowels. Start with dry teasing, slow down as you admit your fear of being alone, then speak clearly about your own choice.'),('Rima','Bright teenage Surabaya voice. Speak quickly with friends, soften around adults. Let embarrassment interrupt the jokes. Hold a beat before the spicy punchline.'),('Ayah','Warm lower male voice from Malang, late forties. Gentle dry humor. Deliver the message about Rima’s mother casually, then hesitate when you realize your mistake.'),('Mas Cilok','Friendly Malang street vendor, mid-thirties. Project across the queue. Deliver jokes calmly. Smile through the goodbye and call the final wish from a distance.')]):
 y=520-i*93;line(32,y,name,16,1,purple);para(32,y-23,style,860,14)
para(32,146,'Versi ringkas. Gunakan profil suara dan arahan emosi sebagai gaya. Salin hanya dialog bertag ke Gemini. Rekam tiap tokoh terpisah. Atur jeda sesuai rekaman. Satu ilustrasi memandu dua klip 10 detik dengan sudut kamera berbeda.',885,13)
para(32,88,'Musik instrumental 25–30% samar, SFX 40–50%, dialog utama. Video tanpa caption atau teks tempel. Lokasi, penjual dan riwayat berjualan adalah dramatisasi. Epilog wisuda terpisah.',885,13)
c.showPage()
rows=open('beats').read().splitlines()
for i in range(16):
 x=i%4;y=i//4;im=d/f'P{i+1:02}.png';a.crop((X[x]+8,Y[y]+9,X[x+1]-8,Y[y+1]-9)).save(im)
 title,m,n,fx,bgm=rows[i*3].split('|');page(title,'PANEL %02d    /    16'%(i+1));c.drawImage(str(im),32,151,295,398,preserveAspectRatio=True)
 for j in range(2):
  k=i*2+j;t=lambda s:f'{s//60:02}:{s%60:02}';time=t(k*10)+' – '+t(k*10+10);y=535-j*200
  line(349,y,f'KLIP {k+1:02}     /     {time}',13,1,purple);motion=[m,n][j];y=para(349,y-20,motion,560,12)-6
  vo=rows[i*3+j+1]
  out=''
  for u in vo.split(' / '):
   role,msg=u.split('|');name={'A':'Alya','R':'Rima','Y':'Ayah','M':'Mas Cilok'}[role[0]]+'   /   '+role[2:];line(349,y,name,11,1,teal);y=para(349,y-16,msg,565,13)-7;out+=name+'\n'+msg+'\n'
  assert y>335-j*200,(i,y)
  prompt='10 seconds, vertical 9:16, full bleed flat 2D block avatars. Preserve reference outfits and faces. No captions, hard text, lettering or logos. '+motion+'.'
  (d/f'Klip{k+1:02}.txt').write_text(time+' • '+im.name+'\n'+prompt+'\n'+out+'SFX 40–50% '+fx+'\nBGM 25–30% '+bgm)
 line(32,114,'SFX   40–50%     /     '+fx+'          •          MUSIK LATAR   25–30%   SAMAR     /     '+bgm,12,1,purple)
 para(32,80,prompt.split('logos.')[0]+'logos. Keep dialogue clear. Add voice and effects separately. No speech bubbles or subtitles.',880)
 c.showPage()
c.save()
