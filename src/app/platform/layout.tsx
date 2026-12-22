import { redirect } from "next/navigation";
import { getSession } from "@/lib/auth";
import { PlatformSidebar } from "@/components/platform/sidebar";
import { PlatformTopbar } from "@/components/platform/topbar";

export default async function PlatformLayout({ children }: { children: React.ReactNode }) {
  const session = await getSession();
  return (
    <div className="flex min-h-screen">
      <PlatformSidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <PlatformTopbar me={session ? { id: session.uid, name: session.name, email: session.email, role: session.role } : null} />
        <main className="flex-1 px-4 sm:px-6 lg:px-8 py-6 lg:py-8 pb-24 lg:pb-8">{children}</main>
        <footer className="mt-auto border-t border-border/80 bg-paper-white dark:bg-card px-4 sm:px-6 lg:px-8 py-4 font-tech text-[11px] text-muted-foreground flex flex-wrap items-center justify-between gap-2">
          <span>Terra OS: platform belajar geospasial Indonesia</span>
          <span>Konten terkurasi, data riil, verifikasi terbuka</span>
        </footer>
      </div>
    </div>
  );
}
