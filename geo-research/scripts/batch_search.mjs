import ZAI from 'z-ai-web-dev-sdk';
import fs from 'fs';

const QUERIES = [
  // Program-level searches per university
  { id: 'ugm', q: 'Fakultas Geografi UGM program studi sarjana kurikulum mata kuliah semester' },
  { id: 'ui', q: 'Universitas Indonesia Ilmu Geografi FMIPA kurikulum mata kuliah sarjana' },
  { id: 'uny', q: 'Pendidikan Geografi UNY Universitas Negeri Yogyakarta kurikulum mata kuliah' },
  { id: 'upi', q: 'Pendidikan Geografi UPI Universitas Pendidikan Indonesia kurikulum mata kuliah' },
  { id: 'um', q: 'Pendidikan Geografi UM Universitas Negeri Malang kurikulum mata kuliah' },
  { id: 'unp', q: 'Pendidikan Geografi UNP Universitas Negeri Padang kurikulum mata kuliah' },
  { id: 'unnes', q: 'Pendidikan Geografi UNNES Universitas Negeri Semarang kurikulum mata kuliah' },
  { id: 'unhas', q: 'Geografi Universitas Hasanuddin program studi kurikulum fakultas' },
  { id: 'unm', q: 'Pendidikan Geografi Universitas Negeri Makassar kurikulum mata kuliah' },
  { id: 'usk', q: 'Geografi Universitas Syiah Kuala FMIPA kurikulum mata kuliah' },
  { id: 'ulm', q: 'Pendidikan Geografi Universitas Lambung Mangkurat kurikulum' },
  { id: 'unesa', q: 'Pendidikan Geografi UNESA Universitas Negeri Surabaya kurikulum mata kuliah' },
  // Additional universities
  { id: 'unpad', q: 'Geografi Universitas Padjadjaran FISIP program studi kurikulum' },
  { id: 'unri', q: 'Geografi Universitas Riau FMIPA kurikulum mata kuliah' },
  { id: 'unesa-geografi', q: 'Universitas Negeri Surabaya S1 Geografi prodi FIS' },
  { id: 'unsrat', q: 'Geografi Universitas Sam Ratulangi FMIPA program studi' },
  { id: 'untan', q: 'Pendidikan Geografi Universitas Tanjungpura kurikulum' },
  { id: 'utm', q: 'Geografi Universitas Trunojoyo Madura program studi kurikulum' },
  { id: 'uho', q: 'Pendidikan Geografi Universitas Halu Oleo kurikulum' },
  { id: 'uncen', q: 'Pendidikan Geografi Universitas Cenderawasih kurikulum' },
  { id: 'ut', q: 'Universitas Terbuka Pendidikan Geografi S1 kurikulum' },
  { id: 'its', q: 'Teknik Geomatika ITS kurikulum mata kuliah' },
  { id: 'ugm-geomatika', q: 'Teknik Geomatika UGM kurikulum mata kuliah semester' },
  { id: 'ipb', q: 'IPB Geofisika dan Ilmu Tanah program studi geografi terapan' },
  // Pedoman akademik / RPS
  { id: 'pedoman', q: 'buku pedoman akademik fakultas geografi PDF kurikulum SKS' },
  { id: 'rps', q: 'Rencana Pembelajaran Semester Geografi RPS PDF capaian pembelajaran' },
  { id: 'cpl', q: 'capaian pembelajaran lulusan Sarjana Geografi KKNI CPL prodi' },
  { id: 'pdf-ugm', q: 'kurikulum ilmu geografi UGM PDF silabus buku pedoman' },
  { id: 'pdf-uny', q: 'buku pedoman akademik FIS UNY pendidikan geografi PDF' },
  { id: 'pdf-upi', q: 'buku pedoman akademik pendidikan geografi UPI PDF kurikulum' },
  // Postgraduate
  { id: 's2-ugm', q: 'Magister Ilmu Geografi UGM kurikulum mata kuliah program studi' },
  { id: 's2-ui', q: 'Magister Ilmu Geografi UI program studi kurikulum' },
  { id: 's2-upi', q: 'Magister Pendidikan Geografi UPI kurikulum' },
  { id: 's3', q: 'doktor ilmu geografi program doktor geografi Indonesia universitas' },
  // Subject-related
  { id: 'karst', q: 'Karstologi UGM mata kuliah karst Indonesia studi' },
  { id: 'geomatika-untan', q: 'Teknologi Pendidikan? Geomatika Untan Universitas Tanjungpura teknik geomatika' },
  { id: 'akreditasi', q: 'akreditasi program studi geografi BAN-PT unggul fakultas' },
  { id: 'mkt', q: 'Mata Kuliah Wajib Umum Pancasila Bahasa Indonesia mahasiswa S1 kurikulum nasional' },
];

async function main() {
  const zai = await ZAI.create();
  const results = {};
  let done = 0;
  const CONCURRENCY = 4;

  async function worker(queue) {
    while (queue.length) {
      const item = queue.shift();
      try {
        const res = await zai.functions.invoke('web_search', { query: item.q, num: 8 });
        results[item.id] = { query: item.q, results: res };
        console.log(`[${++done}/${QUERIES.length}] OK: ${item.id} (${Array.isArray(res) ? res.length : 0} hits)`);
      } catch (e) {
        results[item.id] = { query: item.q, error: e.message, results: [] };
        console.log(`[${++done}/${QUERIES.length}] FAIL: ${item.id} - ${e.message}`);
      }
    }
  }

  const queue = [...QUERIES];
  await Promise.all(Array.from({ length: CONCURRENCY }, () => worker(queue)));
  fs.writeFileSync('/home/z/my-project/geo-research/research/search_results.json', JSON.stringify(results, null, 2));
  console.log('Saved to research/search_results.json');
}

main().catch(e => { console.error('FATAL', e); process.exit(1); });
