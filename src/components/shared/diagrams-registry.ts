/**
 * LABORATORIUM VISUAL: original scientific SVG diagrams.
 * These are ILLUSTRATIVE DIAGRAMS (not real data observations). Each diagram
 * carries a provenance note. They teach structure and process.
 */
export type DiagramId =
  | "hydrological-cycle" | "rock-cycle" | "plate-tectonics" | "earth-structure"
  | "soil-profile" | "atmospheric-circulation" | "river-system" | "coastal-processes"
  | "gis-workflow" | "rs-workflow";

type Diagram = {
  id: DiagramId; title: string; caption: string;
  provenance: string; questions: string[];
};

export const DIAGRAMS: Diagram[] = [
  { id: "hydrological-cycle", title: "Siklus Hidrologi", caption: "Perputaran air antar samudra, atmosfer, dan darat: evaporasi, kondensasi, presipitasi, run-off, infiltrasi. Konteks Indonesia: skala perputaran tinggi pada iklim tropis maritim dengan ITCZ aktif.", provenance: "Diagram ilustratif orisinal Terra OS (bukan pengukuran data riil).", questions: ["Dalam skema ini, di mana proses yang paling dipengaruhi deforestasi?", "Bagaimana alih fungsi lahan mengubah rasio infiltrasi dan run-off di DAS?"] },
  { id: "rock-cycle", title: "Siklus Batuan", caption: "Transformasi magma, batuan beku, sedimen-sedimen, metamorf dan kembali melebur: busur vulkanik Indonesia adalah pabrik batuan beku aktif sedangkan pegunungan lipatan menghasilkan batuan metamorf.", provenance: "Diagram ilustratif orisinal Terra OS.", questions: ["Di mana pada diagram ini batuan karbonat karst Gunung Sewu berada?", "Apa jalur metamorfisme pada konteks subduksi Jawa?"] },
  { id: "plate-tectonics", title: "Tektonik Lempeng: Zona Subduksi", caption: "Lempeng samudra menelusup (subduksi) di bawah lempeng kontinental: palung, busur vulkanik, dan gempa dangkal-sedalam. Palung Sunda dan busur Sunda di Indonesia adalah contoh klasiknya.", provenance: "Diagram konseptual orisinal Terra OS; geometri digeneralisasi untuk pengajaran.", questions: ["Mengapa gempa dalam muncul menjauhi palung?", "Apa hubungan jarak palung-vulkan dengan geometri bidang Benioff?"] },
  { id: "earth-structure", title: "Struktur Internal Bumi", caption: "Kerak, mantel (litosfer-astenosfer-mesosfer), inti luar cair, inti dalam padat; sumber energi tektonik dan medan magnet berasal dari dinamika lapisan ini.", provenance: "Diagram ilustratif orisinal Terra OS; ketebalan digeneralisasi.", questions: ["Mengapa astenosfer penting bagi pergerakan lempeng?", "Bagaimana inti luar cair menghasilkan medan magnet?"] },
  { id: "soil-profile", title: "Profil Tanah (Horizon)", caption: "Horizon O, A, E, B, C, R: distribusi bahan organik, eluviasi, akumulasi liat dan oksida; tanah andosol vulkanik Indonesia berkembang dari materi abu yang berbeda profilnya dari tanah gambut pesisir.", provenance: "Diagram ilustratif orisinal Terra OS.", questions: ["Di horizon mana proses eluviasi paling kuat?", "Apa perbedaan profil andosol vs podzolik?"] },
  { id: "atmospheric-circulation", title: "Sirkulasi Atmosfer Global", caption: "Sel Hadley, Ferrel, dan Polar dengan ITCZ pada ekuator dan tekana subtropis; posisi Indonesia pada ITCZ menjelaskan curah hujan tinggi dan musim monsun Asia-Australia.", provenance: "Diagram konseptual orisinal Terra OS.", questions: ["Mengapa daerah 20-30 derajat cenderung gersang?", "Bagaimana pergeseran ITCZ menjelaskan musim di Indonesia?"] },
  { id: "river-system", title: "Sistem Aliran Sungai dan DAS", caption: "Anatomi DAS: zona hulu (produksi), tengah (transfer), hilir (akumulasi); pola aliran dendritik, trelis, dan radial; konsep ini dasar pengelolaan DAS terpadu di Indonesia.", provenance: "Diagram ilustratif orisinal Terra OS.", questions: ["Mengapa intervensi di hulu memengaruhi hilir?", "Bagaimana pola aliran mencerminkan struktur geologi?"] },
  { id: "coastal-processes", title: "Proses Pesisir", caption: "Interaksi gelombang, arus, pasang surut: erosi tebing, transportasi sepanjang pantai (longshore drift), akumulasi di muara dan pembentukan tanggul pasir; relevan bagi mangrove dan tambak pesisir timur Sumatra.", provenance: "Diagram ilustratif orisinal Terra OS.", questions: ["Di mana akumulasi dominan terhadap erosi?", "Bagaimana konstruksi pelabuhan mengubah pola sedimentasi?"] },
  { id: "gis-workflow", title: "Alur Kerja Analisis GIS", caption: "Dari perumusan masalah, perolehan data, pembersihan, analisis, validasi, hingga produk dan diseminasi; tahap data menyerap sebagian besar waktu kerja profesional.", provenance: "Diagram alur kerja orisinal Terra OS.", questions: ["Pada tahap mana kesalahan CRS paling sering masuk?", "Mengapa validasi sebelum diseminasi wajib?"] },
  { id: "rs-workflow", title: "Alur Kerja Penginderaan Jauh", caption: "Dari sumber energi, atmosfer, objek, sensor, sampai pengolahan dan interpretasi; titik terlemah biasanya atmosfer (awan tropis) dan validasi lapangan.", provenance: "Diagram alur kerja orisinal Terra OS.", questions: ["Mengapa citra radar unggul pada musim hujan tropis?", "Apa fungsi baseline sebelum-kejadian?"] },
];
