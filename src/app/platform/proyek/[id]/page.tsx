import { notFound } from "next/navigation";
import Link from "next/link";
import { getCurated } from "@/lib/content";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Clock, Target, Database, FolderGit2, ListOrdered, ShieldAlert, ArrowLeft } from "lucide-react";
import { ProjectSubmit } from "@/components/shared/project-submit";
import type { Metadata } from "next";

type Project = {
  id: string; title: string; category: string; difficulty: string; hours: number;
  problem: string; context: string; question: string; objectives: string[];
  skills: string[]; prerequisites: string[]; datasets: string[]; software: string[];
  workflow: string[]; methodology: string; limitations: string;
  deliverables: string[]; rubric: { criterion: string; weight: number }[]; references: string[];
};

export const metadata: Metadata = { title: "Proyek" };

export default async function ProjectPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const { projects } = getCurated<{ projects: Project[] }>("projects")!;
  const p = projects.find((x) => x.id === id);
  if (!p) notFound();

  return (
    <div className="max-w-3xl space-y-6">
      <Link href="/platform/proyek" className="inline-flex items-center gap-1.5 font-tech text-[11px] text-muted-foreground hover:text-foreground">
        <ArrowLeft className="h-3 w-3" /> Semua proyek
      </Link>
      <header className="rounded-3xl border border-border bg-card p-6 sm:p-8">
        <div className="flex flex-wrap items-center gap-2">
          <Badge variant="secondary" className="font-tech text-[10px]"><Clock className="mr-1 h-3 w-3" />{p.hours} jam</Badge>
          <Badge variant="outline" className="font-tech text-[10px]">{p.category}</Badge>
          <Badge variant="outline" className="font-tech text-[10px]">{p.difficulty}</Badge>
        </div>
        <h1 className="mt-3 font-display text-3xl leading-tight">{p.title}</h1>
        <p className="mt-3 text-[15px] leading-relaxed">{p.problem}</p>
        <div className="mt-4 rounded-xl border border-mineral-blue/40 bg-mineral-blue/5 p-4">
          <div className="font-tech text-[10px] uppercase tracking-wide text-mineral-blue mb-1.5">Pertanyaan penelitian</div>
          <p className="text-sm font-medium leading-relaxed">{p.question}</p>
        </div>
      </header>

      <div className="grid gap-4 sm:grid-cols-2">
        <Card>
          <CardHeader className="pb-2"><CardTitle className="text-sm flex items-center gap-1.5"><Target className="h-3.5 w-3.5 text-moss" /> Tujuan belajar</CardTitle></CardHeader>
          <CardContent><ul className="space-y-1 text-xs text-muted-foreground list-disc list-inside">{p.objectives.map((o) => <li key={o}>{o}</li>)}</ul></CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2"><CardTitle className="text-sm flex items-center gap-1.5"><Database className="h-3.5 w-3.5 text-mineral-blue" /> Data & perangkat</CardTitle></CardHeader>
          <CardContent className="text-xs text-muted-foreground space-y-1.5">
            <p>Dataset: {p.datasets.join(", ")}</p>
            <p>Software: {p.software.join(", ")}</p>
            <p>Prasyarat: {p.prerequisites.join("; ")}</p>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader><CardTitle className="text-lg flex items-center gap-2"><ListOrdered className="h-4 w-4 text-forest-core" /> Alur kerja</CardTitle></CardHeader>
        <CardContent>
          <ol className="space-y-2.5">
            {p.workflow.map((w, i) => (
              <li key={i} className="flex gap-3">
                <span className="shrink-0 h-6 w-6 rounded-lg bg-forest-core text-primary-foreground grid place-items-center font-tech text-xs">{i + 1}</span>
                <p className="text-sm leading-relaxed">{w}</p>
              </li>
            ))}
          </ol>
          <div className="mt-4 grid gap-3 sm:grid-cols-2 text-xs">
            <div className="rounded-xl border border-border p-3.5">
              <div className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground mb-1">Metodologi</div>
              <p className="leading-relaxed">{p.methodology}</p>
            </div>
            <div className="rounded-xl border border-border p-3.5">
              <div className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground mb-1">Luaran wajib</div>
              <ul className="list-disc list-inside space-y-0.5 leading-relaxed">{p.deliverables.map((d) => <li key={d}>{d}</li>)}</ul>
            </div>
          </div>
        </CardContent>
      </Card>

      <Alert className="border-destructive/40 bg-destructive/5">
        <ShieldAlert className="h-4 w-4" />
        <AlertTitle>Keterbatasan metodologis (wajib dipahami)</AlertTitle>
        <AlertDescription>{p.limitations}</AlertDescription>
      </Alert>

      <Card>
        <CardHeader><CardTitle className="text-lg">Rubrik penilaian</CardTitle></CardHeader>
        <CardContent>
          <ul className="space-y-2">
            {p.rubric.map((r) => (
              <li key={r.criterion} className="flex items-center justify-between gap-3 text-sm rounded-lg border border-border px-3.5 py-2">
                <span>{r.criterion}</span>
                <span className="font-tech text-xs text-muted-foreground shrink-0">{r.weight}%</span>
              </li>
            ))}
          </ul>
        </CardContent>
      </Card>

      <Card>
        <CardHeader><CardTitle className="text-lg flex items-center gap-2"><FolderGit2 className="h-4 w-4 text-earth-clay" /> Kumpulkan proyek Anda</CardTitle></CardHeader>
        <CardContent><ProjectSubmit projectId={p.id} /></CardContent>
      </Card>
    </div>
  );
}
