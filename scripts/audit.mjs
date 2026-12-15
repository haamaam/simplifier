// Öğretim şeması v2 denetimi: anlatım kartlarında görsel oranı ve yoğunluk.
// node scripts/audit.mjs            → bütün amiral kurslar, en kötü önce
// node scripts/audit.mjs drift      → tek kursun kart kart dökümü
import { readFileSync, readdirSync } from 'fs';
const dir = new URL('../courses/', import.meta.url), only = process.argv[2];
const LONG = 260;
const rows = [];
for (const f of readdirSync(dir).filter(f => f.endsWith('.json'))) {
  const c = JSON.parse(readFileSync(new URL(f, dir), 'utf8'));
  if (!c.flag || (only && c.id !== only)) continue;
  let info = 0, vis = 0, long = 0, chars = 0;
  for (const l of c.units.flatMap(u => u.lessons)) l.steps.forEach((s, i) => {
    if (s.t !== 'info') return;
    info++; chars += s.b.length; if (s.w) vis++; if (s.b.length > LONG) long++;
    if (only) console.log(`${l.id}#${i + 1}\t${s.w ? 'görsel' : '-----'}\t${s.b.length}\t${s.h}`);
  });
  rows.push({ id: c.id, info, vis, long, avg: Math.round(chars / Math.max(1, info)) });
}
if (!only) {
  rows.sort((a, b) => (a.vis / a.info) - (b.vis / b.info) || b.long - a.long);
  console.log('kurs\tkart\tgörsel\tuzun\tort.karakter');
  for (const r of rows) console.log(`${r.id}\t${r.info}\t${r.vis}\t${r.long}\t${r.avg}`);
  const t = rows.reduce((a, r) => ({ info: a.info + r.info, vis: a.vis + r.vis, long: a.long + r.long }), { info: 0, vis: 0, long: 0 });
  console.log(`\nToplam: ${t.info} kart, ${t.vis} görselli (%${Math.round(t.vis / t.info * 100)}), ${t.long} uzun (>${LONG} karakter).`);
}
