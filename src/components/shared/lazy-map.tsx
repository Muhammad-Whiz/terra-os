"use client";

import * as React from "react";
import dynamic from "next/dynamic";
import { LoaderCircle } from "lucide-react";

/**
 * MapLibre map is heavy: it is loaded lazily only when a user actually opens a
 * map view (low-bandwidth rule §25). While loading, the page remains usable.
 */
const MapLibreView = dynamic(() => import("./maplibre-view"), {
  ssr: false,
  loading: () => (
    <div
      className="relative flex h-full min-h-[320px] w-full flex-col items-center justify-center gap-2.5 overflow-hidden rounded-xl border border-border bg-muted/40"
      role="status"
      aria-live="polite"
    >
      <div className="absolute inset-0 bg-graticule" aria-hidden="true" />
      <LoaderCircle className="relative h-5 w-5 animate-spin text-moss dark:text-chart-4" aria-hidden="true" />
      <div className="relative font-tech text-xs text-muted-foreground">Memuat peta (ringan, lazy-load)...</div>
    </div>
  ),
});

export function LazyMap(props: {
  basemap: "osm" | "opentopomap";
  center: [number, number];
  zoom: number;
  height?: number;
  attributionExtra?: string;
}) {
  return <MapLibreView {...props} />;
}
