// Notlardaki ölçütlere göre amiral kurs denetimi (docs/kurs-degerlendirme.md).
// node scripts/audit.mjs          → bütün kurslar, en çok sorunu olan önce
// node scripts/audit.mjs drift    → tek kursun kart kart dökümü
import { readFileSync, readdirSync } from 'fs';
const dir = new URL('../courses/', import.meta.url), only = process.argv[2];
const LONG = 260, Q = new Set(['mcq', 'tf', 'match', 'order', 'estimate', 'guess']);
const rows = [];
for (const f of readdirSync(dir).filter(f => f.endsWith('.json'))) {
  const c = JSON.parse(readFileSync(new URL(f, dir), 'utf8'));
  if (!c.flag || (only && c.id !== only)) continue;
  const r = { id: c.id, info: 0, vis: 0, long: 0, chain: 0, short: 0, firstQ: 0, steps: 0, ex: 0 };
  for (const l of c.units.flatMap(u => u.lessons)) {
    if (l.steps.length < 4) r.short++;
    if (Q.has(l.steps[0].t)) r.firstQ++;
    l.steps.forEach((s, i) => {
      r.steps++;
      if (!Q.has(s.t) && s.t !== 'info' && s.t !== 'mission') r.ex++;
      if (i && Q.has(s.t) && Q.has(l.steps[i - 1].t)) r.chain++;
      if (s.t !== 'info') return;
      r.info++; if (s.w) r.vis++; if (s.b.length > LONG) r.long++;
      if (only) console.log(`${l.id}#${i + 1}\t${s.w ? 'görsel' : '-----'}\t${s.b.length}\t${s.h}`);
    });
  }
  r.score = (r.info - r.vis) + r.long * 2 + r.chain * 2 + r.short * 3 + r.firstQ * 2;
  rows.push(r);
}
if (!only) {
  rows.sort((a, b) => b.score - a.score);
  console.log('kurs\tadım\talıştırma%\tkart\tgörselsiz\tuzun\tsoru-zinciri\tkısa-ders\tsoruyla-başlayan\tpuan');
  for (const r of rows) console.log([r.id, r.steps, Math.round(r.ex / r.steps * 100), r.info, r.info - r.vis, r.long, r.chain, r.short, r.firstQ, r.score].join('\t'));
  const t = k => rows.reduce((a, r) => a + r[k], 0);
  console.log(`\nToplam: ${t('info')} kart, ${t('info') - t('vis')} görselsiz, ${t('long')} uzun, ${t('chain')} soru zinciri, ${t('short')} kısa ders, ${t('firstQ')} soruyla başlayan ders.`);
}
