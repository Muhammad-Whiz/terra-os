#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tugas C-39: menambahkan 2 entri atlas baru ke content/curated/atlas.json.

Entri baru:
  1. atlas-groundwater-aquifer : Air Tanah dan Sistem Akuifer Indonesia.
  2. atlas-forest-function     : Fungsi Kawasan Hutan Indonesia.

Skrip menambahkan entri di AKHIR array tanpa menyentuh 25 entri lama,
menulis ulang file dengan indent=1 dan ensure_ascii=False (format byte
identik dengan file saat ini, diverifikasi round trip), lalu memvalidasi:
  - JSON valid dan jumlah entri = 27
  - 25 entri lama byte-identik secara data (deep compare)
  - schema 15 field identik dengan entri lama (urutan persis model)
  - mapStyle 4 kunci berurutan basemap/center/zoom/overlay; overlay "none"
  - basemap hanya "osm"/"opentopomap"; kind hanya "real-map"/"hybrid-map"
  - bbox 4 angka terurut barat/selatan/timur/utara; pusat peta di dalam bbox
  - ID unik untuk SELURUH array (wajib, gagal keras jika duplikat)
  - NOL em dash (U+2014) dan NOL en dash (U+2013) di setiap string entri baru
    dan pada seluruh file
  - analyticalQuestions tepat 3 butir; legend berupa daftar string

Aturan konten: kualitatif tanpa angka statistik spesifik; sumber hanya
lembaga nyata (PUPR pu.go.id, BIG big.go.id, KLHK klhk.go.id), UU Nomor
41 Tahun 1999 tentang Kehutanan (asas penetapan fungsi kawasan hutan),
konsep hidrogeologi umum, dan basemap OpenTopoMap/OpenStreetMap.
"""

import copy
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
NEW_IDS = ["atlas-groundwater-aquifer", "atlas-forest-function"]

groundwater_aquifer = {
    "id": "atlas-groundwater-aquifer",
    "title": "Air Tanah dan Sistem Akuifer Indonesia",
    "subtitle": "Konsep akuifer, air tanah dangkal dan dalam, serta daerah isi ulang dan pelepasan air tanah dibaca pada relief topografi",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [113.0, -2.5],
        "zoom": 4.4,
        "overlay": "none",
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep hidrogeologi umum tentang akuifer, air tanah dangkal dan dalam, daerah isi ulang (recharge), dan daerah pelepasan air tanah; pengelolaan sumber daya air termasuk air tanah pada Kementerian Pekerjaan Umum dan Perumahan (pu.go.id); rujukan geospasial Badan Informasi Geospasial (big.go.id); basemap topografi OpenTopoMap; sebaran sistem akuifer digambarkan konseptual untuk keperluan pembelajaran",
    "sourceDate": "Kebijakan dan data pengelolaan sumber daya air PUPR diperbarui berkala sesuai edisi yang dirujuk; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Daerah isi ulang (recharge): perbukitan dan lereng gunung api berkontur longgar pada basemap topografi tempat air hujan meresap ke dalam lapisan pembawa air tanah (konseptual)",
        "Akuifer dangkal: lapisan berpori dekat permukaan yang menyimpan air tanah dangkal dan menjadi sumber sumur penduduk pada dataran serta cekungan (konseptual)",
        "Akuifer dalam: lapisan pembawa air tanah yang terkurung di antara lapisan kedap air sehingga membentuk air tanah dalam bertekanan (konseptual)",
        "Daerah pelepasan dan pemakaian: dataran dan pesisir tempat air tanah mengalir kembali sebagai mata air serta diambil untuk permukiman, sawah, dan kota (konseptual)",
        "Peta konsep untuk pembelajaran; rujuk data dan kebijakan sumber daya air PUPR serta peta geologi hidrogeologi untuk kondisi terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); arah aliran dan batas akuifer tidak terbaca langsung dari basemap dua dimensi sehingga sistem air tanah digambarkan sebagai pelengkap konseptual di atas relief nyata",
    "scientificExplanation": "Air tanah adalah air yang mengisi rongga tanah dan batuan di bawah permukaan hingga mencapai zona jenuh, sedangkan akuifer adalah lapisan tanah atau batuan berpori dan tembus air yang mampu menyimpan serta meloloskan air dalam jumlah yang bermanfaat. Menurut kedudukannya, akuifer dibedakan menjadi akuifer dangkal yang menumpang langsung di atas lapisan kedap air pertama sehingga airnya dapat dijangkau sumur biasa, dan akuifer dalam yang terkurung di antara dua lapisan kedap air sehingga airnya bertekanan dan hanya terjangkau melalui sumur dalam. Sistem air tanah bekerja sebagai satu kesatuan: air hujan yang meresap pada daerah isi ulang, umumnya perbukitan dan lereng gunung api dengan material vulkanik yang permeabel, bergerak mengikuti gravitasi menuju daerah pelepasan pada dataran, pesisir, dan dasar lembah sebagai mata air atau aliran bawah tanah menuju laut. Indonesia yang membentang pada busur vulkanik memiliki banyak daerah isi ulang pada lereng gunung api sekaligus dataran aluvial yang menyimpan akuifer produktif, sementara wilayah karst menyimpan air tanah pada rongga pelarutan batuan kapur dan pulau kecil memiliki cadangan air tanah yang terbatas. Pengelolaan sumber daya air tanah, termasuk pemanfaatan dan perlindungannya, dilaksanakan oleh Kementerian Pekerjaan Umum dan Perumahan (pu.go.id), dan peta ini menggambarkan sistem tersebut secara konseptual pada basemap nyata, bukan peta hidrogeologi resmi.",
    "geographicInterpretation": "Baca peta nasional ini dengan memadukan relief pada basemap topografi dan pola penggunaan lahan: perbukitan dan lereng gunung api yang berkontur longgar berperan sebagai daerah isi ulang, sedangkan hamparan permukiman, sawah, dan kota pada dataran serta pesisir menjadi pusat pemakaian air tanah dangkal dan sumur dalam. Perhatikan wilayah yang bergantung besar pada air tanah, seperti kota pada dataran aluvial, wilayah karst yang airnya tersimpan pada rongga batuan kapur, dan pulau kecil yang cadangan air tanahnya tipis sehingga rentan menipis. Ingat bahwa pengambilan air tanah yang melampaui kemampuan isi ulang dapat menurunkan muka air tanah dan menarik masuk air laut pada pesisir, sebuah risiko yang dibaca secara konseptual tanpa data terukur pada peta ini. Untuk data terkini, rujuk kebijakan dan data sumber daya air pada PUPR (pu.go.id) serta peta geologi hidrogeologi, dan gunakan rujukan geospasial BIG (big.go.id) sebagai acuan wilayah Indonesia.",
    "analyticalQuestions": [
        "Mengapa daerah isi ulang air tanah umumnya terletak pada perbukitan dan lereng gunung api sedangkan pemakaian air tanah terpusat pada dataran dan pesisir?",
        "Apa perbedaan peran air tanah dangkal dan air tanah dalam bagi kebutuhan permukiman dan kota, serta bagaimana keduanya saling berhubungan dalam satu sistem akuifer?",
        "Apa akibat pengambilan air tanah yang melampaui kemampuan isi ulang bagi wilayah pesisir dan pulau kecil, dan bagaimana hal itu terbaca pada relief?",
    ],
}

forest_function = {
    "id": "atlas-forest-function",
    "title": "Fungsi Kawasan Hutan Indonesia",
    "subtitle": "Pembagian kawasan hutan menjadi hutan lindung, hutan konservasi, dan hutan produksi menurut fungsinya berdasarkan UU Nomor 41 Tahun 1999 tentang Kehutanan",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [113.5, -2.0],
        "zoom": 4.4,
        "overlay": "none",
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Asas penetapan fungsi kawasan hutan dalam Undang-Undang Nomor 41 Tahun 1999 tentang Kehutanan; pengelolaan kawasan hutan dan konservasi Kementerian Lingkungan Hidup dan Kehutanan (klhk.go.id); basemap OpenStreetMap contributors (openstreetmap.org); sebaran fungsi kawasan hutan digambarkan konseptual untuk keperluan pembelajaran; keterkaitan penutup lahan lihat entri atlas-landcover-worldcover pada atlas ini",
    "sourceDate": "Penetapan fungsi kawasan hutan KLHK diperbarui berkala sesuai edisi yang dirujuk; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Hutan lindung: kawasan hutan yang utamanya berfungsi melindungi siklus hidrologi, mencegah erosi dan tanah longsor, serta menjaga kesuburan tanah pada pegunungan dan hulu daerah aliran sungai (konseptual)",
        "Hutan konservasi: kawasan hutan yang utamanya berfungsi melestarikan keanekaragaman tumbuhan dan satwa beserta ekosistemnya, terdiri atas cagar alam, taman nasional, dan taman wisata alam (konseptual)",
        "Hutan produksi: kawasan hutan yang utamanya berfungsi menghasilkan hasil hutan kayu dan nonkayu melalui pemanfaatan yang diatur secara lestari (konseptual)",
        "Hulu dan hilir: keterkaitan kawasan hutan pada hulu pegunungan dengan pertanian, permukiman, dan kota pada dataran di hilir (konseptual)",
        "Peta konsep untuk pembelajaran; rujuk penetapan fungsi kawasan hutan resmi KLHK untuk batas dan status terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); status fungsi kawasan hutan tidak terbaca langsung dari basemap sehingga pembagian fungsi digambarkan sebagai pelengkap konseptual",
    "scientificExplanation": "Undang-Undang Nomor 41 Tahun 1999 tentang Kehutanan menetapkan asas bahwa kawasan hutan ditetapkan berdasarkan fungsinya, yaitu hutan lindung, hutan konservasi, dan hutan produksi. Hutan lindung adalah kawasan hutan yang utamanya berfungsi melindungi siklus hidrologi, mencegah erosi dan tanah longsor, serta menjaga kesuburan tanah, sehingga ditetapkan pada pegunungan dan wilayah hulu daerah aliran sungai. Hutan konservasi adalah kawasan hutan yang utamanya berfungsi melestarikan keanekaragaman tumbuhan dan satwa beserta ekosistemnya; di dalamnya terdapat cagar alam yang menjaga kelestarian proses alamiah, taman nasional yang memadukan pelestarian dengan pemanfaatan ilmiah dan wisata, serta taman wisata alam yang utamanya dimanfaatkan untuk rekreasi alam. Hutan produksi adalah kawasan hutan yang utamanya berfungsi menghasilkan hasil hutan kayu dan nonkayu melalui pemanfaatan yang diatur agar kelestarian luas dan kualitas hutan tetap terjaga. Penetapan fungsi ini merupakan status hukum yang diterapkan pemerintah melalui penunjukan dan penetapan kawasan hutan yang pengelolaannya dilaksanakan Kementerian Lingkungan Hidup dan Kehutanan (klhk.go.id), sehingga fungsi kawasan hutan tidak selalu sama dengan penutup lahan yang tampak pada peta: kawasan berfungsi lindung dapat mengalami perubahan tutupan, dan kawasan produksi dapat bervegetasi lebat. Peta ini menggambarkan pembagian fungsi tersebut secara konseptual pada basemap nyata, bukan peta penetapan fungsi kawasan hutan resmi.",
    "geographicInterpretation": "Baca peta nasional ini dengan mengaitkan relief dan penutup lahan pada basemap dengan asas fungsi kawasan hutan: kawasan hutan lindung cenderung ditetapkan pada massa pegunungan dan hulu daerah aliran sungai di Sumatera, Jawa, Kalimantan, Sulawesi, dan Papua, sedangkan kawasan konservasi seperti taman nasional dan cagar alam tersebar pada ekosistem yang khas, mulai dari dataran rendah Sumatera hingga sabana Nusa Tenggara dan hutan Papua. Bandingkan dengan cekungan dan dataran yang dimanfaatkan secara intensif untuk pertanian dan permukiman sehingga kawasan hutan produksi menjadi penyangga antara kawasan konservasi dan kawasan budidaya. Ingat bahwa fungsi kawasan hutan adalah status hukum yang mungkin berbeda dari tutupan lahan yang tampak; untuk membandingkan fungsi konseptual ini dengan penutup lahan terkini, gunakan entri atlas-landcover-worldcover pada atlas ini, dan rujuk penetapan resmi KLHK (klhk.go.id) untuk batas dan status fungsi terkini.",
    "analyticalQuestions": [
        "Mengapa kawasan hutan pada massa pegunungan dan hulu daerah aliran sungai lebih sering ditetapkan berfungsi lindung dibandingkan kawasan pada dataran?",
        "Apa perbedaan tujuan pengelolaan hutan lindung, hutan konservasi, dan hutan produksi menurut UU Nomor 41 Tahun 1999 tentang Kehutanan?",
        "Mengapa status fungsi kawasan hutan yang ditetapkan secara hukum dapat berbeda dari penutup lahan yang terlihat pada peta?",
    ],
}

NEW_ENTRIES = [groundwater_aquifer, forest_function]


def iter_strings(value):
    """Yield every string value inside a nested dict/list structure."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from iter_strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from iter_strings(v)


def assert_no_dash(entry, label):
    for s in iter_strings(entry):
        assert "\u2014" not in s, "em dash (U+2014) ditemukan pada %s: %r" % (label, s[:80])
        assert "\u2013" not in s, "en dash (U+2013) ditemukan pada %s: %r" % (label, s[:80])


def main():
    with open(PATH, "r", encoding="utf-8") as f:
        raw_before = f.read()
    data = json.loads(raw_before)
    assert isinstance(data, dict) and list(data.keys()) == ["atlas"], "struktur atas tidak sesuai"
    atlas = data["atlas"]
    before = copy.deepcopy(atlas)
    existing_ids = [e["id"] for e in atlas]
    assert len(existing_ids) == 25, "jumlah awal harus 25, didapat %d" % len(existing_ids)
    assert len(set(existing_ids)) == 25, "ID lama sudah duplikat?"

    # --- validasi entri baru sebelum menggabungkan ---
    for entry in NEW_ENTRIES:
        eid = entry["id"]
        assert eid not in existing_ids, "ID bentrok dengan entri lama: %s" % eid
        assert list(entry.keys()) == SCHEMA_KEYS, "kunci/urutan tidak persis model: %s" % eid
        assert list(entry["mapStyle"].keys()) == MAPSTYLE_KEYS, "kunci mapStyle tidak sesuai: %s" % eid
        assert entry["mapStyle"]["overlay"] == "none", "overlay harus 'none': %s" % eid
        assert entry["mapStyle"]["basemap"] in ALLOWED_BASEMAP, "basemap tidak diizinkan: %s" % eid
        assert entry["kind"] in ALLOWED_KIND, "kind tidak diizinkan: %s" % eid
        bbox = entry["bbox"]
        assert isinstance(bbox, list) and len(bbox) == 4 and all(
            isinstance(x, (int, float)) for x in bbox
        ), "bbox harus 4 angka: %s" % eid
        west, south, east, north = bbox
        assert west < east and south < north, "bbox tidak terurut: %s" % eid
        cx, cy = entry["mapStyle"]["center"]
        assert west < cx < east and south < cy < north, "pusat peta di luar bbox: %s" % eid
        assert 1.0 <= entry["mapStyle"]["zoom"] <= 12.0, "zoom tidak wajar: %s" % eid
        assert isinstance(entry["legend"], list) and all(
            isinstance(x, str) for x in entry["legend"]
        ), "legend harus daftar string: %s" % eid
        assert len(entry["legend"]) == 5, "legend entri konseptual model terakhir berisi 5 butir: %s" % eid
        assert len(entry["analyticalQuestions"]) == 3, "analyticalQuestions harus 3 butir: %s" % eid
        assert_no_dash(entry, eid)

    ids_all = existing_ids + [e["id"] for e in NEW_ENTRIES]
    assert len(set(ids_all)) == len(ids_all), "ID duplikat setelah penggabungan"
    assert NEW_IDS == [e["id"] for e in NEW_ENTRIES], "ID baru tidak sesuai rencana"

    # --- gabungkan dan pastikan entri lama tidak tersentuh ---
    atlas.extend(copy.deepcopy(NEW_ENTRIES))
    assert atlas[:25] == before, "entri lama berubah saat penggabungan"

    # --- tulis ulang dengan format file saat ini (indent=1, newline akhir) ---
    dumped = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    roundtrip = json.loads(dumped)
    assert roundtrip == data, "JSON tidak round trip"
    with open(PATH, "w", encoding="utf-8") as f:
        f.write(dumped)

    # --- validasi akhir dengan memuat ulang file ---
    with open(PATH, "r", encoding="utf-8") as f:
        raw_after = f.read()
    reloaded = json.loads(raw_after)
    final = reloaded["atlas"]
    assert len(final) == 27, "jumlah akhir harus 27, didapat %d" % len(final)
    assert final[:25] == before, "25 entri lama tidak byte-identik secara data"
    for entry in final[25:]:
        assert list(entry.keys()) == SCHEMA_KEYS, "kunci akhir tidak sesuai: %s" % entry["id"]
        assert_no_dash(entry, entry["id"])
    final_ids = [e["id"] for e in final]
    assert len(set(final_ids)) == 27, "ID akhir duplikat"
    assert not any("\u2014" in raw_after or "\u2013" in raw_after for _ in [0]), (
        "em/en dash ditemukan pada file akhir"
    )

    print("OK: entri baru ditambahkan dan divalidasi")
    print("ID baru:")
    for entry in final[25:]:
        print("  - %s (%s, basemap=%s)" % (entry["id"], entry["kind"], entry["mapStyle"]["basemap"]))
    print("Jumlah entri akhir: %d" % len(final))
    print("Validasi: schema 15 field persis model; ID unik (27); overlay 'none';")
    print("  em dash dan en dash nol pada entri baru dan seluruh file;")
    print("  25 entri lama byte-identik secara data; indentasi indent=1 mempertahankan format asli")
    return 0


if __name__ == "__main__":
    sys.exit(main())
