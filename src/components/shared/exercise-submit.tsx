"use client";

import * as React from "react";
import { Textarea } from "@/components/ui/textarea";
import { Button } from "@/components/ui/button";
import { useToast } from "@/hooks/use-toast";
import { Send, Loader2 } from "lucide-react";

export function ExerciseSubmit({ exerciseId, label }: { exerciseId: string; label: string }) {
  const [content, setContent] = React.useState("");
  const [busy, setBusy] = React.useState(false);
  const [done, setDone] = React.useState(false);
  const { toast } = useToast();

  async function submit() {
    setBusy(true);
    try {
      const res = await fetch("/api/exercises/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ exerciseId, content }),
      });
      const data = await res.json();
      if (res.ok) {
        setDone(true);
        setContent("");
        toast({ title: "Jawaban terkirim", description: "Tersimpan di akun Anda untuk dilihat kembali." });
      } else {
        toast({ title: "Gagal mengirim", description: data.message ?? "Coba lagi." });
      }
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="rounded-xl border border-border bg-background p-4">
      <label className="text-sm font-medium">{label}</label>
      <Textarea
        value={content}
        onChange={(e) => setContent(e.target.value)}
        placeholder="Tulis ringkasan jawaban, temuan, atau tangkapan hasil praktikum Anda di sini..."
        className="mt-2 min-h-24"
        aria-label={label}
      />
      <div className="mt-2 flex items-center justify-between">
        <span className="font-tech text-[10px] text-muted-foreground">{done ? "Pengumpulan terakhir tercatat." : "Butuh akun; jawaban privat."}</span>
        <Button size="sm" onClick={submit} disabled={busy || !content.trim()} className="bg-forest-core hover:bg-forest-deep text-primary-foreground">
          {busy ? <Loader2 className="mr-1.5 h-3.5 w-3.5 animate-spin" /> : <Send className="mr-1.5 h-3.5 w-3.5" />}
          Kirim
        </Button>
      </div>
    </div>
  );
}
