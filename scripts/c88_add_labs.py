#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-88: tambah 2 lab (maplibre-03-popup-hover, qgis-graduated-simbologi).
Schema mirror entri model terakhir labs.json; id unik; append-only byte-identik;
tanpa em dash/en dash; hanya terminologi terverifikasi curl dari maplibre.org dan docs.qgis.org."""
import json, copy

PATH = 'content/curated/labs.json'

def walk_no_dash(obj, path='root'):
    if isinstance(obj, str):
        assert '\u2014' not in obj, f"EM DASH di {path}"
        assert '\u2013' not in obj, f"EN DASH di {path}"
    elif isinstance(obj, dict):
        for k, v in obj.items():
            walk_no_dash(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk_no_dash(v, f"{path}[{i}]")

data = json.load(open(PATH, encoding='utf-8'))
key = list(data.keys())[0]
arr = data[key]
model = copy.deepcopy(arr[-1])
MODEL_KEYS = list(model.keys())
print("MODEL:", model['id'], "| n keys:", len(MODEL_KEYS))
before_dump = json.dumps(arr, ensure_ascii=False)

lab_maplibre = {
    "id": "maplibre-03-popup-hover",
    "title": "Popup dan Interaksi Hover pada Peta MapLibre GL JS",
    "difficulty": "menengah",
    "minutes": 70,
    "software": ["HTML", "JavaScript", "MapLibre GL JS"],
    "objectives": [
        "Menampilkan popup statis pada koordinat tertentu dengan rantai metode setLngLat, setHTML, dan addTo dari kelas Popup",
        "Menampilkan popup berisi properti fitur saat pengguna mengeklik layer melalui map.on dengan nama event click dan id layer",
        "Menangani popup pada peta yang memperlihatkan salinan fitur di dua sisi meridian dengan penyesuaian bujur dari contoh resmi",
        "Membangun popup hover yang persist dengan satu instansi Popup berisi opsi closeButton false dan closeOnClick false serta event mousemove dan mouseleave",
        "Mengatur kursor penunjuk melalui getCanvas style cursor serta menelusuri opsi offset, maxWidth, anchor, dan metode setDOMContent pada halaman API kelas Popup"
    ],
    "scenario": "Peta titik lokasi layanan satu kota di halaman web dinas dinilai kurang informatif karena pengunjung tidak bisa tahu isi tiap titik tanpa membuka tabel atribut. Anda diminta menambahkan informasi interaktif dalam dua pola: popup muncul saat titik dieklik, dan popup muncul otomatis saat kursor melayang di atas titik lalu hilang ketika kursor pergi. Karena contoh resmi MapLibre menyediakan kedua pola ini, Anda diminta meniru polanya, menjelaskan perbedaan kedua pendekatan, dan mencatat opsi kelas Popup yang Anda pakai.",
    "prerequisites": [
        "Lab maplibre-01-peta-interaktif selesai atau terbiasa menyusun halaman HTML tunggal dengan MapLibre GL JS dari CDN serta menambahkan GeoJSON source dan layer",
        "Lab maplibre-02-data-driven selesai atau terbiasa membaca struktur GeoJSON dengan properti per fitur"
    ],
    "dataset": "Satu berkas GeoJSON titik lokasi layanan satu kota kecil dengan properti nama dan deskripsi pada tiap fitur; sumber yang sah antara digitasi Anda sendiri atau ekspor Overpass Turbo dari OpenStreetMap dengan ketentuan atribusi dan ODbL. Berkas cukup puluhan titik agar pengujian klik dan hover mudah dilakukan dengan mata tanpa perlu banyak fitur.",
    "steps": [
        "Siapkan halaman dasar: buat peta_web/popup_hover.html dengan struktur sama seperti lab maplibre-01-peta-interaktif, muat pustaka MapLibre dari CDN, gunakan style raster OpenStreetMap, dan pastikan kontrol atribusi tampil.",
        "Muat data titik: salin berkas GeoJSON titik ke folder peta_web sebagai lokasi.geojson, daftarkan dengan map.addSource lalu tambahkan layer circle dengan id lokasi; buka di peramban dan pastikan seluruh titik tergambar.",
        "Popup statis pertama: di dalam handler map.on('load') buat popup seperti contoh resmi Display a popup yaitu new maplibregl.Popup({ closeOnClick: false }).setLngLat(koordinat pilihan).setHTML(teks coba).addTo(map), muat ulang, lalu amati bahwa popup tetap terbuka saat peta dieklik di tempat lain karena opsi closeOnClick diatur false.",
        "Popup saat klik layer: tambahkan map.on('click', 'lokasi', fungsi) yang membaca e.features[0].geometry.coordinates dan properties lalu membuat new maplibregl.Popup().setLngLat(koordinat).setHTML(isi dari properti).addTo(map); uji klik pada beberapa titik dan catat bahwa tiap klik membuat instansi Popup baru.",
        "Penyesuaian lintas meridian: salin blok while Math.abs(e.lngLat.lng - coordinates[0]) > 360 dari contoh resmi Display a popup on click yang menggeser bujur sebesar 360 agar popup muncul di atas salinan fitur yang sedang Anda tunjuk; tuliskan komentar singkat makna blok ini untuk peta dunia.",
        "Kursor penunjuk: tambahkan map.on('mouseenter', 'lokasi') yang mengubah map.getCanvas().style.cursor menjadi pointer dan map.on('mouseleave', 'lokasi') yang mengembalikannya menjadi string kosong sebagaimana contoh resmi on click.",
        "Instansi popup hover: di luar handler buat sekali const popup = new maplibregl.Popup({ closeButton: false, closeOnClick: false }) tanpa addTo sebagaimana komentar contoh resmi on hover yang menyatakan popup dibuat namun belum ditambahkan ke peta.",
        "Isi popup saat mousemove: tambahkan map.on('mousemove', 'lokasi', fungsi) yang memanggil popup.setLngLat(coordinates).setHTML(description).addTo(map); ikuti catatan contoh resmi yang memakai mousemove bukan mouseenter agar pergantian di antara penanda yang bertumpuk tetap terdeteksi, dengan variabel penjaga koordinat fitur saat ini.",
        "Bersihkan saat mouseleave: tambahkan map.on('mouseleave', 'lokasi') yang memanggil popup.remove(), mengosongkan variabel penjaga, dan mengembalikan kursor; uji menggerakkan kursor dari satu titik ke titik lain lalu keluar layer dan amati popup muncul, berganti isi, lalu hilang.",
        "Telusuri opsi API: buka halaman API kelas Popup di situs MapLibre, cobakan opsi offset, maxWidth, dan anchor pada popup hover Anda, ganti sekali setHTML dengan setDOMContent menggunakan elemen buatan, lalu catat efek tiap perubahan beserta kutipan nama opsi dan metode untuk laporan."
    ],
    "scientificExplanation": "Popup MapLibre adalah jendela informasi yang berjangkar pada koordinat geografis dan digambar di atas kanvas peta. Kelas Popup bekerja dengan pola rantai metode: setLngLat menetapkan posisi, setHTML atau setDOMContent menetapkan isi, dan addTo memasang popup pada peta, sementara remove menghapusnya. Opsi konstruktor mengatur perilaku: closeButton menentukan tombol tutup, closeOnClick menentukan apakah klik peta menutup popup, offset mengatur jarak jangkar, maxWidth membatasi lebar, dan anchor memilih sisi jangkar. Pola klik dan pola hover berbeda pada manajemen instansi: contoh resmi on click membuat instansi Popup baru pada tiap klik layer, sedangkan contoh resmi on hover membuat satu instansi persist sejak awal lalu mengisi ulang isinya pada event mousemove dan menghapusnya dengan remove pada mouseleave. Contoh resmi on hover memilih mousemove daripada mouseenter dan memakai variabel penjaga koordinat supaya perpindahan pointer di antara penanda yang bertumpuk tetap terdeteksi. Pada peta yang menampilkan salinan fitur di kedua sisi meridian, contoh resmi menggeser bujur sebesar 360 derajat bila selisihnya lebih dari 180 agar popup muncul di atas salinan yang ditunjuk. Event layer seperti click, mousemove, mouseenter, dan mouseleave dipasang pada id layer tertentu, sehingga interaksi hanya aktif pada fitur layer itu, dan kursor diatur lewat style canvas peta sebagai indikator antarmuka.",
    "expectedOutput": "Satu halaman HTML dengan peta titik yang menampilkan popup statis awal, popup isi properti saat titik diklik, serta popup hover persist yang muncul saat kursor melayang dan hilang saat kursor pergi; kursor berubah menjadi pointer di atas layer; blok penyesuaian lintas meridian tercantum dengan komentar; catatan laporan memuat perbedaan pola klik lawan hover, daftar opsi dan metode kelas Popup yang dicoba beserta efeknya, dan tangkapan layar popup pada dua titik berbeda.",
    "commonMistakes": [
        "Memasang popup.addTo sebelum setLngLat dan setHTML sehingga popup muncul kosong tanpa posisi yang sah",
        "Memakai mouseenter untuk popup hover bertumpuk tanpa variabel penjaga sehingga isi popup tidak berganti saat pointer melintas antar penanda",
        "Lupa memanggil popup.remove pada mouseleave sehingga popup hover menempel terus walau kursor sudah keluar layer",
        "Membuat instansi Popup baru di dalam handler mousemove tanpa menghapus yang lama sehingga banyak popup menumpuk",
        "Menghapus blok penyesuaian lintas meridian lalu heran popup muncul di salinan fitur yang jauh saat peta menampilkan dua sisi dunia",
        "Menampilkan peta berisi data OpenStreetMap tanpa kontrol atribusi padahal ketentuan lisensinya mewajibkan atribusi"
    ],
    "troubleshooting": [
        "Popup tidak muncul sama sekali: pastikan rantai setLngLat, setHTML, dan addTo dipanggil pada satu instansi dan handler terpasang di dalam map.on('load')",
        "Popup hover tidak hilang: cek bahwa mouseleave dipasang dengan id layer yang benar dan memanggil popup.remove bukan hanya mengosongkan variabel penjaga",
        "Klik titik tidak berpengaruh: periksa id layer pada map.on('click', 'lokasi') sama persis dengan id layer yang didaftarkan pada addLayer",
        "Popup muncul di lokasi salah pada peta dunia: kembalikan blok while penyesuaian bujur dari contoh resmi dan pastikan bekerja pada salinan array koordinat dengan slice",
        "Perubahan opsi tidak terlihat: lakukan hard reload peramban karena berkas dan skrip dapat tersimpan dalam cache"
    ],
    "challenge": "Gabungkan lab ini dengan simbologi data-driven dari lab maplibre-02: warnai titik per kategori dengan ekspresi match, pasang penanda gambar kustom seperti contoh resmi on hover yang memakai loadImage dan addImage dengan ikon bersifat icon-overlap always, lalu buat popup hover menampilkan nama dan kategori; tuliskan paragraf singkat kapan pola klik lebih cocok daripada hover untuk peta yang padat titik.",
    "assessment": "Jelaskan perbedaan pola popup saat klik dan popup persist saat hover dari sisi manajemen instansi Popup; uraikan rantai metode setLngLat, setHTML, dan addTo beserta opsi closeButton, closeOnClick, offset, maxWidth, dan anchor; dan tunjukkan alasan contoh resmi memakai mousemove dengan variabel penjaga serta makna penyesuaian bujur 360 derajat pada peta dunia.",
    "references": [
        "MapLibre GL JS Examples: Display a popup, Display a popup on click, dan Display a popup on hover dengan pola Popup, event layer, dan penyesuaian lintas meridian (maplibre.org)",
        "MapLibre GL JS API: kelas Popup dengan opsi closeButton, closeOnClick, offset, maxWidth, anchor serta metode setLngLat, setHTML, setDOMContent, addTo, remove, dan setMaxWidth (maplibre.org)",
        "OpenStreetMap: ketentuan atribusi dan lisensi ODbL pada openstreetmap.org/copyright"
    ]
}

lab_qgis = {
    "id": "qgis-graduated-simbologi",
    "title": "Simbologi Graduated untuk Peta Tematik di QGIS",
    "difficulty": "pemula-menengah",
    "minutes": 65,
    "software": ["QGIS"],
    "objectives": [
        "Mengubah renderer sebuah layer vektor dari Single Symbol menjadi Graduated pada panel Symbology Layer Properties",
        "Menetapkan Value klasifikasi dari field numerik atau ekspresi serta memilih Method pewarnaan color atau pembesaran size",
        "Menghasilkan kelas dengan tombol Classify lalu mengatur jumlah kelas dan Mode klasifikasi sebagaimana daftar resmi QGIS",
        "Menyunting rentang, label, dan simbol tiap kelas melalui klik ganda serta menonaktifkan kelas lewat kotak centang pada daftar kelas",
        "Memakai tab Histogram interaktif untuk menggeser dan menambah class breaks lalu membandingkan dua Mode pada data yang sama"
    ],
    "scenario": "Satu tim perencanaan meminta peta tematik satu lapis wilayah yang nilainya berubah bertingkat: wilayah dikelompokkan ke dalam kelas warna dari terang ke gelap mengikuti sebuah field numerik, bukan satu warna seragam. Anda diminta membangun peta itu dengan renderer Graduated QGIS, memilih Mode klasifikasi dengan alasan yang dapat dipertanggungjawabkan, merapikan label legenda, dan mencatat perbedaan perilaku dua Mode berbeda pada data yang sama sebagai bahan penjelasan kepada pembaca peta.",
    "prerequisites": [
        "Lab qgis-03-load-data selesai atau terbiasa memuat layer vektor di QGIS",
        "Lab qgis-08-attributes selesai atau memahami tabel atribut dan tipe field pada layer vektor"
    ],
    "dataset": "Satu layer poligon wilayah satu daerah dengan satu field numerik per fitur, misalnya hasil rekapitulasi sederhana yang Anda hitung sendiri dari data terbuka atau dari digitasi; jumlah fitur puluhan agar daftar kelas mudah diperiksa. Entri ini tidak mengajukan angka statistik tertentu karena inti labnya adalah mekanisme klasifikasi, bukan nilai data.",
    "steps": [
        "Muat layer dan buka Symbology: klik ganda layer di panel Layers untuk membuka Layer Properties, masuk tab Symbology, dan pastikan renderer saat ini Single Symbol sebagaimana tampilan bawaan layer vektor.",
        "Pilih Graduated: ubah dropdown renderer menjadi Graduated, amati bahwa panel berubah menyediakan baris Value, Legend, Method, Color ramp, Classes, dan Histogram.",
        "Tetapkan Value: pilih satu field numerik pada baris Value atau tulis ekspresi lewat tombol penyusun ekspresi; dokumentasi resmi menyebut pemakaian ekspresi menghindari keharusan membuat field baru hanya untuk keperluan simbologi.",
        "Pilih Method dan color ramp: biarkan Method Color untuk pewarnaan kelas atau ubah menjadi Size untuk pembesaran simbol, lalu pilih color ramp dari daftar; jika memakai Size, atur size domain beserta satuannya sebagaimana disediakan panel.",
        "Tentukan jumlah kelas dan Mode: isi kotak jumlah kelas, misalnya empat, lalu buka daftar Mode; pilih salah satu dari Equal Count (Quantile), Equal Interval, Fixed Interval, Logarithmic scale, Natural Breaks (Jenks), Pretty Breaks, atau Standard Deviation sesuai karakter data Anda.",
        "Tekan Classify: klik tombol Classify agar daftar kelas terisi dengan rentang, label, dan simbol; bila daftar kosong periksa bahwa Value sudah terisi field numerik yang benar.",
        "Rapikan kelas: klik ganda baris kelas untuk mengubah rentang, label, atau simbolnya; ganti label bawaan menjadi label yang terbaca pembaca awam, dan coba kotak centang di kiri nama kelas untuk menonaktifkan satu kelas agar tidak dirender.",
        "Geser batas dengan Histogram: buka tab Histogram yang menampilkan histogram interaktif nilai field terpilih, geser satu garis batas kelas lalu kembali ke tab Classes dan amati rentang kelas berubah sebagaimana dokumentasi resmi menyatakan class breaks dapat dipindah atau ditambah lewat widget histogram.",
        "Atur format legenda: perbaiki Legend format dan presisinya pada panel agar angka rentang tampil rapi, lalu klik Apply dan periksa panel Layers serta legenda pada Layout bila Anda mencetak.",
        "Bandingkan dua Mode: ganti Mode menjadi pilihan kedua misalnya dari Equal Interval ke Natural Breaks (Jenks) pada data yang sama, klik Classify lagi, dan catat perbedaan rentang kelas yang dihasilkan kedua Mode beserta alasannya dalam satu paragraf laporan."
    ],
    "scientificExplanation": "Peta tematik kuantitatif menuntut klasifikasi univariat: satu field numerik dipetakan ke beberapa kelas simbol sehingga pembaca mengenali tingkatan nilai tanpa membaca angka tiap fitur. Renderer Graduated QGIS merender seluruh fitur layer dengan simbol yang warna atau ukurannya mencerminkan penempatan nilai atribut terpilih ke dalam kelas, dan Value klasifikasi boleh berupa field yang ada maupun ekspresi. Setelah jumlah kelas dan Mode ditetapkan, tombol Classify membangun daftar kelas; tiap kelas berisi rentang, label, dan simbol yang dapat disunting lewat klik ganda, serta dapat dinonaktifkan lewat kotak centang bila kelas itu tidak ingin dirender. Mode klasifikasi mempunyai makna berbeda sebagaimana didokumentasikan QGIS: Equal Count (Quantile) membuat tiap kelas berisi jumlah elemen yang sama; Equal Interval membuat tiap kelas berukuran sama; Fixed Interval memakai rentang nilai tetap; Logarithmic scale cocok untuk data dengan rentang nilai lebar karena kelas sempit pada nilai kecil dan lebar pada nilai besar; Natural Breaks (Jenks) meminimalkan varians di dalam kelas sementara memaksimalkan varians antar kelas; Pretty Breaks menghitung urutan nilai berjarak rapi yang merupakan 1, 2, atau 5 kali pangkat sepuluh; dan Standard Deviation membangun kelas berdasarkan simpangan baku nilai. Tab Histogram memperlihatkan distribusi nilai secara interaktif sehingga batas kelas dapat digeser mengikuti bentuk sebaran, dan legend format beserta presisi mengatur cara rentang tampil pada legenda. Karena pilihan Mode mengubah pembagian kelas pada data yang sama, memilih Mode adalah keputusan kartografis yang wajib dilaporkan alasannya, bukan sekadar tekan tombol.",
    "expectedOutput": "Satu proyek QGIS berisi layer poligon bertema graduated dengan beberapa kelas warna dari color ramp terpilih, label kelas yang sudah diganti menjadi frasa terbaca pembaca awam, satu kelas dinonaktifkan sementara sebagai percobaan lalu diaktifkan kembali, satu tangkapan layar tab Histogram sebelum dan sesudah penggeseran batas, serta satu paragraf perbandingan dua Mode klasifikasi pada data sama dengan rentang kelas yang dihasilkan masing masing.",
    "commonMistakes": [
        "Mengubah renderer menjadi Graduated tetapi lupa menekan Classify sehingga daftar kelas kosong dan peta tetap tampak satu simbol",
        "Mengira Equal Count (Quantile) menghasilkan lebar rentang sama, padahal yang menjamin jumlah elemen sama per kelas sementara Equal Interval yang menjamin lebar sama",
        "Memilih field teks sebagai Value sehingga klasifikasi tidak berjalan karena Graduated membutuhkan nilai numerik dari field atau ekspresi",
        "Membiarkan label kelas bawaan berbentuk rentang mentah sehingga pembaca awam tidak memahami arti tiap warna pada legenda",
        "Menonaktifkan kelas lewat kotak centang untuk bereksperimen lalu lupa mengaktifkannya kembali sehingga sebagian wilayah hilang dari peta",
        "Mengubah batas kelas di tab Histogram tanpa memeriksa ulang tab Classes sehingga label lama tidak lagi cocok dengan rentang baru"
    ],
    "troubleshooting": [
        "Daftar kelas kosong setelah Classify: pastikan Value memilih field numerik yang benar dan layer mempunyai fitur yang valid",
        "Peta tampak seragam meski kelas sudah terbentuk: periksa color ramp dan pastikan warna antar kelas benar benar berbeda serta tidak ada kelas yang tak sengaja dinonaktifkan",
        "Kelas berisi jumlah fitur timpang pada Equal Interval: itu perilaku normal mode ini karena lebar rentang yang dijaga sama, bukan jumlah elemennya",
        "Rentang kelas janggal dengan nilai sangat besar dan sangat kecil: coba Mode Logarithmic scale atau Natural Breaks (Jenks) dan bandingkan hasilnya pada histogram",
        "Angka rentang pada legenda terpotong atau berantakan: rapikan legend format beserta presisi pada panel Symbology sebelum ekspor"
    ],
    "challenge": "Buat dua tampilan tematik dari layer yang sama: satu dengan Method Color dan satu dengan Method Size sebagaimana disediakan renderer Graduated, bandingkan keterbacaan keduanya pada satu laporan pendek, lalu tambahkan Label pada layer yang sama dan jelaskan kapan label membantu dan kapan justru mengganggu peta bertingkat warna.",
    "assessment": "Jelaskan cara kerja renderer Graduated beserta peran Value, Method, color ramp, dan tombol Classify; uraikan makna tiap Mode klasifikasi sebagaimana daftar resmi QGIS yaitu Equal Count (Quantile), Equal Interval, Fixed Interval, Logarithmic scale, Natural Breaks (Jenks), Pretty Breaks, dan Standard Deviation; dan tunjukkan peran tab Histogram serta legend format dalam merapikan peta tematik akhir.",
    "references": [
        "Dokumentasi resmi QGIS 3.44: Layer Properties, tab Symbology, Graduated renderer dengan Value field atau ekspresi, Method color atau size, tombol Classify, tab Histogram interaktif, dan Mode klasifikasi Equal Count (Quantile), Equal Interval, Fixed Interval, Logarithmic scale, Natural Breaks (Jenks), Pretty Breaks, Standard Deviation (docs.qgis.org)"
    ]
}

for new in (lab_maplibre, lab_qgis):
    assert list(new.keys()) == MODEL_KEYS, f"KEY ORDER MISMATCH: {list(new.keys())}"
    assert new['id'] not in {a['id'] for a in arr}, f"ID duplikat: {new['id']}"
    walk_no_dash(new, new['id'])

arr.append(lab_maplibre)
arr.append(lab_qgis)
json.dump(data, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(PATH, 'a', encoding='utf-8').write('\n')

after = json.load(open(PATH, encoding='utf-8'))[key]
assert json.dumps(after[:-2], ensure_ascii=False) == before_dump, "APPEND-ONLY PELANGGARAN"
assert len(after) == 33
print("OK: labs 31 -> 33; id baru:", after[-2]['id'], ",", after[-1]['id'])
