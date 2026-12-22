"use client";

import * as React from "react";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Button } from "@/components/ui/button";
import { useToast } from "@/hooks/use-toast";
import { Send, Loader2 } from "lucide-react";

export function ChallengeSubmit({ challengeId }: { challengeId: string }) {
  const [title, setTitle] = React.useState("");
  const [description, setDescription] = React.useState("");
  const [busy, setBusy] = React.useState(false);
  const { toast } = useToast();

  async function submit() {
    setBusy(true);
    try {
      const res = await fetch("/api/challenge/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ challengeId, title, description }),
      });
      const data = await res.json();
      if (res.ok) {
        toast({ title: "Karya terkirim", description: "Tercatat di akun Anda. Karya menonjol akan ditampilkan komunitas." });
        setTitle(""); setDescription("");
      } else {
        toast({ title: "Gagal", description: data.message ?? "Coba lagi" });
      }
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="rounded-xl border border-border bg-background p-3.5 space-y-2">
      <Input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Judul karya Anda" aria-label="Judul karya" />
      <Textarea value={description} onChange={(e) => setDescription(e.target.value)} placeholder="Ringkasan metode, temuan, dan keterbatasan..." className="min-h-20" aria-label="Deskripsi karya" />
      <Button size="sm" onClick={submit} disabled={busy || !title.trim() || description.length < 10} className="w-full bg-forest-core hover:bg-forest-deep text-primary-foreground">
        {busy ? <Loader2 className="mr-1.5 h-3.5 w-3.5 animate-spin" /> : <Send className="mr-1.5 h-3.5 w-3.5" />} Kirim karya
      </Button>
    </div>
  );
}
