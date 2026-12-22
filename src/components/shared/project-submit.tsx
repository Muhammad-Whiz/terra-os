"use client";

import * as React from "react";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Button } from "@/components/ui/button";
import { useToast } from "@/hooks/use-toast";
import { Send, Loader2, Plus, X } from "lucide-react";

export function ProjectSubmit({ projectId }: { projectId: string }) {
  const [title, setTitle] = React.useState("");
  const [notes, setNotes] = React.useState("");
  const [links, setLinks] = React.useState<string[]>([""]);
  const [busy, setBusy] = React.useState(false);
  const { toast } = useToast();

  async function submit() {
    setBusy(true);
    try {
      const res = await fetch("/api/projects/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ projectId, title, notes, links: links.filter(Boolean) }),
      });
      const data = await res.json();
      if (res.ok) {
        toast({ title: "Proyek terkirim", description: "Pengumpulan tercatat dan dapat dilihat di akun Anda." });
        setTitle(""); setNotes(""); setLinks([""]);
      } else {
        toast({ title: "Gagal mengirim", description: data.message ?? "Coba lagi." });
      }
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="space-y-3">
      <Input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Judul proyek Anda (mis. Ekspansi Perkotaan Palu 2015-2024)" aria-label="Judul proyek" />
      <Textarea value={notes} onChange={(e) => setNotes(e.target.value)} placeholder="Ringkasan metode, temuan, dan keterbatasan sesuai rubrik..." className="min-h-28" aria-label="Ringkasan proyek" />
      <div className="space-y-2">
        {links.map((l, i) => (
          <div key={i} className="flex gap-2">
            <Input
              value={l}
              onChange={(e) => setLinks((prev) => prev.map((x, j) => (j === i ? e.target.value : x)))}
              placeholder={i === 0 ? "Link peta final (Drive/Imgur/layanan Anda)..." : "Link tambahan (opsional)"}
              aria-label={`Link ${i + 1}`}
            />
            {links.length > 1 && (
              <Button variant="ghost" size="icon" onClick={() => setLinks((prev) => prev.filter((_, j) => j !== i))} aria-label="Hapus link">
                <X className="h-4 w-4" />
              </Button>
            )}
          </div>
        ))}
        {links.length < 4 && (
          <Button variant="outline" size="sm" onClick={() => setLinks((prev) => [...prev, ""])} className="bg-card">
            <Plus className="mr-1.5 h-3.5 w-3.5" /> Tambah link
          </Button>
        )}
      </div>
      <Button onClick={submit} disabled={busy || !title.trim()} className="w-full bg-forest-core hover:bg-forest-deep text-primary-foreground">
        {busy ? <Loader2 className="mr-2 h-4 w-4 animate-spin" /> : <Send className="mr-2 h-4 w-4" />}
        Kirim pengumpulan proyek
      </Button>
    </div>
  );
}
