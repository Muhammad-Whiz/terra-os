#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-135: audit peluang (curl officialLink, verifiedDate berjalan), verifikasi tautan
konten baru C-132/C-133/C-134, sweep em/en dash seluruh curated, validasi JSON + id unik,
konsistensi rujukan id baru.
Konvensi: 403 = bot-guard (hidup); 000 = tak terjangkau dari sandbox (tidak diklaim mati).
Bulan berjalan tetap 2026-12 (audit terakhir hari ini): tautan hidup 200 mempertahankan
verifiedDate 2026-12; hanya diperbarui bila nilainya berbeda dari bulan berjalan."""
import json, glob, subprocess, copy

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/122 Safari/537.36"
CUR_MONTH = "2026-12"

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
    opp_path = "content/curated/opportunities.json"
    opp_data = json.load(open(opp_path, encoding="utf-8"))
    snapshot = copy.deepcopy(opp_data)
    changed = []
    for o in opp_data["opportunities"]:
        link = o.get("officialLink")
        status = o["verification"]["status"] if isinstance(o.get("verification"), dict) else o["verification"]
        if not link or status == "TERRA_ORIGINAL":
            print(f"  {o['id']}: {status} (tanpa tautan, dilewati, verifiedDate tetap {o.get('verifiedDate')})")
            continue
        code1 = curl(link)
        code2 = curl(link) if code1 in ("000", "521", "ERR") else code1
        if code1 == "200":
            old = o.get("verifiedDate")
            if old != CUR_MONTH:
                o["verifiedDate"] = CUR_MONTH
                changed.append((o["id"], old, CUR_MONTH))
            verdict = f"hidup, verifiedDate tetap {o.get('verifiedDate')}"
        elif code1 == "403":
            verdict = "bot-guard 403, hidup, verifiedDate tetap " + str(o.get("verifiedDate"))
        else:
            verdict = f"ulang: {code2}, tidak diklaim mati, verifiedDate tetap {o.get('verifiedDate')}"
        print(f"  {o['id']}: {code1} {verdict}")

    if changed:
        with open(opp_path, "w", encoding="utf-8") as f:
            json.dump(opp_data, f, ensure_ascii=False, indent=2)
            f.write("\n")

    # Penegasan: hanya field verifiedDate yang berubah (atau tidak ada yang berubah)
    after = json.load(open(opp_path, encoding="utf-8"))["opportunities"]
    before = snapshot["opportunities"]
    assert len(after) == len(before)
    id_before = {x["id"]: x for x in before}
    changed_ids = {c[0] for c in changed}
    for x in after:
        xb = id_before[x["id"]]
        if x["id"] in changed_ids:
            assert xb["verifiedDate"] != x["verifiedDate"] and x["verifiedDate"] == CUR_MONTH
        else:
            assert json.dumps(x, ensure_ascii=False, sort_keys=True) == json.dumps(xb, ensure_ascii=False, sort_keys=True), f"entri {x['id']} berubah tanpa izin"
    print(f"  terverifikasi: {len(changed)} entri diperbarui (atau tidak ada), seluruh entri lain byte-identik")

    print()
    print("=== 2. VERIFIKASI TAUTAN KONTEN BARU C-132/C-133/C-134 ===")
    new_links = [
        ("C-133/C-134 openstreetmap.org/copyright (atribusi basemap dua atlas baru dan dua tantangan baru)", "https://www.openstreetmap.org/copyright"),
        ("C-133 openstreetmap.org beranda (basemap dua atlas baru)", "https://www.openstreetmap.org/"),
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
    chal = json.load(open("content/curated/challenges.json"))["challenges"]
    chal_ids = {c["id"] for c in chal}
    asm = json.load(open("content/curated/assessments.json"))["assessments"]
    asm_ids = {a["id"] for a in asm}
    for nid in ("atlas-rawa-pasang-surut", "atlas-ladang-berpindah"):
        assert nid in atlas_ids, f"id atlas baru hilang: {nid}"
    for nid in ("chal-rawa-saluran", "chal-ladang-mosaik"):
        assert nid in chal_ids, f"id tantangan baru hilang: {nid}"
    for nid in ("quiz-atlas-gumuk", "quiz-atlas-kawah"):
        assert nid in asm_ids, f"id kuis baru hilang: {nid}"
    for cid, refs in (
        ("chal-rawa-saluran", ["atlas-rawa-pasang-surut", "atlas-coastal-mangrove", "atlas-tambak-pesisir", "atlas-coastal-flood", "atlas-pangan-lokal"]),
        ("chal-ladang-mosaik", ["atlas-ladang-berpindah", "atlas-forest-function", "atlas-terasering-sawah", "atlas-drought-agriculture"]),
    ):
        prob = next(c["problem"] for c in chal if c["id"] == cid)
        for r in refs:
            assert f"({r})" in prob, f"{cid} kehilangan rujukan ({r})"
    for aid in ("atlas-gumuk-pasir", "atlas-danau-kawah"):
        assert aid in atlas_ids
    # lessonId kuis baru menunjuk atlas yang benar
    for qid, lesson in (("quiz-atlas-gumuk", "atlas-gumuk-pasir"), ("quiz-atlas-kawah", "atlas-danau-kawah")):
        q = next(a for a in asm if a["id"] == qid)
        assert q["lessonId"] == lesson and lesson in atlas_ids, f"lessonId {qid} salah"
    print("  id baru atlas, tantangan, dan kuis semuanya terpasang dan saling konsisten")
    print("  total atlas:", len(atlas), "| total tantangan:", len(chal), "| total kuis:", len(asm))

    print()
    print("=== 5. RINGKASAN ===")
    bad = [(l, c) for l, c in results.items() if c not in ("200", "403", "000")]
    for label, code in bad:
        print(f"  PERIKSA ULANG: {label} -> {code}")
    print("SELESAI" if ok else "ADA MASALAH")

if __name__ == "__main__":
    main()
