# -*- coding: utf-8 -*-
"""C-74: tambah 2 proyek (peta layanan pendidikan OSM kualitatif; profil pesisir
tutupan lahan copernicus-land kualitatif) ke projects.json.
Aturan: schema kunci dan urutan kunci identik entri model proj-solar-roof; append-only;
tanpa em/en dash; dataset token wajib terdaftar di datasets.json; rubrik total 100."""
import json

PATH_PR = "content/curated/projects.json"
PATH_DS = "content/curated/datasets.json"

PROJ_EDU = {
    "id": "proj-edu-services-osm",
    "title": "Peta Layanan Pendidikan dari OpenStreetMap",
    "category": "Accessibility",
    "difficulty": "menengah",
    "hours": 12,
    "problem": "Pembicaraan tentang layanan pendidikan sering berhenti pada daftar nama sekolah tanpa gambaran ruang yang dapat diperiksa ulang. Proyek ini melatih gambaran ruang yang jujur dari data terbuka: titik fasilitas pendidikan diekstrak dari OpenStreetMap melalui Overpass Turbo dengan tag amenity=school dan pembandingnya, zona akses berkelas dibangun dengan buffer jarak lurus pada CRS meter, lalu sebaran fasilitas dibandingkan dengan areal permukiman per unit administrasi referensi. Seluruh keluaran bersifat kualitatif dan menuntut kejujuran mutu data: jumlah titik yang terpetakan mengikuti kelengkapan pemetaan OpenStreetMap, bukan jumlah sekolah sesungguhnya, dan buffer bukan rute darat yang dilalui pejalan kaki.",
    "context": "Pilih satu kecamatan atau kota kecil dengan pemetaan sekolah dan permukiman yang relatif lengkap pada OpenStreetMap. Titik fasilitas diambil melalui Overpass Turbo (overpass-turbo.eu) dengan tag amenity=school beserta pembanding seperti amenity=kindergarten, wajib menyertakan atribusi dan mematuhi ketentuan ODbL; areal permukiman dibaca dari poligon landuse=residential pada data yang sama; acuan batas administrasi diambil dari GADM Indonesia (gadm-id) sesuai ketentuan lisensinya. Konteks statistik pendidikan dari publikasi resmi hanya boleh dikutip apa adanya tanpa mengarang angka.",
    "question": "Bagaimana sebaran fasilitas pendidikan yang terpetakan relatif terhadap areal permukiman pada wilayah X, unit administrasi mana yang tampak paling jauh dari zona akses fasilitas menurut data terpetakan, dan keterbatasan data terbuka apa yang membatasi pembicaraan layanan pendidikan?",
    "objectives": [
        "Mengekstrak titik fasilitas pendidikan dari OpenStreetMap melalui Overpass Turbo dengan tag yang tepat beserta atribusi dan kepatuhan ODbL",
        "Membangun zona akses berkelas dengan buffer jarak lurus pada CRS meter dan menjelaskan bahwa buffer bukan rute darat",
        "Membaca areal permukiman dari poligon landuse=residential dan membandingkannya dengan zona akses fasilitas",
        "Mengagregasi temuan per unit administrasi referensi GADM sesuai ketentuan lisensinya dan menyusun tabel perbandingan",
        "Menyusun peta kualitatif dengan catatan keterbatasan yang memisahkan kelengkapan pemetaan dari mutu layanan pendidikan"
    ],
    "skills": ["gis-query", "gis-analysis", "cartography", "data-quality"],
    "prerequisites": ["Lab qgis-overpass-data", "Lab qgis-05-buffer"],
    "datasets": ["osm", "gadm-id"],
    "software": ["QGIS"],
    "workflow": [
        "Rancang kueri Overpass Turbo untuk amenity=school dan pembandingnya pada wilayah pilihan, unduh, pisahkan per jenis, dan catat tanggal unduhan beserta atribusi",
        "Muat hasil, poligon permukiman, dan acuan batas administrasi pada QGIS, lalu atur CRS proyeksi meter sebagaimana dipraktikkan pada lab qgis-04-crs",
        "Verifikasi sampel titik sekolah terhadap basemap dan catat titik yang bergeser, terduplikasi, atau meragukan sebelum analisis lanjutan",
        "Bangun buffer berkelas terhadap titik fasilitas dan hitung berapa areal permukiman yang berada di dalam dan di luar zona akses per unit administrasi",
        "Susun peta kualitatif berlapis berisi titik fasilitas, zona akses, areal permukiman, dan batas administrasi dengan legenda serta atribusi lengkap",
        "Tulis interpretasi kualitatif per unit administrasi beserta daftar keterbatasan yang menyatakan bahwa proyek bukan penilaian mutu layanan pendidikan"
    ],
    "methodology": "Deskriptif-kualitatif berbasis data terbuka: sebaran fasilitas pendidikan yang terpetakan dijadikan basis zona akses berkelas dengan buffer jarak lurus pada CRS meter, kemudian dibandingkan dengan areal permukiman per unit administrasi referensi. Perbandingan hanya menggambarkan fasilitas yang terpetakan pada OpenStreetMap; proyek tidak memperhitungkan jaringan jalan, kapasitas sekolah, kepadatan murid, maupun jadwal layanan sehingga tidak boleh dikutip sebagai penilaian pemerataan layanan.",
    "limitations": "Kelengkapan pemetaan sekolah pada OpenStreetMap bervariasi antarwilayah sehingga wilayah yang kurang terpetakan tampak tanpa fasilitas padahal nyatanya ada, bias yang wajib dinyatakan pada setiap keluaran; buffer merupakan jarak lurus euclidiana, bukan rute darat maupun waktu tempuh pejalan kaki; areal permukiman landuse=residential mengikuti pemetaan komunitas dan bisa tidak lengkap; jumlah fasilitas terpetakan bukan indikator mutu, kapasitas, maupun akreditasi sekolah; batas GADM hanya acuan referensi menurut ketentuan lisensinya dan bukan batas resmi penataan ruang.",
    "deliverables": [
        "Layer dan tabel titik fasilitas pendidikan per jenis dengan atribusi OpenStreetMap dan tanggal unduhan",
        "Peta kualitatif zona akses berkelas lawan areal permukiman dengan legenda, sumber data, dan atribusi lengkap",
        "Tabel agregasi per unit administrasi referensi dengan catatan cara perhitungan agar dapat diperiksa ulang",
        "Laporan interpretasi kualitatif beserta daftar keterbatasan data terbuka yang eksplisit"
    ],
    "rubric": [
        {"criterion": "Ekstraksi titik Overpass benar dengan atribusi OpenStreetMap dan kepatuhan ODbL lengkap", "weight": 25},
        {"criterion": "Buffer berkelas pada CRS meter dan pemisahan jelas antara jarak lurus dengan rute darat", "weight": 25},
        {"criterion": "Peta kualitatif rapi dengan legenda, sumber data, dan atribusi lengkap", "weight": 20},
        {"criterion": "Interpretasi antarunit administrasi deskriptif dan tidak mengklaim mutu layanan", "weight": 20},
        {"criterion": "Daftar keterbatasan data terbuka eksplisit dan jujur", "weight": 10}
    ],
    "references": [
        "OpenStreetMap: ketentuan atribusi dan lisensi ODbL pada openstreetmap.org/copyright",
        "Overpass Turbo (overpass-turbo.eu)",
        "Batas administrasi GADM (gadm.org)",
        "QGIS User Guide: algoritma Buffer dan statistik berbasis wilayah (docs.qgis.org)"
    ]
}

PROJ_COASTAL = {
    "id": "proj-coastal-landcover",
    "title": "Profil Pesisir Tutupan Lahan dari Copernicus Land",
    "category": "Environmental Geography",
    "difficulty": "menengah",
    "hours": 14,
    "problem": "Pembahasan pesisir sering menggabungkan topik berbeda tanpa dasar data yang dapat diperiksa ulang. Proyek ini melatih pembacaan produk tutupan lahan global secara kualitatif pada strip pesisir: kelas tutupan dari produk ESA WorldCover pada Copernicus Land Monitoring (copernicus-land) dipotong pada wilayah pesisir pilihan, proporsi kelas seperti hutan, sawah, kawasan terbangun, bakau, air tetap, dan lahan basah dibaca sebagai gambaran profil pesisir, lalu dibandingkan antarunit administrasi referensi. Fokusnya adalah kemampuan membaca kelas data global dengan jujur: piksel 10 m tidak menangkap detail lokal, batas kelas berasal dari klasifikasi otomatis yang bisa keliru, dan profil ini bukan penetapan garis pantai resmi.",
    "context": "Pilih satu strip pesisir seperti pesisir utara satu kabupaten atau tepian satu pulau kecil dengan wilayah darat yang jelas terbaca. Data tutupan lahan diambil dari produk ESA WorldCover pada Copernicus Land Monitoring (copernicus-land) dengan atribusi ESA/Copernicus; acuan batas administrasi diambil dari GADM Indonesia (gadm-id) sesuai ketentuan lisensinya; basemap OpenStreetMap (openstreetmap.org) dipakai sebagai pembanding visual dengan atribusi dan kepatuhan ODbL. Daftar kelas lengkap dan tahun produk dirujuk pada portal resmi esa-worldcover.org.",
    "question": "Bagaimana komposisi kelas tutupan lahan pada strip pesisir X menurut produk WorldCover, unit administrasi mana yang didominasi kelas bakau atau sawah atau kawasan terbangun menurut data tersebut, dan keterbatasan apa yang membatasi pembacaan profil pesisir dari produk global 10 m?",
    "objectives": [
        "Mengunduh tile ESA WorldCover pada wilayah pesisir pilihan dari Copernicus Land Monitoring dengan atribusi ESA/Copernicus yang benar",
        "Memotong raster tutupan lahan pada strip pesisir dan membaca legenda kelas produk secara resmi dari portalnya",
        "Menghitung komposisi kelas per unit administrasi referensi GADM pada CRS meter dan menyusun tabel profil kualitatif",
        "Membandingkan profil antarunit administrasi dan menandai dominasi kelas seperti bakau, sawah, atau kawasan terbangun sesuai data",
        "Menyusun peta profil pesisir dengan catatan keterbatasan produk global 10 m yang jelas dan jujur"
    ],
    "skills": ["remote-sensing", "gis-analysis", "cartography"],
    "prerequisites": ["Lab qgis-10-raster-intro", "Lab qgis-04-crs"],
    "datasets": ["copernicus-land", "gadm-id"],
    "software": ["QGIS"],
    "workflow": [
        "Tetapkan strip pesisir pilihan dan muat acuan batas administrasi GADM pada QGIS dengan CRS proyeksi meter sebagaimana dipraktikkan pada lab qgis-04-crs",
        "Unduh tile ESA WorldCover wilayah pilihan dari portal Copernicus Land Monitoring, catat tahun produk dan atribusi ESA/Copernicus, lalu muat raster pada QGIS",
        "Baca legenda resmi kelas WorldCover dari portal esa-worldcover.org dan buat tabel padanan warna agar peta mudah dibaca",
        "Potong raster pada strip pesisir dan hitung komposisi kelas per unit administrasi menggunakan statistik berbasis wilayah pada CRS meter",
        "Susun peta profil kelas tutupan dengan legenda resmi dan tabel perbandingan antarunit administrasi",
        "Tulis interpretasi kualitatif komposisi pesisir beserta daftar keterbatasan yang menyatakan bahwa proyek bukan penetapan garis pantai resmi"
    ],
    "methodology": "Deskriptif-kualitatif berbasis produk terbuka: kelas tutupan lahan ESA WorldCover dihitung komposisinya per unit administrasi referensi pada CRS meter dan dibaca sebagai profil pesisir tanpa mengubah kelas maupun mengarang angka resmi. Perbandingan antarwilayah hanya menggambarkan hasil klasifikasi otomatis produk global; proyek tidak memvalidasi kelas dengan survei lapangan, tidak menetapkan garis pantai, dan tidak memperhitungkan dinamika musiman sehingga tidak boleh dikutip sebagai data pantauan resmi.",
    "limitations": "Resolusi 10 m tidak menangkap fitur pesisir kecil seperti tambak sempit atau petak sawah tepian sehingga komposisi kelas pada wilayah bercampur bisa menyimpang dari kondisi nyata; klasifikasi otomatis dapat keliru pada kawasan bercampur dan awan sehingga verifikasi sampel terhadap basemap diperlukan dan tetap tidak menggantikan verifikasi lapangan; batas unit administrasi GADM hanya acuan referensi menurut lisensinya dan bukan batas resmi penataan ruang; produk mewakili tahun terbitnya dan bukan kondisi mutakhir; proyek tidak menetapkan garis pantai resmi dan tidak menghitung perubahan antartahun.",
    "deliverables": [
        "Raster WorldCover terpotong strip pesisir beserta atribusi ESA/Copernicus dan tahun produk",
        "Tabel komposisi kelas per unit administrasi referensi dengan catatan cara perhitungan agar dapat diperiksa ulang",
        "Peta profil kelas tutupan dengan legenda resmi WorldCover, sumber data, dan atribusi lengkap",
        "Laporan interpretasi kualitatif antarunit administrasi beserta daftar keterbatasan produk global yang eksplisit"
    ],
    "rubric": [
        {"criterion": "Unduhan dan pemotongan raster WorldCover benar dengan atribusi ESA/Copernicus lengkap", "weight": 25},
        {"criterion": "Komposisi kelas per unit administrasi pada CRS meter dihitung transparan dan dapat diperiksa ulang", "weight": 25},
        {"criterion": "Peta profil rapi dengan legenda resmi WorldCover dan atribusi lengkap", "weight": 20},
        {"criterion": "Interpretasi antarunit administrasi deskriptif dan tidak mengklaim data pantauan resmi", "weight": 20},
        {"criterion": "Daftar keterbatasan produk global 10 m eksplisit dan jujur", "weight": 10}
    ],
    "references": [
        "ESA WorldCover dan legenda kelas resmi (esa-worldcover.org)",
        "Copernicus Land Monitoring (copernicus-land pada katalog dataset Terra OS)",
        "Batas administrasi GADM (gadm.org)",
        "QGIS User Guide: statistik berbasis wilayah dan simbologi kategoris (docs.qgis.org)"
    ]
}

def main():
    with open(PATH_PR, "r", encoding="utf-8") as f:
        doc = json.load(f)
    projects = doc["projects"]
    model = [x for x in projects if x["id"] == "proj-solar-roof"][0]

    # dataset token wajib terdaftar di datasets.json
    with open(PATH_DS, "r", encoding="utf-8") as f:
        ds_ids = {d["id"] for d in json.load(f)["datasets"]}
    for new in (PROJ_EDU, PROJ_COASTAL):
        for tk in new["datasets"]:
            assert tk in ds_ids, f"dataset token tidak ada di datasets.json: {tk}"

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (PROJ_EDU, PROJ_COASTAL):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik
    existing = {x["id"] for x in projects}
    for new in (PROJ_EDU, PROJ_COASTAL):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. rubrik total 100
    for new in (PROJ_EDU, PROJ_COASTAL):
        assert sum(r["weight"] for r in new["rubric"]) == 100, f"rubrik tidak 100: {new['id']}"

    # 4. nol em dash / en dash
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(PROJ_EDU); walk(PROJ_COASTAL)

    # 5. snapshot byte lama (append-only)
    before_dump = json.dumps(projects, ensure_ascii=False)

    projects.append(PROJ_EDU)
    projects.append(PROJ_COASTAL)

    with open(PATH_PR, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 6. verifikasi ulang setelah tulis
    with open(PATH_PR, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["projects"]) == len(projects), "jumlah proyek tidak konsisten"
    ids = [x["id"] for x in after["projects"]]
    assert len(ids) == len(set(ids)), "id tidak unik setelah append"

    print(f"OK: projects.json kini {len(after['projects'])} entri")
    print(f"  + {PROJ_EDU['id']} ({PROJ_EDU['hours']} h, {PROJ_EDU['category']}; datasets {PROJ_EDU['datasets']})")
    print(f"  + {PROJ_COASTAL['id']} ({PROJ_COASTAL['hours']} h, {PROJ_COASTAL['category']}; datasets {PROJ_COASTAL['datasets']})")
    # 7. entri lama byte identik (append-only)
    assert json.dumps(after["projects"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
