import json

# ---------- Load verified data ----------
unp = json.load(open('/home/z/my-project/geo-research/data/unp_curriculum_parsed.json'))
fetches = json.load(open('/home/z/my-project/geo-research/research/page_fetches.json'))
univ = json.load(open('/home/z/my-project/geo-research/data/universities.json'))

def clean(x):
    return ' '.join(str(x).replace('&#160;', ' ').replace('&amp;', '&').split())

# ---------- UNP structured plan (VERIFIED_FETCHED) ----------
unp_plan = {"university": "Universitas Negeri Padang (S1 Geografi, FIS)",
            "verification": "VERIFIED_FETCHED",
            "source": "http://geografi.fis.unp.ac.id/index.php/kurikulum-geografi",
            "curriculum_years": ["2017", "2019", "2020"],
            "semesters": {}}
for sem, courses in unp.items():
    rows = []
    for c in courses:
        nm = clean(c['name'])
        # strip trailing english translation if present in parentheses
        nm_id = nm.split(' ( ')[0].strip()
        rows.append({"code": c['code'], "name": nm, "sks": c['sks']})
    unp_plan["semesters"][sem] = rows

# ---------- UNNES course list (VERIFIED_FETCHED, names + SKS) ----------
def extract_unnes(text):
    # pattern: CourseName SKS Model
    out = []
    seen = set()
    idx = text.find('Daftar Mata Kuliah')
    chunk = text[idx:idx+15000]
    import re
    # Indonesian name followed by SKS then 'Teori' / 'Praktek' markers
    pattern = re.compile(r'([A-Za-z][A-Za-z0-9\-\(\) ,\.]+?)\s+(\d)\s+(Teori|Praktek|Teori-Praktek)\s')
    for m in pattern.finditer(chunk):
        nm = clean(m.group(1)).strip(' .,')
        # strip the repeated program-name prefix ("Geografi ") captured from the page's prodi column
        if nm.lower().startswith('geografi ') and not nm.lower().startswith('geografi regional'):
            nm = nm[len('geografi '):].strip()
        if 2 <= len(nm) <= 60 and not nm.isdigit():
            key = nm.lower()
            if key not in seen:
                seen.add(key)
                out.append({"name": nm, "sks": int(m.group(2))})
    return out

unnes_geo = extract_unnes(fetches['unnes_geografi']['text'])
unnes_pgeo = extract_unnes(fetches['unnes_pgeo']['text'])
# UNNES PG extra verified metadata (from official page fetch; course table truncated beyond 15000 chars)
unnes_pgeo_meta = {
    "verification": "VERIFIED_FETCHED (page fetched; course table truncated)",
    "source": "https://unnes.ac.id/pendidikan-geografi-s1",
    "accreditation": "Akreditasi UNGGUL, Nomor 755/SK/LAMDIK/Ak/S/VI/2025, berlaku hingga 04/06/2030",
    "degree": "Sarjana Pendidikan (S.Pd.)",
    "graduate_profiles": ["GP1 Pendidik Geografi", "GP2 Peneliti Pendidikan Geografi", "GP3 Edupreneur", "GP4 Geografer"],
    "semester_1_courses_from_search": [
        {"code": "25P01282", "name": "Introduction to Geography"},
        {"code": "25P01283", "name": "Geomorphology"},
        {"code": "25P01284", "name": "Geology"}
    ]
}

# ---------- UGM PW Semester 1 verified courses ----------
ugm_pw = {"university": "Universitas Gadjah Mada (S1 Pembangunan Wilayah, Fakultas Geografi)",
          "verification": "VERIFIED_FETCHED",
          "source": "https://pw.geo.ugm.ac.id/kurikulum-s1",
          "curriculum_year": "2022",
          "sks_note": "Minimum 144 SKS",
          "semester_1_verified": [
              {"name": "Kartografi", "sks": 2, "status": "Wajib IGI"},
              {"name": "Praktikum Kartografi", "sks": 1, "status": "Wajib IGI"},
              {"name": "Pengantar Geografi", "sks": 2, "status": "Wajib IGI"},
              {"name": "Geomorfologi", "sks": 2, "status": "Wajib IGI"},
              {"name": "Geografi Regional Indonesia", "sks": 2, "status": "Wajib IGI"},
              {"name": "Praktikum Geografi Regional Indonesia", "sks": 1, "status": "Wajib IGI"},
          ],
          "note": "Official page designates these as nationally compulsory (Wajib IGI) courses agreed by Ikatan Geograf Indonesia; full 8-semester structure continues on the same page."}

# ---------- ULM Semester 1 (VERIFIED_FETCHED) ----------
ulm_s1 = {"university": "Universitas Lambung Mangkurat (Geografi FISIP)",
          "verification": "VERIFIED_FETCHED",
          "source": "https://geografi.ulm.ac.id/kurikulum-2020-2",
          "semester_1_verified": ["Pengantar Lingkungan Lahan Basah", "Agama", "Pancasila", "Kartografi",
                                   "Geologi Umum", "Geografi Manusia", "Pengantar Sosiologi"],
          "note": "Official kurikulum 2020 page with course descriptions; distinctive wetland-introduction course reflects the regional environment of South Kalimantan."}

# ---------- ARCHETYPE PLANS (synthesized, clearly labeled) ----------
pendidikan_geografi_archetype = {
    "plan": "Archetype: S1 Pendidikan Geografi (teacher-education track)",
    "verification": "PATTERN - synthesized from verified national patterns across UNY, UPI, UM, UNP, UNNES, UNESA, UNM, UNG, UNTAN, UNIMED; NOT an official curriculum of any single university",
    "semesters": {
        "1": [
            {"name": "Pengantar Geografi", "sks": "2-3", "type": "prodi"},
            {"name": "Geologi Umum", "sks": "2-3", "type": "prodi"},
            {"name": "Kartografi Dasar", "sks": "2-3", "type": "prodi"},
            {"name": "Pengantar Ilmu Sosial / Sosiologi", "sks": "2", "type": "prodi"},
            {"name": "Pancasila", "sks": "2", "type": "MKWU"},
            {"name": "Bahasa Indonesia", "sks": "2", "type": "MKWU"},
            {"name": "Pendidikan Agama", "sks": "2-3", "type": "MKWU"},
            {"name": "Bahasa Inggris", "sks": "2", "type": "MKWU"},
            {"name": "Dasar-dasar Pendidikan / Pengantar Pendidikan", "sks": "2-3", "type": "kependidikan"}],
        "2": [
            {"name": "Geomorfologi", "sks": "2-3", "type": "prodi"},
            {"name": "Meteorologi dan Klimatologi", "sks": "2-3", "type": "prodi"},
            {"name": "Hidrologi", "sks": "2-3", "type": "prodi"},
            {"name": "Biogeografi", "sks": "2", "type": "prodi"},
            {"name": "Pendidikan Kewarganegaraan", "sks": "2", "type": "MKWU"},
            {"name": "Filosofi Ilmu / Dasar Filsafat", "sks": "2", "type": "institutional"},
            {"name": "Psikologi Pendidikan", "sks": "2-3", "type": "kependidikan"},
            {"name": "Statistika Dasar", "sks": "2-3", "type": "prodi"}],
        "3": [
            {"name": "Geografi Tanah", "sks": "3", "type": "prodi"},
            {"name": "Oseanografi", "sks": "2", "type": "prodi"},
            {"name": "Geografi Penduduk", "sks": "2", "type": "prodi"},
            {"name": "Kartografi Lanjut / Peta Tematik", "sks": "2-3", "type": "prodi"},
            {"name": "Geografi Ekonomi", "sks": "3", "type": "prodi"},
            {"name": "Teknologi Informasi (TIK)", "sks": "2", "type": "MKWU"},
            {"name": "Kurikulum dan Pembelajaran (IPS)", "sks": "2-3", "type": "kependidikan"}],
        "4": [
            {"name": "Penginderaan Jauh", "sks": "2-3", "type": "prodi"},
            {"name": "Fotogrametri", "sks": "2", "type": "prodi"},
            {"name": "Geografi Pedesaan", "sks": "2", "type": "prodi"},
            {"name": "Geografi Perkotaan", "sks": "2", "type": "prodi"},
            {"name": "Statistik Geografi / Statistik Inferensial", "sks": "2-3", "type": "prodi"},
            {"name": "Kuliah Kerja Lapangan / Eksekursi", "sks": "1-2", "type": "praktik"},
            {"name": "Strategi Belajar Mengajar / Media Pembelajaran Geografi", "sks": "2-3", "type": "kependidikan"}],
        "5": [
            {"name": "Sistem Informasi Geografis", "sks": "2-3", "type": "prodi"},
            {"name": "Geografi Politik", "sks": "2", "type": "prodi"},
            {"name": "Geografi Budaya / Sosial", "sks": "2", "type": "prodi"},
            {"name": "Geografi Regional Indonesia", "sks": "2-3", "type": "prodi"},
            {"name": "Metodologi Penelitian Geografi", "sks": "2-3", "type": "prodi"},
            {"name": "Geografi Pariwisata", "sks": "2", "type": "prodi"},
            {"name": "Kuliah Kerja Nyata (KKN)", "sks": "2-3", "type": "praktik"}],
        "6": [
            {"name": "Analisis Wilayah / Ilmu Wilayah", "sks": "2-3", "type": "prodi"},
            {"name": "Manajemen Bencana / Kebencanaan", "sks": "2", "type": "prodi"},
            {"name": "Kepemimpinan / Manajemen Pengembangan Diri", "sks": "2", "type": "kependidikan"},
            {"name": "Pengajaran Mikro / Micro Teaching", "sks": "2-3", "type": "kependidikan"},
            {"name": "Penelitian Tindakan Kelas", "sks": "2", "type": "kependidikan"},
            {"name": "Elektif prodi (mis. Geografi Transportasi, Lingkungan)", "sks": "2-4", "type": "pilihan"}],
        "7": [
            {"name": "Praktik Pengalaman Lapangan (PPL / PLP)", "sks": "3-4", "type": "kependidikan"},
            {"name": "Pengembangan Profesi Guru", "sks": "2", "type": "kependidikan"},
            {"name": "Proposal / Penelitian Skripsi", "sks": "2-3", "type": "prodi"},
            {"name": "Elektif / MBKM (pertukaran, magang, riset)", "sks": "0-10", "type": "MBKM"}],
        "8": [
            {"name": "Skripsi", "sks": "4-6", "type": "prodi"},
            {"name": "KKN (jika ditempatkan semester akhir)", "sks": "2-3", "type": "praktik"}]
    },
    "total_sks": "144-156 SKS (varies by institution)"
}

ilmu_geografi_archetype = {
    "plan": "Archetype: S1 Ilmu Geografi / Geografi (science track)",
    "verification": "PATTERN - synthesized from verified national patterns across UGM, UI, UNP, UNNES, UM, UHO, ULM, USK; NOT an official curriculum of any single university",
    "semesters": {
        "1": [
            {"name": "Pengantar Geografi", "sks": "2-3", "type": "prodi"},
            {"name": "Geologi Umum / Dasar", "sks": "3", "type": "prodi"},
            {"name": "Meteorologi dan Klimatologi", "sks": "2-3", "type": "prodi"},
            {"name": "Kartografi (dasar) + Praktikum", "sks": "2-3(+1)", "type": "prodi"},
            {"name": "Matematika Dasar", "sks": "2-3", "type": "dasar"},
            {"name": "Fisika Dasar", "sks": "2", "type": "dasar"},
            {"name": "Pancasila / Agama / Bahasa Indonesia (MKWU)", "sks": "2-3 each", "type": "MKWU"}],
        "2": [
            {"name": "Geomorfologi", "sks": "2-3", "type": "prodi"},
            {"name": "Hidrologi", "sks": "2-3", "type": "prodi"},
            {"name": "Biogeografi", "sks": "2", "type": "prodi"},
            {"name": "Kimia Dasar / Handasah (instrumentasi)", "sks": "2-3", "type": "dasar"},
            {"name": "Klimatologi Regional Indonesia", "sks": "2", "type": "prodi"},
            {"name": "Geologi dan Geomorfologi Indonesia", "sks": "2-4", "type": "prodi"},
            {"name": "Bahasa Inggris / Kewarganegaraan (MKWU)", "sks": "2", "type": "MKWU"}],
        "3": [
            {"name": "Geografi Tanah", "sks": "3", "type": "prodi"},
            {"name": "Oseanografi", "sks": "2", "type": "prodi"},
            {"name": "Hidrogeologi", "sks": "2", "type": "prodi"},
            {"name": "Geografi Penduduk", "sks": "2", "type": "prodi"},
            {"name": "Geografi Sosial", "sks": "2", "type": "prodi"},
            {"name": "Statistik Deskriptif", "sks": "2", "type": "prodi"},
            {"name": "Biogeografi lanjut / Ekologi", "sks": "2", "type": "prodi"}],
        "4": [
            {"name": "Penginderaan Jauh", "sks": "3", "type": "prodi"},
            {"name": "Pengolahan Citra Digital", "sks": "3", "type": "prodi"},
            {"name": "Statistik Inferensial", "sks": "2", "type": "prodi"},
            {"name": "Geografi Desa Kota", "sks": "2", "type": "prodi"},
            {"name": "Geografi Regional Dunia", "sks": "3", "type": "prodi"},
            {"name": "Pemetaan Kadastral / Survei", "sks": "2", "type": "prodi"},
            {"name": "Kuliah Kerja Lapangan (KKL)", "sks": "1-2", "type": "praktik"}],
        "5": [
            {"name": "Sistem Informasi Geografis", "sks": "3", "type": "prodi"},
            {"name": "Geografi Ekonomi", "sks": "3", "type": "prodi"},
            {"name": "Ilmu Wilayah / Analisis Wilayah", "sks": "2-3", "type": "prodi"},
            {"name": "Geografi Politik", "sks": "2", "type": "prodi"},
            {"name": "Geografi Pariwisata", "sks": "2", "type": "prodi"},
            {"name": "Evaluasi Sumberdaya Lahan", "sks": "3", "type": "prodi"},
            {"name": "Metodologi Penelitian Geografi", "sks": "3", "type": "prodi"},
            {"name": "KKN", "sks": "2-3", "type": "praktik"}],
        "6": [
            {"name": "Geografi Pembangunan", "sks": "2", "type": "prodi"},
            {"name": "Geografi Pesisir dan Kelautan", "sks": "2", "type": "prodi"},
            {"name": "Teknik Mitigasi Bencana", "sks": "2", "type": "prodi"},
            {"name": "Pengelolaan Wilayah Hutan / DAS", "sks": "2", "type": "prodi"},
            {"name": "Geografi Pertanian", "sks": "2", "type": "prodi"},
            {"name": "Geografi Kesehatan (pilihan)", "sks": "2", "type": "pilihan"},
            {"name": "Magang / Studi Independen", "sks": "3", "type": "MBKM"}],
        "7": [
            {"name": "Elektif konsentrasi (Fisik: Geomorfologi Terapan, Geohidrologi; Humania: Geografi Industri, Transportasi; Teknik: SIG Lanjut, Pemodelan Spasial)", "sks": "6-10", "type": "pilihan"},
            {"name": "Seminar Proposal / Penelitian Tugas Akhir", "sks": "2-3", "type": "prodi"},
            {"name": "MBKM lanjutan (riset, magang, proyek)", "sks": "0-10", "type": "MBKM"}],
        "8": [
            {"name": "Skripsi / Tugas Akhir", "sks": "4-6", "type": "prodi"}]
    },
    "total_sks": "144-160 SKS (varies by institution)"
}

# ---------- SUBJECT PRESENCE MATRIX (verified + pattern based) ----------
# Columns: PG-Archet (Pendidikan Geografi archetype), IG-Archet (Ilmu Geografi archetype),
# UNP S1 Geografi (verified), UNNES Geografi (verified), UGM PW (verified S1 partial)
# Values: semester number (typical), "-" = not in that plan
matrix = [
    # subject, PG archetype sem, IG archetype sem, UNP sem (verified), UNNES (verified list presence), notes
    ["Pengantar Geografi", 1, 1, 1, "yes", "IGI wajib core"],
    ["Kartografi (Dasar)", 1, 1, 1, "yes", "IGI wajib core"],
    ["Geologi Umum", 1, 1, 1, "yes", "IGI-adjacent core"],
    ["Geomorfologi", 2, 1, 1, "yes", "IGI wajib core"],
    ["Meteorologi dan Klimatologi", 2, 1, 1, "yes", ""],
    ["Pengantar Ilmu Sosial / Sosiologi", 1, "-", "-", "yes", "teacher-track emphasis"],
    ["Matematika / Fisika / Kimia Dasar", 1, 1, 1, "no(explicit)", "UNNES lists no explicit basic science; UNP does"],
    ["Hidrologi", 2, 2, 2, "yes", ""],
    ["Biogeografi", 2, 3, 3, "yes", ""],
    ["Oseanografi", 3, 3, 3, "yes", ""],
    ["Geografi Tanah", 3, 3, 3, "yes", ""],
    ["Demografi / Teknik Demografi", 2, 3, 2, "yes", ""],
    ["Geografi Penduduk", 3, 3, 3, "yes", ""],
    ["Statistik (Deskriptif-Inferensial)", 2, 3, 3, "yes", "split across semesters in some plans"],
    ["Geografi Sosial", 3, 3, 3, "yes", ""],
    ["Geografi Ekonomi", 3, 5, 5, "yes", ""],
    ["Geografi Regional Indonesia", 5, 1, 3, "yes", "IGI wajib core; UGM places in S1"],
    ["Penginderaan Jauh", 4, 4, 2, "yes", ""],
    ["Pengolahan Citra Digital", 4, 4, 4, "yes", "UNNES: Penginderaan Jauh Digital"],
    ["Sistem Informasi Geografis", 5, 5, 5, "yes", ""],
    ["Ilmu Ukur Tanah / Survei dan Pemetaan", "-", 4, "-", "yes", ""],
    ["Pemetaan Kadastral", "-", 4, 4, "no(explicit)", "UNP only (verified)"],
    ["Geografi Desa Kota", 4, 4, 4, "yes", ""],
    ["Geografi Perkotaan", 4, "-", "-", "yes(Perencanaan)", "title variation"],
    ["Geografi Pedesaan", 4, "-", "-", "yes(Desa Kota)", "title variation"],
    ["Geografi Politik", 5, 5, 5, "yes", ""],
    ["Geografi Budaya / Sosial lanjut", 5, "-", "-", "no(explicit)", ""],
    ["Geografi Pariwisata", 5, 5, 5, "yes", ""],
    ["Ilmu Wilayah / Analisis Wilayah", 6, 5, 5, "yes", "UNNES: Teknik Analisis Regional"],
    ["Evaluasi/Pengelolaan Sumberdaya Lahan", "-", 5, 5, "yes", ""],
    ["Metodologi Penelitian Geografi", 5, 5, 5, "yes", "often split into 2 courses"],
    ["Kuliah Kerja Lapangan / Eksekursi", 4, 4, 4, "-", "verified at UNP; common nationally"],
    ["KKN", 5, 5, 5, "-", "verified at UNP; common nationally"],
    ["Geografi Pembangunan", 6, 6, 6, "yes", ""],
    ["Geografi Pesisir dan Kelautan", "-", 6, 6, "yes", ""],
    ["Manajemen/Kajian Kebencanaan", 6, 6, 6, "yes", "UNY elective PGF8213; UNNES Manajemen Bencana"],
    ["Pengelolaan DAS", "-", 6, 5, "yes", ""],
    ["Geografi Pertanian", "-", 6, 6, "yes", "UNNES adds Ketahanan Pangan"],
    ["Geografi Kesehatan", "-", 6, 6, "-", "UI & UNP verified"],
    ["Magang / Kerja Praktik", 7, 6, 6, "-", "UNP verified"],
    ["Skripsi / Tugas Akhir", 8, 8, "-", "-", "universal requirement"],
    ["Pendidikan courses (PPL, Micro Teaching, Media)", 7, "-", "-", "-", "teacher-track only"],
]

curricula = {
    "unp_verified_plan": unp_plan,
    "unnes_geografi_courses": unnes_geo,
    "unnes_pendidikan_geografi_courses": unnes_pgeo,
    "unnes_pendidikan_geografi_meta": unnes_pgeo_meta,
    "ugm_pw_verified": ugm_pw,
    "ulm_verified_s1": ulm_s1,
    "archetype_pendidikan_geografi": pendidikan_geografi_archetype,
    "archetype_ilmu_geografi": ilmu_geografi_archetype,
    "presence_matrix": matrix,
}

json.dump(curricula, open('/home/z/my-project/geo-research/data/curricula.json', 'w'), indent=1)
print("curricula.json written")
print("UNP semesters:", {s: len(c) for s, c in unp_plan['semesters'].items()})
print("UNNES Geografi courses:", len(unnes_geo))
print("UNNES PGeografi courses:", len(unnes_pgeo))
print("Matrix rows:", len(matrix))
