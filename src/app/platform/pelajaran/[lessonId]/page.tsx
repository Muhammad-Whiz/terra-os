import Link from "next/link";
import { notFound } from "next/navigation";
import { getSession } from "@/lib/auth";
import { getCurated, getLessonById } from "@/lib/content";
import { Badge } from "@/components/ui/badge";
import { ArrowLeft, ArrowRight, Clock, BookMarked } from "lucide-react";
import { LessonContent } from "@/components/platform/lesson-content";
import type { Metadata } from "next";

type Lesson = {
  id: string; title: string; minutes: number;
  objectives: string[]; prerequisites: string[];
  keyConcepts: { term: string; definition: string }[];
  sections: { id: string; heading: string; level: number; contentMd: string }[];
  exercise: { title: string; prompt: string; hints: string[]; solution: string };
  references: string[];
};

export const metadata: Metadata = { title: "Pelajaran" };

export default async function LessonPage({ params }: { params: Promise<{ lessonId: string }> }) {
  const { lessonId } = await params;
  const pathway = getCurated<{ pathways: { id: string; title: string; modules: { id: string; title: string; lessons: { id: string; title: string; minutes: number }[] }[] }[] }>("pathways")!
    .pathways.find((p) => p.modules.some((m) => m.lessons.some((l) => l.id === lessonId)));
  const moduleRef = pathway?.modules.find((m) => m.lessons.some((l) => l.id === lessonId));
  const lesson = getLessonById<Lesson>(lessonId);
  if (!lesson || !pathway || !moduleRef) notFound();

  const session = await getSession();
  const lessonIndex = moduleRef.lessons.findIndex((l) => l.id === lessonId);
  const prev = lessonIndex > 0 ? moduleRef.lessons[lessonIndex - 1] : null;
  const next = lessonIndex < moduleRef.lessons.length - 1 ? moduleRef.lessons[lessonIndex + 1] : null;

  return (
    <article className="max-w-3xl">
      <div className="flex flex-wrap items-center gap-2 font-tech text-[11px] text-muted-foreground">
        <Link href={`/platform/program/${pathway.id}`} className="inline-flex items-center gap-1 hover:text-foreground">
          <ArrowLeft className="h-3 w-3" /> {pathway.title}
        </Link>
        <span>/</span>
        <span>{moduleRef.title}</span>
      </div>
      <h1 className="mt-3 font-display text-3xl leading-tight">{lesson.title}</h1>
      <div className="mt-3 flex flex-wrap items-center gap-2">
        <Badge variant="secondary" className="font-tech text-[10px]"><Clock className="mr-1 h-3 w-3" />{lesson.minutes} menit</Badge>
        <Badge variant="outline" className="font-tech text-[10px]">Level 1 sampai 5</Badge>
      </div>

      <section className="mt-6 rounded-2xl border border-border bg-card p-5">
        <h2 className="font-semibold text-sm uppercase tracking-wide font-tech text-muted-foreground">Tujuan pembelajaran</h2>
        <ul className="mt-3 space-y-1.5 text-sm">
          {lesson.objectives.map((o) => (
            <li key={o} className="flex gap-2.5"><span className="mt-1.5 h-1.5 w-1.5 rounded-full bg-moss shrink-0" />{o}</li>
          ))}
        </ul>
        {lesson.prerequisites.length > 0 && (
          <p className="mt-3 text-xs text-muted-foreground">Prasyarat: {lesson.prerequisites.join("; ")}</p>
        )}
      </section>

      <section className="mt-6 rounded-2xl border border-field-ochre/40 bg-field-ochre/5 p-5">
        <h2 className="font-semibold text-sm">Konsep kunci</h2>
        <dl className="mt-3 space-y-2.5">
          {lesson.keyConcepts.map((k) => (
            <div key={k.term} className="text-sm">
              <dt className="font-medium">{k.term}</dt>
              <dd className="text-muted-foreground leading-relaxed">{k.definition}</dd>
            </div>
          ))}
        </dl>
      </section>

      <LessonContent
        lesson={lesson}
        lessonId={lesson.id}
        pathwayId={pathway.id}
        isAuthed={!!session}
      />

      {/* References */}
      <section className="mt-8 rounded-2xl border border-border bg-card p-5">
        <h2 className="font-semibold text-sm flex items-center gap-2"><BookMarked className="h-4 w-4 text-mineral-blue" /> Referensi</h2>
        <ol className="mt-3 space-y-1.5 text-sm text-muted-foreground list-decimal list-inside">
          {lesson.references.map((r) => <li key={r}>{r}</li>)}
        </ol>
      </section>

      {/* Prev/next */}
      <nav className="mt-8 grid grid-cols-2 gap-3" aria-label="Navigasi pelajaran">
        {prev ? (
          <Link href={`/platform/pelajaran/${prev.id}`} className="rounded-xl border border-border p-4 hover:border-moss/60 transition-colors">
            <div className="font-tech text-[10px] text-muted-foreground uppercase">Sebelumnya</div>
            <div className="mt-1 text-sm font-medium line-clamp-2">{prev.title}</div>
          </Link>
        ) : <div />}
        {next ? (
          <Link href={`/platform/pelajaran/${next.id}`} className="rounded-xl border border-border p-4 text-right hover:border-moss/60 transition-colors">
            <div className="font-tech text-[10px] text-muted-foreground uppercase">Berikutnya</div>
            <div className="mt-1 text-sm font-medium line-clamp-2">{next.title}</div>
          </Link>
        ) : (
          <Link href={`/platform/program/${pathway.id}`} className="rounded-xl border border-border p-4 text-right hover:border-moss/60 transition-colors">
            <div className="font-tech text-[10px] text-muted-foreground uppercase">Selesai</div>
            <div className="mt-1 text-sm font-medium inline-flex items-center gap-1">Kembali ke jalur <ArrowRight className="h-3.5 w-3.5" /></div>
          </Link>
        )}
      </nav>
    </article>
  );
}
