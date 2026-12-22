#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-134: tambah 2 tantangan kualitatif baru pendamping atlas C-133.
Tantangan 37 chal-rawa-saluran (pembacaan rawa pasang surut dan salurannya,
datasets osm + sentinel2 kualitatif antar musim) dan Tantangan 38
chal-ladang-mosaik (pembacaan mosaik ladang berpindah di tepi hutan, datasets osm).
Problem memuat token rujukan id atlas secara eksplisit sesuai konvensi;
dataset token tervalidasi ada di datasets.json.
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

    assert "atlas-rawa-pasang-surut" in atlas_ids, "atlas C-133 hilang"
    assert "atlas-ladang-berpindah" in atlas_ids, "atlas C-133 hilang"
    assert "osm" in dataset_ids and "sentinel2" in dataset_ids

    chal1 = {
        "id": "chal-rawa-saluran",
        "title": "Tantangan 37: Mengikuti Saluran Rawa Pasang Surut",
        "context": "Basemap OpenStreetMap pada satu dataran rendah berawa dengan saluran pasang surut yang menembus ke dalam dataran, barisan mangrove di tepi laut, serta gundukan tepian yang dipilih permukiman; citra Sentinel sebagai pembanding kualitatif antar musim ketika rawa tergenang dan mengering.",
        "problem": "Rawa pasang surut adalah dataran rendah di tepi laut yang hidupnya diatur oleh pasang laut: saat pasang naik air masuk melalui sungai kecil dan saluran sampai jauh ke dataran, saat surut air kembali keluar sebagaimana dibingkai entri atlas rawa pasang surut dan petak airnya (atlas-rawa-pasang-surut) pada atlas ini. Tantangan ini meminta Anda membaca satu dataran rawa secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): ikuti jalur saluran dari tepi laut sampai ujungnya ke dalam dataran, tandai gundukan tepian yang lebih tinggi dan lebih kering tempat permukiman menumpuk, amati barisan mangrove di depan sebagaimana diuraikan entri atlas pesisir dan mangrove timur Sumatra (atlas-coastal-mangrove), lalu pahami bedanya dari petak tambak yang digali berdinding pintu air sebagaimana dibaca entri atlas tambak pesisir dan pintu air (atlas-tambak-pesisir). Bandingkan kualitatif wajah rawa antar musim pada citra Sentinel: tandai masa tergenang dan masa mengering dengan catatan tanggal tanpa mengukur luapan, dan hipotesiskan genangan saat pasang tinggi bertemu hujan deras sebagaimana dibingkai entri atlas banjir pesisir utara Jawa rob dan penurunan muka tanah (atlas-coastal-flood). Pasangkan pula peran petak air rawa pada pangan tepian sebagaimana dibingkai entri atlas ketahanan pangan lokal dan keberagaman pangan daerah (atlas-pangan-lokal). Daftar kawasan rawa, luas, status lahan, dan kualitas air adalah hasil penetapan dan pengukuran resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan lanskap rawa, bukan penetapan kawasan maupun penilaian kualitas airnya.",
        "objectives": [
            "Mengikuti jalur saluran pasang surut dari tepi laut sampai ujungnya ke dalam dataran",
            "Menandai gundukan tepian yang lebih tinggi tempat permukiman menumpuk secara kualitatif",
            "Memisahkan rawa yang tergenang dari petak tambak yang digali berdinding pintu air",
            "Membandingkan kualitatif wajah rawa antar musim pada citra Sentinel dengan catatan tanggal",
            "Menyusun peta pembacaan rawa dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari penetapan dan pengukuran resmi",
        ],
        "datasets": ["osm", "sentinel2"],
        "software": ["QGIS"],
        "methodologySuggestions": [
            "Pilih satu dataran rawa pada basemap dan tetapkan batas pembacaan salurannya secara gamblang",
            "Ikuti jalur saluran dan tandai perubahan arah serta ujungnya ke dalam dataran",
            "Tandai gundukan tepian dan permukiman beserta alasan tempatnya dipilih",
            "Tandai barisan mangrove di depan dan jelaskan bedanya dari petak tambak yang digali",
            "Pilih dua tanggal citra Sentinel pada musim yang berbeda lalu bandingkan masa tergenang dan masa mengering dengan catatan tanggalnya tanpa pengukuran luapan",
            "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL dan Sentinel, serta paragraf keterbatasan yang menegaskan karya Anda bukan penetapan kawasan resmi rawa",
        ],
        "rules": [
            "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas rawa pasang surut dan salurannya, bukan penetapan kawasan resmi, bukan data luas dan luapan, dan bukan penilaian kualitas air yang sah",
            "Dilarang mengklaim daftar kawasan rawa, luas, status lahan, atau kualitas air mana pun tanpa sitasi penetapan dan pengukuran resmi yang dikutip apa adanya",
            "Perbandingan citra Sentinel wajib kualitatif dengan catatan tanggal dan dilarang menjelma pengukuran luapan, luas, atau jumlah permukiman",
            "Karya orisinal, bukan salinan tutorial lain",
            "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan",
        ],
        "deadline": None,
        "criteria": [
            "Ketepatan pembacaan jalur saluran, gundukan tepian, dan barisan mangrove",
            "Kekuatan pemisahan rawa tergenang dari petak tambak dan perbandingan antar musim pada citra Sentinel",
            "Kejujuran hipotesis genangan dan pemisahan pembacaan dari penetapan serta pengukuran resmi",
            "Mutu kartografis dan kelengkapan atribusi",
        ],
        "featuredSubmissions": [],
    }

    chal2 = {
        "id": "chal-ladang-mosaik",
        "title": "Tantangan 38: Membaca Mosaik Ladang Berpindah",
        "context": "Basemap OpenStreetMap pada satu tepi hutan pilihan dengan bercak petak kecil yang membentuk mosaik, ladang baru berdampingan dengan ladang tua yang mulai dipulihkan semaknya, serta jalan kecil dan rumah ladang dari permukiman tepi.",
        "problem": "Ladang berpindah adalah cara bertani yang membuka petak kecil di tepi hutan untuk beberapa musim tanam, lalu meninggalkannya untuk pulih kembali menjadi semak dan membuka petak baru di tempat lain sehingga basemap memperlihatkan mosaik bercak yang wajahnya berganti tahun demi tahun sebagaimana dibingkai entri atlas ladang berpindah dan mosaik tepi hutan (atlas-ladang-berpindah) pada atlas ini. Tantangan ini meminta Anda membaca satu tepi hutan secara kualitatif pada basemap OpenStreetMap (openstreetmap.org): baca bercak terang dan gelap yang membentuk mosaik, bandingkan petak yang baru dibuka dengan petak yang mulai dipulihkan semaknya, ikuti jalan kecil dari permukiman tepi menuju petak dan rumah ladang, lalu pasangkan mosaik ini dengan hutan utuh di sekelilingnya sebagaimana fungsi kawasan hutan dibingkai entri atlas fungsi kawasan hutan Indonesia (atlas-forest-function). Bandingkan pula cara petaknya berpindah dengan sawah terasering yang petaknya tertata tetap di lereng sebagaimana dibaca entri atlas sawah terasering dan mosaik lereng (atlas-terasering-sawah), serta musim tanamnya dengan irama hujan dan penganan kekeringan sebagaimana dibaca entri atlas kerawanan kekeringan dan pertanian Indonesia (atlas-drought-agriculture). Daftar kawasan, luas, jumlah petak, dan status lahan adalah hasil penetapan dan pencatatan resmi lembaga berwenang sehingga dilarang diklaim: karya Anda wajib tampil sebagai pembacaan lanskap mosaik, bukan penetapan status lahannya.",
        "objectives": [
            "Membaca bercak terang dan gelap yang membentuk mosaik ladang pada basemap",
            "Membandingkan petak ladang baru dengan petak tua yang mulai dipulihkan semaknya",
            "Mengikuti jalan kecil dan rumah ladang dari permukiman tepi menuju petak",
            "Memasangkan mosaik dengan hutan utuh di sekelilingnya serta sawah terasering sebagai pembanding kualitatif",
            "Menyusun peta pembacaan mosaik dengan legenda, atribusi lengkap, dan paragraf keterbatasan yang memisahkan pembacaan dari penetapan dan pencatatan resmi",
        ],
        "datasets": ["osm"],
        "software": ["QGIS"],
        "methodologySuggestions": [
            "Pilih satu tepi hutan pada basemap dan tetapkan batas pembacaan mosaiknya secara gamblang",
            "Baca bercak petak dan tandai bedanya ladang baru dari ladang tua tanpa klaim umur petak",
            "Ikuti jalan kecil dan tandai rumah ladang beserta hubungannya dengan permukiman tepi",
            "Pasangkan mosaik dengan hutan utuh di sekelilingnya sebagai pemandang tetap pembacaan",
            "Buat perbandingan kualitatif mosaik ladang dengan sawah terasering dan irama musim tanamnya tanpa klaim status lahan",
            "Susun peta final dengan legenda, atribusi OpenStreetMap ODbL, serta paragraf keterbatasan yang menegaskan karya Anda bukan pencatatan resmi lahan",
        ],
        "rules": [
            "Wajib menyatakan keterbatasan: peta ini pembacaan visual kualitatif atas mosaik ladang berpindah, bukan penetapan kawasan resmi, bukan data luas dan jumlah petak, dan bukan penilaian status lahan yang sah",
            "Dilarang mengklaim daftar kawasan, luas, jumlah petak, atau status lahan mana pun tanpa sitasi penetapan dan pencatatan resmi yang dikutip apa adanya",
            "Pembacaan petak wajib berhenti pada bercak yang terbaca dari basemap dan dilarang menebak umur, pemilik, atau keabsahan petak",
            "Karya orisinal, bukan salinan tutorial lain",
            "OpenStreetMap wajib menyertakan lisensi ODbL dan atribusi pada seluruh keluaran termasuk tangkapan layar dan laporan",
        ],
        "deadline": None,
        "criteria": [
            "Ketepatan pembacaan mosaik bercak, ladang baru, dan ladang tua",
            "Kekuatan pembanding hutan utuh, sawah terasering, dan irama musim tanam",
            "Kejujuran keterbatasan metodologis dan pemisahan pembacaan dari penetapan serta pencatatan resmi",
            "Mutu kartografis dan kelengkapan atribusi",
        ],
        "featuredSubmissions": [],
    }

    refs1 = ["atlas-rawa-pasang-surut", "atlas-coastal-mangrove", "atlas-tambak-pesisir", "atlas-coastal-flood", "atlas-pangan-lokal"]
    refs2 = ["atlas-ladang-berpindah", "atlas-forest-function", "atlas-terasering-sawah", "atlas-drought-agriculture"]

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
    assert "Tantangan 37" not in " ".join(existing_titles)
    assert "Tantangan 38" not in " ".join(existing_titles)
    assert chal1["title"].startswith("Tantangan 37:") and chal2["title"].startswith("Tantangan 38:")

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
    print("OK: challenges %d -> %d (+chal-rawa-saluran Tantangan 37, +chal-ladang-mosaik Tantangan 38)" % (old_total, len(after)))
    print("    datasets:", chal1["datasets"], "dan", chal2["datasets"])

if __name__ == "__main__":
    main()
