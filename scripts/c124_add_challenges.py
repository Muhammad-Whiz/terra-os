#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-124: tambah 2 tantangan kualitatif baru pendamping atlas C-123.
Tantangan 33 chal-laguna-garis (pembacaan laguna dan garis pasir, datasets osm)
dan Tantangan 34 chal-waduk-tepi (pembacaan waduk dan tepi air yang naik turun,
datasets osm + sentinel2 kualitatif antar musim). Problem memuat token rujukan id
atlas secara eksplisit sesuai konvensi; dataset token tervalidasi ada di datasets.json.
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

    assert "atlas-laguna-garis-pasir" in atlas_ids, "atlas C-123 hilang"
    assert "atlas-waduk-tepi-air" in atlas_ids, "atlas C-123 hilang"
    assert "osm" in dataset_ids and "sentinel2" in dataset_ids

    chal1 = {
        "id": "chal-laguna-garis",
        "title": "Tantangan 33: Memisahkan Laguna dari Garis Pasirnya",
        "context": "Basemap OpenStreetMap pada satu pesisir yang berlaguna dengan jalur garis pasir memanjang di depannya, celah muara yang menghubungkan air laguna dengan laut lepas, serta tepi tenang yang dipilih permukiman dan barisan mangrove.",
        "problem": "Laguna adalah laut kecil yang tertahan di belakang garis pasir: ombak yang menumpuk pasir sejajar pantai memisahkan air tenang dari laut lepas sebagaimana dibingkai entri atlas laguna dan garis pasir (atlas-laguna-garis-pasir) pada atlas ini. Tantangan ini meminta Anda membaca satu laguna secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): ikuti jalur garis pasir dari satu ujung ke ujung lainnya, tandai permukaan air tenang di dalam dan laut lepas di luar sebagai dua wajah yang berbeda, cari celah muara tempat air laguna bertukar dengan laut lepas pada saat pasang dan surut, lalu tandai tepi tenang yang dipilih permukiman, petak tambak, dan barisan mangrove sebagaimana diuraikan entri atlas mangrove pesisir (atlas-coastal-mangrove). Bandingkan bentuk laguna ini dengan teluk yang lahir dari lekukan daratan sebagaimana dibaca entri atlas teluk meneduhkan dan pelabuhan kecil pesisir (atlas-teluk-pelabuhan) supaya pemisahan keduanya tampak gamblang. Genangan saat pasang tinggi bertemu hujan deras wajib dihipotesiskan hati hati sebagaimana dibingkai entri atlas banjir pesisir utara Jawa rob dan penurunan muka tanah (atlas-coastal-flood). Daftar laguna, kedalaman, luas, dan kualitas air adalah hasil penetapan dan pengukuran resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan lanskap laguna, bukan penetapan kawasan maupun penilaian kualitas airnya.",
        "objectives": [
            "Mengikuti jalur garis pasir dari satu ujung ke ujung lainnya pada basemap",
            "Memisahkan permukaan air tenang di dalam laguna dari laut lepas di luarnya beserta alasannya",
            "Menandai celah muara sebagai tempat air laguna bertukar dengan laut lepas",
            "Menandai tepi tenang yang dipilih permukiman, petak tambak, dan barisan mangrove secara kualitatif",
            "Menyusun peta laguna dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari penetapan dan pengukuran resmi",
        ],
        "datasets": ["osm"],
        "software": ["QGIS"],
        "methodologySuggestions": [
            "Pilih satu pesisir berlaguna pada basemap dan tetapkan batas pembacaan garis pasirnya secara gamblang",
            "Ikuti jalur pasir dan tandai perubahan lebar serta bentuknya dari ujung ke ujung",
            "Tandai celah muara dan jelaskan irama bertukarnya air pada saat pasang dan surut",
            "Pisahkan wajah air tenang dari laut lepas dengan label kualitatif tanpa klaim pengukuran",
            "Tandai permukiman, petak tambak, dan barisan mangrove di tepi tenang beserta alasannya dipilih",
            "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL, serta paragraf keterbatasan yang menegaskan karya Anda bukan penetapan kawasan resmi",
        ],
        "rules": [
            "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas laguna dan garis pasir, bukan penetapan kawasan resmi, bukan pengukuran kedalaman dan luas, dan bukan penilaian kualitas air yang sah",
            "Dilarang mengklaim daftar laguna, kedalaman, luas, atau kualitas air mana pun tanpa sitasi penetapan dan pengukuran resmi yang dikutip apa adanya",
            "Bagian garis pasir yang samar pada basemap wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan sebagai batas resmi",
            "Karya orisinal, bukan salinan tutorial lain",
            "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan",
        ],
        "deadline": None,
        "criteria": [
            "Ketepatan pembacaan jalur garis pasir dan pemisahan air tenang dari laut lepas",
            "Kekuatan pembacaan celah muara dan tepi tenang yang dipilih kehidupan",
            "Kejujuran hipotesis genangan dan pemisahan pembacaan dari penetapan serta pengukuran resmi",
            "Mutu kartografis dan kelengkapan atribusi",
        ],
        "featuredSubmissions": [],
    }

    chal2 = {
        "id": "chal-waduk-tepi",
        "title": "Tantangan 34: Membaca Tepi Air Waduk yang Naik Turun",
        "context": "Basemap OpenStreetMap pada satu waduk pilihan dengan lengkung tepi air, jalan yang mengikuti tepian, permukiman di tepi yang aman, pintu air dan saluran keluar menuju sawah; citra Sentinel sebagai pembanding kualitatif antar musim ketika air penuh dan air surut.",
        "problem": "Waduk adalah danau buatan yang lahir ketika bendungan menahan aliran sungai sehingga lembah berubah menjadi wajah danau sebagaimana dibingkai entri atlas waduk dan tepi air buatan (atlas-waduk-tepi-air) pada atlas ini, berbeda dari danau alami yang terbentuk karena cekungan tanahnya sebagaimana dibaca entri atlas danau cekungan nusantara (atlas-danau-cekungan). Tantangan ini meminta Anda membaca satu waduk secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): ikuti lengkung tepi air dan tandai jalan yang mengikutinya, pisahkan tepian yang menumpuk permukiman dari tepian yang terbuka, cari pintu air dan saluran yang membawa air keluar menuju sawah dan kebun sebagaimana jaringan irigasi diuraikan entri atlas irigasi dan tata air (atlas-irigasi-tata-air), lalu hipotesiskan sandaran airnya bagi pertanian ketika kemarau panjang sebagaimana dibingkai entri atlas kerawanan kekeringan dan pertanian Indonesia (atlas-drought-agriculture). Bandingkan kualitatif wajah tepi air antar musim pada citra Sentinel: bedakan tepian yang menjelma sempit saat air penuh dan tanah yang muncul terbuka saat air surut tanpa mengukur luas maupun kapasitas. Daftar waduk, kapasitas, luas, dan fungsi pengaturan air adalah hasil penetapan dan pencatatan resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan lanskap waduk, bukan penilaian pengelolaannya.",
        "objectives": [
            "Mengikuti lengkung tepi air waduk dan menandai jalan yang mengikutinya pada basemap",
            "Memisahkan tepian yang menumpuk permukiman dari tepian yang terbuka secara kualitatif",
            "Menandai pintu air dan saluran keluar menuju sawah dan kebun sebagai jalan air waduk",
            "Membandingkan kualitatif wajah tepi air antar musim pada citra Sentinel tanpa pengukuran luas atau kapasitas",
            "Menyusun peta pembacaan waduk dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari penetapan dan pencatatan resmi",
        ],
        "datasets": ["osm", "sentinel2"],
        "software": ["QGIS"],
        "methodologySuggestions": [
            "Pilih satu waduk pada basemap dan tetapkan batas pembacaan tepi airnya secara gamblang",
            "Ikuti lengkung tepi dan tandai jalan serta permukiman yang menumpuk di tepian yang aman",
            "Tandai pintu air dan saluran keluar dengan label kualitatif tanpa klaim fungsi pengaturan",
            "Pilih dua tanggal citra Sentinel pada musim yang berbeda lalu bandingkan sempitnya tepian saat air penuh dan luasnya tanah yang muncul saat air surut dengan catatan tanggalnya",
            "Rumuskan hipotesis sandaran air waduk bagi pertanian pada musim kemarau tanpa klaim kapasitas",
            "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL dan Sentinel, serta paragraf keterbatasan yang menegaskan karya Anda bukan pencatatan resmi waduk",
        ],
        "rules": [
            "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas waduk dan tepi airnya, bukan penetapan kawasan resmi, bukan data kapasitas dan luas, dan bukan penilaian pengelolaan bendungan yang sah",
            "Dilarang mengklaim daftar waduk, kapasitas, luas, atau fungsi pengaturan air mana pun tanpa sitasi penetapan dan pencatatan resmi yang dikutip apa adanya",
            "Perbandingan citra Sentinel wajib kualitatif dengan catatan tanggal dan dilarang menjelma pengukuran luas, kapasitas, atau jumlah permukiman",
            "Karya orisinal, bukan salinan tutorial lain",
            "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan",
        ],
        "deadline": None,
        "criteria": [
            "Ketepatan pembacaan lengkung tepi air, jalan tepi, dan pintu air saluran keluar",
            "Kekuatan perbandingan kualitatif tepi air antar musim pada citra Sentinel dengan catatan tanggal",
            "Kejujuran keterbatasan metodologis dan pemisahan pembacaan dari penetapan serta pencatatan resmi",
            "Mutu kartografis dan kelengkapan atribusi",
        ],
        "featuredSubmissions": [],
    }

    refs1 = ["atlas-laguna-garis-pasir", "atlas-coastal-mangrove", "atlas-teluk-pelabuhan", "atlas-coastal-flood"]
    refs2 = ["atlas-waduk-tepi-air", "atlas-danau-cekungan", "atlas-irigasi-tata-air", "atlas-drought-agriculture"]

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
    assert "Tantangan 33" not in " ".join(existing_titles)
    assert "Tantangan 34" not in " ".join(existing_titles)
    assert chal1["title"].startswith("Tantangan 33:") and chal2["title"].startswith("Tantangan 34:")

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
    print("OK: challenges %d -> %d (+chal-laguna-garis Tantangan 33, +chal-waduk-tepi Tantangan 34)" % (old_total, len(after)))
    print("    datasets:", chal1["datasets"], "dan", chal2["datasets"])

if __name__ == "__main__":
    main()
