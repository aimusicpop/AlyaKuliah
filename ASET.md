# Panduan arsip produksi

Snapshot proyek berisi 432 jalur dengan 389 isi unik. Ruang kerja layanan dan konfigurasi internal tidak termasuk. [Inventaris](inventaris.csv) memberi jalur asli, ukuran byte, SHA-256 dan lokasi di dalam repo. Jalur dengan isi identik dapat menunjuk ke sumber yang sama.

| Penanda | Cara membaca |
|---|---|
| Jalur biasa | File langsung dalam repo, atau hasil penggabungan yang terdaftar di [manifest](manifest.json) |
| `arsip.zip!nama` | Anggota di dalam ZIP, diekstrak otomatis oleh [pulihkan.py](pulihkan.py) |
| `@visual` | Video tanpa audio yang dipulihkan dari 42 klip dengan indeks [potongan.json](awal/klip/potongan.json) |

## Struktur penyimpanan

- [Frame](awal/frame) berisi 64 gambar animatik, dibagi menjadi empat ZIP menurut nomor frame asli, mulai 00.
- [Klip](awal/klip) memuat s0 sampai s41. Indeks biner menyimpan urutan byte dan bagian kontainer MP4 untuk menyusun ulang visual.mp4 tanpa enkode ulang atau FFmpeg.
- [Kontrol](kontrol) memuat pratinjau gambar, render pemeriksaan dan hasil ekstraksi teks.
- [Skrip](skrip) berisi salinan sumber sesuai tahap produksi. Untuk menyunting skrip lama, pulihkan struktur aslinya dahulu dan gunakan salinan kerja terpisah. Beberapa skrip generasi memakai nama hasil yang sama dan bergantung pada pustaka, font atau aplikasi lokal.
- [Story](story) disusun langsung di GitHub. File tambahan repo seperti dokumentasi dan alat pemulihan tetap berada di luar snapshot workspace asli.

Simpan seluruh file .part bersama manifest di jalur semula agar verifikasi berjalan. Pemulihan tidak mengunggah data atau menjalankan skrip render.
