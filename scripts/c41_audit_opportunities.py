#!/usr/bin/env python3
"""C-41: quarterly opportunities audit (BATCH C-7).
Curl results (2026-11-23 UTC / 2026-11 running quarter, Asia/Karachi):
  big.go.id 200 ALIVE, bmkg.go.id 200 ALIVE, lpdp.kemenkeu.go.id 200 ALIVE,
  docs.qgis.org 200 ALIVE, dataspace.copernicus.eu 200 ALIVE, hotosm.org 200 ALIVE,
  openstreetmap.id 000 DEAD (http://openstreetmap.id 301 -> https://openstreetmap.id/ 000,
  dua kali percobaan dengan retry, tidak terjangkau).
Keputusan (aturan audit yang sama dengan C-26): tautan hidup tetap terverifikasi dan
verifiedDate segarkan ke kuartal berjalan; tautan mati tetap EXPIRED dengan tanggal audit.
TERRA_ORIGINAL (opp-university-jobs) tanpa officialLink, tidak disentuh.
Karena audit C-26 juga pada kuartal 2026-11, nilai lapangan tidak berubah (idempoten);
skrip ini mendokumentasikan bukti audit ulang BATCH C-7.
"""
import json

PATH = "/home/z/my-project/content/curated/opportunities.json"
QUARTER = "2026-11"

# link -> alive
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
        if o.get("verification") == "EXPIRED":
            o["verification"] = "VERIFIED_SEARCH"
        o["verifiedDate"] = QUARTER
        changed.append((o["id"], "ALIVE", old_date, QUARTER))
    else:
        o["verification"] = "EXPIRED"
        o["verifiedDate"] = QUARTER
        changed.append((o["id"], "DEAD", old_date, QUARTER))

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

# validation
with open(PATH, encoding="utf-8") as f:
    d2 = json.load(f)
raw = open(PATH, encoding="utf-8").read()
assert len(d2["opportunities"]) == 8
em = raw.count("\u2014")
en = raw.count("\u2013")
print("JSON valid; opportunities =", len(d2["opportunities"]), "; EM DASH:", em, "; EN DASH:", en)
for row in changed:
    print("  audit:", row)
for o in d2["opportunities"]:
    print("  ", o["id"], "|", o["verification"], "|", o["verifiedDate"])
