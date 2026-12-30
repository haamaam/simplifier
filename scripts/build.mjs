// Builds dist/: index.html (styles, code and a small course catalog inlined), one JSON file per course
// under dist/c/ (loaded when the course is opened), and the PWA files.
// Course files carry a content hash in their name, so a phone never keeps a stale copy.
import { readFileSync, writeFileSync, mkdirSync, copyFileSync, rmSync, readdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadCourses, CATS } from './courses.mjs';
import { existsSync } from 'node:fs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const read = p => readFileSync(join(root, p), 'utf8');
const hash = s => createHash('sha256').update(s).digest('hex').slice(0, 10);
const safe = s => s.replace(/</g, '\\u003c'); // no course text can close a <script> early

const { courses: all, errs } = loadCourses(root);
// Only flagship courses are courses. The short courses (courses/src) are no longer shown anywhere: the
// "Kısa bilgiler" feed is a hand-curated deck (courses/akis/kartlar.json), see its _doc for the bar a card must pass.
const courses = all.filter(c => c.flag);
const AK = JSON.parse(read('courses/akis/kartlar.json'));
{ const bad = [];
  AK.myth.forEach((m, k) => { if (!m.e || !m.k || !m.s || !m.ex) bad.push(`myth ${k}: e/k/s/ex eksik`); });
  AK.tip.forEach((m, k) => { if (!m.e || !m.k || !m.h || !m.b) bad.push(`tip ${k}: e/k/h/b eksik`); });
  AK.guess.forEach((g, k) => { if (!g.q || !g.ex || !Array.isArray(g.o) || g.o.length < 2 || !(g.a >= 0 && g.a < g.o.length)) bad.push(`guess ${k}: q/o/a/ex hatalı`); });
  for (const id in AK.show) if (!courses.some(c => c.id === id)) bad.push(`show: "${id}" diye amiral kurs yok`);
  if (bad.length) { console.error('courses/akis/kartlar.json:\n' + bad.join('\n')); process.exit(1); } }
if (errs.length) { console.error(errs.join('\n')); process.exit(1); }

rmSync(join(root, 'dist'), { recursive: true, force: true });
mkdirSync(join(root, 'dist/c'), { recursive: true });
// Recorded narration of the ders filmi (courses/ses, made by scripts/film_ses.py): copied under dist/f with a content hash,
// fetched when the film is opened (not in the background: several MB per film).
mkdirSync(join(root, 'dist/f'), { recursive: true });
for (const c of courses) if (c.film && existsSync(join(root, 'courses/ses', c.id + '.json'))) {
  const S = JSON.parse(read(`courses/ses/${c.id}.json`));
  c.film.ses = { d: S.d, f: S.f.map(n => { const b = readFileSync(join(root, 'courses/ses', n)), f = `f/${n.replace('.mp3', '')}.${hash(b)}.mp3`; writeFileSync(join(root, 'dist', f), b); return f; }) };
}
// One bundle per category: a phone fetches (and caches for offline use) a dozen files, not a thousand.
const catalog = [], bundles = {};
for (const c of courses) { const { _where, ...clean } = c; (bundles[c.cat || 'diger'] ||= {})[c.id] = clean; }
const fileOf = {};
for (const [cat, b] of Object.entries(bundles)) {
  const json = JSON.stringify(b), file = `${cat}.${hash(json)}.json`;
  writeFileSync(join(root, 'dist/c', file), json);
  for (const id in b) fileOf[id] = file;
}
for (const c of courses) {
  const ls = c.units.flatMap(u => u.lessons), cat = CATS.find(k => k.id === c.cat);
  catalog.push({ id: c.id, title: c.title, sub: c.sub, icon: c.icon || '', cat: c.cat || '', ...(cat && cat.theme === c.theme ? {} : { theme: c.theme || 'kirmizi' }), ...(c.flag ? { flag: 1, u: c.units.length } : {}), n: ls.length, mins: ls.reduce((a, l) => a + l.mins, 0), f: fileOf[c.id] });
}

// feed: the three card kinds shuffled and evenly interleaved, a flagship showcase every 7th card; fixed seed keeps builds stable
let seed = 7; const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
const mix = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const FTH = ['lacivert', 'petrol', 'mor', 'kahve', 'turuncu', 'yesil', 'pembe', 'mavi', 'kirmizi'];
const decks = [
  mix(AK.myth.map((m, k) => ({ t: 'm', c: m.k, id: 'mit' + k, i: m.e, s: m.s, ex: m.ex }))),
  mix(AK.guess.map((g, k) => ({ t: 'q', c: 'Tahmin et', id: 'tahmin' + k, i: '🎯', q: g.q, o: g.o, a: g.a, ex: g.ex }))),
  mix(AK.tip.map((m, k) => ({ t: 'i', c: m.k, id: 'bilgi' + k, i: m.e, h: m.h, b: m.b }))),
];
decks.forEach(d => { d.n0 = d.length; }); const show = mix(Object.entries(AK.show));
const feed = [];
for (let n = 0; decks.some(d => d.length); n++) {
  if (n % 7 === 6 && show.length) { const [id, hook] = show.shift(), c = courses.find(x => x.id === id); feed.push({ t: 'c', c: c.title, id, i: c.icon || '', th: c.theme, hero: c.hero, hook }); continue; }
  const d = decks.reduce((best, x) => x.length / x.n0 > best.length / best.n0 ? x : best);   // the deck with the largest share left
  feed.push({ ...d.shift(), th: FTH[n % FTH.length] });
}
mkdirSync(join(root, 'dist/k'), { recursive: true });
const feedFiles = [];
for (let i = 0; i < feed.length; i += 150) { const json = JSON.stringify(feed.slice(i, i + 150)), f = `k${i / 150}.${hash(json)}.json`; writeFileSync(join(root, 'dist/k', f), json); feedFiles.push(f); }
// Pictures (courses/gorsel/*.jpg, credits in kaynak.json): copied under dist/g with a content hash, cached for offline use.
const SRC = JSON.parse(read('courses/gorsel/kaynak.json')), used = JSON.stringify(bundles), IMGS = {}, imgFiles = [];
mkdirSync(join(root, 'dist/g'), { recursive: true });
for (const n in SRC) {
  if (!used.includes(`"${n}"`)) continue;
  const buf = readFileSync(join(root, 'courses/gorsel', n + '.jpg')), f = `g/${n}.${hash(buf)}.jpg`;
  writeFileSync(join(root, 'dist', f), buf); IMGS[n] = { u: f, k: SRC[n].k, a: SRC[n].a }; imgFiles.push('./' + f);
}
const mods = s => s.replace('/*@IMGS*/{}', () => JSON.stringify(IMGS));
const html = read('src/index.html')
  .replace('/*@STYLE*/', () => read('src/styles.css').trim())
  .replace('/*@DATA*/', () => safe(JSON.stringify({ cats: CATS, courses: catalog, feed: { files: feedFiles, n: feed.length } })))
  .replace('/*@APP*/', () => read('src/app.js').trim()
    // feature modules (src/mods/*.js) run inside the app's scope, after the step table R exists
    .replace('/*@MODS*/', () => readdirSync(join(root, 'src/mods')).filter(f => f.endsWith('.js')).sort().map(f => mods(read('src/mods/' + f)).trim()).join('\n'))
    // page notes: write-only GitHub token from the NOTE_TOKEN Actions secret; never in the repo, empty in local builds
    .replace("/*@NOTETOKEN*/''", () => JSON.stringify(process.env.NOTE_TOKEN || '')));
// parse the joined script once: a name declared twice (app + a module) only fails at runtime otherwise
{ const js = read('src/app.js').replace('/*@MODS*/', () => readdirSync(join(root, 'src/mods')).filter(f => f.endsWith('.js')).sort().map(f => read('src/mods/' + f)).join('\n'));
  try { new Function(js); } catch (e) { console.error('Betik hatası (app.js + src/mods):', e.message); process.exit(1); } }
writeFileSync(join(root, 'dist/index.html'), html);
for (const f of ['manifest.webmanifest', 'icon-192.png', 'icon-512.png']) copyFileSync(join(root, 'src/pwa', f), join(root, 'dist', f));
const files = [...new Set(catalog.map(c => './c/' + c.f)), ...feedFiles.map(f => './k/' + f), ...imgFiles];
writeFileSync(join(root, 'dist/sw.js'), read('src/pwa/sw.js')
  .replace('__VERSION__', hash(html + files.join()))
  .replace('/*@COURSES*/', () => JSON.stringify(files)));

const lessons = catalog.reduce((a, c) => a + c.n, 0);
console.log(`dist/: ${catalog.length} amiral kurs, ${lessons} ders, ${feed.length} kısa bilgi kartı, sayfa ${(Buffer.byteLength(html) / 1024).toFixed(1)} KB`);
