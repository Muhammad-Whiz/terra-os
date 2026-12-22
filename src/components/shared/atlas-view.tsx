"use client";

import * as React from "react";
import { LazyMap } from "./lazy-map";
import { cn } from "@/lib/utils";
import { FlaskConical, Compass, ListChecks, Layers } from "lucide-react";

type AtlasEntry = {
  id: string; title: string; subtitle: string; kind: string;
  mapStyle: { basemap: string; center: [number, number]; zoom: number };
  bbox: [number, number, number, number];
  source: string; sourceDate: string; scale: string; legend: string[];
  orientation: string; projection: string; scientificExplanation: string;
  geographicInterpretation: string; analyticalQuestions: string[];
};

export function AtlasView({ entries, initialId }: { entries: AtlasEntry[]; initialId?: string }) {
  const [activeId, setActiveId] = React.useState(initialId ?? entries[0]?.id);
  const active = entries.find((e) => e.id === activeId) ?? entries[0];

  if (!active) return null;

  const kindLabel = active.kind === "real-map" ? "peta riil" : "peta hibrid data riil";

  return (
    <div className="grid gap-4 lg:grid-cols-4 animate-in fade-in slide-in-from-bottom-2 duration-700 delay-100 fill-mode-both">
      {/* Entry list */}
      <div
        className="lg:col-span-1 space-y-2 max-h-[700px] overflow-y-auto scrollbar-thin pr-1.5"
        role="listbox"
        aria-label="Daftar entri atlas"
      >
        {entries.map((e) => (
          <button
            key={e.id}
            onClick={() => setActiveId(e.id)}
            role="option"
            aria-selected={e.id === active.id}
            className={cn(
              "w-full min-h-[56px] text-left rounded-xl border px-3.5 py-2.5 transition-all duration-200",
              e.id === active.id
                ? "border-forest-core/70 bg-accent shadow-sm ring-1 ring-forest-core/25 dark:border-moss/60 dark:ring-moss/30"
                : "border-border bg-card hover:border-moss/50 hover:bg-accent/40 hover:shadow-sm"
            )}
          >
            <div className="text-sm font-medium leading-snug">{e.title}</div>
            <div className="mt-0.5 text-[11px] text-muted-foreground line-clamp-1">{e.subtitle}</div>
            <div className="mt-1.5 flex flex-wrap gap-1">
              <span
                className={cn(
                  "inline-flex items-center gap-1 rounded-md px-1.5 py-0.5 font-tech text-[9px] uppercase tracking-wide",
                  e.kind === "real-map"
                    ? "bg-moss/15 text-forest-core dark:text-chart-4"
                    : "bg-field-ochre/15 text-foreground dark:bg-field-ochre/10 dark:text-contour-sand"
                )}
              >
                {e.kind === "real-map" ? "peta riil" : "hibrid"}
              </span>
              <span className="inline-flex items-center gap-1 rounded-md bg-mineral-blue/10 px-1.5 py-0.5 font-tech text-[9px] tracking-wide text-mineral-blue dark:text-chart-2">
                <Layers className="h-2.5 w-2.5" aria-hidden="true" />
                {e.mapStyle.basemap}
              </span>
            </div>
          </button>
        ))}
      </div>

      {/* Map + metadata */}
      <div className="lg:col-span-3 space-y-4">
        <div className="hover-lift rounded-3xl border border-border bg-card p-4 sm:p-5 shadow-sm">
          <div className="flex flex-wrap items-start justify-between gap-2">
            <div>
              <h2 className="font-display text-xl">{active.title}</h2>
              <p className="text-sm text-muted-foreground">{active.subtitle}</p>
            </div>
            <div className="flex flex-wrap items-center gap-1.5">
              <span className="font-tech text-[10px] uppercase tracking-wide rounded-lg bg-moss/15 text-forest-core dark:text-chart-4 px-2 py-1">
                {kindLabel}
              </span>
              <span className="font-tech text-[10px] uppercase tracking-wide rounded-lg bg-mineral-blue/10 text-mineral-blue dark:text-chart-2 px-2 py-1">
                basemap: {active.mapStyle.basemap}
              </span>
            </div>
          </div>
          <div className="mt-4">
            <LazyMap
              basemap={active.mapStyle.basemap as "osm" | "opentopomap"}
              center={active.mapStyle.center}
              zoom={active.mapStyle.zoom}
              height={420}
              attributionExtra={`sumber entri: ${active.source}`}
            />
          </div>
        </div>

        <div className="grid gap-4 md:grid-cols-2">
          <div className="hover-lift rounded-2xl border border-border bg-card p-5">
            <h3 className="font-semibold text-sm font-tech uppercase tracking-wide text-muted-foreground mb-3">Metadata kartografis</h3>
            <dl className="space-y-2 text-sm">
              <div><dt className="font-tech text-[10px] uppercase text-muted-foreground">Sumber data</dt><dd>{active.source}</dd></div>
              <div><dt className="font-tech text-[10px] uppercase text-muted-foreground">Tanggal data</dt><dd>{active.sourceDate}</dd></div>
              <div><dt className="font-tech text-[10px] uppercase text-muted-foreground">Skala</dt><dd>{active.scale}</dd></div>
              <div><dt className="font-tech text-[10px] uppercase text-muted-foreground">Orientasi</dt><dd>{active.orientation}</dd></div>
              <div><dt className="font-tech text-[10px] uppercase text-muted-foreground">Proyeksi</dt><dd>{active.projection}</dd></div>
              <div>
                <dt className="font-tech text-[10px] uppercase text-muted-foreground">Legenda</dt>
                <dd><ul className="list-disc list-inside text-muted-foreground space-y-0.5">{active.legend.map((l) => <li key={l}>{l}</li>)}</ul></dd>
              </div>
            </dl>
          </div>
          <div className="space-y-4">
            <div className="hover-lift rounded-2xl border border-mineral-blue/40 bg-mineral-blue/5 p-5">
              <h3 className="flex items-center gap-2 font-semibold text-sm mb-2">
                <FlaskConical className="h-3.5 w-3.5 text-mineral-blue dark:text-chart-2" aria-hidden="true" />
                Penjelasan ilmiah
              </h3>
              <p className="text-sm leading-relaxed">{active.scientificExplanation}</p>
            </div>
            <div className="hover-lift rounded-2xl border border-earth-clay/40 bg-earth-clay/5 p-5">
              <h3 className="flex items-center gap-2 font-semibold text-sm mb-2">
                <Compass className="h-3.5 w-3.5 text-earth-clay dark:text-chart-5" aria-hidden="true" />
                Interpretasi geografis
              </h3>
              <p className="text-sm leading-relaxed">{active.geographicInterpretation}</p>
            </div>
          </div>
        </div>

        <div className="hover-lift rounded-2xl border border-field-ochre/40 bg-field-ochre/5 p-5">
          <h3 className="flex items-center gap-2 font-semibold text-sm mb-2.5">
            <ListChecks className="h-3.5 w-3.5 text-field-ochre dark:text-contour-sand" aria-hidden="true" />
            Pertanyaan analitis
          </h3>
          <ol className="space-y-1.5 text-sm list-decimal list-inside">
            {active.analyticalQuestions.map((q) => <li key={q}>{q}</li>)}
          </ol>
        </div>
      </div>
    </div>
  );
}
