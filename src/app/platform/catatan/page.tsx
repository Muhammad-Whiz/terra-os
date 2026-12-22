import Link from "next/link";
import { getSession } from "@/lib/auth";
import { db } from "@/lib/db";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { NotebookPen } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Catatan Akademik" };
export const dynamic = "force-dynamic";

export default async function NotesPage() {
  const session = await getSession();
  let notes: { id: string; body: string; targetId: string; targetType: string; updatedAt: Date }[] = [];
  let bookmarks: { id: string; targetId: string; targetType: string }[] = [];
  let dbOk = true;
  if (session) {
    try {
      if (db) {
        notes = await db.note.findMany({ where: { userId: session.uid }, orderBy: { updatedAt: "desc" } });
        bookmarks = await db.bookmark.findMany({ where: { userId: session.uid }, orderBy: { createdAt: "desc" } });
      } else dbOk = false;
    } catch { dbOk = false; }
  }

  return (
    <div className="space-y-6 max-w-4xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">catatan akademik</div>
        <h1 className="mt-1.5 font-display text-3xl">Catatan dan Penanda</h1>
        <p className="mt-2 text-muted-foreground">Catatan pribadi yang Anda tulis di pelajaran, plus semua penanda (bookmark) Anda.</p>
      </div>
      {!session && <Card className="border-dashed"><CardContent className="pt-6 text-sm text-muted-foreground">Masuk untuk melihat catatan Anda. Catatan dibuat dari halaman pelajaran.</CardContent></Card>}
      {session && dbOk && (
        <div className="grid gap-4 md:grid-cols-2">
          <Card>
            <CardHeader><CardTitle className="text-base flex items-center gap-2"><NotebookPen className="h-4 w-4 text-moss" /> Catatan ({notes.length})</CardTitle></CardHeader>
            <CardContent className="space-y-2 max-h-96 overflow-y-auto scrollbar-thin">
              {notes.length === 0 && <p className="text-sm text-muted-foreground">Belum ada catatan.</p>}
              {notes.map((n) => (
                <div key={n.id} className="rounded-lg border border-border px-3.5 py-2.5 text-sm">
                  <div className="whitespace-pre-wrap">{n.body}</div>
                  <div className="mt-1.5 flex items-center justify-between font-tech text-[10px] text-muted-foreground">
                    <span>{new Date(n.updatedAt).toLocaleString("id-ID")}</span>
                    {n.targetType === "lesson" && <Link href={`/platform/pelajaran/${n.targetId}`} className="hover:text-forest-core">buka pelajaran</Link>}
                  </div>
                </div>
              ))}
            </CardContent>
          </Card>
          <Card>
            <CardHeader><CardTitle className="text-base">Penanda ({bookmarks.length})</CardTitle></CardHeader>
            <CardContent className="space-y-2 max-h-96 overflow-y-auto scrollbar-thin">
              {bookmarks.length === 0 && <p className="text-sm text-muted-foreground">Belum ada penanda.</p>}
              {bookmarks.map((b) => (
                <div key={b.id} className="rounded-lg border border-border px-3.5 py-2.5 text-sm flex items-center justify-between gap-2">
                  <span className="font-tech text-[11px] text-muted-foreground">{b.targetType}</span>
                  {b.targetType === "lesson" ? (
                    <Link href={`/platform/pelajaran/${b.targetId}`} className="font-tech text-[11px] hover:text-forest-core">{b.targetId}</Link>
                  ) : (
                    <span className="font-tech text-[11px]">{b.targetId}</span>
                  )}
                </div>
              ))}
            </CardContent>
          </Card>
        </div>
      )}
      {session && !dbOk && <Card className="border-dashed"><CardContent className="pt-6 text-sm text-muted-foreground">Database belum dikonfigurasi di lingkungan ini.</CardContent></Card>}
    </div>
  );
}
