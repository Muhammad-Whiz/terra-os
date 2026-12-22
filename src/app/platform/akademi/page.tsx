import Link from "next/link";
import { getSubjects, getSubjectModule, DIVISIONS } from "@/lib/content";
import { Badge } from "@/components/ui/badge";
import { GraduationCap, Layers, ChevronRight, CheckCircle2 } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Akademi: 123 Mata Kuliah" };

export default async function AcademyPage({ searchParams }: { searchParams: Promise<{ div?: string }> }) {
  const { div } = await searchParams;
  const subjects = getSubjects();
  const active = div && DIVISIONS.some((d) => d.key === div) ? div : null;
  const filtered = active ? subjects.filter((s) => s.code.startsWith(active)) : subjects;

  const grouped = DIVISIONS.map((d) => ({
    ...d,
    subjects: filtered.filter((s) => s.code.startsWith(d.key + "-")),
  })).filter((g) => g.subjects.length > 0);

  const totalSubtopics = subjects.reduce((a, s) => a + s.topics.reduce((x, t) => x + t.subtopics.length, 0), 0);

  return (
    <div className="space-y-6 max-w-6xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">terra academy</div>
        <h1 className="mt-1.5 font-display text-3xl">Akademi: Mata Kuliah dan Pengetahuan</h1>
        <p className="mt-2 text-muted-foreground max-w-3xl">
          {subjects.length} mata kuliah geografi dan kebumian (S1 sampai pascasarjana) dalam {DIVISIONS.length} divisi akademik,
          mencakup {totalSubtopics.toLocaleString("id-ID")} subtopik. Setiap mata kuliah memuat deskripsi, tujuan, konsep,
          teori, contoh Indonesia, latihan, dan referensi terverifikasi.
        </p>
      </div>

      {/* Division filter */}
      <div className="flex flex-wrap gap-2">
        <Badge asChild variant={active ? "outline" : "default"} className="cursor-pointer">
          <Link href="/platform/akademi">Semua divisi</Link>
        </Badge>
        {DIVISIONS.map((d) => (
          <Badge key={d.key} asChild variant={active === d.key ? "default" : "outline"} className="cursor-pointer font-tech text-[10px]">
            <Link href={`/platform/akademi?div=${d.key}`}>{d.key}: {d.nameId}</Link>
          </Badge>
        ))}
      </div>

      {grouped.map((g) => (
        <section key={g.key} className="rounded-3xl border border-border bg-card p-5 sm:p-6">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h2 className="font-display text-2xl">{g.nameId}</h2>
            <span className="font-tech text-[11px] text-muted-foreground">{g.key}: {g.name} | {g.subjects.length} mata kuliah</span>
          </div>
          <div className="mt-4 grid gap-2 sm:grid-cols-2 xl:grid-cols-3">
            {g.subjects.map((s) => {
              const mod = getSubjectModule(s.code);
              const nSub = s.topics.reduce((a, t) => a + t.subtopics.length, 0);
              return (
                <Link key={s.code} href={`/platform/akademi/${s.code}`} className="group flex items-start justify-between gap-2 rounded-xl border border-border px-4 py-3 hover:border-moss/60 transition-colors">
                  <div className="min-w-0">
                    <div className="flex items-center gap-2">
                      <span className="font-tech text-[10px] text-mineral-blue">{s.code}</span>
                      {mod && <CheckCircle2 className="h-3 w-3 text-moss shrink-0" aria-label="Modul Bahasa Indonesia tersedia" />}
                    </div>
                    <div className="mt-1 text-sm font-medium leading-snug line-clamp-2">{mod ? mod.nameId : s.title}</div>
                    <div className="mt-1 text-[11px] text-muted-foreground">{nSub} subtopik | {mod ? mod.credits.replace("SKS", "").trim() : s.credits.replace("SKS", "").trim()} SKS</div>
                  </div>
                  <ChevronRight className="mt-1 h-4 w-4 shrink-0 text-muted-foreground group-hover:text-forest-core transition-colors" />
                </Link>
              );
            })}
          </div>
        </section>
      ))}

      <div className="rounded-2xl border border-dashed border-border p-5 text-sm text-muted-foreground leading-relaxed">
        <div className="flex items-center gap-2 mb-2 font-medium text-foreground"><Layers className="h-4 w-4 text-field-ochre" /> Keterangan</div>
        Ikon tanda centang menandai mata kuliah yang modulnya telah ditulis penuh dalam Bahasa Indonesia akademik.
        Data kurikulum (level, semester, SKS) berasal dari korpus riset kurikulum nasional dengan status verifikasinya masing-masing.
      </div>
    </div>
  );
}
