#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-127: tambah 2 assessment pendamping atlas C-123.
quiz-atlas-laguna (lessonId atlas-laguna-garis-pasir) dan quiz-atlas-waduk
(lessonId atlas-waduk-tepi-air). 5 soal x 4 opsi + answer + explain + concept per entri.
Seluruh soal berakar pada legenda, penjelasan ilmiah, dan batasan metode kedua atlas
C-123 termasuk rujukan silangnya, tanpa URL baru dan tanpa angka baru.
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

    assert "atlas-laguna-garis-pasir" in atlas_ids, "atlas-laguna-garis-pasir hilang"
    assert "atlas-waduk-tepi-air" in atlas_ids, "atlas-waduk-tepi-air hilang"
    t1 = atlas_by_id["atlas-laguna-garis-pasir"]["title"]
    t2 = atlas_by_id["atlas-waduk-tepi-air"]["title"]
    assert t1 == "Laguna dan Garis Pasir", t1
    assert t2 == "Waduk dan Tepi Air Buatan", t2

    qlaguna = [
        q("q1", "Garis pasir",
          "Mengapa garis pasir tampak sebagai jalur panjang memanjang di depan laguna menurut penjelasan ilmiah entri?",
          ["Karena garis pasir digali manusia menjadi saluran sejajar pantai yang diberi batu",
           "Karena garis pasir sisa karang yang tumbuh memanjang dari dasar laut ke permukaan",
           "Karena garis pasir dibangun sebagai benteng pertahanan pantai yang bersifat tetap",
           "Karena ombak laut lepas menumpuk pasir sejajar pantai sampai membentuk jalur memanjang yang memisahkan laut lepas dari air tenang di belakangnya"],
          "D",
          "Penjelasan ilmiah dan legenda pertama entri menyatakan ombak yang bekerja di laut lepas menumpuk pasir sejajar pantai sampai membentuk jalur memanjang, sehingga air di belakangnya terlindung dan tenang dan garis pasir tampak sebagai garis panjang di depan laguna.",
          "atlas-laguna-garis-pasir", t1),
        q("q2", "Beda laguna dan teluk",
          "Bagaimana perbedaan laguna dari teluk sebagaimana dipasangkan entri dengan rujukan silangnya?",
          ["Keduanya lahir karena lekukan daratan sehingga tidak ada bedanya",
           "Teluk adalah laut yang masuk ke daratan karena lekukan daratan sebagaimana dibaca entri atlas-teluk-pelabuhan, sedangkan laguna adalah laut yang terpisah dari laut lepas oleh karya pasir itu sendiri",
           "Teluk adalah air tawar di pegunungan sedangkan laguna adalah air laut di tepian",
           "Laguna lebih dalam dari teluk sehingga hanya laguna yang dapat dilayari kapal besar"],
          "B",
          "Penjelasan ilmiah entri menyatakan bentuk laguna berbeda dari teluk yang lahir karena lekukan daratan sebagaimana dibaca entri atlas-teluk-pelabuhan: teluk adalah laut yang masuk ke daratan, sedangkan laguna adalah laut yang terpisah dari laut lepas oleh karya pasir itu sendiri.",
          "atlas-laguna-garis-pasir", t1),
        q("q3", "Celah muara",
          "Apa peran celah muara bagi kehidupan laguna menurut penjelasan ilmiah dan legenda entri?",
          ["Mulut sempit tempat air laguna bertukar dengan laut lepas pada saat pasang naik dan surut turun sehingga laguna hidup mengikuti irama laut lepas tanpa merasakan gelombangnya langsung",
           "Gerbang besar tempat kapal keluar masuk membawa hasil tangkapan ke laut lepas",
           "Pompa yang mengisi laguna dengan air tawar dari sungai pegunungan setiap pagi",
           "Sungai kecil yang membuang seluruh air laguna sampai kering pada saat surut"],
          "A",
          "Penjelasan ilmiah dan legenda ketiga entri menyatakan garis pasir jarang tertutup sempurna: mulut sempit atau celah muara membiarkan air bertukar saat pasang naik dan surut turun, sehingga laguna hidup mengikuti irama laut lepas tanpa merasakan gelombangnya langsung.",
          "atlas-laguna-garis-pasir", t1),
        q("q4", "Kehidupan di tepi tenang",
          "Bagaimana tepian tenang laguna dipilih kehidupan dan bingkai risikonya menurut penjelasan ilmiah entri?",
          ["Seluruh tepi laguna dibiarkan kosong karena airnya dianggap tidak mengizinkan kehidupan apa pun",
           "Permukiman selalu memilih tepi laut lepas yang bergelombang agar lebih dekat kapal besar",
           "Permukiman menumpuk di belakang jalur pasir, petak tambak mengikuti irama air yang tenang, barisan mangrove berakar di tepi air payau sebagaimana diuraikan entri atlas-coastal-mangrove, dan genangan saat pasang tinggi bertemu hujan deras menyertai tepian semacam ini sebagaimana dibingkai entri atlas-coastal-flood",
           "Barisan mangrove tumbuh di tengah laguna sebagai hutan pulau buatan yang disemai lembaga berwenang"],
          "C",
          "Penjelasan ilmiah dan legenda keempat entri menyatakan tepian yang tenang menjadi tempat pilihan kehidupan: permukiman menumpuk di belakang jalur pasir, petak tambak mengikuti irama air yang tenang, barisan mangrove berakar di tepi air payau sebagaimana diuraikan entri atlas-coastal-mangrove, sementara genangan saat pasang tinggi bertemu hujan deras menyertai tepian semacam ini sebagaimana dibingkai entri atlas-coastal-flood.",
          "atlas-laguna-garis-pasir", t1),
        q("q5", "Batasan metode laguna",
          "Mengapa daftar laguna, kedalaman, luas, dan kualitas air tidak digambar pada entri ini?",
          ["Karena data itu rahasia sehingga tidak boleh diketahui siapa pun",
           "Karena pembacaan kualitatif ini berhenti sebelum pengukuran: daftar laguna, kedalaman, luas, dan kualitas air adalah hasil penetapan dan pengukuran resmi lembaga berwenang yang wajib dirujuk pada dokumennya",
           "Karena laguna terlalu kecil untuk pernah diukur lembaga mana pun",
           "Karena basemap umum sudah memuat semua angka itu lengkap untuk setiap laguna"],
          "B",
          "Sumber, legenda kelima, dan bingkai proyeksi entri menegaskan pembacaan kualitatif berhenti sebelum pengukuran: daftar laguna, kedalaman, luas, dan kualitas air adalah hasil penetapan dan pengukuran resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri menyiapkan cara membaca laguna dan pertanyaannya, bukan penilaian kualitas airnya.",
          "atlas-laguna-garis-pasir", t1),
    ]

    qwaduk = [
        q("q1", "Danau buatan di belakang bendungan",
          "Bagaimana bendungan mengubah lembah sungai menjadi danau menurut penjelasan ilmiah entri?",
          ["Karena lembah digali lebih dalam lalu diisi hujan langsung tanpa terhubung sungai",
           "Karena bendungan menahan aliran sungai sehingga lembah yang tadinya jalan air sebagaimana jaringan sungai nasional diuraikan entri atlas-das-major berubah menjadi wajah danau yang tenang",
           "Karena air tanah dipompa naik sampai lembah terisi penuh sepanjang tahun",
           "Karena pasang laut naik masuk jauh sampai lembah hulu tergenang secara tetap"],
          "B",
          "Penjelasan ilmiah dan legenda pertama entri menyatakan waduk lahir ketika bendungan menahan aliran sungai: lembah yang tadinya jalan air yang mengalir sebagaimana jaringan sungai nasional diuraikan entri atlas-das-major berubah menjadi wajah danau yang tenang.",
          "atlas-waduk-tepi-air", t2),
        q("q2", "Beda waduk dan danau alami",
          "Apa beda waduk dari danau alami sebagaimana dipasangkan entri dengan rujukan silangnya?",
          ["Waduk lebih dalam daripada danau alami mana pun sehingga airnya selalu dingin",
           "Danau alami dibangun manusia sedangkan waduk muncul sendiri dari cekungan tanah",
           "Waduk lahir karena bendungan menahan aliran sungai, sedangkan danau alami terbentuk karena cekungan tanahnya sebagaimana dibaca entri atlas-danau-cekungan",
           "Keduanya identik sehingga mustahil dibedakan pada basemap mana pun"],
          "C",
          "Penjelasan ilmiah entri menyatakan waduk berbeda dari danau alami yang terbentuk karena cekungan tanahnya sebagaimana dibaca entri atlas-danau-cekungan: waduk adalah danau buatan yang lahir ketika bendungan menahan aliran sungai.",
          "atlas-waduk-tepi-air", t2),
        q("q3", "Tepi air yang naik turun",
          "Apa arti garis tepian waduk pada basemap menurut penjelasan ilmiah entri?",
          ["Batas tetap waduk yang disepakati lembaga berwenang dan tidak pernah berubah",
           "Batas kepemilikan petak di sekeliling waduk yang digambar secara resmi",
           "Sisa tebing yang runtuh menandai kedalaman maksimum waduk pada setiap musim",
           "Wajah tepian pada saat pengambilan gambar saja karena tepi air naik turun mengikuti musim sehingga tanah yang muncul dan tenggelam bergantian, bukan batas tetap"],
          "D",
          "Penjelasan ilmiah dan legenda kedua entri menyatakan tepi air waduk hidup dua musim: ketika air penuh tepian menjelma sempit dan ketika air surut tanah yang muncul terbuka lebar, sehingga garis tepian pada basemap adalah wajah pada saat pengambilan gambar, bukan batas tetap.",
          "atlas-waduk-tepi-air", t2),
        q("q4", "Pintu air dan saluran keluar",
          "Ke mana air waduk dibawa keluar dan bingkai sandaran apa yang menyertainya menurut entri?",
          ["Melalui pintu air menuju saluran irigasi dan kebun sebagaimana jaringan irigasi diuraikan entri atlas-irigasi-tata-air; air yang tertahan menjadi sandaran ketika kemarau panjang mengancam pertanian sebagaimana dibingkai entri atlas-drought-agriculture, dan air yang meresap ke tanah menyertai pembacaan air tanah pada entri atlas-groundwater-aquifer",
           "Melalui terowongan tertutup yang dibuang langsung ke laut tanpa menyentuh sawah",
           "Dibiarkan menguap seluruhnya di permukaan sehingga tidak ada air keluar dari waduk",
           "Dipompa balik ke puncak gunung untuk mengisi danau di atasnya setiap pagi"],
          "A",
          "Penjelasan ilmiah dan legenda keempat entri menyatakan pintu air membawa air waduk keluar ke saluran menuju sawah dan kebun sebagaimana jaringan irigasi diuraikan entri atlas-irigasi-tata-air, air yang tertahan menjadi sandaran ketika kemarau panjang mengancam pertanian sebagaimana dibingkai entri atlas-drought-agriculture, dan air yang meresap ke tanah menyertai pembacaan air tanah pada entri atlas-groundwater-aquifer.",
          "atlas-waduk-tepi-air", t2),
        q("q5", "Batasan metode waduk",
          "Mengapa daftar waduk, kapasitas, luas, dan fungsi pengaturan air tidak digambar pada entri ini?",
          ["Karena waduk tidak pernah dicatat lembaga mana pun sehingga tidak ada datanya",
           "Karena semua angka itu berubah setiap detik sehingga mustahil ditulis",
           "Karena semuanya adalah hasil penetapan dan pencatatan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri membingkai waduk sebagai lapisan pembacaan lanskap air awal, bukan penilaian pengelolaannya",
           "Karena basemap umum sudah menuliskan semuanya jelas untuk setiap waduk"],
          "C",
          "Sumber, legenda kelima, dan bingkai proyeksi entri menegaskan pembacaan kualitatif berhenti sebelum data: daftar waduk, kapasitas, luas, dan fungsi pengaturan air adalah hasil penetapan dan pencatatan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri membingkai waduk sebagai lapisan pembacaan lanskap air awal, bukan penilaian pengelolaannya.",
          "atlas-waduk-tepi-air", t2),
    ]

    quiz1 = {
        "id": "quiz-atlas-laguna",
        "title": "Kuis Atlas: Laguna dan Garis Pasir",
        "description": "Kuis lima soal untuk entri atlas Laguna dan Garis Pasir yang menguji cara ombak menumpuk garis pasir pemisah, perbedaan laguna dari teluk, peran celah muara mengikuti pasang surut, pemilihan tepi tenang oleh kehidupan pesisir, serta alasan daftar laguna dan pengukuran air wajib dirujuk pada dokumen resmi.",
        "lessonId": "atlas-laguna-garis-pasir",
        "subjectCode": None,
        "questions": qlaguna,
    }
    quiz2 = {
        "id": "quiz-atlas-waduk",
        "title": "Kuis Atlas: Waduk dan Tepi Air Buatan",
        "description": "Kuis lima soal untuk entri atlas Waduk dan Tepi Air Buatan yang menguji cara bendungan mengubah lembah menjadi danau, perbedaan waduk dari danau alami cekungan, arti garis tepian yang naik turun, jalan air menuju saluran irigasi beserta sandaran kemarau, serta alasan daftar waduk dan kapasitas wajib dirujuk pada dokumen resmi.",
        "lessonId": "atlas-waduk-tepi-air",
        "subjectCode": None,
        "questions": qwaduk,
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

    assert "quiz-atlas-laguna" not in {a["id"] for a in data["assessments"]}
    assert "quiz-atlas-waduk" not in {a["id"] for a in data["assessments"]}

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
    print("OK: assessments %d -> %d (+quiz-atlas-laguna, +quiz-atlas-waduk)" % (old_total, len(after)))
    print("    distribusi answer:", " ".join(qq["answer"] for qq in quiz1["questions"]), "dan", " ".join(qq["answer"] for qq in quiz2["questions"]))
    print("    prereq terverifikasi:", quiz1["questions"][0]["prereq"]["lessonId"], "=", quiz1["questions"][0]["prereq"]["title"], "|", quiz2["questions"][0]["prereq"]["lessonId"], "=", quiz2["questions"][0]["prereq"]["title"])

if __name__ == "__main__":
    main()
