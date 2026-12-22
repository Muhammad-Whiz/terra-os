# TERRA OS
**Platform Belajar Geospasial Indonesia**
*Dari silabus universitas menuju kompetensi geospasial nyata.*

Terra OS adalah lingkungan belajar geografi, GIS, penginderaan jauh, dan sains kebumian
untuk mahasiswa di seluruh Indonesia: 123 mata kuliah terstruktur (11 divisi akademik),
4.002 subtopik dengan penjelasan pengajaran dalam Bahasa Indonesia akademik, 8 jalur
kompetensi, 10 praktikum QGIS terpandu, 12 dataset resmi terkurasi dengan MapLibre,
8 proyek terapan ber-rubrik, diagnostik celah pengetahuan, portofolio, peluang, tantangan
komunitas, dan Terra AI (RAG dari materi terkurasi, 6 mode, fallback elegan).

## Mulai cepat (dev)
```bash
bun install
bun run db:push
bun run dev      # http://localhost:3000
bun run lint
```

## Stack
Next.js 16 (App Router) + TypeScript + Tailwind 4 + shadcn/ui + Prisma
(SQLite dev / PostgreSQL-Supabase prod) + MapLibre + bcrypt/JWT auth + z-ai/LLM provider abstraction.

## Konten
- `content/machine-readable/`: ingesti riset (verifikasi dipertahankan: VERIFIED_FETCHED / VERIFIED_SEARCH / PATTERN).
- `content/curated/`: jalur, pelajaran (Levels 1-5), lab, dataset, proyek, assessment, kompetensi, atlas, modul Bahasa Indonesia.
- `EARTH_COMMONS_ACADEMY/`: arsip fasa 11: dokumentasi, cakupan QA, register progres (CHECKPOINT.md).
- `docs/`: arsitektur, skema DB + RLS, riset, deployment, roadmap.

## Integritas ilmiah
Tidak ada referensi, URL, atau data yang difabrikasi. Peta riil beratribusi (OSM, BIG, Copernicus, USGS),
diagram ilustratif ditandai jelas. Konten mahasiswa bebas em dash. Status verifikasi sumber selalu ditampilkan.

## Deployment
Dokumen: docs/deployment/DEPLOYMENT.md dan ENVIRONMENT_VARIABLES.md.
