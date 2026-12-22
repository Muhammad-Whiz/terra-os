#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-122: tambah 2 assessment pendamping atlas C-118.
quiz-atlas-pulau (lessonId atlas-pulau-kecil) dan quiz-atlas-tambak
(lessonId atlas-tambak-pesisir). 5 soal x 4 opsi + answer + explain + concept per entri.
Seluruh soal berakar pada legenda, penjelasan ilmiah, dan batasan metode kedua atlas
C-118 termasuk rujukan silangnya, tanpa URL baru dan tanpa angka baru.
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

    assert "atlas-pulau-kecil" in atlas_ids, "atlas-pulau-kecil hilang"
    assert "atlas-tambak-pesisir" in atlas_ids, "atlas-tambak-pesisir hilang"
    t1 = atlas_by_id["atlas-pulau-kecil"]["title"]
    t2 = atlas_by_id["atlas-tambak-pesisir"]["title"]
    assert t1 == "Pulau Kecil dan Lingkar Pantai", t1
    assert t2 == "Tambak Pesisir dan Pintu Air", t2

    qpulau = [
        q("q1", "Lingkar pantai",
          "Mengapa seluruh tepi pulau kecil disebut lingkar pantai menurut penjelasan ilmiah entri?",
          ["Karena pulau kecil selalu terlindung terumbu di seluruh sisi sehingga pantainya tenang",
           "Karena pantai pulau kecil hanya berada pada satu sisi yang menghadap daratan besar",
           "Karena pantai pulau kecil dibangun manusia melingkar sebagai benteng lama",
           "Karena laut mengelilingi pulau kecil dari segala arah sehingga garis pantai membungkus seluruh daratannya dan tidak ada sisi yang benar benar terlindung jauh dari gelombang"],
          "A",
          "Penjelasan ilmiah entri menyatakan pulau kecil adalah daratan yang seluruh tepinya menghadap laut: berbeda dari pulau besar yang punya pedalaman, hampir tidak ada titik di pulau kecil yang jauh dari emburan gelombang, sehingga lingkar pantai menjadi wajah pertamanya.",
          "atlas-pulau-kecil", t1),
        q("q2", "Kehidupan memilih sisi",
          "Bagaimana kehidupan di pulau kecil memilih sisi menurut penjelasan ilmiah entri?",
          ["Seluruh sisi pulau kecil dipakai sama rata karena gelombang datang hanya pada musim tertentu",
           "Permukiman menumpuk pada sisi yang menghadap laut lepas karena perahu lebih mudah keluar",
           "Kehidupan tidak memilih sisi karena pulau kecil tidak pernah berubah wajah",
           "Sisi yang menghadap pulau tetangga atau selat yang lebih tenang menjadi tempat permukiman menumpuk sementara sisi yang menghadap laut lepas menyisakan tepian yang lebih sunyi"],
          "D",
          "Penjelasan ilmiah entri menyatakan karena laut mengelilingi dari segala arah, kehidupan di atasnya selalu memilih sisi: sisi yang menghadap pulau tetangga atau selat yang lebih tenang menjadi tempat permukiman menumpuk, sementara sisi yang menghadap laut lepas menyisakan tepian yang lebih sunyi.",
          "atlas-pulau-kecil", t1),
        q("q3", "Sandaran perahu dan jaringan pasar",
          "Bagaimana pulau kecil menyambung dirinya dengan pulau tetangga menurut penjelasan ilmiah entri?",
          ["Dengan jembatan panjang yang dibangun lintas laut antar pulau",
           "Dengan kapal besar yang berlabuh di tengah laut lepas tanpa sandaran",
           "Dengan sandaran perahu dan dermaga kecil pada tepian yang paling terlindung sebagai pintu keluar masuk barang dan orang sebagaimana dibaca entri atlas-teluk-pelabuhan, lalu menyambung ke jaringan pasar antarpulau sebagaimana diuraikan entri atlas-pasar-antarpulau",
           "Dengan menunggu angin badai yang membawa barang terdampar ke pantai"],
          "C",
          "Penjelasan ilmiah entri menyatakan pintu keluar masuk barang dan orang menumpang pada tepian yang paling terlindung berupa sandaran perahu dan dermaga kecil sebagaimana dibaca entri atlas-teluk-pelabuhan, lalu menyambung ke jaringan pasar antarpulau sebagaimana diuraikan entri atlas-pasar-antarpulau yang menggerakkan kebutuhan harian antar pulau.",
          "atlas-pulau-kecil", t1),
        q("q4", "Lorong laut",
          "Apa makna lorong laut di antara pulau menurut penjelasan ilmiah entri?",
          ["Lorong laut hanya sela tanpa kegiatan sehingga tidak ada makna apa pun",
           "Lorong laut bukan hanya sela melainkan jalan yang diikuti perahu mengikuti angin musim sebagaimana diuraikan entri atlas-angin-pelayaran, dan bila lorongnya sibuk dilayari antarpulau sela itu menjadi ruang yang dibingkai entri atlas-strategic-strait",
           "Lorong laut adalah zona larangan pelayaran yang ditutup untuk perahu kecil",
           "Lorong laut adalah danau laut yang airnya tidak pernah bergerak"],
          "B",
          "Penjelasan ilmiah entri menyatakan lorong laut di antara pulau bukan hanya sela: ia adalah jalan yang diikuti perahu mengikuti angin musim sebagaimana diuraikan entri atlas-angin-pelayaran, dan bila lorongnya sibuk dilayari antarpulau, sela itu pun menjadi ruang yang dibingkai entri atlas-strategic-strait.",
          "atlas-pulau-kecil", t1),
        q("q5", "Air tawar peka dan batasan metode",
          "Mengapa daftar pulau, luas, jumlah penduduk, dan status sumber air tidak boleh digambar bebas pada entri?",
          ["Karena daftar pulau merupakan rahasia yang tidak boleh ditulis siapa pun",
           "Karena luas pulau kecil berpindah setiap hari sehingga tidak mungkin digambar",
           "Karena basemap umum sudah memuat seluruh data itu secara resmi dan lengkap",
           "Karena semuanya adalah hasil penetapan dan sensus resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca pulau kecil dan pertanyaannya, bukan daftar maupun penilaiannya"],
          "D",
          "Sumber, legenda kelima, dan bingkai proyeksi entri menegaskan pembacaan kualitatif berhenti sebelum penetapan: daftar pulau, luas, jumlah penduduk, dan status sumber air adalah hasil penetapan dan sensus resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri membingkai pulau kecil sebagai lapisan pembacaan pesisir awal, bukan penetapan daftar pulau.",
          "atlas-pulau-kecil", t1),
    ]

    qtambak = [
        q("q1", "Pola kotak petak",
          "Mengapa pola kotak tambak mudah dibedakan dari bentang alam yang lain menurut legenda entri?",
          ["Karena kolam digali berdampingan dengan bendung yang rapi sehingga membentuk kotak kotak beraturan di tepi pantai",
           "Karena tambak berbentuk lingkaran besar yang hanya ada di pesisir utara",
           "Karena tambak selalu berpindah tempat sehingga tampak sebagai noda berpindah",
           "Karena tambak tertutup hutan rimbun yang tidak pernah digali manusia"],
          "C",
          "Penjelasan ilmiah dan legenda pertama entri menyatakan pola kotaknya beraturan karena kolam dibangun berdampingan dengan bendung yang rapi, sehingga kotak kotak tambak mudah dibedakan dari bentang alam yang lain.",
          "atlas-tambak-pesisir", t2),
        q("q2", "Pintu air",
          "Apa peran pintu air pada setiap petak tambak menurut penjelasan ilmiah entri?",
          ["Gerbang kecil yang membuka memasukkan air laut bersama anakan ikan saat pasang, lalu menutup menahan air di dalam kolam saat surut",
           "Pompa besar yang menghisap air laut sepenuh hari tanpa mengikuti pasang surut",
           "Pintu tetap yang tidak pernah dibuka dan hanya hiasan bendung kolam",
           "Jalan kereta kecil yang melintasi kolam untuk mengangkut hasil panen"],
          "B",
          "Penjelasan ilmiah dan legenda kedua entri menyatakan pintu air menjadi jantung setiap petak: gerbang kecil yang membuka memasukkan air laut bersama anakan ikan saat pasang, lalu menutup menahan air di dalam kolam saat surut, sehingga ikan dan udang yang masuk bersama air disimpan lalu dipanen.",
          "atlas-tambak-pesisir", t2),
        q("q3", "Saluran primer dan sekunder",
          "Bagaimana air mengalir di dalam blok tambak menurut penjelasan ilmiah entri?",
          ["Melalui saluran primer yang membawa dari pintu masuk bersama dan saluran sekunder yang menyambung antar petak sehingga seluruh blok tambak hidup mengikuti irama pasang surut yang sama",
           "Melalui hujan langsung saja karena kolam tidak pernah dihubungkan satu sama lain",
           "Melalui sumur dalam yang mengangkat air tanah ke setiap petak secara terpisah",
           "Melalui sungai besar yang membelah setiap petak sampai ke tengahnya"],
          "A",
          "Penjelasan ilmiah dan legenda ketiga entri menyatakan air mengalir beraturan melalui saluran primer yang membawa dari pintu masuk bersama dan saluran sekunder yang menyambung antar petak, sehingga seluruh blok tambak hidup mengikuti irama pasang surut yang sama.",
          "atlas-tambak-pesisir", t2),
        q("q4", "Barisan mangrove pelindung",
          "Bagaimana barisan mangrove di depan petak bekerja menurut penjelasan ilmiah entri?",
          ["Menahan gelombang dan memelihara air sebelum masuk pintu sebagaimana diuraikan entri atlas-coastal-mangrove, sekaligus menyertai pembacaan risiko banjir pesisir sebagaimana dibingkai entri atlas-coastal-flood",
           "Menutup seluruh pintu air sehingga kolam tidak pernah menerima air laut",
           "Menyerap seluruh air kolam sampai kering pada musim apa pun",
           "Membuat gelombang membesar agar lebih banyak ikan masuk ke kolam"],
          "D",
          "Penjelasan ilmiah dan legenda keempat entri menyatakan barisan mangrove sebagaimana diuraikan entri atlas-coastal-mangrove menahan gelombang dan memelihara air sebelum masuk pintu, sementara tepian yang sama menyertai pembacaan risiko banjir pesisir sebagaimana dibingkai entri atlas-coastal-flood karena petak yang dikelola berdekatan dengan laut.",
          "atlas-tambak-pesisir", t2),
        q("q5", "Batasan metode tambak",
          "Mengapa produksi, luas petak, kepemilikan, dan status kawasan tidak digambar pada entri ini?",
          ["Karena semuanya sudah tertulis jelas pada basemap umum",
           "Karena tambak tidak pernah dicatat oleh lembaga mana pun di Indonesia",
           "Karena pembacaan kualitatif ini berhenti sebelum data dan hasil pencatatan resmi lembaga berwenang wajib dirujuk pada dokumennya",
           "Karena semua angka itu berubah setiap menit sehingga tidak mungkin ditulis"],
          "C",
          "Sumber, legenda kelima, dan bingkai proyeksi entri menegaskan pembacaan kualitatif berhenti sebelum data: produksi, luas petak, kepemilikan, dan status kawasan adalah hasil pencatatan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri membingkai tambak pesisir sebagai lapisan pembacaan pesisir awal, bukan peta usaha budidaya.",
          "atlas-tambak-pesisir", t2),
    ]

    quiz1 = {
        "id": "quiz-atlas-pulau",
        "title": "Kuis Atlas: Pulau Kecil dan Lingkar Pantai",
        "description": "Kuis lima soal untuk entri atlas Pulau Kecil dan Lingkar Pantai yang menguji makna lingkar pantai, cara kehidupan memilih sisi menghadap selat tenang, jaringan sandaran perahu dan pasar antarpulau, makna lorong laut, serta alasan penetapan dan sensus resmi wajib dirujuk pada dokumennya.",
        "lessonId": "atlas-pulau-kecil",
        "subjectCode": None,
        "questions": qpulau,
    }
    quiz2 = {
        "id": "quiz-atlas-tambak",
        "title": "Kuis Atlas: Tambak Pesisir dan Pintu Air",
        "description": "Kuis lima soal untuk entri atlas Tambak Pesisir dan Pintu Air yang menguji pola kotak petak tambak, peran pintu air mengikuti pasang surut, jalan air saluran primer dan sekunder, barisan mangrove pelindung, serta alasan pencatatan resmi wajib dirujuk pada dokumennya.",
        "lessonId": "atlas-tambak-pesisir",
        "subjectCode": None,
        "questions": qtambak,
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

    assert "quiz-atlas-pulau" not in {a["id"] for a in data["assessments"]}
    assert "quiz-atlas-tambak" not in {a["id"] for a in data["assessments"]}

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
    print("OK: assessments %d -> %d (+quiz-atlas-pulau, +quiz-atlas-tambak)" % (old_total, len(after)))
    print("    distribusi answer:", " ".join(qq["answer"] for qq in quiz1["questions"]), "dan", " ".join(qq["answer"] for qq in quiz2["questions"]))
    print("    prereq terverifikasi:", quiz1["questions"][0]["prereq"]["lessonId"], "=", quiz1["questions"][0]["prereq"]["title"], "|", quiz2["questions"][0]["prereq"]["lessonId"], "=", quiz2["questions"][0]["prereq"]["title"])

if __name__ == "__main__":
    main()
