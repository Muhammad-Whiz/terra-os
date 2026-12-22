#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-90: audit peluang (curl officialLink, verifiedDate berjalan), verifikasi tautan
konten baru C-87/C-88/C-89, sweep em/en dash seluruh curated, validasi JSON + id unik.
Konvensi: 403 = bot-guard (hidup); 000 = tak terjangkau dari sandbox (tidak diklaim mati)."""
import json, glob, subprocess

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/122 Safari/537.36"

def curl(url, timeout=30):
    try:
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-L",
             "-A", UA, "--max-time", str(timeout), url],
            capture_output=True, text=True, timeout=timeout + 15)
        return r.stdout.strip()
    except Exception:
        return "ERR"

def main():
    print("=== 1. AUDIT PELUANG ===")
    op = json.load(open("content/curated/opportunities.json"))
    for o in op["opportunities"]:
        link = o.get("officialLink")
        status = o["verification"]["status"] if isinstance(o.get("verification"), dict) else o["verification"]
        if not link or status == "TERRA_ORIGINAL":
            print(f"  {o['id']}: {status} (tanpa tautan, dilewati)")
            continue
        code1 = curl(link)
        code2 = curl(link) if code1 in ("000", "521", "ERR") else code1
        verdict = "hidup" if code1 == "200" else ("bot-guard 403, hidup" if code1 == "403" else (f"ulang: {code2}" if code1 != code2 else f"tak diklaim mati ({code1})"))
        print(f"  {o['id']}: {code1} {verdict} | verifiedDate={o.get('verifiedDate')}")

    print()
    print("=== 2. VERIFIKASI TAUTAN KONTEN BARU C-87/C-88/C-89 ===")
    new_links = [
        ("C-88 maplibre display-a-popup", "https://maplibre.org/maplibre-gl-js/docs/examples/display-a-popup/"),
        ("C-88 maplibre display-a-popup-on-click", "https://maplibre.org/maplibre-gl-js/docs/examples/display-a-popup-on-click/"),
        ("C-88 maplibre display-a-popup-on-hover", "https://maplibre.org/maplibre-gl-js/docs/examples/display-a-popup-on-hover/"),
        ("C-88 maplibre API kelas Popup", "https://maplibre.org/maplibre-gl-js/docs/API/classes/Popup/"),
        ("C-88 maplibre popup API hover referensi", "https://maplibre.org/maplibre-gl-js/docs/examples/attach-a-popup-to-a-marker-instance/"),
        ("C-88 qgis vector_properties (Graduated)", "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html"),
        ("C-89 wiki Key:amenity", "https://wiki.openstreetmap.org/wiki/Key:amenity"),
        ("C-89 wiki amenity=marketplace", "https://wiki.openstreetmap.org/wiki/Tag:amenity%3Dmarketplace"),
        ("C-89 wiki man_made=pier", "https://wiki.openstreetmap.org/wiki/Tag:man_made%3Dpier"),
        ("C-89 bmkg.go.id", "https://www.bmkg.go.id/"),
        ("C-89 openstreetmap.org/copyright", "https://www.openstreetmap.org/copyright"),
    ]
    results = {}
    for label, url in new_links:
        code1 = curl(url)
        code2 = curl(url) if code1 in ("000", "521", "ERR") else code1
        results[label] = code1
        print(f"  [{code1}]{'' if code1 == code2 else f' (ulang {code2})'} {label}: {url}")

    print()
    print("=== 3. SWEEP EM/EN DASH + VALIDASI JSON + ID UNIK ===")
    ok = True
    for f in sorted(glob.glob("content/curated/*.json")):
        raw = open(f, encoding="utf-8").read()
        em = raw.count("\u2014")
        en = raw.count("\u2013")
        d = json.loads(raw)
        ids = []
        for k, arr in d.items():
            if isinstance(arr, list):
                for item in arr:
                    if isinstance(item, dict) and "id" in item:
                        ids.append(item["id"])
        dup = [i for i in set(ids) if ids.count(i) > 1]
        status = "OK" if (em == 0 and en == 0 and not dup) else "MASALAH"
        if status == "MASALAH":
            ok = False
        print(f"  {f}: em={em} en={en} entri={len(ids)} dup={dup if dup else 'tidak'} {status}")

    print()
    print("=== 4. RINGKASAN KODE TAUTAN BARU ===")
    for label, code in results.items():
        if code not in ("200", "403", "000"):
            print(f"  PERIKSA ULANG: {label} -> {code}")
    print("SELESAI" if ok else "ADA MASALAH")

if __name__ == "__main__":
    main()
