import { getBibliography } from "@/lib/content";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { BookOpen } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Perpustakaan Penelitian" };

const CATEGORY_LABELS: Record<string, string> = {
  textbooks: "Buku teks akademik",
  official_sources: "Sumber resmi universitas dan pemerintah",
  software_documentation: "Dokumentasi perangkat lunak geospasial",
  data_portals: "Portal data geospasial",
};

export default function LibraryPage() {
  const bib = getBibliography();
  const entries = Object.entries(bib);

  return (
    <div className="flex min-h-screen flex-col">
      <header className="sticky top-0 z-40 h-14 border-b border-border bg-background/85 backdrop-blur">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 h-full flex items-center justify-between">
          <div className="font-display">Terra OS: Perpustakaan Penelitian</div>
          <nav className="flex items-center gap-4 text-sm text-muted-foreground">
            <a href="/glosarium" className="hover:text-foreground">Glosarium</a>
            <a href="/indonesia" className="hover:text-foreground">Geografi Indonesia</a>
            <a href="/" className="hover:text-foreground">Beranda</a>
          </nav>
        </div>
      </header>
      <main className="flex-1 mx-auto w-full max-w-5xl px-4 sm:px-6 py-6 space-y-6">
        <div>
          <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">perpustakaan penelitian</div>
          <h1 className="mt-1.5 font-display text-3xl">Referensi Akademik Terkurasi</h1>
          <p className="mt-2 text-muted-foreground max-w-3xl">
            Bibliografi terkurasi dari korpus riset (75 entri nyata) plus direktori sumber resmi. Setiap referensi dapat
            dilacak ke penerbitnya. Referensi yang hanya teridentifikasi melalui pencarian ditandai apa adanya; tidak ada
            DOI atau URL yang difabrikasi.
          </p>
        </div>

        {entries.map(([cat, items]) => (
          <section key={cat}>
            <h2 className="font-display text-2xl mb-3">{CATEGORY_LABELS[cat] ?? cat}</h2>
            <div className="grid gap-3">
              {items.map((raw, i) => {
                const it = raw as Record<string, unknown>;
                const cite = String(it.citation ?? it.ref ?? it.reference ?? JSON.stringify(it));
                const note = String(it.note ?? it.verification ?? "");
                return (
                  <Card key={i}>
                    <CardContent className="pt-4">
                      <div className="flex items-start gap-3">
                        <BookOpen className="mt-1 h-4 w-4 text-mineral-blue shrink-0" />
                        <div>
                          <p className="text-sm leading-relaxed">{cite}</p>
                          {note && <Badge variant="outline" className="mt-1.5 font-tech text-[9px]">{note}</Badge>}
                        </div>
                      </div>
                    </CardContent>
                  </Card>
                );
              })}
            </div>
          </section>
        ))}

        <Card className="border-dashed">
          <CardHeader><CardTitle className="text-base">Cara membaca sumber ilmiah</CardTitle></CardHeader>
          <CardContent className="text-sm text-muted-foreground space-y-2 leading-relaxed">
            <p>Mulai dari abstrak dan kesimpulan untuk kerangka, lalu baca metode secara kritis: perancangan data, sampel, dan analisis menentukan validitas klaim.</p>
            <p>Pisahkan temuan (apa yang diukur) dari interpretasi (apa yang penulis klaim). Buat catatan dengan sitasi lengkap sejak awal.</p>
            <p>Periksa jurnal: SINTA untuk jurnal nasional, Scopus untuk internasional. Jangan mengutip sumber yang tidak Anda baca.</p>
          </CardContent>
        </Card>
      </main>
      <footer className="border-t border-border px-6 py-4 font-tech text-[11px] text-muted-foreground mt-auto">
        Daftar lengkap dengan status verifikasi per sumber ada di deliverable riset Official_Syllabus_Sources.pdf.
      </footer>
    </div>
  );
}
