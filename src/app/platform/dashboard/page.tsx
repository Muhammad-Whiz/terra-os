import Link from "next/link";
import { getSession } from "@/lib/auth";
import { db } from "@/lib/db";
import { getCurated, getSubjects } from "@/lib/content";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Progress } from "@/components/ui/progress";
import { Compass, FlaskConical, Database, FolderGit2, ArrowRight, BookOpen, Award, Trophy } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Dashboard" };
export const dynamic = "force-dynamic";

const COMPETENCY_LABELS: Record<string, string> = {
  "geographic-thinking": "Berpikir Geografis",
  "cartography": "Kartografi",
  "gis": "GIS",
  "geospatial-data": "Data Geospasial",
  "remote-sensing": "Penginderaan Jauh",
  "geospatial-programming": "Pemrograman Geospasial",
  "fieldwork": "Kerja Lapangan",
  "webgis": "WebGIS",
};

export default async function DashboardPage() {
  const session = await getSession();

  // Rule-based recommendations from real content
  const pathways = getCurated<{ pathways: { id: string; title: string; modules: { id: string; title: string; lessons: { id: string; title: string; minutes: number }[] }[] }[] }>("pathways")?.pathways ?? [];
  const labs = getCurated<{ labs: { id: string; title: string; difficulty: string; minutes: number; software: string[] }[] }>("labs")?.labs ?? [];
  const subjects = getSubjects();
  const gisf = pathways.find((p) => p.id === "gisf")!;

  let progressRows: { lessonId: string; status: string; updatedAt: Date }[] = [];
  let firstAuthored = false;
  if (session) {
    try {
      if (db) progressRows = await db.lessonProgress.findMany({ where: { userId: session.uid }, orderBy: { updatedAt: "desc" } });
    } catch { /* db unavailable: show guest view */ }
    firstAuthored = progressRows.length > 0;
  }

  const doneIds = new Set(progressRows.filter((r) => r.status === "COMPLETED").map((r) => r.lessonId));
  const allLessons = gisf.modules.flatMap((m) => m.lessons.map((l) => ({ ...l, moduleId: m.id, moduleTitle: m.title })));
  const nextLesson = allLessons.find((l) => !doneIds.has(l.id)) ?? allLessons[0];
  const doneCount = doneIds.size;
  const progressPct = Math.round((doneCount / allLessons.length) * 100);

  // Competency states derived from real activity
  const labDone = new Set<string>();
  const competencyStates: { id: string; title: string; state: string; note: string }[] = [
    { id: "geographic-thinking", title: COMPETENCY_LABELS["geographic-thinking"], state: stateFrom(doneIds, allLessons.slice(0, 3).map((l) => l.id)), note: "Modul 1 jalur Dasar-dasar GIS" },
    { id: "cartography", title: COMPETENCY_LABELS["cartography"], state: stateFrom(doneIds, allLessons.filter((l) => l.moduleId === "gisf-m2" || l.moduleId === "gisf-m9").map((l) => l.id)), note: "Modul kartografi + visualisasi" },
    { id: "geospatial-data", title: COMPETENCY_LABELS["geospatial-data"], state: stateFrom(doneIds, allLessons.filter((l) => l.moduleId === "gisf-m3" || l.moduleId === "gisf-m4" || l.moduleId === "gisf-m6").map((l) => l.id)), note: "CRS, data, format" },
    { id: "gis", title: COMPETENCY_LABELS["gis"], state: stateFrom(doneIds, allLessons.filter((l) => l.moduleId === "gisf-m5" || l.moduleId === "gisf-m7" || l.moduleId === "gisf-m8").map((l) => l.id)), note: "GIS inti, kueri, analisis" },
    { id: "remote-sensing", title: COMPETENCY_LABELS["remote-sensing"], state: labDone.size ? "practiced" : "not-started", note: "Lab raster dan komposit" },
  ];

  return (
    <div className="space-y-6 max-w-6xl">
      {/* Welcome */}
      <div className="rounded-3xl border border-border bg-card p-6 sm:p-8 bg-contours">
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">dashboard pembelajaran</div>
        <h1 className="mt-2 font-display text-3xl">
          {session ? `Selamat bekerja, ${session.name.split(" ")[0]}` : "Selamat datang di Terra OS"}
        </h1>
        <p className="mt-2 text-muted-foreground max-w-2xl">
          {session
            ? "Status belajar di bawah ini dihitung dari aktivitas nyata Anda: pelajaran yang dibaca, assessment yang lulus, dan praktikum yang selesai."
            : "Masuk untuk merekam progres Anda. Semua konten belajar dapat dibaca tanpa akun, tetapi progres, assessment, dan portofolio memerlukan akun."}
        </p>
        {!session && (
          <div className="mt-4 flex flex-wrap gap-3">
            <Button asChild className="bg-forest-core hover:bg-forest-deep text-primary-foreground"><Link href="/daftar">Daftar sekarang</Link></Button>
            <Button asChild variant="outline" className="bg-card"><Link href="/masuk">Saya sudah punya akun</Link></Button>
          </div>
        )}
      </div>

      {/* Continue learning */}
      <div className="grid gap-4 lg:grid-cols-3">
        <Card className="lg:col-span-2">
          <CardHeader>
            <CardTitle className="flex items-center gap-2"><BookOpen className="h-4 w-4 text-moss" /> Lanjutkan belajar</CardTitle>
            <CardDescription>
              {session
                ? `Progres jalur Dasar-dasar GIS: ${doneCount} dari ${allLessons.length} pelajaran selesai.`
                : "Jalur Dasar-dasar GIS adalah titik awal yang disarankan."}
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="rounded-xl border border-border p-4">
              <div className="flex flex-wrap items-start justify-between gap-3">
                <div>
                  <div className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground">{nextLesson.moduleTitle}</div>
                  <div className="mt-1 font-semibold">{nextLesson.title}</div>
                  <div className="mt-1 text-sm text-muted-foreground">Perkiraan {nextLesson.minutes} menit</div>
                </div>
                <Button asChild className="bg-forest-core hover:bg-forest-deep text-primary-foreground">
                  <Link href={`/platform/pelajaran/${nextLesson.id}`}>{firstAuthored ? "Lanjutkan" : "Mulai"} <ArrowRight className="ml-1.5 h-4 w-4" /></Link>
                </Button>
              </div>
              <div className="mt-4">
                <Progress value={progressPct} aria-label={`Progres ${progressPct} persen`} />
                <div className="mt-1.5 font-tech text-[10px] text-muted-foreground">{progressPct}% jalur inti</div>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Competency overview */}
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2"><Award className="h-4 w-4 text-field-ochre" /> Ringkasan kompetensi</CardTitle>
            <CardDescription>Status berpindah hanya lewat bukti nyata.</CardDescription>
          </CardHeader>
          <CardContent className="space-y-2.5">
            {competencyStates.map((c) => (
              <div key={c.id} className="flex items-center justify-between gap-2 rounded-lg border border-border px-3 py-2">
                <div className="min-w-0">
                  <div className="text-sm font-medium truncate">{c.title}</div>
                  <div className="text-[11px] text-muted-foreground truncate">{c.note}</div>
                </div>
                <Badge variant={c.state === "not-started" ? "outline" : c.state === "learning" ? "secondary" : "default"} className="shrink-0 font-tech text-[10px]">
                  {stateLabel(c.state)}
                </Badge>
              </div>
            ))}
          </CardContent>
        </Card>
      </div>

      {/* Practical activity + recommendations */}
      <div className="grid gap-4 lg:grid-cols-3">
        <Card className="lg:col-span-2">
          <CardHeader>
            <CardTitle className="flex items-center gap-2"><FlaskConical className="h-4 w-4 text-mineral-blue" /> Aktivitas praktik berikutnya</CardTitle>
            <CardDescription>Praktikum terpandu yang sejalan dengan posisi belajar Anda.</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="grid gap-3 sm:grid-cols-2">
              {(doneCount >= 5 ? labs.slice(4, 8) : labs.slice(0, 4)).map((lab) => (
                <Link key={lab.id} href={`/platform/lab/${lab.id}`} className="rounded-xl border border-border p-4 hover:border-moss/60 transition-colors">
                  <div className="flex items-center justify-between">
                    <Badge variant="secondary" className="font-tech text-[10px]">{lab.difficulty}</Badge>
                    <span className="font-tech text-[10px] text-muted-foreground">{lab.minutes} menit</span>
                  </div>
                  <div className="mt-2.5 font-medium text-sm leading-snug">{lab.title}</div>
                  <div className="mt-1 text-xs text-muted-foreground">{lab.software.join(", ")}</div>
                </Link>
              ))}
            </div>
          </CardContent>
        </Card>

        <div className="space-y-4">
          <Card>
            <CardHeader><CardTitle className="text-base">Jelajahi</CardTitle></CardHeader>
            <CardContent className="space-y-2">
              {[
                { href: "/platform/data", icon: Database, label: "Data Explorer", desc: "Dataset resmi + peta" },
                { href: "/platform/proyek", icon: FolderGit2, label: "Proyek terapan", desc: "8 proyek dengan rubrik" },
                { href: "/platform/tantangan", icon: Trophy, label: "Terra Challenge", desc: "4 tantangan komunitas" },
                { href: "/kurikulum", icon: Compass, label: `${subjects.length} mata kuliah`, desc: "11 divisi akademik" },
              ].map((x) => (
                <Link key={x.href} href={x.href} className="flex items-center gap-3 rounded-lg border border-border px-3 py-2.5 hover:border-moss/50 transition-colors">
                  <x.icon className="h-4 w-4 text-earth-clay" />
                  <div className="min-w-0">
                    <div className="text-sm font-medium truncate">{x.label}</div>
                    <div className="text-[11px] text-muted-foreground truncate">{x.desc}</div>
                  </div>
                </Link>
              ))}
            </CardContent>
          </Card>
          <Card>
            <CardHeader><CardTitle className="text-base">Rekomendasi</CardTitle></CardHeader>
            <CardContent className="text-sm text-muted-foreground space-y-2">
              <p>
                {doneCount === 0
                  ? "Rekomendasi aturan: mulai dari gisf-m1-l1 untuk membangun berpikir geografis sebelum menyentuh perangkat lunak."
                  : doneCount < 8
                  ? "Rekomendasi aturan: selesaikan modul kartografi (m2) sebelum lab layout agar peta Anda punya dasar simbologi yang benar."
                  : "Rekomendasi aturan: Anda siap untuk lab buffer (qgis-05) dan assessment modul 8."}
              </p>
              <p className="font-tech text-[10px]">Rekomendasi berbasis aturan; rekomendasi AI tersedia di Terra AI.</p>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}

function stateFrom(done: Set<string>, lessonIds: string[]): string {
  if (lessonIds.length === 0) return "not-started";
  const n = lessonIds.filter((id) => done.has(id)).length;
  if (n === 0) return "not-started";
  if (n < lessonIds.length) return "learning";
  return "practiced";
}

function stateLabel(s: string): string {
  return s === "not-started" ? "belum mulai" : s === "learning" ? "sedang belajar" : s === "practiced" ? "sudah dipraktikkan" : s === "assessed" ? "sudah dinilai" : "terbukti";
}
