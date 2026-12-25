# Alya Kuliah

[Baca cerita lengkap per seri](story/README.md) · [Panduan agen AI](agent/START_HERE.md)

Serial Alya dan Rima di Universitas Widya Gama Malang. Bahan produksi berbahasa Indonesia dan Jawa Timuran.

**Akses cepat** · [Cerita](story/README.md) · [Dashboard Scene 14](scene14/dashboard/) · [Storyboard 76 shot](scene14/v2/004_scene14_v2_images_19122026.md) · [Klip tanpa audio](awal/klip) · [Inventaris](inventaris.csv) · [Panduan arsip](ASET.md)

| Folder | Isi |
|---|---|
| [Karakter](karakter) | Alya, Rima, Ayah dan Mas Cilok, masing-masing 12 panel |
| [Seri awal](awal) | Animatik, storyboard, subtitle, naskah dan paket edit |
| [Audio](audio) | Rekaman AlyaKuliah dan musik instrumental |
| [Scene 13](scene13) | Pertemuan dengan Rima, 15 klip dalam [1 file Markdown](scene13/Klip_Scene13_20122026.md). Versi PDF sebelumnya di arsip |
| [Scene 14](scene14) | Cilok disik, Rek! 32 klip dalam [1 file Markdown](scene14/Klip_Scene14_20122026.md). Versi awal dan [versi 76 shot](scene14/v2) |
| [Thumbnail](thumbnail) | Seri awal, 13, 14 dan varian kampus |
| [Referensi](referensi) | Foto kampus |
| [Naskah](naskah) | Dialog dan arahan produksi per adegan |

## Metadata publikasi YouTube

- [Episode 14 dan Episode 21 — judul, deskripsi, hashtags, tags, dan komentar tersemat](youtube/001_episode14_21_metadata_22122026.md).

## Pembaruan produksi dan kontinuitas

- [Scene 21](story/021_scene21_story_20122026.md) adalah kelanjutan langsung Scene 14, tanpa lompatan waktu.
- [Scene 22a–22c](story/README.md#pengembangan-sementara) adalah konsep sementara; Scene 15–20 ditahan dari urutan tayang.
- [Scene 14 POV Alya · Landscape 16:9](scene14/alya-landscape/) — animatik 05:42,28, storyboard 97 shot, VO, thumbnail dan metadata YouTube.
- [Catatan kontinuitas](story/023_scene21_22abc_kontinuitas_20122026.md) dan [status agen](agent/state.json) memuat arahan terbaru.

## Memulihkan file besar

Unduh seluruh repo dan ekstrak ZIP GitHub atau lakukan git clone. Dari direktori utama, jalankan `python gabung.py` (Windows juga bisa memakai `py gabung.py`). Gunakan Python 3.8 atau lebih baru. Skrip memeriksa SHA-256 setiap bagian dan hasil akhir dengan [manifest](manifest.json). Tidak perlu paket tambahan. File yang sudah ada dan berbeda tidak ditimpa.

Hasilnya adalah video `awal/Alya_Sinkron.mp4`, PDF dan HTML Scene 13, dua revisi PDF sebelumnya, serta `scene14/v2/Scene14_v2.pdf`. Bagian .part tidak dapat diputar sendiri.

## Aset siap pakai

- [Scene 14 V2](scene14/v2) memuat delapan dokumen produksi, 76 PNG per shot dan empat lembar storyboard. Nomor shot menghubungkan [dialog](scene14/v2/001_scene14_v2_dialog_19122026.md), [TTS](scene14/v2/002_scene14_v2_tts_19122026.md), [ilustrasi](scene14/v2/004_scene14_v2_images_19122026.md) dan [video](scene14/v2/005_scene14_v2_video_19122026.md).
- [Scene 13](scene13/Scene13.zip) dan [Scene 14 awal](scene14/Produksi14.zip) menyediakan ilustrasi per panel dan prompt. Durasi keduanya masih berupa rancangan.
- [Materi edit awal](awal/Alya_Edit.zip) dan [timeline sinkron](awal/Alya_Timeline.zip) berisi panel, naskah, audio dan subtitle. Untuk 42 potongan visual, ikuti urutan dalam [daftar klip](awal/klip/list) dan [timeline](awal/Timeline.csv).
- [Skrip produksi](skrip) dan [pratinjau pemeriksaan](kontrol) disimpan terpisah dari hasil akhir.

## Memulihkan seluruh workspace produksi

Jalankan `python pulihkan.py` dari salinan lengkap repo dengan Python 3.9 atau lebih baru. Di Windows bisa memakai `py pulihkan.py`. Skrip ini juga menjalankan penggabungan file besar. Siapkan sekitar 1,5 GB ruang kosong setelah mengunduh repo.

Hasil tersedia di `hasil_workspace/`. Skrip memverifikasi 432 jalur terhadap [inventaris](inventaris.csv), termasuk salinan identik dan file perantara. Jika suatu file lokal sudah berubah, proses berhenti untuk melindungi perubahan Anda. Lihat [panduan arsip](ASET.md).

## Scene 21

[Storyboard dan VO A–F](scene21/README.md) · Versi 011, 156 potongan visual, 08:45,07.

## Shared Universe · 24 Desember 2026
Satu kronologi bersama FSTI UWG, bukan timeline paralel. Scene 14 Bayu/Alya/Rima adalah H0 yang sama; Scene 21 langsung setelahnya. Laras, Bayu, Dimas dan tokoh terkait memiliki cerita masing-masing. Alya/Rima calon maba 2026; Dimas kelas XII SMK RPL. Gunakan satu event ID dan POV yang sesuai. Penonton hanya mengetahui info yang sudah ditayangkan; Scene 15–20 tetap ditahan, Scene 22a–22c placeholder. Riwayat orang tua dan reveal terkait tidak untuk publikasi sebelum persetujuan kreator. Dokumen induk tersedia dalam repository produksi privat bagi agent berizin ([indeks shared universe](https://github.com/sistekinuwg/micro-drama-fsti-uwg/blob/main/universe/README.md)); jangan menyalin arsip privat ke repo ini. Status VO/visual lama tidak berubah.
