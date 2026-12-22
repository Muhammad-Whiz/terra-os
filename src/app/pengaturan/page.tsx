import { redirect } from "next/navigation";
import { getSession } from "@/lib/auth";
import { db } from "@/lib/db";
import { SettingsForm } from "@/components/shared/settings-form";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Pengaturan" };
export const dynamic = "force-dynamic";

export default async function SettingsPage() {
  const session = await getSession();
  if (!session) redirect("/masuk");
  let profile = null;
  try {
    const row = await db.profile.findUnique({ where: { userId: session.uid } });
    profile = row ? {
      displayName: row.displayName ?? "", province: row.province ?? "", university: row.university ?? "",
      program: row.program ?? "", semester: row.semester ?? "", bio: row.bio ?? "",
    } : null;
  } catch { /* db unavailable */ }

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">akun</div>
        <h1 className="mt-1.5 font-display text-3xl">Pengaturan Akun</h1>
      </div>
      <SettingsForm
        base={{ name: session.name, email: session.email }}
        profile={profile ?? { displayName: session.name, province: "", university: "", program: "", semester: "", bio: "" }}
      />
    </div>
  );
}
