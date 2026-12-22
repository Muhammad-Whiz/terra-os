# Terra OS: Arsitektur

## Gambaran
Monolit modular Next.js 16 (App Router, TypeScript strict) yang dibangun agar dapat berkembang menjadi infrastruktur institusional tanpa migrasi total.

```
src/
  app/            landing publik + area belajar + API routes (bukan server action)
  components/     ui (shadcn), platform (shell/nav), shared (peta, diagram, form)
  lib/            auth, db, content corpus, ai (provider+RAG), utils
content/
  machine-readable/   ingesti riset (123 subjek, 4002 subtopik, glosarium, biblio)
  curated/            pathways, lessons (25), labs, datasets, projects, assessments,
                      competencies, atlas, opportunities, challenges, modules_id (123)
prisma/           schema SQLite dev; skema postgres siap untuk Supabase
EARTH_COMMONS_ACADEMY/   arsip fasa 11 (dokumentasi, QA, register progres)
docs/             research, architecture, database, deployment, development
```

## Keputusan utama
1. **Konten = korpus data berversi** (content/): read-only, dapat di-ISR, hemat bandwidth, tetap utuh tanpa database. Data pengguna = database. Dokumentasi: TECHNOLOGY_DECISIONS.md.
2. **DB**: Prisma. Dev sandbox SQLite; produksi PostgreSQL/Supabase (skema postgres + RLS doc disediakan). Semua operasi data pengguna lewat API routes server-side.
3. **Auth**: kredensial (bcrypt+JWT httpOnly). Peran server-side (STUDENT/EDITOR/REVIEWER/ADMIN) diverifikasi di API, bukan hanya UI.
4. **AI**: abstraksi penyedia (z-ai runtime, Gemini/Groq/Cerebras/OpenRouter via env). RAG dari korpus terkurasi; keluaran disanitasi tanpa em dash; rate limit 12 pesan/5 menit; log penggunaan; inti belajar berjalan tanpa AI.
5. **Peta**: MapLibre lazy-load (tidak pernah memblokir konten), tile raster resmi beratribusi; prinsip hemat bandwidth (§25).
