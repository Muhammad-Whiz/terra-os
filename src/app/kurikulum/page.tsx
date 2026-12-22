import Link from "next/link";
import { getSubjects, getSubjectModule, DIVISIONS } from "@/lib/content";
import { Badge } from "@/components/ui/badge";
import { ChevronRight, GraduationCap } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Kurikulum Lengkap" };

export default function CurriculumPage() {
  const subjects = getSubjects();
  const grouped = DIVISIONS.map((d) => ({ ...d, subjects: subjects.filter((s) => s.code.startsWith(d.key + "-")) }));
  const totalSub = subjects.reduce((a, s) => a + s.topics.reduce((x, t) => x + t.subtopics.length, 0), 0);

  return (
    <div className="flex min-h-screen flex-col">
      <header className="sticky top-0 z-40 h-14 border-b border-border bg-background/85 backdrop-blur">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 h-full flex items-center justify-between">
          <div className="font-display">Terra OS: Kurikulum Lengkap</div>
          <nav className="flex items-center gap-4 text-sm text-muted-foreground">
            <a href="/platform/program" className="hover:text-foreground">Jalur Belajar</a>
            <a href="/indonesia" className="hover:text-foreground">Geografi Indonesia</a>
            <a href="/masuk" className="hover:text-foreground">Masuk</a>
          </nav>
        </div>
      </header>
      <main className="flex-1 mx-auto w-full max-w-6xl px-4 sm:px-6 py-6 space-y-6">
        <div>
          <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">kurikulum lengkap</div>
          <h1 className="mt-1.5 font-display text-3xl">123 Mata Kuliah, 11 Divisi Akademik</h1>
          <p className="mt-2 text-muted-foreground max-w-3xl">
            Kerangka kurikulum gabungan S1 sampai pascasarjana dari korpus riset kurikulum Indonesia:
            {totalSub.toLocaleString("id-ID")} subtopik, {subjects.reduce((a, s) => a + s.topics.length, 0)} topik.
            Struktur ini bukan silabus resmi satu universitas: data resmi universitas (UNP, UNNES, UGM, ULM, ITS, dan lainnya)
            dipetakan dengan status verifikasinya masing-masing dan tidak pernah digabung menjadi kurikulum fiktif.
          </p>
        </div>
        {grouped.map((g) => (
          <section key={g.key} className="rounded-3xl border border-border bg-card p-5 sm:p-6">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="font-display text-xl">{g.nameId}</h2>
              <span className="font-tech text-[11px] text-muted-foreground">{g.key}: {g.name} | {g.subjects.length} mata kuliah</span>
            </div>
            <div className="mt-3 flex flex-wrap gap-1.5">
              {g.subjects.map((s) => {
                const mod = getSubjectModule(s.code);
                return (
                  <Link key={s.code} href={`/platform/akademi/${s.code}`} className="group inline-flex items-center gap-1.5 rounded-lg border border-border bg-background px-3 py-1.5 text-xs hover:border-moss/60 transition-colors">
                    <span className="font-tech text-[9px] text-mineral-blue">{s.code}</span>
                    <span className="font-medium">{mod ? mod.nameId : s.title}</span>
                    {mod && <GraduationCap className="h-3 w-3 text-moss" />}
                    <ChevronRight className="h-3 w-3 text-muted-foreground group-hover:text-forest-core" />
                  </Link>
                );
              })}
            </div>
          </section>
        ))}
        <div className="rounded-2xl border border-dashed border-border p-5 text-sm text-muted-foreground leading-relaxed">
          <Badge variant="secondary" className="font-tech text-[10px] mb-2">status verifikasi</Badge>
          <p>
            Struktur kurikulum berasal dari riset dengan tiga status: VERIFIED_FETCHED (dokumen resmi diambil dan dibaca),
            VERIFIED_SEARCH (dikonfirmasi lewat hasil pencarian domain resmi), dan PATTERN (pola akademik yang disusun,
            bukan silabus resmi). Halaman ini menampilkan kerangka pengetahuan; halaman universitas di perpustakaan
            menampilkan sumber resmi per institusi.
          </p>
        </div>
      </main>
      <footer className="border-t border-border px-6 py-4 font-tech text-[11px] text-muted-foreground mt-auto">
        Sumber: korpus riset kurikulum Indonesia Terra OS (verifikasi terbuka di Perpustakaan Penelitian).
      </footer>
    </div>
  );
}
