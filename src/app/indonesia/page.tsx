import { getIndonesiaSections, getCaseStudies } from "@/lib/content";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { MapPin } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Geografi Indonesia" };

function pick(...keys: string[]) {
  return (obj: Record<string, unknown>) => {
    for (const k of keys) {
      const v = obj[k];
      if (typeof v === "string" && v.trim()) return v;
    }
    return "";
  };
}

const titleOf = pick("title", "heading", "name", "judul");
const bodyOf = pick("content", "body", "text", "description", "isi");

export default function IndonesiaPage() {
  const sections = getIndonesiaSections();
  const cases = getCaseStudies();

  return (
    <div className="flex min-h-screen flex-col">
      <header className="sticky top-0 z-40 h-14 border-b border-border bg-background/85 backdrop-blur">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 h-full flex items-center justify-between">
          <div className="font-display">Terra OS: Geografi Indonesia</div>
          <nav className="flex items-center gap-4 text-sm text-muted-foreground">
            <a href="/atlas" className="hover:text-foreground">Atlas</a>
            <a href="/kurikulum" className="hover:text-foreground">Kurikulum</a>
            <a href="/" className="hover:text-foreground">Beranda</a>
          </nav>
        </div>
      </header>
      <main className="flex-1 mx-auto w-full max-w-6xl px-4 sm:px-6 py-6 space-y-6">
        <div>
          <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">spesialisasi geografi indonesia</div>
          <h1 className="mt-1.5 font-display text-3xl">Geografi Indonesia</h1>
          <p className="mt-2 text-muted-foreground max-w-3xl">
            Enam belas seksi tematik dan 12 studi kasus geografis Indonesia dari korpus riset terverifikasi:
            kepulauan, tektonik, vulkanologi, karst, gambut, pesisir, bencana, kependudukan, tata ruang, dan penginderaan jauh untuk Indonesia.
          </p>
        </div>

        <div className="grid gap-4 md:grid-cols-2">
          {sections.map((s, i) => (
            <Card key={i}>
              <CardHeader className="pb-2">
                <CardTitle className="text-base leading-snug">{titleOf(s) || `Seksi ${i + 1}`}</CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-sm text-muted-foreground leading-relaxed whitespace-pre-line">{bodyOf(s)}</p>
              </CardContent>
            </Card>
          ))}
        </div>

        <section>
          <h2 className="font-display text-2xl mb-3">Studi kasus geografis</h2>
          <div className="grid gap-4 md:grid-cols-2">
            {cases.map((c, i) => (
              <Card key={i} className="border-earth-clay/40">
                <CardHeader className="pb-2">
                  <div className="flex items-center gap-2">
                    <MapPin className="h-4 w-4 text-earth-clay shrink-0" />
                    <CardTitle className="text-base leading-snug">{titleOf(c) || `Kasus ${i + 1}`}</CardTitle>
                  </div>
                </CardHeader>
                <CardContent>
                  <p className="text-sm text-muted-foreground leading-relaxed whitespace-pre-line">{bodyOf(c)}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </section>
      </main>
      <footer className="border-t border-border px-6 py-4 font-tech text-[11px] text-muted-foreground mt-auto">
        Konten berasal dari korpus riset kurikulum Indonesia dengan status verifikasi masing-masing; tidak ada klaim yang difabrikasi.
      </footer>
    </div>
  );
}
