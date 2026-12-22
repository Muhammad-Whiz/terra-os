# -*- coding: utf-8 -*-
"""C-69: tambah 2 tantangan (Tantangan 17 kartografi mikro kampus via digitasi;
Tantangan 18 pola perjalanan komuter kualitatif) ke challenges.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash;
dataset token wajib ada di datasets.json (osm, copernicus-land)."""
import json

PATH_CH = "content/curated/challenges.json"
PATH_DS = "content/curated/datasets.json"

CHAL_17 = {
    "id": "chal-campus-micro-cartography",
    "title": "Tantangan 17: Kartografi Mikro Lingkungan Kampus",
    "context": "Satu lingkungan kampus seperti kompleks universitas, sekolah, atau madrasah pilihan Anda dengan bangunan, jalan internal, dan halaman yang cukup jelas terbaca pada citra basemap OpenStreetMap untuk menjadi objek latihan digitasi berpresisi tinggi.",
    "problem": "Peta kampus yang beredar sering berupa skema berskala tidak konsisten, tanpa atribusi, dan tidak dapat diperbarui secara sistematis. Padahal lingkungan kampus adalah laboratorium kartografi mikro yang ideal: objek kecil, mudah diverifikasi dengan mata, dan menuntut ketelitian digitasi yang jauh melampaui latihan skala kota. Digitasi gedung, jalan internal, dan lapangan sebagai poligon pada QGIS dengan snapping yang disiplin, beri atribut sederhana seperti jenis objek dan nama, lalu verifikasi geometri sebelum dipublikasikan. Sebagai pembanding metodologis, muat tile tutupan lahan global dari Copernicus Land Monitoring (copernicus-land) yang produksi utamanya ESA WorldCover beresolusi 10 m dan amati apa yang terjadi bila produk global 10 m diterapkan pada skala mikro satu kampus: piksel tunggal dapat menelan satu gedung utuh. Pengalaman ini mengajarkan batas resolusi data global secara langsung. Karya akhir berupa peta mikro kampus lengkap dengan atribusi, catatan mutu data, dan refleksi tentang perbedaan data lokal presisi tinggi lawan produk global kasar.",
    "objectives": [
        "Memilih area kampus, menetapkan batas area kerja, dan memuat basemap OpenStreetMap sebagai referensi digitasi dengan atribusi yang benar",
        "Mendigitasi fitur mikro seperti gedung, jalan internal, dan lapangan sebagai poligon dengan atribut jenis dan nama yang konsisten",
        "Menerapkan snapping dan pemeriksaan topologi agar poligon bertetangga tidak tumpang tindih atau menymbung celah tak disengaja",
        "Membandingkan skala mikro hasil digitasi dengan piksel produk tutupan lahan global 10 m (copernicus-land) untuk memahami batas resolusi data global secara langsung",
        "Menyusun peta mikro kampus final lengkap dengan atribusi, catatan mutu data, dan refleksi metodologis tentang skala kerja"
    ],
    "datasets": ["osm", "copernicus-land"],
    "software": ["QGIS"],
    "methodologySuggestions": [
        "Tetapkan area kerja kampus pada QGIS dengan basemap OpenStreetMap aktif, lalu buat poligon batas area kerja agar digitasi tidak melebar tanpa kontrol",
        "Digitasi per jenis fitur secara bertahap (gedung, jalan internal, lapangan, tempat parkir) dengan snapping aktif dan gaya simbologi berbeda per jenis agar kesalahan cepat terlihat",
        "Beri atribut sederhana yang konsisten seperti jenis, nama, dan tanggal digitasi; hindari atribut yang mengarang informasi yang tidak benar benar terlihat pada citra",
        "Jalankan pemeriksaan geometri seperti Check Validity dan periksa visual poligon bertetangga, lalu perbaiki celah dan tindihan sebelum tahap komparasi",
        "Muat tile ESA WorldCover dari copernicus-land pada area kampus yang sama, tampilkan berdampingan dengan hasil digitasi, dan tangkap tangkapan layar yang memperlihatkan perbedaan detail antara piksel 10 m dan poligon mikro Anda",
        "Susun peta final dengan skala cetak jelas, atribusi data, dan halaman catatan mutu yang menjelaskan pilihan simbologi serta keterbatasan interpretasi"
    ],
    "rules": [
        "Wajib menyertakan atribusi OpenStreetMap dengan lisensi ODbL pada seluruh keluaran karena basemap dan referensi digitasi bersumber dari data OSM",
        "Dilarang mengunggah hasil digitasi ke OpenStreetMap otomatis sebagai bagian dari tantangan ini; bila peserta ingin berkontribusi sungguhan ke OSM, lakukan secara terpisah mengikuti pedoman komunitas OpenStreetMap",
        "Dilarang memuat nama gedung, jumlah lantai, atau fungsi ruang yang tidak dapat diverifikasi dari citra basemap; atribut hanya berisi apa yang benar benar terlihat atau yang bersumber resmi dari pengelola kampus",
        "Komparasi dengan copernicus-land ditulis sebagai pengamatan batas resolusi, bukan sebagai penilaian mutu produk; produk global tidak dirancang untuk skala mikro dan itu harus dinyatakan",
        "Karya orisinal, bukan salinan tutorial lain; interpretasi kualitatif dan semua angka eksternal hanya boleh dikutip dari sumber resmi apa adanya"
    ],
    "deadline": None,
    "criteria": [
        "Ketelitian geometri digitasi",
        "Kelengkapan atribusi dan kepatuhan lisensi",
        "Mutu kartografis peta mikro",
        "Kejujuran keterbatasan dan refleksi skala"
    ],
    "featuredSubmissions": []
}

CHAL_18 = {
    "id": "chal-commuter-patterns",
    "title": "Tantangan 18: Pola Perjalanan Komuter Kualitatif",
    "context": "Satu kota atau kawasan metropolitan pilihan Anda dengan jaringan jalan dan transportasi publik yang terpetakan pada OpenStreetMap, memuat kawasan permukiman serta pusat kegiatan yang cukup jelas untuk dibaca dari basemap.",
    "problem": "Percakapan tentang komuter sering berupa keluhan anekdot tanpa gambaran ruang: dari mana orang berangkat, ke mana mereka menuju, dan simpul apa yang menjadi leher botol. Tantangan ini meminta peta pola komuter kualitatif yang dibangun dari data terbuka tanpa data perjalanan riil, sehingga menuntut kejujuran metodologis tinggi. Ekstrak simpul transportasi publik seperti stasiun dan halte dari OpenStreetMap (openstreetmap.org) melalui Overpass Turbo (overpass-turbo.eu), petakan kawasan permukiman dan pusat kegiatan seperti perkantoran, pasar, dan kampus yang terbaca dari basemap, lalu gambarkan koridor komuter konseptual yang menghubungkan kawasan tempat tinggal menuju pusat kegiatan melalui simpul antarmoda. Tandai titik hambatan kualitatif seperti persimpangan padat, simpul penyeberangan, atau gerbang kawasan yang wajar diduga mengumpulkan arus. Peta akhir adalah hipotesis ruang yang dapat diperiksa ulang orang lain, bukan laporan statistik perjalanan: setiap koridor harus dapat ditelusuri ke data dasar yang terpetakan, dan setiap batasan harus dinyatakan.",
    "objectives": [
        "Mengekstrak simpul transportasi publik seperti stasiun dan halte dari OpenStreetMap melalui Overpass Turbo dengan atribusi dan kepatuhan ODbL",
        "Memetakan kawasan permukiman dan pusat kegiatan sebagai basis identifikasi asal tujuan perjalanan secara kualitatif",
        "Menggambar koridor komuter konseptual yang menghubungkan kawasan tempat tinggal dan pusat kegiatan melalui simpul antarmoda pada jaringan yang terpetakan",
        "Menandai titik hambatan kualitatif seperti persimpangan padat dan simpul penyeberangan sebagai hipotesis leher botol yang dapat diperiksa ulang",
        "Menyusun peta pola komuter kualitatif lengkap dengan catatan keterbatasan yang memisahkan hipotesis ruang dari data perjalanan riil"
    ],
    "datasets": ["osm"],
    "software": ["QGIS"],
    "methodologySuggestions": [
        "Kueri Overpass Turbo untuk simpul transportasi publik seperti railway=station, railway=halt, dan highway=bus_stop pada wilayah pilihan, lalu catat tanggal unduhan dan verifikasi sampel titik terhadap basemap",
        "Petakan kawasan permukiman dan pusat kegiatan sebagai poligon penggunaan lahan dari basemap seperti landuse=residential dan area aktivitas, atau digitasi sendiri dengan konsistensi atribut",
        "Susun jaringan dasar berupa layer jalan utama dan layanan kereta atau bus dari OSM, lalu periksa ketersambungan sebelum menggambar koridor",
        "Gambar koridor komuter sebagai garis konseptual dari kawasan permukiman menuju pusat kegiatan melalui simpul antarmoda, dengan gaya garis berbeda per arah atau per jenis koridor agar peta mudah dibaca",
        "Tandai titik hambatan kualitatif pada lokasi yang wajar diduga mengumpulkan arus dan tuliskan alasan pemilihan tiap titik agar dapat dinilai dan diperiksa ulang",
        "Susun peta final dengan legenda koridor, simpul, dan hambatan, lalu tulis catatan metodologi yang menjelaskan bahwa peta ini hipotesis ruang tanpa data perjalanan riil"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini pola kualitatif konseptual, bukan matriks asal tujuan, bukan volume penumpang, dan bukan waktu tempuh; kelengkapan simpul tergantung pemetaan OpenStreetMap",
        "Dilarang memuat angka penumpang, arus, waktu tempuh, atau statistik perjalanan mana pun tanpa sitasi publikasi resmi yang dikutip apa adanya; data perjalanan riil di luar jangkauan tantangan ini",
        "Koridor yang digambar harus dapat ditelusuri ke data dasar terpetakan (simpul, jaringan, kawasan) sehingga orang lain dapat memeriksa ulang keputusan Anda; karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan",
        "Interpretasi leher botol hanya boleh disimpulkan kualitatif sebagai hipotesis yang butuh verifikasi lapangan, bukan kesimpulan sebab akibat"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan identifikasi simpul dan kawasan",
        "Kejelasan koridor dan keterbacaan peta",
        "Kejujuran keterbatasan metodologis",
        "Mutu kartografis dan atribusi"
    ],
    "featuredSubmissions": []
}

def main():
    with open(PATH_CH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    chal = doc["challenges"]
    model = [c for c in chal if c["id"] == "chal-hospital-population"][0]

    # dataset token wajib terdaftar di datasets.json
    with open(PATH_DS, "r", encoding="utf-8") as f:
        ds_ids = {d["id"] for d in json.load(f)["datasets"]}
    for new in (CHAL_17, CHAL_18):
        for tk in new["datasets"]:
            assert tk in ds_ids, f"dataset token tidak ada di datasets.json: {tk}"

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (CHAL_17, CHAL_18):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {c["id"] for c in chal}
    for new in (CHAL_17, CHAL_18):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. nol em dash / en dash
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(CHAL_17); walk(CHAL_18)

    # 4. snapshot byte lama (append-only)
    before_dump = json.dumps(chal, ensure_ascii=False)

    chal.append(CHAL_17)
    chal.append(CHAL_18)

    with open(PATH_CH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 5. verifikasi ulang setelah tulis
    with open(PATH_CH, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["challenges"]) == len(chal), "jumlah tantangan tidak konsisten"
    ids = [c["id"] for c in after["challenges"]]
    assert len(ids) == len(set(ids)), "id tidak unik setelah append"

    print(f"OK: challenges.json kini {len(after['challenges'])} entri")
    print(f"  + {CHAL_17['id']} ({CHAL_17['title']}; datasets {CHAL_17['datasets']})")
    print(f"  + {CHAL_18['id']} ({CHAL_18['title']}; datasets {CHAL_18['datasets']})")
    # 6. entri lama byte identik (append-only)
    assert json.dumps(after["challenges"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
