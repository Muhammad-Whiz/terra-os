import Link from "next/link";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { TerraMark } from "@/components/shared/terra-mark";
import {
  Compass, Map, Layers, Database, Satellite, PenTool, GraduationCap,
  FolderGit2, Trophy, FlaskConical, Users, ArrowRight, BookOpen, Clock,
  LineChart, Target, Globe2, Mountain, Droplets, TreePine,
} from "lucide-react";

const STATS = [
  { value: "123", label: "Mata kuliah terstruktur", icon: BookOpen },
  { value: "4.002", label: "Subtopik terpetakan", icon: Layers },
  { value: "8", label: "Jalur kompetensi (pathway)", icon: Compass },
  { value: "10", label: "Praktikum QGIS terpandu", icon: FlaskConical },
  { value: "12", label: "Dataset resmi terkurasi", icon: Database },
  { value: "11", label: "Divisi akademik A sampai K", icon: Map },
];

const AREAS = [
  { href: "/platform/program", icon: Compass, title: "Jalur Belajar", desc: "Delapan jalur kompetensi dari fondasi GIS hingga WebGIS, dengan modul, pelajaran, assessment, dan proyek penutup." },
  { href: "/kurikulum", icon: GraduationCap, title: "Kurikulum Lengkap", desc: "123 mata kuliah geografi-kebumian Indonesia dari S1 hingga pascasarjana, terstruktur dalam 11 divisi akademik." },
  { href: "/atlas", icon: Map, title: "Atlas Bumi", desc: "Peta riil berbasis tile resmi dengan metadata kartografis lengkap: sumber, skala, proyeksi, interpretasi, dan pertanyaan analitis." },
  { href: "/platform/lab", icon: FlaskConical, title: "Praktikum GIS", desc: "Lab QGIS terpandu: instalasi, data, CRS, buffer, overlay, DEM, komposit citra, hingga layout peta final." },
  { href: "/platform/data", icon: Database, title: "Data Explorer", desc: "Katalog dataset geospasial resmi: DEMNAS, Ina Geoportal, OSM, Landsat, Sentinel-2, BPS, BMKG, dengan lisensi dan sitasi." },
  { href: "/platform/proyek", icon: FolderGit2, title: "Proyek Terapan", desc: "Proyek geografis end-to-end dengan data riil, rubrik penilaian, dan pengumpulan yang terhubung ke portofolio." },
  { href: "/platform/tantangan", icon: Trophy, title: "Terra Challenge", desc: "Tantangan geografis berkala untuk komunitas: dari akses fasilitas kesehatan sampai audit OpenStreetMap." },
  { href: "/platform/ai", icon: LineChart, title: "Terra AI", desc: "Enam mode asisten belajar yang digerakkan oleh materi terkurasi: tutor, panduan GIS, data, riset, mentor proyek, companion." },
];

const PROBLEM_POINTS = [
  { icon: Map, title: "Materi tercecer", desc: "Silabus, PDF, video, dan data tersebar tanpa benang merah menuju kompetensi." },
  { icon: Target, title: "Tahu tombol, tidak tahu alasan", desc: "Menguasai QGIS tanpa memahami mengapa metode itu tepat untuk masalahnya." },
  { icon: Users, title: "Kesenjangan fasilitas", desc: "Tidak semua kampus punya laboratorium GIS lengkap atau koneksi internet stabil." },
  { icon: FolderGit2, title: "Tidak ada portofolio", desc: "Lulus tanpa bukti kerja spasial yang bisa ditunjukkan ke pemberi kerja." },
];

const PATHWAYS_PREVIEW = [
  { id: "gisf", title: "Dasar-dasar GIS", desc: "10 modul dari berpikir geografis sampai proyek terapan", hours: 42 },
  { id: "carto", title: "Kartografi dan Desain Peta", desc: "Simbologi, tipografi, komposisi publikasi", hours: 18 },
  { id: "rsf", title: "Fondasi Penginderaan Jauh", desc: "Spektrum, sensor, interpretasi citra", hours: 16 },
  { id: "webgis", title: "Fondasi WebGIS", desc: "Tile, GeoJSON, MapLibre, performa", hours: 18 },
];

export default function LandingPage() {
  return (
    <div className="flex flex-col min-h-screen">
      {/* Header */}
      <header className="sticky top-0 z-40 border-b border-border/70 bg-background/85 backdrop-blur supports-[backdrop-filter]:bg-background/70">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 h-16 flex items-center justify-between gap-4">
          <Link href="/" className="flex items-center gap-2.5">
            <TerraMark />
            <div className="leading-tight">
              <div className="font-display text-lg">Terra OS</div>
              <div className="font-tech text-[10px] uppercase tracking-widest text-muted-foreground">geospatial learning platform</div>
            </div>
          </Link>
          <nav aria-label="Navigasi utama" className="hidden md:flex items-center gap-1 text-sm text-muted-foreground">
            <Link href="/kurikulum" className="rounded-md px-2.5 py-2 hover:bg-accent/60 hover:text-foreground transition-colors">Kurikulum</Link>
            <Link href="/platform/program" className="rounded-md px-2.5 py-2 hover:bg-accent/60 hover:text-foreground transition-colors">Jalur Belajar</Link>
            <Link href="/atlas" className="rounded-md px-2.5 py-2 hover:bg-accent/60 hover:text-foreground transition-colors">Atlas</Link>
            <Link href="/platform/data" className="rounded-md px-2.5 py-2 hover:bg-accent/60 hover:text-foreground transition-colors">Data</Link>
            <Link href="/glosarium" className="rounded-md px-2.5 py-2 hover:bg-accent/60 hover:text-foreground transition-colors">Glosarium</Link>
          </nav>
          <div className="flex items-center gap-2">
            <Button asChild variant="ghost" size="sm" className="hidden sm:inline-flex">
              <Link href="/masuk">Masuk</Link>
            </Button>
            <Button asChild size="sm" className="bg-forest-core hover:bg-forest-deep dark:bg-primary dark:hover:bg-primary/90 text-primary-foreground">
              <Link href="/daftar">Mulai Belajar</Link>
            </Button>
          </div>
        </div>
      </header>

      <main className="flex-1">
        {/* Hero */}
        <section className="relative overflow-hidden border-b border-border">
          <div className="absolute inset-0 bg-contours" aria-hidden="true" />
          <div className="absolute inset-0 bg-gradient-to-b from-sage-mist/60 via-transparent to-transparent dark:from-secondary/25" aria-hidden="true" />
          <div className="absolute -top-28 right-[-6rem] h-96 w-96 rounded-full bg-contour-sand/25 blur-3xl dark:bg-field-ochre/10" aria-hidden="true" />
          <div className="absolute inset-0 bg-noise opacity-[0.04] dark:opacity-[0.06]" aria-hidden="true" />
          <div className="relative mx-auto max-w-6xl px-4 sm:px-6 py-20 md:py-28">
            <div className="max-w-3xl">
              <div className="animate-in fade-in slide-in-from-bottom-2 duration-700 fill-mode-both">
                <span className="inline-flex items-center gap-2.5 rounded-full border border-border bg-card/70 px-3.5 py-1.5 font-tech text-[11px] uppercase tracking-[0.22em] text-muted-foreground backdrop-blur">
                  <span className="relative flex h-1.5 w-1.5" aria-hidden="true">
                    <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-moss opacity-60" />
                    <span className="relative inline-flex h-1.5 w-1.5 rounded-full bg-moss" />
                  </span>
                  Platform Belajar Geospasial Indonesia
                </span>
              </div>
              <h1 className="mt-6 font-display text-4xl sm:text-5xl md:text-6xl leading-[1.08] text-balance animate-in fade-in slide-in-from-bottom-3 duration-700 delay-75 fill-mode-both">
                Geografi tidak berhenti di <em className="text-primary">ruang kelas</em>.
              </h1>
              <p className="mt-6 text-lg text-muted-foreground leading-relaxed max-w-2xl animate-in fade-in slide-in-from-bottom-3 duration-700 delay-100 fill-mode-both">
                Terra OS menghubungkan pengetahuan geografis, alat geospasial, data riil, praktik terpandu,
                dan proyek nyata menjadi satu lingkungan belajar yang dapat diakses mahasiswa di seluruh Indonesia,
                dari kampus besar sampai daerah dengan koneksi terbatas.
              </p>
              <div className="mt-8 flex flex-wrap gap-3 animate-in fade-in slide-in-from-bottom-3 duration-700 delay-150 fill-mode-both">
                <Button asChild size="lg" className="bg-forest-core hover:bg-forest-deep dark:bg-primary dark:hover:bg-primary/90 text-primary-foreground h-12 px-6 shadow-sm">
                  <Link href="/daftar">Jelajahi Terra OS <ArrowRight className="ml-2 h-4 w-4" /></Link>
                </Button>
                <Button asChild size="lg" variant="outline" className="h-12 px-6 bg-card">
                  <Link href="/platform/program">Jelajahi Jalur Belajar</Link>
                </Button>
              </div>
              <div className="mt-6 flex items-center gap-2 font-tech text-[11px] text-muted-foreground animate-in fade-in duration-700 delay-200 fill-mode-both">
                <Compass className="h-3.5 w-3.5 text-moss dark:text-chart-4" aria-hidden="true" />
                <span>6°10&apos;S 106°49&apos;E, Jakarta, Indonesia | utara pada peta, selalu</span>
              </div>
            </div>
          </div>
        </section>

        {/* Problem */}
        <section className="border-b border-border bg-paper-white dark:bg-card">
          <div className="mx-auto max-w-6xl px-4 sm:px-6 py-16">
            <div className="h-px w-10 bg-field-ochre" aria-hidden="true" />
            <h2 className="mt-4 font-display text-3xl sm:text-4xl text-balance">Masalah yang kami hadapi bersama</h2>
            <p className="mt-3 text-muted-foreground max-w-2xl">
              Mahasiswa geografi dan geospasial Indonesia menghadapi fragmentasi yang sama di hampir semua kampus.
              Terra OS dirancang untuk menutup jurang-jurang ini.
            </p>
            <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
              {PROBLEM_POINTS.map((p) => (
                <div key={p.title} className="hover-lift rounded-2xl border border-border bg-background p-5">
                  <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-accent text-primary dark:text-chart-4">
                    <p.icon className="h-4 w-4" aria-hidden="true" />
                  </div>
                  <h3 className="mt-3 font-semibold">{p.title}</h3>
                  <p className="mt-1.5 text-sm text-muted-foreground leading-relaxed">{p.desc}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* Stats */}
        <section className="border-b border-border bg-sage-mist/40 dark:bg-secondary/30">
          <div className="mx-auto max-w-6xl px-4 sm:px-6 py-12">
            <div className="grid grid-cols-2 gap-4 md:grid-cols-3 lg:grid-cols-6">
              {STATS.map((s) => (
                <div key={s.label} className="hover-lift rounded-xl border border-border bg-background p-4 text-center">
                  <s.icon className="mx-auto h-4 w-4 text-mineral-blue" />
                  <div className="mt-2 font-display text-2xl">{s.value}</div>
                  <div className="mt-1 text-xs text-muted-foreground leading-snug">{s.label}</div>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* What Terra OS offers */}
        <section className="border-b border-border">
          <div className="mx-auto max-w-6xl px-4 sm:px-6 py-16">
            <div className="h-px w-10 bg-field-ochre" aria-hidden="true" />
            <h2 className="mt-4 font-display text-3xl sm:text-4xl text-balance">Apa yang ditawarkan Terra OS</h2>
            <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
              {AREAS.map((a) => (
                <Link key={a.href} href={a.href} className="group hover-lift rounded-2xl border border-border bg-card p-5 hover:border-moss/60">
                  <div className="flex items-center justify-between">
                    <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-accent text-primary dark:text-chart-4">
                      <a.icon className="h-4 w-4" aria-hidden="true" />
                    </div>
                    <ArrowRight className="h-4 w-4 -translate-x-1 text-muted-foreground opacity-0 transition-all duration-200 group-hover:translate-x-0 group-hover:opacity-100" aria-hidden="true" />
                  </div>
                  <h3 className="mt-3 font-semibold">{a.title}</h3>
                  <p className="mt-1.5 text-sm text-muted-foreground leading-relaxed">{a.desc}</p>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* Pathways preview */}
        <section className="border-b border-border bg-paper-white dark:bg-card">
          <div className="mx-auto max-w-6xl px-4 sm:px-6 py-16">
            <div className="h-px w-10 bg-field-ochre" aria-hidden="true" />
            <div className="mt-4 flex flex-wrap items-end justify-between gap-4">
              <div>
                <h2 className="font-display text-3xl sm:text-4xl text-balance">Jalur belajar yang disusun sebagai kompetensi</h2>
                <p className="mt-2 text-muted-foreground max-w-2xl">Setiap jalur menghubungkan pengetahuan, latihan, assessment, dan proyek. Tidak ada jalur yang berhenti pada daftar judul.</p>
              </div>
              <Button asChild variant="outline" className="bg-card">
                <Link href="/platform/program">Semua jalur <ArrowRight className="ml-2 h-4 w-4" /></Link>
              </Button>
            </div>
            <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
              {PATHWAYS_PREVIEW.map((p) => (
                <Link key={p.id} href={`/platform/program/${p.id}`} className="group hover-lift rounded-2xl border border-border bg-background p-5 hover:border-mineral-blue/60">
                  <Badge variant="secondary" className="font-tech text-[10px]"><Clock className="mr-1 h-3 w-3" aria-hidden="true" />{p.hours} jam perkiraan</Badge>
                  <h3 className="mt-3 font-semibold">{p.title}</h3>
                  <p className="mt-1.5 text-sm text-muted-foreground">{p.desc}</p>
                  <div className="mt-3 flex items-center gap-1 text-xs font-medium text-mineral-blue dark:text-chart-2">
                    Lihat jalur
                    <ArrowRight className="h-3.5 w-3.5 -translate-x-1 opacity-0 transition-all duration-200 group-hover:translate-x-0 group-hover:opacity-100" aria-hidden="true" />
                  </div>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* Data & geographic resources */}
        <section className="border-b border-border bg-sage-mist/30 dark:bg-secondary/20">
          <div className="mx-auto max-w-6xl px-4 sm:px-6 py-16">
            <div className="h-px w-10 bg-field-ochre" aria-hidden="true" />
            <h2 className="mt-4 font-display text-3xl sm:text-4xl text-balance">Data dan sumber geografis yang jujur</h2>
            <p className="mt-3 text-muted-foreground max-w-3xl">
              Setiap dataset di Data Explorer membawa metadata lengkap: penyedia, cakupan, resolusi, format, lisensi,
              tanggal verifikasi, dan sitasi. Tidak ada dataset fiktif. Tidak ada klaim tanpa bukti.
            </p>
            <div className="mt-8 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
              {[
                { icon: Mountain, name: "DEMNAS (BIG)", desc: "Model elevasi nasional 8,1 m" },
                { icon: Globe2, name: "Ina Geoportal (BIG)", desc: "Gerbang data geospasial tematik Indonesia" },
                { icon: Satellite, name: "Sentinel-2 (Copernicus)", desc: "Citra multispektral 10 m, revisit 5 hari" },
                { icon: Layers, name: "Landsat 8/9 (USGS/NASA)", desc: "Arsip 30 m sejak 1972" },
                { icon: Map, name: "OpenStreetMap", desc: "Peta kolaboratif ODbL" },
                { icon: Droplets, name: "BMKG", desc: "Data iklim, gempa, peringatan dini" },
                { icon: TreePine, name: "ESA WorldCover", desc: "Tutupan lahan global 10 m" },
                { icon: Users, name: "BPS SP2020", desc: "Data kependudukan resmi" },
                { icon: BookOpen, name: "Natural Earth", desc: "Referensi dunia skala kecil" },
              ].map((d) => (
                <div key={d.name} className="hover-lift flex items-start gap-3 rounded-xl border border-border bg-background p-4 hover:border-earth-clay/50">
                  <d.icon className="mt-0.5 h-4 w-4 shrink-0 text-earth-clay dark:text-chart-5" aria-hidden="true" />
                  <div>
                    <div className="font-medium text-sm">{d.name}</div>
                    <div className="text-xs text-muted-foreground">{d.desc}</div>
                  </div>
                </div>
              ))}
            </div>
            <div className="mt-6">
              <Button asChild variant="outline" className="bg-card">
                <Link href="/platform/data">Buka Data Explorer <ArrowRight className="ml-2 h-4 w-4" /></Link>
              </Button>
            </div>
          </div>
        </section>

        {/* Capability & portfolio */}
        <section className="border-b border-border">
          <div className="mx-auto max-w-6xl px-4 sm:px-6 py-16">
            <div className="grid gap-10 lg:grid-cols-2 items-center">
              <div>
                <div className="h-px w-10 bg-field-ochre" aria-hidden="true" />
                <h2 className="mt-4 font-display text-3xl sm:text-4xl text-balance">Dari belajar menuju bukti kemampuan</h2>
                <p className="mt-3 text-muted-foreground leading-relaxed">
                  Kompetensi di Terra OS berpindah status hanya lewat bukti nyata: membaca pelajaran, menyelesaikan
                  praktikum, lulus assessment, dan mengumpulkan proyek. Portofolio Anda merekam semua bukti itu
                  dengan visibilitas yang Anda kendalikan.
                </p>
                <ul className="mt-6 space-y-3 text-sm">
                  {["Lima status kompetensi yang transparan: belum mulai, sedang belajar, sudah dipraktikkan, sudah dinilai, terbukti",
                    "Diagnostik celah pengetahuan yang merekomendasikan pelajaran prasyarat",
                    "Portofolio pribadi dengan bukti proyek, peta, dan analisis",
                    "Peluang terkurasi: magang, beasiswa, komunitas pemetaan"].map((li) => (
                    <li key={li} className="flex gap-2.5"><span className="mt-1 h-1.5 w-1.5 rounded-full bg-field-ochre shrink-0" />{li}</li>
                  ))}
                </ul>
              </div>
              <div className="hover-lift rounded-2xl border border-border bg-card bg-graticule p-6 font-tech text-xs leading-relaxed shadow-sm">
                <div className="text-muted-foreground">{"/".repeat(2)} contoh rekam jejak kompetensi</div>
                <div className="mt-3 space-y-1.5">
                  <div><span className="text-mineral-blue">kompetensi:</span> analisis-spasial <span className="text-field-ochre">[terbukti]</span></div>
                  <div><span className="text-muted-foreground">bukti:</span> proyek/terrain-slope lulus rubrik 2025-11</div>
                  <div><span className="text-mineral-blue">kompetensi:</span> kartografi <span className="text-moss">[sudah dipraktikkan]</span></div>
                  <div><span className="text-muted-foreground">bukti:</span> lab/qgis-09-maplayout selesai</div>
                  <div><span className="text-mineral-blue">kompetensi:</span> penginderaan-jauh <span className="text-muted-foreground">[sedang belajar]</span></div>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Why Terra OS exists */}
        <section className="border-b border-border bg-sage-mist/40 dark:bg-secondary/30">
          <div className="mx-auto max-w-3xl px-4 sm:px-6 py-16 text-center">
            <div className="mx-auto h-px w-10 bg-field-ochre" aria-hidden="true" />
            <h2 className="mt-4 font-display text-3xl sm:text-4xl text-balance">Mengapa Terra OS ada</h2>
            <p className="mt-4 text-lg leading-relaxed text-muted-foreground">
              Kemampuan geospasial tidak boleh dibatasi oleh universitas tempat belajar, lokasi kelahiran,
              kondisi keuangan, atau akses ke laboratorium yang lengkap. Inti belajar di Terra OS adalah
              mengajarkan cara berpikir GIS, bukan sekadar klik tombol.
            </p>
          </div>
        </section>

        {/* CTA */}
        <section className="relative overflow-hidden border-b border-border">
          <div className="absolute inset-0 bg-contours opacity-70" aria-hidden="true" />
          <div className="relative mx-auto max-w-6xl px-4 sm:px-6 py-16 text-center">
            <div className="mx-auto h-px w-10 bg-field-ochre" aria-hidden="true" />
            <h2 className="mt-4 font-display text-3xl sm:text-4xl text-balance">Mulai dari fondasi hari ini</h2>
            <p className="mt-3 text-muted-foreground">Registrasi gratis. Jalur inti gratis. Belajar dari data resmi.</p>
            <div className="mt-6 flex flex-wrap justify-center gap-3">
              <Button asChild size="lg" className="bg-forest-core hover:bg-forest-deep dark:bg-primary dark:hover:bg-primary/90 text-primary-foreground h-12 px-8 shadow-sm">
                <Link href="/daftar">Daftar Sekarang</Link>
              </Button>
              <Button asChild size="lg" variant="outline" className="h-12 px-8 bg-card">
                <Link href="/kurikulum">Lihat Kurikulum Lengkap</Link>
              </Button>
            </div>
          </div>
        </section>
      </main>

      <footer className="mt-auto border-t border-border/80 bg-paper-white dark:bg-card">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 py-10 lg:py-12">
          <div className="grid grid-cols-2 gap-x-6 gap-y-10 md:grid-cols-4 text-sm">
            <div className="col-span-2 md:col-span-1">
              <div className="flex items-center gap-2">
                <TerraMark small />
                <span className="font-display">Terra OS</span>
              </div>
              <p className="mt-3 text-muted-foreground leading-relaxed">
                Platform belajar geospasial untuk Indonesia. Dari silabus universitas menuju kompetensi nyata.
              </p>
            </div>
            <nav aria-label="Tautan belajar">
              <h3 className="mb-3 font-tech text-[11px] uppercase tracking-[0.18em]">Belajar</h3>
              <ul className="space-y-0.5 text-muted-foreground">
                <li><Link href="/kurikulum" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Kurikulum Lengkap</Link></li>
                <li><Link href="/platform/program" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Jalur Belajar</Link></li>
                <li><Link href="/atlas" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Atlas Bumi</Link></li>
                <li><Link href="/glosarium" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Glosarium Ilmiah</Link></li>
              </ul>
            </nav>
            <nav aria-label="Tautan praktik">
              <h3 className="mb-3 font-tech text-[11px] uppercase tracking-[0.18em]">Praktik</h3>
              <ul className="space-y-0.5 text-muted-foreground">
                <li><Link href="/platform/lab" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Praktikum GIS</Link></li>
                <li><Link href="/platform/data" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Data Explorer</Link></li>
                <li><Link href="/platform/proyek" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Proyek</Link></li>
                <li><Link href="/visual" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Laboratorium Visual</Link></li>
              </ul>
            </nav>
            <nav aria-label="Tautan tentang">
              <h3 className="mb-3 font-tech text-[11px] uppercase tracking-[0.18em]">Tentang</h3>
              <ul className="space-y-0.5 text-muted-foreground">
                <li><Link href="/perpustakaan" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Perpustakaan Penelitian</Link></li>
                <li><Link href="/indonesia" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Geografi Indonesia</Link></li>
                <li><Link href="/platform/tantangan" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Terra Challenge</Link></li>
                <li><Link href="/masuk" className="inline-block rounded px-1 py-1.5 hover:text-foreground transition-colors">Masuk / Daftar</Link></li>
              </ul>
            </nav>
          </div>
          <div className="mt-10 border-t border-border/70 pt-5 flex flex-wrap items-center justify-between gap-3 font-tech text-[11px] text-muted-foreground">
            <span>Terra OS. Konten edukasi orisinal. Data peta berlisensi masing-masing penyedia (OSM ODbL, BIG, Copernicus, USGS).</span>
            <span>EPSG:4326 | WGS84</span>
          </div>
        </div>
      </footer>
    </div>
  );
}

