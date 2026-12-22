# Variabel Lingkungan

Lihat .env.example. Aturan:
- Semua kunci rahasia server-side (DATABASE_URL, AUTH_SECRET, AI_*). Tidak ada
  kunci di NEXT_PUBLIC_*. Tidak ada kunci di repo. Tidak di-log.
- Sandbox dev memakai .env lokal; produksi memakai Vercel Project Settings.
