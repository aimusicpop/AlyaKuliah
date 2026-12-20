exec(open('s14.py').read().split('a=Image.open')[0].replace('Scene14.pdf','Scene14_v2.pdf'))
import io
from reportlab.lib.utils import ImageReader
from bisect import bisect
rows=open('lines14').read().splitlines()
long=set(sorted(range(76),key=lambda i:len(rows[i].split('|')[0]),reverse=True)[:16])
grids=[]
for key,xs in zip(['e64a','8760','f328','c02d'],[[0,274,543,811,1086],[0,259,528,798,1086],[0,257,528,800,1086],[0,272,544,813,1086]]):
 im=Image.open(next(Path('generated_images').glob('exec-'+key+'*')))
 for j in range(16):
  x=j%4;y=j//4
  grids.append(im.crop((xs[x]+7,y*362+9,xs[x+1]-7,y*362+354)))
page('Cilok disik, Rek!','VERSI 02     /     05:20')
line(32,538,'76 SHOT     /     60 × 4 DETIK     +     16 × 5 DETIK',15,1,teal)
for j,k in enumerate([1,22,40,62]):c.drawImage(ImageReader(grids[k]),32+j*227,300,208,210,preserveAspectRatio=True)
for j,t in enumerate(['Alya   /   Medhok Malang, lembut. Dari protes spontan ke suara rapuh, lalu mantap saat bicara soal pilihan sendiri.','Rima   /   Arekan cerah, cepat. Perlambat saat membahas biaya. Sapa Ayah dan penjual dengan sopan.','Ayah   /   Bariton hangat. Lontarkan candaan dengan tenang. Di akhir, tahan napas sebelum mengaku keceplosan.','Mas Cilok   /   Suara lantang di antrean. Humor datar, lalu lembut saat mendoakan kedua sahabat.']):
 line(32,273-24*j,t,12)
para(32,157,'GEMINI TTS   /   Salin dialog beserta tag vokal saja. Durasi mengikuti rancangan, belum disinkronkan dengan VO. Dialog diringkas. Shot 09 adalah bayangan Rima. Adegan wisuda di shot 34 merupakan kenangan Mas Cilok tentang pelanggan lain.',885)
para(32,100,'PROMPT UTAMA   /   Vertical 9:16. Extend scenery above and below the reference. Flat 2D block avatars. Preserve outfits, facial features and light. Remove comic marks. No captions, hard text, logos, subtitles or generated speech. Add the camera cue for each shot.',875)
c.showPage()
t=0
def tm(t):return f'{t//60:02}:{t%60:02}'
for i,r in enumerate(rows):
 j=i%4;idx,who,rest=r.split(' ',2);msg,move,fx=rest.split('|');n=4+(i in long);x=30+228*j
 if not j:
  page(['Selak entek!','Jebule cilok?','Loro-lorone','Sakjane, Rim…','Giliran Rima','Lali biaya kuliah','Bisnis Digital','Takon-takon sik','Doa Mas Cilok','Saiki gantian','Lawang sing tak banting','Kenangan kantin','Wedi dewean','Beda dalan','Buku ijo','Pilihanku','Kolaborasi','Janji bestie','Kecoplosan'][i//4],f'V2     /     {i+1:02} – {i+4:02}     /     76 SHOT')
  line(30,48,'MUSIK   25–30%   •   '+['Pizzicato','Orkestra komedi','Gitar akustik','Gitar mereda','Marimba','Bas petik','Gitar ringan','Piano','Piano hangat','Gitar','Piano minor','Piano lembut','Hening','Dawai tipis','Piano lirih','Piano mayor','Petikan gitar','Gitar lalu jeda','Piano lalu putus'][i//4]+'       /       SFX   40–50%       /       VO utama       /       Tanpa caption, subtitle, dan hard text',11,1,teal)
 line(x,545,f'{i+1:02}    {tm(t)} – {tm(t+n)}    /    {n} dtk',12,1,purple)
 im=Image.open(f'Produksi14/P{int(idx[1:]):02}.png') if idx.startswith('o') else grids[int(idx)-1]
 c.drawImage(ImageReader(im),x,259,212,274,preserveAspectRatio=True)
 line(x,237,dict(A='ALYA',R='RIMA',M='MAS CILOK',Y='AYAH')[who],12,1,pink)
 assert para(x,216,msg,207,13)>129
 assert para(x,134,move,205,11,teal)>80
 line(x,79,'SFX   /   '+fx,11,1)
 t+=n
 if j==3:c.showPage()
assert t==320
c.save()
