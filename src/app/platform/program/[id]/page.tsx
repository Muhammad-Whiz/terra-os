import Link from "next/link";
import { notFound } from "next/navigation";
import { getCurated } from "@/lib/content";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Clock, Target, CheckCircle2, ArrowRight, Wrench } from "lucide-react";
import type { Metadata } from "next";

type PathwayLesson = { id: string; title: string; summary: string; minutes: number };
type PathwayModule = { id: string; title: string; summary: string; lessons: PathwayLesson[] };
type Pathway = {
  id: string; title: string; description: string; targetLearner: string;
  outcomes: string[]; prerequisites: string[]; competencies: string[];
  estimatedHours: number; completionRequirements: string; modules: PathwayModule[];
};

export const metadata: Metadata = { title: "Jalur Belajar" };

export default async function PathwayDetail({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const pathways = getCurated<{ pathways: Pathway[] }>("pathways")!.pathways;
  const p = pathways.find((x) => x.id === id);
  if (!p) notFound();
  const totalLessons = p.modules.reduce((a, m) => a + m.lessons.length, 0);

  return (
    <div className="space-y-6 max-w-5xl">
      <div className="rounded-3xl border border-border bg-card p-6 sm:p-8">
        <Badge variant="secondary" className="font-tech text-[10px]"><Clock className="mr-1 h-3 w-3" />{p.estimatedHours} jam perkiraan</Badge>
        <h1 className="mt-3 font-display text-3xl">{p.title}</h1>
        <p className="mt-3 text-muted-foreground leading-relaxed max-w-3xl">{p.description}</p>
        <div className="mt-5 grid gap-4 sm:grid-cols-3 text-sm">
          <div className="rounded-xl border border-border p-3.5">
            <div className="flex items-center gap-1.5 text-muted-foreground font-tech text-[10px] uppercase tracking-wide"><Target className="h-3 w-3" /> Untuk siapa</div>
            <p className="mt-1.5 leading-relaxed">{p.targetLearner}</p>
          </div>
          <div className="rounded-xl border border-border p-3.5">
            <div className="flex items-center gap-1.5 text-muted-foreground font-tech text-[10px] uppercase tracking-wide"><Wrench className="h-3 w-3" /> Prasyarat</div>
            <p className="mt-1.5 leading-relaxed">{p.prerequisites.join("; ")}</p>
          </div>
          <div className="rounded-xl border border-border p-3.5">
            <div className="flex items-center gap-1.5 text-muted-foreground font-tech text-[10px] uppercase tracking-wide"><CheckCircle2 className="h-3 w-3" /> Kelulusan</div>
            <p className="mt-1.5 leading-relaxed">{p.completionRequirements}</p>
          </div>
        </div>
        <div className="mt-5">
          <div className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground mb-2">Hasil belajar</div>
          <ul className="grid gap-2 sm:grid-cols-2">
            {p.outcomes.map((o) => (
              <li key={o} className="flex gap-2 text-sm"><span className="mt-1.5 h-1.5 w-1.5 rounded-full bg-field-ochre shrink-0" />{o}</li>
            ))}
          </ul>
        </div>
      </div>

      <div className="space-y-4">
        <h2 className="font-display text-2xl">Modul ({p.modules.length} modul, {totalLessons} pelajaran)</h2>
        {p.modules.map((m, idx) => (
          <Card key={m.id}>
            <CardHeader>
              <CardTitle className="text-lg">
                <span className="font-tech text-sm text-muted-foreground mr-2">Modul {idx + 1}:</span>{m.title}
              </CardTitle>
              <p className="text-sm text-muted-foreground leading-relaxed">{m.summary}</p>
            </CardHeader>
            <CardContent className="space-y-1.5">
              {m.lessons.map((l) => (
                <Link key={l.id} href={`/platform/pelajaran/${l.id}`} className="group flex items-center justify-between gap-3 rounded-lg border border-border px-3.5 py-2.5 hover:border-moss/60 transition-colors">
                  <div className="min-w-0">
                    <div className="text-sm font-medium truncate">{l.title}</div>
                    <div className="text-xs text-muted-foreground line-clamp-1">{l.summary}</div>
                  </div>
                  <div className="flex items-center gap-2 shrink-0">
                    <span className="font-tech text-[10px] text-muted-foreground">{l.minutes} mnt</span>
                    <ArrowRight className="h-4 w-4 text-muted-foreground group-hover:text-forest-core transition-colors" />
                  </div>
                </Link>
              ))}
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
