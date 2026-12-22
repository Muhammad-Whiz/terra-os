"use client";

import Link from "next/link";
import { Badge } from "@/components/ui/badge";

export function DatasetFilters({ datasets }: { datasets: { id: string; title: string; provider: string; category: string; verification: string }[] }) {
  const cats = [...new Set(datasets.map((d) => d.category))];
  return (
    <div className="flex flex-wrap gap-2">
      <Badge asChild variant="outline" className="cursor-pointer">
        <Link href="/platform/data">Semua</Link>
      </Badge>
      {cats.map((c) => (
        <Badge key={c} asChild variant="outline" className="cursor-pointer font-tech text-[10px]">
          <Link href={`/platform/data?cat=${c}`}>{c}</Link>
        </Badge>
      ))}
    </div>
  );
}
