import { getCurated } from "@/lib/content";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Award, Info } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Kompetensi" };

export default async function CompetenciesPage() {
  const { groups, states, stateRule } = getCurated<{ groups: { id: string; title: string; competencies: { id: string; title: string; desc: string }[]; evidence: string[] }[]; states: string[]; stateRule: string }>("competencies")!;
  return (
    <div className="space-y-6 max-w-5xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">competency framework</div>
        <h1 className="mt-1.5 font-display text-3xl">Kerangka Kompetensi</h1>
        <p className="mt-2 text-muted-foreground max-w-3xl">
          Delapan kelompok kompetensi yang diukur dengan status transparan. Kompetensi berpindah status hanya melalui
          bukti nyata, bukan karena membuka satu pelajaran.
        </p>
      </div>

      <Card className="border-field-ochre/40 bg-field-ochre/5">
        <CardHeader className="pb-3"><CardTitle className="text-base flex items-center gap-2"><Info className="h-4 w-4 text-field-ochre" /> Aturan status</CardTitle></CardHeader>
        <CardContent className="text-sm space-y-2">
          <div className="flex flex-wrap gap-1.5">{states.map((s) => <Badge key={s} variant="secondary" className="text-xs">{s}</Badge>)}</div>
          <p className="text-muted-foreground leading-relaxed">{stateRule}</p>
        </CardContent>
      </Card>

      <div className="grid gap-4 md:grid-cols-2">
        {groups.map((g) => (
          <Card key={g.id}>
            <CardHeader>
              <CardTitle className="text-lg flex items-center gap-2"><Award className="h-4 w-4 text-forest-core" /> {g.title}</CardTitle>
            </CardHeader>
            <CardContent>
              <ul className="space-y-2.5">
                {g.competencies.map((c) => (
                  <li key={c.id}>
                    <div className="text-sm font-medium">{c.title}</div>
                    <div className="text-xs text-muted-foreground leading-relaxed">{c.desc}</div>
                  </li>
                ))}
              </ul>
              <div className="mt-4 rounded-lg border border-dashed border-border p-3">
                <div className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground mb-1.5">Jenis bukti yang diterima</div>
                <ul className="text-xs text-muted-foreground list-disc list-inside space-y-0.5">
                  {g.evidence.map((e) => <li key={e}>{e}</li>)}
                </ul>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
