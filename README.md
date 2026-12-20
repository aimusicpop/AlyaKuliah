# Alya Kuliah

[Baca cerita lengkap per seri](story/README.md)

Serial Alya dan Rima di Universitas Widya Gama Malang. Bahan produksi berbahasa Indonesia dan Jawa Timuran.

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

## Memulihkan file besar

Unduh seluruh repo dan ekstrak ZIP GitHub atau lakukan git clone. Dari direktori utama, jalankan `python gabung.py` (Windows juga bisa memakai `py gabung.py`). Gunakan Python 3.8 atau lebih baru. Skrip memeriksa SHA-256 setiap bagian dan hasil akhir dengan [manifest](manifest.json). Tidak perlu paket tambahan. File yang sudah ada dan berbeda tidak ditimpa.

Hasilnya adalah video `awal/Alya_Sinkron.mp4`, PDF dan HTML Scene 13, dua revisi PDF sebelumnya, serta `scene14/v2/Scene14_v2.pdf`. Bagian .part tidak dapat diputar sendiri.

## Panel dan prompt

Paket ZIP per adegan menyimpan gambar individual. Ekstrak [paket Scene 14 V2](scene14/v2/Scene14_v2_19122026.zip) ke folder tersendiri, lalu buka Markdown di dalamnya agar tautan relatif ke folder images berfungsi. Gunakan cara serupa untuk [Scene 13](scene13/Scene13.zip) dan [Scene 14](scene14/Produksi14.zip).

Durasi shot untuk Scene 13 dan 14 masih berupa rancangan. Instruksi musik, efek dan dialog TTS di kedua adegan adalah panduan produksi.
