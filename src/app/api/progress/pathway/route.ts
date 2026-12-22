import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { requireUser } from "@/lib/auth";
import { db, dbAvailable } from "@/lib/db";

const schema = z.object({
  pathwayId: z.string().min(1).max(80),
  status: z.enum(["ACTIVE", "COMPLETED", "PAUSED"]).optional(),
});

export async function POST(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const parsed = schema.safeParse(await req.json());
    if (!parsed.success) return NextResponse.json({ error: "VALIDATION", message: "Payload tidak valid." }, { status: 400 });
    const { pathwayId, status } = parsed.data;
    const row = await db.pathwayProgress.upsert({
      where: { userId_pathwayId: { userId: user.id, pathwayId } },
      update: { status: status ?? "ACTIVE", completedAt: status === "COMPLETED" ? new Date() : null },
      create: { userId: user.id, pathwayId, status: status ?? "ACTIVE" },
    });
    return NextResponse.json({ ok: true, pathway: row });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER", message: unauth ? "Silakan masuk terlebih dahulu." : "Gagal menyimpan." }, { status: unauth ? 401 : 500 });
  }
}

export async function GET() {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const rows = await db.pathwayProgress.findMany({ where: { userId: user.id } });
    return NextResponse.json({ pathways: rows });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER" }, { status: unauth ? 401 : 500 });
  }
}
