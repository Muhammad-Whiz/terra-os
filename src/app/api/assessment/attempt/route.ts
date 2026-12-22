import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { requireUser } from "@/lib/auth";
import { db, dbAvailable } from "@/lib/db";

/**
 * Assessment submission with knowledge-gap diagnosis (Phase 5).
 * The client sends answers; the server grades from the assessment corpus,
 * computes per-concept states and returns concrete prerequisite recommendations.
 */
const schema = z.object({
  assessmentId: z.string().min(1).max(80),
  scope: z.string().max(80).optional(),
  answers: z.array(z.object({ qid: z.string(), choice: z.string() })).min(1).max(60),
});

export async function POST(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const parsed = schema.safeParse(await req.json());
    if (!parsed.success) return NextResponse.json({ error: "VALIDATION", message: "Payload tidak valid." }, { status: 400 });
    const { assessmentId, scope, answers } = parsed.data;

    const corpus = (await import("@/lib/content")).getCurated<{
      assessments: {
        id: string; title: string; lessonId?: string; subjectCode?: string;
        questions: { id: string; concept: string; choices: string[]; answer: string; explain: string; prereq?: { lessonId?: string; subjectCode?: string; title: string } }[];
      }[];
    }>("assessments");
    const assessment = corpus?.assessments.find((a) => a.id === assessmentId);
    if (!assessment) return NextResponse.json({ error: "NOT_FOUND", message: "Assessment tidak ditemukan." }, { status: 404 });

    const qmap = new Map(assessment.questions.map((q) => [q.id, q]));
    let score = 0;
    const detail = answers.map((a) => {
      const q = qmap.get(a.qid);
      if (!q) return { qid: a.qid, concept: "unknown", correct: false, explain: "" };
      const correct = a.choice === q.answer;
      if (correct) score += 1;
      return { qid: a.qid, concept: q.concept, correct, explain: q.explain, prereq: q.prereq ?? null };
    });

    // Gap analysis: group wrong answers by concept
    const byConcept = new Map<string, { wrong: number; total: number; prereq: { lessonId?: string; subjectCode?: string; title: string } | null }>();
    for (const q of assessment.questions) {
      const rec = byConcept.get(q.concept) ?? { wrong: 0, total: 0, prereq: q.prereq ?? null };
      rec.total += 1;
      const ans = answers.find((a) => a.qid === q.id);
      if (ans && ans.choice !== q.answer) rec.wrong += 1;
      byConcept.set(q.concept, rec);
    }
    const gapAnalysis = [...byConcept.entries()].map(([concept, v]) => ({
      concept,
      state: v.wrong === 0 ? "mastered" : v.wrong === v.total ? "missing" : "partial",
      understand: v.wrong === 0 ? `Konsep "${concept}" sudah dikuasai.` : v.wrong === v.total ? `Konsep "${concept}" belum dipahami.` : `Konsep "${concept}" dipahami sebagian.`,
      why: v.wrong > 0 ? `Konsep ini menjadi dasar untuk materi lanjutan; memperbaikinya sekarang mencegah kesulitan berantai.` : null,
      recommend: v.wrong > 0 && v.prereq ? v.prereq : null,
    }));

    const passed = score / Math.max(1, assessment.questions.length) >= 0.7;
    const attempt = await db.assessmentAttempt.create({
      data: {
        userId: user.id,
        assessmentId,
        scope,
        score,
        total: assessment.questions.length,
        answers: JSON.stringify(detail),
        gapAnalysis: JSON.stringify(gapAnalysis),
        passed,
      },
    });
    return NextResponse.json({ ok: true, attempt: { id: attempt.id, score, total: assessment.questions.length, passed }, detail, gapAnalysis });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER", message: unauth ? "Silakan masuk terlebih dahulu." : "Gagal menyimpan attempt." }, { status: unauth ? 401 : 500 });
  }
}

export async function GET(req: NextRequest) {
    if (!dbAvailable) return NextResponse.json({ error: "DB_NOT_CONFIGURED", message: "Fitur ini memerlukan database. Atur DATABASE_URL pada environment (lihat docs/deployment/ENVIRONMENT_VARIABLES.md)." }, { status: 503 });
  try {
    const user = await requireUser();
    const id = new URL(req.url).searchParams.get("assessmentId");
    const rows = await db.assessmentAttempt.findMany({
      where: { userId: user.id, ...(id ? { assessmentId: id } : {}) },
      orderBy: { createdAt: "desc" },
      take: 20,
    });
    return NextResponse.json({ attempts: rows });
  } catch (e) {
    const unauth = e instanceof Error && e.message === "UNAUTHENTICATED";
    return NextResponse.json({ error: unauth ? "AUTH" : "SERVER" }, { status: unauth ? 401 : 500 });
  }
}
