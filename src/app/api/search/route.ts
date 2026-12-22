import { NextRequest, NextResponse } from "next/server";
import { retrieve } from "@/lib/ai/retrieval";
import { getSubjects, getGlossary, getCurated, DIVISIONS } from "@/lib/content";

/**
 * Unified search (§23). Server-side scoring across subjects, lessons, labs,
 * datasets, pathways, glossary. No external search service required.
 */
export async function GET(req: NextRequest) {
  const q = new URL(req.url).searchParams.get("q")?.trim() ?? "";
  const category = new URL(req.url).searchParams.get("cat") ?? "all";
  if (q.length < 2) return NextResponse.json({ results: [], query: q });

  const nq = q.toLowerCase();
  const results: { type: string; id: string; title: string; subtitle: string; href: string }[] = [];

  const match = (...parts: string[]) => parts.join(" ").toLowerCase().includes(nq);

  if (category === "all" || category === "subject") {
    for (const s of getSubjects()) {
      if (match(s.title, s.description, s.code, s.division)) {
        results.push({ type: "Mata Kuliah", id: s.code, title: s.title, subtitle: `${s.division} - ${s.level}`, href: `/akademi/${s.code}` });
      }
    }
  }
  if (category === "all" || category === "pathway") {
    const pw = getCurated<{ pathways: { id: string; title: string; description: string }[] }>("pathways");
    for (const p of pw?.pathways ?? []) {
      if (match(p.title, p.description)) {
        results.push({ type: "Jalur Belajar", id: p.id, title: p.title, subtitle: p.description.slice(0, 90), href: `/program/${p.id}` });
      }
    }
  }
  if (category === "all" || category === "lab") {
    const lb = getCurated<{ labs: { id: string; title: string; scenario: string; difficulty: string }[] }>("labs");
    for (const l of lb?.labs ?? []) {
      if (match(l.title, l.scenario)) {
        results.push({ type: "Praktikum", id: l.id, title: l.title, subtitle: `Tingkat ${l.difficulty}`, href: `/lab/${l.id}` });
      }
    }
  }
  if (category === "all" || category === "dataset") {
    const ds = getCurated<{ datasets: { id: string; title: string; provider: string; description: string }[] }>("datasets");
    for (const d of ds?.datasets ?? []) {
      if (match(d.title, d.provider, d.description)) {
        results.push({ type: "Dataset", id: d.id, title: d.title, subtitle: d.provider, href: `/data?ds=${d.id}` });
      }
    }
  }
  if (category === "all" || category === "project") {
    const pr = getCurated<{ projects: { id: string; title: string; description: string; category: string }[] }>("projects");
    for (const p of pr?.projects ?? []) {
      if (match(p.title, p.description, p.category)) {
        results.push({ type: "Proyek", id: p.id, title: p.title, subtitle: p.category, href: `/proyek/${p.id}` });
      }
    }
  }
  if (category === "all" || category === "glossary") {
    for (const g of getGlossary()) {
      if (match(g.term, g.definition)) {
        results.push({ type: "Glosarium", id: g.term, title: g.term, subtitle: g.definition.slice(0, 90), href: `/glosarium?term=${encodeURIComponent(g.term)}` });
      }
    }
  }
  if (category === "all" || category === "division") {
    for (const d of DIVISIONS) {
      if (match(d.name, d.nameId, d.key)) {
        results.push({ type: "Divisi", id: d.key, title: d.nameId, subtitle: d.name, href: `/akademi?div=${d.key}` });
      }
    }
  }

  return NextResponse.json({ results: results.slice(0, 40), query: q });
}
