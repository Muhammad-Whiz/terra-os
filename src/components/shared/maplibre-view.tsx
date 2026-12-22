"use client";

import * as React from "react";
import * as maplibregl from "maplibre-gl";
import "maplibre-gl/dist/maplibre-gl.css";

const BASEMAPS: Record<string, { tiles: string[]; attribution: string; maxzoom: number }> = {
  osm: {
    tiles: ["https://tile.openstreetmap.org/{z}/{x}/{y}.png"],
    attribution: "© OpenStreetMap contributors (ODbL)",
    maxzoom: 19,
  },
  opentopomap: {
    tiles: ["https://tile.opentopomap.org/{z}/{x}/{y}.png"],
    attribution: "© OpenStreetMap contributors, SRTM | rendering: © OpenTopoMap (CC-BY-SA)",
    maxzoom: 17,
  },
};

export default function MapLibreView({
  basemap,
  center,
  zoom,
  height = 420,
  attributionExtra,
}: {
  basemap: "osm" | "opentopomap";
  center: [number, number];
  zoom: number;
  height?: number;
  attributionExtra?: string;
}) {
  const ref = React.useRef<HTMLDivElement>(null);
  const mapRef = React.useRef<maplibregl.Map | null>(null);

  React.useEffect(() => {
    if (!ref.current || mapRef.current) return;
    const b = BASEMAPS[basemap];
    const attribution = attributionExtra ? `${b.attribution} | ${attributionExtra}` : b.attribution;
    const map = new maplibregl.Map({
      container: ref.current,
      style: {
        version: 8,
        glyphs: "https://demotiles.maplibre.org/font/{fontstack}/{range}.pbf",
        sources: {
          base: {
            type: "raster",
            tiles: b.tiles,
            tileSize: 256,
            maxzoom: b.maxzoom,
            attribution,
          },
        },
        layers: [{ id: "base", type: "raster", source: "base" }],
      },
      center,
      zoom,
      attributionControl: true,
    });
    map.addControl(new maplibregl.NavigationControl({ showCompass: true }), "top-right");
    map.addControl(new maplibregl.ScaleControl({ unit: "metric" }), "bottom-left");
    mapRef.current = map;
    return () => {
      map.remove();
      mapRef.current = null;
    };
  }, [basemap, center, zoom, attributionExtra]);

  return (
    <div
      ref={ref}
      style={{ height }}
      className="w-full rounded-xl overflow-hidden border border-border"
      role="application"
      aria-label="Peta interaktif MapLibre dengan data tile resmi beratribusi"
    />
  );
}
