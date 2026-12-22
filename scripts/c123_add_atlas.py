#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-123: tambah 2 entri atlas kualitatif tema bebas lanskap Indonesia.
atlas-laguna-garis-pasir (Laguna dan Garis Pasir) dan atlas-waduk-tepi-air
(Waduk dan Tepi Air Buatan). Konseptual, tanpa angka, tanpa daftar resmi.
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
    for kw in ("Laguna", "Garis Pasir", "Waduk", "Tepi Air"):
        assert not any(kw.lower() in t.lower() for t in existing_titles), f"tema sudah ada: {kw}"

    laguna = {
        "id": "atlas-laguna-garis-pasir",
        "title": "Laguna dan Garis Pasir",
        "subtitle": "Konseptual kualitatif: laut kecil yang terpisah dari laut lepas oleh garis pasir dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa daftar laguna resmi, tanpa angka kedalaman dan luas, dan tanpa klaim kualitas air",
        "kind": "hybrid-map",
        "mapStyle": {"basemap": "osm", "center": [108.7, -7.6], "zoom": 4.8, "overlay": "none"},
        "bbox": [94.5, -11.2, 141.2, 6.3],
        "source": "Konsep laguna dan garis pasir sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan daftar laguna resmi, angka kedalaman maupun luas, dan tidak mengklaim kualitas airnya karena penetapan kawasan dan pengukuran air merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang teluk meneduhkan lihat atlas-teluk-pelabuhan, pelindung mangrove lihat atlas-coastal-mangrove, risiko banjir pesisir lihat atlas-coastal-flood, dan pulau kecil lingkar pantai lihat atlas-pulau-kecil pada atlas ini",
        "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
        "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
        "legend": [
            "Garis pasir: jalur pasir memanjang yang memisahkan laut lepas dari air tenang di belakangnya sehingga tampak sebagai garis panjang di depan laguna (konseptual)",
            "Laguna: air laut yang tertahan di belakang garis pasir sehingga permukaannya jauh lebih tenang daripada laut lepas (konseptual)",
            "Celah muara: mulut sempit tempat air laguna bertukar dengan laut lepas pada saat pasang dan surut (rujukan kualitatif)",
            "Kehidupan di tepi tenang: permukiman, petak tambak, dan barisan mangrove memilih tepi yang terlindung di belakang garis pasir (rujukan silang)",
            "Batasan pembacaan: daftar laguna, kedalaman, luas, dan kualitas air wajib dirujuk data resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)",
        ],
        "orientation": "Utara di atas",
        "projection": "Web mercator (EPSG:3857); garis pasir dan laguna tidak digambar sebagai poligon resmi sehingga entri ini membingkai laguna sebagai lapisan pembacaan pesisir awal, bukan penetapan kawasannya",
        "scientificExplanation": "Laguna adalah laut kecil yang tertahan di belakang garis pasir: ombak yang bekerja di laut lepas menumpuk pasir sejajar pantai sampai membentuk jalur memanjang, sehingga air di belakangnya terlindung dan tenang. Bentuk ini berbeda dari teluk yang lahir karena lekukan daratan sebagaimana dibaca entri atlas-teluk-pelabuhan: teluk adalah laut yang masuk ke daratan, sedangkan laguna adalah laut yang terpisah dari laut lepas oleh karya pasir itu sendiri. Garis pasir jarang tertutup sempurna: mulut sempit atau celah muara membiarkan air bertukar saat pasang naik dan surut turun, sehingga laguna hidup mengikuti irama laut lepas tanpa merasakan gelombangnya langsung. Tepian yang tenang menjadi tempat pilihan kehidupan: permukiman menumpuk di belakang jalur pasir, petak tambak mengikuti irama air yang tenang, barisan mangrove berakar di tepi air payau sebagaimana diuraikan entri atlas-coastal-mangrove, dan bila laguna memeluk pulau kecil, wajah tepiannya menyertai pembacaan lingkar pantai pada entri atlas-pulau-kecil. Genangan saat pasang tinggi bertemu hujan deras juga menyertai tepian semacam ini sebagaimana dibingkai entri atlas-coastal-flood. Pembacaan kualitatif ini berhenti sebelum pengukuran: daftar laguna, kedalaman, luas, dan kualitas air adalah hasil penetapan dan pengukuran resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca laguna dan pertanyaannya, bukan penilaian kualitas airnya.",
        "geographicInterpretation": "Telusuri basemap pada satu pesisir yang berlaguna pilihan, ikuti jalur garis pasir dari satu ujung ke ujung lainnya, cari celah muara tempat air bertukar, bandingkan permukaan air tenang di dalam dengan laut lepas di luar, amati tepian yang dipilih permukiman dan mangrove, lalu rumuskan pertanyaan bagaimana laguna menata kehidupan pesisir di antara laut lepas dan air tenang.",
        "analyticalQuestions": [
            "Mengapa garis pasir mampu memisahkan laut lepas dari air tenang, dan bagaimana bentuknya berbeda dari teluk yang lahir dari lekukan daratan?",
            "Bagaimana celah muara membuat laguna tetap hidup mengikuti pasang surut tanpa merasakan gelombang langsung?",
            "Mengapa daftar laguna, kedalaman, luas, dan kualitas air tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?",
        ],
    }

    waduk = {
        "id": "atlas-waduk-tepi-air",
        "title": "Waduk dan Tepi Air Buatan",
        "subtitle": "Konseptual kualitatif: danau buatan di belakang bendungan beserta tepi airnya yang naik turun dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa daftar waduk resmi, tanpa angka kapasitas dan luas, dan tanpa klaim fungsi pengaturan air",
        "kind": "hybrid-map",
        "mapStyle": {"basemap": "osm", "center": [110.0, -7.0], "zoom": 4.8, "overlay": "none"},
        "bbox": [94.5, -11.2, 141.2, 6.3],
        "source": "Konsep waduk dan tepi air buatan sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan daftar waduk resmi, angka kapasitas maupun luas, dan tidak mengklaim fungsi pengaturan airnya karena penetapan kawasan dan pengaturan bendungan merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang danau alami lihat atlas-danau-cekungan, jaringan sungai nasional lihat atlas-das-major, jaringan irigasi lihat atlas-irigasi-tata-air, kerawanan kekeringan lihat atlas-drought-agriculture, dan air tanah lihat atlas-groundwater-aquifer pada atlas ini",
        "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
        "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
        "legend": [
            "Danau buatan: air yang tertahan di belakang bendungan sehingga lembah berubah menjadi wajah danau (konseptual)",
            "Tepi air yang naik turun: garis tepian berpindah mengikuti musim sehingga tanah yang muncul dan tenggelam bergantian (konseptual)",
            "Jalan dan permukiman tepi: jalan yang mengikuti lengkung tepi dan permukiman yang menumpuk pada garis tepian yang aman (rujukan kualitatif)",
            "Pintu air dan saluran keluar: air waduk yang dibawa melalui pintu menuju saluran irigasi dan kebun sebagaimana jaringan air dibaca entri irigasi (rujukan silang)",
            "Batasan pembacaan: daftar waduk, kapasitas, luas, dan fungsi pengaturan air wajib dirujuk data resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)",
        ],
        "orientation": "Utara di atas",
        "projection": "Web mercator (EPSG:3857); tepi air waduk tidak digambar sebagai poligon resmi sehingga entri ini membingkai waduk sebagai lapisan pembacaan lanskap air awal, bukan penetapan kawasannya",
        "scientificExplanation": "Waduk adalah danau buatan yang lahir ketika bendungan menahan aliran sungai: lembah yang tadinya jalan air yang mengalir sebagaimana jaringan sungai nasional diuraikan entri atlas-das-major berubah menjadi wajah danau yang tenang, dan berbeda dari danau alami yang terbentuk karena cekungan tanahnya sebagaimana dibaca entri atlas-danau-cekungan. Tepi air waduk hidup dua musim: ketika air penuh tepian menjelma sempit dan ketika air surut tanah yang muncul terbuka lebar, sehingga garis tepian pada basemap adalah wajah pada saat pengambilan gambar, bukan batas tetap. Di tepian yang aman, jalan mengikuti lengkung air dan permukiman menumpuk, sementara pintu air membawa air waduk keluar ke saluran menuju sawah dan kebun sebagaimana jaringan irigasi diuraikan entri atlas-irigasi-tata-air; air yang tertahan menjadi sandaran ketika kemarau panjang mengancam pertanian sebagaimana dibingkai entri atlas-drought-agriculture, dan air yang meresap ke tanah menyertai pembacaan air tanah pada entri atlas-groundwater-aquifer. Pembacaan kualitatif ini berhenti sebelum data: daftar waduk, kapasitas, luas, dan fungsi pengaturan air adalah hasil penetapan dan pencatatan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca waduk dan pertanyaannya, bukan penilaian pengelolaannya.",
        "geographicInterpretation": "Telusuri basemap pada satu waduk pilihan, ikuti lengkung tepi air dan cari jalan yang mengikutinya, bandingkan tepian yang menumpuk permukiman dengan tepian yang terbuka, cari pintu air dan saluran yang membawa air keluar dari bendungan, lalu rumuskan pertanyaan bagaimana tepi air yang naik turun menata kehidupan di sekitarnya.",
        "analyticalQuestions": [
            "Mengapa bendungan mengubah lembah sungai menjadi wajah danau, dan bagaimana perbedaannya dari danau alami cekungan?",
            "Bagaimana tepi air yang naik turun mengikuti musim mengubah jalan, permukiman, dan saluran air di sekitarnya?",
            "Mengapa daftar waduk, kapasitas, luas, dan fungsi pengaturan air tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?",
        ],
    }

    refs_laguna = ["atlas-teluk-pelabuhan", "atlas-coastal-mangrove", "atlas-coastal-flood", "atlas-pulau-kecil"]
    refs_waduk = ["atlas-danau-cekungan", "atlas-das-major", "atlas-irigasi-tata-air", "atlas-drought-agriculture", "atlas-groundwater-aquifer"]

    for ent, refs in ((laguna, refs_laguna), (waduk, refs_waduk)):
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

    assert laguna["id"] not in atlas_ids
    assert waduk["id"] not in atlas_ids
    assert laguna["title"] not in existing_titles and waduk["title"] not in existing_titles

    arr.append(laguna)
    arr.append(waduk)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    after = json.load(open(PATH, encoding="utf-8"))["atlas"]
    assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    assert len(after) == old_total + 2
    ids = [a["id"] for a in after]
    assert len(set(ids)) == len(ids), "id tidak unik"
    print("OK: atlas %d -> %d (+atlas-laguna-garis-pasir, +atlas-waduk-tepi-air)" % (old_total, len(after)))
    print("    center:", laguna["mapStyle"]["center"], "dan", waduk["mapStyle"]["center"], "| zoom 4.8 | basemap osm")

if __name__ == "__main__":
    main()
