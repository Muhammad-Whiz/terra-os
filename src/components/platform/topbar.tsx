"use client";

import * as React from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { Search, Moon, Sun, LogOut, Settings, User } from "lucide-react";
import { useTheme } from "next-themes";
import { Button } from "@/components/ui/button";
import {
  DropdownMenu, DropdownMenuContent, DropdownMenuItem,
  DropdownMenuLabel, DropdownMenuSeparator, DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { SearchDialog } from "./search-dialog";

type Me = { id: string; name: string; email: string; role: string } | null;

export function PlatformTopbar({ me }: { me: Me }) {
  const [searchOpen, setSearchOpen] = React.useState(false);
  const { theme, setTheme } = useTheme();
  const router = useRouter();

  React.useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key === "k") {
        e.preventDefault();
        setSearchOpen(true);
      }
    };
    window.addEventListener("keydown", handler);
    return () => window.removeEventListener("keydown", handler);
  }, []);

  async function logout() {
    await fetch("/api/auth/logout", { method: "POST" });
    router.push("/");
    router.refresh();
  }

  return (
    <>
      <header className="sticky top-0 z-40 h-16 border-b border-border bg-background/85 backdrop-blur supports-[backdrop-filter]:bg-background/70">
        <div className="h-full px-4 sm:px-6 flex items-center justify-between gap-3">
          <button
            onClick={() => setSearchOpen(true)}
            className="flex items-center gap-2.5 rounded-xl border border-border bg-card px-3.5 h-9 w-full max-w-md text-sm text-muted-foreground hover:border-moss/50 transition-colors"
          >
            <Search className="h-4 w-4" />
            <span className="flex-1 text-left">Cari di Terra OS...</span>
            <kbd className="hidden sm:inline-flex font-tech text-[10px] border border-border rounded px-1.5 py-0.5">Ctrl K</kbd>
          </button>
          <div className="flex items-center gap-1.5">
            <Button variant="ghost" size="icon" onClick={() => setTheme(theme === "dark" ? "light" : "dark")} aria-label="Ganti tema">
              {theme === "dark" ? <Sun className="h-4.5 w-4.5" /> : <Moon className="h-4.5 w-4.5" />}
            </Button>
            {me ? (
              <DropdownMenu>
                <DropdownMenuTrigger asChild>
                  <button className="flex items-center gap-2 rounded-xl border border-border bg-card pl-1 pr-3 py-1 hover:border-moss/50 transition-colors" aria-label="Menu profil">
                    <span className="h-7 w-7 rounded-lg bg-forest-core text-primary-foreground grid place-items-center text-xs font-semibold">
                      {me.name.slice(0, 2).toUpperCase()}
                    </span>
                    <span className="hidden sm:block text-sm max-w-[120px] truncate">{me.name}</span>
                  </button>
                </DropdownMenuTrigger>
                <DropdownMenuContent align="end" className="w-52">
                  <DropdownMenuLabel className="font-normal">
                    <div className="text-sm font-medium">{me.name}</div>
                    <div className="text-xs text-muted-foreground truncate">{me.email}</div>
                  </DropdownMenuLabel>
                  <DropdownMenuSeparator />
                  <DropdownMenuItem asChild><Link href="/pengaturan"><User className="mr-2 h-4 w-4" /> Profil</Link></DropdownMenuItem>
                  <DropdownMenuItem asChild><Link href="/pengaturan"><Settings className="mr-2 h-4 w-4" /> Pengaturan</Link></DropdownMenuItem>
                  {["EDITOR", "REVIEWER", "ADMIN"].includes(me.role) && (
                    <DropdownMenuItem asChild><Link href="/platform/admin">Panel konten</Link></DropdownMenuItem>
                  )}
                  <DropdownMenuSeparator />
                  <DropdownMenuItem onClick={logout}><LogOut className="mr-2 h-4 w-4" /> Keluar</DropdownMenuItem>
                </DropdownMenuContent>
              </DropdownMenu>
            ) : (
              <div className="flex items-center gap-2">
                <Button asChild variant="ghost" size="sm"><Link href="/masuk">Masuk</Link></Button>
                <Button asChild size="sm" className="bg-forest-core hover:bg-forest-deep text-primary-foreground"><Link href="/daftar">Daftar</Link></Button>
              </div>
            )}
          </div>
        </div>
      </header>
      <SearchDialog open={searchOpen} onOpenChange={setSearchOpen} />
    </>
  );
}
