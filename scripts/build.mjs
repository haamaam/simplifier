// Builds dist/: index.html (styles, code and a small course catalog inlined), one JSON file per course
// under dist/c/ (loaded when the course is opened), and the PWA files.
// Course files carry a content hash in their name, so a phone never keeps a stale copy.
import { readFileSync, writeFileSync, mkdirSync, copyFileSync, rmSync } from 'node:fs';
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
const catalog = [];
for (const c of courses) {
  const { _where, ...clean } = c;
  const json = JSON.stringify(clean), file = `${c.id}.${hash(json)}.json`;
  writeFileSync(join(root, 'dist/c', file), json);
  const ls = c.units.flatMap(u => u.lessons);
  catalog.push({ id: c.id, title: c.title, sub: c.sub, icon: c.icon || '', cat: c.cat || '', theme: c.theme || 'kirmizi', n: ls.length, mins: ls.reduce((a, l) => a + l.mins, 0), f: file });
}

const html = read('src/index.html')
  .replace('/*@STYLE*/', () => read('src/styles.css').trim())
  .replace('/*@DATA*/', () => safe(JSON.stringify({ cats: CATS, courses: catalog })))
  .replace('/*@APP*/', () => read('src/app.js').trim());
writeFileSync(join(root, 'dist/index.html'), html);

for (const f of ['manifest.webmanifest', 'icon-192.png', 'icon-512.png']) copyFileSync(join(root, 'src/pwa', f), join(root, 'dist', f));
const files = catalog.map(c => './c/' + c.f);
writeFileSync(join(root, 'dist/sw.js'), read('src/pwa/sw.js')
  .replace('__VERSION__', hash(html + files.join()))
  .replace('/*@COURSES*/', () => JSON.stringify(files)));

const lessons = catalog.reduce((a, c) => a + c.n, 0);
console.log(`dist/: ${catalog.length} kurs, ${lessons} ders, sayfa ${(Buffer.byteLength(html) / 1024).toFixed(1)} KB`);
