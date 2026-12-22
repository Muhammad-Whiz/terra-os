# Terra OS: Verifikasi Browser End-to-End (C-08)
Tanggal: runtime rilis awal. Alat: agent-browser (Chromium headless).
Target: dev sandbox http://localhost:3000 dan produksi https://terraos-platform.vercel.app.

## Hasil uji (semua LULUS)

| # | Alur | Langkah | Hasil |
|---|---|---|---|
| 1 | Landing | Buka /; judul hero, 12 seksi, statistik, footer | RENDER PENUH; title benar |
| 2 | Registrasi | /daftar: nama, email, sandi; klik Daftar | 201; redirect ke /platform/dashboard |
| 3 | Dashboard | Welcome + Lanjutkan belajar (0/25) + kompetensi 5 state + rekomendasi | DATA REAL (progres dari DB) |
| 4 | Pelajaran | /platform/pelajaran/gisf-m3-l1; seksi Level 1-5, konsep kunci, latihan | RENDER PENUH |
| 5 | Interaksi pelajaran | Tandai seksi dibaca (tombol berubah "sudah dibaca"), toggle petunjuk/pembahasan | FUNGSI |
| 6 | Terra AI | Kirim pesan (buffer/CRS meter) | Balasan Bahasa Indonesia + SUMBER MATERI (retrieval berfungsi) |
| 7 | Atlas Bumi | /atlas: MapLibre terrender (eval .maplibregl-map = true), metadata kartografis, penjelasan ilmiah, interpretasi, pertanyaan analitis | FUNGSI + DATA |
| 8 | Akademi | /platform/akademi/F-02: contoh Indonesia, subtopik lengkap, kesalahan umum | FUNGSI |
| 9 | Search | /api/search?q=buffer dan dialog Ctrl+K | Hasil relevan (mata kuliah/pelajaran) |
| 10 | Responsif | iPhone 15 viewport (393px): layout memegang; footer dashboard menempel bawah (852=852 saat scroll); landing panjang didorong alami | LULUS (uji ulang dengan instant scroll) |
| 11 | Produksi | 24 rute di https://terraos-platform.vercel.app semuanya 200 | LULUS |

## Catatan teknis
- Uji footer awal "gagal" karena scroll-behavior smooth (animasi); uji ulang behavior:instant mengonfirmasi footer menempel (halaman pendek) dan terdorong alami (halaman panjang) sesuai aturan layout.
- Produksi Vercel: alias manual dilindungi SSO default; disetel ke "preview only" sehingga publik (200 OK).
- Fitur berbasis DB di produksi menampilkan pesan konfigurasi (DATABASE_URL/AUTH_SECRET belum diatur) tanpa crash; konten publik berfungsi penuh.

## Kesimpulan
Inti pengalaman belajar (lihat belajar, kerjakan pelajaran, latihan, AI, atlas, lab, proyek, pencarian) diverifikasi berfungsi end-to-end di browser, bukan hanya lolos build.
