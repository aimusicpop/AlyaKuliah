from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from pathlib import Path
from reportlab.lib.colors import HexColor
c=Canvas('revisi/Scene13.pdf',pagesize=(960,660))
c.setTitle('Lho… Kok Kowe?! | Scene 13 • Gemini 3.8 Flash TTS')
navy='#192039';purple='#64309b';pink='#ad2753';teal='#08695d'
def line(x,y,s,n=12,b=False,col=navy):
 c.setFillColor(HexColor(col));c.setFont('Helvetica-Bold' if b else 'Helvetica',n);c.drawString(x,y,s)
def para(x,y,s,w,n=12,col=navy):
 for t in simpleSplit(s,'Helvetica',n,w):line(x,y,t,n,False,col);y-=n+3
 return y
def page(t,h):
 c.setFillColor(HexColor('#fffbf5'));c.rect(0,0,960,660,fill=1,stroke=0)
 line(32,626,'ALYA    /    13      •      LHO… KOK KOWE?!',12,1,purple);line(650,626,h,12,1,teal)
 line(32,581,t,26,1)
 line(32,20,'FSTI     /     STORYBOARD  +  AUDIO                                      GEMINI 3.8 FLASH TTS                                      9:16     •     WAKTU RANCANGAN',10,1,purple)
 line(905,20,'%02d'%c.getPageNumber(),10,1)
page('Tiga suara di gerbang kampus','PANDUAN SUARA     /     02:30')
para(32,545,'Pakai satu suara tetap per tokoh. Salin profil Inggris ke kolom gaya, lalu tambahkan arahan pendek di samping nama tokoh. Hanya baris dialog bertag yang masuk ke kolom teks. Untuk seruan bersama, rekam Alya dan Rima terpisah lalu tumpuk suaranya.',890,13)
for i,(name,im,col,style) in enumerate([
('ALYA   /   18 tahun','04',purple,'Young woman from Malang. Soft, clear mid-register, close and intimate. Keep a natural medhok Arekan accent even in Indonesian. Start with relief after a difficult night. When you recognize Rima, catch your breath. Let laughter soften into a vulnerable admission on “mikirno awakmu”.'),
('RIMA   /   18 tahun','06',pink,'Young woman with a bright higher register and a lively Surabaya–Malang rhythm. Call out while running, then catch your breath. Switch to a gentle, polite smile for “Om”. Tease Alya with dry timing. At the cart, let your excitement interrupt your own sentence.'),
('AYAH   /   48 tahun','05',teal,'Warm lower male voice from Malang. Relaxed medhok vowels, measured pace, a quiet smile. Give your daughter room to react. Keep the joke about the video call dry and affectionate. Call after the girls with concern, then chuckle under your breath.')]):
 x=32+i*303;c.drawImage('Scene13/P'+im+'.png',x,325,108,192);line(x,306,name,14,1,col);para(x,284,style,277,12)
line(32,133,'ARAHAN BERSAMA',11,1,purple);para(32,114,'Preserve every Indonesian and Javanese word. Use natural East Javanese code-switching. Read dialogue only. Keep the recording dry, with no music or background effects.',885)
line(32,57,'Tag vokal     <gasp> terkejut     /     <giggle> cekikikan     /     <laugh> tertawa     /     <sigh> menghela napas     /     <short pause> jeda',11,1,teal)
c.showPage()
page('Peta bunyi dan musik','PANDUAN EDIT     /     15 KLIP')
for i,(title,body) in enumerate([
('01–02    /    Lega lalu terputus','Felt piano, warm sustained strings, 72 BPM. Let one note hang, then cut sharply on the first distant call.'),
('03–06    /    Langkah Rima','Playful pizzicato strings, soft marimba, 104 BPM. Leave pockets of silence around footsteps and Dad’s reply.'),
('07–10    /    Saling goda','Short bassoon answers over muted guitar, 96 BPM. One low pluck on the cilok joke, then gradually thin out.'),
('11–13    /    Pelukan','Reprise the opening piano motif in major with luminous strings at 80 BPM. Bloom on the hug. Drop to guitar for Dad’s punchline.'),
('14–15    /    Rima teralihkan','Sparse piano, unresolved chord. Interrupt with a tiny bell and an exaggerated orchestral hit. End on a brisk transition to the street cart.')]):
 y=530-67*i;line(32,y,title,14,1,purple);para(32,y-20,body,880)
line(32,191,'SFX    /    REKAM ATAU GENERASIKAN TERPISAH',12,1,teal)
para(32,170,'Stereo campus morning in Malang, soft leaves, distant birds and indistinct students. Separate takes of sneakers approaching on paving, a bag bouncing, a short stop, cotton sleeves rubbing during a hug, a quick pan, and footsteps running away. No intelligible speech. Music tracks instrumental only.',885)
para(32,104,'Utamakan suara tokoh. Saat aktif, atur musik latar 25–30% agar terdengar samar dan SFX 40–50%. Gunakan batas bawah saat dialog. Pertahankan jeda hening. Video tanpa caption, subtitle, teks permanen, atau grafis tulisan. Dialog hanya untuk rekaman.',890)
c.linkURL('https://aistudio.google.com/docs/speech-generation',(32,42,570,62));line(32,50,'Referensi tag vokal    •    aistudio.google.com/docs/speech-generation',11,1,purple);c.showPage()
tags=['s','p g','p g','l s','p l','p g','g p','p g','g','l','p g l','l p','l','p s','g p p s']
styles=['Relieved, intimate','Soft suspense|Call from afar','Running, breathless|Startled recognition','Gently amused|Out of breath','Catch breath, then politely greet|Warm greeting','Tease gently|Polite, then curious','Rapid disbelief|Play innocent','Deadpan joke|Rising disbelief','Mischievous, light','Laugh, then hesitate','Hopeful surprise|Excited echo|Joyful shout together','Delighted|Tender, almost in tears','Dry affectionate joke','Hurt, quietly curious|Distracted hesitation','Sudden excited shout|Playful protest|Call after them|Smile, exhale']
music=['Piano lembut mengikuti langkah. Dawai masuk saat Alya tersenyum.','Hentikan piano tepat pada “ALYAAAA”.','Petikan dawai pendek menjawab lirikan Alya.','Marimba mengikuti lari, lalu berhenti saat Rima mengerem.','Gitar tipis di bawah salam, beri ruang pada “Om”.','Pizzicato ringan setelah candaan Ayah.','Bas pendek pada gestur menunjuk. Biarkan jawaban Rima tanpa musik.','Satu petikan rendah setelah “cilok”, lalu jeda.','Bassoon pendek setelah kata “dosen”.','Redakan gitar sampai hening saat Alya mengaku.','Jeda sebelum teriakan bersama. Dawai mayor mengembang saat pelukan.','Piano pembuka kembali perlahan saat Alya bicara.','Turunkan dawai ke gitar, hentikan sebelum “video call”.','Piano menggantung saat Rima melirik ke kanan.','Aksen orkestra pada gerobak, lanjutkan ritme cepat ke Scene 14.']
fx=['Daun tertiup dan langkah dua orang.','Langkah jauh mendekat dari belakang.','Desir saat Alya menoleh.','Sepatu di paving, tas memantul, langkah berhenti.','Gesekan tas saat membungkuk.','Burung jauh di sela salam.','Dua desir pendek saat kamera mendekat.','Bunyi ketuk kecil saat tangan menyentuh pipi.','Keramaian mahasiswa samar di kejauhan.','Suara halaman kampus perlahan mengecil.','Gesekan jaket dan dua langkah kecil saat pelukan.','Gesekan kain lembut, lalu ruang untuk suara Alya.','Daun berdesir saat kedua sahabat menoleh.','Suara antrean masuk samar dari kanan.','Denting, desir kamera, dua pasang langkah cepat lalu langkah Ayah.']
for i,f in enumerate(sorted(Path('Scene13').glob('*.txt'))):
 t,vo,_,*ps=f.read_text().splitlines();ps=[p for p in ps if p];page(t[14:].strip(),f'KLIP  {i+1:02}     /     '+t[:13])
 for j,p in enumerate(ps):
  x=32+j*202;c.drawImage('Scene13/'+p[:3]+'.png',x,209,192,341);line(x,193,p[:3],11,1,purple)
 x=43+202*len(ps);y=542;w=925-x
 for j,v in enumerate(vo.split(' / ')):
  name,msg=v.split(' · ');col={'Alya':purple,'Rima':pink,'Ayah':teal,'Bersama':navy}[name]
  line(x,y,name.upper()+'     /     '+styles[i].split('|')[j],11,1,col)
  tag=tags[i].split()[j];a={'g':'<gasp>','s':'<sigh>','l':'<laugh>','p':'<short pause>'}[tag]
  if i==8:a='<giggle>'
  if i==4 and j==0:msg=msg.replace('Hehehe…','<giggle>')
  if tag=='p' and '…' in msg:msg=msg.replace('…','… '+a,1)
  else:msg=a+' '+msg
  y=para(x,y-19,msg,w,13)-10
 assert y>302,(i,y)
 for title,body in [('SFX   /   40–50%',fx[i]),('MUSIK LATAR   /   25–30%   /   SAMAR-SAMAR',music[i])]:
  line(x,y,title,10,1,teal);y=para(x,y-16,body,w,11)-8
 assert y>173,(i,y)
 y=159
 for p in ps:y=para(32,y,p[:3]+'    /    '+p.split('speech. ')[1],893,11)-4
 para(32,y-4,ps[0][4:].split('speech. ')[0]+'speech.',893,10,purple)
 line(32,49,'Clean video only. No captions, subtitles, burned-in text, titles, logos, speech bubbles or punctuation graphics. Music 25–30% (faint). SFX 40–50%.',11,1,teal)
 c.showPage()
c.save()
