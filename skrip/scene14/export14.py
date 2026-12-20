from pathlib import Path
from PIL import Image
import ast,re,zipfile
src=Path('v2.py').read_text()
exec(src[src.index('rows='):src.index("page('Cilok")])
titles,music=[ast.literal_eval(x) for x in re.findall(r"\['[^\n]+?\]",src) if x.count("','")==18]
d=Path('Setup14');(d/'images').mkdir(parents=True,exist_ok=True)
names=['dialog','tts','audio_setup','images','video','voiceover','soundfx','musicbg']
def write(i,s):
 (d/f'{i:03}_{names[i-1]}_19122026.md').write_text('# Scene 14 V2 • '+['Dialog','Gemini TTS','Pengaturan audio','Gambar referensi','Produksi video','Pengarahan suara','Efek suara','Musik latar'][i-1]+'\n\n**Cilok disik, Rek!** · 19 Desember 2026 · 76 shot · 05:20 (rancangan)\n\n'+s.strip()+'\n')
def tm(t):return f'{t//60:02}:{t%60:02}'
t=0;data=[]
for i,r in enumerate(rows):
 idx,w,rest=r.split(' ',2);msg,move,fx=rest.split('|');n=4+(i in long);num=f'{i+1:03}';who=dict(A='Alya',R='Rima',M='Mas Cilok',Y='Ayah')[w]
 im=Image.open(f'Produksi14/P{int(idx[1:]):02}.png') if idx.startswith('o') else grids[int(idx)-1]
 im.save(d/f'images/{num}.png')
 data.append((num,f'{tm(t)}–{tm(t+n)}',n,who,msg,move,fx))
 t+=n
assert t==320 and len(data)==76
dialog='Dialog bersih untuk pembacaan naskah. Nomor shot menghubungkan semua kategori.\n'
tts='Masukkan profil tokoh dari file 006 pada pengaturan gaya. Salin hanya isi blok teks per shot. Pertahankan alih bahasa Indonesia dan Jawa Arekan. Rekam tanpa efek lingkungan.\n'
imgs='Ekstrak ZIP dengan folder images tetap di sebelah file ini. Gambar adalah referensi storyboard. Pertahankan hoodie lavender dan jepit emas Alya, hoodie pink dan tas putih Rima, kemeja cokelat muda Ayah serta kaus hijau dan topi hitam penjual.\n'
video='Gunakan gambar bernomor sama sebagai referensi. Perluas latar atas dan bawah ke 9:16 tanpa meregangkan tokoh. Shot 009 adalah bayangan Rima. Shot 034 adalah kenangan penjual tentang pelanggan lain.\n'
fxs='Atur efek aktif 40–50%. Tempatkan efek saat gerakan terjadi. Untuk napas yang sudah ada di VO, hindari lapisan ganda.\n\n| Shot | Waktu | Bunyi | Level awal |\n|---|---|---|---|\n'
bg='Musik instrumental samar, 25–30% saat aktif. Sisakan ruang untuk suara tokoh.\n\n~~~text\nWarm Indonesian campus comedy, acoustic guitar and pizzicato, delicate family piano motif, sparse strings. No vocals. Return to the piano motif for the green notebook. End abruptly on Dad’s slip.\n~~~\n\n| Shot | Waktu | Bagian | Musik | Volume |\n|---|---|---|---|---|\n'
for i,(num,tc,n,w,msg,m,f) in enumerate(data):
 k=i//4
 if i%4==0:
  h=f'\n## {titles[k]}\n\n';dialog+=h;tts+=h;imgs+=h;video+=h
  level='0%' if k==12 else '30%' if k in [1,4,16] else '25%'
  bg+=f'| {num}–{i+4:03} | {tc[:5]}–{data[i+3][1][-5:]} | {titles[k]} | {music[k]} | {level} |\n'
 clean=re.sub('<.*?> *','',msg)
 dialog+=f'**{num} · {tc} · {w}**  \n{clean}\n\n'
 tts+=f'### {num} · {w} · {tc}\n\n~~~text\n{msg}\n~~~\n\n'
 imgs+=f'**{num} · {tc} · VO {w}**\n\n![Shot {num} — {titles[k]}](images/{num}.png)\n\n{m}.\n\n'
 video+=f'### {num} · {tc} · [Referensi](images/{num}.png)\n\n~~~text\n{n} seconds, vertical 9:16. Flat 2D block avatars. Match the reference faces, clothing and lighting. {m}. No captions, subtitles, hard text, logos, comic marks or generated audio.\n~~~\n\n'
 vol='0%' if f in ['Hening','Jeda','Musik putus'] else '40%' if 'Napas' in f or k in [10,12,13,14] else '45%'
 fxs+=f'| {num} | {tc} | {f} | {vol} |\n'
write(1,dialog);write(2,tts)
write(3,'''## Prioritas campuran

| Trek | Pengaturan | Arahan |
|---|---|---|
| VO | Acuan utama | Samakan kenyaringan antartokoh. Jaga napas alami dan kejelasan konsonan. |
| Musik | 25–30% | Samar. Gunakan 25% saat curhat, 30% saat komedi. |
| SFX | 40–50% | Mulai 45%. Turunkan ke 40% bila bersamaan dengan suku kata penting. |

Persentase adalah posisi awal kontrol volume editor. Periksa hasil dengan pengeras suara ponsel. Matikan trek saat jeda hening.

## Penyuntingan

1. Susun VO per nomor shot. Pertahankan jeda pengakuan Alya.
2. Sesuaikan batas gambar dengan rekaman aktual. Hindari mempercepat dialog emosional.
3. Pasang SFX dari 007 dan musik dari 008 pada trek terpisah. Putus musik tepat pada kata “Mamane” di shot 075.
4. Periksa agar puncak suara tidak pecah dan dialog tetap jelas. Ekspor 9:16 tanpa caption, subtitle, hard text atau watermark.''')
write(4,imgs);write(5,video)
vo='Pertahankan satu suara tetap per tokoh. Nomor berikut adalah urutan rekaman per karakter.\n'
for w,p in [('Alya','Young Malang woman, 18. Soft medhok Arekan. Start with teasing disbelief, then a shaky intimate confession. Read the notebook slowly. Gain confidence when discussing your own choice.'),('Rima','Bright 18-year-old Surabaya voice. Fast playful rhythm, respectful around adults. Slow down on family finances. Build a beat before the spicy punchline.'),('Ayah','Warm low male voice, 48, Malang. Gentle dry humor. Mention Rima’s mother casually. Pause, then admit your slip in a sheepish whisper.'),('Mas Cilok','Male Malang street vendor in his thirties. Project over the queue. Deliver jokes deadpan. Soften into nostalgia, then call out a heartfelt farewell.')]:
 vo+=f'\n## {w}\n\n~~~text\n{p} Preserve the exact Indonesian and Javanese dialogue. Clean, dry voice only.\n~~~\n\nShot '+', '.join(x[0] for x in data if x[3]==w)+'\n'
write(6,vo);write(7,fxs);write(8,bg+'\nPada shot 075 putus musik saat Ayah menyebut Mama Rima. Biarkan 076 tanpa musik hingga layar hitam.')
with zipfile.ZipFile('Scene14_v2_19122026.zip','w',8) as z:
 for a in d.rglob('*'):
  if a.is_file(): z.write(a,a.relative_to(d))
with zipfile.ZipFile('Scene14_v2_19122026.zip') as z:assert len(z.namelist())==84 and not z.testzip()
