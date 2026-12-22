"use client";

import * as React from "react";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { Badge } from "@/components/ui/badge";
import { useToast } from "@/hooks/use-toast";
import { Loader2, Send, Sparkles, BookMarked } from "lucide-react";
import { MarkdownContent } from "@/components/platform/lesson-content";
import { cn } from "@/lib/utils";

type Mode = "tutor" | "gis_guide" | "data" | "research" | "mentor" | "companion";
type Msg = { role: "user" | "assistant"; content: string; sources?: { ref: string; title: string }[] };

const MODES: { value: Mode; label: string; desc: string }[] = [
  { value: "tutor", label: "Terra Tutor", desc: "Menjelaskan konsep geografi dan GIS secara bertahap" },
  { value: "gis_guide", label: "Terra GIS Guide", desc: "Membantu alur kerja QGIS, CRS, format, analisis" },
  { value: "data", label: "Terra Data Assistant", desc: "Membantu memahami dataset, lisensi, dan keterbatasan" },
  { value: "research", label: "Terra Research Assistant", desc: "Membantu pertanyaan riset dan metode" },
  { value: "mentor", label: "Terra Project Mentor", desc: "Memandu perencanaan proyek geospasial" },
  { value: "companion", label: "Terra Learning Companion", desc: "Merekomendasikan pelajaran berikutnya" },
];

export function AiChat() {
  const [mode, setMode] = React.useState<Mode>("tutor");
  const [messages, setMessages] = React.useState<Msg[]>([]);
  const [input, setInput] = React.useState("");
  const [busy, setBusy] = React.useState(false);
  const [sessionId, setSessionId] = React.useState<string | undefined>();
  const { toast } = useToast();
  const endRef = React.useRef<HTMLDivElement>(null);

  React.useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function send() {
    const message = input.trim();
    if (!message || busy) return;
    setInput("");
    setMessages((prev) => [...prev, { role: "user", content: message }]);
    setBusy(true);
    try {
      const res = await fetch("/api/ai/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mode, message, sessionId }),
      });
      const data = await res.json();
      if (res.ok && data.ok) {
        setMessages((prev) => [...prev, { role: "assistant", content: data.content, sources: data.sources }]);
        setSessionId(data.sessionId);
      } else {
        setMessages((prev) => [...prev, {
          role: "assistant",
          content: `Terra AI tidak dapat menjawab saat ini: ${data.message ?? "kesalahan tak diketahui"}. Fitur AI bersifat opsional; semua materi pembelajaran tetap tersedia tanpa AI.`,
        }]);
      }
    } catch {
      toast({ title: "Koneksi gagal", description: "Periksa koneksi Anda dan coba lagi." });
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="grid gap-4 lg:grid-cols-4">
      {/* Mode selector */}
      <div className="lg:col-span-1 space-y-2">
        <div className="font-tech text-[10px] uppercase tracking-wide text-muted-foreground mb-1">Mode asisten</div>
        {MODES.map((m) => (
          <button
            key={m.value}
            onClick={() => setMode(m.value)}
            className={cn(
              "w-full text-left rounded-xl border px-3.5 py-2.5 transition-colors",
              mode === m.value ? "border-forest-core bg-accent" : "border-border bg-card hover:border-moss/50"
            )}
          >
            <div className="text-sm font-medium">{m.label}</div>
            <div className="text-[11px] text-muted-foreground leading-snug">{m.desc}</div>
          </button>
        ))}
        <div className="rounded-xl border border-dashed border-border p-3 text-[11px] text-muted-foreground leading-relaxed">
          Terra AI menjawab berdasarkan materi terkurasi Terra OS dan selalu mencantumkan sumber. AI bersifat opsional:
          inti belajar tetap berfungsi tanpa AI. Batas 12 pesan per 5 menit.
        </div>
      </div>

      {/* Chat */}
      <div className="lg:col-span-3 rounded-3xl border border-border bg-card flex flex-col h-[620px]">
        <div className="flex-1 overflow-y-auto scrollbar-thin p-4 sm:p-6 space-y-4">
          {messages.length === 0 && (
            <div className="h-full grid place-items-center text-center px-6">
              <div>
                <Sparkles className="mx-auto h-8 w-8 text-field-ochre" />
                <h2 className="mt-3 font-display text-xl">Halo, saya {MODES.find((m) => m.value === mode)?.label}</h2>
                <p className="mt-2 text-sm text-muted-foreground max-w-md">
                  Tanyakan konsep yang membingungkan, minta petunjuk latihan bertahap, atau minta rekomendasi
                  pelajaran berikutnya. Saya menjawab dalam Bahasa Indonesia akademik dengan sumber materi terkurasi.
                </p>
                <div className="mt-4 flex flex-wrap justify-center gap-2">
                  {["Jelaskan perbedaan datum dan proyeksi", "Mengapa buffer harus di CRS meter?", "Petunjuk langkah 3 lab DEM"].map((s) => (
                    <button key={s} onClick={() => setInput(s)} className="rounded-lg border border-border bg-background px-3 py-1.5 text-xs hover:border-moss/60 transition-colors">
                      {s}
                    </button>
                  ))}
                </div>
              </div>
            </div>
          )}
          {messages.map((m, i) => (
            <div key={i} className={cn("flex", m.role === "user" ? "justify-end" : "justify-start")}>
              <div className={cn(
                "max-w-[85%] rounded-2xl px-4 py-3 text-sm leading-relaxed",
                m.role === "user" ? "bg-forest-core text-primary-foreground rounded-br-md" : "border border-border bg-background rounded-bl-md"
              )}>
                {m.role === "assistant" ? <MarkdownContent md={m.content} /> : m.content}
                {m.sources && m.sources.length > 0 && (
                  <div className="mt-3 border-t border-border pt-2.5">
                    <div className="font-tech text-[9px] uppercase tracking-wide text-muted-foreground mb-1.5 flex items-center gap-1"><BookMarked className="h-3 w-3" /> sumber materi</div>
                    <div className="flex flex-wrap gap-1.5">
                      {m.sources.map((s) => (
                        <Badge key={s.ref} variant="outline" className="font-tech text-[9px]">{s.title}</Badge>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          ))}
          {busy && (
            <div className="flex justify-start">
              <div className="rounded-2xl border border-border bg-background px-4 py-3">
                <Loader2 className="h-4 w-4 animate-spin text-muted-foreground" />
              </div>
            </div>
          )}
          <div ref={endRef} />
        </div>
        <div className="border-t border-border p-3 sm:p-4">
          <div className="flex gap-2 items-end">
            <Textarea
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); send(); } }}
              placeholder="Tulis pertanyaan Anda... (Enter untuk kirim, Shift+Enter baris baru)"
              className="min-h-11 max-h-40 resize-none"
              aria-label="Pesan untuk Terra AI"
            />
            <Button onClick={send} disabled={busy || !input.trim()} className="h-11 bg-forest-core hover:bg-forest-deep text-primary-foreground shrink-0" aria-label="Kirim pesan">
              {busy ? <Loader2 className="h-4 w-4 animate-spin" /> : <Send className="h-4 w-4" />}
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
