# -*- coding: utf-8 -*-
"""C-73: tambah 2 entri atlas konseptual kualitatif (koridor satw liar dan konektivitas
habitat; geopark dan warisan geologi) ke atlas.json.
Aturan: schema kunci dan urutan kunci identik entri model atlas-strategic-strait; append-only;
tanpa em/en dash; tanpa angka fabrikasi; tanpa daftar kawasan yang tidak terverifikasi.
Referensi diverifikasi curl: unesco.org/en/global-geoparks 200; klhk.go.id 000 dari sandbox
(konvensi: tidak diklaim mati, dikutip sebagai sumber kementerian sebagaimana entri C-58)."""
import json

PATH = "content/curated/atlas.json"

ATLAS_CORRIDOR = {
    "id": "atlas-wildlife-corridor",
    "title": "Koridor Satw Liar dan Konektivitas Habitat",
    "subtitle": "Konseptual kualitatif: sambungan habitat pada mosaik tutupan lahan dibaca di atas basemap topografi, tanpa poligon koridor resmi dan tanpa angka luas",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [113.0, -0.5],
        "zoom": 4.3,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep konektivitas habitat dan koridor satw liar sebagai peta kualitatif; kebijakan konservasi dan data kawasan hutan dirujuk pada Kementerian Kehutanan (klhk.go.id) yang aksesnya dari lingkungan pengembangan dibatasi sehingga rujukan resmi wajib dicek langsung; basemap OpenTopoMap dengan data SRTM (opentopomap.org); entri ini tidak menampilkan poligon koridor resmi, tidak menampilkan sebaran satw, dan tanpa angka luas habitat; rujukan silang entri fungsi kawasan hutan lihat atlas-forest-function dan entri restorasi lihat atlas-mangrove-restoration pada atlas ini",
    "sourceDate": "Kebijakan dan data kawasan hutan diperbarui oleh kementerian melalui proses resmi; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Habitat sebagai kawasan hidup: satw membutuhkan kawasan dengan sumber pangan, tempat berlindung, dan ruang bergerak yang terhubung antarbagian (konseptual)",
        "Fragmen habitat: pembukaan lahan memecah hutan menjadi potongan potongan yang terpisah sehingga pergerakan satw antarfragmen tersendat (konseptual)",
        "Koridor sebagai sambungan: jalur vegetasi yang menyambungkan fragmen memungkinkan satw berpindah, mencari pasangan, dan mengejar sumber pangan tanpa melintasi kawasan terbuka yang luas (konseptual)",
        "Topografi sebagai kerangka: koridor mengikuti bentuk lahan seperti punggungan dan lembah sehingga basemap topografi menjadi lapisan berpikir yang tepat sebelum poligon resmi diperiksa (konseptual)",
        "Data resmi sebagai fondasi: penetapan koridor konservasi memerlukan rujukan kementerian dan proses perencanaan resmi; peta konseptual ini hanya membingkai cara analisis, bukan batas koridor yang sah"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); sebaran satw dan batas koridor resmi tidak terbaca dari basemap sehingga konsep konektivitas dibingkai sebagai lapisan pemikiran di atas topografi, bukan poligon resmi",
    "scientificExplanation": "Konektivitas habitat menjelaskan seberapa mudah satw bergerak antarbagian kawasan hidupnya. Ketika pembukaan lahan memecah hutan menjadi fragmen, populasi satw terpisah menjadi kelompok kecil yang saling terputus: keanekaragaman genetik menyempit, risiko kepunahan lokal meningkat, dan satw terpaksa melintasi kawasan terbuka yang berbahaya. Koridor satw liar menjawab masalah itu dengan memulihkan sambungan: jalur vegetasi yang relatif lebar dan bersambung memberi ruang bergerak yang aman antarfragmen. Geografi koridor tidak bebas dari bentuk lahan: punggungan, lembah, dan hulu sungai menentukan jalur yang efisien dan menghindari lereng curam, sehingga basemap topografi menjadi alasan utama pemilihan lapisan pada entri ini. Di wilayah kepulauan, konektivitas menghadapi batas biogeografi yang mendasar: perairan memisahkan populasi antarpulau sehingga koridor darat hanya bermakna di dalam satu pulau atau satu daratan besar. Analisis konektivitas yang sungguh sungguhan menuntut data tutupan lahan terperinci, sebaran satw dari riset resmi, dan rujukan kementerian; entri konseptual ini menanamkan kerangka berpikirnya sebelum mahasiswa menyentuh data resmi tersebut.",
    "geographicInterpretation": "Baca basemap topografi dengan mengikuti rantai hutan: mulai dari satu blok hutan lebar, telusuri ke arah blok lain dan temukan di mana pembukaan lahan menyela rantai itu, lalu bayangkan bentuk lahan mana yang paling wajar dijadikan sambungan karena lerengnya landai dan tetap berpohon. Bandingkan pulau besar seperti Kalimantan, Sumatera, dan Papua dengan pulau kecil: di mana rantai habitat paling mudah terputus oleh satu koridor jalan, dan di mana perairan membuat konektivitas darat berhenti sejak awal.",
    "analyticalQuestions": [
        "Mengapa pemecahan habitat menjadi fragmen menurunkan peluang bertahan populasi satw, dan peran apa dijalankan koridor vegetasi dalam memulihkan sambungan itu?",
        "Bagaimana bentuk lahan seperti punggungan dan lembah menentukan jalur koridor yang efisien, dan mengapa basemap topografi lebih tepat daripada basemap jalan untuk membingkai analisis ini?",
        "Apa akibat wilayah kepulauan bagi konektivitas habitat antarpulau, dan mengapa penetapan koridor resmi menuntut rujukan kementerian alih alih digambar bebas dari basemap?"
    ]
}

ATLAS_GEOPARK = {
    "id": "atlas-geopark-heritage",
    "title": "Geopark dan Warisan Geologi Indonesia",
    "subtitle": "Konseptual kualitatif: keragaman geologi sebagai potensi kawasan geopark dibaca di atas basemap topografi, tanpa daftar kawasan resmi dan tanpa angka",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [113.0, -1.0],
        "zoom": 4.3,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep geopark dan warisan geologi sebagai peta kualitatif; program UNESCO Global Geoparks dirujuk pada portal resmi UNESCO (unesco.org); basemap OpenTopoMap dengan data SRTM (opentopomap.org); entri ini tidak mencantumkan daftar kawasan geopark tertentu karena penetapan resmi berubah melalui proses dan wajib dirujuk pada portal resmi, serta tanpa angka luas maupun jumlah kawasan; rujukan silang entri kegunaan bumi lihat atlas-geothermal, entri karst lihat atlas-karst, dan entri morfologi vulkanik lihat atlas-volcano-morphology pada atlas ini",
    "sourceDate": "Program UNESCO Global Geoparks dan penetapan kawasan diperbarui melalui proses resmi; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Keragaman geologi (geodiversity): variasi batuan, bentuk lahan, dan proses bumi seperti jalur vulkanik, kawasan karst, dan pantai terangkat yang membentuk lanskap Indonesia (konseptual)",
        "Warisan geologi: unsur geologi bernilai tinggi untuk ilmu pengetahuan dan pendidikan, misalnya bentuk gunung api yang utuh, morfologi karst yang khas, atau jejak proses bumi purba (konseptual)",
        "Geopark sebagai kawasan bermata tiga: warisan geologi dikelola bersama pendidikan dan pembangunan berkelanjutan agar manfaatnya mengalir ke masyarakat lokal (konseptual)",
        "Pengakuan melalui proses resmi: status kawasan geopark ditetapkan melalui penilaian nasional dan program UNESCO Global Geoparks, sehingga daftar sah selalu dirujuk pada portal resmi (rujukan kualitatif)",
        "Topografi sebagai pintu masuk: basemap topografi memperlihatkan bentuk lahan yang menjadi bukti pertama warisan geologi sebelum pemeriksaan lapangan (konseptual)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); batas kawasan geopark resmi tidak terbaca dari basemap sehingga entri ini membingkai keragaman geologi sebagai lapisan pemikiran, bukan poligon penetapan resmi",
    "scientificExplanation": "Keragaman geologi atau geodiversity adalah variasi unsur tidak hidup bumi: batuan, bentuk lahan, tanah, dan proses yang membentuknya. Ketika unsur itu bernilai tinggi bagi ilmu pengetahuan dan pendidikan, ia disebut warisan geologi, dan kawasan yang mengelola warisan itu bersama pendidikan serta pembangunan berkelanjutan disebut geopark. Indonesia duduk di atas fondasi geologi yang melimpah untuk konsep ini: jalur vulkanik yang membentuk morfologi gunung api sebagaimana diuraikan entri atlas-volcano-morphology, kawasan karst dengan sistem pelarutan batugamping sebagaimana diuraikan entri atlas-karst, dan aktivitas panas bumi sebagaimana diuraikan entri atlas-geothermal. Pengakuan status geopark bukan urusan penggambaran bebas: penetapan melalui penilaian resmi nasional dan program UNESCO Global Geoparks menuntut bukti nilai ilmiah, rencana pengelolaan, serta keterlibatan masyarakat, dan daftar kawasan sah selalu berubah melalui proses tersebut sehingga wajib dirujuk pada portal resmi. Nilai khas geopark terletak pada penyaluran manfaat: geowisata dan pendidikan geologi memindahkan ekonomi ke komunitas lokal tanpa merusak warisan yang menjadi modalnya, sehingga konservasi dan pembangunan bekerja pada satu kawasan yang sama.",
    "geographicInterpretation": "Telusuri basemap topografi Indonesia sambil mengingat tiga keluarga warisan geologi: bentuk gunung api yang teratur di sepanjang busur vulkanik, permukaan karst yang bercekung pada kawasan batugamping, dan ciri panas bumi di sekitar sistem vulkanik. Pilih satu wilayah dan uraikan unsur geologinya yang paling bernilai untuk pendidikan, lalu tanyakan bagaimana masyarakat sekitar dapat merasakan manfaat ekonominya tanpa mengorbankan warisan itu.",
    "analyticalQuestions": [
        "Apa beda geodiversity dengan biodiversity, dan mengapa keduanya sama sama penting namun warisan geologi sering terabaikan dalam percakapan konservasi?",
        "Mengapa status geopark harus ditetapkan melalui proses penilaian resmi dan portal UNESCO, dan apa risikonya bila daftar kawasan digambar bebas tanpa rujukan sah?",
        "Bagaimana konsep kawasan bermata tiga geopark menyatukan warisan geologi, pendidikan, dan pembangunan berkelanjutan, dan peran apa dijalankan masyarakat lokal di dalamnya?"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    atlas = doc["atlas"]
    model = [a for a in atlas if a["id"] == "atlas-strategic-strait"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (ATLAS_CORRIDOR, ATLAS_GEOPARK):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {a["id"] for a in atlas}
    for new in (ATLAS_CORRIDOR, ATLAS_GEOPARK):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. nol em dash / en dash
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(ATLAS_CORRIDOR); walk(ATLAS_GEOPARK)

    # 4. snapshot byte lama (append-only)
    before_dump = json.dumps(atlas, ensure_ascii=False)

    atlas.append(ATLAS_CORRIDOR)
    atlas.append(ATLAS_GEOPARK)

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
    print(f"  + {ATLAS_CORRIDOR['id']} (basemap {ATLAS_CORRIDOR['mapStyle']['basemap']})")
    print(f"  + {ATLAS_GEOPARK['id']} (basemap {ATLAS_GEOPARK['mapStyle']['basemap']})")
    # 6. entri lama byte identik (append-only)
    assert json.dumps(after["atlas"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
