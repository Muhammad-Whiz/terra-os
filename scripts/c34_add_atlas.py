#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tugas C-34: menambahkan 2 entri atlas baru ke content/curated/atlas.json.

Entri baru:
  1. atlas-volcanic-soil : Tanah Vulkanik dan Pertanian Intensif di Pulau Jawa.
  2. atlas-papua-ice     : Sisa Es Puncak Jaya di Tropis.

Skrip menambahkan entri di AKHIR array tanpa menyentuh 23 entri lama,
menulis ulang file dengan indent=1 dan ensure_ascii=False, lalu memvalidasi:
  - JSON valid dan jumlah entri = 25
  - 23 entri lama byte-identik secara data (deep compare)
  - schema 15 field identik dengan entri lama (urutan persis model)
  - mapStyle 4 kunci berurutan basemap/center/zoom/overlay; overlay "none"
  - basemap hanya "osm"/"opentopomap"; kind hanya "real-map"/"hybrid-map"
  - pusat peta di dalam bbox, masuk rentang Indonesia, dan sesuai titik
    referensi yang diverifikasi; zoom sesuai spesifikasi tugas
  - ID unik untuk SELURUH array (wajib, gagal keras jika duplikat)
  - NOL em dash (U+2014) dan NOL en dash (U+2013)

Catatan desain koordinat (terverifikasi, urutan [lon, lat] sesuai skema):
  - Priangan barat: Bandung 107.61 BT 6.91 LS; Garut 107.83 BT 7.24 LS;
    pusat [107.6, -7.0] berada di dataran tinggi vulkanik di antara Bandung
    dan Garut; zoom 8.5 memuat cekungan Bandung, lembah Garut, Tasikmalaya,
    serta gugus kerucut Tangkuban Perahu, Papandayan, Galunggung, Ciremai.
  - Puncak Jaya: 137.18 BT 4.08 LS (puncak utama Pegunungan Sudirman
    sekitar 137.16 BT 4.08 LS); pusat [137.18, -4.08] tepat pada massa
    puncak; zoom 10.0 dan bbox kecil (rentang 136.8 sampai 137.6 BT,
    4.35 sampai 3.85 LS) memuat massa puncak tempat sisa gletser tropis.
  - Aturan konten: kualitatif tanpa angka statistik spesifik (tanpa luas
    gletser, tanpa tahun data); hanya menyebut arsip citra bertahun-tahun
    tersedia publik; sumber hanya bps.go.id, esa.int (WorldCover), big.go.id,
    earthobservatory.nasa.gov, usgs.gov (Landsat), basemap OpenTopoMap,
    dan rujukan antar entri atlas (atlas-volcano-morphology).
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
NEW_IDS = ["atlas-volcanic-soil", "atlas-papua-ice"]

volcanic_soil = {
    "id": "atlas-volcanic-soil",
    "title": "Tanah Vulkanik dan Pertanian Intensif di Pulau Jawa",
    "subtitle": "Keterkaitan abu vulkanik, tanah andosol dataran tinggi, dan intensitas sawah pada lereng vulkanik Jawa dibaca pada relief topografi",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [107.6, -7.0],
        "zoom": 8.5,
        "overlay": "none",
    },
    "bbox": [106.2, -7.9, 109.0, -6.1],
    "source": "Statistik penggunaan lahan BPS (bps.go.id); kelas penutup lahan cropland ESA WorldCover (esa.int); rujukan geospasial BIG (big.go.id); basemap topografi OpenTopoMap; sebaran tanah vulkanik dan intensitas sawah digambarkan konseptual untuk keperluan pembelajaran; keterkaitan morfologi kerucut dan jalur lahar lihat entri atlas-volcano-morphology pada atlas ini",
    "sourceDate": "Statistik penggunaan lahan BPS dan kelas cropland ESA WorldCover diperbarui berkala sesuai edisi yang dirujuk; basemap per tanggal akses",
    "scale": "Skala menengah pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Kerucut dan dataran tinggi vulkanik: relief berkontur rapat pada basemap topografi menandai pusat gunung api dan dataran tinggi vulkanik di sekitarnya (morfologi nyata pada basemap)",
        "Tanah andosol dataran tinggi: wilayah sejuk hasil pelapukan abu vulkanik yang menyimpan tanah vulkanik paling subur di Jawa (konseptual)",
        "Intensitas sawah: hamparan sawah pada lereng tengah, cekungan antar kerucut, dan dataran yang bersinggungan dengan permukiman pedesaan padat (konseptual)",
        "Keterkaitan kepadatan penduduk: koridor pertanian intensif pada lereng vulkanik yang sejajar dengan permukiman pedesaan padat (konseptual)",
        "Peta konsep untuk pembelajaran; rujuk statistik penggunaan lahan BPS dan kelas cropland ESA WorldCover untuk data terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); kesuburan tanah tidak terbaca langsung dari peta dua dimensi sehingga sebaran andosol dan intensitas sawah digambarkan sebagai pelengkap konseptual di atas relief nyata",
    "scientificExplanation": "Material letusan gunung api berupa abu dan sisa lava yang mengalami pelapukan menghasilkan tanah vulkanik muda, terutama andosol, yang pada dataran tinggi vulkanik Jawa termasuk tanah paling subur di Indonesia karena gembur, kaya mineral hara, dan mampu menyimpan air. Kesuburan tersebut membuat lereng tengah dan dataran antar gunung api dikeruk intensif menjadi sawah dan kebun sehingga wilayah vulkanik Jawa seperti Priangan, Kedu, dan Solo sekaligus menjadi kawasan pertanian intensif dengan permukiman pedesaan yang padat; kepadatan penduduk yang tinggi di Jawa tidak dapat dipisahkan dari daya dukung tanah vulkanik yang menopang sawah beririgasi dengan panen berulang dalam setahun. Pola tersebut terbaca pada relief: hamparan sawah menyusuri lereng dan dataran antar kerucut, sedangkan puncak berkontur rapat menjadi batas atas pemanfaatan lahan karena udara dingin dan material yang masih segar. Sebaliknya, lahar dan alur piroklastik dari puncak justru menambah material segar pada lereng bawah yang memperkaya tanah di sekitarnya, sehingga manfaat kesuburan dan risiko bencana berdampingan pada kaki gunung api. Keterkaitan bentuk kerucut, kaldera, dan jalur lahar yang menopang kesuburan tersebut dapat dibaca pada entri atlas-volcano-morphology pada atlas ini.",
    "geographicInterpretation": "Pada basemap topografi di sekitar pusat peta, telusuri dataran tinggi Priangan bagian barat dan timur dari hamparan Bandung: kerucut berkontur rapat berjajar diapit cekungan dan lembah yang menyimpan hamparan sawah serta permukiman padat, mulai dari cekungan Bandung di utara hingga lembah Garut dan Tasikmalaya di selatan. Perhatikan bahwa intensitas pemanfaatan lahan berkurang ke arah puncak yang berkontur rapat dan ke arah dataran pantai utara yang karakter tanahnya berbeda dari tanah vulkanik muda. Untuk membandingkan dengan dataran Kedu dan Solo yang lebih ke arah timur, gunakan entri atlas-volcano-morphology yang berpusat lebih ke timur pada atlas ini. Tautkan pola konseptual ini dengan data klasifikasi lahan melalui kelas cropland ESA WorldCover dan statistik penggunaan lahan BPS, lalu ingat bahwa peta ini konseptual dan bukan peta tanah resmi.",
    "analyticalQuestions": [
        "Mengapa dataran tinggi vulkanik di Jawa mampu menopang sawah intensif dan permukiman pedesaan yang padat?",
        "Bagaimana relief kerucut vulkanik membatasi perluasan lahan sawah ke arah puncak dan mengarahkan pemanfaatan lahan pada lereng?",
        "Apa manfaat memadukan basemap topografi, statistik penggunaan lahan BPS, dan kelas cropland ESA WorldCover dalam membaca keterkaitan tanah vulkanik dan pertanian?",
    ],
}

papua_ice = {
    "id": "atlas-papua-ice",
    "title": "Sisa Es Puncak Jaya di Tropis",
    "subtitle": "Gletser tropis pada Pegunungan Sudirman dan peran arsip citra satelit dalam memantau penyusutan es di daerah tropis",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [137.18, -4.08],
        "zoom": 10.0,
        "overlay": "none",
    },
    "bbox": [136.8, -4.35, 137.6, -3.85],
    "source": "Dokumentasi gletser Puncak Jaya NASA Earth Observatory (earthobservatory.nasa.gov); arsip citra satelit Landsat USGS (usgs.gov) yang tersedia publik untuk rentang bertahun-tahun; rujukan geospasial BIG (big.go.id); basemap topografi OpenTopoMap; batas sisa es digambarkan konseptual untuk keperluan pembelajaran",
    "sourceDate": "Arsip citra Landsat NASA dan USGS tersedia publik untuk rentang bertahun-tahun dan terus bertambah; dokumentasi Earth Observatory mengikuti edisi yang dirujuk; basemap per tanggal akses",
    "scale": "Skala besar pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Massa Pegunungan Sudirman: relief berkontur sangat rapat pada basemap topografi menandai puncak tertinggi di Indonesia (morfologi nyata pada basemap)",
        "Sisa gletser tropis: bungkusan es pada lembung puncak yang terlalu kecil untuk terbaca pada basemap sehingga perlu ditelusuri pada citra satelit (konseptual)",
        "Garis salju abadi tropis: batas konseptual di atasnya salju menetap tanpa mencair habis pada pegunungan tropis (konseptual)",
        "Arsip citra multi-waktu: perbandingan citra Landsat antar tahun sebagai bukti penyusutan luasan es (konseptual)",
        "Peta konsep untuk pembelajaran; rujuk dokumentasi NASA Earth Observatory dan arsip Landsat USGS untuk kondisi terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); luasan es tidak terbaca langsung dari basemap dua dimensi sehingga penelusuran perubahan gletser mengandalkan perbandingan citra satelit multi-waktu",
    "scientificExplanation": "Meskipun terletak hanya beberapa derajat di selatan garis ekuator, puncak tertinggi Pegunungan Sudirman di Papua cukup tinggi untuk menampung sisa gletser tropis yang bertahan pada lembung puncak. Gletser ini termasuk sedikit gletser tropis yang tersisa di dunia dan penyusutannya terdokumentasi oleh riset lapangan serta citra satelit yang diterbitkan NASA Earth Observatory; arsip citra Landsat dari USGS menyediakan rekaman bertahun-tahun yang tersedia publik sehingga perubahan luasan es dapat dibandingkan antar waktu tanpa bergantung pada pengukuran lapangan yang sulit dijangkau. Konsep garis salju abadi tropis menjelaskan posisi es tersebut: pada pegunungan tropis musim salju dan musim mencair hampir tidak berbeda sepanjang tahun sehingga garis salju relatif tinggi, dan hanya puncak tertinggi yang mampu mempertahankan es. Ketika udara di ketinggian puncak menghangat, garis salju naik dan es mencair lebih cepat daripada tertambat salju baru sehingga luasan gletser menyusut, sebuah perubahan yang kini paling mudah dibaca melalui perbandingan arsip citra.",
    "geographicInterpretation": "Pada basemap topografi di sekitar pusat peta, bacalah massa Pegunungan Sudirman sebagai relief paling tinggi dan berkontur paling rapat di wilayah peta: puncak utamanya bersinggungan dengan kawasan karst kapur yang tersaji sebagai lereng terjal dengan pola aliran bawah tanah. Sisa es tidak tergambar jelas pada basemap karena ukurannya kecil dan bersemayam pada lembung puncak tertentu; karena itu gunakan arsip citra Landsat di USGS dan dokumentasi NASA Earth Observatory untuk menemukan serta membandingkan sisa es antar tahun. Bandingkan arah lereng pada basemap: lembung puncak dan sisi yang lebih teduh lebih mampu menahan salju daripada sisi terpapar matahari. Ingat bahwa peta ini konseptual dan bukan pemetaan gletser resmi, lalu hubungkan penyusutan es dengan kajian perubahan iklim tropis pada skala global.",
    "analyticalQuestions": [
        "Mengapa gletser tropis hanya bertahan pada puncak tertinggi seperti Puncak Jaya meskipun terletak dekat garis ekuator?",
        "Bagaimana arsip citra Landsat bertahun-tahun membantu memantau penyusutan gletser pada wilayah yang sulit dijangkau riset lapangan?",
        "Apa keterbatasan basemap topografi dalam menampilkan es gletser dan bagaimana citra satelit multi-waktu melengkapinya?",
    ],
}

# Spesifikasi tugas: rentang zoom dan jangkauan pusat yang harus tepat
ZOOM_SPEC = {
    "atlas-volcanic-soil": (8.0, 9.0),
    "atlas-papua-ice": (9.0, 10.0),
}
CENTER_SPEC = {
    "atlas-volcanic-soil": (107.2, -7.4, 108.0, -6.6),   # kotak akurasi Priangan barat
    "atlas-papua-ice": (137.0, -4.3, 137.4, -3.9),       # kotak akurasi Puncak Jaya
}
BBOX_SPAN_SPEC = {
    "atlas-volcanic-soil": (1.5, 4.5, 1.0, 3.0),         # lon_min, lon_max, lat_min, lat_max rentang lebar
    "atlas-papua-ice": (0.3, 1.5, 0.2, 1.2),             # bbox kecil sekitar pegunungan Sudirman
}


def fail(msg):
    sys.exit(f"GAGAL: {msg}")


def dash_count(blob, codepoint):
    return blob.count(chr(codepoint))


def main():
    with open(PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, dict) or set(data.keys()) != {"atlas"}:
        fail("struktur puncak bukan dict dengan kunci tunggal 'atlas'")
    atlas = data["atlas"]
    if not isinstance(atlas, list):
        fail("nilai kunci 'atlas' bukan array")

    # Idempoten: berhenti jika dua entri terakhir sudah persis entri baru C-34
    if len(atlas) >= 2 and [e.get("id") for e in atlas[-2:]] == NEW_IDS:
        print("ENTRI C-34 SUDAH ADA DI AKHIR ARRAY: skrip berhenti tanpa menulis")
        return

    if len(atlas) != 23:
        fail(f"jumlah entri awal {len(atlas)}, diharapkan 23")

    before = copy.deepcopy(data)

    new_entries = {"atlas-volcanic-soil": volcanic_soil, "atlas-papua-ice": papua_ice}
    for nid in NEW_IDS:
        if any(e.get("id") == nid for e in atlas):
            fail(f"id {nid} sudah dipakai entri lama; id wajib unik")

    atlas.append(copy.deepcopy(volcanic_soil))
    atlas.append(copy.deepcopy(papua_ice))

    # Pra validasi sebelum menulis
    template_keys = list(before["atlas"][0].keys())
    if SCHEMA_KEYS != template_keys:
        fail("SCHEMA_KEYS skrip tidak sama dengan kunci entri pertama file")
    for e in atlas:
        if list(e.keys()) != SCHEMA_KEYS:
            fail(f"schema entri {e.get('id')} tidak identik (harus 15 field)")
        # Entri lama boleh tanpa "overlay"; urutan prefiks basemap/center/zoom wajib
        ms_keys = list(e["mapStyle"].keys())
        if ms_keys[:3] != MAPSTYLE_KEYS[:3] or (len(ms_keys) == 4 and ms_keys != MAPSTYLE_KEYS):
            fail(f"urutan kunci mapStyle entri {e.get('id')} tidak sesuai model")
        if e["mapStyle"]["basemap"] not in ALLOWED_BASEMAP:
            fail(f"basemap tidak sah pada {e['id']}")
        if e["kind"] not in ALLOWED_KIND:
            fail(f"kind tidak sah pada {e['id']}")

    # Validasi khusus dua entri baru (dua elemen terakhir array)
    for e in atlas[-2:]:
        nid = e["id"]
        if nid not in NEW_IDS:
            fail(f"entri terakhir {nid} bukan entri baru C-34")
        ms = e["mapStyle"]
        lon, lat = ms["center"]
        lon_min, lat_min, lon_max, lat_max = e["bbox"]
        if not (94.0 <= lon <= 142.0 and -12.0 <= lat <= 7.0):
            fail(f"pusat peta di luar rentang Indonesia pada {nid}")
        if not (lon_min <= lon <= lon_max and lat_min <= lat <= lat_max):
            fail(f"pusat peta di luar bbox pada {nid}")
        if ms.get("overlay") != "none":
            fail(f"entri baru {nid} wajib overlay 'none'")
        zmin, zmax = ZOOM_SPEC[nid]
        if not (zmin <= ms["zoom"] <= zmax):
            fail(f"zoom {nid} di luar rentang spesifikasi {zmin} sampai {zmax}")
        cxmin, cymin, cxmax, cymax = CENTER_SPEC[nid]
        if not (cxmin <= lon <= cxmax and cymin <= lat <= cymax):
            fail(f"pusat peta {nid} di luar kotak akurasi referensi")
        lon_span = lon_max - lon_min
        lat_span = lat_max - lat_min
        sl_min, sl_max, st_min, st_max = BBOX_SPAN_SPEC[nid]
        if not (sl_min <= lon_span <= sl_max and st_min <= lat_span <= st_max):
            fail(f"jangkauan bbox {nid} tidak masuk akal (lon {lon_span}, lat {lat_span})")

    # ID unik untuk seluruh array (wajib keras)
    ids = [e["id"] for e in atlas]
    if len(ids) != len(set(ids)):
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        fail(f"id tidak unik: {dupes}")

    payload = json.dumps(data, ensure_ascii=False, indent=1)

    # Cek dash pada entri baru dan seluruh file
    for cp, name in ((0x2014, "EM DASH"), (0x2013, "EN DASH")):
        for e in (volcanic_soil, papua_ice):
            blob = json.dumps(e, ensure_ascii=False)
            if dash_count(blob, cp) > 0:
                fail(f"{name} (U+{cp:04X}) ditemukan pada teks entri baru {e['id']}")
        if dash_count(payload, cp) > 0:
            fail(f"{name} (U+{cp:04X}) ditemukan pada isi file setelah penambahan")

    with open(PATH, "w", encoding="utf-8") as f:
        f.write(payload)
        f.write("\n")

    # Validasi pasca tulis
    with open(PATH, "r", encoding="utf-8") as f:
        reloaded = json.load(f)
    print("JSON valid")
    jumlah = len(reloaded["atlas"])
    print(f"JUMLAH ENTRI: {jumlah}")
    assert jumlah == 25, f"jumlah {jumlah} bukan 25"
    if reloaded["atlas"] == data["atlas"]:
        print("RELOAD SAMA DENGAN DATA YANG DITULIS: YA")
    else:
        fail("data yang dibaca ulang berbeda dari yang ditulis")

    old_entries = [e for e in reloaded["atlas"] if e["id"] not in NEW_IDS]
    unchanged = old_entries == before["atlas"]
    print(f"23 ENTRI LAMA TIDAK BERUBAH: {'YA' if unchanged else 'TIDAK'}")
    if not unchanged:
        fail("ada entri lama yang berubah")

    ids = [e["id"] for e in reloaded["atlas"]]
    unique = len(ids) == len(set(ids))
    print(f"ID UNIK: {'YA' if unique else 'TIDAK'}")
    if not unique:
        fail("id tidak unik setelah penulisan")

    em = sum(dash_count(json.dumps(e, ensure_ascii=False), 0x2014) for e in reloaded["atlas"])
    en = sum(dash_count(json.dumps(e, ensure_ascii=False), 0x2013) for e in reloaded["atlas"])
    for e in reloaded["atlas"][-2:]:
        nid = e["id"]
        ms = e["mapStyle"]
        print(f"{nid}: kind={e['kind']}, basemap={ms['basemap']}, center={ms['center']}, "
              f"zoom={ms['zoom']}, bbox={e['bbox']}, legend={len(e['legend'])} item, "
              f"pertanyaan={len(e['analyticalQuestions'])}")
    print(f"EM DASH: {'NOL' if em == 0 else f'ADA {em}'}")
    print(f"EN DASH: {'NOL' if en == 0 else f'ADA {en}'}")
    print("SELESAI")


if __name__ == "__main__":
    main()
