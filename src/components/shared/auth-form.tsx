"use client";

import * as React from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Alert, AlertDescription } from "@/components/ui/alert";
import { Loader2 } from "lucide-react";

export function AuthForm({ mode }: { mode: "login" | "register" }) {
  const [name, setName] = React.useState("");
  const [email, setEmail] = React.useState("");
  const [password, setPassword] = React.useState("");
  const [error, setError] = React.useState<string | null>(null);
  const [loading, setLoading] = React.useState(false);
  const router = useRouter();

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setError(null);
    setLoading(true);
    try {
      const res = await fetch(`/api/auth/${mode}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(mode === "login" ? { email, password } : { name, email, password }),
      });
      const data = await res.json();
      if (!res.ok) {
        setError(data.message ?? "Terjadi kesalahan. Coba lagi.");
        return;
      }
      router.push("/platform/dashboard");
      router.refresh();
    } catch {
      setError("Tidak dapat terhubung ke server. Periksa koneksi Anda.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="rounded-3xl border border-border bg-card p-6 sm:p-8 shadow-sm">
      <div className="text-center mb-6">
        <div className="font-display text-2xl">{mode === "login" ? "Masuk ke Terra OS" : "Buat akun Terra OS"}</div>
        <p className="mt-2 text-sm text-muted-foreground">
          {mode === "login"
            ? "Lanjutkan perjalanan belajar geospasial Anda."
            : "Registrasi gratis. Jalur inti pembelajaran gratis untuk semua."}
        </p>
      </div>
      <form onSubmit={submit} className="space-y-4">
        {mode === "register" && (
          <div className="space-y-1.5">
            <Label htmlFor="name">Nama lengkap</Label>
            <Input id="name" value={name} onChange={(e) => setName(e.target.value)} required minLength={2} placeholder="Nama Anda" autoComplete="name" />
          </div>
        )}
        <div className="space-y-1.5">
          <Label htmlFor="email">Email</Label>
          <Input id="email" type="email" value={email} onChange={(e) => setEmail(e.target.value)} required placeholder="nama@email.com" autoComplete="email" />
        </div>
        <div className="space-y-1.5">
          <Label htmlFor="password">Kata sandi</Label>
          <Input id="password" type="password" value={password} onChange={(e) => setPassword(e.target.value)} required minLength={8} placeholder="Minimal 8 karakter" autoComplete={mode === "login" ? "current-password" : "new-password"} />
          {mode === "register" && (
            <p className="text-xs text-muted-foreground">Gunakan minimal 8 karakter; campuran huruf dan angka lebih aman.</p>
          )}
        </div>
        {error && (
          <Alert variant="destructive">
            <AlertDescription>{error}</AlertDescription>
          </Alert>
        )}
        <Button type="submit" disabled={loading} className="w-full h-11 bg-forest-core hover:bg-forest-deep text-primary-foreground">
          {loading && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
          {mode === "login" ? "Masuk" : "Daftar dan Mulai Belajar"}
        </Button>
      </form>
      <div className="mt-5 text-center text-sm text-muted-foreground">
        {mode === "login" ? (
          <>Belum punya akun? <Link href="/daftar" className="text-forest-core hover:underline font-medium">Daftar di sini</Link></>
        ) : (
          <>Sudah punya akun? <Link href="/masuk" className="text-forest-core hover:underline font-medium">Masuk di sini</Link></>
        )}
      </div>
      <p className="mt-4 text-center font-tech text-[10px] text-muted-foreground">
        Terra OS meminta data minimal: nama, email, kata sandi. Profil terperinci bersifat opsional.
      </p>
    </div>
  );
}
