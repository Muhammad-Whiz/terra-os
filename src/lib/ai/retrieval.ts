import "server-only";
import { getSubjects, getCurated, getGlossary, DIVISIONS } from "@/lib/content";

/**
 * Terra AI retrieval (§22.3). PostgreSQL full-text is the production plan; the
 * initial implementation scores the versioned content corpus directly, which
 * keeps retrieval deterministic, dependency-free and honest about its sources.
 */

export type RetrievedChunk = {
  ref: string;
  kind: "subject" | "lesson" | "lab" | "dataset" | "pathway" | "glossary" | "division";
  title: string;
  text: string;
  score: number;
};

function norm(s: string): string {
  return s.toLowerCase();
}

function score(queryTokens: string[], text: string): number {
  const t = norm(text);
  let s = 0;
  for (const q of queryTokens) {
    if (q.length < 3) continue;
    if (t.includes(q)) s += 1;
  }
  return s;
}

export function retrieve(query: string, limit = 6): RetrievedChunk[] {
  const tokens = norm(query).split(/[^a-z0-9áéíóúüñ]+/i).filter(Boolean);
  const chunks: RetrievedChunk[] = [];

  for (const s of getSubjects()) {
    const text = [
      s.title, s.description, s.division,
      s.concepts.slice(0, 8).join(", "),
      s.objectives.slice(0, 4).join(" "),
      s.theories.slice(0, 4).join(", "),
    ].join(" ");
    const sc = score(tokens, text);
    if (sc > 0) {
      chunks.push({
        ref: `subject:${s.code}`,
        kind: "subject",
        title: s.title,
        text: `${s.title}. ${s.description} Konsep utama: ${s.concepts.slice(0, 6).join(", ")}.`,
        score: sc + (s.software.some((x) => norm(query).includes(norm(x))) ? 2 : 0),
      });
    }
    for (const t of s.topics) {
      const tsc = score(tokens, `${t.title} ${t.subtopics.join(" ")}`);
      if (tsc > 0) {
        chunks.push({
          ref: `subject:${s.code}#${t.topic_id}`,
          kind: "subject",
          title: `${s.title} - ${t.title}`,
          text: `${t.title} (mata kuliah ${s.title}): ${t.subtopics.slice(0, 8).join(", ")}.`,
          score: tsc + 1,
        });
      }
    }
  }

  const pathways = getCurated<{ pathways: { id: string; title: string; description: string; modules: { id: string; title: string; lessons: { id: string; title: string; summary: string }[] }[] }[] }>("pathways");
  if (pathways) {
    for (const p of pathways.pathways) {
      const psc = score(tokens, `${p.title} ${p.description} ${p.modules.map((m) => `${m.title} ${m.lessons.map((l) => `${l.title} ${l.summary}`).join(" ")}`).join(" ")}`);
      if (psc > 0) {
        chunks.push({
          ref: `pathway:${p.id}`,
          kind: "pathway",
          title: p.title,
          text: `${p.title}. ${p.description} Modul: ${p.modules.map((m) => m.title).join(", ")}.`,
          score: psc,
        });
      }
      for (const m of p.modules) {
        for (const l of m.lessons) {
          const lsc = score(tokens, `${l.title} ${l.summary}`);
          if (lsc > 0) {
            chunks.push({
              ref: `lesson:${l.id}`,
              kind: "lesson",
              title: `${l.title} (${p.title})`,
              text: l.summary || l.title,
              score: lsc + 1,
            });
          }
        }
      }
    }
  }

  const datasets = getCurated<{ datasets: { id: string; title: string; provider: string; description: string }[] }>("datasets");
  if (datasets) {
    for (const d of datasets.datasets) {
      const sc = score(tokens, `${d.title} ${d.provider} ${d.description}`);
      if (sc > 0) {
        chunks.push({ ref: `dataset:${d.id}`, kind: "dataset", title: d.title, text: `${d.title}. Penyedia: ${d.provider}. ${d.description}`, score: sc });
      }
    }
  }

  const labs = getCurated<{ labs: { id: string; title: string; scenario: string; software: string[] }[] }>("labs");
  if (labs) {
    for (const l of labs.labs) {
      const sc = score(tokens, `${l.title} ${l.scenario} ${l.software.join(" ")}`);
      if (sc > 0) {
        chunks.push({ ref: `lab:${l.id}`, kind: "lab", title: l.title, text: `${l.title}. ${l.scenario}`, score: sc });
      }
    }
  }

  for (const g of getGlossary()) {
    const sc = score(tokens, `${g.term} ${g.definition}`);
    if (sc > 1) {
      chunks.push({ ref: `glossary:${encodeURIComponent(g.term)}`, kind: "glossary", title: g.term, text: `${g.term}: ${g.definition}`, score: sc });
    }
  }

  for (const d of DIVISIONS) {
    const sc = score(tokens, d.name);
    if (sc > 0) chunks.push({ ref: `division:${d.key}`, kind: "division", title: d.nameId, text: `Divisi ${d.key}: ${d.nameId} (${d.name}).`, score: sc });
  }

  return chunks.sort((a, b) => b.score - a.score).slice(0, limit);
}

export function buildContext(chunks: RetrievedChunk[]): string {
  if (!chunks.length) return "";
  return (
    "Konteks materi terkurasi Terra OS (rujukan dalam jawaban bila relevan):\n" +
    chunks.map((c, i) => `[${i + 1}] ${c.ref} | ${c.title}\n${c.text}`).join("\n\n")
  );
}
