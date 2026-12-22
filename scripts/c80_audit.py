# -*- coding: utf-8 -*-
"""C-80: audit peluang (curl officialLink, verifiedDate berjalan), verifikasi tautan
konten baru C-77/C-78/C-79, sweep em/en dash, validasi JSON. Konvensi: 403 = bot-guard
(hidup); 000 = tak terjangkau dari sandbox (tidak diklaim mati); hanya domain mati
konsisten yang ditandai EXPIRED."""
import json, glob, subprocess

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/122 Safari/537.36"

def curl(url, timeout=25):
    try:
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-L",
             "-A", UA, "--max-time", str(timeout), url],
            capture_output=True, text=True, timeout=timeout + 10)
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
    print("=== 2. VERIFIKASI TAUTAN KONTEN BARU C-77/C-78/C-79 ===")
    new_links = [
        "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/rasterterrainanalysis.html",
        "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_raster/raster_properties.html",
        "https://geopandas.org/en/stable/docs/user_guide/set_operations.html",
        "https://geopandas.org/en/stable/docs/user_guide/geometric_manipulations.html",
        "https://shapely.readthedocs.io/en/stable/",
        "https://wiki.openstreetmap.org/wiki/Key:building",
        "https://www.bmkg.go.id/",
        "https://www.bmkg.go.id/iklim/prediksi-musim",
        "https://dataonline.bmkg.go.id/",
        "https://tanahair.indonesia.go.id/demnas/",
        "https://wiki.openstreetmap.org/wiki/Tag:amenity%3Dmarketplace",
        "https://overpass-turbo.eu/",
        "https://www.openstreetmap.org/",
        "https://openstreetmap.org/copyright",
        "https://gadm.org",
        "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/rasteranalysis.html",
    ]
    for u in new_links:
        print(f"  {curl(u)} {u}")

    print()
    print("=== 3. SWEEP EM/EN DASH SELURUH CURATED ===")
    bad = []
    for f in sorted(glob.glob("content/curated/*.json")):
        txt = open(f, encoding="utf-8").read()
        n_em = txt.count("\u2014")
        n_en = txt.count("\u2013")
        if n_em or n_en:
            bad.append((f, n_em, n_en))
        print(f"  {f}: em={n_em} en={n_en}")
    print("  HASIL:", "BERSIH" if not bad else f"TEMUAN {bad}")

    print()
    print("=== 4. VALIDASI JSON SEMUA CURATED ===")
    ok = True
    for f in sorted(glob.glob("content/curated/*.json")):
        try:
            json.load(open(f, encoding="utf-8"))
        except Exception as e:
            ok = False
            print(f"  GAGAL {f}: {e}")
    print("  JSON valid semua" if ok else "  ADA KEGAGALAN")

if __name__ == "__main__":
    main()
