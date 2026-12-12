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

const { courses, errs } = loadCourses(root);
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

const html = read('src/index.html')
  .replace('/*@STYLE*/', () => read('src/styles.css').trim())
  .replace('/*@DATA*/', () => safe(JSON.stringify({ cats: CATS, courses: catalog })))
  .replace('/*@APP*/', () => read('src/app.js').trim()
    // feature modules (src/mods/*.js) run inside the app's scope, after the step table R exists
    .replace('/*@MODS*/', () => readdirSync(join(root, 'src/mods')).filter(f => f.endsWith('.js')).sort().map(f => read('src/mods/' + f).trim()).join('\n')));
writeFileSync(join(root, 'dist/index.html'), html);

for (const f of ['manifest.webmanifest', 'icon-192.png', 'icon-512.png']) copyFileSync(join(root, 'src/pwa', f), join(root, 'dist', f));
const files = [...new Set(catalog.map(c => './c/' + c.f))];
writeFileSync(join(root, 'dist/sw.js'), read('src/pwa/sw.js')
  .replace('__VERSION__', hash(html + files.join()))
  .replace('/*@COURSES*/', () => JSON.stringify(files)));

const lessons = catalog.reduce((a, c) => a + c.n, 0);
console.log(`dist/: ${catalog.length} kurs, ${lessons} ders, sayfa ${(Buffer.byteLength(html) / 1024).toFixed(1)} KB`);
