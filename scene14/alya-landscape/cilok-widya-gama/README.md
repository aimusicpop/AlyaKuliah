# Cilok Widya Gama · paket YouTube dan caption (Scene 14, 16:9)

![Thumbnail Cilok Widya Gama](Thumbnail_Cilok_Widya_Gama.jpg)

| File | Isi |
|---|---|
| [Thumbnail_Cilok_Widya_Gama.jpg](Thumbnail_Cilok_Widya_Gama.jpg) | Thumbnail 1280 × 720 |
| [YouTube_Description_Cilok_Widya_Gama.md](YouTube_Description_Cilok_Widya_Gama.md) | Tiga pilihan judul, deskripsi dengan 19 chapter, hashtag dan 25 tag |
| [Scene14_Cilok_Disik_Rek_ID.srt](Scene14_Cilok_Disik_Rek_ID.srt) | Subtitle Bahasa Indonesia, 97 baris, satu per shot |
| [Alya14_Landscape_timing_caption.json](Alya14_Landscape_timing_caption.json) | Timing per shot (frame, 25 fps), gerak kamera, caption dan arahan visual |
| [remotion](remotion) | Source proyek Remotion 1920 × 1080 dengan caption |

Caption adalah terjemahan petikan VO per shot dari storyboard, bukan transkrip kata per kata.

## Menjalankan proyek Remotion

Source ini belum menyertakan gambar dan audio, karena sudah ada di folder induk. Dari folder `remotion`:

1. Ekstrak `Alya14_Landscape.zip` (hasil `python gabung.py`). Salin 97 gambar sesuai urutan ke `public/shots/img-000.jpg` sampai `img-096.jpg`.
2. Salin `../Alya14_Epic.mp3` ke `public/vo.mp3`.
3. `npm i`, lalu `npm run dev` atau `npm run render`.

Proyek ini belum pernah dijalankan di Remotion. MP4 yang sudah dirender memakai pipeline lain dengan timing yang sama.
