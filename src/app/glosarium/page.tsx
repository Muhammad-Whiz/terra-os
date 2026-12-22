import { getGlossary } from "@/lib/content";
import { GlossaryClient } from "@/components/shared/glossary-client";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Glosarium Ilmiah" };

export default function GlossaryPage() {
  const glossary = getGlossary().filter((g) => g.term && g.definition);
  return (
    <div className="flex min-h-screen flex-col">
      <header className="sticky top-0 z-40 h-14 border-b border-border bg-background/85 backdrop-blur">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 h-full flex items-center justify-between">
          <div className="font-display">Terra OS: Glosarium Ilmiah</div>
          <nav className="flex items-center gap-4 text-sm text-muted-foreground">
            <a href="/perpustakaan" className="hover:text-foreground">Perpustakaan</a>
            <a href="/" className="hover:text-foreground">Beranda</a>
          </nav>
        </div>
      </header>
      <main className="flex-1 mx-auto w-full max-w-5xl px-4 sm:px-6 py-6 space-y-5">
        <div>
          <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">glosarium ilmiah</div>
          <h1 className="mt-1.5 font-display text-3xl">Glosarium ({glossary.length} istilah)</h1>
          <p className="mt-2 text-muted-foreground max-w-3xl">
            Terminologi geografi dan geospasial dari korpus riset. Gunakan pencarian untuk istilah cepat; istilah teknis
            Inggris dipertahankan dalam kurung bila lazim dalam praktik akademik.
          </p>
        </div>
        <GlossaryClient terms={glossary} />
      </main>
      <footer className="border-t border-border px-6 py-4 font-tech text-[11px] text-muted-foreground mt-auto">
        Definisi kompendium dari korpus riset Terra OS.
      </footer>
    </div>
  );
}
