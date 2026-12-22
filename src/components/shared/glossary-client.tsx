"use client";

import * as React from "react";
import { Input } from "@/components/ui/input";
import { Search } from "lucide-react";

type Term = { term: string; definition: string; category?: string };

export function GlossaryClient({ terms }: { terms: Term[] }) {
  const [q, setQ] = React.useState("");
  const filtered = q.trim().length < 1
    ? terms
    : terms.filter((t) => (t.term + " " + t.definition).toLowerCase().includes(q.toLowerCase()));

  return (
    <div>
      <div className="relative">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
        <Input
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder="Cari istilah: buffer, proyeksi, karst, NDVI..."
          className="pl-9"
          aria-label="Cari istilah glosarium"
        />
      </div>
      <div className="mt-4 grid gap-3 md:grid-cols-2 max-h-[64vh] overflow-y-auto scrollbar-thin pr-1">
        {filtered.length === 0 && <p className="text-sm text-muted-foreground md:col-span-2">Tidak ada istilah cocok untuk &quot;{q}&quot;.</p>}
        {filtered.map((t) => (
          <div key={t.term} className="rounded-xl border border-border bg-card p-4">
            <div className="text-sm font-semibold">{t.term}</div>
            <p className="mt-1 text-sm text-muted-foreground leading-relaxed">{t.definition}</p>
            {t.category && <span className="mt-2 inline-block font-tech text-[9px] uppercase tracking-wide text-muted-foreground">{t.category}</span>}
          </div>
        ))}
      </div>
    </div>
  );
}
