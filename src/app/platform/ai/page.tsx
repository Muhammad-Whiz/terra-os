import { getSession } from "@/lib/auth";
import { AiChat } from "@/components/platform/ai-chat";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Terra AI" };
export const dynamic = "force-dynamic";

export default async function AiPage() {
  const session = await getSession();
  return (
    <div className="space-y-6 max-w-6xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">terra ai</div>
        <h1 className="mt-1.5 font-display text-3xl">Asisten Belajar Terpadu</h1>
        <p className="mt-2 text-muted-foreground max-w-3xl">
          Enam mode asisten yang digerakkan oleh materi terkurasi Terra OS melalui retrieval (RAG). AI tidak diperlakukan
          sebagai chatbot serba bisa, tetapi sebagai lapisan pembelajaran: menjelaskan, memberi petunjuk, dan mengarahkan
          ke materi yang tepat.
        </p>
      </div>
      {session ? (
        <AiChat />
      ) : (
        <div className="rounded-3xl border border-dashed border-border p-10 text-center">
          <h2 className="font-display text-xl">Masuk diperlukan</h2>
          <p className="mt-2 text-sm text-muted-foreground max-w-md mx-auto">
            Terra AI membutuhkan akun untuk mengelola sesi, batas penggunaan, dan jejak sumber jawaban Anda.
          </p>
          <a href="/masuk" className="mt-4 inline-flex rounded-lg bg-forest-core text-primary-foreground px-5 py-2.5 text-sm font-medium hover:bg-forest-deep transition-colors">Masuk</a>
        </div>
      )}
    </div>
  );
}
