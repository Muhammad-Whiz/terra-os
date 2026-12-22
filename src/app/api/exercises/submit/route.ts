import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { requireUser } from "@/lib/auth";
import { db, dbAvailable } from "@/lib/db";

const schema = z.object({
  exerciseId: z.string().min(1).max(80),
  content: z.string().min(1).max(20000),
});

export async function POST(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const parsed = schema.safeParse(await req.json());
    if (!parsed.success) return NextResponse.json({ error: "VALIDATION", message: "Jawaban tidak valid." }, { status: 400 });
    const sub = await db.exerciseSubmission.create({ data: { userId: user.id, ...parsed.data } });
    return NextResponse.json({ ok: true, submission: sub }, { status: 201 });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER", message: unauth ? "Silakan masuk terlebih dahulu." : "Gagal mengirim." }, { status: unauth ? 401 : 500 });
  }
}

export async function GET() {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const rows = await db.exerciseSubmission.findMany({ where: { userId: user.id }, orderBy: { createdAt: "desc" }, take: 100 });
    return NextResponse.json({ submissions: rows });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER" }, { status: unauth ? 401 : 500 });
  }
}
