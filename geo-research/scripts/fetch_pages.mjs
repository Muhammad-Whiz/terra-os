import ZAI from 'z-ai-web-dev-sdk';
import fs from 'fs';

const PAGES = [
  { id: 'ui_s1', url: 'https://geografi.ui.ac.id/en/kurikulum-program-studi-sarjana-s1' },
  { id: 'unp_geografi', url: 'http://geografi.fis.unp.ac.id/index.php/kurikulum-geografi' },
  { id: 'unnes_geografi', url: 'https://unnes.ac.id/geografi-s1' },
  { id: 'unnes_pgeo', url: 'https://unnes.ac.id/pendidikan-geografi-s1' },
  { id: 'unesa_struktur', url: 'https://geo.fisipol.unesa.ac.id/page/struktur-kurikulum' },
  { id: 'ugm_pw', url: 'https://pw.geo.ugm.ac.id/kurikulum-s1' },
  { id: 'uho_kurikulum', url: 'https://fmipa.uho.ac.id/geografi/kurikulum' },
  { id: 'ulm_kurikulum', url: 'https://geografi.ulm.ac.id/kurikulum-2020-2' },
  { id: 'ung_kurikulum', url: 'https://geografi.fmipa.ung.ac.id' },
  { id: 'ugm_gel', url: 'https://gel.geo.ugm.ac.id/akademik/kurikulum' },
  { id: 'unm_geo', url: 'https://geo.fmipa.unm.ac.id/kurikulum' },
  { id: 'undana', url: 'https://geografi.undana.ac.id/struktur-kurikulum' },
];

async function main() {
  const zai = await ZAI.create();
  const out = {};
  for (const p of PAGES) {
    try {
      const res = await zai.functions.invoke('page_reader', { url: p.url });
      const html = res?.data?.html || '';
      const title = res?.data?.title || '';
      // strip html tags crudely for text storage
      const text = html
        .replace(/<script[\s\S]*?<\/script>/gi, '')
        .replace(/<style[\s\S]*?<\/style>/gi, '')
        .replace(/<[^>]+>/g, ' ')
        .replace(/&nbsp;/g, ' ')
        .replace(/&amp;/g, '&')
        .replace(/\s+/g, ' ')
        .trim();
      out[p.id] = { url: p.url, title, text: text.slice(0, 15000) };
      console.log(`OK ${p.id}: ${title} (${text.length} chars)`);
    } catch (e) {
      out[p.id] = { url: p.url, error: e.message };
      console.log(`FAIL ${p.id}: ${e.message.slice(0, 80)}`);
    }
    await new Promise(r => setTimeout(r, 4000));
    fs.writeFileSync('/home/z/my-project/geo-research/research/page_fetches.json', JSON.stringify(out, null, 2));
  }
  console.log('Done.');
}
main().catch(e => { console.error('FATAL', e); process.exit(1); });
