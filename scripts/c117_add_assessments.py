#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-117: tambah 2 assessment pendamping atlas C-113.
quiz-atlas-berbatu (lessonId atlas-pesisir-berbatu) dan quiz-atlas-sungaikota
(lessonId atlas-sungai-kota). 5 soal x 4 opsi + answer + explain + concept per entri.
Seluruh soal berakar pada legenda, penjelasan ilmiah, dan batasan metode kedua atlas
C-113 termasuk rujukan silangnya, tanpa URL baru dan tanpa angka baru.
Schema: salin persis key order entri terakhir assessments.json (append-only)."""
import json, sys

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

    # Tema harus sudah ada dari C-113
    assert "atlas-pesisir-berbatu" in atlas_ids, "atlas-pesisir-berbatu hilang"
    assert "atlas-sungai-kota" in atlas_ids, "atlas-sungai-kota hilang"
    t1 = atlas_by_id["atlas-pesisir-berbatu"]["title"]
    t2 = atlas_by_id["atlas-sungai-kota"]["title"]
    assert t1 == "Pesisir Berbatu dan Tebing Laut", t1
    assert t2 == "Sungai Kota dan Jaringan Drainase", t2

    qber = [
        q("q1", "Tenaga gelombang penuh",
          "Mengapa pantai yang menghadap laut lepas membentuk tebing dan bantaran batu menurut penjelasan ilmiah entri?",
          ["Karena pantai ini dilindungi gelombang oleh teluk yang tenang sehingga sedimen menumpuk lembut",
           "Karena air sungai besar membawa batu ke pantai setiap hari musim hujan",
           "Karena ombak yang berjalan jauh di atas laut lepas menghantam tepian tanpa penghalang sehingga batuan keras berdiri sebagai tebing dan puing yang jatuh digerus menjadi bantaran batu",
           "Karena manusia menata batu secara beraturan untuk memperluas pantai"],
          "C",
          "Penjelasan ilmiah entri menyatakan ombak yang berjalan jauh di atas laut lepas menghantam tepian tanpa penghalang: batuan keras menahan serangan gelombang lebih lama dan berdiri sebagai tebing, bagian yang lebih lunak menyerah lebih dulu dan membuka lekukan kecil, serta puing yang jatuh digerus halus menjadi bantaran batu.",
          "atlas-pesisir-berbatu", t1),
        q("q2", "Pantai terbuka versus teluk meneduhkan",
          "Apa makna perbedaan pesisir berbatu dari teluk yang meneduhkan bagi perahu dan kehidupan pesisir menurut entri?",
          ["Bila teluk menyimpan air yang tenang untuk perahu sebagaimana diuraikan entri atlas-teluk-pelabuhan, pantai berbatu justru memperlihatkan pertemuan paling langsung antara daratan dan gelombang",
           "Pantai berbatu lebih tenang daripada teluk sehingga perahu lebih aman merapat di tepiannya",
           "Teluk justru selalu menghadap gelombang penuh sedangkan pantai berbatu selalu terlindung angin",
           "Perbedaan keduanya hanya soal nama tanpa makna apa pun bagi perahu dan kehidupan pesisir"],
          "A",
          "Penjelasan ilmiah entri menyatakan wajah pantai berbatu berbeda nyata dari teluk yang meneduhkan sebagaimana diuraikan entri atlas-teluk-pelabuhan: bila teluk menyimpan air yang tenang untuk perahu, pantai berbatu justru memperlihatkan pertemuan paling langsung antara daratan dan gelombang.",
          "atlas-pesisir-berbatu", t1),
        q("q3", "Kehidupan di celah batu",
          "Apa peran cebongan air dan celah batu pada tepian berbatu menurut legenda dan penjelasan ilmiah entri?",
          ["Cebongan adalah lubang tempat perahu berlabuh pada saat badai",
           "Celah batu adalah jalan resmi masuk kawasan wisata pantai",
           "Cebongan mengukur tinggi tebing dengan tepat pada setiap pantai",
           "Celah di antara batuan menyimpan air saat pasang lalu mengeluarkannya saat surut sehingga cebongan menjadi tanda pemisah tenaga gelombang yang berubah sepanjang hari dan celah batu menjadi ruang kehidupan laut kecil"],
          "D",
          "Penjelasan ilmiah dan legenda keempat entri menyatakan celah di antara batuan menyimpan air saat pasang lalu mengeluarkannya saat surut sehingga cebongan menjadi tanda pemisah tenaga gelombang yang berubah sepanjang hari, dan kehidupan di celah batu menjadi ruang kehidupan laut kecil yang menyertai garis pantai.",
          "atlas-pesisir-berbatu", t1),
        q("q4", "Ragam wajah pesisir",
          "Bentang pesisir mana yang bersama pantai berbatu melengkapi ragam wajah pesisir Indonesia menurut penjelasan ilmiah entri?",
          ["Padang rumput kering dan gurun pasir pedalaman",
           "Garis karang pesisir dan pelindung mangrove sebagaimana diuraikan entri atlas-terumbu-karang dan entri atlas-coastal-mangrove",
           "Ladang terasering pegunungan dan sawah lembah",
           "Danau cekungan dan teluk sungai pedalaman"],
          "B",
          "Penjelasan ilmiah entri menyatakan pantai berbatu bersama garis karang pesisir sebagaimana diuraikan entri atlas-terumbu-karang serta pelindung mangrove sebagaimana diuraikan entri atlas-coastal-mangrove melengkapi ragam wajah pesisir Indonesia, sementara paparan gelombang penuh menyertai pembacaan risiko banjir pesisir pada entri atlas-coastal-flood.",
          "atlas-pesisir-berbatu", t1),
        q("q5", "Batasan metode pesisir berbatu",
          "Mengapa tinggi tebing, jenis batuan, dan batas kawasan tidak digambar pada entri ini?",
          ["Karena tebing laut tidak pernah dipetakan oleh siapa pun di dunia",
           "Karena tinggi tebing selalu berpindah tempat setiap hari sehingga sulit digambar",
           "Karena pembacaan kualitatif ini berhenti sebelum pengukuran dan hasil kajian geologi resmi lembaga berwenang wajib dirujuk pada dokumennya",
           "Karena jenis batuan sudah tertulis jelas dan lengkap pada basemap umum"],
          "C",
          "Sumber, legenda kelima, dan bingkai proyeksi entri menegaskan pembacaan kualitatif berhenti sebelum pengukuran: tinggi tebing, jenis batuan, dan batas kawasan adalah hasil kajian geologi resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri membingkai pesisir berbatu sebagai lapisan pembacaan pesisir awal, bukan peta geologi pantai.",
          "atlas-pesisir-berbatu", t1),
    ]

    qsun = [
        q("q1", "Hilir jaringan air",
          "Mengapa sungai kota disebut bagian hilir dari jaringan air yang jauh lebih luas menurut penjelasan ilmiah entri?",
          ["Karena sungai kota lahir di muara lalu mengalir naik menuju pegunungan",
           "Karena sungai kota hanya berisi air hujan kota tanpa hubungan dengan hulu",
           "Karena air sungai kota menguap seluruhnya sebelum mencapai laut",
           "Karena aliran yang lahir di perbukitan hulu mengalir turun mengikuti lembahnya sebagaimana jaringan sungai nasional diuraikan entri atlas-das-major, lalu masuk ke tepi kota dan bermuara ke laut"],
          "D",
          "Penjelasan ilmiah entri menyatakan sungai yang melintasi kota adalah bagian hilir dari jaringan air yang jauh lebih luas: aliran yang lahir di perbukitan hulu mengalir turun mengikuti lembahnya sebagaimana jaringan sungai nasional diuraikan entri atlas-das-major, lalu masuk ke tepi kota dan bermuara ke laut.",
          "atlas-sungai-kota", t2),
        q("q2", "Dua arah risiko",
          "Bagaimana sungai kota bekerja dua arah menurut penjelasan ilmiah entri?",
          ["Ia menerima air hujan yang ditampung jaringan drainase dari jalan dan permukiman, dan pada saat yang sama mulutnya dipengaruhi pasang laut sehingga ketika hujan deras bertemu pasang tinggi air sulit keluar dan tergenang",
           "Ia menampung air laut penuh ke dalam kota untuk mengairi sawah permukiman",
           "Ia hanya mengalir saat musim kemarau dan mengering saat musim hujan",
           "Ia diputar balik arah alirannya oleh jembatan setiap hari pasang"],
          "A",
          "Penjelasan ilmiah dan legenda keempat entri menyatakan sungai bekerja dua arah: ia menerima air hujan dari jaringan drainase jalan dan permukiman, sementara mulutnya dipengaruhi pasang laut sehingga hujan deras yang bertemu pasang tinggi membuat air sulit keluar dan tergenang sebagaimana risiko banjir dibingkai entri atlas-coastal-flood.",
          "atlas-sungai-kota", t2),
        q("q3", "Kota mengikuti air",
          "Bagaimana bentuk kota mengikuti air menurut penjelasan ilmiah entri?",
          ["Jalan dibangun lurus memotong semua kelokan sungai tanpa mengikuti lembah",
           "Bangunan selalu menjauhi tepian sungai sejauh mungkin",
           "Jalan berkelok mengikuti lembah sungai, jembatan tumbuh menjadi simpul penyambung kedua tepi, dan bangunan padat mengiringi tepian sebagaimana koridor urban diuraikan entri atlas-urban-java",
           "Sungai dipindahkan ke tepi kota setiap kali kota berkembang"],
          "C",
          "Penjelasan ilmiah entri menyatakan bentuk kota mengikuti air: jalan berkelok mengikuti lembah sungai, jembatan tumbuh menjadi simpul penyambung kedua tepi, dan bangunan padat mengiringi tepian sebagaimana koridor urban diuraikan entri atlas-urban-java.",
          "atlas-sungai-kota", t2),
        q("q4", "Kota tumbuh melebar",
          "Apa yang terjadi pada jaringan air ketika kota tumbuh melebar menurut penjelasan ilmiah entri?",
          ["Jaringan air berhenti berubah karena sudah final sejak awal kota berdiri",
           "Tepi kota yang baru berganti wajah dan jaringan airnya pun ikut berubah sebagaimana pinggiran kota diuraikan entri atlas-urban-fringe",
           "Sungai otomatis menghilang dari peta kota yang baru tumbuh",
           "Drainase menjadi tidak pernah diperlukan lagi di tepi kota baru"],
          "B",
          "Penjelasan ilmiah entri menyatakan ketika kota tumbuh melebar, tepi kota yang baru berganti wajah sebagaimana pinggiran kota diuraikan entri atlas-urban-fringe dan jaringan airnya pun ikut berubah.",
          "atlas-sungai-kota", t2),
        q("q5", "Batasan metode sungai kota",
          "Mengapa debit, lebar sungai, dan status kebersihan tidak boleh digambar bebas pada basemap menurut entri?",
          ["Karena debit sungai adalah rahasia negara yang tidak boleh ditulis",
           "Karena basemap umum sudah memuat ketiganya secara resmi dan lengkap",
           "Karena ketiganya tidak pernah diukur oleh lembaga mana pun di Indonesia",
           "Karena ketiganya adalah hasil pengukuran dan penataan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca sungai kota dan pertanyaannya, bukan penilaian tata airnya"],
          "D",
          "Sumber, legenda kelima, dan bingkai proyeksi entri menegaskan pembacaan kualitatif berhenti sebelum pengukuran: debit, lebar sungai, dan status kebersihan adalah hasil pengukuran dan penataan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri membingkai sungai kota sebagai lapisan pembacaan kota awal, bukan peta tata air kota.",
          "atlas-sungai-kota", t2),
    ]

    quiz1 = {
        "id": "quiz-atlas-berbatu",
        "title": "Kuis Atlas: Pesisir Berbatu dan Tebing Laut",
        "description": "Kuis lima soal untuk entri atlas Pesisir Berbatu dan Tebing Laut yang menguji pembentukan tebing dan bantaran batu oleh gelombang laut lepas, perbedaan wajah pantai terbuka dari teluk meneduhkan, peran cebongan dan celah batu, ragam wajah pesisir Indonesia, serta alasan kajian geologi resmi wajib dirujuk pada dokumennya.",
        "lessonId": "atlas-pesisir-berbatu",
        "subjectCode": None,
        "questions": qber,
    }
    quiz2 = {
        "id": "quiz-atlas-sungaikota",
        "title": "Kuis Atlas: Sungai Kota dan Jaringan Drainase",
        "description": "Kuis lima soal untuk entri atlas Sungai Kota dan Jaringan Drainase yang menguji kedudukan sungai kota sebagai hilir jaringan air, kerja dua arah antara air hujan dan pasang laut, bentuk kota yang mengikuti air, perubahan jaringan air saat kota melebar, serta alasan pengukuran resmi wajib dirujuk pada dokumennya.",
        "lessonId": "atlas-sungai-kota",
        "subjectCode": None,
        "questions": qsun,
    }

    # Validasi sebelum menulis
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
            # setiap id atlas yang disebut pada soal dan penjelasan harus ada
            import re
            for tok in set(re.findall(r"atlas-[a-z-]+", qq["question"] + " " + qq["explain"] + " " + qq["choices"][0] + " " + qq["choices"][1] + " " + qq["choices"][2] + " " + qq["choices"][3])):
                assert tok in atlas_ids, f"rujukan tak dikenal: {tok}"
        walk_no_dash(quiz, quiz["id"])
        for tok in set(re.findall(r"atlas-[a-z-]+", quiz["title"] + " " + quiz["description"])):
            assert tok in atlas_ids, f"rujukan tak dikenal: {tok}"

    # id soal q1..q5 berulang per kuis sesuai konvensi seluruh quiz-atlas; kuis id unik
    assert "quiz-atlas-berbatu" not in {a["id"] for a in data["assessments"]}
    assert "quiz-atlas-sungaikota" not in {a["id"] for a in data["assessments"]}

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
    print("OK: assessments %d -> %d (+quiz-atlas-berbatu, +quiz-atlas-sungaikota)" % (old_total, len(after)))
    print("    distribusi answer:", " ".join(qq["answer"] for qq in quiz1["questions"]), "dan", " ".join(qq["answer"] for qq in quiz2["questions"]))
    print("    prereq terverifikasi:", quiz1["questions"][0]["prereq"]["lessonId"], "=", quiz1["questions"][0]["prereq"]["title"], "|", quiz2["questions"][0]["prereq"]["lessonId"], "=", quiz2["questions"][0]["prereq"]["title"])

if __name__ == "__main__":
    main()
