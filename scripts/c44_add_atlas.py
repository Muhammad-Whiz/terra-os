#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tugas C-44: menambahkan 2 entri atlas konseptual ke content/curated/atlas.json.

Entri baru:
  1. atlas-remote-sensing : Penginderaan Jauh dan Citra Satelit Indonesia.
  2. atlas-geothermal     : Potensi Panas Bumi Indonesia pada Busur Vulkanik.

Skrip menambahkan entri di AKHIR array tanpa menyentuh 27 entri lama,
menulis ulang file dengan indent=1 dan newline akhir (format byte identik
dengan file saat ini, diverifikasi round trip byte), lalu memvalidasi:
  - JSON valid dan jumlah entri = 29
  - 27 entri lama byte-identik (serialisasi ulang 27 entri pertama == file asli)
  - schema 15 field identik dengan entri lama (set kunci DAN urutan persis)
  - mapStyle 4 kunci berurutan basemap/center/zoom/overlay; overlay "none"
  - basemap hanya "osm"/"opentopomap"; kind hanya "real-map"/"hybrid-map"
  - bbox 4 angka terurut barat/selatan/timur/utara; pusat peta di dalam bbox
  - ID unik untuk SELURUH array (gagal keras jika duplikat)
  - NOL em dash (U+2014) dan NOL en dash (U+2013) pada setiap string entri baru
    dan pada seluruh file
  - analyticalQuestions tepat 3 butir; legend daftar 5 string konseptual

Aturan konten: kualitatif tanpa angka statistik (kecuali resolusi 10 m
Sentinel-2 dan 30 m Landsat yang termuat pada dokumentasi publik program);
sumber hanya lembaga/program nyata (Copernicus dataspace.copernicus.eu,
USGS earthexplorer.usgs.gov, ESA WorldCover esa-worldcover.org, ESDM
esdm.go.id, BIG big.go.id) dan basemap OpenStreetMap/OpenTopoMap.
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
NEW_IDS = ["atlas-remote-sensing", "atlas-geothermal"]
EM_DASH = "\u2014"
EN_DASH = "\u2013"

remote_sensing = {
    "id": "atlas-remote-sensing",
    "title": "Penginderaan Jauh dan Citra Satelit Indonesia",
    "subtitle": "Konsep band spektral serta resolusi spasial, spektral, dan temporal dengan contoh program citra terbuka Sentinel-2 dan Landsat dibaca pada basemap nasional",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [117.5, -2.2],
        "zoom": 4.4,
        "overlay": "none",
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Program citra satelit terbuka Copernicus Sentinel-2 Uni Eropa (dataspace.copernicus.eu); arsip citra Landsat USGS (earthexplorer.usgs.gov); kelas tutupan lahan ESA WorldCover (esa-worldcover.org); rujukan geospasial BIG (big.go.id); basemap OpenStreetMap contributors (openstreetmap.org); ilustrasi konsep band dan resolusi digambarkan konseptual untuk keperluan pembelajaran; keterkaitan kelas tutupan lahan lihat entri atlas-landcover-worldcover pada atlas ini",
    "sourceDate": "Arsip citra Sentinel-2 dan Landsat tersedia publik dan terus bertambah sampai tanggal akses; kelas tutupan lahan ESA WorldCover diperbarui berkala sesuai edisi yang dirujuk; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Band spektral: rekaman pantulan permukaan bumi oleh sensor satelit pada pita panjang gelombang tertentu, mulai dari cahaya tampak hingga inframerah (konseptual)",
        "Resolusi spasial: ukuran piksel pada citra; Sentinel-2 menawarkan resolusi 10 m untuk band terbanyak dan Landsat 30 m menurut dokumentasi publik program (konseptual)",
        "Resolusi spektral dan temporal: jumlah band yang direkam sensor serta frekuensi satelit mengulas ulang wilayah yang sama (konseptual)",
        "Kelas tutupan lahan: hasil klasifikasi citra satelit yang menghubungkan piksel dengan kelas lahan sebagaimana peta ESA WorldCover (konseptual)",
        "Peta konsep untuk pembelajaran; rujuk arsip Sentinel-2 Copernicus, arsip Landsat USGS, dan kelas tutupan lahan ESA WorldCover untuk citra dan data terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); band, resolusi, dan waktu ulasan citra tidak terbaca langsung dari basemap sehingga konsep penginderaan jauh digambarkan sebagai pelengkap konseptual",
    "scientificExplanation": "Penginderaan jauh adalah teknik merekam objek di permukaan bumi tanpa kontak langsung dengan menggunakan sensor yang menangkap pantulan atau pancaran gelombang elektromagnetik, dan citra satelit merupakan salah satu hasilnya yang tersusun dari piksel pada band tertentu. Band adalah pita panjang gelombang yang direkam secara terpisah, misalnya cahaya tampak biru, hijau, dan merah, serta inframerah dekat dan inframerah gelombang pendek; vegetasi yang sehat memantulkan inframerah dekat dengan kuat sehingga kombinasi band membantu membedakan hutan, sawah, badan air, dan lahan terbangun. Kualitas informasi yang dapat dibaca dari citra ditentukan oleh tiga resolusi utama: resolusi spasial yaitu ukuran piksel yang menentukan objek terkecil yang dapat dibedakan, resolusi spektral yaitu jumlah dan lebar band yang direkam sensor, serta resolusi temporal yaitu frekuensi satelit mengulas ulang wilayah yang sama. Menurut dokumentasi publik programnya, Sentinel-2 dari program Copernicus Uni Eropa menawarkan resolusi spasial 10 m untuk band terbanyak dan diakses melalui dataspace.copernicus.eu, sedangkan satelit Landsat yang dikelola USGS menyediakan arsip panjang dengan resolusi 30 m dan diakses melalui earthexplorer.usgs.gov. Arsip terbuka kedua program tersebut memungkinkan perbandingan kondisi permukaan bumi antar waktu tanpa biaya citra, dan hasil klasifikasi citra semacam ini mendasari peta tutupan lahan seperti ESA WorldCover yang keterkaitannya dapat dibaca pada entri atlas-landcover-worldcover pada atlas ini. Peta ini menggambarkan konsep penginderaan jauh secara konseptual pada basemap nyata, bukan tampilan citra satelit terukur.",
    "geographicInterpretation": "Baca peta nasional ini dengan mengaitkan konsep citra pada basemap: pilih wilayah yang dikenal, misalnya hamparan sawah di Jawa, hutan di Kalimantan, atau kawasan kota, lalu bayangkan bagaimana objek tersebut tampil pada band yang berbeda, mulai dari kombinasi cahaya tampak hingga kombinasi dengan inframerah dekat yang membuat vegetasi tampak menyala. Perhatikan keterkaitan resolusi dengan objek yang dapat dibaca: piksel 10 m pada band terbanyak Sentinel-2 cukup untuk membedakan blok sawah dan jaringan jalan, sedangkan piksel 30 m Landsat lebih sesuai untuk pola luas seperti hutan dan badan air, sementara ulasan temporal yang berulang memungkinkan pemantauan musim tanam, kekeringan, serta perubahan tutupan lahan antar waktu. Untuk menghubungkan konsep ini dengan peta hasil klasifikasi, gunakan entri atlas-landcover-worldcover pada atlas ini, dan untuk berlatih dengan citra sesungguhnya unduh gratis dari arsip Sentinel-2 Copernicus (dataspace.copernicus.eu) serta Landsat USGS (earthexplorer.usgs.gov). Ingat bahwa peta ini konseptual dan bukan citra satelit, lalu gunakan rujukan geospasial BIG (big.go.id) sebagai acuan wilayah Indonesia.",
    "analyticalQuestions": [
        "Mengapa vegetasi yang sehat tampak jelas berbeda pada band inframerah dekat dibandingkan pada cahaya tampak?",
        "Apa perbedaan resolusi spasial, spektral, dan temporal, dan bagaimana ketiganya bersama menentukan jenis informasi yang dapat dibaca dari citra satelit?",
        "Bagaimana arsip citra terbuka Sentinel-2 dan Landsat dapat dimanfaatkan untuk memantau perubahan tutupan lahan di wilayah tempat tinggal Anda?",
    ],
}

geothermal = {
    "id": "atlas-geothermal",
    "title": "Potensi Panas Bumi Indonesia pada Busur Vulkanik",
    "subtitle": "Zona panas bumi, sistem hidrotermal, dan manifestasi permukaan pada busur vulkanik serta hubungannya dengan pertemuan lempeng dan magmatisme dibaca pada relief topografi",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [112.0, -5.0],
        "zoom": 4.4,
        "overlay": "none",
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Kebijakan dan data panas bumi Kementerian Energi dan Sumber Daya Mineral (esdm.go.id); rujukan geospasial Badan Informasi Geospasial (big.go.id); basemap topografi OpenTopoMap; sebaran zona panas bumi digambarkan konseptual untuk keperluan pembelajaran; keterkaitan morfologi kerucut dan kaldera lihat entri atlas-volcano-morphology pada atlas ini",
    "sourceDate": "Kebijakan dan data panas bumi ESDM diperbarui berkala sesuai edisi yang dirujuk; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Busur vulkanik: rangkaian kerucut berkontur rapat pada basemap topografi dari Sumatera, Jawa, dan Nusa Tenggara hingga Sulawesi dan Maluku menandai zona panas bumi utama (morfologi nyata pada basemap)",
        "Zona panas bumi: wilayah dengan sumber panas dari magma dan batuan panas di bawah permukaan yang menandai potensi sistem hidrotermal (konseptual)",
        "Sistem hidrotermal: air hujan yang meresap melalui retakan, terpanaskan oleh batuan panas, dan tersimpan pada lapisan pembawa uap serta air panas (konseptual)",
        "Manifestasi permukaan: mata air panas, fumarola, lapangan uap, dan kolam lumpur sebagai petunjuk keberadaan sistem panas bumi di bawah permukaan (konseptual)",
        "Peta konsep untuk pembelajaran; rujuk kebijakan dan data panas bumi ESDM untuk kondisi terkini",
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); sistem panas bumi tidak terbaca langsung dari basemap dua dimensi sehingga sebaran zona panas bumi digambarkan sebagai pelengkap konseptual di atas relief nyata",
    "scientificExplanation": "Panas bumi adalah energi panas yang tersimpan di bawah permukaan bumi dan pada Indonesia bersumber dari aktivitas magmatik pada busur vulkanik. Posisi Indonesia pada pertemuan lempeng, dengan lempeng Indo-Australia yang menyubduksi ke bawah lempeng Eurasia di sisi barat dan selatan serta interaksi lempeng di wilayah timur, membentuk rangkaian busur magmatik yang membentang dari Sumatera, Jawa, dan Nusa Tenggara hingga Sulawesi dan Maluku; pada kedalaman busur tersebut magma yang naik memanaskan batuan sekitarnya menjadi sumber panas yang besar dan menetap. Air hujan yang meresap melalui retakan dan celah batuan terpanaskan oleh batuan panas tersebut, lalu naik kembali dan tersimpan pada lapisan pembawa uap serta air panas di antara lapisan kedap air sehingga membentuk sistem hidrotermal; sebagian air panas yang mencapai permukaan muncul sebagai manifestasi berupa mata air panas, fumarola, lapangan uap, dan kolam lumpur yang menandai keberadaan sistem di bawahnya. Oleh karena itu sebaran potensi panas bumi Indonesia mengikuti busur vulkanik pada Cincin Api Pasifik, dengan zona utama pada massa gunung api Sumatera, Jawa, dan Nusa Tenggara serta gugusan vulkanik Sulawesi dan Maluku. Kementerian Energi dan Sumber Daya Mineral (esdm.go.id) menetapkan kebijakan dan data panas bumi, sedangkan rujukan geospasial BIG (big.go.id) menjadi acuan wilayah Indonesia. Keterkaitan bentuk kerucut, kaldera, dan jalur lahar yang menandai zona tersebut dapat dibaca pada entri atlas-volcano-morphology pada atlas ini; peta ini menggambarkan zona panas bumi secara konseptual pada basemap nyata, bukan peta potensi panas bumi resmi.",
    "geographicInterpretation": "Baca peta nasional ini dengan menelusuri busur vulkanik pada basemap topografi: rangkaian kerucut berkontur rapat yang berjajar sepanjang Sumatera, menyambung melalui Selat Sunda ke Jawa, lalu berlanjut ke Nusa Tenggara, ditambah gugusan vulkanik di Sulawesi dan Maluku yang asal lempengnya berbeda. Perhatikan bahwa zona panas bumi yang digambarkan konseptual berhimpit dengan busur tersebut karena sumber panasnya berasal dari magmatisme di kedalaman, sedangkan wilayah yang jauh dari busur, seperti dataran luas Kalimantan yang tidak memiliki gunung api muda, jarang menampung sistem hidrotermal vulkanik. Hubungkan manifestasi permukaan dengan relief: mata air panas dan lapangan uap umumnya muncul pada lereng serta kaki gunung api tempat retakan menemui permukaan. Untuk membaca morfologi kerucut, kaldera, dan jalur lahar yang menandai zona ini secara lebih rinci, gunakan entri atlas-volcano-morphology pada atlas ini. Ingat bahwa peta ini konseptual dan bukan peta potensi panas bumi resmi; untuk kebijakan dan data panas bumi terkini rujuk Kementerian ESDM (esdm.go.id), dan gunakan rujukan geospasial BIG (big.go.id) sebagai acuan wilayah Indonesia.",
    "analyticalQuestions": [
        "Mengapa sebaran potensi panas bumi Indonesia mengikuti busur vulkanik dari Sumatera hingga Nusa Tenggara dan tidak tersebar merata?",
        "Bagaimana rangkaian dari resapan air hujan, pemanasan di kedalaman, hingga manifestasi permukaan menjelaskan terbentuknya sistem hidrotermal?",
        "Apa manfaat memadukan relief topografi, sebaran gunung api, dan data kebijakan ESDM dalam membaca potensi panas bumi suatu wilayah?",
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


def serialize(obj, ensure_ascii):
    return (json.dumps(obj, indent=1, ensure_ascii=ensure_ascii) + "\n").encode("utf-8")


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
        if serialize(data, ea) == raw:
            ensure_ascii = ea
            break
    assert ensure_ascii is not None, "round trip byte gagal: format serialisasi tidak cocok"
    print(f"[roundtrip] json.dumps(indent=1, ensure_ascii={ensure_ascii}) + newline == file asli (byte identik)")

    # Referensi urutan kunci dari entri lama.
    assert all(list(e.keys()) == SCHEMA_KEYS for e in entries), "entri lama deviasi schema (cek konsistensi)"
    # Catatan: sebagian entri real-map paling awal memang tidak punya kunci
    # "overlay" pada mapStyle; entri konseptual baru wajib 4 kunci (cek di bawah).

    new_entries = [remote_sensing, geothermal]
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
        assert sum("(konseptual)" in x for x in e["legend"]) >= 3, f"{e['id']}: penanda (konseptual) kurang"
        # 5) NOL em dash / en dash pada setiap string entri baru.
        for s_val in iter_strings(e):
            assert EM_DASH not in s_val and EN_DASH not in s_val, f"{e['id']}: ada em/en dash: {s_val[:60]!r}"

    # 6) ID unik terhadap SELURUH id lama + baru.
    all_ids = [e["id"] for e in entries] + NEW_IDS
    assert len(all_ids) == len(set(all_ids)), "duplikat id terdeteksi"
    for nid in NEW_IDS:
        assert nid not in [e["id"] for e in entries], f"{nid} sudah ada di entri lama"

    data["atlas"] = entries + new_entries
    out = serialize(data, ensure_ascii)

    # 7) Round trip: hasil tulis harus kembali ke objek yang sama.
    assert json.loads(out.decode("utf-8")) == data, "round trip json gagal"
    # 8) 27 entri lama tetap byte-identik: serialisasi ulang 27 entri pertama
    #    hasil tulis harus sama dengan seluruh byte file asli.
    reloaded = json.loads(out.decode("utf-8"))
    old_prefix = {"atlas": reloaded["atlas"][:n_old]}
    assert serialize(old_prefix, ensure_ascii) == raw, "entri lama tidak byte-identik"
    print(f"[roundtrip] {n_old} entri lama byte-identik (serialisasi ulang == file asli)")

    with open(PATH, "wb") as f:
        f.write(out)
    print(f"[write] {len(out)} byte ditulis")

    # Validasi akhir dengan memuat ulang file.
    raw2 = open(PATH, "rb").read()
    final = json.loads(raw2.decode("utf-8"))
    final_entries = final["atlas"]
    assert len(final_entries) == n_old + 2 == 29, f"jumlah entri akhir {len(final_entries)} != 29"
    assert [e["id"] for e in final_entries[-2:]] == NEW_IDS, "2 entri baru bukan di akhir array"
    assert len([e["id"] for e in final_entries]) == len({e["id"] for e in final_entries}), "id tidak unik setelah tulis"
    em = raw2.decode("utf-8").count(EM_DASH)
    en = raw2.decode("utf-8").count(EN_DASH)
    assert em == 0 and en == 0, f"dash terdeteksi: em={em} en={en}"

    print("[final] total entri:", len(final_entries))
    for e in final_entries[-2:]:
        print(f"[final] id={e['id']} | title={e['title']} | kind={e['kind']} | basemap={e['mapStyle']['basemap']}")
    print(f"[final] em dash (U+2014) = {em}; en dash (U+2013) = {en} pada seluruh file")
    print("OK: semua validasi C-44 lulus")


if __name__ == "__main__":
    sys.exit(main())
