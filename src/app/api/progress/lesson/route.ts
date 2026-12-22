import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { requireUser } from "@/lib/auth";
import { db, dbAvailable } from "@/lib/db";

const schema = z.object({
  lessonId: z.string().min(1).max(80),
  pathwayId: z.string().max(80).optional(),
  subjectCode: z.string().max(10).optional(),
  sectionId: z.string().max(80).optional(),
  complete: z.boolean().optional(),
});

export async function POST(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const parsed = schema.safeParse(await req.json());
    if (!parsed.success) return NextResponse.json({ error: "VALIDATION", message: "Payload tidak valid." }, { status: 400 });
    const { lessonId, pathwayId, subjectCode, sectionId, complete } = parsed.data;

    const existing = await db.lessonProgress.findUnique({ where: { userId_lessonId: { userId: user.id, lessonId } } });
    const sectionsDone: string[] = existing ? JSON.parse(existing.sectionsDone) : [];
    if (sectionId && !sectionsDone.includes(sectionId)) sectionsDone.push(sectionId);

    const status = complete || (existing?.status === "COMPLETED") ? "COMPLETED" : "LEARNING";
    const progress = await db.lessonProgress.upsert({
      where: { userId_lessonId: { userId: user.id, lessonId } },
      update: {
        sectionsDone: JSON.stringify(sectionsDone),
        lastSection: sectionId ?? existing?.lastSection,
        status,
        completedAt: status === "COMPLETED" ? (existing?.completedAt ?? new Date()) : null,
        pathwayId: pathwayId ?? existing?.pathwayId,
        subjectCode: subjectCode ?? existing?.subjectCode,
        updatedAt: new Date(),
      },
      create: {
        userId: user.id,
        lessonId,
        pathwayId,
        subjectCode,
        sectionsDone: JSON.stringify(sectionsDone),
        lastSection: sectionId,
        status,
        completedAt: status === "COMPLETED" ? new Date() : null,
      },
    });
    return NextResponse.json({ ok: true, progress });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER", message: unauth ? "Silakan masuk terlebih dahulu." : "Gagal menyimpan progres." }, { status: unauth ? 401 : 500 });
  }
}

export async function GET() {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const rows = await db.lessonProgress.findMany({ where: { userId: user.id }, orderBy: { updatedAt: "desc" } });
    return NextResponse.json({ progress: rows });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER" }, { status: unauth ? 401 : 500 });
  }
}
