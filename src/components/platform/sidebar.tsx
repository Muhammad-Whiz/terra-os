"use client";

import * as React from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  LayoutDashboard, Compass, GraduationCap, FlaskConical, Database, FolderGit2,
  Award, Briefcase, Trophy, Users, Sparkles, Menu, Globe2, NotebookPen, PenLine,
} from "lucide-react";
import { cn } from "@/lib/utils";
import { Sheet, SheetContent, SheetTitle, SheetTrigger } from "@/components/ui/sheet";
import { Button } from "@/components/ui/button";

type NavItem = { href: string; label: string; icon: React.ComponentType<{ className?: string }> };
type NavGroup = { title: string; items: NavItem[] };

const NAV: NavGroup[] = [
  {
    title: "BELAJAR",
    items: [
      { href: "/platform/dashboard", label: "Dashboard", icon: LayoutDashboard },
      { href: "/platform/program", label: "Jalur Belajar", icon: Compass },
      { href: "/platform/akademi", label: "Akademi (Mata Kuliah)", icon: GraduationCap },
      { href: "/platform/catatan", label: "Catatan Akademik", icon: NotebookPen },
    ],
  },
  {
    title: "PRAKTIK",
    items: [
      { href: "/platform/lab", label: "Praktikum GIS (Skill Labs)", icon: FlaskConical },
      { href: "/platform/proyek", label: "Proyek", icon: FolderGit2 },
      { href: "/platform/data", label: "Data Explorer", icon: Database },
      { href: "/atlas", label: "Atlas Bumi", icon: Globe2 },
    ],
  },
  {
    title: "PENGEMBANGAN",
    items: [
      { href: "/platform/kompetensi", label: "Kompetensi", icon: Award },
      { href: "/platform/portofolio", label: "Portofolio", icon: Briefcase },
      { href: "/platform/peluang", label: "Peluang", icon: PenLine },
    ],
  },
  {
    title: "KOMUNITAS",
    items: [
      { href: "/platform/tantangan", label: "Terra Challenge", icon: Trophy },
      { href: "/platform/komunitas", label: "Komunitas", icon: Users },
    ],
  },
];

function NavList({ onNavigate }: { onNavigate?: () => void }) {
  const pathname = usePathname();
  return (
    <nav className="flex-1 overflow-y-auto scrollbar-thin px-3 py-4 space-y-5">
      {NAV.map((group) => (
        <div key={group.title}>
          <div className="px-3 mb-1.5 font-tech text-[10px] uppercase tracking-[0.18em] text-muted-foreground/80">
            {group.title}
          </div>
          <ul className="space-y-0.5">
            {group.items.map((item) => {
              const active = pathname === item.href || pathname.startsWith(item.href + "/");
              return (
                <li key={item.href}>
                  <Link
                    href={item.href}
                    onClick={onNavigate}
                    className={cn(
                      "flex items-center gap-2.5 rounded-lg px-3 py-2 text-sm transition-colors",
                      active
                        ? "bg-primary text-primary-foreground font-medium"
                        : "text-muted-foreground hover:text-foreground hover:bg-accent"
                    )}
                  >
                    <item.icon className="h-4 w-4 shrink-0" />
                    <span className="truncate">{item.label}</span>
                  </Link>
                </li>
              );
            })}
          </ul>
        </div>
      ))}
      <div className="px-3 pt-2 pb-6">
        <div className="rounded-xl border border-dashed border-border p-3 text-xs text-muted-foreground leading-relaxed">
          <Sparkles className="h-3.5 w-3.5 mb-1.5 text-field-ochre" />
          Terra AI membantu menjelaskan konsep, memandu alur QGIS, dan merekomendasikan pelajaran berikutnya.
          <Link href="/platform/ai" onClick={onNavigate} className="mt-2 block font-medium text-forest-core hover:underline">
            Buka Terra AI
          </Link>
        </div>
      </div>
    </nav>
  );
}

export function PlatformSidebar() {
  const [open, setOpen] = React.useState(false);
  return (
    <>
      <aside className="hidden lg:flex lg:flex-col w-64 shrink-0 border-r border-border bg-sidebar text-sidebar-foreground sticky top-0 h-screen">
        <Link href="/" className="flex items-center gap-2.5 px-5 h-16 border-b border-sidebar-border">
          <svg width="26" height="26" viewBox="0 0 32 32" fill="none" aria-hidden="true">
            <circle cx="16" cy="16" r="15" stroke="#28483B" strokeWidth="1.4" />
            <ellipse cx="16" cy="16" rx="15" ry="6" stroke="#68816B" strokeWidth="1" opacity="0.7" />
            <circle cx="16" cy="16" r="2.6" fill="#C39253" />
          </svg>
          <div className="leading-tight">
            <div className="font-display text-base">Terra OS</div>
            <div className="font-tech text-[9px] uppercase tracking-widest text-muted-foreground">platform</div>
          </div>
        </Link>
        <NavList />
      </aside>

      <Sheet open={open} onOpenChange={setOpen}>
        <SheetTrigger asChild>
          <Button variant="outline" size="icon" className="lg:hidden fixed bottom-4 right-4 z-50 h-12 w-12 rounded-full shadow-lg bg-card">
            <Menu className="h-5 w-5" />
            <span className="sr-only">Buka navigasi</span>
          </Button>
        </SheetTrigger>
        <SheetContent side="left" className="w-72 p-0 bg-sidebar">
          <SheetTitle className="px-5 h-14 flex items-center border-b border-sidebar-border">
            <span className="font-display">Terra OS</span>
          </SheetTitle>
          <div className="flex flex-col h-[calc(100%-3.5rem)]">
            <NavList onNavigate={() => setOpen(false)} />
          </div>
        </SheetContent>
      </Sheet>
    </>
  );
}
