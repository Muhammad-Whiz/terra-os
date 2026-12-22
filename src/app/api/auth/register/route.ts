import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { db, dbAvailable } from "@/lib/db";
import { hashPassword, createSession } from "@/lib/auth";

const schema = z.object({
  name: z.string().min(2).max(80),
  email: z.string().email().max(160),
  password: z.string().min(8).max(100),
});

export async function POST(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const body = await req.json();
    const parsed = schema.safeParse(body);
    if (!parsed.success) {
      return NextResponse.json(
        { error: "VALIDATION", message: "Nama, email, dan kata sandi (minimal 8 karakter) wajib diisi dengan benar." },
        { status: 400 }
      );
    }
    const { name, email, password } = parsed.data;
    const existing = await db.user.findUnique({ where: { email: email.toLowerCase() } });
    if (existing) {
      return NextResponse.json({ error: "EMAIL_TAKEN", message: "Email ini sudah terdaftar. Silakan masuk atau gunakan email lain." }, { status: 409 });
    }
    const passwordHash = await hashPassword(password);
    const user = await db.user.create({
      data: {
        name,
        email: email.toLowerCase(),
        passwordHash,
        profile: { create: { displayName: name } },
        preferences: { create: {} },
      },
    });
    await createSession(user);
    return NextResponse.json({ ok: true, user: { id: user.id, name: user.name, email: user.email, role: user.role } }, { status: 201 });
  } catch (e) {
    return NextResponse.json({ error: "SERVER", message: "Registrasi gagal karena kesalahan server." }, { status: 500 });
  }
}
