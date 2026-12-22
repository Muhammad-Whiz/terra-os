#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tugas C-29: menambahkan 2 entri atlas baru ke content/curated/atlas.json.

Entri baru:
  1. atlas-volcanoes     : Gunung Berapi Aktif Indonesia dan Morfologi Risiko.
  2. atlas-monsoon-rain  : Pola Hujan Monsun Indonesia.

Skrip menambahkan entri di AKHIR array tanpa menyentuh 21 entri lama,
menulis ulang file dengan indent=1 dan ensure_ascii=False, lalu memvalidasi:
  - JSON valid dan jumlah entri = 23
  - 21 entri lama byte-identik secara data (deep compare)
  - schema 15 field identik dengan entri lama
  - basemap hanya "osm"/"opentopomap"; kind hanya "real-map"/"hybrid-map";
    overlay "none"; zoom dalam rentang model (4 sampai 11)
  - pusat peta dalam bbox dan masuk rentang Indonesia
  - NOL em dash (U+2014) dan NOL en dash (U+2013)

Catatan desain koordinat (terverifikasi, urutan [lon, lat] sesuai skema):
  - Merapi 7.54 LS 110.45 BT; Merbabu 7.45 LS 110.08 BT; pusat [110.0, -7.3]
    berada pada gugus Merapi/Merbabu di Jawa Tengah; zoom 9.0 memuat kerucut
    Sindoro, Sumbing, Merbabu, Merapi, Ungaran dalam satu layar lebar.
  - Pusat nasional [118.0, -2.5] berada di perairan antara Kalimantan dan
    Sulawesi, konsisten dengan pusat peta nasional entri lama (117.5, -2.2);
    zoom 4.4 mengikuti rentang entri nasional (4.0 sampai 5.0).
  - Aturan konten: kualitatif tanpa jumlah gunung api spesifik dan tanpa angka
    curah hujan mm; sumber hanya BMKG, magma.esdm.go.id / vsi.esdm.go.id
    (PVMBG Badan Geologi), BNPB, big.go.id, dan rujukan antar entri atlas.

PERINGATAN YANG DIKETAHUI: id "atlas-volcanoes" sudah dipakai entri lama
(indeks 8, kind "real-map"). Spesifikasi tugas C-29 meminta id persis ini,
penambahan di akhir array, jumlah akhir 23, dan larangan mengubah entri lama,
sehingga skrip tetap menambahkan entri baru dan hanya mencetak peringatan
duplikasi (tidak digunakan sebagai penentu pemilihan entri di UI selama id
masih duplikat).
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
ALLOWED_BASEMAP = {"osm", "opentopomap"}
ALLOWED_KIND = {"real-map", "hybrid-map"}
NEW_IDS = ["atlas-volcanoes", "atlas-monsoon-rain"]

volcanoes = {
    "id": "atlas-volcanoes",
    "title": "Gunung Berapi Aktif Indonesia dan Morfologi Risiko",
    "subtitle": "Busur magmatik, morfologi kerucut dan kaldera, serta zona rawan bencana gunung api dibaca pada relief topografi",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [110.0, -7.3],
        "zoom": 9.0,
        "overlay": "none",
    },
    "bbox": [109.4, -7.9, 111.3, -6.6],
    "source": "Status aktivitas dan rekomendasi PVMBG Badan Geologi melalui MAGMA Indonesia (magma.esdm.go.id) dan portal VSI (vsi.esdm.go.id); zonasi Peta Rawan Bencana Gunung Api (PVA) PVMBG; informasi kesiapsiagaan BNPB (bnpb.go.id); rujukan geospasial BIG (big.go.id); basemap topografi OpenTopoMap; morfologi risiko digambarkan konseptual untuk keperluan pembelajaran; keterkaitan lingkar seismik lihat entri atlas-seismic-ring pada atlas ini",
    "sourceDate": "Status aktivitas, rekomendasi, dan zonasi PVA PVMBG/Badan Geologi diperbarui berkala; informasi kesiapsiagaan BNPB sesuai edisi yang dirujuk; basemap per tanggal akses",
    "scale": "Skala menengah pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Kerucut stratovulkan: puncak dan lereng berkontur rapat terbaca pada basemap topografi (morfologi nyata pada basemap)",
        "Kaldera dan kompleks vulkanik: cekungan luas berdinding curam yang terbaca pada relief (morfologi nyata pada basemap)",
        "Alur radiasi piroklastik dan jalur lahar: jalur dari puncak menuruni lembah drainase radial ke kaki gunung (konseptual)",
        "Zona rawan bencana gunung api: gugusan zona kemaslahatan (Kem) dan zona bahaya (B) pada PVA di lereng dan kaki gunung api (konseptual)",
        "Peta konsep untuk pembelajaran; rujuk status aktivitas MAGMA Indonesia dan PVA resmi PVMBG untuk kondisi terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); ketinggian dan kedalaman morfologi tidak terbaca langsung dari peta dua dimensi sehingga kontur pada basemap topografi menjadi kunci interpretasi",
    "scientificExplanation": "Indonesia berada pada Cincin Api Pasifik tempat lempeng-lempeng bertumbukan: lempeng Indo-Australia menyubduksi ke bawah lempeng Eurasia membentuk busur magmatik Sunda, sedangkan interaksi lempeng Pasifik dan lempeng-lempeng laut di bagian timur membentuk busur magmatik lain di Maluku dan Sulawesi. Busur magmatik ini membentang dari Sumatera, Jawa, dan Nusa Tenggara hingga Maluku dan Sulawesi serta menampung puluhan gunung api aktif yang kegiatannya dipantau PVMBG Badan Geologi melalui MAGMA Indonesia (magma.esdm.go.id) dan portal VSI (vsi.esdm.go.id). Morfologi gunung api aktif umumnya berupa kerucut stratovulkan dengan pola drainase radial: alur yang berhulu di puncak menjadi jalur turunnya awan panas radiasi piroklastik dan lahar menuju kaki gunung, sementara depresi kaldera hasil letusan besar membentuk cekungan luas berdinding curam. PVMBG menerbitkan Peta Rawan Bencana Gunung Api (PVA) yang membedakan zona kemaslahatan (Kem) untuk kehidupan masyarakat dan zona bahaya (B) untuk radiasi piroklastik dan lahar; batas zona mengikuti morfologi kerucut dan arah lembah sehingga bentuknya tidak berupa lingkaran sederhana. BNPB (bnpb.go.id) menerjemahkan zonasi tersebut menjadi kesiapsiagaan dan tanggap darurat. Keterkaitan bencana geologi lintas entri dapat dibaca pada atlas-seismic-ring yang memetakan gempa pada lingkar seismik yang sama.",
    "geographicInterpretation": "Pada basemap topografi di sekitar pusat peta, bacalah pasangan Merbabu dan Merapi sebagai dua morfologi yang berdekatan: kerucut Merbabu tampak halus tanpa aktivitas terkini, sedangkan kerucut Merapi lebih muda dan aktif dengan puncak yang terpotong lembah lahar. Perhatikan pola drainase radial pada lereng: sungai berhulu di puncak menyayat kerucut dan menjadi jalur yang menghubungkan zona bahaya di lereng atas dengan permukiman di kaki gunung, sehingga kota di dataran sebelah selatan tumbuh tepat pada jalur lembah tersebut. Bandingkan kerucut yang masih utuh dengan depresi kaldera yang lebih lebar untuk melihat bahwa batas zona rawan mengikuti arah lembah dan morfologi, bukan jarak lurus dari puncak. Gunakan status aktivitas MAGMA Indonesia untuk menautkan morfologi yang terbaca dengan tingkat kegiatan vulkanik terkini, dan ingat bahwa peta ini konseptual, bukan PVA resmi.",
    "analyticalQuestions": [
        "Mengapa alur radiasi piroklastik dan lahar mengikuti pola drainase radial pada morfologi kerucut?",
        "Bagaimana perbedaan morfologi kerucut dan kaldera mengubah bentuk zona rawan bencana antar gunung api?",
        "Apa perbedaan peran PVMBG (status aktivitas dan PVA) dan BNPB (kesiapsiagaan dan tanggap darurat), dan mengapa keduanya harus dibaca bersama?",
    ],
}

monsoon_rain = {
    "id": "atlas-monsoon-rain",
    "title": "Pola Hujan Monsun Indonesia",
    "subtitle": "Pola muson, ekuator, dan lokal beserta pergeseran puncak hujan menurut klimatologi BMKG",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [118.0, -2.5],
        "zoom": 4.4,
        "overlay": "none",
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Klasifikasi pola musiman, zona musim, dan prakiraan musiman BMKG (bmkg.go.id); basemap OpenStreetMap contributors (openstreetmap.org); pola musiman digambarkan konseptual untuk keperluan pembelajaran",
    "sourceDate": "Zona musim dan prakiraan musiman BMKG diperbarui berkala; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Pola muson: puncak hujan sekitar Desember hingga Februari dan kemarau sekitar Juni hingga Agustus pada Indonesia bagian selatan dan tengah (konseptual)",
        "Pola ekuator: dua puncak hujan sekitar peralihan musim tanpa kemarau tegas pada wilayah berdekatan dengan garis ekuator (konseptual)",
        "Pola lokal: ritme hujan ditentukan kondisi setempat sehingga bergeser dari ritme muson (konseptual)",
        "Pergeseran musim: monsun barat Desember hingga Februari dan monsun timur Juni hingga Agustus (konseptual)",
        "Peta konsep untuk pembelajaran; rujuk zona musim dan prakiraan musiman BMKG untuk kondisi terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); curah hujan tidak terbaca langsung dari basemap sehingga pola musiman digambarkan sebagai pelengkap konseptual",
    "scientificExplanation": "Pola hujan Indonesia diatur oleh sistem monsun Asia dan Australia: arah angin yang membawa kelembapan membalik dua kali dalam setahun mengikuti pergeseran pusat tekanan antara Benua Asia dan Benua Australia. Pada musim barat sekitar Desember hingga Februari, angin monsun barat membawa uap air dari Asia sehingga puncak hujan menyelimuti Indonesia bagian selatan dan tengah; pada musim timur sekitar Juni hingga Agustus, angin dari Australia yang relatif kering membawa wilayah selatan memasuki kemarau sementara sebagian wilayah timur justru mencapai puncak hujannya. Wilayah yang berdekatan dengan garis ekuator mengalami pola ekuator: pita konvergensi tropis melewati wilayah ini dua kali dalam setahun sehingga puncak hujan muncul dua kali tanpa kemarau yang tegas. Wilayah lain yang ritmenya ditentukan kondisi setempat membentuk pola lokal yang bergeser dari ritme muson. BMKG (bmkg.go.id) memetakan keterbagian pola musiman menjadi zona musim dan menerbitkan prakiraan musiman; peta ini menggambarkan pola tersebut secara konseptual pada basemap nyata, bukan peta curah hujan terukur.",
    "geographicInterpretation": "Baca peta nasional ini dengan membandingkan tiga kelompok wilayah pada basemap: Jawa, Bali, dan Nusa Tenggara yang mengikuti ritme muson dengan puncak hujan sekitar Desember hingga Februari dan kemarau sekitar Juni hingga Agustus; Sumatera bagian timur dan Kalimantan yang berdekatan dengan ekuator sehingga basah hampir sepanjang tahun dengan dua puncak hujan; serta wilayah timur seperti sebagian Maluku yang puncak hujannya bergeser ketika wilayah selatan berkemarau. Tanyakan mengapa pola bergeser mengikuti lintang dan posisi terhadap ekuator, lalu hubungkan dengan musim tanam dan risiko bencana hidrometeorologi: puncak hujan monsun menandai periode banjir dan tanah longsor di wilayah selatan, sementara kemarau menandai periode kekeringan dan kebakaran hutan serta lahan. Rujuk zona musim dan prakiraan musiman BMKG untuk menautkan pola konseptual ini dengan kondisi tahun berjalan.",
    "analyticalQuestions": [
        "Mengapa wilayah yang berdekatan dengan ekuator tidak mengenal kemarau tegas sebagaimana Indonesia bagian selatan?",
        "Bagaimana pembalikan arah angin antara monsun barat dan monsun timur menggeser puncak hujan antarwilayah?",
        "Apa konsekuensi perbedaan pola musiman terhadap kalender tanam dan kesiapsiagaan banjir, kekeringan, dan kebakaran hutan serta lahan di tiap wilayah?",
    ],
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
    if len(atlas) != 21:
        fail(f"jumlah entri awal {len(atlas)}, diharapkan 21")

    before = copy.deepcopy(data)

    # Idempoten: berhenti jika dua entri terakhir sudah persis entri baru C-29
    if len(atlas) >= 2 and [e.get("id") for e in atlas[-2:]] == NEW_IDS:
        print("ENTRI C-29 SUDAH ADA DI AKHIR ARRAY: skrip berhenti tanpa menulis")
        return

    atlas.append(copy.deepcopy(volcanoes))
    atlas.append(copy.deepcopy(monsoon_rain))

    # Pra validasi sebelum menulis
    template_keys = list(before["atlas"][0].keys())
    if SCHEMA_KEYS != template_keys:
        fail("SCHEMA_KEYS skrip tidak sama dengan kunci entri pertama file")
    for e in atlas:
        if list(e.keys()) != SCHEMA_KEYS:
            fail(f"schema entri {e.get('id')} tidak identik (harus 15 field)")
        if e["mapStyle"]["basemap"] not in ALLOWED_BASEMAP:
            fail(f"basemap tidak sah pada {e['id']}")
        if e["kind"] not in ALLOWED_KIND:
            fail(f"kind tidak sah pada {e['id']}")

    # Pusat, bbox, zoom, dan overlay "none" divalidasi khusus untuk entri baru
    # (entri lama memiliki variasi overlay dan cakupan global yang sah)
    # Validasi menyasar dua elemen TERAKHIR array agar id "atlas-volcanoes" yang
    # baru ditambahkan tidak tertukar dengan entri lama ber-id sama di indeks 8.
    spesifikasi_zoom = {"atlas-volcanoes": (8.0, 9.0), "atlas-monsoon-rain": (4.0, 5.0)}
    for e in atlas[-2:]:
        nid = e["id"]
        if nid not in NEW_IDS:
            fail(f"entri terakhir {nid} bukan entri baru C-29")
        ms = e["mapStyle"]
        lon, lat = ms["center"]
        lon_min, lat_min, lon_max, lat_max = e["bbox"]
        if not (94.0 <= lon <= 142.0 and -12.0 <= lat <= 7.0):
            fail(f"pusat peta di luar rentang Indonesia pada {nid}")
        if not (lon_min <= lon <= lon_max and lat_min <= lat <= lat_max):
            fail(f"pusat peta di luar bbox pada {nid}")
        if not (4.0 <= ms["zoom"] <= 11.0):
            fail(f"zoom di luar rentang model pada {nid}")
        zmin, zmax = spesifikasi_zoom[nid]
        if not (zmin <= ms["zoom"] <= zmax):
            fail(f"zoom {nid} di luar rentang spesifikasi {zmin} sampai {zmax}")
        if ms.get("overlay") != "none":
            fail(f"entri baru {nid} wajib overlay 'none'")

    payload = json.dumps(data, ensure_ascii=False, indent=1)

    # Cek dash pada entri baru dan seluruh file
    for cp, name in ((0x2014, "EM DASH"), (0x2013, "EN DASH")):
        for e in (volcanoes, monsoon_rain):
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
    assert jumlah == 23, f"jumlah {jumlah} bukan 23"
    if reloaded["atlas"] == data["atlas"]:
        print("RELOAD SAMA DENGAN DATA YANG DITULIS: YA")
    else:
        fail("data yang dibaca ulang berbeda dari yang ditulis")

    old_entries = [e for e in reloaded["atlas"] if e not in (volcanoes, monsoon_rain)]
    unchanged = old_entries == before["atlas"]
    print(f"21 ENTRI LAMA TIDAK BERUBAH: {'YA' if unchanged else 'TIDAK'}")
    if not unchanged:
        fail("ada entri lama yang berubah")

    ids = [e["id"] for e in reloaded["atlas"]]
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        for d in dupes:
            idxs = [i for i, x in enumerate(ids) if x == d]
            print(f"PERINGATAN: id '{d}' duplikat pada indeks {idxs}; "
                  "entri lama tetap dipertahankan sesuai spesifikasi C-29")
    else:
        print("ID UNIK: YA")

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
