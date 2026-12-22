# -*- coding: utf-8 -*-
"""C-63: tambah 2 entri atlas (kerawanan kekeringan pertanian kualitatif; selat strategis pelayaran konseptual) ke atlas.json.
Aturan: schema kunci dan urutan kunci identik entri model; append-only; tanpa em/en dash; tanpa angka fabrikasi."""
import json

PATH = "content/curated/atlas.json"

E1 = {
    "id": "atlas-drought-agriculture",
    "title": "Kerawanan Kekeringan dan Pertanian Indonesia",
    "subtitle": "Konsep musim kemarau, variasi curah hujan musiman, dan kebutuhan pengairan pertanian dibaca pada basemap nasional",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "opentopomap",
        "center": [115.0, -5.0],
        "zoom": 4.4,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Informasi iklim, cuaca, dan pola musiman Badan Meteorologi, Klimatologi, dan Geofisika (bmkg.go.id); konteks statistik pertanian Badan Pusat Statistik (bps.go.id) dikutip kualitatif tanpa mengarang angka; basemap OpenTopoMap dan OpenStreetMap contributors (openstreetmap.org); peta menggambarkan konsep kerawanan kekeringan secara kualitatif, bukan indeks kerawanan resmi, bukan peta status kekeringan terkini, dan tanpa angka luas terdampak; entri pembanding pola hujan lihat atlas-monsun-rain pada atlas ini",
    "sourceDate": "Informasi iklim dan pola musiman BMKG diperbarui berkala sesuai edisi yang dirujuk; data statistik pertanian BPS diperbarui sesuai publikasi resmi terkini; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Musim kemarau: periode curah hujan rendah yang beralih tiap tahun mengikuti pola musiman monsun (konseptual)",
        "Zona curah hujan musiman rendah: wilayah yang pada musim tertentu menerima curah hujan relatif rendah dibanding wilayah lain Indonesia (konseptual)",
        "Sentra pertanian lahan kering: areal usaha tani yang bergantung pada hujan langsung sehingga peka terhadap variasi kemarau (konseptual)",
        "Sentra pertanian berpengairan: areal usaha tani yang menyediakan pengairan sehingga tekanan kekeringan terhadap tanaman berkurang namun bergantung pada ketersediaan air sumber (konseptual)",
        "Fenomena tahun kering: kejadian ketika kemarau lebih kering dan lebih panjang dari rata-rata, antara lain terkait variasi suhu permukaan laut Pasifik yang dipantau BMKG (konseptual)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); status kekeringan terkini dan luas areal terdampak tidak terbaca dari basemap sehingga konsep kerawanan digambarkan kualitatif tanpa angka",
    "scientificExplanation": "Kekeringan pertanian muncul ketika kebutuhan air tanaman tidak terpenuhi pada masa kritis pertumbuhan, dan kejadian itu berakar pada sifat iklim tropis Indonesia yang mengalami pergantian musim hujan dan musim kemarau mengikuti pergeseran massa udara monsun sebagaimana diuraikan entri atlas-monsun-rain pada atlas ini. Pada musim kemarau, sentra pertanian yang bergantung pada hujan langsung menjadi paling peka karena pasokan air berhenti sampai hujan kembali, sedangkan areal berpengairan lebih tahan tetapi tetap bergantung pada ketersediaan air di sungai, waduk, dan air tanah yang turun pada kemarau panjang. BMKG memantau curah hujan dan kondisi atmosfer serta laut untuk memberikan informasi iklim musiman, termasuk menandai tahun ketika kemarau cenderung lebih kering akibat variasi suhu permukaan laut Pasifik; informasi itu bersifat probabilitas musiman, bukan jaminan kejadian. BPS menyediakan konteks statistik pertanian untuk membaca bobot sektor ini secara kualitatif. Peta ini menggambarkan konsep kerawanan kekeringan pada basemap nyata secara kualitatif, bukan indeks kerawanan resmi, bukan peta status kekeringan terkini, dan tidak menampilkan angka luas terdampak maupun perkiraan panen.",
    "geographicInterpretation": "Baca peta nasional ini dengan mengaitkan pola musiman dengan letak sentra pertanian: wilayah yang menerima curah hujan relatif rendah pada musim tertentu dan sentra pertanian lahan kering pada basemap adalah kombinasi yang paling peka terhadap kemarau, sedangkan areal berpengairan dekat sungai besar dan waduk memiliki ruang tahan lebih panjang tetapi bergantung pada cadangan air yang menurun saat kemarau panjang. Untuk pola hujan musiman yang menjadi dasarnya, gunakan entri atlas-monsun-rain pada atlas ini, dan untuk ekstrem cuaca jangka pendek gunakan entri atlas-weather-extremes. Status kekeringan saat ini tidak dapat dibaca dari basemap; rujuk informasi iklim BMKG (bmkg.go.id) dan konteks statistik pertanian BPS (bps.go.id) sebelum menarik kesimpulan. Ingatkan pembaca bahwa kerawanan bukan kepastian: pengelolaan air, pemilihan jenis tanaman, dan jadwal tanam menentukan seberapa besar tekanan kemarau berubah menjadi kerugian nyata.",
    "analyticalQuestions": [
        "Mengapa sentra pertanian yang bergantung pada hujan langsung lebih peka terhadap variasi musim kemarau dibanding areal berpengairan, dan batasan apa yang tetap dialami areal berpengairan pada kemarau panjang?",
        "Bagaimana informasi iklim musiman BMKG seharusnya dipakai dalam perencanaan jadwal tanam, dan mengapa sifat probabilitasnya membuat keputusan perlu tetap menyiapkan penanganan risiko?",
        "Hubungan apa yang muncul antara kerawanan kekeringan, ketersediaan air pengairan, dan tata guna lahan pada basemap wilayah pertanian pilihan Anda?"
    ]
}

E2 = {
    "id": "atlas-strategic-strait",
    "title": "Selat Strategis Pelayaran Indonesia",
    "subtitle": "Konsep koridor pelayaran pada selat Malaka, Sunda, Lombok, dan Makassar serta alur laut kepulauan dibaca pada basemap nasional",
    "kind": "hybrid-map",
    "mapStyle": {
        "basemap": "osm",
        "center": [113.0, -1.0],
        "zoom": 4.3,
        "overlay": "none"
    },
    "bbox": [94.5, -11.2, 141.2, 6.3],
    "source": "Konsep alur pelayaran dan alur laut kepulauan Indonesia (ALKI) pada perairan yang diatur untuk navigasi aman; rujukan geospasial BIG (big.go.id); basemap OpenStreetMap contributors (openstreetmap.org); peta konseptual tidak menampilkan alur pelayaran resmi, tidak menampilkan batas alur navigasi, dan tanpa angka volume pelayaran; entri pembanding perencanaan ruang laut lihat atlas-marine-zoning pada atlas ini",
    "sourceDate": "Ketentuan alur pelayaran dan ALKI diperbarui melalui proses regulasi sesuai ketentuan yang berlaku; basemap per tanggal akses",
    "scale": "Skala kecil pada zoom awal; skala berubah mengikuti zoom",
    "legend": [
        "Selat Malaka: koridor laut antara pesisir timur Sumatera dan Semenanjung Malaya yang tersambung ke rute pelayaran antara laut Andaman dan laut China Selatan (konseptual)",
        "Selat Sunda: koridor laut antara Sumatera dan Jawa yang menghubungkan laut Jawa dengan Samudra Hindia (konseptual)",
        "Selat Lombok: koridor laut antara Bali dan Lombok yang menjadi jalan keluar pelayaran dari laut Jawa menuju Samudra Hindia (konseptual)",
        "Selat Makassar: koridor laut antara Kalimantan dan Sulawesi yang tersambung ke rute pelayaran antara laut Sulawesi dan laut Flores (konseptual)",
        "Alur laut kepulauan Indonesia (ALKI): alur pelayaran lintas perairan Indonesia yang ditetapkan untuk navigasi aman kapal melintasi wilayah kepulauan (konseptual)"
    ],
    "orientation": "Utara di atas",
    "projection": "Web mercator (EPSG:3857); alur pelayaran resmi dan batas navigasi tidak terbaca dari basemap sehingga konsep koridor digambarkan konseptual tanpa poligon alur",
    "scientificExplanation": "Posisi Indonesia di antara dua benua dan dua samudra menjadikan perairan selatnya bagian dari rute pelayaran yang menyambungkan lalu lintas kapal antara Samudra Hindia, laut China Selatan, dan Samudra Pasifik sebagaimana diuraikan entri posisi geografis Indonesia. Selat yang menghubungkan laut besar memiliki peran koridor: selat Malaka melayani rute yang melewati pesisir timur Sumatera, selat Sunda dan selat Lombok menyediakan pintu antara laut Jawa dan Samudra Hindia, sedangkan selat Makassar menghubungkan laut Sulawesi dengan laut Flores dan perairan timur. Untuk memastikan kapal dapat melintasi wilayah kepulauan dengan aman dan tertib, negara menetapkan alur laut kepulauan Indonesia (ALKI) sebagai alur pelayaran lintas perairan yang ketentuannya diatur regulasi dan menuntut rujukan kartografi resmi dari BIG (big.go.id). Kehadiran koridor ini berinteraksi dengan kegiatan ruang laut lain seperti perikanan, transportasi nasional, dan wisata bahari sehingga menuntut perencanaan yang terkoordinasi sebagaimana diuraikan entri atlas-marine-zoning pada atlas ini. Peta ini menggambarkan konsep koridor selat secara konseptual pada basemap nyata, bukan peta alur resmi, dan tidak menampilkan batas alur navigasi maupun volume lalu lintas kapal.",
    "geographicInterpretation": "Baca peta nasional ini dengan menelusuri jembatan laut antara pulau besar pada basemap: temukan celah air antara Sumatera dan Semenanjung Malaya, antara Sumatera dan Jawa, antara Bali dan Lombok, serta antara Kalimantan dan Sulawesi, lalu bayangkan arah kapal yang harus melewatinya karena perairan ini menyambungkan laut besar. Kenali pula kota pesisir yang tumbuh di mulut selat dan pikirkan fungsi ganda perairan yang sama bagi pelayaran lintas, kapal perikanan, dan transportasi nasional; koordinasi penggunaan ruang itulah yang menjadi bahan diskusi entri atlas-marine-zoning. Alur resmi, lebar navigasi, dan ketentuan berlayar tidak digambarkan pada peta ini dan tidak dapat dibaca dari basemap; rujuk dokumen ketentuan alur serta peta navigasi resmi dan acuan BIG (big.go.id) sebelum menarik kesimpulan ruang. Untuk latihan, tampilkan perbedaan membaca laut sebagai rintangan perjalanan antarpulau dan laut sebagai koridor lalu lintas dunia, dua cara pandang yang sama-sama menuntut ketepatan keruangan.",
    "analyticalQuestions": [
        "Mengapa selat yang menghubungkan laut besar menjadi titik kunci pelayaran antara Samudra Hindia, laut China Selatan, dan Samudra Pasifik, dan apa akibatnya bagi kota pesisir di mulut selat?",
        "Apa fungsi alur laut kepulauan Indonesia (ALKI) dalam menjaga navigasi yang aman dan tertib, dan mengapa ketentuannya memerlukan rujukan kartografi resmi?",
        "Konflik ruang apa yang mungkin muncul antara pelayaran lintas, perikanan, dan transportasi nasional pada perairan selat, dan bagaimana perencanaan ruang laut seharusnya mengelolanya?"
    ]
}

def main():
    with open(PATH, "r", encoding="utf-8") as f:
        doc = json.load(f)
    atlas = doc["atlas"]
    model = atlas[-1]

    for new in (E1, E2):
        assert list(new.keys()) == list(model.keys()), f"kunci tidak sama: {new['id']}"
        assert new["id"] not in {e["id"] for e in atlas}, f"id duplikat: {new['id']}"
        stack = [new]
        while stack:
            x = stack.pop()
            if isinstance(x, str):
                assert "\u2014" not in x and "\u2013" not in x, "ditemukan em/en dash"
            elif isinstance(x, list):
                stack.extend(x)
            elif isinstance(x, dict):
                stack.extend(x.values())

    before_dump = json.dumps(atlas, ensure_ascii=False)
    atlas.append(E1)
    atlas.append(E2)

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    with open(PATH, "r", encoding="utf-8") as f:
        after = json.load(f)
    ids = [e["id"] for e in after["atlas"]]
    assert len(ids) == len(set(ids)), "id tidak unik"
    assert json.dumps(after["atlas"][:-2], ensure_ascii=False) == before_dump, "entri lama berubah"

    print(f"OK: atlas.json kini {len(after['atlas'])} entri")
    print(f"  + {E1['id']} ({E1['kind']} {E1['mapStyle']['basemap']})")
    print(f"  + {E2['id']} ({E2['kind']} {E2['mapStyle']['basemap']})")
    print("  entri lama byte identik: True (append-only)")

if __name__ == "__main__":
    main()
