import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { requireUser } from "@/lib/auth";
import { db, dbAvailable } from "@/lib/db";
import { aiChat, sanitizeNoEmDash, AI_MODES, type AiMode, type ChatMessage } from "@/lib/ai/provider";
import { retrieve, buildContext } from "@/lib/ai/retrieval";

const schema = z.object({
  sessionId: z.string().max(80).optional(),
  mode: z.enum(["tutor", "gis_guide", "data", "research", "mentor", "companion"]).default("tutor"),
  message: z.string().min(1).max(4000),
  scope: z.string().max(120).optional(), // e.g. lesson:gisf-m1-l1 or subject:F-02
});

// Simple per-user rate limiting (server memory): max 12 messages / 5 minutes
const buckets = new Map<string, { count: number; resetAt: number }>();
function rateLimit(uid: string): boolean {
  const now = Date.now();
  const b = buckets.get(uid);
  if (!b || now > b.resetAt) {
    buckets.set(uid, { count: 1, resetAt: now + 5 * 60 * 1000 });
    return true;
  }
  if (b.count >= 12) return false;
  b.count += 1;
  return true;
}

export async function POST(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const parsed = schema.safeParse(await req.json());
    if (!parsed.success) return NextResponse.json({ error: "VALIDATION", message: "Pesan tidak valid." }, { status: 400 });
    const { sessionId, mode, message, scope } = parsed.data;

    if (!rateLimit(user.id)) {
      return NextResponse.json({ error: "RATE_LIMIT", message: "Batas penggunaan sementara tercapai (12 pesan per 5 menit). Coba lagi beberapa menit lagi." }, { status: 429 });
    }

    // Retrieval: content corpus + optional scope pinning
    const chunks = retrieve(message, 6);
    const context = buildContext(chunks);
    const scopeNote = scope ? `Konteks halaman yang sedang dibuka mahasiswa: ${scope}. Prioritaskan konteks ini jika relevan.` : "";

    // Session persistence
    let session = sessionId ? await db.aiSession.findFirst({ where: { id: sessionId, userId: user.id } }) : null;
    if (!session) {
      session = await db.aiSession.create({ data: { userId: user.id, mode, title: message.slice(0, 60) } });
    }
    const history = await db.aiMessage.findMany({ where: { sessionId: session.id }, orderBy: { createdAt: "asc" }, take: 12 });
    const messages: ChatMessage[] = [
      ...history.filter((m) => m.role !== "system").map((m) => ({ role: m.role as "user" | "assistant", content: m.content })),
      { role: "user" as const, content: scopeNote ? `${scopeNote}\n\n${message}` : message },
    ];
    if (context) {
      messages.unshift({ role: "user", content: context } as ChatMessage);
    }

    const result = await aiChat(mode as AiMode, messages.slice(-14));
    const content = result.ok ? sanitizeNoEmDash(result.content) : "";

    await db.aiMessage.create({ data: { sessionId: session.id, role: "user", content: message, sources: JSON.stringify([]) } });
    if (result.ok) {
      await db.aiMessage.create({
        data: {
          sessionId: session.id,
          role: "assistant",
          content,
          sources: JSON.stringify(chunks.slice(0, 4).map((c) => ({ ref: c.ref, kind: c.kind, title: c.title }))),
        },
      });
    }
    await db.aiUsageLog.create({
      data: {
        userId: user.id,
        mode,
        provider: result.ok ? result.provider.provider : "none",
        ok: result.ok,
        charsIn: message.length,
        charsOut: content.length,
      },
    });

    if (!result.ok) {
      return NextResponse.json(
        { error: result.error, message: result.message, sessionId: session.id, modeLabel: AI_MODES[mode as AiMode].label },
        { status: result.error === "NO_PROVIDER" ? 503 : 502 }
      );
    }
    return NextResponse.json({
      ok: true,
      sessionId: session.id,
      modeLabel: AI_MODES[mode as AiMode].label,
      content,
      sources: chunks.slice(0, 4).map((c) => ({ ref: c.ref, kind: c.kind, title: c.title })),
    });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER", message: unauth ? "Silakan masuk untuk menggunakan Terra AI." : "Terra AI gagal memproses permintaan." }, { status: unauth ? 401 : 500 });
  }
}
