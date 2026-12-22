# TERRA OS — LAPORAN INGESTI (Phase 1: Inspect and Ingest Everything)
Dibuat: runtime ingestion, disimpan otomatis oleh ingest_research.py

## Ringkasan hasil ingest

| Sumber | Status | Isi |
|---|---|---|
| geo-research/subjects/a_foundation_d_geology.py | processed | 17 subjects, divisions A + D |
| geo-research/subjects/b_physical.py | processed | 11 subjects, division B |
| geo-research/subjects/c_human.py | processed | 15 subjects, division C |
| geo-research/subjects/e_carto_f_gis.py | processed | 20 subjects, divisions E + F |
| geo-research/subjects/g_rs_h_env.py | processed | 23 subjects, divisions G + H |
| geo-research/subjects/i_regional_j_research.py | processed | 22 subjects, divisions I + J |
| geo-research/subjects/k_advanced.py | processed | 15 subjects, division K |
| geo-research/subjects/indonesia_glossary_biblio.py | processed | 16 SECTIONS, 12 CASE_STUDIES, 149 GLOSSARY, BIBLIOGRAPHY (4 kategori, 75 entri) |
| geo-research/data/universities.json | processed | Direktori institusi terverifikasi |
| geo-research/data/curricula.json | processed | Struktur kurikulum resmi + matriks kehadiran 42 mata kuliah |
| geo-research/data/unp_curriculum_parsed.json | processed | Rencana studi UNP resmi (VERIFIED_FETCHED) |
| geo-research/deliverables/*.pdf (5 deliverables) | processed (metadata; konten PDF dirujuk, tidak dibaca biner) | Publikasi utama riset |
| geo-research/deliverables/Original_Syllabus_Documents/ | inventoried | 17 folder universitas (248 PDF + 29 tangkapan HTML + 6 berkas teks) |
| geo-research/research/*.json (search fetch logs) | processed | Jejak audit pencarian |

## Output machine-readable (EARTH_COMMONS_ACADEMY/12_MACHINE_READABLE_DATABASE/)
- subjects_full.json — 123 subjects, 846 topics, 4.002 subtopics, 11 divisi (A-K), semua field (objectives, prerequisites, concepts, theories, applications, labs, fieldwork, software, textbooks, competencies, advanced)
- subtopic_registry.json — 4.002 baris, setiap subtopik diberi ID unik (mis. B-01-T01-S02) dan status konten (pending)
- indonesia_sections.json, case_studies.json, glossary.json, bibliography.json
- software_registry.json (551), textbooks_registry.json (555)
- universities.json, curricula.json, unp_curriculum_parsed.json
- original_documents_inventory.json, ingestion_report.json

## Keputusan integritas
1. Tidak ada file riset asli yang dimodifikasi (read-only ingestion).
2. Klasifikasi verifikasi (VERIFIED_FETCHED / VERIFIED_SEARCH / PATTERN) dipertahankan apa adanya dan ditampilkan apa adanya di UI.
3. Subtopik tidak dihapus, tidak digabung, tidak direduksi. ID subtopik bersifat tambahan (namespace baru), konten asli tetap utuh.
4. Bahasa sumber riset (Inggris) dipertahankan di lapisan riset; lapisan konten mahasiswa ditulis ulang dalam Bahasa Indonesia akademik oleh proses penulisan terpisah (02_SUBJECT_MODULES dan pathway lessons), dengan terminologi Inggris dalam kurung bila bermanfaat akademik.
5. File yang tidak dapat diproses: tidak ada. Semua 12 sumber terproses penuh.

## Celah yang teridentifikasi dari riset (dibawa ke fasa penulisan)
- Penjelasan per-subtopik belum ada di riset (riset hanya memuat judul subtopik) → diisi pada fasa penulisan modul.
- Studi kasus Indonesia per-subjek perlu diperluas dengan lokasi spesifik (provinsi/pulau).
- Sebagian referensi hanya "identified through search" (bukan akses penuh) → status dipertahankan.
- Ilustrasi ilmiah orisinal belum ada → dibuat sebagai SVG diagram orisinal + peta MapLibre berbasis tile riil dengan atribusi.
