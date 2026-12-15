// Loads every course: hand-written JSON (courses/*.json) and the compact text format (courses/src/*.txt).
//
// Compact format, one course per "@course <id>" block:
//   @course <id>
//   title: ...            sub: ...          cat: <category id>     icon: <emoji>
//   theme: <theme>        (optional, default from the category)
//   lang: en-US           (optional: cards and "l:" steps are read aloud in this language)
//   r: key = value        (review card for spaced repetition; repeatable)
//   @unit Unit title | short description   (optional: long courses split into units)
//   == Lesson title | Öğren/Yap/İzle | minutes
//   g: Question | *right | wrong | wrong :: explanation      shown as a card: question, answer, why
//   i: Heading | short body                                  info card
//   tf: Statement | D/Y :: explanation                       true/false; consecutive lines form one quick round
//   q: Question | *right | wrong :: explanation              multiple choice (options shuffled)
//   f: Sentence with ___ gap | *right | wrong :: explanation fill the gap
//   c: front = back                                          flashcards; consecutive lines form one deck
//   ch: Deck heading                                         (optional, before c: lines)
//   o: Question | first > second > third :: explanation      put in order
//   m: Question | left = right ; left = right :: explanation match pairs
//   e: Question | min max step answer tol | unit :: explanation   slider estimate
//   l: Question | text to speak | *meaning | wrong :: explanation listen (uses course lang)
//   mi: Heading | body | item; item; item | tip | timer-seconds   real-world mission
// Lines starting with # are comments.
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';

export const CATS = [
  ['dil', 'Diller', 'mavi'], ['muzik', 'Müzik', 'kirmizi'], ['mutfak', 'Mutfak', 'turuncu'],
  ['bilim', 'Bilim', 'lacivert'], ['matematik', 'Matematik', 'mor'], ['tarih', 'Tarih', 'kahve'],
  ['cografya', 'Coğrafya', 'petrol'], ['saglik', 'Sağlık ve ilk yardım', 'pembe'], ['teknoloji', 'Teknoloji', 'lacivert'],
  ['para', 'Para', 'yesil'], ['yasam', 'Ev ve yaşam', 'petrol'], ['gelisim', 'Kişisel gelişim', 'mor'],
  ['hobi', 'Sanat ve hobi', 'pembe'], ['doga', 'Doğa ve uzay', 'yesil'], ['spor', 'Spor', 'turuncu'],
  ['zihin', 'Düşünme', 'mor'], ['kariyer', 'İş ve kariyer', 'lacivert'], ['uretim', 'Nasıl yapılır?', 'kahve'],
  ['moda', 'Giyim ve moda', 'pembe'], ['hayvan', 'Hayvanlar', 'turuncu'], ['kultur', 'Kültür ve edebiyat', 'kahve'],
  ['hukuk', 'Hukuk ve haklar', 'mavi'], ['oyun', 'Oyunlar', 'kirmizi'], ['arac', 'Araç ve ulaşım', 'petrol'],
].map(([id, name, theme]) => ({ id, name, theme }));

const split = (s, sep) => s.split(sep).map(x => x.trim()).filter(x => x.length);
function withEx(rest) { const k = rest.indexOf('::'); return k < 0 ? [rest.trim(), ''] : [rest.slice(0, k).trim(), rest.slice(k + 2).trim()]; }
function options(parts, where, errs) {
  const a = parts.findIndex(p => p.startsWith('*'));
  if (a < 0) errs.push(`${where}: doğru seçenek * ile işaretlenmemiş`);
  return { o: parts.map(p => p.replace(/^\*/, '').trim()), a };
}

export function parseDsl(text, file) {
  const courses = [], errs = [];
  let c = null, L = null, lastDeckHead = '';
  const lines = text.split(/\r?\n/);
  lines.forEach((raw, n) => {
    const line = raw.trim(), where = `${file}:${n + 1}`;
    if (!line || line.startsWith('#')) return;
    if (line.startsWith('@course')) {
      c = { id: line.slice(7).trim(), title: '', sub: '', hero: 'none', review: [], units: [{ id: 'u1', title: '', desc: '', lessons: [] }], _where: where };
      courses.push(c); L = null; return;
    }
    if (!c) return errs.push(`${where}: @course satırından önce içerik`);
    if (line.startsWith('@unit')) {
      const [title, desc] = split(line.slice(5), '|'), last = c.units[c.units.length - 1];
      if (!last.lessons.length) Object.assign(last, { title, desc: desc || '' });
      else c.units.push({ id: 'u' + (c.units.length + 1), title, desc: desc || '', lessons: [] });
      L = null; return;
    }
    if (line.startsWith('==')) {
      const [title, tag, mins] = split(line.slice(2), '|'), n = c.units.reduce((a, u) => a + u.lessons.length, 0);
      L = { id: 'l' + (n + 1), title, tag: tag || 'Öğren', mins: +(mins || 2), steps: [] };
      c.units[c.units.length - 1].lessons.push(L); return;
    }
    const m = line.match(/^([a-z]{1,5}):\s*(.*)$/);
    if (!m) return errs.push(`${where}: anlaşılmayan satır: ${line.slice(0, 40)}`);
    const [, key, rest] = m;
    if (!L) {
      if (key === 'r') { // split at the first "=" only: the answer may itself contain "="
        const i = rest.indexOf('=');
        if (i <= 0 || !rest.slice(i + 1).trim()) return errs.push(`${where}: r: satırı "soru = cevap" biçiminde olmalı`);
        c.review.push({ k: rest.slice(0, i).trim(), v: rest.slice(i + 1).trim() }); return;
      }
      if (['title', 'sub', 'cat', 'icon', 'theme', 'lang', 'desc'].includes(key)) { c[key] = rest.trim(); return; }
      return errs.push(`${where}: ders (==) başlamadan "${key}:"`);
    }
    const prev = L.steps[L.steps.length - 1];
    const [body, ex] = withEx(rest);
    const parts = split(body, '|');
    switch (key) {
      case 'g': case 'q': case 'f': {
        const { o, a } = options(parts.slice(1), where, errs);
        // g: used to ask before teaching (a guess). The user's notes: teach first, never ask what
        // was not taught yet. So a g: line now becomes a card: the question as the heading, the
        // right answer in bold and the explanation below it.
        if (key === 'g') { let r = String(o[a] || '').trim(); if (r && !/[.!?]$/.test(r)) r += '.'; L.steps.push({ t: 'info', h: parts[0], b: (r ? `**${r}** ` : '') + (ex || '') }); break; }
        L.steps.push({ t: { q: 'mcq', f: 'fill' }[key], q: parts[0], o, a, ex, sh: 1 }); break;
      }
      case 'i': L.steps.push({ t: 'info', h: parts[0], b: parts.slice(1).join(' | ') }); break;
      case 'tf': {
        const item = { s: parts[0], v: /^d/i.test(parts[1] || ''), ex };
        if (!/^[dy]/i.test(parts[1] || '')) errs.push(`${where}: tf cevabı D ya da Y olmalı`);
        if (prev && prev.t === 'tf' && prev._open) prev.items.push(item); else L.steps.push({ t: 'tf', items: [item], _open: true });
        break;
      }
      case 'ch': lastDeckHead = rest.trim(); break;
      case 'c': {
        const i = rest.indexOf('='), f = rest.slice(0, i).trim(), b = rest.slice(i + 1).trim();
        if (i < 0) errs.push(`${where}: c: satırında "=" yok`);
        if (prev && prev.t === 'cards' && prev._open) prev.cards.push({ f, b });
        else L.steps.push({ t: 'cards', h: lastDeckHead || 'Kartlara göz at', lang: c.lang, cards: [{ f, b }], _open: true });
        lastDeckHead = ''; break;
      }
      case 'o': L.steps.push({ t: 'order', q: parts[0], items: split(parts[1] || '', '>'), ex }); break;
      case 'm': L.steps.push({ t: 'match', q: parts[0], pairs: split(parts[1] || '', ';').map(p => split(p, '=')), ex }); break;
      case 'e': {
        const [min, max, step, answer, tol] = (parts[1] || '').split(/\s+/).map(Number);
        L.steps.push({ t: 'estimate', q: parts[0], min, max, step, answer, tol, unit: parts[2] || '', ex }); break;
      }
      case 'l': {
        const { o, a } = options(parts.slice(2), where, errs);
        L.steps.push({ t: 'listen', q: parts[0], say: parts[1], lang: c.lang, o, a, ex, sh: 1 });
        if (!c.lang) errs.push(`${where}: l: için kursta lang: gerekli`);
        break;
      }
      case 'mi': {
        const [h, b, list, tip, timer] = split(body, '|');
        L.steps.push({ t: 'mission', h, b, list: split(list || '', ';'), tip, ...(timer ? { timer: +timer } : {}) }); break;
      }
      default: errs.push(`${where}: bilinmeyen anahtar "${key}:"`);
    }
    // a different step type closes an open tf round / card deck
    for (const s of L.steps.slice(0, -1)) delete s._open;
  });
  for (const c of courses) for (const u of c.units) for (const l of u.lessons) for (const s of l.steps) delete s._open;
  for (const c of courses) {
    if (c.units.length === 1) { c.units[0].title = ''; c.units[0].desc = c.desc || ''; }
    else c.units.forEach((u, i) => { if (!u.title) u.title = `Bölüm ${i + 1}`; });
    delete c.desc;
  }
  return { courses, errs };
}

// Returns { courses, errs } with every course in a stable order: by category, then as written.
export function loadCourses(root) {
  const dir = join(root, 'courses'), errs = [], all = [];
  for (const f of readdirSync(dir).filter(f => f.endsWith('.json')).sort()) {
    try { const c = JSON.parse(readFileSync(join(dir, f), 'utf8')); c._where = `courses/${f}`; all.push(c); }
    catch (e) { errs.push(`courses/${f}: okunamadı: ${e.message}`); }
  }
  const sdir = join(dir, 'src');
  if (existsSync(sdir)) for (const f of readdirSync(sdir).filter(f => f.endsWith('.txt')).sort()) {
    const r = parseDsl(readFileSync(join(sdir, f), 'utf8'), `courses/src/${f}`);
    all.push(...r.courses); errs.push(...r.errs);
  }
  for (const c of all) { const cat = CATS.find(k => k.id === c.cat); if (cat && !c.theme) c.theme = cat.theme; }
  const rank = id => { const i = CATS.findIndex(k => k.id === id); return i < 0 ? 99 : i; };
  all.sort((a, b) => rank(a.cat) - rank(b.cat));
  return { courses: all, errs };
}
