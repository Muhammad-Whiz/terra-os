# Kebijakan RLS (Supabase Postgres)

Semua tabel memakai kolom user_id. Kebijakan dasar:
- Pengguna boleh SELECT/UPDATE/DELETE baris dengan auth.uid() = user_id.
- PortfolioItem: PUBLIC/UNLISTED terbaca semua; PRIVATE hanya pemilik.
- Note, Bookmark, LessonProgress, AssessmentAttempt: hanya pemilik.
- ContentItem: SELECT publik untuk status PUBLISHED; tulis sesuai peran (via API server, service-role, bukan klien).
- Profil: PUBLIC slug terbaca semua; baris pribadi hanya pemilik.

Di implementasi API saat ini, penegakan dilakukan server-side di route handler
(Prisma dengan koneksi server): klien tidak pernah memegang kunci service-role.
Saat bermigrasi ke Supabase client, terapkan SQL policy di atas lalu rapikan
akses klien anon sesuai policy.
