import Link from "next/link";
import { getCurated } from "@/lib/content";
import { TerraMark } from "@/components/shared/terra-mark";
import { AtlasView } from "@/components/shared/atlas-view";
import { Map } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Atlas Bumi" };

type AtlasEntry = {
  id: string; title: string; subtitle: string; kind: string;
  mapStyle: { basemap: string; center: [number, number]; zoom: number };
  bbox: [number, number, number, number];
  source: string; sourceDate: string; scale: string; legend: string[];
  orientation: string; projection: string; scientificExplanation: string;
  geographicInterpretation: string; analyticalQuestions: string[];
};

export default async function AtlasPage() {
  const { atlas } = getCurated<{ atlas: AtlasEntry[] }>("atlas")!;
  const first = atlas[0];
  return (
    <div className="flex min-h-screen flex-col">
      <header className="sticky top-0 z-40 h-14 border-b border-border bg-background/85 backdrop-blur">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 h-full flex items-center justify-between">
          <Link href="/" className="flex items-center gap-2.5 font-display">
            <TerraMark small />
            <span>Terra OS: Atlas Bumi</span>
          </Link>
          <nav aria-label="Navigasi atlas" className="flex items-center gap-1 text-sm text-muted-foreground">
            <Link href="/platform/data" className="rounded-md px-2.5 py-2 hover:bg-accent/60 hover:text-foreground transition-colors">Data Explorer</Link>
            <Link href="/masuk" className="rounded-md px-2.5 py-2 hover:bg-accent/60 hover:text-foreground transition-colors">Masuk</Link>
          </nav>
        </div>
      </header>
      <main className="flex-1 mx-auto w-full max-w-6xl px-4 sm:px-6 py-8 space-y-6">
        <div className="animate-in fade-in slide-in-from-bottom-2 duration-700 fill-mode-both">
          <div className="flex flex-wrap items-end justify-between gap-3">
            <div>
              <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">atlas bumi</div>
              <h1 className="mt-2 font-display text-3xl sm:text-4xl text-balance">Peta dengan Data Riil dan Provenance</h1>
            </div>
            <span className="inline-flex items-center gap-1.5 rounded-full border border-border bg-card px-3 py-1.5 font-tech text-[11px] text-muted-foreground">
              <Map className="h-3 w-3 text-moss dark:text-chart-4" aria-hidden="true" />
              {atlas.length} entri peta
            </span>
          </div>
          <p className="mt-3 text-muted-foreground max-w-3xl leading-relaxed">
            Setiap entri memuat judul, sumber data, tanggal, skala, legenda, orientasi, proyeksi, penjelasan ilmiah,
            interpretasi geografis, dan pertanyaan analitis. Peta riil (tile resmi beratribusi) dibedakan tegas dari
            diagram ilustratif di Laboratorium Visual.
          </p>
        </div>
        <AtlasView entries={atlas} initialId={first?.id} />
      </main>
      <footer className="mt-auto border-t border-border/80 bg-paper-white dark:bg-card">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 py-5 font-tech text-[11px] text-muted-foreground">
          Atribusi tile: OpenStreetMap (ODbL), OpenTopoMap (CC-BY-SA), SRTM. Data riil; proyeksi web mercator memiliki distorsi area.
        </div>
      </footer>
    </div>
  );
}
