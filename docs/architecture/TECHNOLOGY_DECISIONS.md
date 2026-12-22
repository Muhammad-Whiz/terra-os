# Keputusan Teknologi

| Keputusan | Alasan | Alternatif ditolak |
|---|---|---|
| Next.js 16 App Router + TS | stack wajib proyek; RSC hemat payload | SPA penuh (payload besar, buruk untuk bandwith Indonesia) |
| Korpus konten sebagai JSON berversi | konten ilmiah bersifat publikasi statis; cepat, dapat diaudit, berjalan tanpa DB di Vercel sebelum Supabase aktif | konten di DB sejak hari 1 (menghalangi deploy awal tanpa kredensial DB) |
| Prisma + SQLite dev / Postgres prod | sandbox tanpa Postgres; jalur Supabase terdokumentasi | Supabase langsung (butuh kredensial yang belum tersedia) |
| bcrypt+JWT cookie, bukan OAuth | tanpa kredensial penyedia OAuth; tidak ada tombol OAuth palsu | OAuth palsu (dilarang §8) |
| MapLibre + tile raster resmi | ringan, atribusi jelas, tanpa API key | tiles tak resmi / GLjs berat otomatis |
| AI provider abstraction | tidak terkunci satu penyedia; fallback jelas | terkunci satu vendor |
| Em dash disanitasi di loader | riset asli (Inggris) memuat em dash; konten mahasiswa tidak boleh; riset asli tidak diubah | mengubah file riset asli |
