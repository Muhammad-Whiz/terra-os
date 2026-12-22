"use client";

import * as React from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { useToast } from "@/hooks/use-toast";
import { Plus, Loader2, Trash2, Eye, Lock } from "lucide-react";

type Item = { id: string; title: string; description: string; itemKind: string; visibility: string };

const KINDS = [
  { value: "project", label: "Proyek" },
  { value: "map", label: "Peta" },
  { value: "analysis", label: "Analisis" },
  { value: "webgis", label: "WebGIS" },
  { value: "research", label: "Riset" },
];

export function PortfolioManager({ items }: { items: Item[] }) {
  const [list, setList] = React.useState(items);
  const [title, setTitle] = React.useState("");
  const [description, setDescription] = React.useState("");
  const [kind, setKind] = React.useState("project");
  const [visibility, setVisibility] = React.useState("PRIVATE");
  const [busy, setBusy] = React.useState(false);
  const { toast } = useToast();

  async function create() {
    setBusy(true);
    try {
      const res = await fetch("/api/portfolio", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title, description, itemKind: kind, visibility }),
      });
      const data = await res.json();
      if (res.ok) {
        setList((prev) => [{ id: data.item.id, title, description, itemKind: kind, visibility }, ...prev]);
        setTitle(""); setDescription("");
        toast({ title: "Portofolio ditambahkan" });
      } else {
        toast({ title: "Gagal", description: data.message ?? "Coba lagi" });
      }
    } finally {
      setBusy(false);
    }
  }

  async function remove(id: string) {
    const res = await fetch(`/api/portfolio?id=${id}`, { method: "DELETE" });
    if (res.ok) setList((prev) => prev.filter((x) => x.id !== id));
  }

  return (
    <div className="grid gap-4 lg:grid-cols-3">
      <Card className="lg:col-span-1 h-fit">
        <CardHeader><CardTitle className="text-base flex items-center gap-2"><Plus className="h-4 w-4 text-forest-core" /> Tambah bukti kerja</CardTitle></CardHeader>
        <CardContent className="space-y-3">
          <Input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Judul (mis. Peta Kepadatan Padang)" aria-label="Judul" />
          <Textarea value={description} onChange={(e) => setDescription(e.target.value)} placeholder="Deskripsi: konteks, metode, hasil, keterbatasan..." className="min-h-24" aria-label="Deskripsi" />
          <div className="grid grid-cols-2 gap-2">
            <Select value={kind} onValueChange={setKind}>
              <SelectTrigger aria-label="Jenis"><SelectValue /></SelectTrigger>
              <SelectContent>{KINDS.map((k) => <SelectItem key={k.value} value={k.value}>{k.label}</SelectItem>)}</SelectContent>
            </Select>
            <Select value={visibility} onValueChange={setVisibility}>
              <SelectTrigger aria-label="Visibilitas"><SelectValue /></SelectTrigger>
              <SelectContent>
                <SelectItem value="PRIVATE">Privat</SelectItem>
                <SelectItem value="UNLISTED">Tidak terdaftar</SelectItem>
                <SelectItem value="PUBLIC">Publik</SelectItem>
              </SelectContent>
            </Select>
          </div>
          <Button onClick={create} disabled={busy || !title.trim() || description.length < 10} className="w-full bg-forest-core hover:bg-forest-deep text-primary-foreground">
            {busy && <Loader2 className="mr-2 h-4 w-4 animate-spin" />} Simpan
          </Button>
          <p className="font-tech text-[10px] text-muted-foreground">Terra OS tidak menerbitkan sertifikasi fiktif; portofolio hanya merekam bukti kerja Anda.</p>
        </CardContent>
      </Card>

      <div className="lg:col-span-2 space-y-2.5">
        {list.length === 0 && (
          <Card className="border-dashed"><CardContent className="pt-6 text-center text-sm text-muted-foreground">Belum ada item. Kumpulkan satu proyek atau buat entri manual di sebelah kiri.</CardContent></Card>
        )}
        {list.map((it) => (
          <Card key={it.id}>
            <CardHeader className="pb-2">
              <div className="flex items-start justify-between gap-3">
                <div>
                  <CardTitle className="text-sm">{it.title}</CardTitle>
                  <CardDescription className="line-clamp-2 text-xs mt-1">{it.description}</CardDescription>
                </div>
                <Button variant="ghost" size="icon" onClick={() => remove(it.id)} aria-label="Hapus"><Trash2 className="h-4 w-4 text-muted-foreground" /></Button>
              </div>
            </CardHeader>
            <CardContent className="flex gap-1.5">
              <Badge variant="outline" className="font-tech text-[10px]">{KINDS.find((k) => k.value === it.itemKind)?.label ?? it.itemKind}</Badge>
              <Badge variant="outline" className="font-tech text-[10px]">
                {it.visibility === "PRIVATE" ? <><Lock className="mr-1 h-3 w-3" /> privat</> : <><Eye className="mr-1 h-3 w-3" /> {it.visibility === "PUBLIC" ? "publik" : "tidak terdaftar"}</>}
              </Badge>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
