#!/usr/bin/env python3
"""C-26: quarterly opportunities audit.
Curl results (2026-11-22 UTC / 2026-11 running quarter, Asia/Karachi):
  big.go.id 200 ALIVE, bmkg.go.id 200 ALIVE, openstreetmap.id 000 DEAD,
  lpdp.kemenkeu.go.id 200 ALIVE, docs.qgis.org 200 ALIVE,
  dataspace.copernicus.eu 200 ALIVE, hotosm.org 302->200 ALIVE (flaky redirect, alive).
Updates verifiedDate to the running quarter for verified-live links; keeps EXPIRED
status for dead links (date refreshed to the audit quarter); TERRA_ORIGINAL untouched.
"""
import json

PATH = "/home/z/my-project/content/curated/opportunities.json"
QUARTER = "2026-11"

# link -> (alive, verification_note)
AUDIT = {
    "https://big.go.id": True,
    "https://www.bmkg.go.id": True,
    "https://www.openstreetmap.id/": False,
    "https://lpdp.kemenkeu.go.id": True,
    "https://docs.qgis.org/": True,
    "https://dataspace.copernicus.eu/": True,
    "https://www.hotosm.org/": True,
}

with open(PATH, encoding="utf-8") as f:
    d = json.load(f)

changed = []
for o in d["opportunities"]:
    link = o.get("officialLink")
    if not link or link not in AUDIT:
        continue  # TERRA_ORIGINAL / no link: untouched
    alive = AUDIT[link]
    old_date = o.get("verifiedDate")
    if alive:
        # refresh quarter stamp; keep the sourcing label (VERIFIED_SEARCH / VERIFIED_FETCHED)
        if o.get("verification") == "EXPIRED":
            o["verification"] = "VERIFIED_SEARCH"
        o["verifiedDate"] = QUARTER
        changed.append((o["id"], "ALIVE", old_date, QUARTER))
    else:
        o["verification"] = "EXPIRED"
        o["verifiedDate"] = QUARTER  # date of the latest audit that found it dead
        changed.append((o["id"], "DEAD", old_date, QUARTER))

d["note"] = (
    "Hanya peluang yang dapat diverifikasi lewat portal resmi. Tanpa tanggal batas waktu yang "
    "dapat diverifikasi, tidak ada tanggal di cantumkan; pengguna diarahkan ke portal resmi. "
    "Audit tautan kuartal " + QUARTER + ": enam tautan resmi hidup (HTTP 200), satu kedaluwarsa "
    "(openstreetmap.id). Peluang yang kedaluwarsa akan ditandai pada pembaruan berikutnya."
)

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

# validation
with open(PATH, encoding="utf-8") as f:
    d2 = json.load(f)
raw = open(PATH, encoding="utf-8").read()
assert d2["note"] is not None and len(d2["opportunities"]) == 8
em = raw.count("\u2014")
en = raw.count("\u2013")
print("JSON valid; opportunities =", len(d2["opportunities"]), "; EM DASH:", em, "; EN DASH:", en)
for row in changed:
    print("  ", row)
for o in d2["opportunities"]:
    print("  ", o["id"], "|", o["verification"], "|", o["verifiedDate"])
