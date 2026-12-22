# -*- coding: utf-8 -*-
"""C-58: tambah 2 entri atlas (restorasi mangrove konseptual; zonasi wilayah laut konseptual) ke atlas.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash; tanpa angka fabrikasi."""
import json

PATH = "content/curated/atlas.json"

E1 = {
    "id": "atlas-mangrove-restoration",
    "title": "Restorasi Mangrove Pesisir Indonesia",
    "subtitle": "Konsep degradasi dan pemulihan mangrove pesisir serta peran kebijakan restorasi nasional dibaca pada basemap nasional",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [116.5, -4.0],
        "zoom": 4.5,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Kebijakan restorasi mangrove Kementerian Lingkungan Hidup dan Kehutanan (klhk.go.id) yang pelaksanaannya melibatkan Badan Restorasi Mangrove dan Gugus Pulau Kecil; kelas Mangroves ESA WorldCover 10 m/2021 (esa-worldcover.org) sebagai rujukan tutupan tahun 2021; basemap OpenTopoMap dan OpenStreetMap contributors (openstreetmap.org); peta menggambarkan konsep dinamika degradasi dan restorasi secara kualitatif tanpa angka target, tanpa peta lokasi proyek resmi, dan tanpa pernyataan tingkat keberhasilan; entri pembanding tutupan lihat atlas-mangrove-extent dan atlas-coastal-mangrove pada atlas ini",
    "sourceDate": "Kebijakan restorasi Kementerian Lingkungan Hidup dan Kehutanan diperbarui berkala sesuai edisi yang dirujuk; kelas WorldCover merujuk tutupan tahun 2021; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Mangrove utuh: bentang hutan pesisir pada muara, teluk, dan delta yang menjaga garis pantai serta menjadi habitat komunitas pesisir (konseptual)",
        "Mangrove terdegradasi: areal mangrove yang menipis atau terpotong karena konversi tambak, pembukaan lahan, atau tekanan permukiman, terbaca dari pola tutupan (konseptual)",
        "Areal pemulihan: mangrove muda atau regenerasi alam yang mulai menutup kembali areal yang sebelumnya terbuka (konseptual)",
        "Prioritas restorasi: wilayah yang menjadi sasaran kebijakan pemulihan berdasarkan pertimbangan kesesuaian ekologis dan kebutuhan pesisir, digambarkan kualitatif tanpa lokasi proyek resmi (konseptual)",
        "Pesisir terpapar: garis pantai tanpa pelindung mangrove yang lebih terbuka terhadap abrasi dan banjir rob (konseptual)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); tingkat keberhasilan restorasi dan luas areal tidak terbaca dari basemap sehingga konsep digambarkan kualitatif tanpa angka",
    "scientificExplanation": "Mangrove adalah ekosistem hutan pesisir bertoleransi air payau yang menyimpan banyak air dan sedimen pada bentang muara, teluk, dan delta; akar pangannya menahan pasang dan gelombang, menstabilkan garis pantai terhadap abrasi, dan menyediakan habitat bagi komunitas pesisir. Degradasi mangrove umumnya berawal dari konversi areal menjadi tambak atau lahan kegiatan lain, pembukaan kawasan, dan tekanan permukiman, yang menyisakan tutupan terpotong dan hidrologi muara terganggu. Restorasi tidak berhenti pada penanaman: pemulihan yang sehat mengembalikan aliran air dan penghubung muara terlebih dahulu, memilih jenis dan lokasi yang sesuai, lalu melibatkan masyarakat pesisir dalam pemeliharaan jangka panjang. Kebijakan nasional restorasi mangrove ditangani Kementerian Lingkungan Hidup dan Kehutanan (klhk.go.id) dengan pelibatan Badan Restorasi Mangrove dan Gugus Pulau Kecil sebagai pendekatan lintas pemangku kepentingan. Pengamatan tutupan dari luar angkasa seperti kelas Mangroves ESA WorldCover 10 m/2021 (esa-worldcover.org) membantu membaca sebaran dan perubahan tutupan pada waktu tunggal, tetapi status keberhasilan restorasi pada setiap lokasi memerlukan verifikasi lapangan dan data program resmi. Peta ini menggambarkan konsep dinamika degradasi dan pemulihan secara kualitatif pada basemap nyata, bukan peta lokasi proyek resmi, dan tidak menampilkan angka target maupun tingkat keberhasilan.",
    "geographicInterpretation": "Baca peta nasional ini dengan mencari bentang pesisir yang paling bersahabat bagi mangrove: muara sungai besar, teluk dangkal, dan delta, misalnya pesisir timur Sumatera, pesisir utara Jawa, pesisir selatan Kalimantan, dan pesisir Papua. Pada basemap, perhatikan pola garis pantai yang bergerigi dan berlempeng lepas yang biasanya menandai bentang mangrove, lalu bayangkan perbedaan fungsi pesisir sebelum dan sesudah bentangnya menipis. Untuk membaca tutupan mangrove secara nyata gunakan entri atlas-mangrove-extent pada atlas ini yang mengutip kelas Mangroves ESA WorldCover, dan untuk dinamika pesisir lihat pula atlas-coastal-mangrove dan atlas-coastal-flood pada atlas ini. Status keberhasilan restorasi pada lokasi tertentu tidak dapat dibaca dari basemap; rujuk program dan data Kementerian Lingkungan Hidup dan Kehutanan (klhk.go.id) serta informasi resmi lain sebelum menarik kesimpulan. Ingatkan pembaca peta bahwa restorasi berproses puluhan tahun dan kesuksesannya bergantung pada hidrologi serta partisipasi masyarakat, bukan hanya jumlah bibit yang ditanam.",
    "analyticalQuestions": [
        "Mengapa konversi mangrove menjadi tambak dan areal kegiatan pesisir merupakan pendorong utama degradasi pada pesisir Indonesia, dan kompromi ekonomi apa yang muncul di antara kepentingan tersebut?",
        "Mengapa pengembalian hidrologi muara dan partisipasi masyarakat menjadi syarat keberhasilan restorasi, bukan hanya penanaman bibit dalam jumlah banyak?",
        "Bagaimana fungsi pelindung mangrove terhadap abrasi dan banjir rob seharusnya diterjemahkan menjadi keputusan tata ruang pesisir pada wilayah yang rentan?"
    ]
}

E2 = {
    "id": "atlas-marine-zoning",
    "title": "Zonasi Wilayah Laut dan Pesisir Indonesia",
    "subtitle": "Konsep zona perlindungan dan zona pemanfaatan dalam rencana zonasi wilayah laut provinsi dibaca pada basemap nasional",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [118.5, -5.0],
        "zoom": 4.4,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Undang-Undang Nomor 32 Tahun 2014 tentang Kelautan sebagai dasar perencanaan wilayah laut; rencana zonasi wilayah pesisir dan pulau pulau kecil provinsi yang ditetapkan melalui peraturan Menteri Kelautan dan Perikanan (kkp.go.id); rujukan geospasial BIG (big.go.id); basemap OpenStreetMap contributors (openstreetmap.org); peta konseptual tidak menampilkan zona resmi, tidak merujuk nomor peraturan menteri tertentu, dan tidak menampilkan batas zona pada basemap; entri pembanding tata ruang darat lihat atlas-spatial-planning pada atlas ini",
    "sourceDate": "Rencana zonasi wilayah laut provinsi diperbarui melalui proses revisi sesuai ketentuan yang berlaku pada masing-masing provinsi; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Zona perlindungan: ruang wilayah laut dan pesisir yang ditetapkan dalam rencana zonasi untuk menjaga fungsi ekosistem, keanekaragaman hayati, dan aspek lindung lainnya (konseptual)",
        "Zona pemanfaatan: ruang laut untuk kegiatan perikanan, transportasi, pariwisata, industri, dan kegiatan ekonomi lain sesuai ketentuan zonasi (konseptual)",
        "Batas wilayah laut provinsi: lingkup perencanaan zonasi wilayah laut yang disusun dan ditetapkan pada tingkat provinsi (konseptual)",
        "Pulau pulau kecil: gugusan pulau dengan karakter pesisir khas yang perencanaannya menyatu dengan wilayah laut di sekitarnya (konseptual)",
        "Pesisir terpadu: daratan yang bersambung dengan wilayah laut yang pengelolaannya memerlukan koordinasi lintas sektor dan lintas tingkat pemerintahan (konseptual)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); batas zona resmi tidak terbaca dari basemap sehingga konsep zonasi digambarkan konseptual tanpa poligon zona",
    "scientificExplanation": "Perencanaan wilayah laut Indonesia memiliki dasar Undang-Undang Nomor 32 Tahun 2014 tentang Kelautan yang menempatkan wilayah laut sebagai ruang hidup dan ruang ekonomi yang memerlukan perencanaan terpadu. Alat perencanaan spasial laut pada tingkat provinsi adalah rencana zonasi wilayah pesisir dan pulau pulau kecil (RZWP-3K) yang disusun pemerintah provinsi dan ditetapkan melalui peraturan Menteri Kelautan dan Perikanan; di dalamnya, wilayah laut dibagi menjadi zona perlindungan untuk menjaga fungsi ekosistem dan zona pemanfaatan untuk kegiatan ekonomi seperti perikanan, transportasi, pariwisata, dan industri. Zonasi laut menyelesaikan persoalan yang tidak muncul pada tata ruang darat: aktivitas perikanan, pelayaran, budidaya, wisata bahari, dan instalasi energi bersaing pada ruang yang sama dan bergerak sepanjang tahun, sehingga kepastian lokasi dan ketentuan kegiatan menjadi penting untuk mencegah konflik antar pengguna serta menjaga keberlanjutan. Zonasi laut juga bersambung dengan tata ruang darat sebagaimana diatur peraturan tata ruang wilayah nasional, dan entri atlas-spatial-planning pada atlas ini menguraikan sisi daratnya. Rencana zonasi tidak bersifat permanen; revisi dilakukan melalui proses berkala dengan kajian dan partisipasi pemangku kepentingan. Peta ini menggambarkan konsep zonasi secara konseptual pada basemap nyata, bukan peta zona resmi, dan tidak menampilkan batas zona mana pun.",
    "geographicInterpretation": "Baca peta nasional ini dengan membayangkan seluruh ruang biru pada basemap sebagai ruang rencana: laut di antara pulau, selat strategis yang ramai pelayaran, dan perairan di depan kota pesisir yang menjadi titik temu kepentingan banyak sektor. Kenali wilayah laut yang menjadi lingkup provinsi pesisir, perhatikan gugusan pulau pulau kecil yang perencanaannya menyatu dengan perairan sekitarnya, dan pikirkan aktivitas apa yang mungkin bersaing di setiap ruang tersebut, misalnya perikanan tangkap lawan jalur pelayaran atau wisata bahari lawan instalasi kegiatan ekonomi. Batas zona resmi tidak digambarkan pada peta ini dan tidak dapat dibaca dari basemap; untuk zona nyata pada provinsi tertentu rujuk dokumen rencana zonasi wilayah pesisir dan pulau pulau kecil provinsi yang berlaku serta informasi Kementerian Kelautan dan Perikanan (kkp.go.id), dengan acuan keruangan BIG (big.go.id). Untuk sisi tata ruang darat yang harus bersambung dengan zonasi laut, gunakan entri atlas-spatial-planning pada atlas ini.",
    "analyticalQuestions": [
        "Mengapa perencanaan wilayah laut disusun pada tingkat provinsi, dan konflik penggunaan ruang apa yang muncul bila sektor perikanan, transportasi, dan pariwisata kekurangan ketepatan lokasi?",
        "Apa perbedaan fungsi zona perlindungan dan zona pemanfaatan dalam rencana zonasi wilayah laut, dan mengapa keduanya perlu hadir seimbang?",
        "Bagaimana zonasi laut seharusnya bersambung dengan tata ruang darat pada kawasan pesisir yang padat kegiatan, dan titik koordinasi apa yang paling krusial?"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    atlas = doc["atlas"]
    model = atlas[-1]

    for new in (E1, E2):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"
        assert new["id"] not in {e["id"] for e in atlas}, f"id duplikat: {new['id']}"
        stack = [new]
        while stack:
            x = stack.pop()
            if isinstance(x, str):
                assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
            elif isinstance(x, list):
                stack.extend(x)
            elif isinstance(x, dict):
                stack.extend(x.values())

    before_dump = json.dumps(atlas, ensure_ascii=False)
    atlas.append(E1)
    atlas.append(E2)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    ids = [e["id"] for e in after["atlas"]]
    assert len(ids) == len(set(ids)), "id tidak unik"
    assert json.dumps(after["atlas"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"

    print(f"OK: atlas.json kini {len(after['atlas'])} entri")
    print(f"  + {E1['id']} ({E1['kind']} {E1['mapStyle']['basemap']})")
    print(f"  + {E2['id']} ({E2['kind']} {E2['mapStyle']['basemap']})")
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
