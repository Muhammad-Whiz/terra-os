# -*- coding: utf-8 -*-
"""C-68: tambah 2 entri atlas (keanekaragaman bahasa dan etnik kualitatif;
jaringan kereta api dan konektivitas konseptual) ke atlas.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash;
tanpa angka fabrikasi; referensi diverifikasi curl 200: glottolog.org, wiki.openstreetmap.org
Key:railway, openstreetmap.org."""
import json

PATH = "content/curated/atlas.json"

ATLAS_LANG = {
    "id": "atlas-language-diversity",
    "title": "Keanekaragaman Bahasa dan Kelompok Etnik Indonesia",
    "subtitle": "Konseptual kualitatif: lanskap bahasa dan identitas etnik kepulauan dibaca sebagai kewilayahan budaya, tanpa titik bahasa resmi dan tanpa angka penutur",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [113.0, -1.5],
        "zoom": 4.3,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep kebahasaan dan identitas etnik sebagai peta kualitatif; dokumentasi klasifikasi bahasa dirujuk pada Glottolog (glottolog.org); basemap OpenStreetMap contributors (openstreetmap.org); entri ini tidak menampilkan titik koordinat bahasa, tidak menampilkan batas bahasa resmi, dan tanpa angka jumlah bahasa maupun jumlah penutur; batas lisan antar bahasa tidak berupa garis tegas sehingga peta konseptual ini hanya membingkai cara berpikir kebahasaan wilayah",
    "sourceDate": "Klasifikasi bahasa pada Glottolog diperbarui berkelanjutan oleh komunitas riset kebahasaan; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Bahasa sebagai fenomena areal: penutur sebuah bahasa umumnya tersebar pada kawasan tertentu, namun wilayah tuturan lisan tidak pernah berupa garis batas tegas seperti batas administrasi (konseptual)",
        "Identitas etnik dan identitas bahasa saling berkaitan tetapi tidak identik: satu kelompok etnik dapat memakai lebih dari satu bahasa dan satu bahasa dapat dipakai lintas kelompok etnik (konseptual)",
        "Kepulauan besar seperti Sumatera, Jawa, Kalimantan, Sulawesi, dan Papua masing-masing memuat banyak bahasa daerah sehingga keanekaragaman tinggi bukan ciri satu pulau saja (konseptual)",
        "Kota tumbuh sebagai kawasan multibahasa: perpindahan penduduk ke kota menghadirkan penutur banyak bahasa dalam satu kawasan perkotaan (konseptual)",
        "Dokumentasi bahasa dilakukan lewat riset kebahasaan dan basis data klasifikasi seperti Glottolog yang mencatat bahasa beserta relasi kekerabatannya (rujukan kualitatif)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); sebaran bahasa dan kelompok etnik tidak terbaca langsung dari basemap sehingga konsep kebahasaan dibingkai sebagai lapis pemikiran di atas basemap, bukan poligon bahasa resmi",
    "scientificExplanation": "Bahasa hidup pada komunitas penutur yang tersebar secara areal, namun sebaran itu bersifat lisan dan berangsur: di tepi kawasan tuturan sebuah bahasa, penutur bahasa tetangga mulai bercampur sehingga tidak ada garis batas tegas sebagaimana batas administrasi. Dokumentasi kebahasaan modern menyimpan bahasa dalam basis data klasifikasi yang memetakan relasi kekerabatan antarbahasa, dan rujukan publik seperti Glottolog menyajikan identitas bahasa tersebut secara terbuka untuk riset. Dalam geografi, dua sifat penting perlu dipahami mahasiswa: pertama, keanekaragaman bahasa di wilayah kepulauan berkembang melalui keterpisahan ruang, karena perairan antarpulau menghambat interaksi harian sehingga bahasa berpisah perlahan; kedua, identitas etnik tidak boleh diperlakukan sebagai proksi bahasa atau sebaliknya, karena kedua kategori dibangun dari proses sosial yang berbeda. Perpindahan penduduk menuju kota menambah lapisan baru: kawasan perkotaan menjadi multibahasa sehingga peta bahasa kota berbeda dari peta bahasa kawasan asal migran. Karena data sebaran bahasa sensitif dan berubah, praktik kartografi yang bertanggung jawab menyatakan sumber, tahun akses, dan batasan data secara eksplisit daripada menggambar poligon bahasa seolah resmi.",
    "geographicInterpretation": "Telusuri basemap dari barat ke timur dan bayangkan bahwa setiap pulau besar menyimpan banyak lanskap bahasa: pilih satu pulau, lalu pikirkan mengapa wilayah pegunungan yang terpotong lembah dan wilayah pesisir yang menjadi pintu perdagangan dapat memunculkan banyak bahasa sekaligus. Kenali kota besar pada basemap dan pandang mereka sebagai kawasan pertemuan penutur dari banyak kawasan asal. Saat membaca peta seperti ini, tanyakan selalu siapa yang mendokumentasikan bahasa tersebut, apakah klasifikasinya diperbarui, dan apa arti garis pada peta karena tuturan lisan tidak pernah berupa garis tegas.",
    "analyticalQuestions": [
        "Mengapa batas antarbahasa tidak pernah berupa garis tegas sebagaimana batas administrasi, dan apa implikasinya bagi siapa pun yang menggambar peta bahasa?",
        "Bagaimana keterpisahan ruang pada wilayah kepulauan mendorong munculnya banyak bahasa, dan mengapa keanekaragaman tersebut tersebar hampir di seluruh pulau besar?",
        "Apa beda identitas etnik dengan identitas bahasa, mengapa keduanya tidak boleh saling dipakai sebagai proksi, dan bagaimana kota multibahasa memperumit pemetaan keduanya?"
    ]
}

ATLAS_RAIL = {
    "id": "atlas-rail-connectivity",
    "title": "Jaringan Kereta Api dan Konektivitas Indonesia",
    "subtitle": "Konseptual kualitatif: garis rel pada basemap nasional dibaca sebagai jaringan keterhubungan antarmoda kepulauan, tanpa angka panjang jalur dan tanpa pola layanan resmi",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [113.0, -2.0],
        "zoom": 4.3,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep jaringan rel dan konektivitas antarmoda dibaca dari basemap OpenStreetMap contributors (openstreetmap.org) yang menampilkan garis rel berdasarkan pemetaan komunitas dengan tag railway yang didokumentasikan pada wiki OpenStreetMap (wiki.openstreetmap.org/wiki/Key:railway); entri ini tanpa angka panjang jalur, tanpa data layanan resmi, dan tidak menampilkan pola jadwal; keputusan pembangunan jaringan kereta api memerlukan rujukan resmi pemerintah sehingga peta ini hanya membingkai cara analisis jaringan",
    "sourceDate": "Data jaringan rel pada OpenStreetMap diperbarui berkelanjutan oleh kontributor; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Garis rel pada basemap: infrastruktur linear yang hanya hidup sebagai jaringan bila bersemambungan melalui stasiun, persilangan, dan simpul antarmoda (konseptual)",
        "Pulau Jawa: jaringan rel yang rapat dan menyambungkan kota kota besar membentuk koridor daratan yang paling sibuk (amati kualitatif pada basemap)",
        "Sumatera: jaringan rel yang berkembang sepanjang pesisir timur dengan sambungan antarkoridor yang belum selengkap Jawa (amati kualitatif pada basemap)",
        "Sulawesi, Kalimantan, dan Papua: ketersediaan jaringan kereta api publik lebih terbatas sehingga konektivitas darat lebih bertumpu pada jalan (amati kualitatif pada basemap)",
        "Konektivitas kepulauan: perpindahan antarpulau memerlukan simpul antarmoda seperti pelabuhan penyeberangan yang menyambungkan kereta, bus, dan feri (konseptual)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); garis rel terbaca pada basemap pada tingkat zoom kota, sedangkan pada zoom nasional jaringan hanya tampak sebagai garis tipis sehingga pembacaan dilakukan bertahap",
    "scientificExplanation": "Kereta api adalah infrastruktur linear yang maknanya terletak pada pola jaringan, bukan pada satu garis tunggal: manfaat sebuah ruas rel ditentukan oleh seberapa banyak ruas lain yang tersambung padanya, seberapa banyak stasiun yang melayani permukiman di sekitarnya, dan seberapa baik ia bergabung dengan moda lain pada simpul antarmoda. Pada wilayah yang luas dan padat seperti Jawa, permintaan perjalanan antarkota yang terkonsentrasi pada koridor daratan mendorong jaringan rel yang rapat dan berlapis. Pada wilayah kepulauan, rel menghadapi hambatan geografis yang mendasar: perairan antarpulau tidak dapat dilintasi rel sehingga keterhubungan antarpulau bergantung pada simpul penyeberangan yang menyambungkan kereta dengan feri dan angkutan darat lain. Inilah konsep konektivitas dalam geografi transportasi: keterhubungan diukur dari kemudahan aliran antarlokasi melalui jaringan, dan keputusan membangun ruas baru dinilai dari perannya memperbaiki struktur jaringan, bukan sekadar menambah panjang garis. Basemap OpenStreetMap memetakan rel melalui kontribusi komunitas dengan tag railway yang didokumentasikan terbuka, sehingga peta ini cocok untuk melatih pembacaan jaringan, tetapi analisis perencanaan resmi tetap menuntut data resmi pemerintah sebagai rujukan.",
    "geographicInterpretation": "Mulai dari zoom nasional dan amati di pulau mana garis rel terkonsentrasi, lalu perbesar ke satu koridor di Jawa dan satu koridor di Sumatera untuk membandingkan kerapian jaringan. Ikuti garis rel sampai ujungnya dan cari lokasi yang menyambungkan rel dengan pelabuhan penyeberangan, karena di titik itulah jaringan darat bertemu jaringan laut. Tanyakan pada setiap simpul: moda apa yang bertemu di sini, apa yang terjadi bila simpul itu lumpuh, dan wilayah mana yang paling jauh dari jaringan rel sehingga bergantung penuh pada jalan.",
    "analyticalQuestions": [
        "Mengapa struktur kepulauan menjadikan kereta api tidak dapat sendirinya menyelesaikan konektivitas antarpulau, dan peran apa dijalankan simpul penyeberangan antarmoda?",
        "Mengapa jaringan rel lebih rapat pada koridor daratan berpenduduk padat seperti Jawa dibanding pulau lain, dan bagaimana permintaan perjalanan menjelaskan perbedaan itu secara kualitatif?",
        "Bagaimana membedakan menambah ruas rel dengan memperbaiki struktur jaringan, dan mengapa analisis konektivitas menilai posisi sebuah ruas dalam jaringan alih alih panjangnya?"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    atlas = doc["atlas"]
    model = [a for a in atlas if a["id"] == "atlas-strategic-strait"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (ATLAS_LANG, ATLAS_RAIL):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {a["id"] for a in atlas}
    for new in (ATLAS_LANG, ATLAS_RAIL):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. nol em dash / en dash
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(ATLAS_LANG); walk(ATLAS_RAIL)

    # 4. snapshot byte lama (append-only)
    before_dump = json.dumps(atlas, ensure_ascii=False)

    atlas.append(ATLAS_LANG)
    atlas.append(ATLAS_RAIL)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 5. verifikasi ulang setelah tulis
    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["atlas"]) == len(atlas), "jumlah atlas tidak konsisten"
    ids = [a["id"] for a in after["atlas"]]
    assert len(ids) == len(set(ids)), "id tidak unik setelah append"

    print(f"OK: atlas.json kini {len(after['atlas'])} entri")
    print(f"  + {ATLAS_LANG['id']} (kind {ATLAS_LANG['kind']}, basemap {ATLAS_LANG['mapStyle']['basemap']})")
    print(f"  + {ATLAS_RAIL['id']} (kind {ATLAS_RAIL['kind']}, basemap {ATLAS_RAIL['mapStyle']['basemap']})")
    # 6. entri lama byte identik (append-only)
    assert json.dumps(after["atlas"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
