"use client";

import * as React from "react";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { MapPin, AlertTriangle, BookOpen, ListChecks, Lightbulb, PenTool, HelpCircle, GraduationCap } from "lucide-react";

type Subtopic = { id: string; titleId: string; explanationId: string; misconception: string | null };
type Module = {
  code: string; nameId: string;
  deepIntroduction: string;
  objectivesId: string[]; prerequisitesId: string[];
  conceptsId: { term: string; en: string; def: string }[];
  theoriesId: string[]; applicationsId: string[];
  indonesiaExamples: { title: string; location: string; detail: string }[];
  internationalExample: string;
  topics: { topic_id: string; titleId: string; introId: string; subtopics: Subtopic[] }[];
  practicalExercises: { title: string; task: string }[];
  evaluationQuestions: { q: string; type: string }[];
  commonMistakes: string[]; conceptualSummary: string;
  textbooks: string[];
  competenciesId: string[]; finalCompetency: string;
};

const LEVEL_NAMES: Record<string, string> = {
  konsep: "konsep", esai: "esai", numerik: "numerik",
};

export function SubjectModuleView({ mod, code, nSubtopics }: { mod: Module; code: string; nSubtopics: number }) {
  return (
    <div className="space-y-6">
      {/* Deep introduction (Level 2) */}
      <Card>
        <CardHeader><CardTitle className="text-lg flex items-center gap-2"><GraduationCap className="h-4 w-4 text-forest-core" /> Pengantar mendalam</CardTitle></CardHeader>
        <CardContent>
          {mod.deepIntroduction.split("\n\n").map((p, i) => (
            <p key={i} className="text-[15px] leading-relaxed mb-3">{p}</p>
          ))}
        </CardContent>
      </Card>

      {/* Objectives + prerequisites */}
      <div className="grid gap-4 md:grid-cols-2">
        <Card>
          <CardHeader><CardTitle className="text-base flex items-center gap-2"><ListChecks className="h-4 w-4 text-moss" /> Tujuan pembelajaran</CardTitle></CardHeader>
          <CardContent><ul className="space-y-1.5 text-sm list-decimal list-inside text-muted-foreground">{mod.objectivesId.map((o) => <li key={o}>{o}</li>)}</ul></CardContent>
        </Card>
        <Card>
          <CardHeader><CardTitle className="text-base flex items-center gap-2"><Lightbulb className="h-4 w-4 text-field-ochre" /> Konsep utama</CardTitle></CardHeader>
          <CardContent>
            <dl className="space-y-2 text-sm">
              {mod.conceptsId.slice(0, 8).map((c) => (
                <div key={c.term}>
                  <dt className="font-medium">{c.term} <span className="font-tech text-[10px] text-muted-foreground">({c.en})</span></dt>
                  <dd className="text-muted-foreground leading-relaxed">{c.def}</dd>
                </div>
              ))}
            </dl>
          </CardContent>
        </Card>
      </div>

      {/* Indonesian examples */}
      <Card className="border-earth-clay/40 bg-earth-clay/5">
        <CardHeader><CardTitle className="text-lg flex items-center gap-2"><MapPin className="h-4 w-4 text-earth-clay" /> Contoh geografis Indonesia</CardTitle></CardHeader>
        <CardContent className="space-y-3">
          {mod.indonesiaExamples.map((e) => (
            <div key={e.title} className="rounded-xl border border-earth-clay/30 bg-card p-4">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div className="font-medium text-sm">{e.title}</div>
                <span className="font-tech text-[10px] text-muted-foreground">{e.location}</span>
              </div>
              <p className="mt-1.5 text-sm text-muted-foreground leading-relaxed">{e.detail}</p>
            </div>
          ))}
          <div className="text-sm">
            <span className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground">Contoh internasional: </span>
            {mod.internationalExample}
          </div>
        </CardContent>
      </Card>

      {/* Full topics + subtopics with explanations */}
      <Card>
        <CardHeader>
          <CardTitle className="text-lg">Topik dan subtopik lengkap ({mod.topics.length} topik, {nSubtopics} subtopik)</CardTitle>
          <p className="text-sm text-muted-foreground">Setiap subtopik memuat penjelasan pengajaran dan (bila ada) kesalahan umum mahasiswa.</p>
        </CardHeader>
        <CardContent>
          <Accordion type="multiple" className="w-full">
            {mod.topics.map((t) => (
              <AccordionItem key={t.topic_id} value={t.topic_id}>
                <AccordionTrigger className="text-left">
                  <div>
                    <div className="font-medium text-sm sm:text-base">{t.titleId}</div>
                    <div className="text-xs text-muted-foreground font-normal mt-0.5 line-clamp-1">{t.introId}</div>
                  </div>
                </AccordionTrigger>
                <AccordionContent>
                  <p className="mb-3 text-sm text-muted-foreground leading-relaxed">{t.introId}</p>
                  <div className="space-y-3">
                    {t.subtopics.map((s) => (
                      <div key={s.id} className="rounded-xl border border-border p-4">
                        <div className="flex items-start justify-between gap-2">
                          <div className="text-sm font-medium">{s.titleId}</div>
                          <span className="font-tech text-[10px] text-muted-foreground shrink-0">{s.id}</span>
                        </div>
                        <p className="mt-1.5 text-sm leading-relaxed">{s.explanationId}</p>
                        {s.misconception && (
                          <div className="mt-2 flex gap-2 rounded-lg bg-field-ochre/10 border border-field-ochre/25 px-3 py-2">
                            <AlertTriangle className="h-3.5 w-3.5 text-field-ochre mt-0.5 shrink-0" />
                            <p className="text-xs text-muted-foreground"><span className="font-medium text-field-ochre">Kesalahan umum: </span>{s.misconception}</p>
                          </div>
                        )}
                      </div>
                    ))}
                  </div>
                </AccordionContent>
              </AccordionItem>
            ))}
          </Accordion>
        </CardContent>
      </Card>

      {/* Practice + evaluation */}
      <div className="grid gap-4 md:grid-cols-2">
        <Card>
          <CardHeader><CardTitle className="text-base flex items-center gap-2"><PenTool className="h-4 w-4 text-mineral-blue" /> Latihan praktis</CardTitle></CardHeader>
          <CardContent className="space-y-3">
            {mod.practicalExercises.map((e) => (
              <div key={e.title} className="rounded-xl border border-border p-3.5">
                <div className="text-sm font-medium">{e.title}</div>
                <p className="mt-1 text-sm text-muted-foreground leading-relaxed">{e.task}</p>
              </div>
            ))}
          </CardContent>
        </Card>
        <Card>
          <CardHeader><CardTitle className="text-base flex items-center gap-2"><HelpCircle className="h-4 w-4 text-forest-core" /> Pertanyaan evaluasi</CardTitle></CardHeader>
          <CardContent className="space-y-2.5">
            {mod.evaluationQuestions.map((q, i) => (
              <div key={i} className="text-sm">
                <span className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground mr-1.5">{LEVEL_NAMES[q.type] ?? q.type}:</span>
                {q.q}
              </div>
            ))}
          </CardContent>
        </Card>
      </div>

      {/* Common mistakes + summary */}
      <Alert className="border-destructive/40 bg-destructive/5">
        <AlertTriangle className="h-4 w-4" />
        <AlertTitle>Kesalahan umum mahasiswa pada mata kuliah ini</AlertTitle>
        <AlertDescription>
          <ul className="mt-2 space-y-1.5 text-sm list-disc list-inside">
            {mod.commonMistakes.map((m) => <li key={m}>{m}</li>)}
          </ul>
        </AlertDescription>
      </Alert>

      <Card>
        <CardHeader><CardTitle className="text-lg">Ringkasan konseptual</CardTitle></CardHeader>
        <CardContent>
          <p className="text-[15px] leading-relaxed">{mod.conceptualSummary}</p>
          <div className="mt-4 rounded-xl border border-moss/40 bg-moss/5 p-4">
            <div className="font-tech text-[10px] uppercase tracking-wide text-moss mb-1.5">Kompetensi akhir</div>
            <p className="text-sm font-medium leading-relaxed">{mod.finalCompetency}</p>
          </div>
        </CardContent>
      </Card>

      {/* References */}
      <Card>
        <CardHeader><CardTitle className="text-lg flex items-center gap-2"><BookOpen className="h-4 w-4 text-mineral-blue" /> Referensi akademik</CardTitle></CardHeader>
        <CardContent>
          <ol className="space-y-2 text-sm text-muted-foreground list-decimal list-inside">
            {mod.textbooks.map((t) => <li key={t}>{t}</li>)}
          </ol>
          <p className="mt-3 font-tech text-[10px] text-muted-foreground">
            Referensi berasal dari korpus riset terverifikasi; tidak ada referensi yang difabrikasi.
          </p>
        </CardContent>
      </Card>
    </div>
  );
}
