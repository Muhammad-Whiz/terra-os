"use client";

import * as React from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Label } from "@/components/ui/label";
import { useToast } from "@/hooks/use-toast";
import { Loader2, Save } from "lucide-react";

type Profile = { displayName: string; province: string; university: string; program: string; semester: string; bio: string };

export function SettingsForm({ base, profile }: { base: { name: string; email: string }; profile: Profile }) {
  const [p, setP] = React.useState<Profile>(profile);
  const [busy, setBusy] = React.useState(false);
  const { toast } = useToast();

  function set<K extends keyof Profile>(k: K, v: string) {
    setP((prev) => ({ ...prev, [k]: v }));
  }

  async function save() {
    setBusy(true);
    try {
      const res = await fetch("/api/profile", {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          displayName: p.displayName || undefined,
          province: p.province || undefined,
          university: p.university || undefined,
          program: p.program || undefined,
          semester: p.semester || undefined,
          bio: p.bio || undefined,
        }),
      });
      const data = await res.json();
      if (res.ok) toast({ title: "Profil tersimpan" });
      else toast({ title: "Gagal", description: data.message ?? "Coba lagi" });
    } finally {
      setBusy(false);
    }
  }

  return (
    <Card>
      <CardHeader><CardTitle className="text-lg">Profil</CardTitle></CardHeader>
      <CardContent className="space-y-4">
        <div className="grid gap-4 sm:grid-cols-2">
          <div className="space-y-1.5">
            <Label htmlFor="displayName">Nama tampilan</Label>
            <Input id="displayName" value={p.displayName} onChange={(e) => set("displayName", e.target.value)} />
          </div>
          <div className="space-y-1.5">
            <Label htmlFor="email">Email (tidak dapat diubah)</Label>
            <Input id="email" value={base.email} disabled />
          </div>
          <div className="space-y-1.5">
            <Label htmlFor="province">Provinsi (opsional)</Label>
            <Input id="province" value={p.province} onChange={(e) => set("province", e.target.value)} placeholder="mis. Sulawesi Tengah" />
          </div>
          <div className="space-y-1.5">
            <Label htmlFor="university">Universitas (opsional)</Label>
            <Input id="university" value={p.university} onChange={(e) => set("university", e.target.value)} placeholder="mis. Universitas Negeri Padang" />
          </div>
          <div className="space-y-1.5">
            <Label htmlFor="program">Program studi (opsional)</Label>
            <Input id="program" value={p.program} onChange={(e) => set("program", e.target.value)} placeholder="mis. Pendidikan Geografi" />
          </div>
          <div className="space-y-1.5">
            <Label htmlFor="semester">Tingkat (opsional)</Label>
            <Input id="semester" value={p.semester} onChange={(e) => set("semester", e.target.value)} placeholder="mis. S1 semester 4" />
          </div>
        </div>
        <div className="space-y-1.5">
          <Label htmlFor="bio">Tentang Anda (opsional)</Label>
          <Textarea id="bio" value={p.bio} onChange={(e) => set("bio", e.target.value)} className="min-h-20" placeholder="Minat belajar geospasial Anda..." />
        </div>
        <Button onClick={save} disabled={busy} className="bg-forest-core hover:bg-forest-deep text-primary-foreground">
          {busy ? <Loader2 className="mr-2 h-4 w-4 animate-spin" /> : <Save className="mr-2 h-4 w-4" />} Simpan profil
        </Button>
        <p className="font-tech text-[10px] text-muted-foreground">Data opsional: isi seperlunya. Terra OS tidak menuntut verifikasi status mahasiswa.</p>
      </CardContent>
    </Card>
  );
}
