"use client";

import * as React from "react";
import ReactMarkdown from "react-markdown";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Progress } from "@/components/ui/progress";
import { Textarea } from "@/components/ui/textarea";
import { useToast } from "@/hooks/use-toast";
import { Lightbulb, CheckCircle2, ChevronDown, Loader2, NotebookPen, BookmarkPlus, StickyNote } from "lucide-react";
import { cn } from "@/lib/utils";

type Section = { id: string; heading: string; level: number; contentMd: string };
type Lesson = {
  id: string;
  sections: Section[];
  exercise: { title: string; prompt: string; hints: string[]; solution: string };
};

const LEVEL_LABELS: Record<number, string> = {
  1: "Level 1: Fondasi",
  2: "Level 2: Pemahaman Konseptual",
  3: "Level 3: Pemahaman Lanjut",
  4: "Level 4: Penerapan Praktis",
  5: "Level 5: Riset dan Kompetensi Profesional",
};

export function LessonContent({
  lesson, lessonId, pathwayId, isAuthed,
}: {
  lesson: Lesson;
  lessonId: string;
  pathwayId: string;
  isAuthed: boolean;
}) {
  const { toast } = useToast();
  const [doneSections, setDoneSections] = React.useState<Set<string>>(new Set());
  const [saved, setSaved] = React.useState(false);
  const [showHints, setShowHints] = React.useState(false);
  const [showSolution, setShowSolution] = React.useState(false);
  const [note, setNote] = React.useState("");
  const [noteSaved, setNoteSaved] = React.useState(false);
  const [notesList, setNotesList] = React.useState<{ id: string; body: string; createdAt: string }[]>([]);
  const [bookmarked, setBookmarked] = React.useState(false);
  const [busy, setBusy] = React.useState(false);

  // Load existing progress + notes for this lesson
  React.useEffect(() => {
    if (!isAuthed) return;
    (async () => {
      try {
        const [pRes, nRes, bRes] = await Promise.all([
          fetch(`/api/progress/lesson`).then((r) => r.ok ? r.json() : null),
          fetch(`/api/notes?targetId=${lessonId}`).then((r) => r.ok ? r.json() : null),
          fetch(`/api/bookmarks`).then((r) => r.ok ? r.json() : null),
        ]);
        const row = pRes?.progress?.find((x: { lessonId: string }) => x.lessonId === lessonId);
        if (row) {
          setDoneSections(new Set(JSON.parse(row.sectionsDone) as string[]));
          setSaved(row.status === "COMPLETED");
        }
        setNotesList(nRes?.notes ?? []);
        setBookmarked(!!(bRes?.bookmarks ?? []).find((b: { targetId: string }) => b.targetId === lessonId));
      } catch { /* offline-safe */ }
    })();
  }, [isAuthed, lessonId]);

  const pct = Math.round((doneSections.size / lesson.sections.length) * 100);

  async function saveProgress(complete: boolean, sectionId?: string) {
    if (!isAuthed) {
      toast({ title: "Masuk diperlukan", description: "Masuk untuk merekam progres belajar Anda." });
      return;
    }
    setBusy(true);
    try {
      const next = new Set(doneSections);
      if (sectionId) next.add(sectionId);
      setDoneSections(next);
      const res = await fetch("/api/progress/lesson", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ lessonId, pathwayId, sectionId, complete, sectionsDone: undefined }),
      });
      if (res.ok) setSaved(complete);
      toast({
        title: complete ? "Pelajaran ditandai selesai" : "Progres tersimpan",
        description: complete ? "Bagus. Lanjutkan ke pelajaran berikutnya." : undefined,
      });
    } finally {
      setBusy(false);
    }
  }

  async function saveNote() {
    if (!note.trim()) return;
    if (!isAuthed) {
      toast({ title: "Masuk diperlukan", description: "Masuk untuk menyimpan catatan." });
      return;
    }
    setBusy(true);
    try {
      const res = await fetch("/api/notes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ targetId: lessonId, targetType: "lesson", body: note.trim() }),
      });
      const data = await res.json();
      if (res.ok) {
        setNotesList((prev) => [data.note, ...prev]);
        setNote("");
        setNoteSaved(true);
        toast({ title: "Catatan tersimpan" });
      }
    } finally {
      setBusy(false);
    }
  }

  async function deleteNote(id: string) {
    const res = await fetch(`/api/notes?id=${id}`, { method: "DELETE" });
    if (res.ok) setNotesList((prev) => prev.filter((n) => n.id !== id));
  }

  async function toggleBookmark() {
    if (!isAuthed) {
      toast({ title: "Masuk diperlukan", description: "Masuk untuk menyimpan penanda." });
      return;
    }
    const res = await fetch("/api/bookmarks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ targetId: lessonId, targetType: "lesson" }),
    });
    const data = await res.json();
    if (res.ok) setBookmarked(data.bookmarked);
  }

  return (
    <div>
      {/* Progress bar */}
      <div className="mt-8 rounded-2xl border border-border bg-card p-4">
        <div className="flex items-center justify-between text-sm">
          <span className="font-medium">Progres baca: {doneSections.size}/{lesson.sections.length} seksi</span>
          <Button
            size="sm"
            variant={saved ? "outline" : "default"}
            className={saved ? "" : "bg-forest-core hover:bg-forest-deep text-primary-foreground"}
            onClick={() => saveProgress(!saved)}
            disabled={busy}
          >
            {busy && <Loader2 className="mr-1.5 h-3.5 w-3.5 animate-spin" />}
            {saved ? "Selesai (batal)" : "Tandai pelajaran selesai"}
          </Button>
        </div>
        <Progress className="mt-3" value={pct} aria-label={`${pct} persen dibaca`} />
        <div className="mt-3 flex gap-2">
          <Button size="sm" variant="outline" onClick={toggleBookmark} className="bg-card">
            <BookmarkPlus className={cn("mr-1.5 h-3.5 w-3.5", bookmarked && "text-field-ochre fill-field-ochre")} />
            {bookmarked ? "Ditandai" : "Tandai (bookmark)"}
          </Button>
        </div>
      </div>

      {/* Sections */}
      <div className="mt-6 space-y-6">
        {lesson.sections.map((s) => (
          <section key={s.id} id={s.id} className="scroll-mt-24 rounded-2xl border border-border bg-card p-6">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <Badge variant="secondary" className="font-tech text-[10px]">{LEVEL_LABELS[s.level] ?? `Level ${s.level}`}</Badge>
              <button
                onClick={() => saveProgress(false, s.id)}
                className={cn(
                  "inline-flex items-center gap-1.5 font-tech text-[10px] uppercase tracking-wide transition-colors",
                  doneSections.has(s.id) ? "text-moss" : "text-muted-foreground hover:text-foreground"
                )}
                aria-label={doneSections.has(s.id) ? `Seksi ${s.heading} sudah dibaca` : `Tandai seksi ${s.heading} selesai dibaca`}
              >
                <CheckCircle2 className={cn("h-3.5 w-3.5", doneSections.has(s.id) && "fill-moss")} />
                {doneSections.has(s.id) ? "sudah dibaca" : "tandai dibaca"}
              </button>
            </div>
            <h2 className="mt-3 font-display text-xl">{s.heading}</h2>
            <div className="lesson-md mt-3 text-[15px] leading-relaxed">
              <MarkdownContent md={s.contentMd} />
            </div>
          </section>
        ))}
      </div>

      {/* Exercise */}
      <section className="mt-8 rounded-2xl border border-mineral-blue/40 bg-mineral-blue/5 p-6">
        <h2 className="font-display text-xl">{lesson.exercise.title}</h2>
        <p className="mt-3 text-[15px] leading-relaxed">{lesson.exercise.prompt}</p>
        <div className="mt-4 flex flex-wrap gap-2">
          <Button size="sm" variant="outline" onClick={() => setShowHints((v) => !v)} className="bg-card">
            <Lightbulb className="mr-1.5 h-3.5 w-3.5 text-field-ochre" /> {showHints ? "Sembunyikan petunjuk" : "Tampilkan petunjuk"}
          </Button>
          <Button size="sm" variant="outline" onClick={() => setShowSolution((v) => !v)} className="bg-card">
            {showSolution ? "Sembunyikan pembahasan" : "Tampilkan pembahasan"}
            <ChevronDown className={cn("ml-1.5 h-3.5 w-3.5 transition-transform", showSolution && "rotate-180")} />
          </Button>
        </div>
        {showHints && (
          <ul className="mt-4 space-y-1.5 text-sm">
            {lesson.exercise.hints.map((h, i) => (
              <li key={h} className="flex gap-2"><span className="font-tech text-muted-foreground">Petunjuk {i + 1}:</span>{h}</li>
            ))}
          </ul>
        )}
        {showSolution && (
          <div className="mt-4 rounded-xl border border-border bg-card p-5 text-sm leading-relaxed">
            <div className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground mb-2">Pembahasan lengkap</div>
            <MarkdownContent md={lesson.exercise.solution} />
            <p className="mt-3 text-xs text-muted-foreground">Coba kerjakan sendiri sebelum membaca pembahasan: ini penilaian jujur bagi diri Anda sendiri.</p>
          </div>
        )}
      </section>

      {/* Notes */}
      <section className="mt-8 rounded-2xl border border-border bg-card p-6">
        <h2 className="font-semibold text-sm flex items-center gap-2"><NotebookPen className="h-4 w-4 text-moss" /> Catatan pribadi pelajaran ini</h2>
        <Textarea
          value={note}
          onChange={(e) => setNote(e.target.value)}
          placeholder="Tulis catatan Anda: kesan, pertanyaan, hal yang perlu diulang..."
          className="mt-3 min-h-24"
          aria-label="Catatan pribadi"
        />
        <div className="mt-2 flex items-center justify-between">
          <span className="font-tech text-[10px] text-muted-foreground">Tersimpan di akun Anda, tidak dibagikan</span>
          <Button size="sm" onClick={saveNote} disabled={busy || !note.trim()} className="bg-forest-core hover:bg-forest-deep text-primary-foreground">
            <StickyNote className="mr-1.5 h-3.5 w-3.5" /> Simpan catatan
          </Button>
        </div>
        {notesList.length > 0 && (
          <ul className="mt-4 space-y-2">
            {notesList.map((n) => (
              <li key={n.id} className="rounded-lg border border-border px-3.5 py-2.5 text-sm">
                <div className="whitespace-pre-wrap">{n.body}</div>
                <div className="mt-1.5 flex items-center justify-between font-tech text-[10px] text-muted-foreground">
                  <span>{new Date(n.createdAt).toLocaleString("id-ID")}</span>
                  <button onClick={() => deleteNote(n.id)} className="hover:text-destructive">hapus</button>
                </div>
              </li>
            ))}
          </ul>
        )}
        {noteSaved && notesList.length === 0 && <p className="mt-2 text-xs text-muted-foreground">Belum ada catatan tersimpan.</p>}
      </section>
    </div>
  );
}

export function MarkdownContent({ md }: { md: string }) {
  return (
    <ReactMarkdown
      components={{
        h2: (p) => <h3 className="mt-5 mb-2 font-semibold text-base" {...p} />,
        h3: (p) => <h4 className="mt-4 mb-2 font-semibold text-sm" {...p} />,
        ul: (p) => <ul className="my-3 space-y-1.5 list-disc pl-5" {...p} />,
        ol: (p) => <ol className="my-3 space-y-1.5 list-decimal pl-5" {...p} />,
        li: (p) => <li className="leading-relaxed" {...p} />,
        blockquote: (p) => (
          <blockquote className="my-4 border-l-2 border-field-ochre bg-field-ochre/5 px-4 py-2.5 text-sm rounded-r-lg" {...p} />
        ),
        table: (p) => (
          <div className="my-4 overflow-x-auto scrollbar-thin">
            <table className="w-full text-sm border-collapse" {...p} />
          </div>
        ),
        th: (p) => <th className="border border-border bg-muted px-3 py-2 text-left font-medium" {...p} />,
        td: (p) => <td className="border border-border px-3 py-2 align-top" {...p} />,
        code: (p) => <code className="font-tech text-[13px] bg-muted rounded px-1.5 py-0.5" {...p} />,
        strong: (p) => <strong className="font-semibold" {...p} />,
        p: (p) => <p className="my-3" {...p} />,
        a: (p) => <a className="text-forest-core hover:underline" target="_blank" rel="noreferrer" {...p} />,
      }}
    >
      {md}
    </ReactMarkdown>
  );
}
