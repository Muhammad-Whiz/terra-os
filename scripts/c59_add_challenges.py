# -*- coding: utf-8 -*-
"""C-59: tambah 2 tantangan (T15 partisipasi ruang publik kota; T16 rumah sakit versus populasi) ke challenges.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash; tanpa angka fabrikasi."""
import json

PATH = "content/curated/challenges.json"

C1 = {
    "id": "chal-public-space",
    "title": "Tantangan 15: Partisipasi Ruang Publik Kota",
    "context": "Satu kota atau wilayah perkotaan pilihan Anda dengan taman kota, alun-alun, lapangan, dan ruang publik terbuka yang cukup terpetakan pada OpenStreetMap.",
    "problem": "Rencana penyediaan ruang publik kota sering dibahas dalam forum warga tanpa peta yang dapat diperiksa ulang, sehingga usulan berhenti pada opini. Ekstrak titik dan areal ruang publik dari OpenStreetMap (openstreetmap.org) melalui Overpass Turbo (overpass-turbo.eu), misalnya leisure=park, leisure=garden, leisure=pitch, dan leisure=playground, lalu susun zona akses berkelas dengan buffer jarak lurus pada CRS meter (misalnya 500 m, 1000 m, dan 2000 m) dan bandingkan distribusinya dengan areal permukiman seperti landuse=residential. Kembangkan hasil analisis menjadi satu peta partisipatif dengan simbologi dan keterangan yang dapat dibaca warga tanpa latar belakang GIS, gunakan peta tersebut dalam simulasi musyawarah untuk menandai kelurahan yang jauh dari ruang publik, dan rumuskan usulan prioritas secara kualitatif. Konteks statistik ruang terbuka dari publikasi resmi seperti BPS (bps.go.id) hanya boleh dikutip apa adanya tanpa mengarang angka. Peta yang dihasilkan menggambarkan jarak fisik berbasis kelengkapan pemetaan terbuka, bukan mutu perawatan, keamanan, atau kelayakan ruang publik.",
    "objectives": [
        "Mengekstrak titik dan areal ruang publik kota (leisure=park, leisure=garden, leisure=pitch, leisure=playground) dari OpenStreetMap melalui Overpass Turbo, lalu memverifikasi sampel lokasi terhadap basemap",
        "Membangun zona akses berkelas terhadap ruang publik sebagai perkiraan jarak fisik pada CRS meter",
        "Menghitung areal permukiman per zona akses dan merangkum cakupan per kelurahan atau kecamatan dalam tabel",
        "Menyusun satu peta partisipatif dengan simbologi dan keterangan yang dapat dibaca warga tanpa latar belakang GIS",
        "Memfasilitasi simulasi musyawarah menggunakan peta, menandai wilayah yang jauh dari ruang publik, dan merumuskan usulan prioritas secara kualitatif"
    ],
    "datasets": ["osm"],
    "software": ["QGIS"],
    "methodologySuggestions": [
        "Kueri Overpass Turbo untuk tag ruang publik pada wilayah pilihan, pisahkan per jenis, dan catat tanggal unduhan",
        "Verifikasi sampel lokasi terhadap basemap dan catat fitur yang bergeser, terduplikasi, atau meragukan",
        "Buat buffer berkelas (misalnya 500 m, 1000 m, dan 2000 m) terhadap titik ruang publik pada CRS meter dan tegaskan bahwa buffer bukan rute berjalan kaki",
        "Overlay zona akses dengan areal permukiman (misalnya landuse=residential), ringkas areal terlayani dan areal di luar zona, lalu susun tabel per kelurahan",
        "Rancang peta partisipatif dengan palet sederhana, label yang terbaca, dan legenda ringkas; uji keterbacaan dengan orang di luar tim pemetaan sebelum dipakai pada forum"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: buffer merupakan jarak lurus (euclidiana), bukan rute berjalan kaki atau waktu tempuh, sedangkan kelengkapan data ruang publik tergantung pemetaan OpenStreetMap",
        "Dilarang memuat angka kebutuhan ruang terbuka hijau atau statistik ruang publik resmi lain tanpa sitasi publikasi resmi; konteks statistik hanya boleh dikutip apa adanya",
        "Interpretasi kebutuhan ruang publik hanya boleh disimpulkan secara kualitatif dari peta dan tabel, tanpa skoring komposit atau indeks yang tidak dapat dijelaskan",
        "Wajib mencantumkan sumber data dan lisensi ODbL untuk OpenStreetMap; karya orisinal, bukan salinan tutorial lain"
    ],
    "deadline": None,
    "criteria": [
        "Kejelasan metode",
        "Kejujuran keterbatasan",
        "Mutu kartografis",
        "Relevansi interpretasi"
    ],
    "featuredSubmissions": []
}

C2 = {
    "id": "chal-hospital-population",
    "title": "Tantangan 16: Distribusi Rumah Sakit versus Populasi",
    "context": "Satu provinsi, kota, atau kabupaten pilihan Anda dengan sebaran rumah sakit dan unit layanan kesehatan yang cukup terpetakan pada OpenStreetMap serta batas administrasi referensi yang dapat dipakai untuk agregasi.",
    "problem": "Diskusi pemerataan layanan kesehatan sering berhenti pada daftar nama rumah sakit tanpa gambaran ruang yang dapat diperiksa ulang. Ekstrak titik layanan dari OpenStreetMap (openstreetmap.org) melalui Overpass Turbo (overpass-turbo.eu), misalnya amenity=hospital dan pembanding amenity=clinic, lalu susun zona akses berkelas dengan buffer jarak lurus pada CRS meter (misalnya 500 m, 1000 m, dan 2000 m). Agregasi sebaran per unit administrasi menggunakan batas referensi GADM Indonesia (gadm-id) sesuai ketentuan lisensinya, bandingkan areal permukiman seperti landuse=residential dengan zona akses layanan, dan susun tabel antarunit administrasi. Konteks statistik kesehatan dari publikasi resmi seperti BPS (bps.go.id) atau Kementerian Kesehatan hanya boleh dikutip apa adanya tanpa mengarang angka. Interpretasi kesenjangan keterjangkauan ditulis kualitatif dan memisahkan temuan jarak fisik dari mutu layanan maupun kapasitas; peta menggambarkan jarak fisik berbasis kelengkapan pemetaan terbuka, bukan mutu layanan kesehatan.",
    "objectives": [
        "Mengekstrak titik amenity=hospital dan pembanding amenity=clinic dari OpenStreetMap melalui Overpass Turbo, lalu memverifikasi sampel koordinat terhadap basemap",
        "Membangun zona akses berkelas terhadap layanan kesehatan sebagai perkiraan jarak fisik pada CRS meter",
        "Mengagregasi sebaran layanan per unit administrasi menggunakan batas referensi GADM Indonesia sesuai ketentuan lisensinya",
        "Membandingkan areal permukiman dengan zona akses layanan untuk menggambarkan kesenjangan keterjangkauan secara kualitatif",
        "Menyusun peta dan catatan interpretasi yang memisahkan temuan jarak fisik dari mutu layanan dan kapasitas rumah sakit"
    ],
    "datasets": ["osm", "gadm-id"],
    "software": ["QGIS"],
    "methodologySuggestions": [
        "Kueri Overpass Turbo untuk amenity=hospital dan amenity=clinic pada wilayah pilihan, pisahkan per jenis, dan catat tanggal unduhan",
        "Verifikasi sampel titik terhadap basemap dan catat titik yang bergeser, terduplikasi, atau meragukan",
        "Buat buffer berkelas (misalnya 500 m, 1000 m, dan 2000 m) terhadap titik layanan pada CRS meter dan tegaskan bahwa buffer bukan rute darat",
        "Muat batas administrasi referensi dari GADM (gadm-id), cocokkan tingkat wilayah, dan agregasi areal permukiman di dalam dan di luar zona akses per unit administrasi",
        "Susun tabel dan peta komparasi antarunit administrasi, lalu tulis interpretasi kualitatif kesenjangan keterjangkauan tanpa mengklaim mutu atau kapasitas layanan"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: buffer merupakan jarak lurus (euclidiana), bukan rute darat atau waktu tempuh, sedangkan kelengkapan data layanan tergantung pemetaan OpenStreetMap",
        "Dilarang memuat jumlah tempat tidur, kasus, rasio tenaga medis, atau statistik kesehatan resmi lain tanpa sitasi publikasi resmi; konteks statistik BPS atau Kementerian Kesehatan hanya dikutip apa adanya",
        "GADM dipakai sebagai batas administrasi referensi sesuai ketentuan lisensinya dan wajib mencantumkan atribusi; OpenStreetMap wajib menyertakan lisensi ODbL",
        "Interpretasi kesenjangan hanya boleh disimpulkan secara kualitatif dari peta dan tabel; karya orisinal, bukan salinan tutorial lain"
    ],
    "deadline": None,
    "criteria": [
        "Kejelasan metode",
        "Kejujuran keterbatasan",
        "Mutu kartografis",
        "Relevansi interpretasi"
    ],
    "featuredSubmissions": []
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    items = doc["challenges"]
    model = items[-1]

    for new in (C1, C2):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"
        assert new["id"] not in {c["id"] for c in items}, f"id duplikat: {new['id']}"
        stack = [new]
        while stack:
            x = stack.pop()
            if isinstance(x, str):
                assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
            elif isinstance(x, list):
                stack.extend(x)
            elif isinstance(x, dict):
                stack.extend(x.values())

    # konsistensi token dataset dengan datasets.json
    tokens = {d["id"] for d in json.load(open("content/curated/datasets.json"))["datasets"]}
    for new in (C1, C2):
        assert set(new["datasets"]).issubset(tokens), f"token tidak dikenal: {new['datasets']}"

    before_dump = json.dumps(items, ensure_ascii=False)
    items.append(C1)
    items.append(C2)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    ids = [c["id"] for c in after["challenges"]]
    assert len(ids) == len(set(ids)), "id tidak unik"
    assert json.dumps(after["challenges"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"

    print(f"OK: challenges.json kini {len(after['challenges'])} tantangan")
    print(f"  + {C1['title']} ({C1['id']}, datasets={C1['datasets']})")
    print(f"  + {C2['title']} ({C2['id']}, datasets={C2['datasets']})")
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
