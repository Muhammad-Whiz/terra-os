# -*- coding: utf-8 -*-
"""C-64: tambah 2 proyek (IDD BPS kualitatif; potensi surya atap dari tutupan bangunan OSM) ke projects.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash; rubrik bobot sum 100."""
import json

PATH = "content/curated/projects.json"

P1 = {
    "id": "proj-idd-village",
    "title": "Peta Perkembangan Desa dari Indeks Desa Membangun BPS",
    "category": "Regional Development",
    "difficulty": "menengah",
    "hours": 12,
    "problem": "Klasifikasi perkembangan desa sering dikutip mahasiswa dari peta atau infografis pihak lain tanpa mengetahui edisi datanya, definisi indeksnya, dan batas wilayah yang dipakai. Proyek ini melatih prosedur yang jujur dari hulu ke hilir: data Indeks Desa Membangun (IDD) dari publikasi resmi BPS diunduh langsung, disusun menjadi tabel per desa dengan kode wilayah konsisten, dipetakan menjadi kartogram choropleth dengan acuan batas administrasi, dan dibaca secara kualitatif antarwilayah. Mahasiswa belajar memisahkan angka kutipan dari hasil hitung sendiri, mencantumkan atribusi publikasi dan tanggal unduhan, serta menyatakan keterbatasan perbandingan antaredisi.",
    "context": "Pilih satu kabupaten atau kota dengan banyak desa, atau satu provinsi dengan beberapa kabupaten untuk perbandingan antarwilayah. Sumber data adalah publikasi Indeks Desa Membangun (IDD) Badan Pusat Statistik (bps.go.id) yang mengklasifikasikan perkembangan desa menurut edisi terbitannya; API BPS tersedia bagi yang ingin mengotomasi unduhan mengikuti dokumentasi resmi. Acuan batas administrasi diambil dari GADM (gadm.org) sesuai ketentuan lisensinya atau batas resmi lain yang Anda miliki secara sah. Karena konten hanya boleh memakai angka yang dikutip apa adanya dari publikasi resmi, proyek tidak menetapkan skor sendiri dan tidak mengarang kategori; peta menggambarkan kategori edisi BPS apa adanya dengan simbologi yang menonjolkan perbedaan antarwilayah.",
    "question": "Bagaimana persebaran kategori perkembangan desa menurut edisi IDD BPS yang dipilih pada wilayah X, bagaimana polanya antarkecamatan, dan faktor keruangan apa yang tampak berkaitan secara kualitatif dengan pola tersebut?",
    "objectives": [
        "Mengunduh data Indeks Desa Membangun (IDD) dari publikasi resmi BPS dengan mencatat judul publikasi, edisi, dan tanggal unduhan",
        "Menyusun tabel per desa dengan kode wilayah yang konsisten dan kategori IDD yang dikutip apa adanya",
        "Menggabungkan tabel dengan acuan batas administrasi untuk menghasilkan peta choropleth kategori perkembangan desa",
        "Membaca pola persebaran kategori antarwilayah secara kualitatif dan mengaitkannya dengan kondisi keruangan yang terlihat pada basemap",
        "Menyatakan keterbatasan edisi, definisi, dan cakupan data serta memisahkan temuan kualitatif dari angka kutipan",
        "Menyusun produk kartografis yang rapi dengan legenda, sumber data, dan atribusi lengkap"
    ],
    "skills": ["data-mgmt", "data-quality", "cartography"],
    "prerequisites": ["Lab qgis-08-attributes"],
    "datasets": ["bps", "gadm-id"],
    "software": ["QGIS", "Spreadsheet"],
    "workflow": [
        "Telusuri publikasi Indeks Desa Membangun (IDD) wilayah pilihan di bps.go.id; catat judul publikasi, edisi, dan tanggal unduhan sebelum menyalin data apa pun",
        "Salin kategori IDD per desa apa adanya ke spreadsheet dengan kode wilayah konsisten; sel yang tidak tersedia dibiarkan kosong dengan catatan, bukan ditulis nol",
        "Muat acuan batas administrasi dari GADM (gadm-id) atau batas resmi lain, cocokkan tingkat wilayah, dan periksa jumlah desa pada data versus batas",
        "Gabungkan tabel dengan layer batas pada QGIS melalui penggabungan atribut berbasis kode wilayah dan tangani desa yang tidak cocok dengan catatan eksplisit",
        "Susun peta choropleth kategori dengan simbologi graduated atau categorical, lengkapi legenda, judul, sumber data, dan atribusi",
        "Tulis ringkasan pola antarwilayah secara kualitatif tanpa mengarang skor dan jelaskan keterbatasan edisi serta definisi indeks pada catatan akhir"
    ],
    "methodology": "Deskriptif-kualitatif: kategori IDD BPS dikumpulkan langsung dari publikasi resminya (atau melalui API mengikuti dokumentasi resmi), disusun ke tabel dengan kode wilayah konsisten, digabungkan ke acuan batas administrasi, dan dipetakan menjadi kartogram choropleth kategori. Analisis antarwilayah dibaca dari peta dan tabel secara deskriptif tanpa skoring tambahan; kaitan dengan kondisi keruangan pada basemap bersifat pembanding kualitatif, bukan pernyataan sebab akibat.",
    "limitations": "Definisi, edisi, dan metode IDD BPS dapat berubah antartahun sehingga perbandingan hanya sah untuk edisi yang sama dan disebutkan eksplisit; kategori perkembangan desa bukan ukuran kemiskinan maupun kesejahteraan mutlak sehingga interpretasi tidak boleh dilebihkan; cakupan desa pada publikasi dan pada acuan batas dapat berbeda sehingga ketidakcocokan dicatat, bukan diabaikan; batas GADM hanya acuan referensi menurut lisensinya dan bukan batas resmi operasional.",
    "deliverables": [
        "Tabel kategori IDD per desa dengan atribusi publikasi, edisi, dan tanggal unduhan",
        "Peta choropleth kategori perkembangan desa dengan legenda dan sumber data",
        "Ringkasan pola antarwilayah secara kualitatif beserta catatan keterbatasan edisi dan definisi",
        "Catatan prosedur unduhan dan penggabungan data yang memungkinkan orang lain mengulang proses"
    ],
    "rubric": [
        {"criterion": "Data IDD BPS dikutip apa adanya dengan atribusi publikasi, edisi, dan tanggal unduhan lengkap", "weight": 25},
        {"criterion": "Penggabungan tabel dan batas administrasi benar dengan ketidakcocokan dicatat eksplisit", "weight": 25},
        {"criterion": "Peta choropleth rapi dengan legenda, sumber data, dan simbologi kategori yang tepat", "weight": 20},
        {"criterion": "Interpretasi antarwilayah deskriptif, berbasis peta, dan tidak melebih-lebihkan makna kategori", "weight": 20},
        {"criterion": "Keterbatasan edisi, definisi, dan cakupan dinyatakan jujur", "weight": 10}
    ],
    "references": [
        "Badan Pusat Statistik (bps.go.id)",
        "Dokumentasi API BPS (webapi.bps.go.id/documentation/)",
        "Batas administrasi GADM (gadm.org)",
        "QGIS User Guide: simbologi graduated dan categorical (docs.qgis.org)"
    ]
}

P2 = {
    "id": "proj-solar-roof",
    "title": "Potensi Energi Surya Atap Kualitatif dari Tutupan Bangunan OSM",
    "category": "Urban Geography",
    "difficulty": "menengah",
    "hours": 14,
    "problem": "Pembahasan energi surya atap sering berhenti pada klaim umum tanpa gambaran ruang yang dapat diperiksa ulang dan tanpa kejujuran tentang apa yang sebenarnya dapat dihitung dari data terbuka. Proyek ini melatih batas yang jujur: tutupan bangunan diekstrak dari OpenStreetMap, areal poligon bangunan dihitung pada CRS meter, diperingkat kualitatif per unit administrasi, dan dibandingkan antarwilayah; proyek secara eksplisit tidak menghitung daya listrik, tidak memakai faktor konversi, dan tidak memperkirakan energi karena kebutuhan itu menuntut data orientasi atap, penutupan bayangan, dan aturan pemasangan yang tidak tersedia pada data terbuka.",
    "context": "Pilih satu kelurahan, kecamatan, atau kota kecil dengan pemetaan bangunan yang relatif lengkap pada OpenStreetMap. Tutupan bangunan diambil melalui Overpass Turbo (overpass-turbo.eu) dengan tag bangunan, wajib menyertakan atribusi dan mematuhi ketentuan ODbL; acuan batas administrasi diambil dari GADM (gadm.org) sesuai lisensinya atau batas resmi lain yang sah. Kelengkapan pemetaan bangunan OSM bervariasi antarwilayah sehingga hasil hanya menggambarkan bangunan yang terpetakan, bukan seluruh bangunan nyata; kesimpulan ditulis kualitatif dengan kelas peringkat yang diturunkan dari data sendiri, misalnya melalui pembagian kuantil, tanpa angka potensi energi apa pun.",
    "question": "Bagaimana sebaran areal bangunan terpetakan per unit administrasi pada wilayah X, unit wilayah mana yang memiliki tutupan bangunan relatif luas menurut peringkat data sendiri, dan keterbatasan data terbuka apa yang membatasi pembicaraan potensi energi surya atap?",
    "objectives": [
        "Mengambil tutupan bangunan dari OpenStreetMap melalui Overpass Turbo dengan atribusi dan kepatuhan ODbL yang lengkap",
        "Memastikan CRS proyeksi meter dan menghitung areal poligon bangunan pada unit administrasi pilihan",
        "Meringkas areal bangunan per unit administrasi dan menurunkan kelas peringkat kualitatif dari data sendiri misalnya melalui kuantil",
        "Menyusun peta choropleth tutupan bangunan dengan legenda yang menyatakan basis data terpetakan",
        "Menyatakan keterbatasan eksplisit bahwa proyek bukan perhitungan daya maupun energi dan menjelaskan data apa yang dibutuhkan untuk itu",
        "Menyusun produk kartografis dan laporan yang memungkinkan pemeriksaan ulang oleh orang lain"
    ],
    "skills": ["gis-analysis", "gis-query", "cartography"],
    "prerequisites": ["Lab qgis-overpass-data"],
    "datasets": ["osm", "gadm-id"],
    "software": ["QGIS"],
    "workflow": [
        "Rancang kueri Overpass Turbo untuk tutupan bangunan pada wilayah pilihan, unduh, dan catat tanggal unduhan beserta atribusi OpenStreetMap dan ketentuan ODbL",
        "Muat hasil dan acuan batas administrasi pada QGIS, atur CRS proyeksi meter sebagaimana dipraktikkan pada lab qgis-04-crs, dan periksa geometri bangunan",
        "Hitung areal poligon bangunan dan ringkas total areal per unit administrasi menggunakan statistik berbasis wilayah",
        "Turunkan kelas peringkat kualitatif dari data sendiri, misalnya pembagian kuantil, dan sebutkan aturan pembagiannya agar dapat diperiksa ulang",
        "Susun peta choropleth kelas tutupan bangunan dengan legenda, sumber data, dan atribusi lengkap",
        "Tulis interpretasi antarwilayah secara kualitatif dan daftar keterbatasan yang menyatakan bahwa proyek bukan perhitungan daya energi"
    ],
    "methodology": "Deskriptif-kualitatif berbasis data terbuka: tutupan bangunan OSM dihitung arealnya pada CRS meter, diringkas per unit administrasi, dan diperangkat menjadi kelas kualitatif dari data sendiri tanpa faktor konversi energi. Perbandingan antarwilayah hanya menggambarkan bangunan yang terpetakan pada OpenStreetMap; proyek tidak memperhitungkan orientasi atap, kemiringan, penutupan bayangan, kepadatan permukiman sesungguhnya, maupun ketentuan pemasangan panel.",
    "limitations": "Kelengkapan pemetaan bangunan OpenStreetMap bervariasi antarwilayah sehingga wilayah yang kurang terpetakan tampak kecil arealnya padahal bangunan nyatanya banyak, bias yang harus dinyatakan pada setiap peta; areal poligon bukan areal atap yang dapat dipasang panel karena bentuk atap, orientasi, dan bayangan tidak tersedia; proyek tidak menghitung daya maupun energi listrik dan tidak memakai faktor konversi sehingga tidak boleh dikutip sebagai estimasi potensi energi; batas GADM hanya acuan referensi menurut lisensinya.",
    "deliverables": [
        "Layer dan tabel areal bangunan per unit administrasi dengan atribusi OpenStreetMap dan tanggal unduhan",
        "Peta choropleth kelas tutupan bangunan dengan legenda yang menyatakan basis data terpetakan",
        "Catatan aturan pembagian kelas kualitatif yang memungkinkan pemeriksaan ulang",
        "Laporan interpretasi kualitatif antarwilayah beserta daftar keterbatasan data terbuka secara eksplisit"
    ],
    "rubric": [
        {"criterion": "Ekstraksi bangunan Overpass benar dengan atribusi OpenStreetMap dan kepatuhan ODbL lengkap", "weight": 25},
        {"criterion": "Perhitungan areal pada CRS meter dan ringkasan per unit administrasi benar", "weight": 25},
        {"criterion": "Peta choropleth rapi dengan kelas yang diturunkan dari data sendiri dan aturannya tertulis", "weight": 20},
        {"criterion": "Interpretasi antarwilayah deskriptif dan tidak mengklaim potensi energi", "weight": 20},
        {"criterion": "Keterbatasan kelengkapan pemetaan dan batas perhitungan dinyatakan jujur", "weight": 10}
    ],
    "references": [
        "OpenStreetMap: ketentuan atribusi dan lisensi ODbL pada openstreetmap.org/copyright",
        "Overpass Turbo (overpass-turbo.eu)",
        "Batas administrasi GADM (gadm.org)",
        "QGIS User Guide: statistik berbasis wilayah dan simbologi graduated (docs.qgis.org)"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    items = doc["projects"]
    model = items[-1]

    for new in (P1, P2):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"
        assert new["id"] not in {p["id"] for p in items}, f"id duplikat: {new['id']}"
        assert sum(r["weight"] for r in new["rubric"]) == 100, f"bobot rubrik bukan 100: {new['id']}"
        assert len(new["objectives"]) == 6 and len(new["workflow"]) == 6 and len(new["deliverables"]) == 4, f"jumlah list tidak sesuai model: {new['id']}"
        stack = [new]
        while stack:
            x = stack.pop()
            if isinstance(x, str):
                assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
            elif isinstance(x, list):
                stack.extend(x)
            elif isinstance(x, dict):
                stack.extend(x.values())

    before_dump = json.dumps(items, ensure_ascii=False)
    items.append(P1)
    items.append(P2)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    ids = [p["id"] for p in after["projects"]]
    assert len(ids) == len(set(ids)), "id tidak unik"
    assert json.dumps(after["projects"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"

    print(f"OK: projects.json kini {len(after['projects'])} proyek")
    print(f"  + {P1['id']} ({P1['category']}, {P1['hours']} h, {P1['difficulty']})")
    print(f"  + {P2['id']} ({P2['category']}, {P2['hours']} h, {P2['difficulty']})")
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
