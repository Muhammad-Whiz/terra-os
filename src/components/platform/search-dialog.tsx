"use client";

import * as React from "react";
import { useRouter } from "next/navigation";
import { Search, X } from "lucide-react";

type Result = { type: string; id: string; title: string; subtitle: string; href: string };

export function SearchDialog({ open, onOpenChange }: { open: boolean; onOpenChange: (v: boolean) => void }) {
  const [q, setQ] = React.useState("");
  const [results, setResults] = React.useState<Result[]>([]);
  const [loading, setLoading] = React.useState(false);
  const router = useRouter();

  React.useEffect(() => {
    if (!open) return;
    if (q.trim().length < 2) { setResults([]); return; }
    setLoading(true);
    const t = setTimeout(async () => {
      try {
        const res = await fetch(`/api/search?q=${encodeURIComponent(q)}`);
        const data = await res.json();
        setResults(data.results ?? []);
      } catch {
        setResults([]);
      } finally {
        setLoading(false);
      }
    }, 250);
    return () => clearTimeout(t);
  }, [q, open]);

  if (!open) return null;
  return (
    <div className="fixed inset-0 z-50 flex items-start justify-center pt-[10vh] px-4" role="dialog" aria-modal="true" aria-label="Pencarian">
      <div className="absolute inset-0 bg-terra-ink/40 backdrop-blur-sm" onClick={() => onOpenChange(false)} />
      <div className="relative w-full max-w-xl rounded-2xl border border-border bg-card shadow-xl overflow-hidden">
        <div className="flex items-center gap-2 border-b border-border px-4">
          <Search className="h-4 w-4 text-muted-foreground" />
          <input
            autoFocus
            value={q}
            onChange={(e) => setQ(e.target.value)}
            placeholder="Cari mata kuliah, pelajaran, lab, dataset, proyek..."
            className="flex-1 py-3.5 bg-transparent text-sm outline-none placeholder:text-muted-foreground"
            aria-label="Kata kunci pencarian"
          />
          <button onClick={() => onOpenChange(false)} aria-label="Tutup pencarian" className="text-muted-foreground hover:text-foreground">
            <X className="h-4 w-4" />
          </button>
        </div>
        <div className="max-h-[50vh] overflow-y-auto scrollbar-thin">
          {loading && <div className="px-4 py-6 text-sm text-muted-foreground">Mencari...</div>}
          {!loading && q.trim().length >= 2 && results.length === 0 && (
            <div className="px-4 py-6 text-sm text-muted-foreground">Tidak ada hasil untuk &quot;{q}&quot;. Coba kata kunci lain.</div>
          )}
          {!loading && q.trim().length < 2 && (
            <div className="px-4 py-6 text-sm text-muted-foreground">Ketik minimal 2 karakter. Contoh: &quot;buffer&quot;, &quot;proyeksi&quot;, &quot;DEMNAS&quot;.</div>
          )}
          {results.map((r) => (
            <button
              key={r.type + r.id}
              onClick={() => { onOpenChange(false); router.push(r.href); }}
              className="w-full text-left px-4 py-3 border-b border-border/60 last:border-0 hover:bg-accent transition-colors"
            >
              <div className="flex items-center justify-between gap-3">
                <span className="font-medium text-sm">{r.title}</span>
                <span className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground shrink-0">{r.type}</span>
              </div>
              <div className="text-xs text-muted-foreground mt-0.5 line-clamp-1">{r.subtitle}</div>
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
