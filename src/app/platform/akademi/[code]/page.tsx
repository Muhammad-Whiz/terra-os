import { notFound } from "next/navigation";
import { getSubjects, getSubjectModule, DIVISIONS } from "@/lib/content";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Alert, AlertDescription } from "@/components/ui/alert";
import { GraduationCap, MapPin, AlertTriangle, BookOpen, Wrench, Target, ListChecks, Lightbulb } from "lucide-react";
import { SubjectModuleView } from "@/components/platform/subject-module-view";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Mata Kuliah" };

export default async function SubjectPage({ params }: { params: Promise<{ code: string }> }) {
  const { code } = await params;
  const subject = getSubjects().find((s) => s.code === code);
  if (!subject) notFound();
  const mod = getSubjectModule(code);
  const division = DIVISIONS.find((d) => code.startsWith(d.key + "-"));
  const nSubtopics = subject.topics.reduce((a, t) => a + t.subtopics.length, 0);

  return (
    <div className="space-y-6 max-w-4xl">
      <div className="flex flex-wrap items-center gap-2 font-tech text-[11px] text-muted-foreground">
        <span>{division ? `${division.nameId}` : subject.division}</span>
        <span>/</span>
        <span className="text-foreground">{code}</span>
      </div>

      <header className="rounded-3xl border border-border bg-card p-6 sm:p-8">
        <div className="flex flex-wrap items-center gap-2">
          <Badge variant="secondary" className="font-tech text-[10px]">{code}</Badge>
          <Badge variant="outline" className="font-tech text-[10px]">{subject.level}</Badge>
          <Badge variant="outline" className="font-tech text-[10px]">{subject.credits}</Badge>
          {mod && <Badge className="bg-moss/15 text-moss border-moss/30 font-tech text-[10px]"><GraduationCap className="mr-1 h-3 w-3" />Modul Bahasa Indonesia lengkap</Badge>}
        </div>
        <h1 className="mt-3 font-display text-3xl leading-tight">{mod ? mod.nameId : subject.title}</h1>
        {mod && <p className="mt-1 text-sm text-muted-foreground">{mod.title}</p>}
        <p className="mt-4 text-[15px] leading-relaxed">{mod ? mod.descriptionId : subject.description}</p>
        {mod && (
          <div className="mt-4 font-tech text-[10px] text-muted-foreground">
            Semester: {subject.semester} | Software: {mod.software.join(", ")}
          </div>
        )}
      </header>

      {mod ? (
        <SubjectModuleView mod={mod} code={code} nSubtopics={nSubtopics} />
      ) : (
        <ResearchFallbackView subject={subject} />
      )}
    </div>
  );
}

function ResearchFallbackView({ subject }: { subject: NonNullable<ReturnType<typeof getSubjects>[number]> }) {
  return (
    <Tabs defaultValue="topics" className="w-full">
      <TabsList className="flex-wrap h-auto">
        <TabsTrigger value="topics">Topik & Subtopik</TabsTrigger>
        <TabsTrigger value="concepts">Konsep & Teori</TabsTrigger>
        <TabsTrigger value="practice">Praktik</TabsTrigger>
        <TabsTrigger value="refs">Referensi</TabsTrigger>
      </TabsList>
      <TabsContent value="topics">
        <Card>
          <CardHeader><CardTitle className="text-lg">{subject.topics.length} topik, {subject.topics.reduce((a, t) => a + t.subtopics.length, 0)} subtopik</CardTitle></CardHeader>
          <CardContent>
            <Accordion type="multiple" className="w-full">
              {subject.topics.map((t) => (
                <AccordionItem key={t.topic_id} value={t.topic_id}>
                  <AccordionTrigger className="text-sm font-medium">{t.title}</AccordionTrigger>
                  <AccordionContent>
                    <ul className="space-y-1.5 text-sm text-muted-foreground list-disc pl-5">
                      {t.subtopics.map((s) => <li key={s}>{s}</li>)}
                    </ul>
                  </AccordionContent>
                </AccordionItem>
              ))}
            </Accordion>
          </CardContent>
        </Card>
      </TabsContent>
      <TabsContent value="concepts" className="space-y-4">
        <Card><CardHeader><CardTitle className="text-lg flex items-center gap-2"><ListChecks className="h-4 w-4 text-moss" /> Konsep utama</CardTitle></CardHeader>
          <CardContent><ul className="space-y-1.5 text-sm">{subject.concepts.map((c) => <li key={c} className="flex gap-2"><span className="mt-1.5 h-1.5 w-1.5 rounded-full bg-moss shrink-0" />{c}</li>)}</ul></CardContent></Card>
        <Card><CardHeader><CardTitle className="text-lg flex items-center gap-2"><Lightbulb className="h-4 w-4 text-field-ochre" /> Teori & model</CardTitle></CardHeader>
          <CardContent><ul className="space-y-1.5 text-sm">{subject.theories.map((t) => <li key={t} className="flex gap-2"><span className="mt-1.5 h-1.5 w-1.5 rounded-full bg-field-ochre shrink-0" />{t}</li>)}</ul></CardContent></Card>
        <Card><CardHeader><CardTitle className="text-lg flex items-center gap-2"><Target className="h-4 w-4 text-mineral-blue" /> Tujuan & kompetensi</CardTitle></CardHeader>
          <CardContent className="space-y-3 text-sm">
            <div><div className="font-medium mb-1.5">Tujuan pembelajaran</div><ul className="space-y-1 text-muted-foreground list-decimal list-inside">{subject.objectives.map((o) => <li key={o}>{o}</li>)}</ul></div>
            <div><div className="font-medium mb-1.5">Kompetensi</div><ul className="space-y-1 text-muted-foreground list-disc list-inside">{subject.competencies.map((c) => <li key={c}>{c}</li>)}</ul></div>
          </CardContent></Card>
      </TabsContent>
      <TabsContent value="practice" className="space-y-4">
        <Card><CardHeader><CardTitle className="text-lg flex items-center gap-2"><Wrench className="h-4 w-4 text-earth-clay" /> Latihan laboratorium</CardTitle></CardHeader>
          <CardContent><ul className="space-y-1.5 text-sm">{subject.labs.map((l) => <li key={l} className="flex gap-2"><span className="mt-1.5 h-1.5 w-1.5 rounded-full bg-earth-clay shrink-0" />{l}</li>)}</ul></CardContent></Card>
        <Card><CardHeader><CardTitle className="text-lg flex items-center gap-2"><MapPin className="h-4 w-4 text-forest-core" /> Kerja lapangan</CardTitle></CardHeader>
          <CardContent><ul className="space-y-1.5 text-sm">{subject.fieldwork.map((f) => <li key={f} className="flex gap-2"><span className="mt-1.5 h-1.5 w-1.5 rounded-full bg-forest-core shrink-0" />{f}</li>)}</ul></CardContent></Card>
        <Card><CardHeader><CardTitle className="text-lg">Penerapan</CardTitle></CardHeader>
          <CardContent><ul className="space-y-1.5 text-sm">{subject.applications.map((a) => <li key={a} className="flex gap-2"><span className="mt-1.5 h-1.5 w-1.5 rounded-full bg-mineral-blue shrink-0" />{a}</li>)}</ul></CardContent></Card>
      </TabsContent>
      <TabsContent value="refs">
        <Card>
          <CardHeader><CardTitle className="text-lg flex items-center gap-2"><BookOpen className="h-4 w-4 text-mineral-blue" /> Buku teks rujukan (riil, dari korpus riset)</CardTitle></CardHeader>
          <CardContent><ol className="space-y-2 text-sm text-muted-foreground list-decimal list-inside">{subject.textbooks.map((t) => <li key={t}>{t}</li>)}</ol></CardContent>
        </Card>
        <Alert className="mt-4">
          <AlertTriangle className="h-4 w-4" />
          <AlertDescription>
            Modul pengajaran penuh Bahasa Indonesia untuk mata kuliah ini sedang dalam perluasan konten.
            Struktur topik dan subtopik di atas adalah struktur kurikulum terverifikasi dari korpus riset.
          </AlertDescription>
        </Alert>
      </TabsContent>
    </Tabs>
  );
}
