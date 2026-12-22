# Deployment

Target: https://terraos.vercel.app/

## Proses
1. Push ke GitHub (repo privat terra-os).
2. `vercel` CLI dengan token: proyek `terraos` di-link, deploy --prod.
3. Build Vercel menjalankan `next build` (tidak memerlukan DB pada build karena konten dari file dan route DB di-guard).

## Konfigurasi
- Tanpa kredensial: seluruh konten publik berfungsi (landing, kurikulum, akademi, atlas, lab, dataset, proyek, glosarium, perpustakaan). Fitur pengguna (login/progres/portofolio/AI) menampilkan pesan konfigurasi, tidak crash.
- Tambah kredensial untuk memurnikan fungsi (ENVIRONMENT_VARIABLES.md), lalu:
  - DATABASE_URL (Supabase Postgres) -> jalankan skema postgres + db push.
  - AUTH_SECRET -> sesi login aman.
  - AI_PROVIDER key -> Terra AI aktif penuh.


## Status aktual (rilis Batch C-1, 2026-11-22)
- Produksi AKTIF: https://terraos-liard.vercel.app/ (alias otomatis proyek terraos) dan https://terraos-platform.vercel.app/ (alias manual, diarahkan ulang ke deployment terbaru terraos-h6rnojuy3).
- Verifikasi pasca-rilis: 53/53 pelajaran pathway berstatus 200; 16 rute utama berstatus 200 (kurikulum, glosarium, atlas, indonesia, perpustakaan, visual, dashboard, akademi, program, lab, proyek, peluang, kompetensi, tantangan, data, api/search).
- Perbaikan penting: pathways.json kini mendaftarkan SEMUA pelajaran (l1 dan l2) per modul; sebelumnya hanya l1 sehingga pelajaran l2 mengalami 404 di produksi.
- 170 em dash dibersihkan dari 5 berkas data aplikasi yang ditampilkan ke mahasiswa (content/machine-readable/*); berkas riset asli di geo-research/ tidak disentuh.
- .env tidak lagi dilacak git (git rm --cached); nilai isinya hanya DATABASE_URL lokal.
- Proyek Vercel liar "my-project" (hasil deploy tanpa link) telah dihapus; akun kini hanya berisi proyek terraos.
- Alias https://terraos.vercel.app/ DAN https://terra-os.vercel.app/ TERSEDIA-NAMA di akun Vercel lain (klaim global, token ini tidak punya akses). Solusi bagi pemilik akun: hapus/lepas nama pada proyek lama yang memegang nama tersebut, lalu jalankan: `vercel alias <url-produksi> terraos.vercel.app`.
- Deployment Protection telah diset ke "preview only" sehingga alias manual publik.
- Fitur akun/progres/AI di Vercel menampilkan pesan konfigurasi sampai DATABASE_URL (Supabase) dan AUTH_SECRET diatur; konten publik seluruhnya berfungsi.
- Repo GitHub privat: Muhammad-Whiz/terra-os (branch main).
