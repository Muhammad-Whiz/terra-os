import { notFound } from "next/navigation";
import Link from "next/link";
import { getCurated } from "@/lib/content";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Clock, Target, Database, Wrench, FlaskConical, AlertTriangle, ArrowLeft, ListOrdered, CheckCircle2 } from "lucide-react";
import { ExerciseSubmit } from "@/components/shared/exercise-submit";
import type { Metadata } from "next";

type Lab = {
  id: string; title: string; difficulty: string; minutes: number;
  software: string[]; objectives: string[]; scenario: string; prerequisites: string[];
  dataset: string; steps: string[]; scientificExplanation: string; expectedOutput: string;
  commonMistakes: string[]; troubleshooting: string[]; challenge: string; assessment: string;
  references: string[];
};

export const metadata: Metadata = { title: "Praktikum" };

export default async function LabPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const { labs } = getCurated<{ labs: Lab[] }>("labs")!;
  const lab = labs.find((l) => l.id === id);
  if (!lab) notFound();

  return (
    <div className="max-w-3xl space-y-6">
      <Link href="/platform/lab" className="inline-flex items-center gap-1.5 font-tech text-[11px] text-muted-foreground hover:text-foreground">
        <ArrowLeft className="h-3 w-3" /> Semua praktikum
      </Link>
      <header className="rounded-3xl border border-border bg-card p-6 sm:p-8">
        <div className="flex flex-wrap items-center gap-2">
          <Badge variant="secondary" className="font-tech text-[10px]"><Clock className="mr-1 h-3 w-3" />{lab.minutes} menit</Badge>
          <Badge variant="outline" className="font-tech text-[10px]">{lab.difficulty}</Badge>
          {lab.software.map((s) => <Badge key={s} variant="outline" className="font-tech text-[10px]">{s}</Badge>)}
        </div>
        <h1 className="mt-3 font-display text-3xl leading-tight">{lab.title}</h1>
        <p className="mt-3 text-[15px] leading-relaxed text-muted-foreground"><span className="font-medium text-foreground">Skenario: </span>{lab.scenario}</p>
      </header>

      <div className="grid gap-4 sm:grid-cols-3">
        <Card>
          <CardHeader className="pb-2"><CardTitle className="text-sm flex items-center gap-1.5"><Target className="h-3.5 w-3.5 text-moss" /> Tujuan</CardTitle></CardHeader>
          <CardContent><ul className="space-y-1 text-xs text-muted-foreground list-disc list-inside">{lab.objectives.map((o) => <li key={o}>{o}</li>)}</ul></CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2"><CardTitle className="text-sm flex items-center gap-1.5"><Database className="h-3.5 w-3.5 text-mineral-blue" /> Data & prasyarat</CardTitle></CardHeader>
          <CardContent className="text-xs text-muted-foreground space-y-1.5">
            <p>{lab.dataset}</p>
            <p>Prasyarat: {lab.prerequisites.join("; ") || "tidak ada"}</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2"><CardTitle className="text-sm flex items-center gap-1.5"><CheckCircle2 className="h-3.5 w-3.5 text-field-ochre" /> Hasil akhir</CardTitle></CardHeader>
          <CardContent><p className="text-xs text-muted-foreground">{lab.expectedOutput}</p></CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader><CardTitle className="text-lg flex items-center gap-2"><ListOrdered className="h-4 w-4 text-forest-core" /> Alur kerja langkah demi langkah</CardTitle></CardHeader>
        <CardContent>
          <ol className="space-y-3">
            {lab.steps.map((s, i) => (
              <li key={i} className="flex gap-3">
                <span className="shrink-0 h-6 w-6 rounded-lg bg-forest-core text-primary-foreground grid place-items-center font-tech text-xs">{i + 1}</span>
                <p className="text-sm leading-relaxed">{s}</p>
              </li>
            ))}
          </ol>
        </CardContent>
      </Card>

      <Card className="border-mineral-blue/40 bg-mineral-blue/5">
        <CardHeader><CardTitle className="text-lg flex items-center gap-2"><FlaskConical className="h-4 w-4 text-mineral-blue" /> Penjelasan ilmiah</CardTitle></CardHeader>
        <CardContent><p className="text-sm leading-relaxed">{lab.scientificExplanation}</p></CardContent>
      </Card>

      <div className="grid gap-4 md:grid-cols-2">
        <Card>
          <CardHeader><CardTitle className="text-base flex items-center gap-2"><AlertTriangle className="h-4 w-4 text-destructive" /> Kesalahan umum</CardTitle></CardHeader>
          <CardContent><ul className="space-y-1.5 text-sm text-muted-foreground list-disc list-inside">{lab.commonMistakes.map((m) => <li key={m}>{m}</li>)}</ul></CardContent>
        </Card>
        <Card>
          <CardHeader><CardTitle className="text-base flex items-center gap-2"><Wrench className="h-4 w-4 text-earth-clay" /> Pemecahan masalah</CardTitle></CardHeader>
          <CardContent><ul className="space-y-1.5 text-sm text-muted-foreground list-disc list-inside">{lab.troubleshooting.map((t) => <li key={t}>{t}</li>)}</ul></CardContent>
        </Card>
      </div>

      <Card className="border-field-ochre/40 bg-field-ochre/5">
        <CardHeader><CardTitle className="text-lg">Tantangan lanjutan</CardTitle></CardHeader>
        <CardContent><p className="text-sm leading-relaxed">{lab.challenge}</p></CardContent>
      </Card>

      <Card>
        <CardHeader><CardTitle className="text-lg">Penilaian praktikum</CardTitle></CardHeader>
        <CardContent className="space-y-4">
          <p className="text-sm leading-relaxed">{lab.assessment}</p>
          <ExerciseSubmit exerciseId={lab.id} label="Kirim ringkasan penilaian Anda" />
          <div>
            <div className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground mb-2">Referensi</div>
            <ul className="space-y-1 text-xs text-muted-foreground list-disc list-inside">{lab.references.map((r) => <li key={r}>{r}</li>)}</ul>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
