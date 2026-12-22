#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-128: tambah 2 entri atlas kualitatif tema bebas lanskap Indonesia.
atlas-gumuk-pasir (Gumuk Pasir dan Pantai Berangin) dan atlas-danau-kawah
(Danau Kawah Gunung Api). Konseptual, tanpa angka, tanpa daftar resmi.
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
    for kw in ("Gumuk Pasir", "Danau Kawah"):
        assert not any(kw.lower() in t.lower() for t in existing_titles), f"tema sudah ada: {kw}"

    gumuk = {
        "id": "atlas-gumuk-pasir",
        "title": "Gumuk Pasir dan Pantai Berangin",
        "subtitle": "Konseptual kualitatif: bukit dan jalur pasir yang dibangun angin di belakang pantai dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa daftar gumuk pasir resmi, tanpa angka tinggi dan luas, dan tanpa klaim laju berpindah",
        "kind": "hybrid-map",
        "mapStyle": {"basemap": "osm", "center": [110.3, -8.1], "zoom": 4.8, "overlay": "none"},
        "bbox": [94.5, -11.2, 141.2, 6.3],
        "source": "Konsep gumuk pasir dan pantai berangin sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan daftar gumuk pasir resmi, angka tinggi maupun luas, dan tidak mengklaim laju berpindahnya karena pemetaan bentang alam dan pengukurannya merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang musim angin lihat atlas-angin-pelayaran, pola hujan monsun lihat atlas-monsoon-rain, risiko banjir pesisir lihat atlas-coastal-flood, dan lawan wajah pesisir berbatu lihat atlas-pesisir-berbatu pada atlas ini",
        "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
        "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
        "legend": [
            "Gumuk pasir: pasir kering yang diangkut angin dari pantai dan menumpuk menjadi bukit serta jalur memanjang di belakang pantai (konseptual)",
            "Puncak dan lereng: sisi menghadap laut menerima pasir dari pantai sementara sisi belakang lebih landai (konseptual)",
            "Tanaman penahan: pepohonan dan rumput pantai yang akarnya memegang pasir sehingga bukit berhenti berpindah (rujukan kualitatif)",
            "Jalan dan permukiman di balik gumuk: kehidupan yang menumpuk pada tanah rendah yang terlindung di belakang dinding pasir (rujukan kualitatif)",
            "Batasan pembacaan: daftar gumuk pasir, tinggi, luas, dan laju berpindah wajib dirujuk data resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)",
        ],
        "orientation": "Utara di atas",
        "projection": "Web mercator (EPSG:3857); gumuk pasir tidak digambar sebagai poligon resmi sehingga entri ini membingkai gumuk pasir sebagai lapisan pembacaan pesisir awal, bukan penetapan kawasannya",
        "scientificExplanation": "Gumuk pasir adalah dinding pasir yang dibangun angin: angin pantai mengangkat pasir kering dari pesisir dan menjatuhkannya di belakang pantai sampai membentuk bukit serta jalur memanjang, dan musim angin sebagaimana diuraikan entri atlas-angin-pelayaran mengubah arah tiupan sehingga wajahnya berubah musim demi musim. Hujan sebagaimana pola pada entri atlas-monsoon-rain membuat tanaman pantai tumbuh dan akarnya memegang pasir, sehingga bukit yang berhijab tanaman berhenti berpindah sementara bukit yang telanjang terus berjalan perlahan menelap jalan dan ladang. Di belakang dinding pasir, tanah rendah terlindung dari semburan laut, dan genangan saat pasang tinggi bertemu hujan deras menyertai tepian semacam ini sebagaimana dibingkai entri atlas-coastal-flood. Wajah pesisir ini adalah lawan dari pesisir berbatu yang menahan gelombang dengan tebing sebagaimana dibaca entri atlas-pesisir-berbatu: pesisir batu berdiri menolak gelombang, pesisir pasir menyerah perlahan dan berpindah mengikuti angin. Pembacaan kualitatif ini berhenti sebelum pengukuran: daftar gumuk pasir, tinggi, luas, dan laju berpindah adalah hasil pemetaan dan pengukuran resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca gumuk pasir dan pertanyaannya, bukan penetapan bentang alamnya.",
        "geographicInterpretation": "Telusuri basemap pada satu pesisir berpasir pilihan, ikuti punggungan gumuk dari satu ujung ke ujung lainnya, bandingkan sisi menghadap laut dengan sisi belakang yang lebih landai, cari tanaman dan permukiman yang menahan pasir, lalu rumuskan pertanyaan bagaimana dinding pasir menata kehidupan di antara pantai dan tanah rendah di belakangnya.",
        "analyticalQuestions": [
            "Mengapa angin mampu membangun bukit pasir di belakang pantai, dan bagaimana musim angin mengubah wajahnya?",
            "Bagaimana tanaman penahan mengubah perilaku gumuk pasir, dan apa yang terjadi pada jalan serta permukiman di belakangnya?",
            "Mengapa daftar gumuk pasir, tinggi, luas, dan laju berpindah tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?",
        ],
    }

    kawah = {
        "id": "atlas-danau-kawah",
        "title": "Danau Kawah Gunung Api",
        "subtitle": "Konseptual kualitatif: air yang tertahan di cekungan puncak gunung api beserta lingkar bibir kawahnya dibaca di atas basemap OpenStreetMap sebagai lapisan pemikiran awal, tanpa daftar danau kawah resmi, tanpa angka kedalaman, luas, dan suhu air, dan tanpa klaim status gunung",
        "kind": "hybrid-map",
        "mapStyle": {"basemap": "osm", "center": [107.5, -7.3], "zoom": 4.8, "overlay": "none"},
        "bbox": [94.5, -11.2, 141.2, 6.3],
        "source": "Konsep danau kawah gunung api sebagai peta kualitatif di atas basemap OpenStreetMap (openstreetmap.org) dengan ketentuan atribusi dan ODbL; entri ini tidak mencantumkan daftar danau kawah resmi, angka kedalaman, luas, maupun suhu air, dan tidak mengklaim status gunungnya karena pemantauan dan penetapan status merupakan proses resmi lembaga berwenang yang wajib dirujuk pada dokumennya; rujukan silang morfologi gunung api lihat atlas-volcano-morphology, panas bumi pada busur vulkanik lihat atlas-geothermal, danau alami cekungan lihat atlas-danau-cekungan, dan pembacaan tanah karst lihat atlas-karst pada atlas ini",
        "sourceDate": "Konsep kualitatif; basemap OpenStreetMap terus diperbarui oleh komunitas per tanggal akses",
        "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
        "legend": [
            "Danau kawah: air hujan yang tertahan di cekungan puncak gunung api sehingga tampak lingkaran air di tempat tertinggi (konseptual)",
            "Lingkar bibir kawah: cincin tertinggi yang mengelilingi air dan membatasi puncak dari lereng luar (konseptual)",
            "Jalan pendakian dan tepian: jalan yang menanjak mengikuti lereng serta permukiman dan ladang yang menumpuk di tepian luar yang aman (rujukan kualitatif)",
            "Lereng dan saluran air hujan: air yang jatuh di puncak sebagian tertahan di kawah dan sebagian mengalir turun memotong lereng (rujukan kualitatif)",
            "Batasan pembacaan: daftar danau kawah, kedalaman, luas, suhu air, dan status gunung wajib dirujuk data resmi lembaga berwenang dan basemap umum tidak memuatnya (batasan metode)",
        ],
        "orientation": "Utara di atas",
        "projection": "Web mercator (EPSG:3857); danau kawah tidak digambar sebagai poligon resmi sehingga entri ini membingkai danau kawah sebagai lapisan pembacaan lanskap vulkanik awal, bukan penetapan kawasannya",
        "scientificExplanation": "Danau kawah adalah air yang tertahan di cekungan puncak gunung api: bibir kawah berbentuk cincin mengelilingi mulut gunung sebagaimana morfologinya dibaca entri atlas-volcano-morphology, dan hujan yang jatuh di puncak menggenang di dalamnya menjadi lingkaran air di tempat tertinggi. Letaknya membedakan cara air bekerja di sini dari danau besar yang duduk rendah di cekungan tanah sebagaimana dibaca entri atlas-danau-cekungan: danau kawah tidak menerima jaringan sungai besar, airnya berasal dari hujan langsung dan mata air tepian, dan air yang lebih banyak jatuh di lereng mengalir turun memotong lereng membentuk saluran kecil. Kehidupan memilih tepi yang aman: jalan pendakian menanjak mengikuti lereng dan permukiman menumpuk di tepian luar bibir, sementara panas di dalam tubuh busur vulkanik menyertai bagian bawah gunung sebagaimana dibingkai entri atlas-geothermal dan tidak terbaca dari permukaan basemap. Cara air bekerja di sini juga berlawanan dengan tanah karst yang membuang airnya ke saluran bawah tanah sebagaimana dibaca entri atlas-karst: cekungan kawah menahan air di atas, tanah karst menelan air ke bawah. Pembacaan kualitatif ini berhenti sebelum pengukuran: daftar danau kawah, kedalaman, luas, suhu air, dan status gunung adalah hasil pemantauan resmi lembaga berwenang yang wajib dirujuk pada dokumennya, sehingga entri ini menyiapkan cara membaca danau kawah dan pertanyaannya, bukan penilaian status gunungnya.",
        "geographicInterpretation": "Telusuri basemap pada satu gunung api pilihan, ikuti lingkar bibir kawah di puncaknya, bandingkan letak air di atas dengan letak permukiman dan ladang di tepian luar, cari jalan pendakian yang menanjak mengikuti lereng, lalu rumuskan pertanyaan bagaimana lingkar puncak menata kehidupan di antara air kawah dan lereng di sekelilingnya.",
        "analyticalQuestions": [
            "Mengapa air hujan dapat tertahan di puncak gunung api, dan bagaimana bibir kawah membatasi air dari lereng luar?",
            "Bagaimana danau kawah berbeda dari danau alami cekungan dalam letak, sumber air, dan cara air bekerja di sekitarnya?",
            "Mengapa daftar danau kawah, kedalaman, luas, suhu air, dan status gunung tidak boleh digambar bebas, dan sumber resmi apa yang wajib dirujuk?",
        ],
    }

    refs_gumuk = ["atlas-angin-pelayaran", "atlas-monsoon-rain", "atlas-coastal-flood", "atlas-pesisir-berbatu"]
    refs_kawah = ["atlas-volcano-morphology", "atlas-geothermal", "atlas-danau-cekungan", "atlas-karst"]

    for ent, refs in ((gumuk, refs_gumuk), (kawah, refs_kawah)):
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

    assert gumuk["id"] not in atlas_ids
    assert kawah["id"] not in atlas_ids
    assert gumuk["title"] not in existing_titles and kawah["title"] not in existing_titles

    arr.append(gumuk)
    arr.append(kawah)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    after = json.load(open(PATH, encoding="utf-8"))["atlas"]
    assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    assert len(after) == old_total + 2
    ids = [a["id"] for a in after]
    assert len(set(ids)) == len(ids), "id tidak unik"
    print("OK: atlas %d -> %d (+atlas-gumuk-pasir, +atlas-danau-kawah)" % (old_total, len(after)))
    print("    center:", gumuk["mapStyle"]["center"], "dan", kawah["mapStyle"]["center"], "| zoom 4.8 | basemap osm")

if __name__ == "__main__":
    main()
