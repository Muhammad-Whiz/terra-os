import { DiagramsGallery } from "@/components/shared/diagrams-gallery";
import { DIAGRAMS } from "@/components/shared/diagrams-registry";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Laboratorium Visual" };

export default function VisualPage() {
  return (
    <div className="flex min-h-screen flex-col">
      <header className="sticky top-0 z-40 h-14 border-b border-border bg-background/85 backdrop-blur">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 h-full flex items-center justify-between">
          <div className="font-display">Terra OS: Laboratorium Visual</div>
          <nav className="flex items-center gap-4 text-sm text-muted-foreground">
            <a href="/atlas" className="hover:text-foreground">Atlas Bumi (peta riil)</a>
            <a href="/" className="hover:text-foreground">Beranda</a>
          </nav>
        </div>
      </header>
      <main className="flex-1 mx-auto w-full max-w-6xl px-4 sm:px-6 py-6 space-y-5">
        <div>
          <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">laboratorium visual</div>
          <h1 className="mt-1.5 font-display text-3xl">Diagram Ilmiah Orisinal</h1>
          <p className="mt-2 text-muted-foreground max-w-3xl">
            Sepuluh diagram ilustratif orisinal untuk mengajarkan struktur dan proses. Diagram adalah ilustrasi konseptual:
            kami membedakannya tegas dari peta riil di Atlas Bumi yang berbasis data tile resmi. Setiap diagram membawa
            keterangan provenance dan pertanyaan analitis.
          </p>
        </div>
        <DiagramsGallery diagrams={DIAGRAMS} />
      </main>
      <footer className="border-t border-border px-6 py-4 font-tech text-[11px] text-muted-foreground mt-auto">
        Semua diagram digambar ulang oleh Terra OS sebagai SVG orisinal untuk pengajaran; bukan hasil salinan.
      </footer>
    </div>
  );
}
