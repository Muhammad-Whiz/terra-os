# Skema Database

Prisma schema di prisma/schema.prisma (SQLite dev). Produksi Supabase Postgres:
1. `cp prisma/schema.postgres.prisma prisma/schema.prisma` (atau ganti provider ke "postgresql")
2. Set DATABASE_URL ke connection string Supabase.
3. `bun run db:push` lalu `bun run db:generate`.

## Domain
- Identitas: User (role server-side), Profile, UserPreferences
- Belajar: PathwayProgress, LessonProgress (seksi dibaca, status)
- Asesmen: AssessmentAttempt (jawaban + gap analysis JSON)
- Praktik: ProjectSubmission, ExerciseSubmission, ChallengeSubmission
- Pengetahuan: Note, Bookmark
- Portofolio: PortfolioItem (visibilitas PRIVATE/UNLISTED/PUBLIC)
- AI: AiSession, AiMessage (sumber jawaban), AiUsageLog
- CMS: ContentItem (DRAFT>REVIEW>APPROVED>PUBLISHED, versi, verifikasi)

## RLS
Saat memakai Supabase: aktifkan RLS pada semua tabel pengguna; kebijakan pada docs/database/RLS_POLICIES.md. Service role key hanya server-side, tidak pernah ke browser.
