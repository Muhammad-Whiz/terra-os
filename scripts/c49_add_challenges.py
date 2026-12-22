#!/usr/bin/env python3
"""C-49: Append challenges 13 and 14 to content/curated/challenges.json.

Validates schema copy against the last existing entry (chal-public-transport-access),
byte round-trip of serialization, unique ids, Tantangan numbering, and zero em/en dash.
"""

import json
import re
import sys

PATH = "/home/z/my-project/content/curated/challenges.json"

MODEL_KEY_ORDER = [
    "id", "title", "context", "problem", "objectives", "datasets",
    "software", "methodologySuggestions", "rules", "deadline",
    "criteria", "featuredSubmissions",
]

ALLOWED_DATASETS = {
    "osm", "landsat", "sentinel2", "big-demnas", "esa-worldcover",
    "usgs-landsat", "openaq", "bmkg",
}

CRITERIA = [
    "Kejelasan metode",
    "Kejujuran keterbatasan",
    "Mutu kartografis",
    "Relevansi interpretasi",
]

chal13 = {
    "id": "chal-rob-community-map",
    "title": "Tantangan 13: Peta Risiko Rob Komunitas Pesisir",
    "context": "Satu desa atau kelurahan pesisir pilihan Anda yang mengalami rob atau banjir pasang laut, misalnya permukiman tepi pantai utara Jawa, tepian muara sungai, atau permukiman pulau kecil, dengan relief dan batas administrasi yang dapat diperoleh dari data terbuka.",
    "problem": "Kesadaran komunitas terhadap risiko rob sering tidak didukung peta yang mudah dibaca dan dapat diperiksa ulang. Gunakan DEM Nasional yang dipublikasikan Badan Informasi Geospasial melalui tanahair.indonesia.go.id untuk menyusun sketsa zona rentang ketinggian secara kualitatif, potong dengan batas administrasi desa atau kelurahan, lalu petakan permukiman pesisir, bangunan, dan jaringan jalan dari OpenStreetMap (openstreetmap.org) melalui Overpass Turbo (overpass-turbo.eu), serta perkirakan konteks tutupan lahan seperti tambak, mangrove, dan sawah dari ESA WorldCover (esa-worldcover.org). Kaitkan hasil secara kualitatif dengan prinsip umum penataan ruang kawasan rawan bencana sebagaimana diatur dalam UU 26/2007 tentang Penataan Ruang, serta dengan maksud peraturan BNPB tentang pengindakan bencana tanpa mencantumkan nomor atau angka yang tidak dapat diverifikasi. Keluaran tantangan ini adalah peta partisipatif kesadaran risiko untuk diskusi komunitas, bukan model bahang banjir hidrodinamis, sehingga tidak boleh disajikan sebagai peringatan dini atau dasar penentuan jalur evakuasi resmi.",
    "objectives": [
        "Mengunduh DEM Nasional melalui tanahair.indonesia.go.id dan memangkasnya dengan batas administrasi desa atau kelurahan pilihan",
        "Menyusun sketsa zona rentang ketinggian berkelas kualitatif dari DEM, misalnya dataran sangat rendah, dataran rendah, dan permukaan lebih tinggi, tanpa memodelkan genangan",
        "Mengekstrak permukiman, bangunan, dan jaringan jalan pesisir dari OpenStreetMap melalui Overpass Turbo serta memverifikasi sampel terhadap basemap",
        "Menggunakan kelas tutupan lahan ESA WorldCover sebagai konteks permukaan, misalnya tambak, mangrove, dan lahan basah, yang memengaruhi cara komunitas membaca risiko",
        "Menyusun peta partisipatif risiko rob kualitatif beserta lembar catatan komunitas dan rencana verifikasi lapangan",
    ],
    "datasets": [
        "big-demnas",
        "osm",
        "esa-worldcover",
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Unduh DEM Nasional untuk wilayah pilihan, lalu klasifikasikan ketinggian relatif terhadap permukaan laut ke dalam beberapa kelas kualitatif dengan jeda kelas yang dijelaskan alasannya",
        "Potong zona dengan batas administrasi desa atau kelurahan, lalu tandai area permukiman yang berada pada kelas ketinggian terendah",
        "Kueri Overpass Turbo untuk landuse=residential, bangunan, dan highway pada wilayah pesisir, lalu rapikan geometri dan catat bagian yang kosong pemetaannya",
        "Overlay kelas tutupan lahan ESA WorldCover untuk membantu membaca konteks permukaan, tanpa mengubah kelas risiko secara otomatis",
        "Susun layout peta zona dengan legenda, sumber data, lisensi, dan lembar verifikasi lapangan yang dapat diisi bersama warga",
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: peta ini merupakan sketsa zona ketinggian dan peta partisipatif kesadaran risiko, bukan model bahang banjir hidrodinamis, karena rob dipengaruhi pasang laut, angin, gelombang, curah hujan, dan drainase lokal yang tidak dimodelkan",
        "Dilarang memuat perkiraan kedalaman genangan, frekuensi kejadian, atau statistik kerugian tanpa sumber resmi yang disitasi; peta tidak boleh disajikan sebagai peringatan dini atau jalur evakuasi resmi",
        "Kaitan dengan kebijakan hanya boleh dibahas secara kualitatif dengan merujuk prinsip umum UU 26/2007 tentang Penataan Ruang tanpa mengutip pasal spesifik, serta peraturan BNPB tentang pengindakan bencana secara umum tanpa mencantumkan nomor yang tidak dapat diverifikasi",
        "Wajib mencantumkan sumber data dan lisensi untuk setiap dataset, termasuk ODbL untuk OpenStreetMap; karya orisinal, bukan salinan tutorial lain",
    ],
    "deadline": None,
    "criteria": list(CRITERIA),
    "featuredSubmissions": [],
}

chal14 = {
    "id": "chal-education-access",
    "title": "Tantangan 14: Aksesibilitas Fasilitas Pendidikan",
    "context": "Satu kecamatan, kota, atau kabupaten pilihan Anda dengan sebaran fasilitas pendidikan formal, mulai dari sekolah dasar hingga perguruan tinggi, yang cukup terpetakan pada OpenStreetMap.",
    "problem": "Kebijakan penempatan dan rencana penambahan fasilitas pendidikan sering dibahas tanpa gambaran jarak yang dapat diperiksa ulang. Ekstrak titik fasilitas pendidikan dari OpenStreetMap (openstreetmap.org) melalui Overpass Turbo (overpass-turbo.eu), misalnya amenity=school, amenity=college, dan amenity=university, lalu susun zona akses berkelas dengan buffer jarak lurus pada CRS meter (misalnya 500 m, 1000 m, dan 2000 m) dan bandingkan distribusinya dengan areal permukiman seperti landuse=residential. Gunakan konteks statistik pendidikan dari publikasi BPS (bps.go.id) secara kualitatif tanpa mengarang angka, serta kutip publikasi tersebut apa adanya bila dirujuk. Peta yang dihasilkan menggambarkan jarak fisik berbasis kelengkapan pemetaan terbuka, bukan mutu layanan pendidikan, bebas biaya, atau daya tampung sekolah.",
    "objectives": [
        "Mengekstrak titik amenity=school, amenity=college, dan amenity=university dari OpenStreetMap melalui Overpass Turbo, lalu memverifikasi sampel koordinat terhadap basemap",
        "Membangun zona akses berkelas terhadap fasilitas pendidikan sebagai perkiraan jarak fisik pada CRS meter",
        "Menghitung areal permukiman per zona akses dan merangkum cakupan per kecamatan atau desa dalam tabel",
        "Membandingkan sebaran antarjenjang, misalnya sekolah dasar, sekolah menengah, dan perguruan tinggi, untuk menggambarkan kesenjangan akses secara kualitatif",
        "Menyusun peta aksesibilitas beserta narasi keterbatasan data dan rujukan konteks statistik pendidikan yang jujur",
    ],
    "datasets": [
        "osm"
    ],
    "software": [
        "QGIS"
    ],
    "methodologySuggestions": [
        "Kueri Overpass Turbo untuk amenity=school, amenity=college, dan amenity=university pada wilayah pilihan, lalu pisahkan per jenjang dan catat fasilitas yang hilang atributnya",
        "Verifikasi sampel titik terhadap basemap dan catat titik yang bergeser, terduplikasi, atau meragukan",
        "Buat buffer berkelas (misalnya 500 m, 1000 m, dan 2000 m) terhadap titik fasilitas pada CRS meter dan tegaskan bahwa buffer bukan rute berjalan kaki",
        "Overlay zona akses dengan areal permukiman (misalnya landuse=residential), lalu ringkas luas terlayani dan areal permukiman yang berada di luar zona dalam tabel",
        "Susun layout dua peta sejajar (sebaran fasilitas dan zona akses) dengan legenda, sumber data, dan lisensi yang lengkap",
    ],
    "rules": [
        "Wajib menyatakan keterbatasan: buffer merupakan jarak lurus (euclidiana), bukan rute berjalan kaki atau waktu tempuh, sedangkan kelengkapan data fasilitas pendidikan OpenStreetMap bervariasi antarwilayah sehingga peta menggambarkan akses fisik berbasis pemetaan, bukan mutu layanan pendidikan",
        "Dilarang memuat jumlah murid, rasio guru murid, daya tampung, atau statistik pendidikan resmi lain tanpa sitasi publikasi resmi; konteks statistik bila digunakan wajib bersumber dari publikasi BPS (bps.go.id) dan dikutip apa adanya tanpa mengarang angka",
        "Interpretasi kesenjangan akses hanya boleh disimpulkan secara kualitatif dari peta dan tabel, tanpa skoring komposit atau indeks yang tidak dapat dijelaskan",
        "Wajib mencantumkan sumber data dan lisensi ODbL untuk OpenStreetMap; karya orisinal, bukan salinan tutorial lain",
    ],
    "deadline": None,
    "criteria": list(CRITERIA),
    "featuredSubmissions": [],
}


def assert_no_dash(value, where):
    for ch in ("\u2014", "\u2013"):
        if ch in value:
            raise AssertionError(f"forbidden dash {ch!r} found in {where}")


def walk_strings(obj, where="root"):
    if isinstance(obj, str):
        yield where, obj
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            yield from walk_strings(item, f"{where}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk_strings(v, f"{where}.{k}")


def main():
    with open(PATH, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    data = json.loads(text)

    # Byte round-trip check on unmodified data: confirms serialization format.
    reserialized = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    assert reserialized == text, "serialization round-trip mismatch before edit"

    challenges = data["challenges"]
    old_count = len(challenges)
    assert old_count == 12, f"expected 12 existing challenges, found {old_count}"

    old_ids = [c["id"] for c in challenges]
    assert len(old_ids) == len(set(old_ids)), "existing ids not unique"

    model = challenges[-1]
    assert list(model.keys()) == MODEL_KEY_ORDER, "model key order mismatch"

    assert text.endswith("\n  }\n ]\n}\n"), "unexpected file tail"

    challenges.append(chal13)
    challenges.append(chal14)

    # Assertions on the whole document.
    new_data = json.loads(json.dumps(data))  # round-trip copy
    assert new_data == data, "json round-trip changed data"

    ids = [c["id"] for c in challenges]
    assert len(ids) == len(set(ids)), "ids not unique after append"
    assert "chal-rob-community-map" not in old_ids and "chal-education-access" not in old_ids, \
        "new ids collide with existing ids"

    total = len(challenges)
    assert total == 14, f"expected total 14, got {total}"

    numbers = []
    for c in challenges:
        assert list(c.keys()) == MODEL_KEY_ORDER, f"key order mismatch in {c.get('id')}"
        assert isinstance(c["id"], str) and isinstance(c["title"], str)
        assert isinstance(c["context"], str) and isinstance(c["problem"], str)
        for k in ("objectives", "datasets", "software", "methodologySuggestions", "rules", "criteria"):
            assert isinstance(c[k], list) and all(isinstance(x, str) for x in c[k]), \
                f"{k} must be list of strings in {c['id']}"
        assert c["deadline"] is None, f"deadline must be null in {c['id']}"
        assert isinstance(c["featuredSubmissions"], list) and c["featuredSubmissions"] == [], \
            f"featuredSubmissions must be empty list in {c['id']}"
        assert all(tok in ALLOWED_DATASETS for tok in c["datasets"]), \
            f"unknown dataset token in {c['id']}"
        m = re.match(r"^Tantangan (\d+):", c["title"])
        assert m, f"title numbering missing in {c['id']}"
        numbers.append(int(m.group(1)))
        for where, s in walk_strings(c, c["id"]):
            assert_no_dash(s, where)

    assert numbers == list(range(1, 15)), f"Tantangan numbering sequence broken: {numbers}"

    new_text = json.dumps(data, ensure_ascii=False, indent=1) + "\n"

    # Old entries stay byte-identical: strip the old array/object closing
    # (6 chars: newline, " ]", newline, "}", newline) leaving text that ends
    # with the last old entry's "  }"; the new text must continue with ",".
    old_prefix = text[: -len("\n ]\n}\n")]
    assert new_text.startswith(old_prefix + ",\n"), "old entries not byte-identical"

    with open(PATH, "wb") as f:
        f.write(new_text.encode("utf-8"))

    print(f"OK: appended 2 challenges, total {total}")
    for c in challenges[-2:]:
        print(f"  {c['id']} | {c['title']} | datasets={c['datasets']}")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"FAILED: {exc}")
        sys.exit(1)
