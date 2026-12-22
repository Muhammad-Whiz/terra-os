import Link from "next/link";
import { getCurated } from "@/lib/content";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Compass, Clock, ArrowRight } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Jalur Belajar" };

export default function PathwaysPage() {
  const { pathways } = getCurated<{ pathways: { id: string; title: string; description: string; estimatedHours: number; modules: { lessons: unknown[] }[] }[] }>("pathways")!;
  return (
    <div className="space-y-6 max-w-6xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">terra pathways</div>
        <h1 className="mt-1.5 font-display text-3xl">Jalur Belajar</h1>
        <p className="mt-2 text-muted-foreground max-w-3xl">
          Setiap jalur menghubungkan pengetahuan, praktik, assessment, dan proyek ke dalam satu urutan kompetensi.
          Selesaikan modul secara berurutan: keterampilan spasial dibangun berlapis, bukan ditebak.
        </p>
      </div>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {pathways.map((p) => (
          <Link key={p.id} href={`/platform/program/${p.id}`} className="group">
            <Card className="h-full transition-colors group-hover:border-moss/60">
              <CardHeader>
                <div className="flex items-center justify-between">
                  <Compass className="h-5 w-5 text-forest-core" />
                  <Badge variant="secondary" className="font-tech text-[10px]"><Clock className="mr-1 h-3 w-3" />{p.estimatedHours} jam</Badge>
                </div>
                <CardTitle className="text-lg leading-snug">{p.title}</CardTitle>
                <CardDescription className="line-clamp-3">{p.description}</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="flex items-center justify-between text-sm">
                  <span className="text-muted-foreground">{p.modules.length} modul</span>
                  <span className="inline-flex items-center text-forest-core font-medium">Buka jalur <ArrowRight className="ml-1 h-4 w-4" /></span>
                </div>
              </CardContent>
            </Card>
          </Link>
        ))}
      </div>
    </div>
  );
}
