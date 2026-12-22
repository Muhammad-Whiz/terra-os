import { getCurated } from "@/lib/content";
import { getSession } from "@/lib/auth";
import { db } from "@/lib/db";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Trophy, Database } from "lucide-react";
import { ChallengeSubmit } from "@/components/shared/challenge-submit";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Terra Challenge" };

export default async function ChallengePage() {
  const { challenges } = getCurated<{ challenges: { id: string; title: string; context: string; problem: string; objectives: string[]; datasets: string[]; software: string[]; methodologySuggestions: string[]; rules: string[]; criteria: string[] }[] }>("challenges")!;
  const session = await getSession();
  let subs: { id: string; challengeId: string; title: string; status: string }[] = [];
  try {
    subs = session ? await db.challengeSubmission.findMany({ where: { userId: session.uid } }) : [];
  } catch { /* no db */ }

  return (
    <div className="space-y-6 max-w-5xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">terra challenge</div>
        <h1 className="mt-1.5 font-display text-3xl">Terra Challenge</h1>
        <p className="mt-2 text-muted-foreground max-w-3xl">
          Tantangan geografis untuk diselesaikan dengan data riil. Karya orisinal, atribusi wajib, dan kejujuran
          keterbatasan adalah bagian dari penilaian.
        </p>
      </div>
      {subs.length > 0 && (
        <Card>
          <CardHeader className="pb-2"><CardTitle className="text-sm">Pengumpulan Anda</CardTitle></CardHeader>
          <CardContent className="flex flex-wrap gap-2">
            {subs.map((s) => (
              <Badge key={s.id} variant="outline" className="text-xs">{s.title} ({s.status})</Badge>
            ))}
          </CardContent>
        </Card>
      )}
      <div className="grid gap-4 md:grid-cols-2">
        {challenges.map((c) => (
          <Card key={c.id} className="flex flex-col">
            <CardHeader>
              <div className="flex items-center gap-2"><Trophy className="h-5 w-5 text-field-ochre" /></div>
              <CardTitle className="text-base leading-snug">{c.title}</CardTitle>
              <CardDescription>{c.context}</CardDescription>
            </CardHeader>
            <CardContent className="space-y-3 flex-1">
              <p className="text-sm text-muted-foreground leading-relaxed">{c.problem}</p>
              <ul className="text-xs text-muted-foreground list-disc list-inside space-y-0.5">
                {c.objectives.map((o) => <li key={o}>{o}</li>)}
              </ul>
              <div className="flex items-center gap-2 text-xs text-muted-foreground">
                <Database className="h-3.5 w-3.5" /> {c.datasets.join(", ")} | {c.software.join(", ")}
              </div>
              <details className="rounded-lg border border-border px-3 py-2 text-xs">
                <summary className="cursor-pointer font-medium">Metode disarankan, aturan, kriteria</summary>
                <div className="mt-2 space-y-2 text-muted-foreground">
                  <div><span className="font-medium">Metode:</span> {c.methodologySuggestions.join("; ")}</div>
                  <div><span className="font-medium">Aturan:</span> {c.rules.join("; ")}</div>
                  <div><span className="font-medium">Kriteria:</span> {c.criteria.join("; ")}</div>
                </div>
              </details>
              <ChallengeSubmit challengeId={c.id} />
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
