#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-119: tambah 2 tantangan kualitatif baru pendamping atlas C-118.
Tantangan 31 chal-pulau-lingkar (pembacaan pulau kecil dari lingkar pantai, datasets osm)
dan Tantangan 32 chal-tambak-pintu-air (pola kotak tambak dan pintu air pesisir, datasets
osm + sentinel2 kualitatif antar musim). Problem memuat token rujukan id atlas secara
eksplisit sesuai konvensi; dataset token tervalidasi ada di datasets.json.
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

    assert "atlas-pulau-kecil" in atlas_ids, "atlas C-118 hilang"
    assert "atlas-tambak-pesisir" in atlas_ids, "atlas C-118 hilang"
    assert "osm" in dataset_ids and "sentinel2" in dataset_ids

    chal1 = {
        "id": "chal-pulau-lingkar",
        "title": "Tantangan 31: Membaca Pulau Kecil dari Lingkar Pantainya",
        "context": "Basemap OpenStreetMap pada satu pulau kecil pilihan dengan lingkar pantai yang membungkus seluruh daratan, permukiman yang menumpuk pada sisi menghadap selat, sandaran perahu dan dermaga kecil, serta sumur dan mata air sebagai kekayaan air tawar yang peka.",
        "problem": "Pulau kecil adalah daratan yang seluruh tepinya menghadap laut: hampir tidak ada titik yang jauh dari emburan gelombang sebagaimana dibingkai entri atlas pulau kecil dan lingkar pantai (atlas-pulau-kecil) pada atlas ini. Tantangan ini meminta Anda membaca satu pulau kecil secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): ikuti lingkar pantainya dari satu titik hingga kembali ke titik yang sama, tandai sisi yang menghadap selat tenang sebagai permukiman menumpuk dan sisi yang menghadap laut lepas sebagai tepian sunyi, tandai sandaran perahu dan dermaga kecil pada tepian yang paling terlindung sebagaimana dibaca entri atlas teluk meneduhkan dan pelabuhan kecil pesisir (atlas-teluk-pelabuhan), lalu telusuri jejak perahu mengikuti angin musim sebagaimana diuraikan entri atlas angin musim dan pelayaran (atlas-angin-pelayaran) serta hubungan kebutuhan harian antar pulau sebagaimana diuraikan entri atlas jaringan pasar antarpulau (atlas-pasar-antarpulau). Bagian air tawar wajib dihipotesiskan hati hati: sumur dan mata air pada lahan kecil peka terhadap dorongan rasa air laut sebagaimana dibingkai entri atlas air tanah dan akuifer (atlas-groundwater-aquifer). Daftar pulau, luas, jumlah penduduk, dan status sumber air adalah hasil penetapan dan sensus resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan kehidupan pulau kecil, bukan penetapan resminya.",
        "objectives": [
            "Mengikuti lingkar pantai pulau kecil dari satu titik hingga kembali ke titik yang sama pada basemap",
            "Memisahkan sisi menghadap selat tenang dari sisi menghadap laut lepas beserta jejak permukiman dan tepian sunyinya",
            "Menandai sandaran perahu dan dermaga kecil sebagai pintu keluar masuk barang dan orang antarpulau",
            "Merumuskan hipotesis kualitatif kepekaan air tawar pulau kecil tanpa klaim status sumber air",
            "Menyusun peta lingkar pulau dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari penetapan resmi",
        ],
        "datasets": ["osm"],
        "software": ["QGIS"],
        "methodologySuggestions": [
            "Pilih satu pulau kecil pada basemap dan tetapkan titik awal lingkar pantai secara gamblang",
            "Ikuti garis pantai dan tandai perubahan wajah tepian antara sisi selat dan sisi laut lepas",
            "Tandai permukiman, sandaran perahu, dan dermaga kecil dengan label kualitatif tanpa klaim pengukuran",
            "Gambar lorong laut menuju pulau tetangga sebagai hipotesis jalur perahu dan jalan pasar antarpulau",
            "Tandai lokasi sumur dan mata air sebagai hipotesis air tawar yang peka rasa tanpa klaim kualitas air",
            "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL, serta paragraf keterbatasan yang menegaskan karya Anda bukan penetapan resmi pulau",
        ],
        "rules": [
            "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas pulau kecil, bukan penetapan daftar pulau resmi, bukan sensus penduduk, dan bukan penilaian kualitas air yang sah",
            "Dilarang mengklaim daftar pulau, luas, jumlah penduduk, atau status sumber air mana pun tanpa sitasi penetapan dan sensus resmi yang dikutip apa adanya",
            "Tepian yang samar pada basemap wajib ditandai sebagai pembacaan terbatas dan tidak boleh dipaksakan sebagai dermaga resmi",
            "Karya orisinal, bukan salinan tutorial lain",
            "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan",
        ],
        "deadline": None,
        "criteria": [
            "Ketepatan pembacaan lingkar pantai dan pemisahan sisi selat dari sisi laut lepas",
            "Kekuatan pembacaan sandaran perahu, lorong laut, dan hipotesis jalan pasar antarpulau",
            "Kejujuran hipotesis air tawar dan pemisahan pembacaan dari penetapan serta sensus resmi",
            "Mutu kartografis dan kelengkapan atribusi",
        ],
        "featuredSubmissions": [],
    }

    chal2 = {
        "id": "chal-tambak-pintu-air",
        "title": "Tantangan 32: Pola Kotak Tambak dan Pintu Air Pesisir",
        "context": "Basemap OpenStreetMap pada satu pesisir yang berpetak tambak dengan pola kotak beraturan, pintu air pada bendung kolam, saluran primer dan sekunder, serta barisan mangrove di depan petak; citra Sentinel sebagai pembanding kualitatif antar musim.",
        "problem": "Tambak adalah lanskap buatan manusia yang menyalin kebiasaan pasang surut: petak diisi air laut ketika pasang dan dikuras ketika surut melalui pintu air sebagaimana dibingkai entri atlas tambak pesisir dan pintu air (atlas-tambak-pesisir) pada atlas ini. Tantangan ini meminta Anda membaca satu blok tambak secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): tandai pola kotak petak dan bendungnya, tandai pintu air yang menghubungkan kolam dengan laut, gambar saluran primer yang membawa dari pintu masuk bersama dan saluran sekunder yang menyambung antar petak, lalu amati barisan mangrove di depan petak sebagaimana diuraikan entri atlas mangrove pesisir (atlas-coastal-mangrove) sebagai pelindung yang menyertai pembacaan risiko banjir pesisir sebagaimana dibingkai entri atlas banjir pesisir utara Jawa rob dan penurunan muka tanah (atlas-coastal-flood). Bandingkan kualitatif wajah blok tambak antar musim pada citra Sentinel: bedakan air yang jelas terisi, air yang surut, dan petak yang dikerjakan tanpa mengukur luas ataupun produksi. Hasil tambak menyumbang meja pangan sehari hari sebagaimana dibingkai entri atlas pangan lokal nusantara (atlas-pangan-lokal). Produksi, luas petak, kepemilikan, dan status kawasan adalah hasil pencatatan resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan lanskap tambak, bukan penilaian usaha tambaknya.",
        "objectives": [
            "Menandai pola kotak petak tambak dan bendungnya sebagai jejak lanskap buatan pada basemap",
            "Menandai pintu air dan saluran primer sekunder sebagai jantung peredaran air blok tambak",
            "Membaca barisan mangrove di depan petak sebagai pelindung yang menyertai pembacaan banjir pesisir",
            "Membandingkan kualitatif wajah blok tambak antar musim pada citra Sentinel tanpa pengukuran luas atau produksi",
            "Menyusun peta pembacaan tambak dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari pencatatan resmi",
        ],
        "datasets": ["osm", "sentinel2"],
        "software": ["QGIS"],
        "methodologySuggestions": [
            "Pilih satu blok tambak pada basemap dan tetapkan batas pembacaannya secara gamblang",
            "Tandai petak, bendung, dan pintu air dengan label kualitatif tanpa klaim kepemilikan",
            "Gambar jalur air dari pintu masuk bersama melalui saluran primer sampai saluran sekunder antar petak",
            "Tandai barisan mangrove di depan petak dan jelaskan perannya menahan gelombang dari pembacaan keterangan umum",
            "Pilih dua tanggal citra Sentinel pada musim yang berbeda lalu bandingkan isi petak secara kualitatif dengan catatan tanggalnya",
            "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL dan Sentinel, serta paragraf keterbatasan yang menegaskan karya Anda bukan pencatatan resmi tambak",
        ],
        "rules": [
            "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas tambak pesisir, bukan peta kawasan budidaya resmi, bukan data produksi, dan bukan penetapan kepemilikan petak yang sah",
            "Dilarang mengklaim produksi, luas petak, kepemilikan, atau status kawasan mana pun tanpa sitasi pencatatan resmi yang dikutip apa adanya",
            "Perbandingan citra Sentinel wajib kualitatif dengan catatan tanggal dan dilarang menjelma pengukuran luas atau jumlah petak",
            "Karya orisinal, bukan salinan tutorial lain",
            "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan",
        ],
        "deadline": None,
        "criteria": [
            "Ketepatan pembacaan pola kotak, pintu air, dan saluran primer sekunder blok tambak",
            "Kekuatan perbandingan kualitatif antar musim pada citra Sentinel dengan catatan tanggal",
            "Kejujuran keterbatasan metodologis dan pemisahan pembacaan dari pencatatan resmi",
            "Mutu kartografis dan kelengkapan atribusi",
        ],
        "featuredSubmissions": [],
    }

    refs1 = ["atlas-pulau-kecil", "atlas-teluk-pelabuhan", "atlas-angin-pelayaran", "atlas-pasar-antarpulau", "atlas-groundwater-aquifer"]
    refs2 = ["atlas-tambak-pesisir", "atlas-coastal-mangrove", "atlas-coastal-flood", "atlas-pangan-lokal"]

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
    assert "Tantangan 31" not in " ".join(existing_titles)
    assert "Tantangan 32" not in " ".join(existing_titles)
    assert chal1["title"].startswith("Tantangan 31:") and chal2["title"].startswith("Tantangan 32:")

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
    print("OK: challenges %d -> %d (+chal-pulau-lingkar Tantangan 31, +chal-tambak-pintu-air Tantangan 32)" % (old_total, len(after)))
    print("    datasets:", chal1["datasets"], "dan", chal2["datasets"])

if __name__ == "__main__":
    main()
