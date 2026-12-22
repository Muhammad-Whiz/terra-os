/**
 * TerraMark: logo kompas globe Terra OS.
 * Stroke lingkaran luar memakai currentColor agar terbaca di light dan dark mode;
 * aksen garis memakai warna palet Terra (mineral, moss, ochre).
 */
export function TerraMark({ small, className }: { small?: boolean; className?: string }) {
  const size = small ? 22 : 30;
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 32 32"
      fill="none"
      aria-hidden="true"
      className={`shrink-0 ${className ?? ""}`}
    >
      <circle cx="16" cy="16" r="15" stroke="currentColor" strokeWidth="1.4" />
      <path d="M16 1 C16 1 8 10 8 16 C8 22 16 31 16 31" stroke="#607F91" strokeWidth="1" opacity="0.85" fill="none" />
      <path d="M16 1 C16 1 24 10 24 16 C24 22 16 31 16 31" stroke="#607F91" strokeWidth="1" opacity="0.85" fill="none" />
      <line x1="1.5" y1="16" x2="30.5" y2="16" stroke="#68816B" strokeWidth="1" />
      <ellipse cx="16" cy="16" rx="15" ry="6" stroke="#68816B" strokeWidth="1" opacity="0.7" />
      <circle cx="16" cy="16" r="2.6" fill="#C39253" />
    </svg>
  );
}
