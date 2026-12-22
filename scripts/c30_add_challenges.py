# -*- coding: utf-8 -*-
"""C-30: tambah Tantangan 9 dan Tantangan 10 ke content/curated/challenges.json.

Tantangan baru:
1. chal-hydromet-risk       : Kartografi Risiko Bencana Hidrometeorologi
2. chal-waste-green-space   : Tata Kelola Sampah dan Ruang Terbuka Hijau Kota

Skrip ini membaca challenges.json, memastikan skema 100 persen identik dengan
entri model (chal-food-security dan chal-air-quality-city), menambahkan dua
tantangan di akhir array "challenges", menulis ulang berkas dengan indent=1
dan ensure_ascii=False, lalu memvalidasi: json.load ulang, jumlah wajib 10,
penomoran "Tantangan 9/10" konsisten dengan pola, delapan tantangan lama tidak
berubah, serta pemeriksaan em dash (U+2014) dan en dash (U+2013).
"""

import json
import os
import re
import sys

PATH = "/home/z/my-project/content/curated/challenges.json"

# ---------------------------------------------------------------------------
# Tantangan 9: Kartografi Risiko Bencana Hidrometeorologi
# ---------------------------------------------------------------------------

TANTANGAN_9 = {
    "id": "chal-hydromet-risk",
    "title": "Tantangan 9: Kartografi Risiko Bencana Hidrometeorologi",
    "context": "Satu kabupaten/kota atau sub DAS pilihan Anda yang memiliki riwayat banjir atau tanah longsor, misalnya dataran banjir di sekitar sungai besar, kawasan lereng vulkanik, atau wilayah perbukitan dengan curah hujan tinggi.",
    "problem": "Banjir dan tanah longsor merupakan bencana yang paling sering terjadi di Indonesia dan termasuk kelompok bencana hidrometeorologi, sehingga pertimbangannya menjadi bagian penting penataan ruang sebagaimana diatur dalam UU 26/2007 tentang Penataan Ruang. Susun peta risiko sederhana dengan mengombinasikan konteks curah hujan dari publikasi resmi BMKG (bmkg.go.id), morfologi kemiringan lereng dari DEMNAS BIG (big.go.id), serta sebaran bangunan dan penduduk dari kelas terbangun ESA WorldCover (esa-worldcover.org) dan agregasi kecamatan BPS (bps.go.id). Kerangka faktor bahaya dan eksposur mengikuti indikator risiko bencana dalam Peraturan Kepala BNPB Nomor 2 Tahun 2012 tentang Pedoman Umum Penilaian Risiko Bencana, sedangkan penggunaan data geospasial lintas lembaga selaras dengan UU 4/2011 tentang Informasi Geospasial. Peta yang dihasilkan merupakan peta risiko konseptual untuk pembelajaran, bukan penilaian risiko resmi, dan tidak boleh memuat angka yang tidak didukung data resmi.",
    "objectives": [
        "Mengunduh DEMNAS dan menghitung peta kemiringan lereng berkelas untuk wilayah pilihan",
        "Mengumpulkan konteks curah hujan (normal, bulanan, atau kejadian ekstrem) dari publikasi resmi BMKG untuk wilayah pilihan",
        "Mengekstrak kelas terbangun ESA WorldCover dan data jumlah penduduk per kecamatan dari BPS sebagai proksi eksposur",
        "Menyusun overlay sederhana antara faktor bahaya (lereng dan curah hujan) dengan faktor eksposur (bangunan dan penduduk)",
        "Menghasilkan peta risiko berkelas beserta narasi keterkaitan terhadap arahan penataan ruang dan keterbatasan data"
    ],
    "datasets": ["big-demnas", "bmkg", "esa-worldcover"],
    "software": ["QGIS"],
    "methodologySuggestions": [
        "Hitung slope pada CRS meter dan klasifikasikan dalam 4 kelas kemiringan",
        "Ringkas curah hujan BMKG per satuan administrasi atau gunakan peta tematik hujan resmi sebagai konteks, tanpa interpolasi dari satu stasiun tunggal",
        "Reklasifikasi kelas terbangun WorldCover, lalu hitung luas terbangun dan jumlah penduduk per kelas lereng",
        "Susun matriks overlay sederhana antara kelas bahaya dan kelas eksposur untuk memperoleh kelas risiko konseptual, dengan dasar bobot yang dijelaskan",
        "Verifikasi visual terhadap catatan kejadian banjir atau longsor yang dipublikasikan resmi, tanpa menjadikannya basis data kejadian yang lengkap"
    ],
    "rules": [
        "Wajib menyatakan bahwa peta ini adalah penilaian risiko konseptual untuk pembelajaran dan bukan produk penilaian risiko bencana resmi; kerangka indikator risiko resmi mengacu pada Peraturan Kepala BNPB Nomor 2 Tahun 2012 tentang Pedoman Umum Penilaian Risiko Bencana",
        "Dilarang memuat angka curah hujan, luas terdampak, atau jumlah korban yang tidak bersumber dari publikasi resmi BMKG, BNPB, atau BPS",
        "Wajib mencantumkan sumber data dan lisensi untuk setiap dataset yang digunakan",
        "Karya orisinal, bukan salinan tutorial lain"
    ],
    "deadline": None,
    "criteria": ["Kejelasan metode", "Kejujuran keterbatasan", "Mutu kartografis", "Relevansi interpretasi"],
    "featuredSubmissions": []
}

# ---------------------------------------------------------------------------
# Tantangan 10: Tata Kelola Sampah dan Ruang Terbuka Hijau Kota
# ---------------------------------------------------------------------------

TANTANGAN_10 = {
    "id": "chal-waste-green-space",
    "title": "Tantangan 10: Tata Kelola Sampah dan Ruang Terbuka Hijau Kota",
    "context": "Satu kota pilihan Anda, termasuk kota kecil atau kota sedang di luar ibu kota provinsi, yang menghadapi tekanan layanan persampahan dan alih fungsi ruang terbuka.",
    "problem": "Layanan persampahan dan ketersediaan ruang terbuka hijau (RTH) merupakan dua isu tata ruang kota yang menentukan mutu lingkungan hidup. UU 18/2008 tentang Pengelolaan Sampah menegaskan pengelolaan sampah secara menyeluruh dari hulu ke hilir, sedangkan Pasal 29 ayat (2) UU 26/2007 tentang Penataan Ruang menetapkan ruang terbuka kota secara proporsional sekurang-kurangnya 30% dari luas kota yang terdiri atas ruang terbuka hijau publik 20% dan ruang terbuka hijau privat 10%. Petakan sebaran sarana persampahan (TPS/TPA) dari OpenStreetMap (openstreetmap.org), perkirakan lahan terbuka hijau dari kelas vegetasi ESA WorldCover (esa-worldcover.org), lalu susun peta aksesibilitas layanan sederhana (buffer atau analisis jaringan) terhadap distribusi bangunan dan permukiman. Analisis menggambarkan tutupan lahan dan aksesibilitas fisik berbasis data terbuka, bukan kinerja layanan resmi, dan tidak boleh menyajikan angka di luar ketentuan undang-undang serta data yang dirujuk.",
    "objectives": [
        "Mengekstrak sarana persampahan (TPS, TPA, titik daur ulang) dari OpenStreetMap dan memverifikasi koordinatnya terhadap citra basemap",
        "Mengunduh dan memangkas kelas vegetasi serta kelas terbangun ESA WorldCover untuk wilayah kota pilihan",
        "Membangun zona akses berkelas terhadap titik layanan persampahan pada CRS meter",
        "Menghitung perkiraan luas vegetasi per kecamatan dan membandingkannya secara kualitatif dengan ketentuan proporsi ruang terbuka kota pada UU 26/2007",
        "Menyusun peta layanan persampahan dan peta lahan terbuka hijau beserta narasi kebijakan yang jujur atas keterbatasan data"
    ],
    "datasets": ["osm", "esa-worldcover"],
    "software": ["QGIS", "GeoPandas"],
    "methodologySuggestions": [
        "Ekstrak tag persampahan OpenStreetMap (misalnya amenity=recycling atau landuse=landfill) dan catat kelengkapannya per kecamatan",
        "Buat buffer berkelas (misalnya 1 km, 2,5 km, 5 km) terhadap titik layanan dan hitung areal terbangun per zona",
        "Kelompokkan kelas pohon, semak, dan lahan rumput WorldCover sebagai perkiraan vegetasi, lalu hitung luasnya per kecamatan",
        "Bandingkan perkiraan luas vegetasi dengan acuan Pasal 29 ayat (2) UU 26/2007 hanya sebagai diskusi kualitatif, dengan menyebut tahun repositori WorldCover yang dipakai",
        "Susun layout dua peta sejajar (akses layanan sampah dan sebaran vegetasi) dengan legenda, sumber data, dan lisensi yang lengkap"
    ],
    "rules": [
        "Angka yang boleh dikutip adalah ketentuan Pasal 29 ayat (2) UU 26/2007 mengenai proporsi ruang terbuka kota (sekurang-kurangnya 30% dari luas kota, terdiri atas 20% ruang terbuka hijau publik dan 10% ruang terbuka hijau privat) serta prinsip pengelolaan sampah pada UU 18/2008; dilarang menyajikan statistik layanan persampahan atau angka RTH resmi kota tanpa sitasi publikasi resmi",
        "Wajib menyatakan keterbatasan: ESA WorldCover menggambarkan tutupan lahan pada satu tahun repositori dan bukan basis data RTH resmi kota, sedangkan titik TPS/TPA pada OpenStreetMap dapat tidak lengkap, bergeser, atau tidak mutakhir",
        "Wajib mencantumkan sumber data dan lisensi untuk setiap dataset yang digunakan",
        "Karya orisinal, bukan salinan tutorial lain"
    ],
    "deadline": None,
    "criteria": ["Kejelasan metode", "Kejujuran keterbatasan", "Mutu kartografis", "Relevansi interpretasi"],
    "featuredSubmissions": []
}

NEW_CHALLENGES = [TANTANGAN_9, TANTANGAN_10]

# Token dataset yang dipakai entri lama; token baru tidak boleh di luar ini
TOKEN_DATASET_DIIZINKAN = {
    "osm", "landsat", "sentinel2", "big-demnas", "esa-worldcover",
    "usgs-landsat", "openaq", "bmkg"
}

POLA_JUDUL = re.compile(r"^Tantangan (\d+): .+$")


def validasi_baru(c, model_keys):
    """Skema dan isi entri baru wajib identik pola dengan entri model."""
    assert list(c.keys()) == model_keys, (
        "Urutan/kunci schema tidak cocok untuk %s: %s" % (c["id"], list(c.keys()))
    )
    assert isinstance(c["id"], str) and c["id"]
    m = POLA_JUDUL.match(c["title"])
    assert m, "Judul tidak mengikuti pola 'Tantangan N: ...' -> %r" % c["title"]
    assert isinstance(c["context"], str) and c["context"]
    assert isinstance(c["problem"], str) and c["problem"]
    assert isinstance(c["objectives"], list) and len(c["objectives"]) >= 4
    assert isinstance(c["datasets"], list) and c["datasets"]
    token_tak_kenal = set(c["datasets"]) - TOKEN_DATASET_DIIZINKAN
    assert not token_tak_kenal, "Token dataset tidak dikenal: %s" % token_tak_kenal
    assert isinstance(c["software"], list) and c["software"]
    assert isinstance(c["methodologySuggestions"], list) and c["methodologySuggestions"]
    assert isinstance(c["rules"], list) and len(c["rules"]) >= 4
    assert c["deadline"] is None
    assert isinstance(c["criteria"], list) and len(c["criteria"]) == 4
    assert c["featuredSubmissions"] == []
    # NOL em dash dan en dash pada seluruh nilai string entri baru
    def telusuri(x):
        if isinstance(x, str):
            assert "\u2014" not in x and "\u2013" not in x, "Dash terlarang pada %s" % c["id"]
        elif isinstance(x, list):
            for item in x:
                telusuri(item)
    telusuri(c)


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)

    assert isinstance(data, dict) and list(data.keys()) == ["challenges"]
    chals = data["challenges"]
    lama = list(chals)
    assert len(lama) == 8 or all(c["id"] in {n["id"] for n in NEW_CHALLENGES} for c in lama[-2:])

    # Skema model: entri model dicari berdasarkan id (Tantangan 7 dan 8)
    by_id = {c["id"]: c for c in lama}
    model_7 = by_id.get("chal-food-security")
    model_8 = by_id.get("chal-air-quality-city")
    assert model_7 is not None and model_8 is not None, "Entri model tidak ditemukan"
    model_keys = list(model_7.keys())
    assert list(model_8.keys()) == model_keys, "Schema Tantangan 7 dan 8 berbeda"

    added = []
    for c in NEW_CHALLENGES:
        validasi_baru(c, model_keys)
        if any(x["id"] == c["id"] for x in chals):
            print("Lewati (id sudah ada):", c["id"])
            continue
        chals.append(c)
        added.append(c["id"])

    # Tulis ulang dengan indent=1 dan ensure_ascii=False, akhiri newline
    tmp_path = PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp_path, PATH)

    # Validasi 1: berkas dapat dibaca ulang sebagai JSON
    with open(PATH, encoding="utf-8") as f:
        hasil = json.load(f)
    print("JSON valid")

    # Validasi 2: jumlah wajib 10
    daftar = hasil["challenges"]
    print("Jumlah tantangan =", len(daftar))
    assert len(daftar) == 10, "Jumlah tantangan harus 10, ditemukan %d" % len(daftar)

    # Validasi 3: penomoran konsisten dengan pola dan berurutan Tantangan 1..10
    nomor = []
    for c in daftar:
        m = POLA_JUDUL.match(c["title"])
        assert m, "Pola judul rusak pada %s: %r" % (c["id"], c["title"])
        nomor.append(int(m.group(1)))
    assert nomor == list(range(1, 11)), "Penomoran tidak berurutan: %s" % nomor
    print("PENOMORAN:", ", ".join("Tantangan %d" % n for n in nomor))
    print("ID DUA TERAKHIR:", daftar[-2]["id"], ",", daftar[-1]["id"])
    assert [daftar[-2]["id"], daftar[-1]["id"]] == ["chal-hydromet-risk", "chal-waste-green-space"]

    # Validasi 4: tantangan lama tidak berubah (bandingkan isi yang sudah diurai)
    assert daftar[:len(lama)] == lama, "TANTANGAN LAMA BERUBAH!"
    print("TANTANGAN LAMA: TIDAK BERUBAH")

    # Validasi 5: skema seluruh entri tetap konsisten dengan entri model
    salah = [c["id"] for c in daftar if list(c.keys()) != model_keys]
    assert not salah, "Schema menyimpang pada %s" % salah
    print("SKEMA KONSISTEN: YA")

    # Validasi 6: cek em dash (U+2014) dan en dash (U+2013) pada seluruh berkas
    with open(PATH, encoding="utf-8") as f:
        text = f.read()
    lokasi = []
    for i, line in enumerate(text.split("\n"), start=1):
        for ch, nama in ((chr(0x2014), "EM DASH"), (chr(0x2013), "EN DASH")):
            if ch in line:
                lokasi.append("baris %d: %s -> %r" % (i, nama, line.strip()[:80]))
    if lokasi:
        print("DITEMUKAN KARAKTER TERLARANG:")
        for l in lokasi:
            print(" ", l)
    else:
        print("EM DASH: NOL")
        print("EN DASH: NOL")

    if not added:
        print("CATATAN: tidak ada entri baru yang ditambahkan (id sudah ada).")
    return 0 if not lokasi else 1


if __name__ == "__main__":
    sys.exit(main())
