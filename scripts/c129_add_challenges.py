#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-129: tambah 2 tantangan kualitatif baru pendamping atlas C-128.
Tantangan 35 chal-gumuk-pasir-angin (pembacaan gumuk pasir dan tanaman penahan,
datasets osm + sentinel2 kualitatif antar musim) dan Tantangan 36 chal-danau-kawah-bibir
(pembacaan lingkar bibir kawah dan lereng, datasets osm). Problem memuat token
rujukan id atlas secara eksplisit sesuai konvensi; dataset token tervalidasi
ada di datasets.json.
Schema: salin persis key order entri terakhir challenges.json (append-only)."""
import json, re

PATH = "content/curated/challenges.json"
DATASETS_PATH = "content/curated/datasets.json"
ATLAS_PATH = "content/curated/atlas.json"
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
    atlas_ids = {a["id"] for a in json.load(open(ATLAS_PATH, encoding="utf-8"))["atlas"]}
    dataset_ids = {d["id"] for d in json.load(open(DATASETS_PATH, encoding="utf-8"))["datasets"]}
    arr = data["challenges"]
    model = arr[-1]
    model_keys = list(model.keys())
    before_dump = json.dumps(arr, ensure_ascii=False)
    old_total = len(arr)
    existing_titles = [c["title"] for c in arr]
    existing_ids = {c["id"] for c in arr}

    assert "atlas-gumuk-pasir" in atlas_ids, "atlas C-128 hilang"
    assert "atlas-danau-kawah" in atlas_ids, "atlas C-128 hilang"
    assert "osm" in dataset_ids and "sentinel2" in dataset_ids

    chal1 = {
        "id": "chal-gumuk-pasir-angin",
        "title": "Tantangan 35: Membaca Gumuk Pasir yang Dibangun Angin",
        "context": "Basemap OpenStreetMap pada satu pesisir berpasir dengan punggungan gumuk memanjang di belakang pantai, tanaman penahan di atasnya, serta jalan dan permukiman pada tanah rendah di balik dinding pasir; citra Sentinel sebagai pembanding kualitatif penutup tanaman antar musim.",
        "problem": "Gumuk pasir adalah dinding pasir yang dibangun angin: angin pantai mengangkat pasir kering dari pesisir dan menumpuknya di belakang pantai menjadi bukit serta jalur memanjang sebagaimana dibingkai entri atlas gumuk pasir dan pantai berangin (atlas-gumuk-pasir) pada atlas ini. Tantangan ini meminta Anda membaca satu pesisir bergumuk secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): ikuti punggungan gumuk dari satu ujung ke ujung lainnya, bandingkan sisi menghadap laut dengan sisi belakang yang lebih landai, tandai tanaman penahan yang akarnya memegang pasir, lalu tandai jalan dan permukiman yang menumpuk pada tanah rendah di belakang dinding pasir. Bacalah irama tiupannya musim demi musim sebagaimana diuraikan entri atlas musim angin dan pelayaran tradisional Nusantara (atlas-angin-pelayaran), dan hubungkan peran hujan yang membuat tanaman pantai tumbuh sebagaimana pola hujan dibaca entri atlas pola hujan monsun Indonesia (atlas-monsoon-rain). Bandingkan kualitatif penutup tanaman pada gumuk antar musim pada citra Sentinel dengan catatan tanggal tanpa mengukur tinggi, luas, maupun laju berpindah, dan hipotesiskan perlindungan tanah rendah di belakang gumuk beserta genangan saat pasang tinggi bertemu hujan deras sebagaimana dibingkai entri atlas banjir pesisir utara Jawa rob dan penurunan muka tanah (atlas-coastal-flood). Daftar gumuk pasir, tinggi, luas, dan laju berpindah adalah hasil pemetaan dan pengukuran resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan lanskap gumuk pasir, bukan penetapan bentang alam resminya.",
        "objectives": [
            "Mengikuti punggungan gumuk pasir dari satu ujung ke ujung lainnya pada basemap",
            "Membandingkan sisi menghadap laut dengan sisi belakang yang lebih landai secara kualitatif",
            "Menandai tanaman penahan serta jalan dan permukiman di tanah rendah di belakang gumuk",
            "Membandingkan kualitatif penutup tanaman pada gumuk antar musim pada citra Sentinel dengan catatan tanggal",
            "Menyusun peta pembacaan gumuk pasir dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari pemetaan dan pengukuran resmi",
        ],
        "datasets": ["osm", "sentinel2"],
        "software": ["QGIS"],
        "methodologySuggestions": [
            "Pilih satu pesisir bergumuk pada basemap dan tetapkan batas pembacaan punggungannya secara gamblang",
            "Ikuti punggungan gumuk dan tandai perubahan lebar serta bentuknya dari ujung ke ujung",
            "Tandai sisi menghadap laut dan sisi belakang dengan label kualitatif tanpa klaim pengukuran",
            "Tandai tanaman penahan, jalan, dan permukiman di belakang gumuk beserta alasan tempatnya dipilih",
            "Pilih dua tanggal citra Sentinel pada musim yang berbeda lalu bandingkan penutup tanaman pada gumuk dengan catatan tanggalnya tanpa pengukuran",
            "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL dan Sentinel, serta paragraf keterbatasan yang menegaskan karya Anda bukan pemetaan resmi gumuk pasir",
        ],
        "rules": [
            "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas gumuk pasir dan pantai berangin, bukan penetapan bentang alam resmi, bukan data tinggi, luas, dan laju berpindah, dan bukan penilaian pengelolaan pesisir yang sah",
            "Dilarang mengklaim daftar gumuk pasir, tinggi, luas, atau laju berpindah mana pun tanpa sitasi pemetaan dan pengukuran resmi yang dikutip apa adanya",
            "Perbandingan citra Sentinel wajib kualitatif dengan catatan tanggal dan dilarang menjelma pengukuran tinggi, luas, atau jumlah permukiman",
            "Karya orisinal, bukan salinan tutorial lain",
            "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan",
        ],
        "deadline": None,
        "criteria": [
            "Ketepatan pembacaan punggungan gumuk, sisi laut, dan sisi belakang",
            "Kekuatan pembacaan tanaman penahan serta jalan dan permukiman di balik dinding pasir",
            "Kejujuran perbandingan antar musim dan pemisahan pembacaan dari pemetaan serta pengukuran resmi",
            "Mutu kartografis dan kelengkapan atribusi",
        ],
        "featuredSubmissions": [],
    }

    chal2 = {
        "id": "chal-danau-kawah-bibir",
        "title": "Tantangan 36: Mengikuti Lingkar Bibir Danau Kawah",
        "context": "Basemap OpenStreetMap pada satu gunung api pilihan dengan lingkaran air di puncak, lingkar bibir kawah yang mengelilinginya, jalan pendakian yang menanjak mengikuti lereng, serta permukiman dan ladang pada tepian luar yang aman.",
        "problem": "Danau kawah adalah air yang tertahan di cekungan puncak gunung api: bibir kawah berbentuk cincin mengelilingi mulut gunung dan hujan yang jatuh di puncak menggenang menjadi lingkaran air di tempat tertinggi sebagaimana dibingkai entri atlas danau kawah gunung api (atlas-danau-kawah) pada atlas ini. Tantangan ini meminta Anda membaca satu gunung api secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): ikuti lingkar bibir kawah di puncaknya, tandai jalan pendakian yang menanjak mengikuti lereng, pisahkan tepian luar yang menumpuk permukiman dan ladang dari lereng yang terbuka, lalu tandai saluran kecil tempat air hujan mengalir turun memotong lereng. Pasangkan letak air di puncak ini dengan danau besar yang duduk rendah di cekungan tanah sebagaimana dibaca entri atlas danau besar dan cekungan air Indonesia (atlas-danau-cekungan) supaya perbedaan letak dan sumber airnya tampak gamblang, dan bacalah bentuk puncak serta lerengnya sebagaimana morfologi risiko diuraikan entri atlas gunung berapi aktif Indonesia dan morfologi risiko (atlas-volcano-morphology). Bandingkan pula cara air bekerja di cekungan kawah yang menahan air di atas dengan tanah karst yang menelan air ke saluran bawah tanah sebagaimana dibaca entri atlas kawasan karst gunung sewu (atlas-karst). Daftar danau kawah, kedalaman, luas, suhu air, dan status gunung adalah hasil pemantauan resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan lanskap puncak, bukan penilaian status gunungnya.",
        "objectives": [
            "Mengikuti lingkar bibir kawah di puncak gunung pada basemap",
            "Menandai jalan pendakian yang menanjak mengikuti lereng",
            "Memisahkan tepian luar yang menumpuk permukiman dan ladang dari lereng yang terbuka secara kualitatif",
            "Menandai saluran kecil tempat air hujan mengalir turun memotong lereng",
            "Menyusun peta pembacaan puncak dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari pemantauan dan penetapan resmi",
        ],
        "datasets": ["osm"],
        "software": ["QGIS"],
        "methodologySuggestions": [
            "Pilih satu gunung api pada basemap dan tetapkan batas pembacaan lingkar puncaknya secara gamblang",
            "Ikuti lingkar bibir kawah dan tandai posisi air di dalamnya tanpa klaim kedalaman",
            "Tandai jalan pendakian beserta permukiman dan ladang di tepian luar yang aman beserta alasan tempatnya dipilih",
            "Tandai saluran kecil air hujan di lereng dengan label kualitatif tanpa klaim debit",
            "Pasangkan pembacaan Anda dengan perbandingan letak danau kawah terhadap danau cekungan dan cara air karst bekerja sebagai dua pembanding kualitatif",
            "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL, serta paragraf keterbatasan yang menegaskan karya Anda bukan pemantauan resmi gunung api",
        ],
        "rules": [
            "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas lingkar puncak gunung api dan danau kawahnya, bukan penetapan kawasan resmi, bukan data kedalaman, luas, dan suhu air, dan bukan penilaian status gunung yang sah",
            "Dilarang mengklaim daftar danau kawah, kedalaman, luas, suhu air, atau status gunung mana pun tanpa sitasi pemantauan resmi yang dikutip apa adanya",
            "Pembacaan morfologi wajib berhenti pada bentuk yang terbaca dari basemap dan dilarang menebak kondisi di dalam gunung",
            "Karya orisinal, bukan salinan tutorial lain",
            "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan",
        ],
        "deadline": None,
        "criteria": [
            "Ketepatan pembacaan lingkar bibir kawah, jalan pendakian, dan tepian luar",
            "Kekuatan pemasangan danau kawah dengan danau cekungan dan tanah karst sebagai pembanding kualitatif",
            "Kejujuran keterbatasan metodologis dan pemisahan pembacaan dari pemantauan serta penetapan resmi",
            "Mutu kartografis dan kelengkapan atribusi",
        ],
        "featuredSubmissions": [],
    }

    refs1 = ["atlas-gumuk-pasir", "atlas-angin-pelayaran", "atlas-monsoon-rain", "atlas-coastal-flood"]
    refs2 = ["atlas-danau-kawah", "atlas-danau-cekungan", "atlas-volcano-morphology", "atlas-karst"]

    for ent, refs in ((chal1, refs1), (chal2, refs2)):
        assert list(ent.keys()) == model_keys, f"key order {ent['id']} beda dari model"
        assert len(ent["objectives"]) == 5
        assert len(ent["methodologySuggestions"]) == 6
        assert len(ent["rules"]) == 5
        assert len(ent["criteria"]) == 4
        assert ent["deadline"] is None
        assert ent["featuredSubmissions"] == []
        assert ent["software"] == ["QGIS"]
        for ds in ent["datasets"]:
            assert ds in dataset_ids, f"dataset token tak dikenal: {ds}"
        for r in refs:
            assert f"({r})" in ent["problem"], f"({r}) tidak muncul di problem {ent['id']}"
            assert r in atlas_ids, f"rujukan tak dikenal: {r}"
        for tok in set(re.findall(r"atlas-[a-z-]+", ent["problem"])):
            assert tok in atlas_ids, f"rujukan tak dikenal: {tok}"
        walk_no_dash(ent, ent["id"])

    assert chal1["id"] not in existing_ids and chal2["id"] not in existing_ids
    assert "Tantangan 35" not in " ".join(existing_titles)
    assert "Tantangan 36" not in " ".join(existing_titles)
    assert chal1["title"].startswith("Tantangan 35:") and chal2["title"].startswith("Tantangan 36:")

    arr.append(chal1)
    arr.append(chal2)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    after = json.load(open(PATH, encoding="utf-8"))["challenges"]
    assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "entri lama berubah"
    assert len(after) == old_total + 2
    ids = [c["id"] for c in after]
    assert len(set(ids)) == len(ids), "id tidak unik"
    print("OK: challenges %d -> %d (+chal-gumuk-pasir-angin Tantangan 35, +chal-danau-kawah-bibir Tantangan 36)" % (old_total, len(after)))
    print("    datasets:", chal1["datasets"], "dan", chal2["datasets"])

if __name__ == "__main__":
    main()
