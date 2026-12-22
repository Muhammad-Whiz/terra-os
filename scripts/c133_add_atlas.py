#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-133: tambah 2 entri atlas kualitatif tema bebas lanskap Indonesia.
atlas-rawa-pasang-surut (Rawa Pasang Surut dan Petak Airnya) dan
atlas-ladang-berpindah (Ladang Berpindah dan Mosaik Tepi Hutan).
Konseptual, tanpa angka, tanpa daftar resmi.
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

    existing_titles = [a["title"] for a in arr]
    for kw in ("Rawa Pasang Surut", "Ladang Berpindah"):
        assert not any(kw.lower() in t.lower() for t in existing_titles), f"tema sudah ada: {kw}"

    rawa = {
        "id": "atlas-rawa-pasang-surut",
        "title": "Rawa Pasang Surut dan Petak Airnya",
        "subtitle": "Konseptual kualitatif: dataran rendah berawa yang tergenang mengikuti pasang laut beserta saluran pasang surutnya dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa daftar kawasan rawa resmi, tanpa angka luas dan luapan, dan tanpa klaim kualitas air",
        "kind": "hybrid-map",
        "mapStyle": {"basemap": "osm", "center": [103.8, -2.2], "zoom": 4.8, "overlay": "none"},
        "bbox": [94.5, -11.2, 141.2, 6.3],
        "source": "Konsep rawa pasang surut dan petak airnya sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan daftar kawasan rawa resmi, angka luas maupun luapan, dan tidak mengklaim kualitas airnya karena penetapan kawasan dan pengukuran air merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang pelindung mangrove lihat atlas-coastal-mangrove, risiko banjir pesisir lihat atlas-coastal-flood, lawan petak tambak yang digali lihat atlas-tambak-pesisir, pangan lokal lihat atlas-pangan-lokal, dan air tanah lihat atlas-groundwater-aquifer pada atlas ini",
        "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
        "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
        "legend": [
            "Dataran rendah berawa: tanah rendah di tepi laut yang tergenang mengikuti irama pasang dan surut (konseptual)",
            "Saluran pasang surut: jalur air yang membawa pasang masuk sampai jauh ke dataran dan membuang surut kembali keluar (konseptual)",
            "Barisan mangrove di tepi laut: pelindung hijau di depan sebagaimana dibaca entri mangrove pesisir (rujukan silang)",
            "Gundukan tepian dan permukiman: kehidupan yang menumpuk pada tanah yang lebih tinggi dan lebih kering di antara rawa (rujukan kualitatif)",
            "Batasan pembacaan: daftar kawasan rawa, luas, status lahan, dan kualitas air wajib dirujuk data resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)",
        ],
        "orientation": "Utara di atas",
        "projection": "Web mercator (EPSG:3857); batas rawa dan saluran tidak digambar sebagai poligon resmi sehingga entri ini membingkai rawa pasang surut sebagai lapisan pembacaan pesisir awal, bukan penetapan kawasannya",
        "scientificExplanation": "Rawa pasang surut adalah dataran rendah di tepi laut yang hidupnya diatur oleh pasang laut: saat pasang naik air masuk melalui sungai kecil dan saluran sampai jauh ke dataran, saat surut turun air kembali keluar, sehingga wajah rawa berganti antara tergenang dan mengering setiap hari, dan genangan saat pasang tinggi bertemu hujan deras menyertai tepian semacam ini sebagaimana dibingkai entri atlas-coastal-flood. Bentuk ini berbeda dari petak tambak yang kolamnya digali manusia berdinding pintu air sebagaimana dibaca entri atlas-tambak-pesisir: pada rawa pasang surut, dataran yang tergenang tidak digali menjadi kolam melainkan menerima air yang datang sendiri lewat saluran yang diatur manusia. Barisan mangrove berdiri di depan sebagai pelindung sebagaimana diuraikan entri atlas-coastal-mangrove, kehidupan menumpuk pada gundukan tepian yang lebih tinggi dan lebih kering di antara rawa, petak air semacam ini menjadi bagian pangan tepian sebagaimana dibingkai entri atlas-pangan-lokal, dan air yang meresap ke tanah menyertai pembacaan air tanah pada entri atlas-groundwater-aquifer. Pembacaan kualitatif ini berhenti sebelum pengukuran: daftar kawasan rawa, luas, status lahan, dan kualitas air adalah hasil penetapan dan pengukuran resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca rawa pasang surut dan pertanyaannya, bukan penetapan kawasannya.",
        "geographicInterpretation": "Telusuri basemap pada satu dataran rawa pilihan, ikuti jalur saluran dari tepi laut sampai ujungnya ke dalam dataran, bandingkan tanah yang tergenang dengan gundukan yang dipilih permukiman, amati barisan mangrove di depan, lalu rumuskan pertanyaan bagaimana irama pasang surut menata kehidupan di dataran rendah tepi laut.",
        "analyticalQuestions": [
            "Mengapa dataran rendah tepi laut tergenang mengikuti pasang surut, dan bagaimana saluran mengatur arah airnya?",
            "Bagaimana rawa pasang surut berbeda dari petak tambak yang digali berdinding pintu air?",
            "Mengapa daftar kawasan rawa, luas, status lahan, dan kualitas air tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?",
        ],
    }

    ladang = {
        "id": "atlas-ladang-berpindah",
        "title": "Ladang Berpindah dan Mosaik Tepi Hutan",
        "subtitle": "Konseptual kualitatif: petak ladang kecil di tepi hutan yang wajahnya berganti tahun demi tahun dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa daftar kawasan resmi, tanpa angka luas dan jumlah petak, dan tanpa klaim status lahan",
        "kind": "hybrid-map",
        "mapStyle": {"basemap": "osm", "center": [113.5, -1.0], "zoom": 4.8, "overlay": "none"},
        "bbox": [94.5, -11.2, 141.2, 6.3],
        "source": "Konsep ladang berpindah dan mosaik tepi hutan sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan daftar kawasan resmi, angka luas maupun jumlah petak, dan tidak mengklaim status lahan karena penetapan kawasan dan pencatatan lahan merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang fungsi kawasan hutan lihat atlas-forest-function, lawan sawah lereng yang tetap lihat atlas-terasering-sawah, pangan lokal lihat atlas-pangan-lokal, dan musim tanam penganan kekeringan lihat atlas-drought-agriculture pada atlas ini",
        "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
        "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
        "legend": [
            "Mosaik ladang: bercak petak kecil di tepi hutan yang wajahnya berganti tahun demi tahun (konseptual)",
            "Ladang baru dan ladang tua: petak yang baru dibuka berdampingan dengan petak yang mulai dipulihkan semaknya (konseptual)",
            "Jalan kecil dan rumah ladang: pintu menuju petak dari permukiman tepi (rujukan kualitatif)",
            "Hutan di sekeliling mosaik: pemandang tetap yang membedakan bercak ladang dari hutan yang utuh (rujukan silang)",
            "Batasan pembacaan: daftar kawasan, luas, jumlah petak, dan status lahan wajib dirujuk data resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)",
        ],
        "orientation": "Utara di atas",
        "projection": "Web mercator (EPSG:3857); petak ladang tidak digambar sebagai poligon resmi sehingga entri ini membingkai mosaik ladang sebagai lapisan pembacaan lanskap awal, bukan penetapan kawasannya",
        "scientificExplanation": "Ladang berpindah adalah cara bertani yang membuka petak kecil di tepi hutan untuk beberapa musim tanam, lalu meninggalkannya untuk pulih kembali menjadi semak dan membuka petak baru di tempat lain, sehingga basemap memperlihatkan mosaik bercak terang dan gelap yang wajahnya berganti tahun demi tahun. Bentuk ini berbeda dari sawah terasering yang petaknya tertata tetap mengikuti garis lereng sebagaimana dibaca entri atlas-terasering-sawah: mosaik ladang tidak tertata tetap melainkan berpindah mengikuti pemulihan tanah. Hutan di sekelilingnya menjadi pemandang tetap yang membedakan bercak ladang dari hutan yang utuh sebagaimana fungsi kawasan hutan dibingkai entri atlas-forest-function, musim tanam mengikuti irama hujan dan penganan kekeringan sebagaimana dibaca entri atlas-drought-agriculture, dan hasil petak menumpang pada keberagaman pangan tepian sebagaimana dibingkai entri atlas-pangan-lokal. Pembacaan kualitatif ini berhenti sebelum pengukuran: daftar kawasan, luas, jumlah petak, dan status lahan adalah hasil penetapan dan pencatatan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca mosaik ladang dan pertanyaannya, bukan penetapan status lahannya.",
        "geographicInterpretation": "Telusuri basemap pada satu tepi hutan pilihan, baca bercak terang dan gelap yang membentuk mosaik, bandingkan petak yang baru dibuka dengan petak yang mulai dipulihkan semaknya, ikuti jalan kecil dari permukiman tepi menuju petak, lalu rumuskan pertanyaan bagaimana berpindahnya ladang menata hubungan kehidupan dengan hutan di sekelilingnya.",
        "analyticalQuestions": [
            "Mengapa wajah mosaik ladang berganti tahun demi tahun, dan apa yang menyebabkan petak berpindah tempat?",
            "Bagaimana mosaik ladang berpindah berbeda dari sawah terasering yang petaknya tetap di lereng?",
            "Mengapa daftar kawasan, luas, jumlah petak, dan status lahan tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?",
        ],
    }

    refs_rawa = ["atlas-coastal-mangrove", "atlas-coastal-flood", "atlas-tambak-pesisir", "atlas-pangan-lokal", "atlas-groundwater-aquifer"]
    refs_ladang = ["atlas-forest-function", "atlas-terasering-sawah", "atlas-pangan-lokal", "atlas-drought-agriculture"]

    for ent, refs in ((rawa, refs_rawa), (ladang, refs_ladang)):
        assert list(ent.keys()) == model_keys, f"key order {ent['id']} beda dari model"
        assert list(ent["mapStyle"].keys()) == model_map_keys
        assert ent["kind"] == "hybrid-map"
        assert ent["bbox"] == [94.5, -11.2, 141.2, 6.3]
        assert len(ent["legend"]) == 5
        assert len(ent["analyticalQuestions"]) == 3
        walk_no_dash(ent, ent["id"])
        for r in refs:
            assert r in ent["source"], f"{r} tidak muncul di source {ent['id']}"
            assert r in ent["scientificExplanation"], f"{r} tidak muncul di penjelasan ilmiah {ent['id']}"
        for tok in set(re.findall(r"atlas-[a-z-]+", ent["source"] + " " + ent["scientificExplanation"])):
            assert tok in atlas_ids, f"rujukan tak dikenal: {tok}"

    assert rawa["id"] not in atlas_ids
    assert ladang["id"] not in atlas_ids
    assert rawa["title"] not in existing_titles and ladang["title"] not in existing_titles

    arr.append(rawa)
    arr.append(ladang)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    after = json.load(open(PATH, encoding="utf-8"))["atlas"]
    assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    assert len(after) == old_total + 2
    ids = [a["id"] for a in after]
    assert len(set(ids)) == len(ids), "id tidak unik"
    print("OK: atlas %d -> %d (+atlas-rawa-pasang-surut, +atlas-ladang-berpindah)" % (old_total, len(after)))
    print("    center:", rawa["mapStyle"]["center"], "dan", ladang["mapStyle"]["center"], "| zoom 4.8 | basemap osm")

if __name__ == "__main__":
    main()
