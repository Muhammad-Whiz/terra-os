import { redirect } from "next/navigation";
import { getSession } from "@/lib/auth";
import { db } from "@/lib/db";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { ShieldCheck, Users, FileStack } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Admin" };
export const dynamic = "force-dynamic";

export default async function AdminPage() {
  const session = await getSession();
  if (!session || !["EDITOR", "REVIEWER", "ADMIN"].includes(session.role)) {
    redirect("/masuk");
  }
  let counts = { users: 0, content: 0, drafts: 0, published: 0 };
  try {
    const [u, c, d, p] = await Promise.all([
      db.user.count(), db.contentItem.count(),
      db.contentItem.count({ where: { status: { in: ["DRAFT", "REVIEW"] } } }),
      db.contentItem.count({ where: { status: "PUBLISHED" } }),
    ]);
    counts = { users: u, content: c, drafts: d, published: p };
  } catch { /* db unavailable */ }

  return (
    <div className="space-y-6 max-w-5xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">administrasi</div>
        <h1 className="mt-1.5 font-display text-3xl">Panel Konten</h1>
        <p className="mt-2 text-muted-foreground">
          Peran Anda: <Badge variant="secondary" className="font-tech text-[10px]">{session.role}</Badge>
        </p>
      </div>

      <div className="grid gap-4 sm:grid-cols-4">
        {[
          { label: "Pengguna", value: counts.users, icon: Users },
          { label: "Item konten", value: counts.content, icon: FileStack },
          { label: "Draft/Review", value: counts.drafts, icon: FileStack },
          { label: "Terbit", value: counts.published, icon: ShieldCheck },
        ].map((s) => (
          <Card key={s.label}>
            <CardHeader className="pb-1"><CardTitle className="text-xs font-medium text-muted-foreground flex items-center gap-1.5"><s.icon className="h-3.5 w-3.5" /> {s.label}</CardTitle></CardHeader>
            <CardContent><div className="font-display text-3xl">{s.value}</div></CardContent>
          </Card>
        ))}
      </div>

      <Card>
        <CardHeader><CardTitle className="text-lg">Alur kerja konten</CardTitle></CardHeader>
        <CardContent className="text-sm text-muted-foreground space-y-2 leading-relaxed">
          <p>Editor membuat konten dalam status DRAFT dan mengajukan REVIEW. Reviewer dan Admin menyetujui (APPROVED) dan menerbitkan (PUBLISHED). Editor tidak dapat menerbitkan sendiri; penegakan dilakukan di API server.</p>
          <p>Konten terkurasi v1 (mata kuliah, pelajaran, lab, dataset) dikelola sebagai korpus data berversi di folder content/; konten yang dibuat melalui panel ini disimpan di tabel ContentItem.</p>
          <p>Setiap konten membawa status verifikasi: TERRA_ORIGINAL, VERIFIED_FETCHED, VERIFIED_SEARCH, atau PATTERN. Tidak ada konten yang menyamar sebagai sumber resmi.</p>
        </CardContent>
      </Card>
    </div>
  );
}
