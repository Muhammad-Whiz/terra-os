#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tugas C-24: menambahkan 2 entri atlas baru ke content/curated/atlas.json.

Entri baru:
  1. atlas-coastal-flood  : Banjir pesisir utara Jawa (rob dan penurunan muka tanah).
  2. atlas-urban-fringe   : Alih fungsi lahan di pinggiran kota.

Skrip menambahkan entri di AKHIR array tanpa menyentuh 19 entri lama,
menulis ulang file dengan indent=1 dan ensure_ascii=False, lalu memvalidasi:
  - JSON valid dan jumlah entri = 21
  - 19 entri lama byte-identik secara data (deep compare)
  - schema 15 field identik dengan entri lama
  - basemap hanya "osm"/"opentopomap"; kind hanya "real-map"/"hybrid-map"
  - NOL em dash (U+2014) dan NOL en dash (U+2013)
Skrip idempoten: jika entri sudah ada, proses berhenti tanpa menulis.
"""

import copy
import json
import os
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
ALLOWED_BASEMAP = {"osm", "opentopomap"}
ALLOWED_KIND = {"real-map", "hybrid-map"}
NEW_IDS = ["atlas-coastal-flood", "atlas-urban-fringe"]

# Koordinat terverifikasi: Semarang 6 deg 58 menit LS, 110 deg 25 menit BT
# dibulatkan menjadi -6.9, 110.4 (tugas C-24). Zoom 8.0 sehingga satu layar
# pada perangkat berlayar lebar membentang dari pesisir Jakarta hingga Demak.
coastal_flood = {
    "id": "atlas-coastal-flood",
    "title": "Banjir Pesisir Utara Jawa: Rob dan Penurunan Muka Tanah",
    "subtitle": "Peta konseptual kesehatan pesisir utara Jawa: dataran rendah, rob, dan penurunan muka tanah",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [110.4, -6.9],
        "zoom": 8.0,
        "overlay": "none",
    },
    "bbox": [106.3, -7.5, 111.5, -5.6],
    "source": "Informasi pasang surut dan potensi rob BMKG (bmkg.go.id); proyek tanggul laut, pintu air, dan normalisasi sungai Kementerian PUPR (pu.go.id); statistik wilayah BPS (bps.go.id); basemap OpenStreetMap contributors (openstreetmap.org); pola pesisir terdampak digambarkan konseptual untuk keperluan pembelajaran",
    "sourceDate": "Informasi pasang surut dan rob BMKG diperbarui berkala; proyek tanggul dan normalisasi PUPR sesuai edisi yang dirujuk; basemap per tanggal akses",
    "scale": "Skala menengah pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Dataran rendah pesisir utara Jawa: kawasan kacang yang berdekatan dengan garis pantai (konseptual)",
        "Pesisir dengan rob terdokumentasi: genangan pasang tertinggi yang masuk ke permukiman (konseptual)",
        "Penurunan muka tanah: terdokumentasi kualitatif di sejumlah pesisir utara Jawa, tanpa angka laju (konseptual)",
        "Sarana pesisir: tanggul laut, tanggul jalan, pintu air, dan normalisasi sungai (konseptual sesuai praktik PUPR)",
        "Peta konsep untuk pembelajaran; rujuk informasi rob BMKG dan dokumen proyek PUPR untuk kondisi terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); kedalaman dan tinggi genangan tidak terbaca langsung dari peta dua dimensi",
    "scientificExplanation": "Banjir rob pada pesisir utara Jawa muncul dari pertemuan tiga proses: pasang tertinggi yang didorong masuk ke daratan, dataran alluvial rendah yang padat dibangun, dan penurunan muka tanah yang terdokumentasi di sejumlah pesisir utara Jawa, antara lain Jakarta, Pekalongan, Semarang, dan Demak. Penurunan muka tanah menurunkan ketinggian relatif permukiman terhadap muka laut sehingga pasang yang dahulu tertahan kini lebih mudah meluap; sedimentasi muara dan penyempitan kanal drainase kota memperberat genangan. BMKG memantau pasang surut dan menyediakan informasi rob (bmkg.go.id), sedangkan Kementerian PUPR menangani tanggul laut, pintu air, dan normalisasi sungai (pu.go.id); statistik wilayah BPS melengkapi gambaran kepadatan pesisir. Peta ini menyandingkan pola umum pesisir terdampak secara konseptual pada basemap nyata untuk keperluan pembelajaran, bukan peta genangan resmi.",
    "geographicInterpretation": "Baca pesisir utara Jawa sebagai dataran rendah yang nyaris sejajar dengan muka laut: pada basemap, permukiman, tambak, dan industri menumpuk hingga ke garis pantai, sementara sungai pendek dengan hulu yang jauh memusatkan aliran pada muara kota. Perhatikan bahwa kawasan terbangun menumpuk hingga tepi air di Jakarta, Pekalongan, Semarang, dan Demak; tanggul jalan, tanggul tambak, dan pintu air menjadi pembatas genangan yang rapuh. Bandingkan kota pesisir dengan bagian selatan yang lebih tinggi: rob jarang menjalar jauh naik ke lereng sehingga batas dataran rendah menjadi batas risiko. Gunakan informasi pasang BMKG untuk menghubungkan peta ini dengan waktu kejadian rob pada musim pasang tertinggi.",
    "analyticalQuestions": [
        "Mengapa rob semakin terasa pada permukiman yang berdiri di dataran alluvial rendah pesisir utara Jawa?",
        "Bagaimana penurunan muka tanah yang terdokumentasi mengubah efektivitas tanggul, pintu air, dan drainase kota pesisir?",
        "Apa perbedaan peran BMKG (data pasang surut) dan Kementerian PUPR (tanggul dan normalisasi) dalam penanganan rob, dan mengapa keduanya harus dibaca bersama?",
    ],
}

# Koordinat terverifikasi: titik [107.0, -6.4] berada pada kawasan pinggiran
# timur Jakarta (celah Depok, Bekasi, dan Cikarang) yang benar-benar merupakan
# zona transisi sawah dan kawasan terbangun; zoom 9.5 memperlihatkan rumpun
# perumahan di sela petakan sawah (tugas C-24, rentang zoom 8 sampai 11).
urban_fringe = {
    "id": "atlas-urban-fringe",
    "title": "Alih Fungsi Lahan di Pinggiran Kota",
    "subtitle": "Konversi sawah menjadi kawasan terbangun pada pinggiran kota besar, dibaca dari kelas penutupan lahan",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [107.0, -6.4],
        "zoom": 9.5,
        "overlay": "none",
    },
    "bbox": [106.5, -7.1, 107.9, -5.85],
    "source": "Kelas Cropland dan Built-up ESA WorldCover 10 m/2021 (esa-worldcover.org); citra Sentinel Copernicus (copernicus.eu); statistik penggunaan lahan BPS (bps.go.id); basemap OpenStreetMap contributors (openstreetmap.org); pola alih fungsi digambarkan konseptual untuk keperluan pembelajaran",
    "sourceDate": "ESA WorldCover versi 2021; statistik penggunaan lahan BPS sesuai edisi yang dirujuk; basemap per tanggal akses",
    "scale": "Skala menengah-lokal pada zoom awal; resolusi asli data referensi 10 meter; skala berubah mengikuti zoom",
    "legend": [
        "Kelas Cropland: sawah dan lahan tanaman pada pinggiran kota (kelas ESA WorldCover)",
        "Kelas Built-up: permukiman, perumahan baru, dan kawasan industri (kelas ESA WorldCover)",
        "Rumpun konversi: perumahan yang melompat di dalam petakan sawah tersisa (konseptual)",
        "Pola pinggiran: kawasan terbangun menyambung mengikuti jalan dan pasar, sawah tersisa di sela rumpun (konseptual)",
        "Kategori menggambarkan pola umum tahun 2021, bukan izin lahan resmi; rujuk statistik penggunaan lahan BPS dan RTRW daerah",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); berhati-hatilah membandingkan luas kelas penutupan lahan pada lintang berjauhan karena distorsi area",
    "scientificExplanation": "Alih fungsi lahan di pinggiran kota besar Indonesia umumnya bergerak dari sawah dan lahan pertanian menuju perumahan dan kawasan terbangun. Sawah dataran alluvial diminati karena rata, mudah dibangun, dan berdekatan dengan jaringan jalan sehingga harga lahan naik cepat ketika kota tumbuh; perumahan baru lalu muncul sebagai rumpun yang melompat (leapfrog) di antara petakan sawah yang tersisa. Citra satelit membaca perubahan ini melalui kelas penutupan lahan: pada ESA WorldCover 10 m/2021 (esa-worldcover.org), kelas Cropland menandai sawah dan lahan tanaman sedangkan kelas Built-up menandai permukiman dan infrastruktur; perbandingan citra multi tanggal memperlihatkan rumpun baru kelas Built-up yang menyerang ke dalam kelas Cropland. Statistik penggunaan lahan BPS (bps.go.id) melengkapi potret citra dengan luas per wilayah administratif. Perlu diingat, WorldCover merupakan potret satu tahun yang dihasilkan klasifikasi pembelajaran mesin sehingga tutupan campuran dapat tertukar; interpretasi alih fungsi tetap memerlukan pemeriksaan lapangan dan dokumen RTRW daerah.",
    "geographicInterpretation": "Perhatikan pinggiran Jakarta pada basemap: rumpun perumahan dengan pola jalan kisi-kisi tumbuh di sela petakan sawah di Depok, Bekasi, Cikarang, hingga koridor Karawang, sementara pegunungan selatan membatasi perluasan di arah Bogor. Bandingkan tekstur kelas Cropland yang mengikuti petakan sawah dengan kelas Built-up yang mengikuti jalan dan pasar; retakan built-up kecil di dalam sawah hari ini adalah kandidat konversi berikutnya. Tanyakan siapa yang diuntungkan dan siapa yang dirugikan: petani yang menjual lahan, pengembang, pembeli rumah, dan kota yang kehilangan sawah berfungsi resapan di pinggirannya.",
    "analyticalQuestions": [
        "Mengapa konversi lahan memilih sawah dataran rendah alih-alih lahan berlereng di pinggiran kota?",
        "Bagaimana kelas Built-up dan Cropland ESA WorldCover dipakai untuk membaca alih fungsi lahan, dan apa keterbatasan potret satu tahun?",
        "Apa konsekuensi penyusutan sawah pinggiran kota terhadap fungsi resapan air dan ketahanan pangan wilayah?",
    ],
}


def main():
    with open(PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    atlas = data["atlas"]

    if not isinstance(data, dict) or "atlas" not in data:
        sys.exit("GAGAL: struktur puncak bukan dict dengan kunci 'atlas'")
    existing_ids = {e["id"] for e in atlas}
    if any(nid in existing_ids for nid in NEW_IDS):
        print("ENTRI BARU SUDAH ADA: skrip berhenti tanpa menulis ulang file")
        return
    if len(atlas) != 19:
        sys.exit(f"GAGAL: jumlah entri awal {len(atlas)}, diharapkan 19")

    before = copy.deepcopy(data)
    atlas.append(coastal_flood)
    atlas.append(urban_fringe)

    # Pra validasi sebelum menulis
    template_keys = list(before["atlas"][0].keys())
    for e in atlas:
        if list(e.keys()) != SCHEMA_KEYS or SCHEMA_KEYS != template_keys:
            sys.exit(f"GAGAL: schema entri {e.get('id')} tidak identik dengan template")
        ms = e["mapStyle"]
        if ms["basemap"] not in ALLOWED_BASEMAP:
            sys.exit(f"GAGAL: basemap tidak sah pada {e['id']}")
        if e["kind"] not in ALLOWED_KIND:
            sys.exit(f"GAGAL: kind tidak sah pada {e['id']}")

    payload = json.dumps(data, ensure_ascii=False, indent=1)
    for cp, name in ((0x2014, "EM DASH"), (0x2013, "EN DASH")):
        for e in (coastal_flood, urban_fringe):
            blob = json.dumps(e, ensure_ascii=False)
            if chr(cp) in blob:
                sys.exit(f"GAGAL: {name} (U+{cp:04X}) ditemukan pada teks entri baru {e['id']}")

    with open(PATH, "w", encoding="utf-8") as f:
        f.write(payload)
        f.write("\n")

    # Validasi pasca tulis
    with open(PATH, "r", encoding="utf-8") as f:
        reloaded = json.load(f)
    print("JSON valid")
    print(f"JUMLAH ENTRI: {len(reloaded['atlas'])}")
    if reloaded["atlas"] == data["atlas"]:
        print("RELOAD SAMA DENGAN DATA YANG DITULIS: YA")
    else:
        sys.exit("GAGAL: data yang dibaca ulang berbeda dari yang ditulis")

    old_entries = [e for e in reloaded["atlas"] if e["id"] not in NEW_IDS]
    print(f"19 ENTRI LAMA TIDAK BERUBAH: {'YA' if old_entries == before['atlas'] else 'TIDAK'}")

    em = sum(json.dumps(e, ensure_ascii=False).count(chr(0x2014)) for e in reloaded["atlas"])
    en = sum(json.dumps(e, ensure_ascii=False).count(chr(0x2013)) for e in reloaded["atlas"])
    for nid in NEW_IDS:
        e = next(x for x in reloaded["atlas"] if x["id"] == nid)
        ms = e["mapStyle"]
        print(f"{nid}: kind={e['kind']}, basemap={ms['basemap']}, center={ms['center']}, zoom={ms['zoom']}, bbox={e['bbox']}, legend={len(e['legend'])} item, pertanyaan={len(e['analyticalQuestions'])}")
    print(f"EM DASH: {'NOL' if em == 0 else f'ADA {em}'}")
    print(f"EN DASH: {'NOL' if en == 0 else f'ADA {en}'}")
    print("SELESAI")


if __name__ == "__main__":
    main()
