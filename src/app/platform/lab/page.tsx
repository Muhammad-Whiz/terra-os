import Link from "next/link";
import { getCurated } from "@/lib/content";
import { cn } from "@/lib/utils";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { FlaskConical, Clock, ArrowRight } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Praktikum GIS" };

/* Titik warna tingkat kesulitan memakai aksen palet Terra (moss, ochre, clay). */
const DIFFICULTY_DOT: Record<string, string> = {
  pemula: "bg-moss",
  "pemula-menengah": "bg-field-ochre",
  menengah: "bg-earth-clay",
};

export default function LabsPage() {
  const { labs } = getCurated<{ labs: { id: string; title: string; difficulty: string; minutes: number; software: string[]; scenario: string }[] }>("labs")!;
  return (
    <div className="space-y-6 max-w-6xl">
      <div className="animate-in fade-in slide-in-from-bottom-2 duration-700 fill-mode-both">
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">terra skill labs</div>
        <h1 className="mt-2 font-display text-3xl sm:text-4xl text-balance">Praktikum GIS</h1>
        <p className="mt-3 text-muted-foreground max-w-3xl leading-relaxed">
          Laboratorium terpandu dengan langkah-langkah lengkap, penjelasan ilmiah di balik setiap langkah, kesalahan umum,
          pemecahan masalah, tantangan, dan penilaian. Mengutamakan perangkat lunak open source; tidak ada jalur belajar
          yang mensyaratkan lisensi berbayar.
        </p>
      </div>
      {/* Daftar panjang: dibatasi tingginya di layar besar dengan scrollbar tipis; di layar kecil mengalir natural. */}
      <div className="relative">
        <div className="lg:max-h-[720px] lg:overflow-y-auto scrollbar-thin lg:pr-2 overscroll-contain animate-in fade-in slide-in-from-bottom-3 duration-700 delay-100 fill-mode-both">
          <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-3">
            {labs.map((lab) => (
              <Link
                key={lab.id}
                href={`/platform/lab/${lab.id}`}
                aria-label={`Buka praktikum ${lab.title}`}
                className="group rounded-xl focus-visible:outline-ring"
              >
                <Card className="h-full group-hover:border-moss/60 hover-lift gap-4">
                  <CardHeader>
                    <div className="flex items-center justify-between">
                      <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-accent text-primary dark:text-chart-4">
                        <FlaskConical className="h-4 w-4" aria-hidden="true" />
                      </div>
                      <Badge variant="secondary" className="font-tech text-[10px]">
                        <Clock className="mr-1 h-3 w-3" aria-hidden="true" />
                        {lab.minutes} mnt
                      </Badge>
                    </div>
                    <CardTitle className="text-base leading-snug">{lab.title}</CardTitle>
                    <CardDescription className="line-clamp-2">{lab.scenario}</CardDescription>
                  </CardHeader>
                  <CardContent className="flex items-center justify-between gap-2">
                    <div className="flex gap-1.5 flex-wrap">
                      <Badge variant="outline" className="font-tech text-[10px]">
                        <span
                          className={cn("h-1.5 w-1.5 rounded-full", DIFFICULTY_DOT[lab.difficulty] ?? "bg-muted-foreground")}
                          aria-hidden="true"
                        />
                        {lab.difficulty}
                      </Badge>
                      {lab.software.slice(0, 2).map((s) => (
                        <Badge key={s} variant="outline" className="font-tech text-[10px]">{s}</Badge>
                      ))}
                      {lab.software.length > 2 && (
                        <Badge variant="outline" className="font-tech text-[10px] text-muted-foreground">
                          +{lab.software.length - 2}
                        </Badge>
                      )}
                    </div>
                    <ArrowRight
                      className="h-4 w-4 shrink-0 -translate-x-1 text-muted-foreground opacity-0 transition-all duration-200 group-hover:translate-x-0 group-hover:opacity-100 group-hover:text-forest-core dark:group-hover:text-chart-4"
                      aria-hidden="true"
                    />
                  </CardContent>
                </Card>
              </Link>
            ))}
          </div>
        </div>
        <div className="pointer-events-none hidden lg:block absolute bottom-0 inset-x-0 h-8 bg-gradient-to-t from-background via-background/70 to-transparent" aria-hidden="true" />
      </div>
    </div>
  );
}
