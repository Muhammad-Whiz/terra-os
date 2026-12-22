import "server-only";
import path from "path";
import fs from "fs";

/**
 * Content corpus loader.
 *
 * Architecture decision (see docs/architecture/TECHNOLOGY_DECISIONS.md):
 * The curated knowledge corpus (123 subjects, 4002 subtopics, pathways, labs,
 * datasets, atlas, glossary, bibliography) is versioned, machine-readable data
 * under content/. It is the seed corpus of record for read-only learning
 * surfaces. User-generated state lives in the database. Admin-created content
 * lives in the ContentItem table (workflow Draft > Review > Published).
 */

const BASE = path.join(process.cwd(), "content");
const MR = path.join(BASE, "machine-readable");
const CURATED = path.join(BASE, "curated");

function readJson<T>(file: string): T | null {
  try {
    return JSON.parse(fs.readFileSync(file, "utf-8")) as T;
  } catch {
    return null;
  }
}

/**
 * Student-facing writing rule: no em dashes anywhere. The raw research corpus
 * (English) contains em dashes; loaders sanitize derived display content while
 * the original research files remain untouched.
 */
function noEmDash<T>(value: T): T {
  if (typeof value === "string") return value.replace(/\u2014/g, ", ") as unknown as T;
  if (Array.isArray(value)) return value.map((v) => noEmDash(v)) as unknown as T;
  if (value && typeof value === "object") {
    const out: Record<string, unknown> = {};
    for (const [k, v] of Object.entries(value as Record<string, unknown>)) out[k] = noEmDash(v);
    return out as unknown as T;
  }
  return value;
}

export type Topic = { title: string; topic_id: string; subtopics: string[]; subtopic_ids?: string[] };
export type Subject = {
  code: string;
  division: string;
  title: string;
  level: string;
  semester: string;
  credits: string;
  description: string;
  objectives: string[];
  prerequisites: string[];
  topics: Topic[];
  concepts: string[];
  theories: string[];
  applications: string[];
  labs: string[];
  fieldwork: string[];
  software: string[];
  textbooks: string[];
  competencies: string[];
  advanced: string[];
  _source_file?: string;
};

let subjectsCache: Subject[] | null = null;

export function getSubjects(): Subject[] {
  if (!subjectsCache) {
    const data = readJson<{ subjects: Subject[] }>(path.join(MR, "subjects_full.json"));
    subjectsCache = data?.subjects ?? [];
  }
  return subjectsCache;
}

export function getSanitizedJson<T>(file: string): T | null {
  const raw = readJson<T>(file);
  return raw ? noEmDash(raw) : null;
}

export function getSubject(code: string): Subject | undefined {
  return getSubjects().find((s) => s.code === code);
}

export const DIVISIONS: { key: string; name: string; nameId: string }[] = [
  { key: "A", name: "Geography Foundations", nameId: "Dasar-dasar Geografi" },
  { key: "B", name: "Physical Geography", nameId: "Geografi Fisik" },
  { key: "C", name: "Human Geography", nameId: "Geografi Manusia" },
  { key: "D", name: "Geology", nameId: "Geologi" },
  { key: "E", name: "Cartography", nameId: "Kartografi" },
  { key: "F", name: "Geographic Information Systems", nameId: "Sistem Informasi Geografis" },
  { key: "G", name: "Remote Sensing", nameId: "Penginderaan Jauh" },
  { key: "H", name: "Environmental Geography", nameId: "Geografi Lingkungan" },
  { key: "I", name: "Regional Geography and Development", nameId: "Geografi Regional dan Pembangunan" },
  { key: "J", name: "Research Methods", nameId: "Metode Penelitian" },
  { key: "K", name: "Advanced Geography", nameId: "Geografi Lanjut" },
];

export function getCurated<T>(name: string): T | null {
  return readJson<T>(path.join(CURATED, `${name}.json`));
}

export function getCuratedDir<T>(dir: string, name: string): T | null {
  return readJson<T>(path.join(CURATED, dir, `${name}.json`));
}

let lessonsCache: Map<string, unknown> | null = null;

/** Load all lesson files from content/curated/lessons/ (module-per-file corpus). */
export function getAllLessons<T>(): T[] {
  if (!lessonsCache) {
    lessonsCache = new Map();
    const dir = path.join(CURATED, "lessons");
    try {
      for (const f of fs.readdirSync(dir)) {
        if (!f.endsWith(".json")) continue;
        const data = readJson<{ lessons: unknown[] }>(path.join(dir, f));
        for (const l of data?.lessons ?? []) {
          const id = (l as { id?: string }).id;
          if (id) lessonsCache.set(id, l);
        }
      }
    } catch {
      // lessons corpus missing: return empty
    }
  }
  return [...lessonsCache.values()] as T[];
}

export function getLessonById<T>(id: string): T | null {
  const all = getAllLessons<T & { id: string }>();
  return all.find((l) => l.id === id) ?? null;
}

export function getGlossary(): { term: string; definition: string; category?: string }[] {
  const raw = getSanitizedJson<{ term?: string; istilah?: string; definition?: string; definisi?: string; category?: string; kategori?: string }[]>(path.join(MR, "glossary.json")) ?? [];
  return raw.map((g) => ({
    term: g.term ?? g.istilah ?? "",
    definition: g.definition ?? g.definisi ?? "",
    category: g.category ?? g.kategori,
  }));
}

export function getBibliography(): Record<string, unknown[]> {
  return getSanitizedJson<Record<string, unknown[]>>(path.join(MR, "bibliography.json")) ?? {};
}

export function getIndonesiaSections(): { title?: string; heading?: string; content?: string; [k: string]: unknown }[] {
  return getSanitizedJson<{ title?: string; heading?: string; content?: string }[]>(path.join(MR, "indonesia_sections.json")) ?? [];
}

export function getCaseStudies(): Record<string, unknown>[] {
  return getSanitizedJson<Record<string, unknown>[]>(path.join(MR, "case_studies.json")) ?? [];
}

export function getSubtopicCount(): number {
  const s = getSubjects();
  return s.reduce((acc, sub) => acc + sub.topics.reduce((a, t) => a + t.subtopics.length, 0), 0);
}

export type Subtopic = { id: string; titleId: string; explanationId: string; misconception: string | null };
export type SubjectModule = {
  code: string; title: string; nameId: string; division: string; divisionId: string;
  level: string; semester: string; credits: string;
  descriptionId: string; deepIntroduction: string;
  objectivesId: string[]; prerequisitesId: string[];
  conceptsId: { term: string; en: string; def: string }[];
  theoriesId: string[]; applicationsId: string[];
  indonesiaExamples: { title: string; location: string; detail: string }[];
  internationalExample: string;
  topics: { topic_id: string; titleId: string; introId: string; subtopics: Subtopic[] }[];
  practicalExercises: { title: string; task: string }[];
  evaluationQuestions: { q: string; type: string }[];
  commonMistakes: string[]; conceptualSummary: string;
  textbooks: string[]; software: string[];
  competenciesId: string[]; finalCompetency: string;
};

export function getSubjectModule(code: string): SubjectModule | null {
  return getCurated<SubjectModule>(`modules_id/${code}`);
}
