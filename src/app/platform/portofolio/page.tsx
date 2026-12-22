import { getSession } from "@/lib/auth";
import { db } from "@/lib/db";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { PortfolioManager } from "@/components/shared/portfolio-manager";
import { Briefcase, Lock } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Portofolio" };
export const dynamic = "force-dynamic";

export default async function PortfolioPage() {
  const session = await getSession();
  let items: { id: string; title: string; description: string; itemKind: string; visibility: string; updatedAt: Date }[] = [];
  let dbOk = true;
  if (session) {
    try {
      if (db) items = await db.portfolioItem.findMany({ where: { userId: session.uid }, orderBy: { updatedAt: "desc" } });
      else dbOk = false;
    } catch { dbOk = false; }
  }
  let publicItems: (typeof items) & { user?: { name: string } }[] = [];
  if (dbOk && db) {
    publicItems = await db.portfolioItem.findMany({ where: { visibility: "PUBLIC" }, orderBy: { updatedAt: "desc" }, take: 12, include: { user: { select: { name: true } } } }).catch(() => []);
  }

  return (
    <div className="space-y-6 max-w-5xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">terra portfolio</div>
        <h1 className="mt-1.5 font-display text-3xl">Portofolio</h1>
        <p className="mt-2 text-muted-foreground max-w-3xl">
          Rekam bukti kemampuan Anda: peta, analisis, proyek, dan aplikasi WebGIS. Visibilitas kendali penuh Anda:
          privat, tidak terdaftar, atau publik.
        </p>
      </div>

      {!session && (
        <Card className="border-dashed">
          <CardHeader className="pb-2"><CardTitle className="text-base flex items-center gap-2"><Lock className="h-4 w-4 text-muted-foreground" /> Masuk diperlukan</CardTitle></CardHeader>
          <CardContent><p className="text-sm text-muted-foreground">Buat akun untuk mengelola portofolio pribadi Anda.</p></CardContent>
        </Card>
      )}

      {session && dbOk && <PortfolioManager items={items.map((i) => ({ id: i.id, title: i.title, description: i.description, itemKind: i.itemKind, visibility: i.visibility }))} />}

      {session && !dbOk && (
        <Card className="border-dashed"><CardContent className="pt-4 text-sm text-muted-foreground">Database belum dikonfigurasi pada lingkungan ini; fitur portofolio memerlukan database.</CardContent></Card>
      )}

      {publicItems.length > 0 && (
        <section>
          <h2 className="font-display text-2xl mb-3">Portofolio publik dari mahasiswa lain</h2>
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
            {publicItems.map((it) => (
              <Card key={it.id}>
                <CardHeader className="pb-2">
                  <CardTitle className="text-sm font-medium">{it.title}</CardTitle>
                  <CardDescription className="line-clamp-2 text-xs">{it.description}</CardDescription>
                </CardHeader>
                <CardContent className="flex items-center justify-between">
                  <Badge variant="outline" className="font-tech text-[10px]">{it.itemKind}</Badge>
                  <span className="text-xs text-muted-foreground">{it.user.name}</span>
                </CardContent>
              </Card>
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
