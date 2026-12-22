#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-132: tambah 2 assessment pendamping atlas C-128.
quiz-atlas-gumuk (lessonId atlas-gumuk-pasir) dan quiz-atlas-kawah
(lessonId atlas-danau-kawah). 5 soal x 4 opsi + answer + explain + concept per entri.
Seluruh soal berakar pada legenda, penjelasan ilmiah, dan batasan metode kedua atlas
C-128 termasuk rujukan silangnya, tanpa URL baru dan tanpa angka baru.
Schema: salin persis key order entri terakhir assessments.json (append-only)."""
import json, re, sys

PATH = "content/curated/assessments.json"
ATLAS_PATH = "content/curated/atlas.json"
EM, EN = "\u2014", "\u2013"

def walk_no_dash(obj, path=""):
    if isinstance(obj, str):
        assert EM not in obj and EN not in obj, f"dash pada {path}"
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk_no_dash(v, f"{path}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            walk_no_dash(v, f"{path}.{k}")

def q(cid, concept, question, choices, answer, explain, lesson_id, lesson_title):
    return {
        "id": cid,
        "concept": concept,
        "question": question,
        "choices": choices,
        "answer": answer,
        "explain": explain,
        "prereq": {"lessonId": lesson_id, "title": lesson_title},
    }

def main():
    data = json.load(open(PATH, encoding="utf-8"))
    atlas = json.load(open(ATLAS_PATH, encoding="utf-8"))["atlas"]
    atlas_by_id = {a["id"]: a for a in atlas}
    atlas_ids = set(atlas_by_id)

    model = data["assessments"][-1]
    model_keys = list(model.keys())
    model_q_keys = list(model["questions"][0].keys())
    before_dump = json.dumps(data["assessments"], ensure_ascii=False)
    old_total = len(data["assessments"])

    assert "atlas-gumuk-pasir" in atlas_ids, "atlas-gumuk-pasir hilang"
    assert "atlas-danau-kawah" in atlas_ids, "atlas-danau-kawah hilang"
    t1 = atlas_by_id["atlas-gumuk-pasir"]["title"]
    t2 = atlas_by_id["atlas-danau-kawah"]["title"]
    assert t1 == "Gumuk Pasir dan Pantai Berangin", t1
    assert t2 == "Danau Kawah Gunung Api", t2

    qgumuk = [
        q("q1", "Dinding pasir buatan angin",
          "Mengapa gumuk pasir muncul di belakang pantai menurut penjelasan ilmiah entri?",
          ["Karena gelombang besar mengangkut batu dari dasar laut dan menumpuknya menjadi bukit yang tetap",
           "Karena manusia menggali tanah pantai menjadi bukit untuk menahan laut sejak lama",
           "Karena angin pantai mengangkat pasir kering dari pesisir dan menjatuhkannya di belakang pantai sampai membentuk bukit serta jalur memanjang",
           "Karena sungai besar membawa lumpur dan menyebarkannya menjadi gundukan di tepian"],
          "C",
          "Penjelasan ilmiah dan legenda pertama entri menyatakan gumuk pasir adalah dinding pasir yang dibangun angin: angin pantai mengangkat pasir kering dari pesisir dan menjatuhkannya di belakang pantai sampai membentuk bukit serta jalur memanjang.",
          "atlas-gumuk-pasir", t1),
        q("q2", "Sisi laut dan sisi belakang",
          "Bagaimana wajah dua sisi gumuk pasir menurut legenda entri?",
          ["Kedua sisi sama curamnya karena pasir selalu jatuh merata ke semua arah",
           "Sisi menghadap laut menerima pasir dari pantai sementara sisi belakang lebih landai",
           "Sisi menghadap laut lebih landai karena terus terkikis gelombang setiap hari",
           "Sisi belakang lebih tinggi karena pasir hanya menumpuk ke arah daratan"],
          "B",
          "Penjelasan ilmiah dan legenda kedua entri menyatakan sisi menghadap laut menerima pasir dari pantai sementara sisi belakang lebih landai, sehingga punggungan gumuk memiliki dua wajah yang berbeda curamnya.",
          "atlas-gumuk-pasir", t1),
        q("q3", "Musim angin dan tanaman penahan",
          "Bagaimana musim angin dan hujan mengubah perilaku gumuk menurut penjelasan ilmiah entri?",
          ["Karena tiupan angin selalu tetap satu arah sehingga gumuk tidak pernah berubah wajah",
           "Karena hujan melarutkan pasir sehingga gumuk menyusut sampai hilang tiap musim",
           "Karena tanaman pantai menarik gumuk berpindah mengikuti bayangan pepohonannya",
           "Karena musim angin sebagaimana diuraikan entri atlas-angin-pelayaran mengubah arah tiupan sehingga wajahnya berubah musim demi musim, dan hujan sebagaimana pola pada entri atlas-monsoon-rain membuat tanaman pantai tumbuh sehingga bukit berhijab tanaman berhenti berpindah sementara bukit yang telanjang terus berjalan"],
          "D",
          "Penjelasan ilmiah entri menyatakan musim angin sebagaimana diuraikan entri atlas-angin-pelayaran mengubah arah tiupan sehingga wajah gumuk berubah musim demi musim, dan hujan sebagaimana pola pada entri atlas-monsoon-rain membuat tanaman pantai tumbuh dan akarnya memegang pasir, sehingga bukit yang berhijab tanaman berhenti berpindah sementara bukit yang telanjang terus berjalan perlahan menelap jalan dan ladang.",
          "atlas-gumuk-pasir", t1),
        q("q4", "Kehidupan di balik dinding pasir",
          "Bagaimana kehidupan memilih tempat dan apa lawan wajah pesisirnya menurut penjelasan ilmiah entri?",
          ["Jalan dan permukiman menumpuk pada tanah rendah yang terlindung di belakang dinding pasir; genangan saat pasang tinggi bertemu hujan deras menyertai tepian semacam ini sebagaimana dibingkai entri atlas-coastal-flood, dan wajah pesisirnya menjadi lawan pesisir berbatu yang menolak gelombang sebagaimana dibaca entri atlas-pesisir-berbatu",
           "Permukiman memilih puncak gumuk agar selalu berada di tempat tertinggi dan kering",
           "Jalan ditarik lurus menembus gumuk tanpa mempedulikan bentuk pasirnya",
           "Kehidupan menghindari seluruh pesisir berpasir dan hanya menetap di pesisir berbatu"],
          "A",
          "Penjelasan ilmiah dan legenda keempat entri menyatakan di belakang dinding pasir tanah rendah terlindung dari semburan laut sehingga jalan dan permukiman menumpuk di sana, genangan saat pasang tinggi bertemu hujan deras menyertai tepian semacam ini sebagaimana dibingkai entri atlas-coastal-flood, dan wajah pesisir pasir menjadi lawan pesisir berbatu yang berdiri menolak gelombang sebagaimana dibaca entri atlas-pesisir-berbatu.",
          "atlas-gumuk-pasir", t1),
        q("q5", "Batasan metode gumuk pasir",
          "Mengapa daftar gumuk pasir, tinggi, luas, dan laju berpindah tidak digambar pada entri ini?",
          ["Karena gumuk pasir tidak pernah dipetakan lembaga mana pun sehingga tidak ada datanya",
           "Karena semua angka itu rahasia dan dilarang ditulis dalam konten pendidikan",
           "Karena pemetaan bentang alam dan pengukurannya merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri membingkai gumuk pasir sebagai lapisan pembacaan pesisir awal, bukan penetapan bentang alamnya",
           "Karena basemap umum sudah memuat tinggi dan luas setiap gumuk secara lengkap"],
          "C",
          "Sumber, legenda kelima, dan bingkai proyeksi entri menegaskan pembacaan kualitatif berhenti sebelum pengukuran: daftar gumuk pasir, tinggi, luas, dan laju berpindah adalah hasil pemetaan dan pengukuran resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri menyiapkan cara membaca gumuk pasir dan pertanyaannya, bukan penetapan bentang alamnya.",
          "atlas-gumuk-pasir", t1),
    ]

    qkawah = [
        q("q1", "Lingkaran air di puncak",
          "Mengapa air dapat tertahan di puncak gunung api menurut penjelasan ilmiah entri?",
          ["Karena bibir kawah berbentuk cincin mengelilingi mulut gunung sebagaimana morfologinya dibaca entri atlas-volcano-morphology, dan hujan yang jatuh di puncak menggenang di dalamnya menjadi lingkaran air di tempat tertinggi",
           "Karena air laut naik melalui rekahan batu sampai memenuhi puncak gunung",
           "Karena manusia membangun bendungan di puncak untuk menampung air hujan",
           "Karena salju menumpuk di puncak dan mencair menjadi danau sepanjang tahun"],
          "A",
          "Penjelasan ilmiah dan legenda pertama entri menyatakan bibir kawah berbentuk cincin mengelilingi mulut gunung sebagaimana morfologinya dibaca entri atlas-volcano-morphology, dan hujan yang jatuh di puncak menggenang di dalamnya menjadi lingkaran air di tempat tertinggi.",
          "atlas-danau-kawah", t2),
        q("q2", "Beda dari danau alami cekungan",
          "Apa beda danau kawah dari danau besar alami sebagaimana dipasangkan entri dengan rujukan silangnya?",
          ["Danau kawah lebih besar daripada danau cekungan karena berada di tempat terbuka",
           "Keduanya identik sehingga tidak mungkin dibedakan dari basemap mana pun",
           "Danau kawah menerima seluruh jaringan sungai besar sedangkan danau cekungan hanya menerima hujan",
           "Danau kawah tidak menerima jaringan sungai besar, airnya berasal dari hujan langsung dan mata air tepian, sedangkan danau besar duduk rendah di cekungan tanah sebagaimana dibaca entri atlas-danau-cekungan"],
          "D",
          "Penjelasan ilmiah entri menyatakan letak danau kawah membedakan cara air bekerja di sini dari danau besar yang duduk rendah di cekungan tanah sebagaimana dibaca entri atlas-danau-cekungan: danau kawah tidak menerima jaringan sungai besar, airnya berasal dari hujan langsung dan mata air tepian.",
          "atlas-danau-kawah", t2),
        q("q3", "Tepian luar yang aman",
          "Bagaimana kehidupan memilih tempat di sekitar danau kawah menurut penjelasan ilmiah entri?",
          ["Permukiman menumpuk di dalam cekungan kawah tepat di tepi airnya",
           "Jalan pendakian dibangun lurus menembus bibir kawah sampai tepi air",
           "Jalan pendakian menanjak mengikuti lereng dan permukiman menumpuk di tepian luar bibir yang aman",
           "Ladang disemai di tengah air kawah sebagai petak mengapung yang tetap"],
          "C",
          "Penjelasan ilmiah dan legenda ketiga entri menyatakan kehidupan memilih tepi yang aman: jalan pendakian menanjak mengikuti lereng dan permukiman menumpuk di tepian luar bibir, sementara saluran kecil tempat air hujan mengalir turun memotong lereng menjadi jalan air puncak.",
          "atlas-danau-kawah", t2),
        q("q4", "Panas bumi dan cara air karst",
          "Bagaimana entri membingkai panas di dalam gunung dan perbandingan cara airnya dengan tanah karst?",
          ["Panas di dalam gunung terbaca langsung dari warna basemap sehingga tidak perlu data lain",
           "Panas di dalam tubuh busur vulkanik menyertai bagian bawah gunung sebagaimana dibingkai entri atlas-geothermal dan tidak terbaca dari permukaan basemap, sementara cara air di cekungan kawah berlawanan dengan tanah karst sebagaimana dibaca entri atlas-karst: cekungan kawah menahan air di atas, tanah karst menelan air ke saluran bawah tanah",
           "Cekungan kawah dan tanah karst bekerja sama menampung air pada permukaan yang sama",
           "Panas bumi mendinginkan air kawah sehingga danau selalu beku pada pagi hari"],
          "B",
          "Penjelasan ilmiah entri menyatakan panas di dalam tubuh busur vulkanik menyertai bagian bawah gunung sebagaimana dibingkai entri atlas-geothermal dan tidak terbaca dari permukaan basemap, dan cara air bekerja di cekungan kawah berlawanan dengan tanah karst yang membuang airnya ke saluran bawah tanah sebagaimana dibaca entri atlas-karst: cekungan kawah menahan air di atas, tanah karst menelan air ke bawah.",
          "atlas-danau-kawah", t2),
        q("q5", "Batasan metode danau kawah",
          "Mengapa daftar danau kawah, kedalaman, luas, suhu air, dan status gunung tidak digambar pada entri ini?",
          ["Karena semuanya sudah tercatat jelas pada basemap umum untuk setiap gunung",
           "Karena gunung api tidak pernah dipantau lembaga mana pun di Indonesia",
           "Karena suhu air berubah setiap detik sehingga mustahil ditulis",
           "Karena pemantauan dan penetapan status merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri menyiapkan cara membaca danau kawah dan pertanyaannya, bukan penilaian status gunungnya"],
          "D",
          "Sumber, legenda kelima, dan bingkai proyeksi entri menegaskan pembacaan kualitatif berhenti sebelum pengukuran: daftar danau kawah, kedalaman, luas, suhu air, dan status gunung adalah hasil pemantauan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri menyiapkan cara membaca danau kawah dan pertanyaannya, bukan penilaian status gunungnya.",
          "atlas-danau-kawah", t2),
    ]

    quiz1 = {
        "id": "quiz-atlas-gumuk",
        "title": "Kuis Atlas: Gumuk Pasir dan Pantai Berangin",
        "description": "Kuis lima soal untuk entri atlas Gumuk Pasir dan Pantai Berangin yang menguji cara angin membangun dinding pasir di belakang pantai, perbedaan sisi laut dan sisi belakang, peran musim angin dan tanaman penahan, pilihan tempat kehidupan di tanah rendah terlindung, serta alasan pemetaan dan pengukuran gumuk wajib dirujuk pada dokumen resmi.",
        "lessonId": "atlas-gumuk-pasir",
        "subjectCode": None,
        "questions": qgumuk,
    }
    quiz2 = {
        "id": "quiz-atlas-kawah",
        "title": "Kuis Atlas: Danau Kawah Gunung Api",
        "description": "Kuis lima soal untuk entri atlas Danau Kawah Gunung Api yang menguji cara air hujan tertahan di cekungan puncak, perbedaan danau kawah dari danau alami cekungan, pilihan tepian luar oleh kehidupan, bingkai panas bumi beserta perbandingan cara air karst, serta alasan pemantauan dan status gunung wajib dirujuk pada dokumen resmi.",
        "lessonId": "atlas-danau-kawah",
        "subjectCode": None,
        "questions": qkawah,
    }

    for quiz in (quiz1, quiz2):
        assert list(quiz.keys()) == model_keys, f"key order entri {quiz['id']} beda dari model"
        assert len(quiz["questions"]) == 5
        for qq in quiz["questions"]:
            assert list(qq.keys()) == model_q_keys, f"key order soal {quiz['id']} beda"
            assert len(qq["choices"]) == 4
            assert qq["answer"] in ("A", "B", "C", "D")
            assert qq["prereq"]["lessonId"] == quiz["lessonId"]
            assert qq["prereq"]["lessonId"] in atlas_ids
            assert qq["prereq"]["title"] == atlas_by_id[quiz["lessonId"]]["title"]
            walk_no_dash(qq, qq["id"])
            for tok in set(re.findall(r"atlas-[a-z-]+", qq["question"] + " " + qq["explain"] + " " + " ".join(qq["choices"]))):
                assert tok in atlas_ids, f"rujukan tak dikenal: {tok}"
        walk_no_dash(quiz, quiz["id"])
        for tok in set(re.findall(r"atlas-[a-z-]+", quiz["title"] + " " + quiz["description"])):
            assert tok in atlas_ids, f"rujukan tak dikenal: {tok}"

    assert "quiz-atlas-gumuk" not in {a["id"] for a in data["assessments"]}
    assert "quiz-atlas-kawah" not in {a["id"] for a in data["assessments"]}

    data["assessments"].append(quiz1)
    data["assessments"].append(quiz2)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    after = json.load(open(PATH, encoding="utf-8"))["assessments"]
    assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    assert len(after) == old_total + 2
    ids = [a["id"] for a in after]
    assert len(set(ids)) == len(ids), "id tidak unik"
    print("OK: assessments %d -> %d (+quiz-atlas-gumuk, +quiz-atlas-kawah)" % (old_total, len(after)))
    print("    distribusi answer:", " ".join(qq["answer"] for qq in quiz1["questions"]), "dan", " ".join(qq["answer"] for qq in quiz2["questions"]))
    print("    prereq terverifikasi:", quiz1["questions"][0]["prereq"]["lessonId"], "=", quiz1["questions"][0]["prereq"]["title"], "|", quiz2["questions"][0]["prereq"]["lessonId"], "=", quiz2["questions"][0]["prereq"]["title"])

if __name__ == "__main__":
    main()
