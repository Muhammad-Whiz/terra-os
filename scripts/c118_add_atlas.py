#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-118: tambah 2 entri atlas kualitatif tema bebas lanskap Indonesia.
atlas-pulau-kecil (Pulau Kecil dan Lingkar Pantai) dan atlas-tambak-pesisir
(Tambak Pesisir dan Pintu Air). Konseptual, tanpa angka, tanpa daftar resmi.
Schema: salin persis key order entri terakhir atlas.json (append-only)."""
import json, re

PATH = "content/curated/atlas.json"
EM, EN = "\u2014", "\u2013"

def walk_no_dash(obj, path=""):
    if isinstance(obj, str):
        assert EM not in obj and EN not in obj, f"dash pada {path}"
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk_no_dash(v, f"{path}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            walk_no_dash(v, f"{path}.{k}")

def main():
    data = json.load(open(PATH, encoding="utf-8"))
    arr = data["atlas"]
    model = arr[-1]
    model_keys = list(model.keys())
    model_map_keys = list(model["mapStyle"].keys())
    before_dump = json.dumps(arr, ensure_ascii=False)
    old_total = len(arr)
    atlas_ids = {a["id"] for a in arr}

    # Tema harus belum ada sebelumnya (cek judul lama)
    existing_titles = [a["title"] for a in arr]
    for kw in ("Pulau Kecil", "Lingkar Pantai", "Tambak", "Pintu Air"):
        assert not any(kw.lower() in t.lower() for t in existing_titles), f"tema sudah ada: {kw}"

    pulau = {
        "id": "atlas-pulau-kecil",
        "title": "Pulau Kecil dan Lingkar Pantai",
        "subtitle": "Konseptual kualitatif: pulau kecil yang seluruh tepinya menghadap laut dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa daftar pulau resmi, tanpa angka luas dan jumlah penduduk, dan tanpa klaim ketersediaan air tawar",
        "kind": "hybrid-map",
        "mapStyle": {"basemap": "osm", "center": [122.9, -8.3], "zoom": 4.8, "overlay": "none"},
        "bbox": [94.5, -11.2, 141.2, 6.3],
        "source": "Konsep pulau kecil dan lingkar pantai sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan daftar pulau resmi, angka luas wilayah, maupun angka jumlah penduduk karena penetapan pulau dan sensus penduduk merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang jaringan pasar antarpulau lihat atlas-pasar-antarpulau, lorong laut dan selat lihat atlas-strategic-strait, teluk meneduhkan dan dermaga kecil lihat atlas-teluk-pelabuhan, ketersediaan air tanah lihat atlas-groundwater-aquifer, dan angin musim pelayaran lihat atlas-angin-pelayaran pada atlas ini",
        "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
        "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
        "legend": [
            "Lingkar pantai: seluruh tepi pulau kecil menghadap laut sekaligus sehingga garis pantai membungkus seluruh daratannya dan tidak ada sisi yang benar benar terlindung jauh dari gelombang (konseptual)",
            "Permukiman menghadap lorong laut: rumah dan kegiatan harian menumpuk pada sisi yang menghadap pulau tetangga atau selat yang lebih tenang (rujukan kualitatif)",
            "Sandaran perahu dan dermaga kecil: tepian yang paling terlindung menjadi pintu keluar masuk barang dan orang antarpulau (rujukan silang)",
            "Air tawar yang peka: lahan kecil menyimpan air hujan dalam jumlah terbatas sehingga sumur dan mata air menjadi jantung kehidupan yang peka terhadap air laut (rujukan silang)",
            "Batasan pembacaan: daftar pulau, luas, jumlah penduduk, dan status sumber air wajib dirujuk data resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)",
        ],
        "orientation": "Utara di atas",
        "projection": "Web mercator (EPSG:3857); tepian pulau kecil tidak digambar sebagai poligon resmi sehingga entri ini membingkai pulau kecil sebagai lapisan pembacaan pesisir awal, bukan penetapan daftar pulau",
        "scientificExplanation": "Pulau kecil adalah daratan yang seluruh tepinya menghadap laut: berbeda dari pulau besar yang punya pedalaman, hampir tidak ada titik di pulau kecil yang jauh dari emburan gelombang. Lingkar pantai inilah wajah pertamanya, dan karena laut mengelilingi dari segala arah, kehidupan di atasnya selalu memilih sisi: sisi yang menghadap pulau tetangga atau selat yang lebih tenang menjadi tempat permukiman menumpuk, sementara sisi yang menghadap laut lepas menyisakan tepian yang lebih sunyi. Pintu keluar masuk barang dan orang menumpang pada tepian yang paling terlindung berupa sandaran perahu dan dermaga kecil sebagaimana dibaca entri atlas-teluk-pelabuhan, lalu menyambung ke jaringan pasar antarpulau sebagaimana diuraikan entri atlas-pasar-antarpulau yang menggerakkan kebutuhan harian antar pulau. Lorong laut di antara pulau bukan hanya sela: ia adalah jalan yang diikuti perahu mengikuti angin musim sebagaimana diuraikan entri atlas-angin-pelayaran, dan bila lorongnya sibuk dilayari antarpulau, sela itu pun menjadi ruang yang dibingkai entri atlas-strategic-strait. Di dalam daratan yang sempit, air tawar menjadi kekayaan yang paling peka: air hujan disimpan tanah dalam jumlah terbatas dan sumur yang terlalu dekat laut mudah terdorong rasa, sehingga kepekaan membaca sumber air tanah sebagaimana diuraikan entri atlas-groundwater-aquifer menjadi kunci kehidupan pulau kecil. Pembacaan kualitatif ini berhenti sebelum penetapan: daftar pulau, luas, jumlah penduduk, dan status sumber air adalah hasil penetapan dan sensus resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca pulau kecil dan pertanyaannya, bukan daftar maupun penilaiannya.",
        "geographicInterpretation": "Telusuri basemap pada satu pulau kecil pilihan, ikuti lingkar pantainya dari satu titik hingga kembali ke titik yang sama, amati sisi mana yang menumpuk permukiman dan sandaran perahu, bandingkan sisi yang menghadap selat dengan sisi yang menghadap laut lepas, amati kepekaan sumur dan mata air dari pembacaan keterangan umum, lalu rumuskan pertanyaan bagaimana pulau kecil menata kehidupannya di antara laut yang mengelilingi dan air tawar yang terbatas.",
        "analyticalQuestions": [
            "Mengapa seluruh tepi pulau kecil disebut lingkar pantai, dan bagaimana kehidupan memilih sisi yang menghadap selat tenang atau laut lepas?",
            "Bagaimana sandaran perahu, jaringan pasar antarpulau, dan lorong laut menyambung pulau kecil dengan pulau tetangganya?",
            "Mengapa daftar pulau, luas, jumlah penduduk, dan status sumber air tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?",
        ],
    }

    tambak = {
        "id": "atlas-tambak-pesisir",
        "title": "Tambak Pesisir dan Pintu Air",
        "subtitle": "Konseptual kualitatif: kolam tambak berpola kotak di tepi pantai beserta pintu airnya dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa angka produksi, tanpa daftar kawasan budidaya resmi, dan tanpa klaim kepemilikan petak",
        "kind": "hybrid-map",
        "mapStyle": {"basemap": "osm", "center": [110.8, -6.5], "zoom": 4.8, "overlay": "none"},
        "bbox": [94.5, -11.2, 141.2, 6.3],
        "source": "Konsep tambak pesisir dan pintu air sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan angka produksi, luas petak, maupun daftar kawasan budidaya resmi karena penetapan kawasan dan data produksi merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang pelindung mangrove lihat atlas-coastal-mangrove, risiko banjir pesisir lihat atlas-coastal-flood, pangan lokal lihat atlas-pangan-lokal, dan koridor pantai utara lihat atlas-pantura-corridor pada atlas ini",
        "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
        "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
        "legend": [
            "Pola kotak petak: kolam tambak yang digali berdampingan membentuk kotak kotak beraturan di tepi pantai sehingga mudah dibedakan dari bentang alam yang lain (konseptual)",
            "Pintu air: gerbang kecil pada bendung kolam yang membuka dan menutup jalan air antara kolam dan laut mengikuti pasang surut (konseptual)",
            "Saluran air primer dan sekunder: jalur air yang menyalurkan dan membuang air laut ke seluruh petak melalui pintu masuk bersama (rujukan kualitatif)",
            "Tepian yang menahan gelombang: barisan mangrove dan garis pantai di depan petak menjadi pelindung yang menyertai pembacaan risiko banjir pesisir (rujukan silang)",
            "Batasan pembacaan: produksi, luas petak, kepemilikan, dan status kawasan wajib dirujuk data resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)",
        ],
        "orientation": "Utara di atas",
        "projection": "Web mercator (EPSG:3857); petak tambak tidak digambar sebagai poligon resmi sehingga entri ini membingkai tambak pesisir sebagai lapisan pembacaan pesisir awal, bukan peta usaha budidaya",
        "scientificExplanation": "Tambak adalah lanskap buatan manusia yang menyalin kebiasaan pasang surut: petak yang digali di tepi pantai diisi air laut ketika pasang dan dikuras ketika surut, sehingga ikan dan udang yang masuk bersama air disimpan lalu dipanen. Pola kotaknya beraturan karena kolam dibangun berdampingan dengan bendung yang rapi, dan pintu air menjadi jantung setiap petak: gerbang kecil yang membuka memasukkan air laut bersama anakan ikan saat pasang, lalu menutup menahan air di dalam kolam saat surut. Air mengalir beraturan melalui saluran primer yang membawa dari pintu masuk bersama dan saluran sekunder yang menyambung antar petak, sehingga seluruh blok tambak hidup mengikuti irama pasang surut yang sama. Di depannya, barisan mangrove sebagaimana diuraikan entri atlas-coastal-mangrove menahan gelombang dan memelihara air sebelum masuk pintu, sementara tepian yang sama menyertai pembacaan risiko banjir pesisir sebagaimana dibingkai entri atlas-coastal-flood karena petak yang dikelola berdekatan dengan laut. Hasil tambak menyumbang meja pangan sehari hari sebagaimana dibingkai entri atlas-pangan-lokal, dan blok tambak yang berjejer panjang di pesisir utara Jawa ikut membentuk koridor pantai utara sebagaimana diuraikan entri atlas-pantura-corridor. Pembacaan kualitatif ini berhenti sebelum data: produksi, luas petak, kepemilikan, dan status kawasan adalah hasil pencatatan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca tambak pesisir dan pertanyaannya, bukan penilaian usaha tambaknya.",
        "geographicInterpretation": "Telusuri basemap pada satu pesisir yang berpetak tambak pilihan, amati pola kotak petak dan bendungnya, cari pintu air yang menghubungkan kolam dengan laut dan saluran primer yang menyalurkannya, amati barisan mangrove di depan petak dari pembacaan keterangan umum, lalu rumuskan pertanyaan bagaimana masyarakat tambak menata hidupnya mengikuti pasang surut.",
        "analyticalQuestions": [
            "Mengapa pola kotak tambak mudah dibedakan dari bentang alam yang lain, dan bagaimana pintu air mengikuti irama pasang surut?",
            "Bagaimana saluran primer, saluran sekunder, dan barisan mangrove bekerja bersama pada blok tambak pesisir?",
            "Mengapa produksi, luas petak, kepemilikan, dan status kawasan tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?",
        ],
    }

    refs_pulau = ["atlas-pasar-antarpulau", "atlas-strategic-strait", "atlas-teluk-pelabuhan", "atlas-groundwater-aquifer", "atlas-angin-pelayaran"]
    refs_tambak = ["atlas-coastal-mangrove", "atlas-coastal-flood", "atlas-pangan-lokal", "atlas-pantura-corridor"]

    for ent, refs in ((pulau, refs_pulau), (tambak, refs_tambak)):
        assert list(ent.keys()) == model_keys, f"key order {ent['id']} beda dari model"
        assert list(ent["mapStyle"].keys()) == model_map_keys
        assert ent["kind"] == "hybrid-map"
        assert ent["bbox"] == [94.5, -11.2, 141.2, 6.3]
        assert len(ent["legend"]) == 5
        assert len(ent["analyticalQuestions"]) == 3
        walk_no_dash(ent, ent["id"])
        # setiap rujukan silang harus muncul di source DAN scientificExplanation, dan id-nya ada
        for r in refs:
            assert r in ent["source"], f"{r} tidak muncul di source {ent['id']}"
            assert r in ent["scientificExplanation"], f"{r} tidak muncul di penjelasan ilmiah {ent['id']}"
        for tok in set(re.findall(r"atlas-[a-z-]+", ent["source"] + " " + ent["scientificExplanation"])):
            assert tok in atlas_ids, f"rujukan tak dikenal: {tok}"

    assert pulau["id"] not in atlas_ids
    assert tambak["id"] not in atlas_ids
    # tema harus saling berbeda dari yang sudah ada: cek judul baru unik
    assert pulau["title"] not in existing_titles and tambak["title"] not in existing_titles

    arr.append(pulau)
    arr.append(tambak)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    after = json.load(open(PATH, encoding="utf-8"))["atlas"]
    assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    assert len(after) == old_total + 2
    ids = [a["id"] for a in after]
    assert len(set(ids)) == len(ids), "id tidak unik"
    print("OK: atlas %d -> %d (+atlas-pulau-kecil, +atlas-tambak-pesisir)" % (old_total, len(after)))
    print("    center:", pulau["mapStyle"]["center"], "dan", tambak["mapStyle"]["center"], "| zoom 4.8 | basemap osm")

if __name__ == "__main__":
    main()
