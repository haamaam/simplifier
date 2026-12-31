// Every sentence a ders filmi can speak, with the key its recording is stored under. The player's own functions
// (src/mods/dersfilmi.js) cut and key the text, so the recordings and the player can never disagree.
//   node scripts/film-cumle.mjs <course id>   → JSON [{k: key, t: spoken text, p: chapter, g: paragraph}, …]   (used by scripts/film_ses.py)
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const js = readFileSync(join(root, 'src/mods/dersfilmi.js'), 'utf8');
const { vfCumle, vfSoyle, vfAnah, VFTK } = new Function(js.slice(js.indexOf('const vfDuz='), js.indexOf('/* end of text helpers */')) + ';return{vfCumle,vfSoyle,vfAnah,VFTK};')();
export function filmCumle(film) {
  const out = new Map(); let p = -1, g = -1;
  for (const b of film.k) {
    if (b.bl) p++;
    const T = b.tk ? VFTK : [b.b || b.q || b.dk || b.kr || b.kd || b.sr, b.ok, ...(Array.isArray(b.no) ? b.no : Object.values(b.no || {}))];
    if (b.kr) T.push(...b.o.map(o => o[1]));
    if (b.kd) T.push(...b.son.map(r => r[2]), 'Bir daha dene. ' + (b.kisa || b.kd));
    for (const t of T) if (t) { g++; for (const s of vfCumle(t)) {
      const say = vfSoyle(s), k = vfAnah(say);
      if (out.has(k) && out.get(k).t !== say) throw new Error(`aynı anahtar: ${say}`);
      if (!out.has(k)) out.set(k, { k, t: say, p, g });
    } }
  }
  return [...out.values()];
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href)
  process.stdout.write(JSON.stringify(filmCumle(JSON.parse(readFileSync(join(root, 'courses', process.argv[2] + '.json'), 'utf8')).film)));
