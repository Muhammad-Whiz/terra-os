#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C-136: sweep produksi ATURAN DEPLOY WAJIB.
24 rute statis x 2 domain + 2 halaman detail lab dinamis x 2 domain,
lalu spot check HTML produksi untuk konten baru Batch C-26
(Rawa Pasang Surut dan Petak Airnya, Ladang Berpindah dan Mosaik Tepi Hutan, Tantangan 37, Tantangan 38)."""
import subprocess, sys

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/122 Safari/537.36"
DOMS = ["https://terraos-core.vercel.app", "https://terraos-platform.vercel.app"]
ROUTES = ["/", "/masuk", "/daftar", "/atlas", "/glosarium", "/indonesia", "/kurikulum",
          "/perpustakaan", "/visual", "/pengaturan", "/platform/dashboard", "/platform/akademi",
          "/platform/lab", "/platform/data", "/platform/proyek", "/platform/tantangan",
          "/platform/kompetensi", "/platform/portofolio", "/platform/komunitas",
          "/platform/peluang", "/platform/ai", "/platform/catatan", "/platform/program",
          "/platform/admin"]
DYN = ["/platform/lab/maplibre-03-popup-hover", "/platform/lab/qgis-graduated-simbologi"]

def get(url):
    r = subprocess.run(["curl", "-s", "-L", "-A", UA, "--compressed", "--max-time", "45",
                        "-w", "\n__CODE__%{http_code}", url],
                       capture_output=True, text=True, timeout=60)
    body, _, code = r.stdout.rpartition("\n__CODE__")
    return code.strip(), body

def main():
    fails = []
    for dom in DOMS:
        for route in ROUTES + DYN:
            code, body = get(dom + route)
            ok = code == "200" and len(body) > 500
            if not ok:
                fails.append((dom, route, code, len(body)))
            print(f"  [{code} {len(body):>6}b] {dom}{route}" + ("" if ok else "  <-- GAGAL"))
    print(f"\nTotal rute: {len(ROUTES + DYN) * 2}; gagal: {len(fails)}")

    print("\n=== SPOT CHECK HTML PRODUKSI KONTEN BARU C-25 ===")
    checks = [
        ("/atlas", "Rawa Pasang Surut dan Petak Airnya", 2),
        ("/atlas", "Ladang Berpindah dan Mosaik Tepi Hutan", 2),
        ("/platform/tantangan", "Tantangan 37", 2),
        ("/platform/tantangan", "Tantangan 38", 2),
    ]
    bad = []
    for dom in DOMS:
        for route, needle, minimum in checks:
            code, body = get(dom + route)
            n = body.count(needle)
            ok = code == "200" and n >= minimum
            print(f"  [{code}] {dom}{route}: '{needle}' x{n} (min {minimum})" + ("" if ok else "  <-- GAGAL"))
            if not ok:
                bad.append((dom, route, needle, n))
    if fails or bad:
        print("SWEEP GAGAL")
        sys.exit(1)
    print("SWEEP SELESAI SEMUA OK")

if __name__ == "__main__":
    main()
