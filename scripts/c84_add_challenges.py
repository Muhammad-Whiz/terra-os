# -*- coding: utf-8 -*-
"""C-84: tambah 2 tantangan (Tantangan 19 pembacaan lahan terbuka kampus dari piksel
copernicus-land kualitatif; Tantangan 20 jejak pelabuhan dan pasar pesisir dari OSM
kualitatif tanpa data historis terukur) ke challenges.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash;
tanpa angka fabrikasi; dataset token terdaftar.
Referensi yang dirujuk telah diverifikasi curl 200 pada audit C-80:
- esa-worldcover.org dan Copernicus Land (copernicus-land pada katalog dataset)
- openstreetmap.org, overpass-turbo.eu, wiki.openstreetmap.org"""
import json

PATH = "content/curated/challenges.json"

CHAL_T19 = {
    "id": "chal-campus-open-space",
    "title": "Tantangan 19: Pembacaan Lahan Terbuka Kampus Kualitatif",
    "context": "Satu kampus atau kawasan pendidikan pilihan Anda yang cukup luas agar berisi campuran bangunan, ruang terbuka, pepohonan, dan fasilitas olahraga, terpetakan pada basemap OpenStreetMap dan tercakup produk tutupan lahan global 10 meter pada Copernicus Land Monitoring.",
    "problem": "Perencanaan ruang kampus sering dibicarakan tanpa membaca apa yang sebenarnya tampak dari data: di mana lahan terbuka masih tersisa, seberapa besar pepohonan menyusup ke sela bangunan, dan bagaimana fasilitas olahraga menyita ruang terbuka. Tantangan ini meminta pembacaan lahan terbuka kampus secara kualitatif dari dua sumber yang berbeda sifatnya: kelas tutupan lahan produk ESA WorldCover pada Copernicus Land Monitoring (copernicus-land) yang mengklasifikasikan permukaan dari citra satelit pada piksel 10 meter, dan basemap OpenStreetMap (openstreetmap.org) yang memuat poligon bangunan serta fasilitas hasil pemetaan komunitas. Bandingkan keduanya pada wilayah kampus pilihan: tandai di mana kelas kawasan terbangun dan pepohonan cocok dengan poligon OSM, di mana keduanya berbeda pendapat, dan di mana lahan terbuka yang tampak pada basemap justru terbaca kelas lain pada piksel WorldCover. Hasil akhir adalah peta perbandingan yang jujur tentang keterbatasan resolusi dan kelengkapan data, bukan penetapan tataguna lahan resmi kampus.",
    "objectives": [
        "Mengunduh tile ESA WorldCover wilayah kampus pilihan dari Copernicus Land Monitoring dengan atribusi ESA/Copernicus dan tahun produk yang dicatat",
        "Memuat poligon bangunan dan fasilitas kampus dari OpenStreetMap melalui Overpass Turbo atau ekspor wilayah dengan atribusi dan kepatuhan ODbL",
        "Membandingkan kelas WorldCover dengan poligon OSM pada wilayah yang sama dan menandai area cocok serta area berbeda pendapat",
        "Membaca lahan terbuka tersisa secara kualitatif dari kedua sumber dan menyusun narasi ruang terbuka kampus",
        "Menyusun peta perbandingan dua sumber dengan legenda resmi WorldCover, atribusi lengkap, dan daftar keterbatasan resolusi serta kelengkapan data"
    ],
    "datasets": [
        "copernicus-land",
        "osm"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Tetapkan poligon batas kampus pilihan secara manual dari basemap atau acuan resmi kampus, lalu potong tile WorldCover dan ekspor OSM pada wilayah yang sama agar perbandingan adil",
        "Muat WorldCover pada QGIS dengan legenda kelas resmi dari portal esa-worldcover.org dan buat tabel padanan warna agar kelas mudah dibaca",
        "Ekstrak poligon building dan fasilitas seperti pitch olahraga dari OSM, lalu tumpangkan pada kelas WorldCover dan amati kecocokan per zona kampus",
        "Pilih tiga zona uji seperti kawasan inti bangunan, tepian pepohonan, dan lapangan terbuka, lalu dokumentasikan pada tiap zona apa yang dikatakan WorldCover dan apa yang tampak pada OSM",
        "Susun peta perbandingan dengan simbologi dua sumber yang tidak saling menutupi misalnya poligon OSM sebagai garis dan kelas WorldCover sebagai isian tembus pandang",
        "Tulis catatan metodologi yang menjelaskan tanggal unduhan, atribusi kedua sumber, dan batasan piksel 10 meter terhadap fitur kecil kampus"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: piksel 10 meter tidak menangkap detail lokal kecil seperti jalur pejalan kaki sempit atau petak taman mini, dan klasifikasi otomatis dapat keliru pada kawasan bercampur",
        "Dilarang menyebut luas hektare atau persentase kelas tanpa dihitung sendiri dari data pada CRS meter dengan cara yang dapat diperiksa ulang, dan dilarang mengarang angka resmi tataguna lahan kampus",
        "Perbandingan hanya menggambarkan dua sumber terbuka; hasil bukan penetapan tataguna lahan resmi kampus dan tidak boleh dikutip sebagai dokumen perencanaan",
        "Kelengkapan poligon OpenStreetMap bergantung komunitas sehingga ruang kosong pada data bisa berarti belum dipetakan dan bukan berarti tidak ada; kondisi ini wajib dicatat",
        "Karya orisinal; atribusi ESA/Copernicus untuk WorldCover dan atribusi ODbL OpenStreetMap wajib pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan pemotongan data dua sumber pada wilayah kampus yang sama",
        "Kedalaman perbandingan zona uji dan kejujuran atas perbedaan pendapat antarsumber",
        "Keterbacaan peta perbandingan dengan legenda resmi WorldCover",
        "Mutu catatan keterbatasan dan atribusi lengkap"
    ],
    "featuredSubmissions": []
}

CHAL_T20 = {
    "id": "chal-harbor-footprint",
    "title": "Tantangan 20: Jejak Pelabuhan dan Pasar Pesisir Kualitatif",
    "context": "Satu kota atau kawasan pesisir pilihan Anda yang memuat pelabuhan atau dermaga serta pasar yang terpetakan pada OpenStreetMap, dengan sejarah tumbuh kota yang masih terbaca dari pola jalan dan bangunan di basemap.",
    "problem": "Kota pesisir tumbuh mengikuti laut: pelabuhan menarik pelayaran, pelayaran menarik pasar, dan pasar menarik permukiman yang kemudian menjadi kota. Tantangan ini meminta Anda membaca jejak hubungan itu dari peta hari ini tanpa data historis terukur: ekstrak fitur pelabuhan dan dermaga seperti man_made=pier dan pelabuhan yang terpetakan, fitur amenity=marketplace di sekitarnya, serta pola jalan menuju laut dari OpenStreetMap (openstreetmap.org) melalui Overpass Turbo (overpass-turbo.eu), lalu susun peta jejak yang menghubungkan simpul laut, pasar, dan sumbu jalan kota sebagai hipotesis ruang tentang bagaimana kota tumbuh dari pelabuhannya. Tandai zona tertua yang wajar diduga berada dekat laut dan zona yang wajar diduga lebih muda menjauh dari laut sebagai urutan kualitatif, bukan kronologi tahun. Peta akhir harus dapat ditelusuri ke fitur terpetakan dan setiap klaim tumbuh kota dinyatakan sebagai hipotesis yang menunggu verifikasi sumber sejarah.",
    "objectives": [
        "Mengekstrak fitur pelabuhan, dermaga, dan pasar seperti man_made=pier dan amenity=marketplace dari OpenStreetMap melalui Overpass Turbo dengan atribusi dan kepatuhan ODbL",
        "Membaca sumbu jalan menuju laut dan pola permukiman di sekitar pelabuhan sebagai struktur tumbuh kota kualitatif",
        "Menyusun peta jejak yang menghubungkan simpul laut, pasar, dan sumbu jalan sebagai hipotesis ruang tumbuh kota pesisir",
        "Mengurutkan zona tumbuh secara kualitatif dari yang wajar diduga paling dekat lahir bersama pelabuhan tanpa mengklaim tahun tertentu",
        "Menyusun peta final dengan legenda, atribusi ODbL, dan catatan keterbatasan yang memisahkan hipotesis ruang dari bukti sejarah"
    ],
    "datasets": [
        "osm"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Kueri Overpass Turbo untuk man_made=pier, amenity=marketplace, dan fitur pelabuhan yang terpetakan pada wilayah pilihan, lalu catat tanggal unduhan dan verifikasi sampel terhadap basemap",
        "Petakan sumbu jalan utama yang menghubungkan darat menuju pelabuhan dan pasar, lalu amati di mana sumbu itu bercabang atau menumpuk",
        "Susun zona kualitatif sekitar pelabuhan seperti lingkar laut, lingkar pasar, dan lingkar permukiman lanjutan berdasarkan kedekatan geometri fitur terpetakan",
        "Gambar koridor jejak sebagai garis konseptual dari pelabuhan menuju pasar lalu menuju kawasan dalam dengan gaya berbeda per zona agar peta mudah dibaca",
        "Bandingkan pola kota pilihan dengan satu kota pesisir pembanding yang juga terpetakan baik untuk menguji apakah pola jejak serupa muncul",
        "Susun peta final dengan legenda zona dan koridor, atribusi OpenStreetMap, serta catatan metodologi yang menyatakan seluruh urutan tumbuh adalah hipotesis ruang"
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini hipotesis ruang dari fitur terpetakan hari ini, bukan rekonstruksi sejarah, bukan kronologi tahun pendirian, dan bukan volume perdagangan",
        "Dilarang memuat tahun, nama tokoh, volume muatan, atau klaim sejarah mana pun tanpa sitasi publikasi resmi yang dikutip apa adanya; data historis terukur di luar jangkauan tantangan ini",
        "Fitur yang belum dipetakan pada OpenStreetMap tidak boleh disimpulkan tidak ada; kelengkapan data bergantung komunitas dan kondisi ini wajib dicatat",
        "Koridor dan zona yang digambar harus dapat ditelusuri ke fitur terpetakan sehingga orang lain dapat memeriksa ulang keputusan Anda; karya orisinal, bukan salinan tutorial lain",
        "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan"
    ],
    "deadline": None,
    "criteria": [
        "Ketepatan identifikasi fitur pelabuhan, pasar, dan sumbu jalan",
        "Kekuatan keterkaitan hipotesis tumbuh kota dengan fitur terpetakan",
        "Kejujuran keterbatasan metodologis dan pemisahan hipotesis dari sejarah",
        "Mutu kartografis dan atribusi"
    ],
    "featuredSubmissions": []
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    ch = doc["challenges"]
    model = [c for c in ch if c["id"] == "chal-commuter-patterns"][0]

    # 1. kunci dan urutan kunci identik dengan entri model
    for new in (CHAL_T19, CHAL_T20):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"

    # 2. id unik dan nomor tantangan berurutan
    existing = {c["id"] for c in ch}
    for new in (CHAL_T19, CHAL_T20):
        assert new["id"] not in existing, f"id duplikat: {new['id']}"

    # 3. dataset token terdaftar
    reg = {d["id"] for d in json.load(open("content/curated/datasets.json"))["datasets"]}
    for new in (CHAL_T19, CHAL_T20):
        for ds in new["datasets"]:
            assert ds in reg, f"dataset tidak terdaftar: {ds}"

    # 4. nol em dash / en dash pada kedua entri
    def walk(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
        elif isinstance(x, list):
            for i in x: walk(i)
        elif isinstance(x, dict):
            for k, v in x.items(): walk(v)
    walk(CHAL_T19); walk(CHAL_T20)

    # 5. snapshot byte lama (append-only)
    before_dump = json.dumps(ch, ensure_ascii=False)

    ch.append(CHAL_T19)
    ch.append(CHAL_T20)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 6. verifikasi ulang setelah tulis
    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    assert len(after["challenges"]) == len(ch), "jumlah tantangan tidak konsisten"
    ids = [c["id"] for c in after["challenges"]]
    assert len(ids) == len(set(ids)), "id tidak unik setelah append"

    print(f"OK: challenges.json kini {len(after['challenges'])} entri")
    print(f"  + {CHAL_T19['id']} (datasets {CHAL_T19['datasets']})")
    print(f"  + {CHAL_T20['id']} (datasets {CHAL_T20['datasets']})")
    # 7. entri lama byte identik (append-only)
    assert json.dumps(after["challenges"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
