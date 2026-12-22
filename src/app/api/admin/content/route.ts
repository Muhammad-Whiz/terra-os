import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { requireRole, AuthError } from "@/lib/auth";
import { db, dbAvailable } from "@/lib/db";

const createSchema = z.object({
  type: z.enum(["lesson", "lab", "dataset", "project", "opportunity", "challenge", "glossary_term"]),
  slug: z.string().regex(/^[a-z0-9-]{3,60}$/),
  title: z.string().min(3).max(140),
  body: z.record(z.string(), z.unknown()).default({}),
  sources: z.array(z.string().max(200)).default([]),
  verification: z.enum(["TERRA_ORIGINAL", "VERIFIED_FETCHED", "VERIFIED_SEARCH", "PATTERN"]).default("TERRA_ORIGINAL"),
});

const patchSchema = z.object({
  id: z.string(),
  status: z.enum(["DRAFT", "REVIEW", "APPROVED", "PUBLISHED", "ARCHIVED"]).optional(),
  title: z.string().min(3).max(140).optional(),
  body: z.record(z.string(), z.unknown()).optional(),
});

export async function GET(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    await requireRole(["EDITOR", "REVIEWER", "ADMIN"]);
    const status = new URL(req.url).searchParams.get("status");
    const items = await db.contentItem.findMany({
      where: status ? { status } : {},
      orderBy: { updatedAt: "desc" },
      take: 200,
    });
    return NextResponse.json({ items });
  } catch (e) {
    if (e instanceof AuthError) {
      const unauth = e.message === "UNAUTHENTICATED";
      return NextResponse.json({ error: e.message, message: unauth ? "Silakan masuk." : "Peran Anda tidak memiliki akses administrasi." }, { status: unauth ? 401 : 403 });
    }
    return NextResponse.json({ error: "SERVER" }, { status: 500 });
  }
}

export async function POST(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireRole(["EDITOR", "ADMIN"]);
    const parsed = createSchema.safeParse(await req.json());
    if (!parsed.success) return NextResponse.json({ error: "VALIDATION", message: "Data konten tidak valid." }, { status: 400 });
    const item = await db.contentItem.create({
      data: { ...parsed.data, body: JSON.stringify(parsed.data.body), sources: JSON.stringify(parsed.data.sources), authorId: user.id, status: "DRAFT" },
    });
    return NextResponse.json({ ok: true, item }, { status: 201 });
  } catch (e) {
    if (e instanceof AuthError) {
      const unauth = e.message === "UNAUTHENTICATED";
      return NextResponse.json({ error: e.message, message: unauth ? "Silakan masuk." : "Peran Anda tidak diizinkan membuat konten." }, { status: unauth ? 401 : 403 });
    }
    return NextResponse.json({ error: "SERVER", message: "Gagal membuat konten." }, { status: 500 });
  }
}

export async function PATCH(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireRole(["EDITOR", "REVIEWER", "ADMIN"]);
    const parsed = patchSchema.safeParse(await req.json());
    if (!parsed.success) return NextResponse.json({ error: "VALIDATION" }, { status: 400 });
    const { id, status, title, body } = parsed.data;

    const existing = await db.contentItem.findUnique({ where: { id } });
    if (!existing) return NextResponse.json({ error: "NOT_FOUND" }, { status: 404 });

    // Server-side workflow enforcement: EDITOR may write DRAFT/REVIEW,
    // REVIEWER/ADMIN may approve and publish. Editors cannot publish directly.
    if (status && ["APPROVED", "PUBLISHED", "ARCHIVED"].includes(status) && !["REVIEWER", "ADMIN"].includes(user.role)) {
      return NextResponse.json({ error: "FORBIDDEN", message: "Hanya reviewer atau admin dapat menyetujui dan menerbitkan konten." }, { status: 403 });
    }

    const item = await db.contentItem.update({
      where: { id },
      data: {
        ...(status ? { status } : {}),
        ...(title ? { title } : {}),
        ...(body ? { body: JSON.stringify(body), version: { increment: 1 } } : {}),
        ...(status && ["APPROVED", "PUBLISHED"].includes(status) && ["REVIEWER", "ADMIN"].includes(user.role) ? { reviewerId: user.id } : {}),
      },
    });
    return NextResponse.json({ ok: true, item });
  } catch (e) {
    if (e instanceof AuthError) {
      const unauth = e.message === "UNAUTHENTICATED";
      return NextResponse.json({ error: e.message, message: unauth ? "Silakan masuk." : "Akses ditolak." }, { status: unauth ? 401 : 403 });
    }
    return NextResponse.json({ error: "SERVER" }, { status: 500 });
  }
}
