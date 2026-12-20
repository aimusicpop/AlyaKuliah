from PIL import Image,ImageDraw,ImageFont
import numpy as np,wave
lines=open('dialog.txt').read().strip().splitlines()
a=Image.open('sheet.png').convert('RGB')
f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/artifacts/poppins/Poppins_700Bold.ttf',n)
gold='#ffcf75'
def stamp(n):return '%02d:%02d:%02d,%03d'%(0,n//60000,n//1000%60,n%1000)
s=open('Alya.srt','w');v=open('VO.txt','w')
for i,line in enumerate(lines):
 y=i//4;x=i%4
 edges=[[0,242,483,754,1086],[0,242,483,813,1086],[0,271,541,814,1086],[0,242,520,814,1086]][y];ys=[0,394,759,1109,1448]
 im=a.crop((edges[x]+7,ys[y]+7,edges[x+1]-7,ys[y+1]-7))
 im.save('panel%02d.png'%(i+1))
 for j,c in enumerate(line.split('|')):
  k=i*4+j
  print(k+1,stamp(k*2500)+' --> '+stamp((k+1)*2500),c,'',sep='\n',file=s)
  print(c,file=v)
  p=Image.new('RGB',(720,1280),'#17192f');d=ImageDraw.Draw(p)
  def center(h,t,size,color):
   while d.textlength(t,font=f(size))>626:size-=1
   d.text((360,h),t,font=f(size),fill=color,anchor='mm')
  center(58,['ALYA   /   PILIHANKU','ALYA   /   01.23','ALYA   /   BUKU AYAH','ALYA   /   ESOK PAGI'][y] if i!=12 else 'ALYA   /   HALAMAN TERAKHIR',24,gold)
  sc=min(668/im.width,810/im.height)
  b=im.resize((round(sc*im.width),round(sc*im.height)),Image.Resampling.LANCZOS)
  p.paste(b,((720-b.width)//2,510-b.height//2))
  words=c.split();m=min(range(1,len(words)),key=lambda z:abs(len(' '.join(words[:z]))-len(' '.join(words[z:])))) if len(c)>20 else len(words)
  center(1010 if m<len(words) else 1040,' '.join(words[:m]),47,'#fff8ee')
  center(1070,' '.join(words[m:]),47,gold)
  for z in range(16):d.rectangle((57+38*z,1180,86+38*z,1185),fill=gold if z<=i else '#44445e')
  if k==0:
   q=p.copy();dd=ImageDraw.Draw(q);dd.rectangle((0,920,720,1280),fill='#17192f')
   for h,t in enumerate(['AKU MIKIRI GENGSI…','AYAH MIKIRI BIAYA.']):dd.text((360,1010+70*h),t,font=f(50),anchor='mm',fill=gold if h else 'white')
   q.save('Sampul.png')
  p.save('frame%02d.png'%k)
r=24000;audio=np.zeros(164*r);t=np.arange(4*r)/r
for i in range(32):
 if i==25:continue
 chord=[[57,60,64,71],[53,60,65,69],[48,55,64,67],[55,59,62,69]][i%4 if i<31 else 2]
 for j,n in enumerate([chord[0]-12,*chord,chord[2],chord[1]+12]):
  if (16<=i<=26 and j in [2,4,5]) or (i==31 and j>4):continue
  pos=int((i*5+j*.625)*r);w=2*np.pi*440*2**((n-69)/12)*t
  audio[pos:pos+len(t)]+=(np.sin(w)+.23*np.sin(2.001*w)+.06*np.sin(3*w))*(1-np.exp(-90*t))*np.exp(-1.55*t)
audio=audio[:160*r];audio[-2*r:]*=np.linspace(1,0,2*r)
with wave.open('Musik.wav','w') as u:u.setparams((1,2,r,0,'NONE',''));u.writeframes((audio*9000).astype('<i2').tobytes())
