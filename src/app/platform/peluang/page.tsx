import { getCurated } from "@/lib/content";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { ExternalLink, Building2, MapPin, ShieldCheck } from "lucide-react";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Info } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Peluang" };

export default function OpportunitiesPage() {
  const { opportunities, note } = getCurated<{ note: string; opportunities: { id: string; title: string; organization: string; category: string; description: string; eligibility: string; skills: string[]; location: string; officialLink: string | null; applicationInfo: string; verification: string; verifiedDate: string }[] }>("opportunities")!;
  const cats = [...new Set(opportunities.map((o) => o.category))];
  return (
    <div className="space-y-6 max-w-5xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">terra opportunities</div>
        <h1 className="mt-1.5 font-display text-3xl">Peluang</h1>
        <p className="mt-2 text-muted-foreground max-w-3xl">
          Magang, beasiswa, komunitas, dan jalur pengembangan profesional terkurasi. Tanpa tanggal batas waktu yang
          tidak dapat kami verifikasi; selalu periksa portal resmi.
        </p>
      </div>

      <Alert className="border-field-ochre/40 bg-field-ochre/5">
        <Info className="h-4 w-4 text-field-ochre" />
        <AlertTitle>Kurasi manual dan jujur</AlertTitle>
        <AlertDescription>{note}</AlertDescription>
      </Alert>

      <div className="flex flex-wrap gap-2">
        {cats.map((c) => <Badge key={c} variant="outline" className="font-tech text-[10px]">{c}</Badge>)}
      </div>

      <div className="grid gap-4 md:grid-cols-2">
        {opportunities.map((o) => (
          <Card key={o.id}>
            <CardHeader>
              <div className="flex items-center justify-between">
                <Badge variant="secondary" className="font-tech text-[10px]">{o.category}</Badge>
                <span className="font-tech text-[10px] text-muted-foreground flex items-center gap-1"><ShieldCheck className="h-3 w-3 text-moss" /> {o.verification}</span>
              </div>
              <CardTitle className="text-base leading-snug">{o.title}</CardTitle>
              <CardDescription className="flex items-center gap-1.5"><Building2 className="h-3.5 w-3.5" /> {o.organization}</CardDescription>
            </CardHeader>
            <CardContent className="space-y-3">
              <p className="text-sm text-muted-foreground leading-relaxed">{o.description}</p>
              <div className="text-xs space-y-1">
                <div><span className="font-medium">Kelayakan: </span>{o.eligibility}</div>
                <div className="flex items-center gap-1"><MapPin className="h-3 w-3" /> {o.location}</div>
                <div><span className="font-medium">Cara daftar: </span>{o.applicationInfo}</div>
              </div>
              {o.officialLink && (
                <a href={o.officialLink} target="_blank" rel="noreferrer" className="inline-flex items-center gap-1.5 text-sm font-medium text-forest-core hover:underline">
                  <ExternalLink className="h-3.5 w-3.5" /> Tautan resmi
                </a>
              )}
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
