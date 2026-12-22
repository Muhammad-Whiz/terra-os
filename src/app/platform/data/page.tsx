import { getCurated } from "@/lib/content";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Database, ExternalLink, MapPin, ShieldCheck } from "lucide-react";
import { LazyMap } from "@/components/shared/lazy-map";
import { DatasetFilters } from "@/components/platform/dataset-filters";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Data Explorer" };

type Dataset = {
  id: string; title: string; provider: string; description: string;
  category: string; coverage: string; resolution: string; temporal: string;
  format: string; license: string; access: string; downloadUrl: string | null;
  apiUrl: string | null; citation: string; verification: string; verifiedDate: string;
  subjects: string[]; notes: string;
};

const CATEGORIES: Record<string, string> = {
  "elevation": "Elevasi", "geographic-reference": "Referensi Geografis",
  "roads": "Jalan & Bangunan", "satellite-imagery": "Citra Satelit",
  "climate": "Iklim", "disaster": "Bencana", "administrative-boundaries": "Batas Administrasi",
  "land-cover": "Tutupan Lahan", "population": "Kependudukan",
};

export default async function DataExplorerPage({ searchParams }: { searchParams: Promise<{ ds?: string; cat?: string }> }) {
  const { ds, cat } = await searchParams;
  const { datasets } = getCurated<{ datasets: Dataset[] }>("datasets")!;
  const activeCat = cat ?? null;
  const filtered = activeCat ? datasets.filter((d) => d.category === activeCat) : datasets;
  const active = ds ? datasets.find((d) => d.id === ds) ?? null : null;
  const preview = active ?? datasets[0];

  return (
    <div className="space-y-6 max-w-6xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">terra data explorer</div>
        <h1 className="mt-1.5 font-display text-3xl">Katalog Dataset Geospasial</h1>
        <p className="mt-2 text-muted-foreground max-w-3xl">
          Dataset resmi terkurasi dengan metadata lengkap dan tanggal verifikasi. Terra OS tidak mendistribusikan ulang data;
          kami mengarahkan Anda langsung ke portal resmi dan mengajarkan cara memakainya.
        </p>
      </div>

      <DatasetFilters datasets={datasets.map((d) => ({ id: d.id, title: d.title, provider: d.provider, category: d.category, verification: d.verification }))} />

      <div className="grid gap-4 lg:grid-cols-5">
        {/* Catalog list */}
        <div className="lg:col-span-2 space-y-2 max-h-[560px] overflow-y-auto scrollbar-thin pr-1">
          {(activeCat ? filtered : filtered).map((d) => (
            <a
              key={d.id}
              href={`/platform/data?ds=${d.id}${activeCat ? `&cat=${activeCat}` : ""}`}
              className={`block rounded-xl border p-3.5 transition-colors ${preview.id === d.id ? "border-forest-core bg-accent" : "border-border hover:border-moss/50 bg-card"}`}
            >
              <div className="flex items-center justify-between gap-2">
                <span className="font-tech text-[10px] text-muted-foreground uppercase">{CATEGORIES[d.category] ?? d.category}</span>
                <span className={`font-tech text-[9px] px-1.5 py-0.5 rounded ${d.verification === "VERIFIED_FETCHED" ? "bg-moss/15 text-moss" : d.verification === "VERIFIED_SEARCH" ? "bg-field-ochre/15 text-field-ochre" : "bg-muted text-muted-foreground"}`}>
                  {d.verification}
                </span>
              </div>
              <div className="mt-1 text-sm font-medium leading-snug">{d.title}</div>
              <div className="mt-0.5 text-[11px] text-muted-foreground">{d.provider}</div>
            </a>
          ))}
        </div>

        {/* Detail + map */}
        <div className="lg:col-span-3 space-y-4">
          <Card>
            <CardHeader>
              <div className="flex items-center gap-2">
                <Database className="h-4 w-4 text-forest-core" />
                <CardTitle className="text-lg">{preview.title}</CardTitle>
              </div>
              <p className="text-sm text-muted-foreground">{preview.description}</p>
            </CardHeader>
            <CardContent>
              <dl className="grid gap-x-6 gap-y-2.5 text-sm sm:grid-cols-2">
                {[
                  ["Penyedia", preview.provider],
                  ["Kategori", CATEGORIES[preview.category] ?? preview.category],
                  ["Cakupan", preview.coverage],
                  ["Resolusi", preview.resolution],
                  ["Cakupan waktu", preview.temporal],
                  ["Format", preview.format],
                  ["Lisensi", preview.license],
                  ["Cara akses", preview.access],
                ].map(([k, v]) => (
                  <div key={k as string}>
                    <dt className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground">{k}</dt>
                    <dd className="leading-snug">{v}</dd>
                  </div>
                ))}
              </dl>
              <div className="mt-4 flex flex-wrap gap-2">
                {preview.downloadUrl && (
                  <a href={preview.downloadUrl} target="_blank" rel="noreferrer" className="inline-flex items-center gap-1.5 rounded-lg bg-forest-core text-primary-foreground px-3.5 py-2 text-sm font-medium hover:bg-forest-deep transition-colors">
                    <ExternalLink className="h-3.5 w-3.5" /> Portal resmi
                  </a>
                )}
              </div>
              <div className="mt-4 rounded-xl border border-border p-3.5 text-xs text-muted-foreground space-y-1.5">
                <div><span className="font-medium text-foreground">Sitasi: </span>{preview.citation}</div>
                <div><span className="font-medium text-foreground">Catatan penggunaan: </span>{preview.notes}</div>
                <div className="flex items-center gap-1.5 pt-1"><ShieldCheck className="h-3.5 w-3.5 text-moss" /> Diverifikasi {preview.verifiedDate} | status {preview.verification}</div>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle className="text-base flex items-center gap-2"><MapPin className="h-4 w-4 text-mineral-blue" /> Pratinjau peta (tile resmi, lazy-load)</CardTitle>
              <p className="text-sm text-muted-foreground">Peta web berat diload hanya saat tab ini dibuka. Atribusi tile tampil di peta.</p>
            </CardHeader>
            <CardContent>
              <Tabs defaultValue="topomap" className="w-full">
                <TabsList>
                  <TabsTrigger value="topomap">Topografi</TabsTrigger>
                  <TabsTrigger value="street">Jalan</TabsTrigger>
                </TabsList>
                <TabsContent value="topomap">
                  <LazyMap basemap="opentopomap" center={[113.5, -2.0]} zoom={4.6} height={380} />
                </TabsContent>
                <TabsContent value="street">
                  <LazyMap basemap="osm" center={[113.5, -2.0]} zoom={4.6} height={380} />
                </TabsContent>
              </Tabs>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
