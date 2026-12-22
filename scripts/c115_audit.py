#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-115: audit peluang (curl officialLink, verifiedDate berjalan), verifikasi tautan
konten baru C-112/C-113/C-114, sweep em/en dash seluruh curated, validasi JSON + id unik.
Konvensi: 403 = bot-guard (hidup); 000 = tak terjangkau dari sandbox (tidak diklaim mati)."""
import json, glob, subprocess

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/122 Safari/537.36"

def curl(url, timeout=30):
    try:
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-L",
             "-A", UA, "--compressed", "--max-time", str(timeout), url],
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
    print("=== 2. VERIFIKASI TAUTAN KONTEN BARU C-112/C-113/C-114 ===")
    new_links = [
        ("C-113/C-114 openstreetmap.org/copyright (atribusi basemap dua atlas baru dan dua tantangan baru)", "https://www.openstreetmap.org/copyright"),
        ("C-113 openstreetmap.org beranda (basemap dua atlas baru)", "https://www.openstreetmap.org/"),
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
    print("=== 4. KONSISTENSI RUJUKAN BARU ===")
    atlas = json.load(open("content/curated/atlas.json"))["atlas"]
    atlas_ids = {a["id"] for a in atlas}
    for nid in ("atlas-pesisir-berbatu", "atlas-sungai-kota"):
        assert nid in atlas_ids, f"id atlas baru hilang: {nid}"
    chal = json.load(open("content/curated/challenges.json"))["challenges"]
    chal_ids = {c["id"] for c in chal}
    for nid in ("chal-tebing-gelombang", "chal-sungai-kota-tata-air"):
        assert nid in chal_ids, f"id tantangan baru hilang: {nid}"
    asm = json.load(open("content/curated/assessments.json"))["assessments"]
    asm_ids = {a["id"] for a in asm}
    for nid in ("quiz-atlas-teluk", "quiz-atlas-sabana"):
        assert nid in asm_ids, f"id kuis baru hilang: {nid}"
    print("  id baru atlas, tantangan, dan kuis semuanya terpasang")
    print("  total atlas:", len(atlas), "| total tantangan:", len(chal), "| total kuis:", len(asm))

    print()
    print("=== 5. RINGKASAN ===")
    bad = [(l, c) for l, c in results.items() if c not in ("200", "403", "000")]
    for label, code in bad:
        print(f"  PERIKSA ULANG: {label} -> {code}")
    print("SELESAI" if ok else "ADA MASALAH")

if __name__ == "__main__":
    main()
