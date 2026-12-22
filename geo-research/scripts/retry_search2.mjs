import ZAI from 'z-ai-web-dev-sdk';
import fs from 'fs';

const QUERIES = [
  { id: 'cpl', q: 'capaian pembelajaran lulusan Sarjana Geografi KKNI CPL prodi geografi' },
  { id: 'ipb', q: 'IPB program studi geografi terapan fakultas matematika' },
  { id: 'karst', q: 'Karstologi UGM mata kuliah karst Indonesia studi' },
  { id: 'pdf-ugm', q: 'kurikulum ilmu geografi UGM PDF silabus buku pedoman' },
  { id: 'pdf-uny', q: 'buku pedoman akademik FIS UNY pendidikan geografi PDF' },
  { id: 'pdf-upi', q: 'buku pedoman akademik pendidikan geografi UPI PDF kurikulum' },
  { id: 'pedoman', q: 'buku pedoman akademik fakultas geografi PDF kurikulum SKS' },
  { id: 'rps', q: 'Rencana Pembelajaran Semester Geografi RPS capaian pembelajaran' },
  { id: 's2-ugm', q: 'Magister Ilmu Geografi UGM kurikulum mata kuliah program studi' },
  { id: 's2-ui', q: 'Magister Ilmu Geografi UI program studi kurikulum' },
  { id: 's2-upi', q: 'Magister Pendidikan Geografi UPI kurikulum' },
  { id: 's3', q: 'program doktor ilmu geografi Indonesia universitas UGM UI' },
  { id: 'akreditasi', q: 'akreditasi program studi geografi BAN-PT fakultas' },
  { id: 'mkt', q: 'Mata Kuliah Wajib Umum Pancasila Bahasa Indonesia mahasiswa S1' },
];

async function main() {
  const path = '/home/z/my-project/geo-research/research/search_results.json';
  const existing = JSON.parse(fs.readFileSync(path, 'utf8'));
  const zai = await ZAI.create();
  const queue = QUERIES.filter(q => !existing[q.id] || !existing[q.id].results || existing[q.id].results.length === 0);
  console.log(`Retrying ${queue.length} queries, 1 at a time with 12s delays...`);
  let done = 0;
  for (const q of queue) {
    for (let attempt = 1; attempt <= 2; attempt++) {
      try {
        const res = await zai.functions.invoke('web_search', { query: q.q, num: 8 });
        existing[q.id] = { query: q.q, results: res };
        console.log(`[${++done}] OK: ${q.id} (${res.length} hits)`);
        break;
      } catch (e) {
        console.log(`[${done}] attempt ${attempt} FAIL: ${q.id} - ${e.message.slice(0, 60)}`);
        if (attempt === 2) existing[q.id] = { query: q.q, error: e.message, results: [] };
        await new Promise(r => setTimeout(r, 15000));
      }
    }
    fs.writeFileSync(path, JSON.stringify(existing, null, 2));
    await new Promise(r => setTimeout(r, 12000));
  }
  const okCount = Object.values(existing).filter(v => v.results && v.results.length > 0).length;
  console.log(`Done. ${okCount}/${Object.keys(existing).length} queries have results.`);
}

main().catch(e => { console.error('FATAL', e); process.exit(1); });
