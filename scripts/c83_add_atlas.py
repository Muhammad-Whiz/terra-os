# -*- coding: utf-8 -*-
"""C-83: tambah 2 entri atlas kualitatif konseptual (lanskap lereng dan pembacaan
risiko longsor tanpa zonasi resmi; irigasi tradisional dan tata air masyarakat) ke atlas.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash;
tanpa angka dan tanpa daftar resmi dihafal.
Referensi diverifikasi curl 200:
- opentopomap.org (basemap topografi dengan data SRTM)
- tanahair.indonesia.go.id/demnas/ (DEMNAS BIG, atribusi wajib)
- docs.qgis.org/3.44 processing_algs qgis rasterterrainanalysis (algoritma Slope)
- www.unesco.org (konsep lanskap budaya melalui proses resmi)
- www.bmkg.go.id (rujukan musiman kualitatif)"""
import json

PATH = "content/curated/atlas.json"

ATLAS_LERENG = {
    "id": "atlas-lereng-longsoor",
    "title": "Lanskap Lereng dan Pembacaan Risiko Longsor",
    "subtitle": "Konseptual kualitatif: lereng dibaca dari basemap topografi sebagai lapisan pemikiran awal, tanpa zonasi resmi, tanpa angka, dan tanpa klaim bahaya per titik",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [110.0, -6.8],
        "zoom": 4.5,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep pembacaan lereng sebagai peta kualitatif; basemap OpenTopoMap dengan data SRTM (opentopomap.org) memperlihatkan kontur dan kepadatan garis tinggi sebagai petunjuk kemiringan; DEM nasional DEMNAS dirujuk pada portal tanahair.indonesia.go.id/demnas dengan atribusi BADAN INFORMASI GEOSPASIAL; mekanisme perhitungan kemiringan dirujuk pada algoritma Slope kelompok Raster terrain analysis dokumentasi QGIS (docs.qgis.org); entri ini tidak mencantumkan peta zonasi rawan longsor resmi karena penetapan zona bahaya merupakan proses resmi yang wajib dirujuk pada dokumen penataan ruang dan lembaga berwenang, serta tanpa angka luas maupun jumlah titik; rujukan silang jaringan sungai dan daerah aliran sungai lihat atlas-das-major, morfologi vulkanik lihat atlas-volcano-morphology, dan kerangka pemanfaatan ruang lihat atlas-spatial-planning pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap per tanggal akses; DEMNAS diperbarui oleh lembaga sumbernya",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Kepadatan garis kontur sebagai petunjuk mata: garis tinggi yang rapat memperlihatkan lereng terjal dan garis yang renggang memperlihatkan permukaan landai pada basemap topografi (konseptual)",
        "Keluarga lanskap lereng: tepian pegunungan lipat, dinding kaldera dan kawah, bahu perbukitan gundukan gunung api, serta escarpment pataan yang membentuk tangga lanskap Indonesia (konseptual)",
        "Kondisi pemicu pembacaan awal: curah hujan musiman, pemotongan lereng, getaran, dan perubahan tataguna lahan adalah hal yang dibaca sebagai konteks, bukan sebagai perhitungan bahaya (rujukan kualitatif)",
        "Perbedaan lereng dengan risiko: kemiringan hanyalah salah satu faktor pembacaan, sementara penetapan rawan longsor menuntut penilaian resmi lintas faktor dan lembaga berwenang (batasan metode)",
        "DEM sebagai pintu masuk ukuran: produk DEM nasional memungkinkan perhitungan kemiringan pada CRS meter untuk kebutuhan akademik, tanpa menggantikan penilaian resmi (keterbatasan data)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); zona rawan longsor resmi tidak tergambar pada basemap sehingga entri ini membingkai lereng sebagai lapisan pembacaan awal, bukan poligon penetapan bahaya",
    "scientificExplanation": "Kemiringan lereng adalah kemiringan permukaan terhadap bidang horizontal yang dihitung dari perubahan tinggi sel terhadap tetangganya pada model elevasi; pada QGIS mekanisme ini diwujudkan algoritma Slope pada kelompok Raster terrain analysis sebagaimana didokumentasikan, dengan prasyarat CRS proyeksi agar satuan horizontal dan vertikal selaras. Pada basemap topografi, pembacaan tanpa alat memanfaatkan pola garis kontur: kontur rapat menandai lereng terjal dan kontur renggang menandai permukaan landai, sehingga bentuk tepian, dinding kaldera, dan bahu perbukitan gunung api dapat dikenali dari sebaran garisnya sebagaimana morfologi vulkanik diuraikan entri atlas-volcano-morphology. Pembacaan risiko longsor membutuhkan lebih banyak daripada kemiringan: hujan musiman sebagaimana konteks entri atlas-monsoon-rain, kondisi batuan dan tanah, pemotongan lereng oleh pembangunan, getaran, serta tataguna lahan bekerja bersama, dan menggabungkan semua faktor itu secara resmi adalah kewenangan penilaian lembaga berwenang yang menghasilkan peta zonasi pada dokumen penataan ruang sebagaimana kerangkanya diuraikan entri atlas-spatial-planning. Karena itu entri ini menempatkan lereng sebagai lapisan pemikiran awal: alat baca visual dan perhitungan DEM memperlihatkan geometri permukaan, sedangkan status rawan hanya boleh dirujuk pada hasil penilaian resmi.",
    "geographicInterpretation": "Telusuri basemap topografi pada satu pegunungan pilihan dan amati di mana garis kontur paling rapat, lalu hubungkan pola itu dengan tepian dan dinding kaldera yang terbaca; tandai kawasan permukiman yang tampak dekat tepian terjal dan rumuskan pertanyaan penilaian yang harus dijawab lembaga berwenang sebelum suatu lokasi dapat dinyatakan rawan atau aman.",
    "analyticalQuestions": [
        "Mengapa kepadatan garis kontur dapat menjadi petunjuk kemiringan pada basemap topografi, dan kapan petunjuk visual itu tidak cukup untuk pembacaan yang bertanggung jawab?",
        "Mengapa kemiringan saja tidak cukup untuk menyatakan suatu lokasi rawan longsor, dan faktor apa saja yang masuk dalam penilaian resmi lembaga berwenang?",
        "Bagaimana perhitungan kemiringan dari DEM nasional pada CRS meter mendukung kajian akademik tanpa menggantikan peta zonasi resmi, dan apa batas penggunaannya?"
    ]
}

ATLAS_IRIGASI = {
    "id": "atlas-irigasi-tata-air",
    "title": "Irigasi Tradisional dan Tata Air Masyarakat",
    "subtitle": "Konseptual kualitatif: sistem irigasi komunal dan gotong royong tata air dibaca di atas basemap OpenStreetMap, tanpa daftar resmi dihafal dan tanpa angka",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [110.5, -7.6],
        "zoom": 4.6,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep irigasi tradisional dan tata air masyarakat sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; pengakuan sistem lanskap budaya melalui proses resmi dirujuk pada portal UNESCO (unesco.org) tanpa mencantumkan daftar kawasan tertentu karena penetapan berubah melalui proses; rujukan musiman hujan kualitatif pada portal BMKG (bmkg.go.id); entri ini tidak menyebut angka luas persawahan maupun jumlah saluran, dan daftar sah sistem irigasi resmi wajib dirujuk pada dokumen kementerian pekerjaan umum dan lembaga berwenang; rujukan silang jaringan sungai dan daerah aliran sungai lihat atlas-das-major, hujan musiman lihat atlas-monsoon-rain, dan kesuburan tanah vulkanik lihat atlas-volcanic-soil pada atlas ini",
    "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Irigasi komunal sebagai warisan teknis: saluran induk dan pembagi yang dibangun serta dirawat masyarakat untuk membagi air secara adil ke petak sawah bergiliran (konseptual)",
        "Struktur pembagi dan pengatur giliran: bangunan kecil yang mengarahkan aliran dan kesepakatan sosial yang mengatur urutan penerimaan air antarkelompok petani (konseptual)",
        "Tata air atas dan bawah: sistem di lereng vulkanik menyadap aliran pegunungan untuk sawah bertingkat, sementara sistem dataran mengikuti alur sungai dan muara (konseptual)",
        "Pengakuan melalui proses resmi: lanskap budaya yang menggabungkan irigasi, ritual, dan tata ruang dapat diakui melalui proses penilaian resmi sehingga daftarnya sah bila dirujuk pada portal resmi (rujukan kualitatif)",
        "Musim sebagai irama: pergantian musim hujan dan kemarau mengatur jadwal pengisian saluran dan giliran tanam sebagaimana konteks musiman BMKG (rujukan kualitatif)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); saluran irigasi tidak selengkapnya tergambar pada basemap sehingga entri ini membingkai tata air masyarakat sebagai lapisan pemikiran di atas peta umum, bukan poligon jaringan resmi",
    "scientificExplanation": "Irigasi tradisional adalah sistem pemberian air tanaman yang dirancang, dibangun, dan dikelola masyarakat: air dibawa dari sumber di dataran tinggi melalui saluran induk, dibagi oleh struktur pembagi ke cabang, lalu diatur giliran penerimaannya oleh kesepakatan sosial yang diwariskan lintas generasi. Geografis Indonesia memberi latar khas bagi sistem ini: lereng vulkanik dengan tanah subur sebagaimana diuraikan entri atlas-volcanic-soil memungkinkan sawah bertingkat yang menyadap aliran pegunungan, dataran aluvial mengikuti alur sungai pada daerah aliran sungai sebagaimana diuraikan entri atlas-das-major, dan irama hujan musiman sebagaimana konteks entri atlas-monsoon-rain menentukan kapan saluran penuh dan kapan giliran tanam dilakukan. Tata air masyarakat bukan hanya urusan teknik tetapi urusan kelembagaan: pembagian adil air memerlukan aturan giliran, penjagaan saluran bersama, dan penyelesaian sengketa, sehingga sistem irigasi tradisional juga merupakan sistem sosial yang terbaca pada lanskap. Pengakuan internasional atas lanskap budaya yang menggabungkan teknik irigasi dengan ritual dan tata ruang bekerja melalui proses penilaian resmi UNESCO, dan daftar sahnya selalu berubah melalui proses tersebut sehingga wajib dirujuk pada portal resmi; pada sisi kebijakan nasional, jaringan irigasi resmi merupakan kewenangan kementerian pekerjaan umum sehingga pembacaan peta harus membedakan warisan komunal dari jaringan resmi yang terdokumentasi.",
    "geographicInterpretation": "Telusuri basemap OpenStreetMap dari pegunungan menuju pesisir pada satu pulau pilihan dan amati pola sawah serta saluran yang menyertai lembah; bayangkan bagaimana air dibagi dari hulu ke hilir dengan giliran antarkelompok petani, lalu hubungkan pola itu dengan musim hujan dan kesuburan tanah sebelum menarik kesimpulan tentang keberlanjutan sistem tata air tersebut.",
    "analyticalQuestions": [
        "Mengapa sistem irigasi tradisional sering digambarkan sebagai sistem sosial selain sistem teknik, dan peran apa yang dimainkan aturan giliran air bagi keadilan antarpetani?",
        "Bagaimana lanskap lereng vulkanik dan irama hujan musiman membentuk perbedaan sistem tata air di dataran tinggi dan dataran rendah?",
        "Mengapa daftar sistem irigasi yang diakui resmi tidak boleh digambar bebas di atas peta, dan sumber apa yang sah untuk merujuk pengakuannya?"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    atl = doc["atlas"]
    model = [a for a in atl if a["id"] == "atlas-geopark-heritage"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (ATLAS_LERENG, ATLAS_IRIGASI):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {a["id"] for a in atl}
    for new in (ATLAS_LERENG, ATLAS_IRIGASI):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. rujukan silang merujuk entri yang benar benar ada
    ids = {a["id"] for a in atl}
    for ref in ("atlas-das-major", "atlas-volcano-morphology", "atlas-spatial-planning",
                "atlas-monsoon-rain", "atlas-volcanic-soil"):
        assert ref in ids, f"rujukan silang tidak ada: {ref}"

    # 4. nol em dash / en dash pada kedua entri
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(ATLAS_LERENG); walk(ATLAS_IRIGASI)

    # 5. snapshot byte lama (append-only)
    before_dump = json.dumps(atl, ensure_ascii=False)

    atl.append(ATLAS_LERENG)
    atl.append(ATLAS_IRIGASI)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 6. verifikasi ulang setelah tulis
    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["atlas"]) == len(atl), "jumlah atlas tidak konsisten"
    ids2 = [a["id"] for a in after["atlas"]]
    assert len(ids2) == len(set(ids2)), "id tidak unik setelah append"

    print(f"OK: atlas.json kini {len(after['atlas'])} entri")
    print(f"  + {ATLAS_LERENG['id']}")
    print(f"  + {ATLAS_IRIGASI['id']}")
    # 7. entri lama byte identik (append-only)
    assert json.dumps(after["atlas"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
