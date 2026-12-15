# Trending Berita Indonesia & Dunia

![version](https://img.shields.io/badge/version-1.0.0-111111) ![developer](https://img.shields.io/badge/developer-SAQEEF.Tech%C2%AE-ffe600)

Dashboard harian berbentuk jaringan (*network spider*) yang menunjukkan topik berita paling ramai di Indonesia dan dunia, dengan sorotan **Politik & Kebijakan**, **Ekonomi & Pasar**, serta **Energi, Migas & EPC**.

Dikembangkan oleh **SAQEEF.Tech®** · Version **1.0.0**

## Isi repo

| Path | Fungsi |
|---|---|
| `index.html` | Halaman dashboard (D3.js). Membaca `data.json` dari folder yang sama. Tidak perlu diubah setiap hari. |
| `data.json` | Snapshot terbaru (format versi 2): topik, artikel sumber, skor, kaitan, radar energi/EPC, metrik pasar. Diganti setiap hari. |
| `data/archive/` | Arsip snapshot per tanggal (`YYYY-MM-DD.json`). |
| `scripts/validate.py` | Validasi `data.json` (struktur, id kaitan, rumus skor, URL). |
| `scripts/build_snapshot_*.py` | Script yang dipakai menyusun snapshot pada tanggal tersebut (judul hasil kurasi + perhitungan skor). |

## Menjalankan secara lokal

`index.html` memuat `data.json` lewat `fetch`, jadi harus dibuka melalui server, bukan langsung dari file:

```bash
python3 -m http.server 8000
# buka http://localhost:8000
```

## Publikasi lewat GitHub Pages

Settings → Pages → *Deploy from a branch* → `main` / root. Dashboard akan tersedia di `https://<username>.github.io/trending-berita-indonesia-dunia/`.

## Metode

Trending topik ditentukan dari **sumber**, bukan dari topik yang dicari lebih dulu.

1. **Jendela berita:** 00.00 WIB hari sebelumnya sampai waktu pengambilan.
2. **Daftar media tetap**, dibaca dengan cara yang sama setiap hari: Antara, Detik, Kompas, CNBC Indonesia, Kontan, Bisnis Indonesia, Tempo, Liputan6, CNN Indonesia, Kumparan, Katadata, Tirto, Republika, Al Jazeera, Bloomberg, Nikkei Asia, Reuters, AP, BBC. Media yang halamannya gagal dibaca diganti pencarian khusus situs per tanggal (tanpa kata kunci topik). Bila tetap gagal, dicatat `failed: true`.
3. **Pengelompokan:** judul yang membahas peristiwa sama digabung menjadi satu topik. Topik baru ditampilkan bila diberitakan minimal 2 media berbeda. Berita energi/migas/EPC yang baru dimuat 1 media masuk ke **radar**.
4. **Skor:**
   - sebaran = jumlah media / nilai tertinggi hari itu
   - volume = jumlah artikel / nilai tertinggi hari itu
   - populer = jumlah daftar Terpopuler/Trending yang memuat topik / jumlah daftar populer yang berhasil dibaca
   - total = 0,60 × sebaran + 0,25 × volume + 0,15 × populer
   - bobot `w` = round(1 + 9 × total, 1)
5. **Kaitan:** `co` = artikel yang membahas dua topik sekaligus (bobot min(3, 1+n)); `entity` = topik berbagi aktor/entitas (bobot 1).
6. **Metrik:** rupiah spot, IHSG, Brent, BI-Rate dari angka penutupan terbaru media arus utama, dengan tautan sumber.

## Pembaruan harian

1. Susun `data.json` baru (format sama).
2. `python3 scripts/validate.py data.json`
3. Salin ke `data/archive/<tanggal>.json`.
4. Commit dan push: `git commit -am "Snapshot <tanggal>" && git push`.

## Batasan

Pengelompokan judul dilakukan oleh AI dan bisa keliru. Periksa artikel asli sebelum mengambil keputusan penting.

## Versi

Lihat [CHANGELOG.md](CHANGELOG.md). Versi aplikasi tertera di catatan kaki dashboard; tanggal data dibaca otomatis dari `data.json`.

---

© 2026 SAQEEF.Tech®
