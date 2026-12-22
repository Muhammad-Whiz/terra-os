"use client";

import * as React from "react";
import { DIAGRAMS, type DiagramId } from "./diagrams-registry";
import { cn } from "@/lib/utils";

function SvgDiagram({ id }: { id: DiagramId }) {
  return (
    <svg viewBox="0 0 400 260" className="w-full h-auto" role="img" aria-label={`Diagram ilustratif: ${id}`}>
      <defs>
        <marker id={`arrow-${id}`} markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
          <path d="M0,0 L7,3 L0,6 Z" fill="#28483B" />
        </marker>
        <marker id={`arrow-b-${id}`} markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
          <path d="M0,0 L7,3 L0,6 Z" fill="#607F91" />
        </marker>
      </defs>
      {id === "hydrological-cycle" && (
        <g>
          <path d="M0 200 Q100 190 200 200 T400 200 L400 260 L0 260 Z" fill="#D9C8A5" opacity="0.5" />
          <path d="M0 210 Q150 200 400 215 L400 260 L0 260 Z" fill="#607F91" opacity="0.6" />
          <circle cx="70" cy="45" r="20" fill="#C39253" />
          <path d="M110 105 Q180 60 260 105" stroke="#607F91" strokeWidth="2" fill="none" markerEnd={`url(#arrow-${id})`} />
          <path d="M300 110 Q240 70 160 112" stroke="#607F91" strokeWidth="2" fill="none" markerEnd={`url(#arrow-${id})`} />
          <text x="180" y="52" textAnchor="middle" fontSize="10" fill="#172B27">kondensasi</text>
          <path d="M130 130 L140 175" stroke="#607F91" strokeWidth="2" markerEnd={`url(#arrow-b-${id})`} />
          <path d="M250 130 L240 175" stroke="#607F91" strokeWidth="2" markerEnd={`url(#arrow-b-${id})`} />
          <text x="185" y="160" textAnchor="middle" fontSize="10" fill="#172B27">presipitasi</text>
          <path d="M200 180 L200 218" stroke="#28483B" strokeWidth="2" markerEnd={`url(#arrow-${id})`} />
          <text x="208" y="205" fontSize="10" fill="#172B27">infiltrasi</text>
          <path d="M310 205 L340 180" stroke="#28483B" strokeWidth="2" markerEnd={`url(#arrow-${id})`} />
          <text x="345" y="195" fontSize="10" fill="#172B27">evaporasi</text>
          <path d="M40 205 Q60 218 90 206" stroke="#28483B" strokeWidth="2" fill="none" markerEnd={`url(#arrow-${id})`} />
          <text x="52" y="228" fontSize="10" fill="#172B27">run-off</text>
          <text x="330" y="70" fontSize="10" fill="#172B27">transpirasi</text>
          <rect x="315" y="120" width="30" height="28" fill="#68816B" opacity="0.85" />
          <circle cx="322" cy="120" r="8" fill="#68816B" />
          <circle cx="335" cy="118" r="9" fill="#68816B" />
        </g>
      )}
      {id === "rock-cycle" && (
        <g>
          <circle cx="200" cy="130" r="85" fill="none" stroke="#28483B" strokeWidth="2" />
          <circle cx="200" cy="45" r="22" fill="#C39253" />
          <text x="200" y="30" textAnchor="middle" fontSize="10" fill="#172B27">magma</text>
          <circle cx="285" cy="130" r="22" fill="#B66F59" />
          <circle cx="200" cy="215" r="22" fill="#68816B" />
          <circle cx="115" cy="130" r="22" fill="#D9C8A5" />
          <text x="285" y="112" textAnchor="middle" fontSize="9.5" fill="#172B27">beku</text>
          <text x="200" y="248" textAnchor="middle" fontSize="9.5" fill="#172B27">sedimen</text>
          <text x="115" y="112" textAnchor="middle" fontSize="9.5" fill="#172B27">metamorf</text>
          <text x="120" y="45" fontSize="9" fill="#172B27">pemanasan</text>
          <text x="245" y="60" fontSize="9" fill="#172B27">pendinginan</text>
          <text x="295" y="185" fontSize="9" fill="#172B27">pelapukan</text>
          <text x="140" y="185" fontSize="9" fill="#172B27">tekanan</text>
          <text x="108" y="72" fontSize="9" fill="#172B27">peleburan</text>
        </g>
      )}
      {id === "plate-tectonics" && (
        <g>
          <path d="M0 80 L120 80 L280 150 L400 190 L400 260 L0 260 Z" fill="#D9C8A5" />
          <path d="M0 130 L120 130 L280 200 L400 230 L400 260 L0 260 Z" fill="#B66F59" opacity="0.7" />
          <path d="M60 80 L340 240" stroke="#607F91" strokeWidth="3" fill="none" />
          <text x="18" y="72" fontSize="10" fill="#172B27">lempeng samudra</text>
          <text x="250" y="115" fontSize="10" fill="#172B27">lempeng kontinental</text>
          <text x="325" y="140" fontSize="9" fill="#172B27">busur vulkanik</text>
          <circle cx="330" cy="142" r="10" fill="#B66F59" />
          <path d="M120 95 L130 82" stroke="#28483B" strokeWidth="2" markerEnd={`url(#arrow-${id})`} />
          <text x="100" y="105" fontSize="10" fill="#172B27">arah subduksi</text>
          <text x="55" y="135" fontSize="9" fill="#172B27">palung</text>
          <circle cx="150" cy="160" r="5" fill="#172B27" /><text x="120" y="180" fontSize="9" fill="#172B27">gempa dangkal</text>
          <circle cx="215" cy="205" r="5" fill="#172B27" /><text x="180" y="225" fontSize="9" fill="#172B27">gempa dalam</text>
        </g>
      )}
      {id === "earth-structure" && (
        <g>
          <circle cx="200" cy="135" r="105" fill="#B66F59" />
          <circle cx="200" cy="135" r="82" fill="#D9C8A5" />
          <circle cx="200" cy="135" r="50" fill="#C39253" />
          <circle cx="200" cy="135" r="26" fill="#172B27" />
          <text x="200" y="32" textAnchor="middle" fontSize="10" fill="#172B27">kerak</text>
          <text x="285" y="75" textAnchor="middle" fontSize="10" fill="#172B27">mantel</text>
          <text x="240" y="150" textAnchor="middle" fontSize="10" fill="#172B27">inti luar (cair)</text>
          <text x="200" y="140" textAnchor="middle" fontSize="10" fill="#F7F7F2">inti dalam</text>
          <line x1="200" y1="135" x2="290" y2="80" stroke="#172B27" strokeWidth="1" />
          <text x="80" y="240" fontSize="9" fill="#172B27">litosfer: kerak + mantel atas</text>
          <text x="80" y="252" fontSize="9" fill="#172B27">astenosfer: lembek, tempat lempeng bergerak</text>
        </g>
      )}
      {id === "soil-profile" && (
        <g>
          <rect x="60" y="40" width="120" height="28" fill="#68816B" />
          <rect x="60" y="68" width="120" height="40" fill="#172B27" opacity="0.8" />
          <rect x="60" y="108" width="120" height="34" fill="#D9C8A5" />
          <rect x="60" y="142" width="120" height="60" fill="#B66F59" />
          <rect x="60" y="202" width="120" height="38" fill="#C39253" />
          <text x="188" y="58" fontSize="10" fill="#172B27">O: bahan organik</text>
          <text x="188" y="90" fontSize="10" fill="#172B27">A: topsoil, humus</text>
          <text x="188" y="128" fontSize="10" fill="#172B27">E: eluviasi (tercuci)</text>
          <text x="188" y="175" fontSize="10" fill="#172B27">B: akumulasi liat/oksida</text>
          <text x="188" y="224" fontSize="10" fill="#172B27">C: bahan induk</text>
          <line x1="40" y1="40" x2="40" y2="240" stroke="#28483B" strokeWidth="2" markerEnd={`url(#arrow-${id})`} />
          <text x="20" y="145" fontSize="9" fill="#172B27" transform="rotate(-90 20 145)">kedalaman</text>
        </g>
      )}
      {id === "atmospheric-circulation" && (
        <g>
          <path d="M70 200 Q100 120 140 200" stroke="#607F91" strokeWidth="2.5" fill="none" />
          <path d="M150 200 Q185 120 220 200" stroke="#607F91" strokeWidth="2.5" fill="none" />
          <path d="M230 200 Q270 110 315 200" stroke="#607F91" strokeWidth="2.5" fill="none" />
          <line x1="0" y1="200" x2="400" y2="200" stroke="#28483B" strokeWidth="2" />
          <text x="185" y="215" textAnchor="middle" fontSize="10" fill="#172B27">ekuator (ITCZ)</text>
          <text x="90" y="105" textAnchor="middle" fontSize="9.5" fill="#172B27">Sel Hadley</text>
          <text x="290" y="95" textAnchor="middle" fontSize="9.5" fill="#172B27">Sel Ferrel/Polar</text>
          <circle cx="70" cy="55" r="16" fill="#C39253" />
          <text x="110" y="58" fontSize="9" fill="#172B27">tekana subtropis (30 derajat): gersang</text>
          <text x="185" y="135" fontSize="9" fill="#172B27">hujan konvektif ekuator</text>
          <path d="M120 80 L135 92" stroke="#28483B" strokeWidth="2" markerEnd={`url(#arrow-${id})`} />
        </g>
      )}
      {id === "river-system" && (
        <g>
          <path d="M0 60 Q100 90 180 150 T400 210" stroke="#607F91" strokeWidth="4" fill="none" />
          <path d="M60 40 L100 78 M140 70 L170 130 M110 110 L150 148" stroke="#607F91" strokeWidth="2" fill="none" />
          <text x="30" y="30" fontSize="10" fill="#172B27">HULU: erosi, produksi sedimen</text>
          <text x="160" y="105" fontSize="10" fill="#172B27">TENGAH: transport</text>
          <text x="280" y="180" fontSize="10" fill="#172B27">HILIR: akumulasi, delta</text>
          <path d="M330 200 Q360 225 395 218" stroke="#607F91" strokeWidth="3" fill="none" />
          <rect x="20" y="230" width="70" height="16" rx="8" fill="#28483B" opacity="0.85" />
          <text x="28" y="242" fontSize="9" fill="#F7F7F2">dendritik</text>
          <rect x="105" y="230" width="70" height="16" rx="8" fill="#28483B" opacity="0.85" />
          <text x="115" y="242" fontSize="9" fill="#F7F7F2">trelis</text>
          <rect x="190" y="230" width="70" height="16" rx="8" fill="#28483B" opacity="0.85" />
          <text x="205" y="242" fontSize="9" fill="#F7F7F2">radial</text>
        </g>
      )}
      {id === "coastal-processes" && (
        <g>
          <path d="M0 200 L400 200 L400 260 L0 260 Z" fill="#607F91" opacity="0.65" />
          <path d="M0 200 Q120 190 220 200 T400 205" stroke="#28483B" strokeWidth="2" fill="none" />
          <path d="M40 195 Q80 205 120 196 M140 196 Q180 206 220 197" stroke="#607F91" strokeWidth="2" fill="none" />
          <rect x="280" y="150" width="90" height="50" fill="#D9C8A5" />
          <path d="M280 150 L370 150" stroke="#28483B" strokeWidth="2" />
          <text x="300" y="175" fontSize="9.5" fill="#172B27">tebing: erosi</text>
          <rect x="60" y="185" width="120" height="15" rx="7" fill="#68816B" />
          <text x="80" y="182" fontSize="9.5" fill="#172B27">mangrove: akumulasi</text>
          <path d="M240 210 Q270 225 300 210 Q330 225 360 210" stroke="#607F91" strokeWidth="2" fill="none" />
          <text x="250" y="238" fontSize="9" fill="#172B27">longshore drift</text>
          <path d="M100 170 L120 178" stroke="#28483B" strokeWidth="2" markerEnd={`url(#arrow-${id})`} />
          <text x="55" y="160" fontSize="9.5" fill="#172B27">gelombang datang</text>
        </g>
      )}
      {id === "gis-workflow" && (
        <g>
          {["Masalah", "Data", "Bersih", "Analisis", "Validasi", "Produk"].map((t, i) => (
            <g key={t}>
              <rect x={12 + i * 64} y="110" width="56" height="40" rx="10" fill={i === 1 || i === 2 ? "#D9C8A5" : i === 4 ? "#B66F59" : "#E3EBE3"} stroke="#28483B" strokeWidth="1.2" />
              <text x={40 + i * 64} y="134" textAnchor="middle" fontSize="9.5" fill="#172B27">{t}</text>
              {i < 5 && <line x1={68 + i * 64} y1="130" x2={76 + i * 64} y2="130" stroke="#28483B" strokeWidth="1.6" markerEnd={`url(#arrow-${id})`} />}
            </g>
          ))}
          <text x="30" y="80" fontSize="9.5" fill="#172B27">Tahap data menyerap 60-80% waktu kerja praktik GIS profesional</text>
          <text x="30" y="190" fontSize="9" fill="#66716A">Validasi sebelum produk: bukti, bukan angan-angan</text>
        </g>
      )}
      {id === "rs-workflow" && (
        <g>
          <circle cx="60" cy="50" r="20" fill="#C39253" />
          <text x="60" y="90" textAnchor="middle" fontSize="9" fill="#172B27">sumber energi</text>
          <path d="M85 55 Q150 75 190 110" stroke="#607F91" strokeWidth="2" fill="none" markerEnd={`url(#arrow-b-${id})`} />
          <text x="150" y="70" fontSize="9" fill="#172B27">atmosfer (awan!)</text>
          <rect x="180" y="100" width="70" height="40" rx="8" fill="#68816B" />
          <text x="215" y="124" textAnchor="middle" fontSize="9" fill="#F7F7F2">objek</text>
          <path d="M215 140 L215 185" stroke="#607F91" strokeWidth="2" markerEnd={`url(#arrow-b-${id})`} />
          <rect x="180" y="190" width="70" height="36" rx="8" fill="#E3EBE3" stroke="#28483B" />
          <text x="215" y="212" textAnchor="middle" fontSize="9" fill="#172B27">sensor</text>
          <line x1="260" y1="208" x2="310" y2="208" stroke="#28483B" strokeWidth="1.6" markerEnd={`url(#arrow-${id})`} />
          <rect x="312" y="190" width="70" height="36" rx="8" fill="#E3EBE3" stroke="#28483B" />
          <text x="347" y="212" textAnchor="middle" fontSize="9" fill="#172B27">olah + tafsir</text>
          <text x="30" y="245" fontSize="9" fill="#66716A">tanpa validasi lapangan, interpretasi citra hanya hipotesis</text>
        </g>
      )}
    </svg>
  );
}

export function DiagramsGallery({ diagrams }: { diagrams: { id: DiagramId; title: string; caption: string; provenance: string; questions: string[] }[] }) {
  return (
    <div className="grid gap-4 md:grid-cols-2">
      {diagrams.map((d) => (
        <div key={d.id} className="rounded-3xl border border-border bg-card p-5">
          <h2 className="font-display text-xl">{d.title}</h2>
          <div className="mt-3 rounded-2xl border border-border bg-background p-3">
            <SvgDiagram id={d.id} />
          </div>
          <p className="mt-3 text-sm text-muted-foreground leading-relaxed">{d.caption}</p>
          <div className="mt-3 rounded-xl border border-dashed border-border px-3.5 py-2 font-tech text-[10px] text-muted-foreground">
            {d.provenance}
          </div>
          <ul className="mt-3 space-y-1.5 text-sm list-disc list-inside text-muted-foreground">
            {d.questions.map((q) => <li key={q}>{q}</li>)}
          </ul>
        </div>
      ))}
    </div>
  );
}
