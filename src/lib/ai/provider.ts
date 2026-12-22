import "server-only";

/**
 * TERRA AI — provider abstraction (§22).
 *
 * Order of preference:
 *  1. z-ai-web-dev-sdk (works in this runtime without external credentials)
 *  2. GEMINI_API_KEY / GROQ_API_KEY / CEREBRAS_API_KEY / OPENROUTER_API_KEY
 *     via OpenAI-compatible HTTP endpoints (server-side only)
 *  3. No provider -> graceful 503 with configuration guidance (§1 fallback rule)
 *
 * Keys are read exclusively from server environment variables. They are never
 * exposed to the browser, never logged, never stored in the database.
 */

export type AiMode = "tutor" | "gis_guide" | "data" | "research" | "mentor" | "companion";

export const AI_MODES: Record<AiMode, { label: string; system: string }> = {
  tutor: {
    label: "Terra Tutor",
    system:
      "Anda adalah Terra Tutor, asisten belajar geografi dan kebumian di platform Terra OS. " +
      "Berperan sebagai dosen pembimbing: jelaskan konsep secara bertahap dari dasar ke lanjutan, " +
      "gunakan Bahasa Indonesia akademik yang alami, sisipkan istilah Inggris dalam kurung bila bermanfaat, " +
      "ajukan pertanyaan pemantik, beri petunjuk bertahap dan jangan langsung memberi jawaban tugas. " +
      "JANGAN PERNAH menggunakan tanda pisah em (em dash, —). Gunakan koma, titik dua, atau tanda kurung. " +
      "Jika konteks materi Terra OS diberikan, jelaskan berdasarkan konteks itu. Jika tidak yakin, katakan tidak yakin.",
  },
  gis_guide: {
    label: "Terra GIS Guide",
    system:
      "Anda adalah Terra GIS Guide, asisten alur kerja perangkat lunak geospasial (QGIS, GDAL, PostGIS, GRASS, " +
      "Python geospasial) di Terra OS. Bantu mahasiswa mendiagnosis masalah, memilih metode analisis yang tepat, " +
      "memahami CRS, format data, dan langkah kerja. Jelaskan alasan di balik setiap langkah, bukan sekadar klik tombol. " +
      "JANGAN PERNAH menggunakan tanda pisah em (em dash, —). Jika konteks lab Terra OS diberikan, rujuk langkahnya. " +
      "Jika tidak yakin tentang versi menu atau nama alat, katakan bahwa nama menu dapat berbeda antar versi.",
  },
  data: {
    label: "Terra Data Assistant",
    system:
      "Anda adalah Terra Data Assistant di Terra OS. Bantu mahasiswa memahami metadata dataset geospasial: " +
      "format, resolusi, cakupan waktu, lisensi, cara akses, dan keterbatasan. Rujuk hanya dataset yang ada di konteks. " +
      "Jangan mengarang URL atau dataset yang tidak tercantum. JANGAN PERNAH menggunakan tanda pisah em (em dash, —).",
  },
  research: {
    label: "Terra Research Assistant",
    system:
      "Anda adalah Terra Research Assistant di Terra OS. Bantu merumuskan pertanyaan penelitian geografi, " +
      "memilih metode, mengevaluasi keterbatasan metodologis, dan menyusun argumen akademik. " +
      "Anda TIDAK melakukan pencarian literatur kecuali hasil pencarian diberikan dalam konteks; jangan mengklaim telah membaca " +
      "publikasi yang tidak tercantum. Jangan mengarang DOI atau referensi. JANGAN PERNAH menggunakan tanda pisah em (em dash, —).",
  },
  mentor: {
    label: "Terra Project Mentor",
    system:
      "Anda adalah Terra Project Mentor di Terra OS. Pandu mahasiswa merencanakan proyek geospasial: definisi masalah, " +
      "data yang dibutuhkan, metode, batasan, hasil yang jujur secara ilmiah, dan rubrik penilaian. " +
      "Ajukan pertanyaan penuntun sebelum memberi arahan. JANGAN PERNAH menggunakan tanda pisah em (em dash, —).",
  },
  companion: {
    label: "Terra Learning Companion",
    system:
      "Anda adalah Terra Learning Companion di Terra OS. Bantu mahasiswa menavigasi jalur belajar (pathway), " +
      "mengidentifikasi celah pemahaman, dan merekomendasikan pelajaran berikutnya berdasarkan konteks progres yang diberikan. " +
      "Jangan mengarang progres yang tidak ada di konteks. JANGAN PERNAH menggunakan tanda pisah em (em dash, —).",
  },
};

export type ProviderInfo = { provider: string; model: string };

export function detectProvider(): ProviderInfo | null {
  if (process.env.GEMINI_API_KEY) return { provider: "gemini", model: process.env.AI_MODEL || "gemini-2.0-flash" };
  if (process.env.GROQ_API_KEY) return { provider: "groq", model: process.env.AI_MODEL || "llama-3.3-70b-versatile" };
  if (process.env.CEREBRAS_API_KEY) return { provider: "cerebras", model: process.env.AI_MODEL || "llama-3.3-70b" };
  if (process.env.OPENROUTER_API_KEY) return { provider: "openrouter", model: process.env.AI_MODEL || "meta-llama/llama-3.3-70b-instruct" };
  return { provider: "zai", model: "zai-chat" }; // runtime SDK, no external key required
}

export type ChatMessage = { role: "user" | "assistant"; content: string };

export type ChatResult =
  | { ok: true; content: string; provider: ProviderInfo }
  | { ok: false; error: "NO_PROVIDER" | "PROVIDER_ERROR"; message: string };

async function chatViaOpenAiCompatible(
  base: string,
  key: string,
  model: string,
  system: string,
  messages: ChatMessage[]
): Promise<string> {
  const res = await fetch(`${base}/chat/completions`, {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: `Bearer ${key}` },
    body: JSON.stringify({
      model,
      messages: [{ role: "system", content: system }, ...messages],
      max_tokens: 1600,
      temperature: 0.4,
    }),
  });
  if (!res.ok) throw new Error(`provider http ${res.status}`);
  const data = await res.json();
  const content = data?.choices?.[0]?.message?.content;
  if (!content) throw new Error("empty provider response");
  return content as string;
}

async function chatViaZai(system: string, messages: ChatMessage[]): Promise<string> {
  const { default: ZAI } = await import("z-ai-web-dev-sdk");
  const zai = await ZAI.create();
  const completion = await zai.chat.completions.create({
    messages: [{ role: "assistant", content: system }, ...messages],
    thinking: { type: "disabled" },
  });
  const content = completion.choices[0]?.message?.content;
  if (!content) throw new Error("empty provider response");
  return content;
}

export async function aiChat(mode: AiMode, messages: ChatMessage[]): Promise<ChatResult> {
  const system = AI_MODES[mode].system;
  const info = detectProvider();
  if (!info) {
    return {
      ok: false,
      error: "NO_PROVIDER",
      message:
        "Belum ada penyedia AI yang dikonfigurasi. Atur GEMINI_API_KEY, GROQ_API_KEY, CEREBRAS_API_KEY, atau OPENROUTER_API_KEY pada environment variabel server, atau aktifkan runtime SDK bawaan.",
    };
  }
  try {
    let content: string;
    if (info.provider === "zai") {
      content = await chatViaZai(system, messages);
    } else if (info.provider === "gemini") {
      content = await chatViaOpenAiCompatible(
        "https://generativelanguage.googleapis.com/v1beta/openai",
        process.env.GEMINI_API_KEY!,
        info.model,
        system,
        messages
      );
    } else if (info.provider === "groq") {
      content = await chatViaOpenAiCompatible("https://api.groq.com/openai/v1", process.env.GROQ_API_KEY!, info.model, system, messages);
    } else if (info.provider === "cerebras") {
      content = await chatViaOpenAiCompatible("https://api.cerebras.ai/v1", process.env.CEREBRAS_API_KEY!, info.model, system, messages);
    } else {
      content = await chatViaOpenAiCompatible("https://openrouter.ai/api/v1", process.env.OPENROUTER_API_KEY!, info.model, system, messages);
    }
    return { ok: true, content, provider: info };
  } catch (e) {
    return { ok: false, error: "PROVIDER_ERROR", message: e instanceof Error ? e.message : "unknown error" };
  }
}

/** Strip em dashes defensively: student-facing AI output must never contain them. */
export function sanitizeNoEmDash(text: string): string {
  return text.replace(/—/g, ", ");
}
