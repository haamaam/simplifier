// Builds dist/: index.html (styles, code and a small course catalog inlined), one JSON file per course
// under dist/c/ (loaded when the course is opened), and the PWA files.
// Course files carry a content hash in their name, so a phone never keeps a stale copy.
import { readFileSync, writeFileSync, mkdirSync, copyFileSync, rmSync, readdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadCourses, CATS } from './courses.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const read = p => readFileSync(join(root, p), 'utf8');
const hash = s => createHash('sha256').update(s).digest('hex').slice(0, 10);
const safe = s => s.replace(/</g, '\\u003c'); // no course text can close a <script> early

const { courses: all, errs } = loadCourses(root);
// Only flagship courses are courses. Every other course file is mined for short, self-contained cards
// (facts, guess questions, true/false) for the swipeable "Kısa bilgiler" feed.
const courses = all.filter(c => c.flag);
// "X is a good habit / can help" + true teaches nothing (user feedback, issue #1): such cards stay out of the feed
const OBVIOUS = /(iyi bir alışkanlık|iyi bir fikir|faydalı|yardımcı olabilir|yardımcı olur|önemlidir|önemli bir|işe yarar|işe yarayabilir|daha hoş|etkili olabilir|önerilir|iyi gelir|iyi gelebilir|mantıklıdır|akıllıca|dikkat etmek gerekir|gerekir\.|gereklidir|kolaylaştırır|kolaylaştırabilir|azaltabilir|artırabilir)/;
function feedCards(c) {
  const out = [], base = { c: c.title, id: c.id, i: c.icon || '', th: c.theme };
  for (const l of c.units.flatMap(u => u.lessons)) for (const s of l.steps) {
    if (s.t === 'info' && s.h && s.b && !s.w) out.push({ ...base, t: 'i', h: s.h, b: s.b });
    else if ((s.t === 'guess' || s.t === 'mcq' || s.t === 'fill') && s.o && s.ex) out.push({ ...base, t: 'q', q: s.q.replace('___', '…'), o: s.o, a: s.a, ex: s.ex });
    else if (s.t === 'tf') for (const it of s.items || []) if (it.ex && !(it.v && OBVIOUS.test(it.s))) out.push({ ...base, t: 'tf', s: it.s, v: it.v, ex: it.ex });
  }
  return out;
}
if (errs.length) { console.error(errs.join('\n')); process.exit(1); }

rmSync(join(root, 'dist'), { recursive: true, force: true });
mkdirSync(join(root, 'dist/c'), { recursive: true });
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

// feed: interleave courses so neighbouring cards are about different things; fixed seed keeps builds stable
let seed = 7; const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
const decks = all.filter(c => !c.flag).map(feedCards).filter(d => d.length).map(d => d.sort(() => rnd() - 0.5));
decks.sort(() => rnd() - 0.5);
const feed = []; for (let k = 0; decks.some(d => d.length); k++) for (const d of decks) if (d.length) feed.push(d.shift());
mkdirSync(join(root, 'dist/k'), { recursive: true });
const feedFiles = [];
for (let i = 0; i < feed.length; i += 150) { const json = JSON.stringify(feed.slice(i, i + 150)), f = `k${i / 150}.${hash(json)}.json`; writeFileSync(join(root, 'dist/k', f), json); feedFiles.push(f); }
const html = read('src/index.html')
  .replace('/*@STYLE*/', () => read('src/styles.css').trim())
  .replace('/*@DATA*/', () => safe(JSON.stringify({ cats: CATS, courses: catalog, feed: { files: feedFiles, n: feed.length } })))
  .replace('/*@APP*/', () => read('src/app.js').trim()
    // feature modules (src/mods/*.js) run inside the app's scope, after the step table R exists
    .replace('/*@MODS*/', () => readdirSync(join(root, 'src/mods')).filter(f => f.endsWith('.js')).sort().map(f => read('src/mods/' + f).trim()).join('\n'))
    // page notes: write-only GitHub token from the NOTE_TOKEN Actions secret; never in the repo, empty in local builds
    .replace("/*@NOTETOKEN*/''", () => JSON.stringify(process.env.NOTE_TOKEN || '')));
// parse the joined script once: a name declared twice (app + a module) only fails at runtime otherwise
{ const js = read('src/app.js').replace('/*@MODS*/', () => readdirSync(join(root, 'src/mods')).filter(f => f.endsWith('.js')).sort().map(f => read('src/mods/' + f)).join('\n'));
  try { new Function(js); } catch (e) { console.error('Betik hatası (app.js + src/mods):', e.message); process.exit(1); } }
writeFileSync(join(root, 'dist/index.html'), html);
for (const f of ['manifest.webmanifest', 'icon-192.png', 'icon-512.png']) copyFileSync(join(root, 'src/pwa', f), join(root, 'dist', f));
const files = [...new Set(catalog.map(c => './c/' + c.f)), ...feedFiles.map(f => './k/' + f)];
writeFileSync(join(root, 'dist/sw.js'), read('src/pwa/sw.js')
  .replace('__VERSION__', hash(html + files.join()))
  .replace('/*@COURSES*/', () => JSON.stringify(files)));

const lessons = catalog.reduce((a, c) => a + c.n, 0);
console.log(`dist/: ${catalog.length} amiral kurs, ${lessons} ders, ${feed.length} kısa bilgi kartı, sayfa ${(Buffer.byteLength(html) / 1024).toFixed(1)} KB`);
