import Link from "next/link";
import { getCurated } from "@/lib/content";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { FolderGit2, Clock, ArrowRight } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Proyek" };

export default function ProjectsPage() {
  const { projects } = getCurated<{ projects: { id: string; title: string; category: string; difficulty: string; hours: number; problem: string }[] }>("projects")!;
  return (
    <div className="space-y-6 max-w-6xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">terra projects</div>
        <h1 className="mt-1.5 font-display text-3xl">Proyek Terapan</h1>
        <p className="mt-2 text-muted-foreground max-w-3xl">
          Proyek geografis end-to-end dengan data riil, metodologi eksplisit, keterbatasan yang diakui secara jujur,
          dan rubrik penilaian. Tidak ada proyek yang mengklaim menghasilkan penilaian resmi kebijakan atau risiko bencana.
        </p>
      </div>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {projects.map((p) => (
          <Link key={p.id} href={`/platform/proyek/${p.id}`} className="group">
            <Card className="h-full transition-colors group-hover:border-moss/60">
              <CardHeader>
                <div className="flex items-center justify-between">
                  <FolderGit2 className="h-5 w-5 text-earth-clay" />
                  <Badge variant="secondary" className="font-tech text-[10px]"><Clock className="mr-1 h-3 w-3" />{p.hours} jam</Badge>
                </div>
                <CardTitle className="text-base leading-snug">{p.title}</CardTitle>
                <CardDescription className="line-clamp-3">{p.problem}</CardDescription>
              </CardHeader>
              <CardContent className="flex items-center justify-between">
                <Badge variant="outline" className="font-tech text-[10px]">{p.category}</Badge>
                <ArrowRight className="h-4 w-4 text-muted-foreground group-hover:text-forest-core transition-colors" />
              </CardContent>
            </Card>
          </Link>
        ))}
      </div>
    </div>
  );
}
