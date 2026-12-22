import { getCurated } from "@/lib/content";
import { getSubjects } from "@/lib/content";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Trophy, Users, MapPin } from "lucide-react";
import type { Metadata } from "next";

export const metadata: Metadata = { title: "Komunitas" };

export default async function CommunityPage() {
  const { challenges } = getCurated<{ challenges: { id: string; title: string; context: string; criteria: string[] }[] }>("challenges")!;
  const subjects = getSubjects();

  return (
    <div className="space-y-6 max-w-5xl">
      <div>
        <div className="font-tech text-[11px] uppercase tracking-[0.2em] text-muted-foreground">komunitas belajar</div>
        <h1 className="mt-1.5 font-display text-3xl">Komunitas Terra OS</h1>
        <p className="mt-2 text-muted-foreground max-w-3xl">
          Fase awal komunitas berfokus pada kolaborasi belajar: tantangan bersama, showcase karya, dan referensi komunitas
          pemetaan Indonesia. Jejaring sosial kompleks dibangun setelah infrastruktur belajar berjalan solid.
        </p>
      </div>

      <div className="grid gap-4 md:grid-cols-3">
        <Card>
          <CardHeader className="pb-2"><CardTitle className="text-base flex items-center gap-2"><Trophy className="h-4 w-4 text-field-ochre" /> Tantangan aktif</CardTitle></CardHeader>
          <CardContent>
            <ul className="space-y-2 text-sm">
              {challenges.map((c) => (
                <li key={c.id}><a href="/platform/tantangan" className="hover:text-forest-core hover:underline">{c.title}</a></li>
              ))}
            </ul>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2"><CardTitle className="text-base flex items-center gap-2"><Users className="h-4 w-4 text-mineral-blue" /> Komunitas eksternal</CardTitle></CardHeader>
          <CardContent className="text-sm text-muted-foreground space-y-2">
            <p>Komunitas OpenStreetMap Indonesia: mapathon, pelatihan, dan validasi data.</p>
            <a href="https://www.openstreetmap.id/" target="_blank" rel="noreferrer" className="font-medium text-forest-core hover:underline">openstreetmap.id</a>
            <p>QGIS Indonesia dan OSGeo-ID: forum praktik GIS open source.</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2"><CardTitle className="text-base flex items-center gap-2"><MapPin className="h-4 w-4 text-earth-clay" /> Cakupan belajar</CardTitle></CardHeader>
          <CardContent className="text-sm text-muted-foreground space-y-2">
            <p>Kurikulum {subjects.length} mata kuliah lintas 11 divisi dirancang untuk mahasiswa seluruh provinsi Indonesia.</p>
            <div className="flex flex-wrap gap-1.5">
              {["Sumatra", "Jawa", "Kalimantan", "Sulawesi", "Papua", "Bali-NT", "Maluku"].map((r) => (
                <Badge key={r} variant="outline" className="font-tech text-[10px]">{r}</Badge>
              ))}
            </div>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader><CardTitle className="text-lg">Etika komunitas</CardTitle></CardHeader>
        <CardContent className="text-sm text-muted-foreground space-y-2 leading-relaxed">
          <p>Karya yang dikirim adalah milik Anda dan harus orisinal; atribusi data wajib (lisensi OSM ODbL, BIG, Copernicus, USGS sesuai sumber).</p>
          <p>Diskusi ilmiah yang sehat: kritik metode, bukan orang. Klaim tanpa bukti akan diminta tanggung jawabnya.</p>
          <p>Data pribadi pengguna tidak dibagikan; karya publik hanya tampil dengan izin pemiliknya.</p>
        </CardContent>
      </Card>
    </div>
  );
}
