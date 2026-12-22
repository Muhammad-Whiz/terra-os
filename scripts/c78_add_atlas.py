# -*- coding: utf-8 -*-
"""C-78: tambah 2 entri atlas kualitatif konseptual (arsitektur vernakular dan
rumah tradisional; musim angin dan pelayaran tradisional) ke atlas.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash;
tanpa daftar resmi dihafal dan tanpa angka fabrikasi.
Referensi diverifikasi curl 200:
- wiki.openstreetmap.org/wiki/Key:building (tag bangunan pada basemap)
- www.bmkg.go.id (utama) dan www.bmkg.go.id/iklim/prediksi-musim (Prediksi Musim)
- dataonline.bmkg.go.id (portal data online BMKG)
- basemap OpenStreetMap openstreetmap.org"""
import json

PATH = "content/curated/atlas.json"

ATLAS_VERNAKULAR = {
    "id": "atlas-vernakular-arsitektur",
    "title": "Arsitektur Vernakular dan Rumah Tradisional",
    "subtitle": "Konseptual kualitatif: keragaman bangunan vernakular Indonesia dibaca sebagai lapisan pemikiran di atas basemap OpenStreetMap, tanpa daftar resmi dihafal dan tanpa angka",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [113.5, -1.5],
        "zoom": 4.3,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep arsitektur vernakular sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; konteks tag bangunan pada data OpenStreetMap dirujuk pada wiki resmi OSM halaman Key:building (wiki.openstreetmap.org); entri ini tidak mencantumkan daftar rumah adat tertentu maupun jumlahnya karena kesahihan daftar bergantung pada sumber resmi yang berubah melalui proses budaya, serta tanpa angka apa pun; rujukan silang keragaman bahasa dan budaya lokal lihat atlas-language-diversity, pola permukiman pinggiran kota lihat atlas-urban-fringe, dan sebaran penduduk lihat atlas-population-density pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Arsitektur vernakular: bangunan yang tumbuh dari kebutuhan iklim, material lokal, dan tata hidup masyarakat setempat, dikerjakan oleh tukang dan penghuninya sendiri bukan oleh arsitek formal (konseptual)",
        "Rumah tradisional sebagai kategori budaya: bentuk rumah yang diakui masyarakat sebagai identitas kelompok, kerap terkait upacara dan tatanan sosial, sehingga daftarnya sah hanya bila dirujuk pada sumber budaya resmi masing masing daerah (rujukan kualitatif)",
        "Adaptasi iklim pada bentuk atap, ventilasi, dan panggung: permukaan atap curam melepas hujan tropis, bukaan silang menggerakkan udara, dan struktur terangkat menghindari kelembapan tanah (konseptual)",
        "Material lokal sebagai jejak geografi: kayu, bambu, ijuk, daun rumbia, hingga batu berada dekat sumbernya sehingga material bangunan menjadi petunjuk lanskap di sekitarnya (konseptual)",
        "Bangunan pada basemap: OpenStreetMap memuat poligon building untuk banyak kawasan, namun atribut tradisional tidak selalu lengkap sehingga pembacaan vernakular tetap memerlukan rujukan budaya di luar peta (keterbatasan data)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); bangunan vernakular tidak terbaca sebagai kategori khusus pada basemap sehingga entri ini membingkai arsitektur vernakular sebagai kacamata kultural di atas peta umum, bukan poligon resmi",
    "scientificExplanation": "Arsitektur vernakular adalah tradisi membangun yang dipelajari lintas generasi tanpa perantara arsitek profesional: bentuk bangunan merespons iklim tropis lewat atap curam dan ventilasi silang, merespons tanah lembap atau banjir lewat struktur panggung, dan merespons ketersediaan material lewat kayu, bambu, atau pelepah dari lingkungan terdekat. Karena respons itu spesifik tempat, keragaman arsitektur vernakular di Indonesia mengikuti keragaman lanskap dan masyarakatnya, sejajar dengan keragaman bahasa yang diuraikan entri atlas-language-diversity. Rumah tradisional beririsan dengan vernakular tetapi menambah dimensi sosial: bentuk tertentu dipertahankan karena menyimpan makna upacara, hierarki, dan identitas kelompok, dan penetapan mana yang diakui sebagai rumah adat di suatu daerah merupakan proses budaya yang sah hanya melalui sumber resmi setempat, bukan melalui daftar yang dihafal lalu digambar bebas. Pada peta, keterbatasan perlu jujur diakui: basemap OpenStreetMap memuat banyak poligon bangunan, tetapi belum selalu membedakan bangunan vernakular dari bangunan umum sehingga pembacaan memerlukan rujukan budaya di luar peta; justru kesadaran akan keterbatasan inilah yang membedakan membaca peta dari mengklaim peta.",
    "geographicInterpretation": "Telusuri basemap OpenStreetMap dari pesisir menuju pegunungan pada satu pulau pilihan dan amati bagaimana pola permukiman mengikuti lahan: berderet di jalur pantai, menyebar di dataran, atau bergerombol di lereng yang aman. Bayangkan material apa yang tersedia di tiap lanskap tersebut dan bagaimana bentuk atap serta panggung merespons hujan dan kelembapan, lalu bandingkan dugaan Anda dengan keragaman budaya lokal sebelum menarik kesimpulan.",
    "analyticalQuestions": [
        "Mengapa bentuk rumah vernakular di dua wilayah yang iklimnya mirip dapat tetap berbeda, dan peran apa yang dimainkan tatanan sosial di samping faktor iklim?",
        "Mengapa daftar rumah adat tidak boleh digambar bebas di atas peta tanpa rujukan sumber budaya resmi daerah, dan apa dampaknya bagi masyarakat pemilik tradisi bila daftar keliru?",
        "Bagaimana basemap OpenStreetMap dapat membantu sekaligus membatasi pembacaan arsitektur vernakular, dan langkah apa yang tepat sebelum mengklaim sebuah bangunan sebagai bangunan tradisional di peta?"
    ]
}

ATLAS_ANGIN = {
    "id": "atlas-angin-pelayaran",
    "title": "Musim Angin dan Pelayaran Tradisional Nusantara",
    "subtitle": "Konseptual kualitatif: pergantian musim angin sebagai jendela memahami pelayaran tradisional di atas basemap OpenStreetMap, rujukan musiman BMKG, tanpa angka dan tanpa rute terukur",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [113.0, -3.5],
        "zoom": 4.2,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep musim angin dan pelayaran tradisional sebagai peta kualitatif; dinamika musiman Indonesia dirujuk pada portal resmi BMKG halaman Prediksi Musim (bmkg.go.id/iklim/prediksi-musim) dan portal data online BMKG (dataonline.bmkg.go.id); basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan rute pelayaran terukur maupun kecepatan angka karena pembacaan bersifat konseptual, serta tanpa angka apa pun; rujukan silang hujan musiman lihat atlas-monsoon-rain, selat strategis pelayaran modern lihat atlas-strategic-strait, dan keragaman bahasa maritim lihat atlas-language-diversity pada atlas ini",
    "sourceDate": "Prediksi musim BMKG diperbarui berkala melalui proses resmi; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Pergantian musim angin: pembalikan arah angin periodik yang dibawa pergeseran sabuk tekanan mengikuti matahari, menjadi irama alami Nusantara (konseptual)",
        "Fase angin dari arah barat dan fase angin dari arah timur: dua fase yang bergantian sepanjang tahun dan memengaruhi hujan serta kondisi laut (rujukan kualitatif BMKG)",
        "Pelayaran tradisional menunggu musim: pelayar Nusantara membaca arah angin dan arus untuk mengatur kapan berlayar dan kapan berhenti di pelabuhan (konseptual)",
        "Selat dan muara sebagai simpul: jalur air sempit antar pulau menjadi titik temu dan tempat berhenti yang menghidupkan pelabuhan serta pasar pesisir (konseptual)",
        "Batasi klaim: arah angin bervariasi antar tahun dan antar wilayah sehingga bacaan musiman sah bila merujuk prakiraan resmi BMKG, bukan pola yang dihafal (keterbatasan metode)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); rute pelayaran tradisional tidak digambar sebagai poligon resmi sehingga entri ini membingkai musim angin sebagai lapisan waktu di atas peta ruang",
    "scientificExplanation": "Iklim Indonesia diatur oleh pembalikan arah angin periodik yang dikenal sebagai musim angin atau monsun: ketika sabuk tekanan mengikuti posisi matahari berpindah belahan bumi, arah angin permukaan di Nusantara ikut membalik antara fase dari arah barat dan fase dari arah timur, dan pembalikan itu membawa perubahan curah hujan sebagaimana diuraikan entri atlas-monsoon-rain. BMKG memantau dan memprediksi pergantian musim melalui analisis data observasi yang diterbitkan pada halaman Prediksi Musim dan portal data online resminya, sehingga rujukan bacaan musiman yang sah selalu berupa prakiraan resmi yang berjalan, bukan pola kalender yang dihafal. Latar geografis kepulauan menjadikan angin bukan sekadar fenomena atmosfer melainkan struktur waktu bagi masyarakat bahari: pelayar tradisional membaca arah angin dan arus untuk mengatur jadwal berlayar, memilih selat dan muara sebagai simpul berhenti, dan menghidupkan pelabuhan pesisir yang kemudian tumbuh menjadi pasar dan perkotaan. Pelayaran modern pada selat strategis sebagaimana diuraikan entri atlas-strategic-strait beroperasi hampir sepanjang tahun dengan teknologi, tetapi logika membaca musim masih hidup pada nelayan kecil dan pelayar tradisional, sehingga memahami musim angin berarti memahami keterkaitan atmosfer, laut, dan budaya dalam satu sistem geografis.",
    "geographicInterpretation": "Telusuri basemap OpenStreetMap antara pulau besar dan perhatikan selat serta muara yang membentuk simpul jalur air; bayangkan fase angin dari barat dan fase angin dari timur bergantian di atas peta tersebut dan tanyakan bagaimana pelayar kuno mengatur waktu berlayar serta berhenti, lalu hubungkan pola itu dengan pertumbuhan pelabuhan dan pasar pesisir yang terlihat pada peta hari ini.",
    "analyticalQuestions": [
        "Mengapa arah angin di Nusantara membalik secara periodik sepanjang tahun, dan apa kaitan pembalikan itu dengan pola hujan yang diuraikan entri atlas-monsoon-rain?",
        "Bagaimana pelayar tradisional memanfaatkan pengetahuan musim angin untuk mengatur pelayaran, dan mengapa pengetahuan tersebut hanya sah dipakai bersama rujukan prakiraan resmi BMKG?",
        "Mengapa selat dan muara tumbuh menjadi simpul pelabuhan serta pasar pesisir, dan bagaimana posisi tersebut berubah peran pada era pelayaran modern?"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    atl = doc["atlas"]
    model = [a for a in atl if a["id"] == "atlas-geopark-heritage"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (ATLAS_VERNAKULAR, ATLAS_ANGIN):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {a["id"] for a in atl}
    for new in (ATLAS_VERNAKULAR, ATLAS_ANGIN):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. nol em dash / en dash pada kedua entri
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(ATLAS_VERNAKULAR); walk(ATLAS_ANGIN)

    # 4. snapshot byte lama (append-only)
    before_dump = json.dumps(atl, ensure_ascii=False)

    atl.append(ATLAS_VERNAKULAR)
    atl.append(ATLAS_ANGIN)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 5. verifikasi ulang setelah tulis
    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["atlas"]) == len(atl), "jumlah atlas tidak konsisten"
    ids = [a["id"] for a in after["atlas"]]
    assert len(ids) == len(set(ids)), "id tidak unik setelah append"

    print(f"OK: atlas.json kini {len(after['atlas'])} entri")
    print(f"  + {ATLAS_VERNAKULAR['id']}")
    print(f"  + {ATLAS_ANGIN['id']}")
    # 6. entri lama byte identik (append-only)
    assert json.dumps(after["atlas"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
