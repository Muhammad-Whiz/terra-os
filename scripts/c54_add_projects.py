#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Checkpoint C-54: append two curated projects to content/curated/projects.json.

Adds proj-walkability-osm and proj-agri-profile-bps with schema identical to
the existing entries. Validates id uniqueness, key order, rubric weights,
dataset tokens, dash-free strings, and byte-identical serialization of the
old entries before writing back.
"""

import json
import sys
from pathlib import Path

PATH = Path("/home/z/my-project/content/curated/projects.json")

EM_DASH = "\u2014"
EN_DASH = "\u2013"

WALK = {
    "id": "proj-walkability-osm",
    "title": "Profil Walkability Kota dari Jaringan Jalan OpenStreetMap",
    "category": "Urban Geography",
    "difficulty": "menengah-tinggi",
    "hours": 14,
    "problem": "Kata walkability sering dipakai dalam diskusi kota Indonesia tanpa bukti spasial yang jelas, padahal pengukurannya menuntut data trotoar, penetrasi lintasan, dan perilaku pejalan kaki yang jarang tersedia terbuka. Proyek ini membangun profil walkability yang sengaja dibatasi pada satu proksi yang dapat dihitung sendiri: kepadatan jaringan jalan dan simpul per kelurahan dari jaringan jalan OpenStreetMap. Mahasiswa belajar mengekstraksi jaringan, mengklasifikasi kelas jalan, mengagregasi statistik per kelurahan, dan yang terpenting menahan diri dari interpretasi berlebihan: panjang jalan bukan kepadatan trotoar, dan kelengkapan OSM tidak merata antarkota.",
    "context": "Pilih satu kota yang jaringan jalannya relatif lengkap pada OpenStreetMap. Jaringan jalan diekstraksi dengan kunci highway melalui Overpass Turbo (overpass-turbo.eu) atau dari ekstrak Geofabrik, lalu diklasifikasi menurut kelas jalan (mis. residential, living_street, pedestrian, footway, service, tertiary, secondary) untuk pembacaan kualitatif. Kepadatan simpul dan panjang jalan dihitung per kelurahan dengan algoritma ringkasan QGIS (mis. Statistics by Categories atau Join attributes by location (summary)) atau pendekatan buffer sederhana, dengan batas kelurahan/desa dari GADM (gadm.org) atau sumber kredibel lain. Pembahasan walkability bersifat kualitatif dan eksplisit menyebut keterbatasan proksi; proyek bukan penilaian pejalan kaki resmi.",
    "question": "Bagaimana kepadatan simpul dan panjang jalan per kelurahan di kota X menurut kelas jalan dari OSM, dan sejauh mana proksi tersebut dapat dibaca sebagai indikasi awal walkability dengan segala keterbatasannya?",
    "objectives": [
        "Mengekstraksi jaringan jalan OSM wilayah kota melalui Overpass Turbo (overpass-turbo.eu) atau ekstrak Geofabrik beserta dokumentasi tanggal unduhan dan query yang dipakai",
        "Mengklasifikasi kelas jalan berdasarkan kunci highway dan mengelompokkannya untuk pembacaan kualitatif jaringan",
        "Menghitung kepadatan simpul dan panjang jalan per kelurahan (buffer atau dasbor statistik QGIS) dengan seluruh angka berasal dari komputasi proyek sendiri",
        "Memetakan kepadatan per kelurahan dalam peta choropleth sederhana yang menonjolkan variasi antarwilayah kota",
        "Menilai kualitatif keterbatasan proksi: panjang jalan bukan kepadatan trotoar, jaringan OSM tidak lengkap merata, dan kepadatan tinggi tidak otomatis berarti ramah pejalan kaki",
        "Menyusun pembahasan walkability yang jujur terhadap sifat proksi dan batas interpretasinya",
    ],
    "skills": [
        "gis-analysis",
        "gis-query",
        "data-quality",
        "cartography",
    ],
    "prerequisites": [
        "Lab qgis-05-buffer",
        "Lab qgis-08-attributes",
    ],
    "datasets": [
        "osm",
        "gadm-id",
    ],
    "software": [
        "QGIS",
        "Browser",
    ],
    "workflow": [
        "Tentukan area kota dan jalankan query highway=* pada Overpass Turbo (overpass-turbo.eu) atau gunakan ekstrak Geofabrik; ekspor hasil ke GeoJSON/SHP dan catat tanggal unduhan serta query",
        "Unduh batas kelurahan/desa dari GADM atau sumber kredibel lain, selaraskan CRS ke UTM meter, dan periksa kesesuaian cakupan wilayah",
        "Klasifikasi kelas jalan dari kunci highway (mis. residential, living_street, pedestrian, footway, service, tertiary, secondary) dan pisahkan lapisan untuk pembacaan kualitatif",
        "Hitung panjang jalan dan jumlah simpul per kelurahan dengan algoritma ringkasan QGIS (mis. Statistics by Categories atau Join attributes by location (summary)) atau buffer sederhana; normalisasi per luas kelurahan dan pastikan seluruh angka berasal dari komputasi sendiri",
        "Susun peta choropleth kepadatan per kelurahan lengkap elemen kartografi beserta peta klasifikasi kelas jalan sebagai pendamping",
        "Nilai kualitatif keterbatasan: keterwakilan trotoar yang tidak tercakup, ketidakmerataan kelengkapan OSM antarbagian kota, dan jalan berkelas utama yang padat lalu lintas justru kurang ramah pejalan kaki",
    ],
    "methodology": "Ekstraksi jaringan jalan OSM berbasis kunci highway, klasifikasi kelas jalan, lalu agregasi statistik deskriptif per kelurahan (panjang jalan dan jumlah simpul, dinormalisasi per luas kelurahan) menggunakan algoritma ringkasan QGIS atau buffer sederhana. Proksi ini sengaja tidak diklaim sebagai ukuran walkability sesungguhnya: tidak ada data trotoar, penetrasi jalan pejalan kaki, maupun pemodelan aksesibilitas; hasil dibaca sebagai indikasi awal yang wajib disertai pembahasan keterbatasan kualitatif.",
    "limitations": "Panjang jalan dan jumlah simpul bukan ukuran trotoar, lebar jalan, kenyamanan, maupun keselamatan pejalan kaki sehingga kepadatan tinggi tidak otomatis berarti walkable; kelengkapan OSM bervariasi antarkota dan antarbagian kota (kawasan lebih padat cenderung lebih lengkap) sehingga perbandingan antarkota menyesatkan; jalan arteri berkelas utama dapat mendorong kepadatan naik justru saat keramahan pejalan kaki turun; batas kelurahan dari GADM digeneralisasi dan dapat berbeda dari batas resmi; proyek bukan penilaian walkability resmi dan tidak menggantikan survei lapangan.",
    "deliverables": [
        "Peta choropleth kepadatan simpul dan panjang jalan per kelurahan dengan legenda dan sumber data",
        "Peta klasifikasi kelas jalan wilayah kota sebagai pendamping pembacaan kualitatif",
        "Tabel statistik kepadatan per kelurahan dari komputasi sendiri",
        "Laporan pembahasan kualitatif walkability beserta keterbatasan proksi",
    ],
    "rubric": [
        {"criterion": "Ekstraksi OSM dan klasifikasi kelas jalan benar serta terdokumentasi", "weight": 25},
        {"criterion": "Perhitungan kepadatan simpul dan panjang jalan per kelurahan benar dan seluruh angka dari komputasi sendiri", "weight": 25},
        {"criterion": "Peta choropleth dan peta klasifikasi kartografis baik", "weight": 20},
        {"criterion": "Pembahasan walkability kualitatif dan jujur terhadap sifat proksi", "weight": 20},
        {"criterion": "Keterbatasan jujur dan dokumentasi rapi", "weight": 10},
    ],
    "references": [
        "OpenStreetMap (openstreetmap.org)",
        "Overpass Turbo (overpass-turbo.eu)",
        "Batas administrasi GADM (gadm.org)",
        "Dokumentasi QGIS (docs.qgis.org)",
    ],
}

AGRI = {
    "id": "proj-agri-profile-bps",
    "title": "Profil Pertanian Kota/Kabupaten dari Statistik BPS",
    "category": "Agricultural Geography",
    "difficulty": "menengah",
    "hours": 12,
    "problem": "Profil pertanian sebuah kota atau kabupaten sering dikutip mahasiswa dari ringkasan pihak lain tanpa mengetahui publikasi asalnya, definisi angkanya, dan tahun datanya. Proyek ini melatih prosedur yang jujur dari hulu ke hilir: statistik pertanian resmi (misalnya luas panen dan produksi per komoditas utama) diunduh langsung dari Badan Pusat Statistik, disusun menjadi tabel dan kartogram, dibandingkan antarkecamatan atau antarkabupaten, lalu dikaitkan secara kualitatif dengan tutupan lahan dari ESA WorldCover. Ketentuan utamanya adalah mengutip angka apa adanya: tidak ada angka yang dikarang, dan jika angka tertentu tidak dapat diakses, mahasiswa menuliskan prosedur unduhannya alih-alih mengisi kolom secara sewenang-wenang.",
    "context": "Pilih satu kota atau kabupaten dengan aktivitas pertanian menonjol, atau satu provinsi dengan beberapa kabupaten untuk perbandingan antarwilayah. Sumber statistik adalah publikasi pertanian BPS (bps.go.id), misalnya luas panen dan produksi komoditas utama seperti padi dan jagung; API BPS tersedia bagi yang ingin mengotomasi dan tata pakainya dijelaskan pada dokumentasi resmi (webapi.bps.go.id/documentation/), tetapi unduhan manual dari publikasi juga sah. Batas administrasi kecamatan/kabupaten diperoleh dari GADM (gadm.org) atau sumber kredibel lain. Tutupan lahan ESA WorldCover (esa-worldcover.org) dipakai sebagai pembanding visual kualitatif, bukan untuk menghitung ulang statistik. Seluruh angka dikutip apa adanya lengkap dengan publikasi, tahun, dan tanggal unduhan.",
    "question": "Bagaimana struktur komoditas pertanian wilayah X menurut statistik BPS pada tahun yang dipilih, bagaimana variasinya antarkecamatan atau antarkabupaten, dan sejauh mana pola tersebut dapat dikaitkan secara kualitatif dengan tutupan lahan ESA WorldCover?",
    "objectives": [
        "Mengunduh statistik pertanian (luas panen dan produksi per komoditas utama) dari bps.go.id dengan mencatat judul publikasi, tabel, tahun, dan tanggal unduhan",
        "Menyusun tabel per komoditas per unit wilayah dengan kode wilayah yang konsisten dan angka yang dikutip apa adanya",
        "Menghitung proporsi komoditas per unit wilayah dari tabel terkumpul sendiri dengan pemisahan jelas antara angka kutipan dan angka hasil hitung",
        "Menyusun kartogram (peta choropleth) komoditas utama di atas batas administrasi dengan sumber data tercantum",
        "Membandingkan struktur komoditas antarkecamatan atau antarkabupaten secara deskriptif dan berbasis peta",
        "Mengaitkan kualitatif pola komoditas dengan kelas tutupan lahan ESA WorldCover dan menuliskan keterbatasan pembacaannya",
    ],
    "skills": [
        "data-mgmt",
        "data-quality",
        "cartography",
    ],
    "prerequisites": [
        "Lab qgis-08-attributes",
    ],
    "datasets": [
        "bps",
        "gadm-id",
        "copernicus-land",
    ],
    "software": [
        "QGIS",
        "Spreadsheet",
    ],
    "workflow": [
        "Telusuri publikasi statistik pertanian wilayah pilihan di bps.go.id (misalnya luas panen dan produksi per komoditas utama); catat judul publikasi, tabel, tahun, dan tanggal unduhan; bila mengotomasi, ikuti prosedur resmi pada dokumentasi API BPS (webapi.bps.go.id/documentation/)",
        "Salin angka apa adanya ke spreadsheet dengan kode wilayah konsisten; sel yang tidak tersedia dibiarkan kosong dengan catatan, bukan ditulis nol; bila angka tertentu tidak dapat diakses, tuliskan prosedur unduhannya alih-alih mengarang",
        "Hitung proporsi komoditas per unit wilayah dari tabel terkumpul dan tandai mana angka kutipan langsung dan mana hasil hitung sendiri",
        "Unduh batas administrasi dari GADM atau sumber kredibel lain, lalu gabungkan tabel statistik ke layer batas melalui join berdasarkan kode atau nama wilayah yang cocok",
        "Susun kartogram choropleth per komoditas utama beserta tabel perbandingan struktur komoditas antarkecamatan atau antarkabupaten",
        "Tampilkan kelas tutupan lahan ESA WorldCover (esa-worldcover.org) wilayah yang sama, kaitkan kualitatif dengan pola komoditas dominan tanpa menghitung ulang statistik, dan tulis laporan keterbatasan serta atribusi sumber",
    ],
    "methodology": "Deskriptif-kualitatif: statistik pertanian resmi BPS dikumpulkan langsung dari publikasinya (atau melalui API mengikuti dokumentasi resmi), disusun ke tabel dengan kode wilayah konsisten, dipetakan menjadi kartogram choropleth, dan dibandingkan antarunit administratif. Kaitan dengan tutupan lahan ESA WorldCover bersifat pembandingan visual kualitatif, bukan korelasi terukur. Proyek bukan pemodelan produksi dan bukan analisis ekonomi kuantitatif; seluruh angka adalah kutipan dari BPS atau hasil hitung langsung dari kutipan tersebut.",
    "limitations": "Definisi, cakupan, dan unit statistik pertanian BPS bervariasi antarwilayah dan antartahun sehingga perbandingan hanya sah untuk definisi dan tahun yang sama; luas panen dan produksi tidak mencakup seluruh aktivitas pertanian (hortikultura, peternakan, dan perikanan tersedia pada publikasi berbeda); angka statistik resmi dapat direvisi sehingga tanggal unduhan wajib dicatat; kelas tutupan lahan WorldCover bukan data komoditas sehingga kaitannya dengan pola statistik bersifat indikatif visual dan tidak dapat diuji kuantitatif dalam proyek ini; batas GADM digeneralisasi dan kartogram tidak menerangkan kesuburan lahan, kelembagaan, maupun kesejahteraan petani.",
    "deliverables": [
        "Tabel statistik pertanian per komoditas per unit wilayah dengan atribusi publikasi, tahun, dan tanggal unduhan",
        "Kartogram choropleth komoditas utama dengan legenda dan sumber data",
        "Ringkasan perbandingan struktur komoditas antarkecamatan atau antarkabupaten beserta kaitan kualitatif dengan tutupan lahan WorldCover",
        "Laporan prosedur unduhan (termasuk angka yang tidak dapat diakses), keterbatasan, dan atribusi sumber",
    ],
    "rubric": [
        {"criterion": "Statistik BPS dikutip apa adanya dengan atribusi publikasi, tahun, dan tanggal unduhan lengkap", "weight": 25},
        {"criterion": "Tabel dan kartogram tersusun benar dengan pemisahan jelas antara angka kutipan dan hasil hitung", "weight": 25},
        {"criterion": "Perbandingan struktur komoditas antarunit deskriptif dan berbasis peta", "weight": 20},
        {"criterion": "Kaitan kualitatif dengan tutupan lahan WorldCover tepat dan tidak melebih-lebihkan", "weight": 20},
        {"criterion": "Prosedur unduhan, keterbatasan, dan kerapian file", "weight": 10},
    ],
    "references": [
        "Badan Pusat Statistik (bps.go.id)",
        "Dokumentasi API BPS (webapi.bps.go.id/documentation/)",
        "ESA WorldCover (esa-worldcover.org)",
        "Batas administrasi GADM (gadm.org)",
    ],
}


def iter_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, list):
        for v in obj:
            yield from iter_strings(v)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from iter_strings(v)


def main():
    raw = PATH.read_bytes()
    text = raw.decode("utf-8")
    orig = json.loads(text)

    assert list(orig.keys()) == ["projects"], "top-level key mismatch"
    old_projects = orig["projects"]
    assert len(old_projects) == 18, f"expected 18 existing entries, got {len(old_projects)}"

    # Serialization detection: current file must byte-round-trip with indent=1,
    # ensure_ascii=False, and a trailing newline.
    rt = json.dumps(orig, indent=1, ensure_ascii=False) + "\n"
    assert rt == text, "serialization settings do not byte-round-trip the original file"

    models = old_projects[-2:]
    model_keys = list(models[-1].keys())
    assert list(models[-2].keys()) == model_keys, "model entries disagree on key order"
    existing_ids = [p["id"] for p in old_projects]
    existing_tokens = {d for p in old_projects for d in p["datasets"]}
    print("model keys:", model_keys)
    print("existing dataset tokens:", sorted(existing_tokens))

    for p in (WALK, AGRI):
        pid = p["id"]
        assert list(p.keys()) == model_keys, f"{pid}: key order/set mismatch"
        assert pid not in existing_ids, f"{pid}: duplicate id"
        assert isinstance(p["hours"], int) and p["hours"] > 0
        assert len(p["rubric"]) == 5, f"{pid}: rubric must have 5 criteria"
        assert sum(r["weight"] for r in p["rubric"]) == 100, f"{pid}: rubric weights != 100"
        for r in p["rubric"]:
            assert list(r.keys()) == ["criterion", "weight"], f"{pid}: rubric key order"
        assert p["datasets"], f"{pid}: empty datasets"
        for d in p["datasets"]:
            assert d in existing_tokens, f"{pid}: dataset token {d!r} not used by existing entries"
        for s in iter_strings(p):
            assert EM_DASH not in s and EN_DASH not in s, f"{pid}: dash found in string: {s!r}"
            s.encode("ascii")  # file is pure ASCII; keep new entries consistent
    assert WALK["id"] != AGRI["id"]

    # Merge, then validate the merged structure before writing.
    merged = {"projects": old_projects + [WALK, AGRI]}
    out_text = json.dumps(merged, indent=1, ensure_ascii=False) + "\n"

    reloaded = json.loads(out_text)
    assert reloaded == merged, "JSON does not round-trip"
    ids = [p["id"] for p in reloaded["projects"]]
    assert len(ids) == len(set(ids)) == 20, "id uniqueness/count failure"
    # Byte-identical old entries: serialize the first 18 entries of the new
    # document and compare with the serialization of the original document.
    first18 = {"projects": reloaded["projects"][:18]}
    assert json.dumps(first18, indent=1, ensure_ascii=False) + "\n" == rt, \
        "old entries would not remain byte-identical"
    # Whole-document dash scan on the exact bytes to be written.
    assert EM_DASH not in out_text and EN_DASH not in out_text, "dash in output bytes"

    PATH.write_bytes(out_text.encode("utf-8"))
    print("written:", PATH)

    # Final validation by reloading from disk.
    final = json.loads(PATH.read_bytes().decode("utf-8"))
    assert len(final["projects"]) == 20
    new_entries = final["projects"][-2:]
    print("total projects:", len(final["projects"]))
    for p in new_entries:
        assert list(p.keys()) == model_keys
        assert sum(r["weight"] for r in p["rubric"]) == 100
        print("new:", p["id"], "|", p["title"])
    final_text = PATH.read_bytes().decode("utf-8")
    assert EM_DASH not in final_text and EN_DASH not in final_text
    print("dash scan on final file: clean (no em dash, no en dash)")
    print("old entries byte-identical: yes")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print("VALIDATION FAILED:", exc, file=sys.stderr)
        sys.exit(1)
