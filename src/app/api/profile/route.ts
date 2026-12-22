import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { requireUser } from "@/lib/auth";
import { db, dbAvailable } from "@/lib/db";

const schema = z.object({
  displayName: z.string().max(80).optional(),
  province: z.string().max(60).optional(),
  university: z.string().max(120).optional(),
  program: z.string().max(120).optional(),
  semester: z.string().max(40).optional(),
  bio: z.string().max(600).optional(),
  interests: z.array(z.string().max(40)).max(12).optional(),
  skills: z.array(z.string().max(40)).max(16).optional(),
  publicSlug: z.string().regex(/^[a-z0-9-]{3,40}$/).optional(),
});

export async function PATCH(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const parsed = schema.safeParse(await req.json());
    if (!parsed.success) {
      return NextResponse.json({ error: "VALIDATION", message: "Data profil tidak valid." }, { status: 400 });
    }
    const { interests, skills, ...rest } = parsed.data;
    const profile = await db.profile.upsert({
      where: { userId: user.id },
      update: { ...rest, ...(interests ? { interests: JSON.stringify(interests) } : {}), ...(skills ? { skills: JSON.stringify(skills) } : {}) },
      create: { userId: user.id, ...rest, interests: JSON.stringify(interests ?? []), skills: JSON.stringify(skills ?? []) },
    });
    return NextResponse.json({ ok: true, profile });
  } catch (e) {
    const msg = e instanceof Error && e.message === "UNAUTHENTICATED" ? "Silakan masuk terlebih dahulu." : "Gagal memperbarui profil.";
    const code = e instanceof Error && e.message === "UNAUTHENTICATED" ? 401 : 500;
    return NextResponse.json({ error: code === 401 ? "AUTH" : "SERVER", message: msg }, { status: code });
  }
}
