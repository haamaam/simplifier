// Builds dist/index.html: one self-contained page (styles, course data and code inlined),
// so it can be opened straight from disk or published as an artifact.
import { readFileSync, writeFileSync, mkdirSync, copyFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const read = p => readFileSync(join(root, p), 'utf8');

const order = JSON.parse(read('courses/index.json'));
const courses = order.map(id => JSON.parse(read(`courses/${id}.json`)));
// "<" is escaped so no course text can ever close the <script> tag early.
const data = JSON.stringify(courses).replace(/</g, '\\u003c');

const html = read('src/index.html')
  .replace('/*@STYLE*/', () => read('src/styles.css').trim())
  .replace('/*@DATA*/', () => data)
  .replace('/*@APP*/', () => read('src/app.js').trim());

// PWA files: the service worker's cache name changes with every build, so phones drop old copies.
const version = createHash('sha256').update(html).digest('hex').slice(0, 10);
mkdirSync(join(root, 'dist'), { recursive: true });
writeFileSync(join(root, 'dist/index.html'), html);
for (const f of ['manifest.webmanifest', 'icon-192.png', 'icon-512.png']) copyFileSync(join(root, 'src/pwa', f), join(root, 'dist', f));
writeFileSync(join(root, 'dist/sw.js'), read('src/pwa/sw.js').replace('__VERSION__', version));
const lessons = courses.reduce((a, c) => a + c.units.reduce((b, u) => b + u.lessons.length, 0), 0);
console.log(`dist/index.html: ${courses.length} kurs, ${lessons} ders, ${(Buffer.byteLength(html) / 1024).toFixed(1)} KB`);
