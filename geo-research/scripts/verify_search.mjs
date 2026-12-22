import ZAI from 'z-ai-web-dev-sdk';
import fs from 'fs';

const QUERIES = [
  { id: 'unpad2', q: 'geografi unpad program studi FISIP Universitas Padjadjaran S1' },
  { id: 'unhas2', q: 'program studi geografi Unhas FMIPA universitas hasanuddin S1' },
  { id: 'utm2', q: 'program studi geografi Universitas Trunojoyo Madura S1 fakultas' },
  { id: 'ut2', q: 'Universitas Terbuka S1 Pendidikan Geografi FKIP UT' },
  { id: 'usk2', q: 'Pendidikan Geografi USK FKIP Universitas Syiah Kuala kurikulum' },
  { id: 'unimed', q: 'Pendidikan Geografi Universitas Negeri Medan FKIP kurikulum' },
];

async function main() {
  const zai = await ZAI.create();
  const out = {};
  for (const q of QUERIES) {
    for (let a = 1; a <= 3; a++) {
      try {
        const res = await zai.functions.invoke('web_search', { query: q.q, num: 6 });
        out[q.id] = { query: q.q, results: res };
        console.log(`OK ${q.id} (${res.length})`);
        break;
      } catch (e) {
        console.log(`attempt ${a} FAIL ${q.id}: ${e.message.slice(0, 50)}`);
        out[q.id] = { query: q.q, results: [] };
        await new Promise(r => setTimeout(r, 15000));
      }
    }
    await new Promise(r => setTimeout(r, 8000));
    fs.writeFileSync('/home/z/my-project/geo-research/research/search_verify2.json', JSON.stringify(out, null, 2));
  }
  console.log('done');
}
main().catch(e => { console.error('FATAL', e); process.exit(1); });
