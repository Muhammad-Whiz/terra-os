#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tugas C-53: menambahkan 2 entri atlas konseptual ke content/curated/atlas.json.

Entri baru:
  1. atlas-urban-heat    : Pulau Panas Kota Indonesia (konseptual, kualitatif).
  2. atlas-tsunami-hazard: Bahaya Tsunami Pesisir Indonesia (konseptual, kualitatif).

Skrip menambahkan entri di AKHIR array tanpa menyentuh 29 entri lama,
menulis ulang file dengan indent=1 dan newline akhir (format byte identik
dengan file saat ini, diverifikasi round trip byte), lalu memvalidasi:
  - JSON valid dan jumlah entri = 31
  - 29 entri lama byte-identik (serialisasi ulang 29 entri pertama == file asli)
  - schema 15 field identik dengan entri lama (set kunci DAN urutan persis)
  - mapStyle 4 kunci berurutan basemap/center/zoom/overlay; overlay "none"
  - basemap hanya "osm"/"opentopomap"; kind hanya "real-map"/"hybrid-map"
  - bbox 4 angka terurut barat/selatan/timur/utara; pusat peta di dalam bbox
  - ID unik untuk SELURUH array (gagal keras jika duplikat)
  - NOL em dash (U+2014) dan NOL en dash (U+2013) pada setiap string entri baru
    dan pada seluruh file
  - analyticalQuestions tepat 3 butir; legend daftar 5 string konseptual

Aturan konten: kualitatif tanpa angka statistik karangan. Pulau panas kota
dijelaskan lewat mekanisme kualitatif (permukaan kedap, vegetasi, badan air)
dengan frasa "umumnya lebih hangat" tanpa derajat; kaitan kelas tutupan lahan
ESA WorldCover (esa-worldcover.org) dan klimatologi BMKG (bmkg.go.id) secara
kualitatif. Bahaya tsunami: zona subduksi sebagai sumber gempa besar, Cincin
Api Pasifik, zona terdepan (front line) pesisir, zona rawan bencana dalam tata
ruang; rujukan UU Nomor 24 Tahun 2007 tentang Penanggulangan Bencana, BNPB
(bnpb.go.id), dan InaTEWS BMKG (bmkg.go.id) disebut namanya tanpa detail
teknis karangan; TANPA peta bahang resmi dan TANPA angka jangkauan gelombang.
Sumber hanya lembaga/program nyata dan basemap OpenStreetMap/OpenTopoMap.
"""

import json
import sys

PATH = "/home/z/my-project/content/curated/atlas.json"

SCHEMA_KEYS = [
    "id",
    "title",
    "subtitle",
    "kind",
    "mapStyle",
    "bbox",
    "source",
    "sourceDate",
    "scale",
    "legend",
    "orientation",
    "projection",
    "scientificExplanation",
    "geographicInterpretation",
    "analyticalQuestions",
]
MAPSTYLE_KEYS = ["basemap", "center", "zoom", "overlay"]
ALLOWED_BASEMAP = {"osm", "opentopomap"}
ALLOWED_KIND = {"real-map", "hybrid-map"}
NEW_IDS = ["atlas-urban-heat", "atlas-tsunami-hazard"]
EM_DASH = "\u2014"
EN_DASH = "\u2013"

urban_heat = {
    "id": "atlas-urban-heat",
    "title": "Pulau Panas Kota Indonesia",
    "subtitle": "Konsep suhu permukaan kawasan terbangun padat dibandingkan kawasan bervegetasi serta peran tutupan vegetasi dan badan air dibaca pada basemap nasional",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [112.0, -6.5],
        "zoom": 4.4,
        "overlay": "none",
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Kelas tutupan lahan ESA WorldCover (esa-worldcover.org); klimatologi BMKG (bmkg.go.id) dibaca secara kualitatif; rujukan geospasial BIG (big.go.id); basemap OpenStreetMap contributors (openstreetmap.org); konsep pulau panas kota digambarkan konseptual untuk keperluan pembelajaran tanpa angka suhu terukur; keterkaitan kelas tutupan lahan lihat entri atlas-landcover-worldcover pada atlas ini",
    "sourceDate": "Peta tutupan lahan ESA WorldCover diperbarui berkala sesuai edisi yang dirujuk; klimatologi BMKG diperbarui berkala sesuai edisi yang dirujuk; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Kawasan terbangun padat: permukaan kedap seperti atap, jalan aspal, dan beton yang menyerap radiasi matahari pada siang hari dan melepaskan panas pada malam hari sehingga pusat kota umumnya lebih hangat daripada sekitarnya (konseptual)",
        "Tutupan vegetasi: pepohonan, taman, dan ruang terbuka hijau yang menyejukkan permukaan melalui naungan serta penguapan air dari daun sehingga menekan suhu kawasan sekitarnya (konseptual)",
        "Badan air: sungai, danau, dan laut yang berperan memoderasi suhu sekitarnya serta membentuk koridor pendingin pada kawasan pesisir dan tepi sungai (konseptual)",
        "Alih fungsi lahan: perubahan lahan bervegetasi atau lahan basah menjadi lahan terbangun yang menambah proporsi permukaan kedap dan mengubah iklim mikro kota (konseptual)",
        "Peta konsep untuk pembelajaran; peta ini tidak menampilkan angka suhu; bandingkan pola kawasan terbangun pada basemap dengan kelas tutupan lahan ESA WorldCover dan rujuk klimatologi BMKG untuk kondisi terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); suhu permukaan tidak terbaca langsung dari basemap sehingga konsep pulau panas kota digambarkan sebagai pelengkap konseptual",
    "scientificExplanation": "Pulau panas kota adalah fenomena klimatologi perkotaan ketika kawasan terbangun padat, terutama pusat kota, umumnya lebih hangat daripada kawasan pinggiran yang masih bervegetasi. Mekanisme yang mendasarinya bersifat kualitatif: alih fungsi lahan dari tutupan vegetasi menjadi permukaan kedap seperti atap, aspal, dan beton menggantikan tanah serta tumbuhan yang dahulu menyimpan air dan menguapkannya, sehingga sebagian besar energi matahari tidak lagi dipakai untuk penguapan melainkan menaikkan suhu permukaan. Material bangunan menyimpan panas pada siang hari dan melepaskannya pada malam hari sehingga kota tetap hangat, sementara bentuk kawasan yang rapat menghambat percampuran udara. Sebaliknya, tutupan vegetasi menyejukkan permukaan melalui naungan dan penguapan air dari daun, sedangkan badan air seperti sungai, danau, dan laut memoderasi suhu sekitarnya sehingga menjadi koridor pendingin. Perbedaan antar kawasan ini dapat dibaca secara kualitatif dengan membandingkan sebaran kelas tutupan lahan seperti lahan terbangun, vegetasi, dan badan air pada peta ESA WorldCover (esa-worldcover.org) dengan pola permukiman pada basemap, lalu diperkaya pemahaman klimatologi dari BMKG (bmkg.go.id) yang menyajikan kondisi atmosfer Indonesia. Keterkaitan kelas tutupan lahan dapat dibaca pada entri atlas-landcover-worldcover pada atlas ini. Peta ini menggambarkan konsep pulau panas kota secara konseptual pada basemap nyata, bukan peta suhu permukaan terukur, dan tidak menampilkan angka suhu.",
    "geographicInterpretation": "Baca peta nasional ini dengan mengenali kawasan terbangun padat pada basemap, misalnya gugusan permukiman dan kawasan industri di pantura Jawa, kota pesisir Sumatera, serta pusat kota provinsi, lalu bandingkan dengan pinggiran kota yang masih menyisakan pepohonan, sawah, dan ruang terbuka. Perhatikan letak badan air seperti pantai, sungai, dan danau yang berpotensi menjadi koridor pendingin, serta menyusutnya ruang hijau ketika lahan bervegetasi dialihfungsi menjadi lahan terbangun. Untuk membandingkan kelas lahan terbangun, vegetasi, dan badan air secara lebih rinci, gunakan entri atlas-landcover-worldcover pada atlas ini. Pola kawasan yang berpotensi lebih hangat tidak dibaca sebagai angka suhu; pahami pembandingnya secara kualitatif melalui klimatologi BMKG (bmkg.go.id), dan gunakan rujukan geospasial BIG (big.go.id) sebagai acuan wilayah Indonesia.",
    "analyticalQuestions": [
        "Mengapa pusat kota yang didominasi permukaan kedap umumnya lebih hangat daripada pinggiran kota yang masih bervegetasi?",
        "Bagaimana ruang terbuka hijau dan badan air berperan menyejukkan iklim mikro kota, dan apa akibat hilangnya keduanya ketika terjadi alih fungsi lahan?",
        "Bagaimana kelas tutupan lahan pada ESA WorldCover dapat membantu memperkirakan kawasan yang berpotensi lebih hangat sebelum verifikasi lapangan?",
    ],
}

tsunami_hazard = {
    "id": "atlas-tsunami-hazard",
    "title": "Bahaya Tsunami Pesisir Indonesia",
    "subtitle": "Konsep zona subduksi sebagai sumber gempa besar, zona terdepan pesisir, dan zona rawan bencana dalam tata ruang dibaca pada basemap nasional",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [118.0, -4.5],
        "zoom": 4.4,
        "overlay": "none",
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Undang-Undang Nomor 24 Tahun 2007 tentang Penanggulangan Bencana; kebijakan dan data kebencanaan Badan Nasional Penanggulangan Bencana (bnpb.go.id); InaTEWS BMKG sebagai sistem peringatan dini tsunami Indonesia (bmkg.go.id); rujukan geospasial BIG (big.go.id); basemap OpenStreetMap contributors (openstreetmap.org); konsep bahaya tsunami digambarkan konseptual untuk keperluan pembelajaran tanpa peta bahang resmi dan tanpa angka jangkauan gelombang; keterkaitan pola kegempaan lihat entri atlas-seismic-ring pada atlas ini",
    "sourceDate": "Kebijakan penanggulangan bencana dan data BNPB diperbarui berkala sesuai edisi yang dirujuk; informasi gempabumi dan peringatan dini BMKG diperbarui berkelanjutan; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Zona subduksi: batas lempeng yang menyubduksi di palung lepas pantai barat Sumatera, selatan Jawa dan Nusa Tenggara, serta wilayah timur Indonesia yang menjadi sumber potensi gempa besar pendorong tsunami (konseptual)",
        "Cincin Api Pasifik: sabuk pertemuan lempeng di tepi Samudra Pasifik yang melintasi Indonesia dan menjadikan kegempaan besar serta aktivitas vulkanik tinggi (konseptual)",
        "Zona terdepan (front line) pesisir: permukiman, pelabuhan, dan pusat kegiatan di tepi pantai yang paling dulu terpapar gelombang sehingga menjadi prioritas kesiapsiagaan dan mitigasi (konseptual)",
        "Zona rawan bencana dalam tata ruang: wilayah yang ditetapkan pada rencana tata ruang untuk mengendalikan pembangunan pesisir dan mengarahkan mitigasi serta kesiapsiagaan masyarakat (konseptual)",
        "Peta konsep untuk pembelajaran; peta ini bukan peta bahang resmi dan tidak menampilkan jangkauan gelombang; rujuk peta bahang resmi BNPB dan portal BMKG untuk kondisi terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); tinggi dan jangkauan gelombang tidak terbaca dari basemap sehingga konsep bahaya tsunami digambarkan sebagai pelengkap konseptual tanpa peta bahang",
    "scientificExplanation": "Tsunami adalah rangkaian gelombang laut yang dapat terjadi ketika gempa besar pada zona subduksi mengganggu dasar laut, misalnya melalui pergerakan mendadak pada batas lempeng yang menyubduksi dan menyimpan energi regangan dalam waktu panjang. Indonesia terletak pada Cincin Api Pasifik, sabuk pertemuan lempeng di tepi Samudra Pasifik, dengan lempeng Indo-Australia yang menyubduksi di bawah lempeng Eurasia sepanjang palung lepas pantai barat Sumatera serta selatan Jawa dan Nusa Tenggara, ditambah interaksi lempeng yang kompleks pada wilayah timur; konfigurasi tersebut menjadikan sebagian besar pesisir barat dan selatan Indonesia menghadapi sumber potensi tsunami yang pola kegempaannya dapat dibaca pada entri atlas-seismic-ring pada atlas ini. Bahaya ini paling nyata bagi zona terdepan atau front line, yaitu permukiman, pelabuhan, dan pusat kegiatan di tepi pantai yang paling dulu terpapar gelombang. Kerangka penanggulangannya diatur Undang-Undang Nomor 24 Tahun 2007 tentang Penanggulangan Bencana yang menetapkan kebijakan penanggulangan bencana meliputi pencegahan, mitigasi, kesiapsiagaan, tanggap darurat, dan pemulihan; koordinasinya dilaksanakan Badan Nasional Penanggulangan Bencana (bnpb.go.id), sedangkan peringatan dini tsunami diselenggarakan melalui InaTEWS BMKG (bmkg.go.id) sebagai sistem peringatan dini tsunami Indonesia. Dalam tata ruang, bahaya ini diterjemahkan menjadi zona rawan bencana yang mengendalikan pembangunan pesisir. Peta ini menggambarkan konsep bahaya tsunami secara konseptual pada basemap nyata, bukan peta bahang resmi, dan tidak menampilkan tinggi maupun jangkauan gelombang.",
    "geographicInterpretation": "Baca peta nasional ini dengan mengaitkan letak palung dan zona subduksi dengan pesisir yang menghadapnya: pantai barat Sumatera, pantai selatan Jawa dan Nusa Tenggara, serta pesisir wilayah timur seperti Maluku dan Papua merupakan kawasan yang terdepan terhadap sumber potensi tsunami. Kenali zona terdepan pada basemap, misalnya permukiman dan pelabuhan yang berimpit dengan garis pantai, lalu pikirkan urutan kesiapsiagaannya mulai dari pengenalan tanda alam, jalur evakuasi, hingga titik kumpul, tanpa menilai jangkauan gelombang karena penilaian itu memerlukan peta bahang resmi. Hubungkan dengan tata ruang: penetapan zona rawan bencana seharusnya mengarahkan fungsi pesisir sehingga kegiatan yang paling rentan tidak terpusat pada zona terdepan. Untuk pola kegempaan sumbernya, gunakan entri atlas-seismic-ring pada atlas ini, dan untuk kondisi terkini rujuk peta bahang resmi BNPB (bnpb.go.id), portal gempabumi dan InaTEWS BMKG (bmkg.go.id), serta rujukan geospasial BIG (big.go.id) sebagai acuan wilayah Indonesia.",
    "analyticalQuestions": [
        "Mengapa zona subduksi pada palung lepas pantai barat Sumatera serta selatan Jawa dan Nusa Tenggara menjadi sumber potensi tsunami bagi pesisir Indonesia?",
        "Apa makna zona terdepan (front line) bagi kesiapsiagaan masyarakat pesisir, dan langkah apa yang dapat dilakukan sebelum peringatan dini diterima?",
        "Bagaimana penetapan zona rawan bencana dalam rencana tata ruang dapat mengurangi risiko tsunami di wilayah pesisir?",
    ],
}


def iter_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from iter_strings(k)
            yield from iter_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from iter_strings(v)


def serialize(obj):
    return (json.dumps(obj, indent=1, ensure_ascii=False) + "\n").encode("utf-8")


def main():
    raw = open(PATH, "rb").read()
    data = json.loads(raw.decode("utf-8"))
    assert list(data.keys()) == ["atlas"], "top-level key harus 'atlas'"
    entries = data["atlas"]
    n_old = len(entries)
    print(f"[load] entri lama: {n_old}")

    # Deteksi parameter serialisasi yang mereproduksi file secara byte-identik.
    ensure_ascii = None
    for ea in (True, False):
        if (json.dumps(data, indent=1, ensure_ascii=ea) + "\n").encode("utf-8") == raw:
            ensure_ascii = ea
            break
    assert ensure_ascii is not None, "round trip byte gagal: format serialisasi tidak cocok"
    print(f"[roundtrip] json.dumps(indent=1, ensure_ascii={ensure_ascii}) + newline == file asli (byte identik)")

    # Referensi urutan kunci dari entri lama.
    assert all(list(e.keys()) == SCHEMA_KEYS for e in entries), "entri lama deviasi schema (cek konsistensi)"
    # Catatan: sebagian entri real-map paling awal memang tidak punya kunci
    # "overlay" pada mapStyle; entri konseptual baru wajib 4 kunci (cek di bawah).

    # Lindungi dari eksekusi ganda: gagalkan tanpa menulis jika id sudah ada.
    old_ids = [e["id"] for e in entries]
    for nid in NEW_IDS:
        assert nid not in old_ids, f"{nid} sudah ada; skrip tidak boleh dijalankan dua kali"

    new_entries = [urban_heat, tsunami_hazard]
    for e in new_entries:
        # 1) Set kunci DAN urutan kunci persis sama dengan schema.
        assert list(e.keys()) == SCHEMA_KEYS, f"{e['id']}: urutan/set kunci tidak persis"
        assert list(e["mapStyle"].keys()) == MAPSTYLE_KEYS, f"{e['id']}: urutan/set mapStyle tidak persis"
        # 2) kind & basemap hanya nilai yang diizinkan.
        assert e["kind"] in ALLOWED_KIND, f"{e['id']}: kind '{e['kind']}' tidak diizinkan"
        assert e["mapStyle"]["basemap"] in ALLOWED_BASEMAP, f"{e['id']}: basemap tidak diizinkan"
        assert e["mapStyle"]["overlay"] == "none", f"{e['id']}: overlay entri konseptual harus 'none'"
        # 3) bbox 4 angka terurut; pusat peta di dalam bbox.
        w, s, est, n = e["bbox"]
        assert w < est and s < n, f"{e['id']}: bbox tidak terurut"
        cx, cy = e["mapStyle"]["center"]
        assert w <= cx <= est and s <= cy <= n, f"{e['id']}: pusat peta di luar bbox"
        # 4) analyticalQuestions tepat 3; legend daftar 5 string konseptual.
        assert len(e["analyticalQuestions"]) == 3, f"{e['id']}: analyticalQuestions harus 3"
        assert len(e["legend"]) == 5 and all(isinstance(x, str) for x in e["legend"]), f"{e['id']}: legend harus 5 string"
        assert sum("(konseptual)" in x for x in e["legend"]) == 4, f"{e['id']}: penanda (konseptual) harus tepat 4 + 1 baris arahan"
        # 5) NOL em dash / en dash pada setiap string entri baru.
        for s_val in iter_strings(e):
            assert EM_DASH not in s_val and EN_DASH not in s_val, f"{e['id']}: ada em/en dash: {s_val[:60]!r}"
        # 6) Rujukan konten wajib (tanpa URL karangan).
        if e["id"] == "atlas-urban-heat":
            for token in ("esa-worldcover.org", "bmkg.go.id", "atlas-landcover-worldcover", "umumnya lebih hangat"):
                assert token in json.dumps(e, ensure_ascii=False), f"{e['id']}: rujukan '{token}' tidak ditemukan"
        if e["id"] == "atlas-tsunami-hazard":
            for token in ("Nomor 24 Tahun 2007", "bnpb.go.id", "InaTEWS", "Cincin Api Pasifik", "atlas-seismic-ring", "front line"):
                assert token in json.dumps(e, ensure_ascii=False), f"{e['id']}: rujukan '{token}' tidak ditemukan"

    # 7) ID unik terhadap SELURUH id lama + baru.
    all_ids = old_ids + NEW_IDS
    assert len(all_ids) == len(set(all_ids)), "duplikat id terdeteksi"

    data["atlas"] = entries + new_entries
    out = serialize(data)

    # 8) Round trip: hasil tulis harus kembali ke objek yang sama.
    assert json.loads(out.decode("utf-8")) == data, "round trip json gagal"
    # 9) 29 entri lama tetap byte-identik: serialisasi ulang 29 entri pertama
    #    hasil tulis harus sama dengan seluruh byte file asli.
    reloaded = json.loads(out.decode("utf-8"))
    old_prefix = {"atlas": reloaded["atlas"][:n_old]}
    assert serialize(old_prefix) == raw, "entri lama tidak byte-identik"
    print(f"[roundtrip] {n_old} entri lama byte-identik (serialisasi ulang == file asli)")

    with open(PATH, "wb") as f:
        f.write(out)
    print(f"[write] {len(out)} byte ditulis")

    # Validasi akhir dengan memuat ulang file.
    raw2 = open(PATH, "rb").read()
    final = json.loads(raw2.decode("utf-8"))
    final_entries = final["atlas"]
    assert len(final_entries) == n_old + 2 == 31, f"jumlah entri akhir {len(final_entries)} != 31"
    assert [e["id"] for e in final_entries[-2:]] == NEW_IDS, "2 entri baru bukan di akhir array"
    assert len([e["id"] for e in final_entries]) == len({e["id"] for e in final_entries}), "id tidak unik setelah tulis"
    em = raw2.decode("utf-8").count(EM_DASH)
    en = raw2.decode("utf-8").count(EN_DASH)
    assert em == 0 and en == 0, f"dash terdeteksi: em={em} en={en}"

    print("[final] total entri:", len(final_entries))
    for e in final_entries[-2:]:
        print(f"[final] id={e['id']} | title={e['title']} | kind={e['kind']} | basemap={e['mapStyle']['basemap']}")
    print(f"[final] em dash (U+2014) = {em}; en dash (U+2013) = {en} pada seluruh file")
    print("OK: semua validasi C-53 lulus")


if __name__ == "__main__":
    sys.exit(main())
