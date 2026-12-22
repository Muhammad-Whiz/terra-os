import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { requireUser } from "@/lib/auth";
import { db, dbAvailable } from "@/lib/db";

const createSchema = z.object({
  title: z.string().min(3).max(120),
  description: z.string().min(10).max(4000),
  itemKind: z.enum(["project", "map", "analysis", "webgis", "research"]).default("project"),
  skills: z.array(z.string().max(50)).max(12).optional(),
  tools: z.array(z.string().max(50)).max(12).optional(),
  links: z.array(z.string().url().max(300)).max(8).optional(),
  methodology: z.string().max(3000).optional(),
  results: z.string().max(3000).optional(),
  limitations: z.string().max(2000).optional(),
  visibility: z.enum(["PRIVATE", "UNLISTED", "PUBLIC"]).default("PRIVATE"),
});

export async function GET(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const url = new URL(req.url);
    const slug = url.searchParams.get("slug");
    const mine = url.searchParams.get("mine");
    if (slug) {
      const item = await db.portfolioItem.findFirst({
        where: { id: slug, visibility: { in: ["PUBLIC", "UNLISTED"] } },
        include: { user: { select: { name: true, profile: { select: { university: true, program: true } } } } },
      });
      if (!item) return NextResponse.json({ error: "NOT_FOUND", message: "Portofolio tidak ditemukan atau privat." }, { status: 404 });
      return NextResponse.json({ item });
    }
    if (mine) {
      const user = await requireUser();
      const items = await db.portfolioItem.findMany({ where: { userId: user.id }, orderBy: { updatedAt: "desc" } });
      return NextResponse.json({ items });
    }
    const items = await db.portfolioItem.findMany({
      where: { visibility: "PUBLIC" },
      orderBy: { updatedAt: "desc" },
      take: 24,
      include: { user: { select: { name: true } } },
    });
    return NextResponse.json({ items });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER" }, { status: unauth ? 401 : 500 });
  }
}

export async function POST(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const parsed = createSchema.safeParse(await req.json());
    if (!parsed.success) return NextResponse.json({ error: "VALIDATION", message: "Data portofolio tidak valid." }, { status: 400 });
    const item = await db.portfolioItem.create({
      data: { userId: user.id, ...parsed.data, skills: JSON.stringify(parsed.data.skills ?? []), tools: JSON.stringify(parsed.data.tools ?? []), links: JSON.stringify(parsed.data.links ?? []) },
    });
    return NextResponse.json({ ok: true, item }, { status: 201 });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER", message: unauth ? "Silakan masuk terlebih dahulu." : "Gagal menyimpan portofolio." }, { status: unauth ? 401 : 500 });
  }
}

export async function DELETE(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const id = new URL(req.url).searchParams.get("id");
    if (!id) return NextResponse.json({ error: "VALIDATION" }, { status: 400 });
    await db.portfolioItem.deleteMany({ where: { id, userId: user.id } });
    return NextResponse.json({ ok: true });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER" }, { status: unauth ? 401 : 500 });
  }
}
