# Cilok Widya Gama · paket YouTube dan caption (Scene 14, 16:9)

![Thumbnail Cilok Widya Gama](Thumbnail_Cilok_Widya_Gama.jpg)

| File | Isi |
|---|---|
| [Thumbnail_Cilok_Widya_Gama.jpg](Thumbnail_Cilok_Widya_Gama.jpg) | Thumbnail 1280 × 720 |
| [YouTube_Description_Cilok_Widya_Gama.md](YouTube_Description_Cilok_Widya_Gama.md) | Tiga pilihan judul, deskripsi dengan 19 chapter, hashtag dan 25 tag |
| [Scene14_Cilok_Disik_Rek_ID.srt](Scene14_Cilok_Disik_Rek_ID.srt) | Subtitle Bahasa Indonesia, 97 baris, satu per shot |
| [Alya14_Landscape_timing_caption.json](Alya14_Landscape_timing_caption.json) | Timing per shot (frame, 25 fps), gerak kamera, caption dan arahan visual |
| [remotion](remotion) | Proyek Remotion 1920 × 1080 dengan caption, 97 gambar shot dan VO |

Caption adalah terjemahan petikan VO per shot dari storyboard, bukan transkrip kata per kata.

## Menjalankan proyek Remotion

Proyek sudah lengkap. Folder `remotion/public` berisi `vo.mp3` (VO Epic), `Scene14_Cilok_Disik_Rek_ID.srt` dan 97 gambar shot `shots/img-000.jpg` sampai `img-096.jpg` (1920 × 1080, urutan sama dengan [timing](Alya14_Landscape_timing_caption.json)). Dari folder `remotion`:

1. `npm i`
2. `npm run dev` untuk pratinjau, atau `npm run render` untuk MP4.

Caption bisa dimatikan lewat prop `showCaptions: false` di Studio.

Video hasil render tidak disimpan di folder ini. Proyek ini belum pernah dijalankan di Remotion. MP4 yang sudah dirender memakai pipeline lain dengan timing yang sama.
