import { readFileSync, readdirSync } from 'fs';
// Checks every course file against what the engine in src/app.js can render.
// A course is only data, so a typo here (an answer index out of range, a 7-step drum pattern,
// a chord with 5 strings) would otherwise only show up when someone reaches that step.
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadCourses, CATS } from './courses.mjs';
import { filmCumle } from './film-cumle.mjs';
import { existsSync } from 'node:fs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const errors = [], warnings = [];
const err = (where, msg) => errors.push(`${where}: ${msg}`);
const warn = (where, msg) => warnings.push(`${where}: ${msg}`);

let RKK_ = null; const RKK = () => RKK_ ||= (() => { const src = readFileSync(new URL('../src/mods/cube.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*RKCORE*/'), src.indexOf('/*RKCORE-END*/')) + ';return {rkNew,rkDo,rkGoal,rkParse};')(); })();
let RNK_ = null; const RNK = () => RNK_ ||= (() => { const src = readFileSync(new URL('../src/mods/color.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*RNCORE*/'), src.indexOf('/*RNCORE-END*/')) + ';return {RNP,rnMix,rnHexIn,rnCR,rnHsl};')(); })();
let RBK_ = null; const RBK = () => RBK_ ||= (() => { const src = readFileSync(new URL('../src/mods/robot.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*RBCORE*/'), src.indexOf('/*RBCORE-END*/')) + ';return {rbWorld,rbRun,rbCount};')(); })();
let DKK_ = null; const DKK = () => DKK_ ||= (() => { const src = readFileSync(new URL('../src/mods/sudoku.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*DKCORE*/'), src.indexOf('/*DKCORE-END*/')) + ';return {dkUnits,dkPeers,dkCands,dkCount,dkParse};')(); })();
let HYK_ = null; const HYK = () => HYK_ ||= (() => { const src = readFileSync(new URL('../src/mods/hydro.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*HYCORE*/'), src.indexOf('/*HYCORE-END*/')) + ';return {hyNew,hyDay,hyAuto,hyGoal};')(); })();
let DFK_ = null; const DFK = () => DFK_ ||= (() => { const src = readFileSync(new URL('../src/mods/drift.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*DFCORE*/'), src.indexOf('/*DFCORE-END*/')) + ';return {dfSim};')(); })();
let BNK_ = null; const BNK = () => BNK_ ||= (() => { const src = readFileSync(new URL('../src/mods/band.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*BNCORE*/'), src.indexOf('/*BNCORE-END*/')) + ';return {bnState,bnCheck,bnKitOk};')(); })();
let GZK_ = null; const GZK = () => GZK_ ||= (() => { const src = readFileSync(new URL('../src/mods/germany.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*GZCORE*/'), src.indexOf('/*GZCORE-END*/')) + ';return {gzLiftOk,gzMktOk};')(); })();
let OTK_ = null; const OTK = () => OTK_ ||= (() => { const src = readFileSync(new URL('../src/mods/oto.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*OTCORE*/'), src.indexOf('/*OTCORE-END*/')) + ';return {OTW,otMiss,otBest,OTE};')(); })();
let MNK_ = null; const MNK = () => MNK_ ||= (() => { const src = readFileSync(new URL('../src/mods/money2.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*MNCORE*/'), src.indexOf('/*MNCORE-END*/')) + ';return {mnSpread,mnSpreadOk,mnCut,MNA};')(); })();
let SYK_ = null; const SYK = () => SYK_ ||= (() => { const src = readFileSync(new URL('../src/mods/sanayi.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*SYCORE*/'), src.indexOf('/*SYCORE-END*/')) + ';return {syBest,syCloth,syPays,syMaxPrice,syEngCost,syEngBest,SYENG};')(); })();
let PQX_ = null; const PQX = () => PQX_ ||= (() => { const src = readFileSync(new URL('../src/mods/prob.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*PQXCORE*/'), src.indexOf('/*PQXCORE-END*/')) + ';return {pqxSet,pqfVals};')(); })();
let CKK_ = null; const CKK = () => CKK_ ||= (() => { const src = readFileSync(new URL('../src/mods/coffee.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*CKCORE*/'), src.indexOf('/*CKCORE-END*/')) + ';return {ckSim,ckBot,ckJudge};')(); })();
let YKK_ = null; const YKK = () => YKK_ ||= (() => { const src = readFileSync(new URL('../src/mods/yelken.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*YKCORE*/'), src.indexOf('/*YKCORE-END*/')) + ';return {ykSim,ykGive,ykName,ykWrap,YKNAMES};')(); })();
let KTK_ = null; const KTK = () => KTK_ ||= (() => { const f = n => readFileSync(new URL('../src/mods/' + n, import.meta.url), 'utf8'), a = f('kagit.js'), b = f('kagit2.js'), e3 = f('kagit3.js'), c = f('cam.js'), cut = (s, x, y) => s.slice(s.indexOf(x), s.indexOf(y));
  return new Function(c.match(/^function rng.*$/m)[0] + cut(a, '/*KGCORE*/', '/*KGCORE-END*/') + cut(b, '/*KG2CORE*/', '/*KG2CORE-END*/') + cut(e3, '/*KG3CORE*/', '/*KG3CORE-END*/') + ';const kgRed=c=>c[0]==="H"||c[0]==="D";return {rng,flKur,flDene,KTT,ktDagitim,ktIhale,ktCezalar,ktHafiza,kgOk};')(); })();
let KGK_ = null; const KGK = () => KGK_ ||= (() => { const src = readFileSync(new URL('../src/mods/kagit.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*KGCORE*/'), src.indexOf('/*KGCORE-END*/')) + ';return {kgOk,kgOuts,kgSeen,kgPisAns,kgLegal,kgTrickAns,kgTakes,kgRank};')(); })();
let VBK_ = null; const VBK = () => VBK_ ||= (() => { const src = readFileSync(new URL('../src/mods/veba.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*VBCORE*/'), src.indexOf('/*VBCORE-END*/')) + ';return {vbR,vbGrowBest,vbPortAns,vbWageAns,vbWage};')(); })();
let BBK_ = null; const BBK = () => BBK_ ||= (() => { const src = readFileSync(new URL('../src/mods/buhran.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*BBCORE*/'), src.indexOf('/*BBCORE-END*/')) + ';return {bbLev,bbLevAns,bbRun,bbRunAns};')(); })();
let DMK_ = null; const DMK = () => DMK_ ||= (() => { const src = readFileSync(new URL('../src/mods/dama.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*DMCORE*/'), src.indexOf('/*DMCORE-END*/')) + ';return {dmMoves,dmApply,dmCheck};')(); })();
let PXK_ = null; const PXK = () => PXK_ ||= (() => { const src = readFileSync(new URL('../src/mods/photo.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*PXCORE*/'), src.indexOf('/*PXCORE-END*/')) + ';return {pxOk,PXRNG};')(); })();
let QLK_ = null; const QLK = () => QLK_ ||= (() => { const src = readFileSync(new URL('../src/mods/sql.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*QLCORE*/'), src.indexOf('/*QLCORE-END*/')) + ';return {QLDB,qlRun,qlSame,qlCols};')(); })();
let PZK_ = null; const PZK = () => PZK_ ||= (() => { const src = readFileSync(new URL('../src/mods/haggle.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*PZCORE*/'), src.indexOf('/*PZCORE-END*/')) + ';return {pzRun,pzWin};')(); })();
let KRK_ = null; const KRK = () => KRK_ ||= (() => { const src = readFileSync(new URL('../src/mods/cyr.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*KRCORE*/'), src.indexOf('/*KRCORE-END*/')) + ';return {KRMAP,KRS,krRead,krToks};')(); })();
let TVK_ = null; const TVK = () => TVK_ ||= (() => { const src = readFileSync(new URL('../src/mods/tavla.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*TVCORE*/'), src.indexOf('/*TVCORE-END*/')) + ';return {tvNew,tvFinals,tvGoal,tvDice,tvMax,tvLegal,tvMove,tvKey,tvCnt};')(); })();
let FMK_ = null; const FMK = () => FMK_ ||= (() => { const src = readFileSync(new URL('../src/mods/ferment.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*FMCORE*/'), src.indexOf('/*FMCORE-END*/')) + ';return {fmYog};')(); })();
let SHK_ = null; const SHK = () => SHK_ ||= (() => { const src = readFileSync(new URL('../src/mods/sheet.js', import.meta.url), 'utf8'); return new Function(src.slice(src.indexOf('/*SHCORE*/'), src.indexOf('/*SHCORE-END*/')) + ';return {shBook,shRaw,shSame};')(); })();
const GORSEL = JSON.parse(readFileSync(new URL('../courses/gorsel/kaynak.json', import.meta.url), 'utf8'));
const STORIES = { makine: 6, ayar: 3, net: 6, delik: 6, fsayi: 4, mm: 5, yakin: 3, kadran: 5, kadranS: 3, arka: 5, titre: 5, gece: 3, nd: 3, sarsinti: 2, gri: 4, yuru: 3, burun: 3, perde: 5, pan: 2, hiz: 4, kova: 6, durak: 4 };
const STEP_TYPES = new Set(['info', 'tiddeste', 'tidtani', 'tidharf', 'tidkur', 'tidcumle', 'tidayna', 'bdegoz', 'bdemes', 'bdedur', 'bdeses', 'bdefark', 'bdeyalan', 'bdegrup', 'atyak', 'atdurus', 'atkomut', 'atpist', 'atayak', 'atkalk', 'ru1812', 'rutren', 'rubuz', 'rukupon', 'dvtav', 'dvdov', 'dvsu', 'dvagiz', 'dvbile', 'gysec', 'gykat', 'gyara', 'gybul', 'gyliste', 'gykalip', 'gyrenk', 'gykolye', 'gydolap', 'gytak', 'enkemer', 'ensu', 'entaifa', 'encini', 'elbsec', 'elbyok', 'elbgun', 'isyuru', 'rzkol', 'amrsecim', 'amrvagon', 'amrsaat', 'amrbant', 'amrmarj', 'iskfiyat', 'iskyer', 'isknakit', 'iskhuni', 'iskplan', 'evkgez', 'evkgunes', 'evkkredi', 'evkkira', 'evklis', 'slkhilal', 'slkgecit', 'slkkese', 'slkyildiz', 'eksdinle', 'ekskomp', 'eksobd', 'eksdebr', 'eksyol', 'ekskm', 'eksdefter', 'eksmuayene', 'ekslis', 'kuvbicim', 'kuvkol', 'kuvtempo', 'kuvyedek', 'kuvplan', 'kuvilerle', 'kuvseans', 'kuvtest', 'dinsaat', 'dinyari', 'dinav', 'dinkazi', 'diniz', 'dindenge', 'dinboru', 'dinagac', 'dinson', 'jptufek', 'jpsankin', 'jpbaski', 'jppirinc', 'jpkilic', 'jpkanban', 'jptren', 'jpbalon', 'hobyirmi', 'hobsutun', 'hobanahtar', 'hobsayi', 'hobdizi', 'hobikili', 'hobgoril', 'hobfark', 'hobbakis', 'hobkara', 'hobbarnum', 'hobaci', 'hobset', 'vuyer', 'vukalp', 'vunabiz', 'vutans', 'vunefes', 'vukan', 'vuseker', 'vuantikor', 'vutepki', 'vukor', 'vuduy', 'vubel', 'vukahve', 'vutahlil', 'rzcizgi', 'rzkopya', 'rzgoz', 'rzufuk', 'rzkutu', 'rzton', 'rzisik', 'rztara', 'rzyuz', 'rzdefter', 'mggoc', 'mgat', 'mgricat', 'mgyam', 'mgman', 'mggel', 'mgkervan', 'djbas', 'djmiks', 'djduzen', 'djdilim', 'pydokun', 'pypedal', 'pyfa', 'pyzemin', 'dbakort', 'dbyuvar', 'dbcevap', 'flmercek', 'fltakip', 'flkesme', 'flstop', 'flrenk', 'alarama', 'albutce', 'alyirtik', 'albalon', 'alkur', 'ikradar', 'ikenigma', 'ikwald', 'ikhava', 'ikkiskac', 'ikpasifik', 'abtakvim', 'abfren', 'abantifriz', 'abfar', 'abboya', 'abmasraf', 'tmvida', 'tmtablo', 'tmmentese', 'tmsilikon', 'tmkombi', 'tmdevril', 'dhboy', 'dhsaat', 'dhucus', 'dhgemi', 'dhkomsu', 'fhhisar', 'fhikmal', 'fhkur', 'vbyol', 'vbdefter', 'vbdeney', 'vbsnow', 'vbasi', 'vbegri', 'gtakort', 'gtduy', 'gtayar', 'gttuner', 'gttab', 'gtnota', 'gtvurus', 'gtkapo', 'gtsayac', 'gtsarki', 'gtdogac', 'bhhalka', 'bhyonet', 'bhgumruk', 'bhsepet', 'srdeb', 'srkatil', 'srsolla', 'srviraj', 'sryakit', 'bdsmayin', 'bdsbaraj', 'bdskonvoy', 'bdstel', 'gktel', 'gkyor', 'gkomur', 'gkgel', 'elolc', 'eldenge', 'elpano', 'elgunes', 'blmuc', 'bltakim', 'blboy', 'rmsayi', 'mnbordro', 'mntaksit', 'mnaraba', 'mnraf', 'mnyil', 'oshazine', 'ghil', 'ghcephe', 'sskopru', 'sstakip', 'ssinis', 'sscap', 'mcq', 'listen', 'order', 'match', 'cards', 'estimate', 'compare', 'accent', 'sound', 'watch', 'build', 'tap', 'play', 'mission', 'guess', 'fill', 'tf', 'cam', 'camq', 'fosh', 'fopick', 'fodx', 'anlat', 'parca', 'cift', 'takas', 'sohbet', 'isgez', 'iskoy', 'isyol', 'iskat', 'isgit', 'issuz', 'isgun', 'tbsur', 'tbsokak', 'ahpanel', 'ahraf', 'ahkesim', 'ahbirles', 'ahtabure', 'kzkagni', 'kzsakarya', 'kztaarruz', 'kzlozan', 'mraciklik', 'mrpayanda', 'mrsacak', 'mrdeprem', 'djsentez', 'djadim', 'djesle', 'djgecis', 'djset', 'rmev', 'rmkemer', 'rmpara', 'tmrez', 'tmdubel', 'ssyaris', 'sssifre', 'ssyorunge', 'ssalarm', 'flkadraj', 'flkurgu', 'flaks', 'flisik', 'fhsavun', 'fhtop', 'fhgemi', 'fhlagim', 'ttisik', 'ttsula', 'ttiklim', 'ttrecete', 'ttsodyum', 'ttplan', 'tthesap', 'ttsera', 'tani', 'isle', 'abses', 'abcubuk', 'nktut', 'nkbosluk', 'nkzehir', 'nkdugme', 'nkdoz', 'karar', 'dokus', 'kavur', 'bardak', 'chess', 'chessq', 'soap', 'lye', 'temp', 'trace', 'soapq', 'cpr', 'spot', 'scene', 'budget', 'grow', 'card', 'life', 'keys', 'ear', 'staff', 'chord', 'park', 'brake', 'yield', 'phase', 'season', 'eclipse', 'stars', 'dough', 'starter', 'ferment', 'oven', 'loaf', 'breadq', 'cezve', 'cek', 'usta', 'karisim', 'bnduzen', 'kgel', 'kgpisti', 'kgakis', 'kgihale', 'kgceza', 'kgbj', 'kgkasa', 'kgsay', 'kgkaris', 'kgyedi', 'kgkonken', 'kgfal', 'vavien', 'mutfak', 'ledsec', 'chgame', 'chtara', 'dmgame', 'tvatlas', 'dktara', 'dkele', 'dkcoz', 'kpcoz', 'kpkarar', 'kpev', 'yuoku', 'yusec', 'rndeger', 'rnikiz', 'rnart', 'rnspot', 'mzvur', 'mztempo', 'mzyaz', 'mzbir', 'mzsec', 'pyakis', 'pybul', 'pyduy', 'pyyakin', 'pydoga', 'hatirla', 'sarayim', 'yuru', 'tut', 'gok', 'dokun', 'basi', 'tehlike', 'frenle', 'takip', 'board', 'drill', 'chain', 'mirror', 'refpark', 'mlist', 'mdigits', 'palace', 'faces', 'spaced', 'pace', 'rate', 'reso', 'sheet', 'phish', 'url', 'pexp', 'rgen', 'monty', 'cube', 'mix', 'rgb', 'contrast', 'wheel', 'kelvin', 'robot', 'sudoku', 'yog', 'brine', 'tavla', 'cyr', 'haggle', 'sql', 'sqlq', 'pxedit', 'pxcrop', 'dama', 'darb', 'hydro', 'drift', 'bnmix', 'bnkit', 'bnloop', 'gzmap', 'gzlift', 'gzmkt', 'gzroute', 'gzform', 'otbody', 'otcar', 'otgear', 'yksail', 'ykpic', 'mnstmt', 'mncut', 'mnspread', 'fmsort', 'ckmilk', 'syflow', 'sycost', 'systeam', 'pqgrid', 'pqtree', 'phchat', 'otads', 'vbgrow', 'vbport', 'vbwage', 'bblev', 'bbrun', 'kgout', 'kgpis', 'kgtrick']);
const MODSRC = readdirSync(new URL('../src/mods/', import.meta.url)).filter(f => f.endsWith('.js')).map(f => readFileSync(new URL('../src/mods/' + f, import.meta.url), 'utf8')).join('\n');
const WIDGETS = new Set(['pulse', 'measure', 'kit', 'fretboard', 'groove', ...[...MODSRC.matchAll(/^W\.(\w+)=/gm)].map(m => m[1])]);
const OILS = new Set(['zeytin', 'hindistan', 'palm', 'hint', 'shea', 'kakao', 'aycicek', 'badem', 'ic']);
const checkOils = (where, o, name) => Object.entries(o || {}).forEach(([k, v]) => { if (!OILS.has(k)) err(where, `${name}: bilinmeyen yağ "${k}"`); if (!isNum(v) || v < 0) err(where, `${name}.${k} sayı olmalı`); });
// chess board (src/mods/chess.js); the chess itself is checked by tests/chess_check.py
const FEN = /^([pnbrqkPNBRQK1-8]+\/){7}[pnbrqkPNBRQK1-8]+ [wb] (-|[KQkq]+) (-|[a-h][36])( \d+ \d+)?$/, UCI = /^[a-h][1-8][a-h][1-8][qrbn]?$/;
function checkChess(where, s) {
  if (!FEN.test(s.fen || '')) return err(where, `FEN geçersiz: "${s.fen}"`);
  for (const k of ['hl']) (s[k] || []).forEach(q => { if (!/^[a-h][1-8]$/.test(q)) err(where, `kare "${q}" geçersiz`); });
  (s.arrows || []).forEach(u => { if (!UCI.test(u)) err(where, `ok "${u}" geçersiz`); });
}
// camera simulator (src/mods/cam.js): scenes, goals and the dials a step may set
const SCENES = new Set(['kosu', 'portre', 'selale', 'gece', 'salon', 'manzara']);
const CAM_GOALS = new Set(['exp', 'freeze', 'silk', 'trail', 'bokeh', 'deep', 'clean', 'steady']);
const CAM_F = [1.8, 2.8, 4, 5.6, 8, 11, 16, 22], CAM_ISO = [100, 200, 400, 800, 1600, 3200, 6400, 12800];
const CAM_S = ['1/4000', '1/2000', '1/1000', '1/500', '1/250', '1/125', '1/60', '1/30', '1/15', '1/8', '1/4', '1/2', '1', '2', '4', '8', '15', '30'];
function checkCamSet(where, v, name) {
  if (v === undefined) return;
  if (typeof v !== 'object') return err(where, `${name} bir nesne olmalı`);
  for (const k of Object.keys(v)) if (!['f', 's', 'iso', 'tri'].includes(k)) err(where, `${name}.${k} bilinmiyor`);
  if (v.f !== undefined && !CAM_F.includes(v.f)) err(where, `${name}.f=${v.f} kadranda yok`);
  if (v.s !== undefined && !CAM_S.includes(String(v.s))) err(where, `${name}.s="${v.s}" kadranda yok`);
  if (v.iso !== undefined && !CAM_ISO.includes(v.iso)) err(where, `${name}.iso=${v.iso} kadranda yok`);
}
function checkCam(where, s) {
  if (!SCENES.has(s.scene)) err(where, `bilinmeyen sahne "${s.scene}"`);
  if (s.mode !== undefined && !['A', 'S', 'M'].includes(s.mode)) err(where, `mode A, S ya da M olmalı`);
  checkCamSet(where, s.set, 'set');
  (s.lock || []).forEach(k => { if (!['f', 's', 'iso'].includes(k)) err(where, `lock="${k}" geçersiz`); });
}
const THEMES = new Set(['kirmizi', 'turuncu', 'mavi', 'petrol', 'kahve', 'yesil', 'mor', 'pembe', 'lacivert']);
const TAGS = new Set(['Öğren', 'Yap', 'İzle']);
const LANE = /^[x.]{8}$/;
const CHORD = /^[x0-9]{6}$/;

const isStr = v => typeof v === 'string' && v.trim().length > 0;
const isNum = v => typeof v === 'number' && Number.isFinite(v);
const dupes = a => a.filter((v, i) => a.indexOf(v) !== i);

function checkText(where, s) {
  if (typeof s !== 'string') return;
  if ((s.match(/\*\*/g) || []).length % 2) err(where, 'kapanmamış ** kalın işareti');
  for (const m of s.matchAll(/\[\[([^|\]]*)\|/g)) if (!['kk', 'sn', 'hh'].includes(m[1])) err(where, `bilinmeyen davul etiketi [[${m[1]}|…]]`);
}
function checkPattern(where, p, lanes = ['hh', 'sn', 'kk']) {
  if (!p || typeof p !== 'object') return err(where, 'desen yok');
  for (const r of lanes) if (!LANE.test(p[r] || '')) err(where, `${r} şeridi 8 karakter x/. olmalı, bulunan: "${p[r]}"`);
}
function checkChord(where, s) {
  if (!CHORD.test(s.chord)) return err(where, `akor 6 karakter olmalı (x veya perde no), bulunan: "${s.chord}"`);
  if (s.fingers === undefined) return;
  if (!/^[x0-4]{6}$/.test(s.fingers)) return err(where, `parmak dizisi 6 karakter x/0-4 olmalı: "${s.fingers}"`);
  [...s.chord].forEach((c, i) => {
    const f = s.fingers[i];
    if (c === 'x' && f !== 'x') err(where, `${i + 1}. tel çalınmıyor ama parmak "${f}"`);
    if (c === '0' && f !== '0') err(where, `${i + 1}. tel açık ama parmak "${f}"`);
    if (/[1-9]/.test(c) && !/[1-4]/.test(f)) err(where, `${i + 1}. telde perdeye basılıyor ama parmak yok`);
  });
}
function checkChoice(where, s) {
  if (!Array.isArray(s.o) || s.o.length < 2) return err(where, 'en az 2 seçenek gerekli');
  if (!Number.isInteger(s.a) || s.a < 0 || s.a >= s.o.length) err(where, `cevap indeksi a=${s.a}, ${s.o.length} seçenek var`);
  const d = dupes(s.o); if (d.length) err(where, `aynı seçenek iki kez: ${d.join(', ')}`);
  if (!isStr(s.q)) err(where, 'soru (q) yok');
  if (!isStr(s.ex)) warn(where, 'açıklama (ex) yok');
}

let KURS = {}; // the course being checked (its own data: map, places)
function checkStep(where, s) {
  if (!STEP_TYPES.has(s.t)) return err(where, `bilinmeyen adım tipi "${s.t}"`);
  for (const k of ['h', 'q']) if (isStr(s[k]) && s[k].includes('**')) err(where, `${k}: başlıkta ** yıldız olarak görünür`);
  for (const k of ['h', 'b', 'q', 'ex', 'note', 'tip']) checkText(`${where}.${k}`, s[k]);
  switch (s.t) {
    case 'info':
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'info için h ve b gerekli');
      if (s.w !== undefined && !WIDGETS.has(s.w)) err(where, `bilinmeyen gösterim w="${s.w}"`);
      if (s.fig !== undefined && !MODSRC.includes(` ${s.fig}:()=>`)) err(where, `bilinmeyen şekil fig="${s.fig}"`);
      if (s.w === 'vis') { const v = s.v || {}, T = ['flow', 'compare', 'timeline', 'scale', 'bars', 'split', 'formula', 'icons', 'big', 'steps', 'hist'];
        if (!T.includes(v.type)) err(where, `vis: bilinmeyen tip "${v.type}"`);
        else if (v.type === 'compare' ? !(v.l && v.r && v.l.t && v.r.t) : v.type === 'big' ? !(v.e && v.t) : v.type === 'formula' ? !(Array.isArray(v.parts) && v.parts.length >= 2) : v.type === 'scale' ? !(isNum(v.min) && isNum(v.max) && Array.isArray(v.zones)) : !(Array.isArray(v.items) && v.items.length >= 2)) err(where, `vis ${v.type}: eksik alan`); }
      if (s.t === 'info' && s.b && s.b.length > 320) warn(where, `uzun kart (${s.b.length} karakter): böl`);
      if (s.w === 'fretboard') checkChord(where, s);
      if (s.w === 'groove') checkPattern(where, s.pattern);
      if (s.w === 'cam' && !s.ctl) checkCam(where, s);
      if (s.w === 'cam' && s.ctl && !MODSRC.includes(`\n ${s.scene}:{name:`)) err(where, `bilinmeyen sahne "${s.scene}"`);
      if (s.w === 'chess') checkChess(where, s);
      break;
    case 'cam':
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'cam için h ve b gerekli');
      checkCam(where, s);
      if (!Array.isArray(s.goal) || !s.goal.length) err(where, 'cam görevinde goal listesi gerekli');
      else s.goal.forEach(g => { if (!CAM_GOALS.has(g)) err(where, `bilinmeyen hedef "${g}"`); });
      if (!s.sol) err(where, 'sol (çözüm ayarı) gerekli: test botu görevin çözülebildiğini bununla dener');
      checkCamSet(where, s.sol, 'sol');
      break;
    case 'chess':
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'chess için h ve b gerekli');
      checkChess(where, s);
      if (!['line', 'mate', 'reach', 'clear'].includes(s.goal || 'line')) err(where, `bilinmeyen hedef "${s.goal}"`);
      if (!Array.isArray(s.sol) || !s.sol.length || s.sol.some(u => !UCI.test(u))) err(where, 'sol: UCI hamle listesi gerekli (örn. e2e4)');
      if (s.goal === 'reach' && !/^[a-h][1-8]$/.test(s.target || '')) err(where, 'reach için target karesi gerekli');
      if (['reach', 'clear'].includes(s.goal) && !Number.isInteger(s.max)) err(where, 'max gerekli');
      if (s.goal === 'mate' && (s.n || 1) > 2 && !Number.isInteger(s.max)) err(where, 'uzun mat için max gerekli');
      break;
    case 'soap':
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'soap için h ve b gerekli');
      (s.oils || []).forEach(k => { if (!OILS.has(k)) err(where, `bilinmeyen yağ "${k}"`); });
      for (const k of ['start', 'sol', 'min', 'max']) checkOils(where, s[k], k);
      if (!s.sol || Object.values(s.sol).reduce((a, b) => a + b, 0) !== 100) err(where, 'sol yüzdeleri toplamı 100 olmalı');
      if (s.sol && s.oils && Object.keys(s.sol).some(k => !s.oils.includes(k))) err(where, 'sol, tezgâhta olmayan bir yağ kullanıyor');
      break;
    case 'lye':
      if (!isStr(s.h)) err(where, 'lye için h gerekli');
      checkOils(where, s.recipe, 'recipe');
      break;
    case 'temp': case 'trace':
      if (!isStr(s.h) || !isStr(s.b)) err(where, `${s.t} için h ve b gerekli`);
      if (s.t === 'trace' && s.want && !['hafif', 'orta', 'kalin'].includes(s.want)) err(where, `want="${s.want}" geçersiz`);
      break;
    case 'cpr':
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'cpr için h ve b gerekli');
      if (s.n !== undefined && (!Number.isInteger(s.n) || s.n < 5)) err(where, 'n en az 5 olmalı');
      break;
    case 'spot':
      if (!['torso', 'baby', 'arm'].includes(s.fig)) err(where, `bilinmeyen çizim "${s.fig}"`);
      if (!Array.isArray(s.target) || s.target.length !== 3 || !s.target.every(isNum)) err(where, 'target [x, y, yarıçap] olmalı');
      break;
    case 'budget': {
      if (!isNum(s.income) || !Array.isArray(s.cats) || s.cats.length < 2) { err(where, 'budget için income ve cats gerekli'); break; }
      const st = s.step || 500, sol = s.sol || {};
      let sum = 0;
      for (const c of s.cats) { if (!isStr(c.k) || !isStr(c.n)) err(where, 'kategori k ve n gerekli'); const v = sol[c.k]; if (!isNum(v)) { err(where, `sol.${c.k} yok`); continue; }
        if (v % st) err(where, `sol.${c.k} adımla (${st}) uyuşmuyor`); if (c.min && v < c.min) err(where, `sol.${c.k} min altında`); if (c.max !== undefined && v > c.max) err(where, `sol.${c.k} max üstünde`); sum += v; }
      if (sum !== s.income) err(where, `sol toplamı ${sum}, gelir ${s.income}`);
      const sv = s.cats.filter(c => c.save).reduce((a, c) => a + (sol[c.k] || 0), 0);
      if (s.save && sv < s.income * s.save / 100) err(where, 'sol birikim şartını sağlamıyor');
      break; }
    case 'grow': {
      const st = Object.assign({ monthly: 2000, rate: 4, years: 20, init: 0 }, s.start);
      for (const [k, v] of Object.entries(s.sol || {})) { const key = k.slice(1); if ((s.lock || []).includes(key)) err(where, `kilitli ${key} sol içinde`); st[key] = v; }
      if (s.target) { let b = st.init; for (let k = 1; k <= st.years * 12; k++) b = b * (1 + st.rate / 1200) + st.monthly;
        if (b < s.target) err(where, `sol hedefe ulaşmıyor: ${Math.round(b)} < ${s.target}`); if (s.mmaxGoal && st.monthly > s.mmaxGoal) err(where, 'sol aylık sınırı aşıyor'); }
      break; }
    case 'card': {
      if (!isNum(s.balance) || !isNum(s.rate) || !isNum(s.months)) { err(where, 'card için balance, rate, months gerekli'); break; }
      const p = (s.sol || {}).cp; if (!isNum(p)) { err(where, 'sol.cp yok'); break; }
      let b = s.balance, k = 0; while (b > 0.5 && k < 600) { b = b * (1 + s.rate / 100) - p; k++; }
      if (k > s.months) err(where, `sol ${k} ayda bitiriyor, hedef ${s.months}`);
      break; }
    case 'life': {
      if (!Array.isArray(s.opts) || !Array.isArray(s.sol) || s.sol.length !== (s.months || 12)) { err(where, 'life için opts ve ay sayısı kadar sol gerekli'); break; }
      let fund = s.fund0 || 0, debt = 0, joy = 0;
      s.sol.forEach((c, m) => { const ch = s.opts[c], ev = (s.events || {})[m + 1]; let net = s.income - s.fixed - ch.v + (ev ? ev.v : 0);
        if (debt > 0) debt *= 1 + s.cardRate / 100; if (net < 0) { const t = Math.min(fund, -net); fund -= t; net += t; debt += -net; net = 0; }
        const pay = Math.min(debt, net); debt -= pay; net -= pay; fund += net; joy += ch.j; });
      if (debt > 0.5 || fund < s.fund || joy < s.joy) err(where, `sol hedefi tutmuyor: fon ${Math.round(fund)}, borç ${Math.round(debt)}, keyif ${joy}`);
      break; }
    case 'keys': case 'staff': case 'chord': {
      const M = n => { const r = /^([A-G])([#b]?)(-?\d)$/.exec(n); return r ? 12 * (+r[3] + 1) + { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }[r[1]] + (r[2] === '#' ? 1 : r[2] === 'b' ? -1 : 0) : NaN; };
      const lo = M(s.lo || 'C4'), hi = M(s.hi || 'B5'), list = s.t === 'keys' ? s.seq : s.t === 'staff' ? s.pool : s.sol;
      if (!Array.isArray(list) || !list.length) { err(where, `${s.t} için nota listesi gerekli`); break; }
      for (const n of list) { const m = M(n); if (isNaN(m)) err(where, `nota okunamadı: ${n}`); else if (m < lo || m > hi) err(where, `${n} klavye aralığı dışında`); }
      if (s.t === 'keys' && !['guide', 'name', 'ear', 'blind', 'staff'].includes(s.mode || 'guide')) err(where, `bilinmeyen mod ${s.mode}`);
      if (s.t === 'keys' && s.dur && s.dur.length !== s.seq.length) err(where, 'dur uzunluğu seq ile aynı olmalı');
      if (s.t === 'staff' && list.some(n => n.length > 2)) err(where, 'portede şimdilik yalnız beyaz tuşlar');
      if (s.t === 'chord') { const Q = { maj: [0, 4, 7], min: [0, 3, 7], dim: [0, 3, 6], aug: [0, 4, 8] }[s.q]; if (!Q) { err(where, `akor türü ${s.q}?`); break; }
        const want = Q.map(x => (M(s.root) + x) % 12).sort().join(), got = [...new Set(s.sol.map(n => M(n) % 12))].sort().join();
        if (want !== got || s.sol.length !== 3) err(where, 'sol akorla uyuşmuyor'); }
      break; }
    case 'ear':
      if (!['hilo', 'int', 'chord'].includes(s.kind)) err(where, `ear türü ${s.kind}?`);
      if (s.kind === 'int' && !(s.set || []).every(k => [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].includes(k))) err(where, 'aralık 1–12 yarım ses');
      if (s.kind === 'chord' && !(s.set || []).every(k => ['maj', 'min', 'dim', 'aug'].includes(k))) err(where, 'akor türü maj/min/dim/aug');
      if ((s.need || 0) > (s.n || 8)) err(where, 'need > n');
      break;
    case 'park':
      if (!['isinma', 'paralel', 'dik'].includes(s.lvl)) err(where, `park seviyesi ${s.lvl}?`);
      if (!Array.isArray(s.sol) || !s.sol.every(x => Array.isArray(x) && x.length === 3)) err(where, 'park için sol [[direksiyon, yön, saniye], ...] gerekli');
      break;
    case 'refpark':
      if (!['paralel', 'dar'].includes(s.lvl)) err(where, `refpark seviyesi ${s.lvl}?`);
      if (!Array.isArray(s.sol) || !s.sol.every(x => Array.isArray(x) && x.length === 3)) err(where, 'refpark için sol [[direksiyon, yön, saniye], ...] gerekli');
      break;
    case 'mirror':
      if (s.max !== undefined && !(s.max > 0.5 && s.max < 6)) err(where, 'max 0,5-6 m olmalı');
      break;
    case 'brake':
      if (s.mode === 'speed') { const mu = { kuru: 0.8, islak: 0.5, kar: 0.25, buz: 0.1 }[s.road]; if (!mu) { err(where, `yol ${s.road}?`); break; }
        const v = (s.sol || {}).bv / 3.6, d = v * (s.react || 1) + v * v / (2 * mu * 9.81);
        if (!(d <= s.dist) || (s.sol.bv < (s.atLeast || 0))) err(where, `sol durmuyor ya da çok yavaş: ${d.toFixed(1)} m`);
        const v2 = (s.sol.bv + 5) / 3.6; if (v2 * (s.react || 1) + v2 * v2 / (2 * mu * 9.81) <= s.dist) warn(where, 'sol en yüksek güvenli hız değil');
      } else if (s.mode !== 'react') err(where, `brake modu ${s.mode}?`);
      break;
    case 'yield': {
      const ids = (s.cars || []).map(c => c.id);
      if (!Array.isArray(s.sol) || s.sol.length !== ids.length || !ids.every(i => s.sol.includes(i))) err(where, 'sol tüm araçları bir kez içermeli');
      for (const c of s.cars || []) if (!['n', 's', 'e', 'w'].includes(c.from)) err(where, `araç ${c.id} yönü?`);
      break; }
    case 'phase':
      if (!isNum(s.day) || s.day < 0 || s.day > 29.5) err(where, 'phase için day 0–29,5');
      break;
    case 'season': {
      const dec = d => 23.44 * Math.sin(2 * Math.PI * (d - 80) / 365);
      const len = (lat, d) => { const x = -Math.tan(lat * Math.PI / 180) * Math.tan(dec(d) * Math.PI / 180); return x <= -1 ? 24 : x >= 1 ? 0 : 2 * Math.acos(x) * 180 / Math.PI / 15; };
      const st = Object.assign({ doy: 80, lat: 41 }, s.start || {}), sol = s.sol || {}, doy = sol.sd ?? st.doy, lat = sol.sl ?? st.lat;
      if ((s.lock || []).includes('doy') && sol.sd !== undefined) err(where, 'kilitli tarih sol içinde');
      if ((s.lock || []).includes('lat') && sol.sl !== undefined) err(where, 'kilitli enlem sol içinde');
      if (s.q) { const v = s.q === 'len' ? len(lat, doy) : 90 - Math.abs(lat - dec(doy)); if (v < (s.min ?? -1e9) - 1e-6 || v > (s.max ?? 1e9) + 1e-6) err(where, `sol koşulu sağlamıyor: ${v.toFixed(2)}`); }
      break; }
    case 'eclipse': {
      const d = (s.sol || {}).ed, m = (s.sol || {}).em; if (!isNum(d) || !isNum(m)) { err(where, 'sol {ed, em} gerekli'); break; }
      const lat = 5.1 * Math.sin((m - 2.5) * 30 * Math.PI / 180 + d / 29.53 * 2 * Math.PI);
      const ok = s.want === 'gunes' ? Math.min(d, 29.53 - d) <= 1 && Math.abs(lat) < 1.5 : Math.abs(d - 29.53 / 2) <= 1 && Math.abs(lat) < 1;
      if (!ok) err(where, `sol tutulma üretmiyor (enlem ${lat.toFixed(2)})`);
      break; }
    case 'stars':
      if (!isStr(s.target)) err(where, 'stars için target gerekli');
      if ((s.hide || []).includes('umi') && s.target === 'polaris') err(where, 'hedef gizli');
      break;
    case 'dough': case 'starter': case 'ferment': case 'oven': case 'loaf': {
      const sol = s.sol || {}, hy = (f, w, st) => (w + st / 2) / (f + st / 2) * 100;
      const dbl = (T, st) => 4 * Math.pow(2, (24 - T) / 7) * Math.sqrt(20 / Math.max(5, st)), rise = (T, h, st) => Math.pow(2, h / dbl(T, st));
      const ov = (T, m) => ({ core: Math.min(99, T - (T - 25) * Math.exp(-m / 80)), brown: m * Math.max(0, T - 150) / 700 });
      let ok = true;
      if (s.t === 'dough') { const F = s.flour || 500, st = s.noStarter ? 0 : sol.dst, H = hy(F, sol.dw, st), S = sol.dsa / (F + st / 2) * 100, M = st / F * 100;
        ok = H >= s.hmin - 0.5 && H <= s.hmax + 0.5 && S >= 1.75 && S <= 2.25 && (s.noStarter || (M >= (s.smin || 0) - 0.5 && M <= (s.smax || 100) + 0.5)); }
      if (s.t === 'starter') { const r = [1, 2, 5, 10][sol.ri], p = (2.5 + Math.log2(1 + 2 * r) * 2.2) * Math.pow(2, (26 - sol.T) / 8); ok = p >= s.lo && p <= s.hi; }
      if (s.t === 'ferment') { const h = s.fixH || sol.fh, r = rise(sol.ft, h, s.starter ?? 20); ok = r >= s.lo && r <= s.hi && (!s.maxH || h <= s.maxH); }
      if (s.t === 'oven') { const o = ov(sol.ot, sol.om), c = s.crust || [2, 5]; ok = o.core >= 96 && o.brown >= c[0] && o.brown <= c[1] && (!s.needSteam || sol.steam); }
      if (s.t === 'loaf') { const H = hy(500, sol.lw, 100), r = rise(sol.lt, sol.lh, 20), o = ov(sol.lo, sol.lm); ok = H >= 68 && H <= 78 && r >= 1.5 && r <= 2.3 && o.core >= 96 && o.brown >= 2 && o.brown <= 5 && sol.steam && sol.lh <= (s.maxH || 99); }
      if (!ok) err(where, `${s.t}: sol hedefi tutmuyor`);
      break; }
    case 'cezve': break;
    case 'mlist': {
      if (!Number.isInteger(s.n) || s.n < 4 || s.n > 16) err(where, 'n 4-16 arası olmalı');
      if (!['free', 'order'].includes(s.mode)) err(where, 'mode free ya da order');
      if (!Number.isInteger(s.need) || s.need < 1 || s.need > s.n) err(where, 'need 1..n olmalı');
      if (!(s.sec >= 1 && s.sec <= 8)) err(where, 'sec 1-8 sn olmalı');
      if (s.pool && !['all', 'market'].includes(s.pool)) err(where, 'pool all ya da market');
      if (s.bench !== undefined && !['start', 'end'].includes(s.bench)) err(where, 'bench start ya da end');
      break; }
    case 'mdigits': {
      if (!Number.isInteger(s.len) || s.len < 3 || s.len > 16) err(where, 'len 3-16 olmalı');
      if ((s.group || [s.len]).reduce((a, b) => a + b, 0) !== s.len) err(where, 'group toplamı len etmiyor');
      if (!Number.isInteger(s.need) || s.need < 1 || s.need > s.len) err(where, 'need 1..len olmalı');
      if (s.lead && !/^\d+$/.test(s.lead)) err(where, 'lead sadece rakam');
      break; }
    case 'palace': if (!Number.isInteger(s.n) || s.n < 3 || s.n > 10 || !(s.need >= 1 && s.need <= s.n)) err(where, 'palace: n 3-10, need 1..n'); break;
    case 'faces': if (!Number.isInteger(s.n) || s.n < 3 || s.n > 8 || !(s.need >= 1 && s.need <= s.n)) err(where, 'faces: n 3-8, need 1..n'); break;
    case 'spaced': {
      const S0 = 1.2, G = 3.0, at = (days, t) => { let S = S0, l = 0; for (const d of days) { if (d > t) break; const R = Math.exp(-(d - l) / S); S = R < 0.3 ? Math.max(S0, S * 0.7) : S * (1 + G * (1 - R)); l = d; } return Math.exp(-(t - l) / S); };
      const sol = (s.sol || []).slice().sort((a, b) => a - b);
      if (!sol.length || sol.length > s.max || sol.some(d => !Number.isInteger(d) || d < 1 || d >= s.exam)) err(where, 'spaced: sol günleri 1..exam-1, en fazla max tane');
      else if (at(sol, s.exam) < s.t1 || at(sol, 2 * s.exam) < s.t2) err(where, `spaced: sol hedefi tutmuyor (${at(sol, s.exam).toFixed(2)}, ${at(sol, 2 * s.exam).toFixed(2)})`);
      break; }
    case 'pace': {
      if (!Array.isArray(s.seq) || !s.seq.length || s.seq.some(x => !['in', 'hold', 'out'].includes(x[0]) || !(x[1] > 0 && x[1] <= 12))) err(where, 'seq: [in|hold|out, 0-12 sn] listesi');
      else if (!s.seq.some(x => x[0] === 'in') || !s.seq.some(x => x[0] === 'out')) err(where, 'seq içinde in ve out olmalı');
      if (!Number.isInteger(s.n) || s.n < 1 || s.n > 12) err(where, 'n 1-12 tur');
      if (!['follow', 'sync'].includes(s.mode)) err(where, 'mode follow ya da sync');
      if (s.mode === 'sync' && !(s.need > 0.3 && s.need < 1)) err(where, 'need 0,3-1 arası');
      break; }
    case 'rate': if (!(s.sec >= 20 && s.sec <= 120)) err(where, 'rate: sec 20-120'); break;
    case 'reso': { const a = f => 2 + 12 / (1 + Math.pow((f - 6) / 2.2, 2)); if (!(s.min > 2 && s.min < 14)) err(where, 'reso: min 2-14'); else if (a(s.start || 14) >= s.min) err(where, 'reso: başlangıç zaten hedefte'); break; }
    case 'darb': {
      const sub = s.sub || 2, m = s.mode || 'play';
      if (typeof s.p !== 'string' || !/^[DTk.]+$/.test(s.p) || s.p.length % sub || !s.p.includes('D')) { err(where, 'darb: p D/T/k/. ve sub katı'); break; }
      if (s.bpm && !(s.bpm >= 40 && s.bpm <= 220)) err(where, 'darb: bpm 40-220');
      if (!['play', 'listen', 'build'].includes(m)) err(where, 'darb: mode');
      if (m === 'listen' && s.o && !(s.a >= 0 && s.a < s.o.length)) err(where, 'darb: a');
      if (m === 'play' && !(s.need > 0 && s.need <= 1)) err(where, 'darb: need 0-1');
      break; }
    case 'otbody': {
      const B = ['sedan', 'hatch', 'station', 'coupe', 'roadster', 'suv', 'pickup'], l = s.o || s.list;
      if (!Array.isArray(l) || l.some(k => !B.includes(k)) || (s.o && !(s.a >= 0 && s.a < s.o.length))) err(where, 'otbody: list ya da o/a');
      break;
    }
    case 'otcar': {
      const K = OTK(); if (s.free) break;
      const w = Object.keys(K.OTW).filter(k => !K.otMiss(k, s.goal).length);
      if (w.length !== 1) err(where, 'otcar: tek düzen uymalı, uyan ' + w.join());
      if (w[0] === s.k) err(where, 'otcar: başlangıç zaten doğru');
      break;
    }
    case 'mnstmt': {
      const ks = (s.cats || []).map(c => c.k);
      if (ks.length < 2 || !Array.isArray(s.rows) || s.rows.length < 6) { err(where, 'mnstmt: cats/rows'); break; }
      s.rows.forEach((r, i) => { if (!(Array.isArray(r) && r.length === 4 && r[2] > 0 && ks.includes(r[3]))) err(where, 'mnstmt: satır ' + (i + 1)); });
      ks.forEach(k => { if (!s.rows.some(r => r[3] === k)) err(where, 'mnstmt: boş kategori ' + k); });
      break;
    }
    case 'mncut': {
      const K = MNK(), it = s.items || [];
      if (it.length < 4 || !(s.goal > 0) || !(s.pain >= 0)) { err(where, 'mncut: items/goal/pain'); break; }
      let any = false; for (let m = 0; m < 1 << it.length; m++) { const on = it.map((_, i) => !!(m >> i & 1)), r = K.mnCut(it, on); if (r.y >= s.goal && r.p <= s.pain) { any = true; break; } }
      if (!any) err(where, 'mncut: çözümü yok');
      const sol = it.map((_, i) => (s.sol || []).includes(i)), rs = K.mnCut(it, sol); if (!(rs.y >= s.goal && rs.p <= s.pain)) err(where, 'mncut: sol hedefi tutmuyor');
      if (s.trap) { const on = it.map((_, i) => s.trap.includes(i)), r = K.mnCut(it, on); if (r.y >= s.goal && r.p <= s.pain) err(where, 'mncut: tuzak seçim de geçiyor'); }
      break;
    }
    case 'mnspread': {
      const K = MNK();
      if (s.goal) { const sum = Object.values(s.sol || {}).reduce((a, b) => a + b, 0); if (sum !== 100) { err(where, 'mnspread: sol toplamı'); break; }
        const G = Object.assign({ years: s.years }, s.goal); if (K.mnSpreadOk(s.sol, G)) err(where, 'mnspread: sol hedefi tutmuyor');
        if (!K.mnSpreadOk(Object.assign({ one: 0, ten: 0, idx: 0, dep: 0 }, s.start || { one: 100 }), G)) err(where, 'mnspread: başlangıç zaten geçiyor'); }
      break;
    }
    case 'gzroute': {
      const R = ['road', 'rail', 'canal', 'airh', 'airn', 'airf'];
      if (!Array.isArray(s.closed) || !s.closed.length || s.closed.some(k => !R.includes(k))) err(where, 'gzroute: closed');
      break;
    }
    case 'gzform': {
      if (!Array.isArray(s.cards) || s.cards.length < 3) { err(where, 'gzform: cards'); break; }
      s.cards.forEach((c, i) => { if (!(c.a >= 0 && c.a <= 4) || !c.n || !c.ex || !c.party || !c.role) err(where, 'gzform: kart ' + (i + 1)); });
      break;
    }
    case 'yksail': {
      if (!['trim', 'reach', 'mob'].includes(s.task)) { err(where, 'yksail: task'); break; }
      if (s.task === 'reach' && !(Array.isArray(s.m) && s.m.length)) { err(where, 'yksail: m'); break; }
      if (s.task === 'mob' && !Array.isArray(s.p)) { err(where, 'yksail: p'); break; }
      const K = YKK(), r = K.ykSim(s); if (!r.ok) { err(where, 'yksail: örnek dümenci başaramıyor (' + r.why + ')'); break; }
      if (s.task === 'trim') { const f = K.ykSim(s, { fixed: 1 }); if (f.ok) err(where, 'yksail: iskotaya dokunmadan geçiyor'); }
      if (s.need) for (const d of s.need) { const f = K.ykSim(s, { dumb: d }); if (f.ok) err(where, 'yksail: kolay yol (' + d + ') da geçiyor'); }
      break;
    }
    case 'ykpic': {
      const K = YKK();
      if (s.mode === 'rule') { if (!(Array.isArray(s.B) && s.B.length === 2)) err(where, 'ykpic: B'); }
      else if (s.mode === 'name') { if (!Array.isArray(s.o) || !s.o.includes(K.ykName(K.ykWrap(-s.h)))) err(where, 'ykpic: doğru ad seçeneklerde yok'); }
      else err(where, 'ykpic: mode');
      break;
    }
    case 'otgear': {
      const K = OTK(); if (!K.OTE[s.eng]) { err(where, 'otgear: eng'); break; }
      const b = K.otBest(s); if (!b || b === s.g) err(where, 'otgear: çözüm yok ya da başlangıç doğru');
      break;
    }
    case 'gzmap':
      if (!['uk', 'us', 'fr', 'su', 'berlin'].includes(s.ask)) err(where, 'gzmap: ask');
      break;
    case 'gzlift': {
      const K = GZK(), o = Object.assign({ c47: 0, c54: 0, iv: 8, ap: 2, fog: 0, stack: false, max: false }, s.st);
      if (!s.sol || Object.keys(s.sol).some(k => !s.ctl.includes(k)) || s.sol.c54 > s.max54) { err(where, 'gzlift: sol'); break; }
      if (!K.gzLiftOk(o, s)) err(where, 'gzlift: başlangıç zaten yetiyor');
      if (K.gzLiftOk({ ...o, ...s.sol }, s)) err(where, 'gzlift: çözüm yetmiyor');
      for (const k of Object.keys(s.sol)) if (['ap', 'stack', 'max'].includes(k) && !K.gzLiftOk({ ...o, ...s.sol, [k]: o[k] }, s)) err(where, 'gzlift: ' + k + ' kararı gereksiz');
      break;
    }
    case 'gzmkt': {
      const K = GZK(); let n = 0; for (const rate of [1, 10, 100]) for (const free of [false, true]) if (!K.gzMktOk({ rate, free }, s.goal)) n++;
      if (n !== 1 || K.gzMktOk(s.sol, s.goal)) err(where, 'gzmkt: tek çözüm olmalı');
      break;
    }
    case 'bnmix': {
      const K = BNK(); if (!s.goal || !Array.isArray(s.allow) || !s.sol) { err(where, 'bnmix: goal, allow, sol'); break; }
      if (!K.bnCheck(K.bnState(s.st), s.goal)) err(where, 'bnmix: başlangıç zaten doğru');
      const f = K.bnCheck(K.bnState({ ...s.st, ...s.sol }), s.goal); if (f) err(where, 'bnmix: çözüm geçmiyor (' + f[0] + ')');
      if (Object.keys(s.sol).some(k => !s.allow.includes(k))) err(where, 'bnmix: çözüm izin verilmeyen ayar kullanıyor');
      break;
    }
    case 'bnloop':
      if (s.o && (!(s.a >= 0 && s.a < s.o.length) || !(s.miss || s.late))) err(where, 'bnloop: o, a ve miss ya da late');
      if (s.late && s.o[s.a] !== s.late) err(where, 'bnloop: cevap geciken kayıtla aynı olmalı');
      break;
    case 'bnkit': {
      const K = BNK(); if (!Array.isArray(s.items) || !s.goal || !Array.isArray(s.sol)) { err(where, 'bnkit: items, goal, sol'); break; }
      if (!K.bnKitOk(s.items, s.sol, s.goal).ok) err(where, 'bnkit: çözüm geçmiyor');
      if (K.bnKitOk(s.items, s.items.map((_, i) => i), s.goal).ok) err(where, 'bnkit: her şeyi seçmek de geçiyor');
      break;
    }
    case 'drift': {
      if (!['grip', 'kick', 'hold', 'circle', 'trans', 'kurtar'].includes(s.task)) { err(where, 'drift: task'); break; }
      const r = DFK().dfSim(s); if (!r.ok) err(where, 'drift: örnek sürücü başaramıyor (' + r.why + ')');
      break;
    }
    case 'hydro': {
      const K = HYK(), mode = s.mode || 'run', G = s.goal;
      if (!G || typeof G !== 'object') { err(where, 'hydro: goal'); break; }
      if (mode === 'run' && !(s.days >= 3)) { err(where, 'hydro: days'); break; }
      const sim = pol => { const st = K.hyNew(JSON.parse(JSON.stringify(s.st || {}))), step = s.step || 3; if (mode === 'mix') { if (pol) K.hyAuto(st, (G.ec[0] + G.ec[1]) / 2); return st; }
        while (st.d < s.days) { if (pol) K.hyAuto(st, s.ecT); for (let i = 0; i < step && st.d < s.days; i++) { const e = s.ev && s.ev[st.d]; if (e) Object.assign(st, e); K.hyDay(st); } } return st; };
      const g = K.hyGoal(sim(true), G), b = K.hyGoal(sim(false), G);
      if (g) err(where, 'hydro: iyi bakım bile hedefi tutturamıyor (' + g + ')');
      if (!b) err(where, 'hydro: hiçbir şey yapmadan geçiliyor');
      break;
    }
    case 'dama': {
      const K = DMK(), mode = s.mode || 'play';
      if (mode === 'game') { if (s.pos && !/^[.wbWB]{64}$/.test(s.pos)) err(where, 'dama: pos 64 karakter'); break; }
      if (typeof s.pos !== 'string' || !/^[.wbWB]{64}$/.test(s.pos)) { err(where, 'dama: pos 64 karakter'); break; }
      if (/[w]/.test(s.pos.slice(0, 8)) || /[b]/.test(s.pos.slice(56))) err(where, 'dama: son sırada taş (dama olmalı)');
      if (mode === 'ask') { if (!Array.isArray(s.o) || !(s.a >= 0 && s.a < s.o.length)) err(where, 'dama ask: o, a'); break; }
      const r = K.dmCheck(s.pos, s.goal, s.sol || []); if (!r.ok) { err(where, 'dama: sol hedefi tutmuyor ' + (r.err || '')); break; }
      if (!s.easy) { const all = K.dmMoves(s.pos, 'w'); const good = all.filter(m => { const first = [m.f, ...m.path]; if (String(s.goal).startsWith('net')) { const B1 = K.dmApply(s.pos, m), rep = K.dmMoves(B1, 'b'); if (rep.length !== 1) return false; const B2 = K.dmApply(B1, rep[0]); return K.dmMoves(B2, 'w').some(m2 => K.dmCheck(s.pos, s.goal, [first, [m2.f, ...m2.path]]).ok); } return K.dmCheck(s.pos, s.goal, [first]).ok; });
        if (good.length === all.length) err(where, 'dama: her hamle hedefi tutuyor (görev boş)'); }
      break; }
    case 'pxedit': case 'pxcrop': {
      const K = PXK();
      if (!['beach', 'room', 'portrait', 'city'].includes(s.scene)) { err(where, 'photo: scene beach|room|portrait|city'); break; }
      if (s.t === 'pxcrop') { if (!Array.isArray(s.crops) || s.crops.some(c => c.length !== 4 || c[0] < 0 || c[1] < 0 || c[0] + c[2] > 1.0001 || c[1] + c[3] > 1.0001) || !(s.a >= 0 && s.a < s.crops.length) || !Array.isArray(s.o) || s.o.length !== s.crops.length) err(where, 'pxcrop: crops [x,y,w,h] 0-1, o, a'); break; }
      const F = s.fault || {}, ks = Object.keys(F);
      if (!ks.length || ks.some(k => !K.PXRNG[k] || Math.abs(F[k]) > K.PXRNG[k][1])) { err(where, 'pxedit: fault anahtarları ev con temp tint rot'); break; }
      if (s.mode === 'ask') { if (!Array.isArray(s.o) || !(s.a >= 0 && s.a < s.o.length)) err(where, 'pxedit ask: o, a'); break; }
      const keys = s.keys || ks; if (ks.some(k => !keys.includes(k))) err(where, 'pxedit: bozulan her ayarın kaydırıcısı olmalı');
      if (!s.sol || !K.pxOk(F, s.sol)) err(where, 'pxedit: sol düzeltmiyor');
      if (K.pxOk(F, {})) err(where, 'pxedit: başlangıç zaten doğru');
      break; }
    case 'sql': case 'sqlq': {
      const K = QLK(), q = s.t === 'sql' ? s.sol : s.sql;
      if (!q || !K.QLDB[q.from] || (q.join && !K.QLDB[q.join.t])) { err(where, 'sql: sorgu tablosu yok'); break; }
      const cols = K.qlCols(K.QLDB, q), agg = /^(COUNT|SUM|AVG|MIN|MAX)\((\*|[\w.]+)\)$/;
      const bad = [...(q.sel || []).map(x => { const m = x.match(agg); return m ? (m[2] === '*' ? null : m[2]) : x; }), ...(q.where || []).map(w => w[0]), q.group].filter(c => c && !cols.includes(c));
      if (bad.length) { err(where, 'sql: bilinmeyen sütun ' + bad.join(', ')); break; }
      let R; try { R = K.qlRun(K.QLDB, q); } catch (e) { err(where, 'sql: çalışmadı ' + e.message); break; }
      if (!R.rows.length) err(where, 'sql: sonuç boş');
      if (s.t === 'sql') { if (K.qlSame(K.qlRun(K.QLDB, s.start || { sel: [], from: q.from }), R, s.ordered)) err(where, 'sql: başlangıç zaten doğru'); if (s.from !== q.from && !(s.tables || []).includes(q.from)) err(where, 'sql: sol başka tablodan'); }
      else if (!Array.isArray(s.o) || !(s.a >= 0 && s.a < s.o.length)) err(where, 'sqlq: o ve a');
      break; }
    case 'haggle': {
      const K = PZK();
      if (!['buy', 'sell'].includes(s.role) || !(s.ask > 0 && s.res > 0 && s.r > 0) || (s.goal == null && s.alt == null)) { err(where, 'haggle: role, ask, res, r, goal ya da alt'); break; }
      if ((s.role === 'buy' && s.res >= s.ask) || (s.role === 'sell' && s.res <= s.ask)) err(where, 'haggle: res pazarlık payı bırakmalı');
      if (!Array.isArray(s.sol) || !K.pzWin(K.pzRun(s, s.sol), s)) err(where, 'haggle: sol hedefe ulaşmıyor');
      if (K.pzWin(K.pzRun(s, ['a']), s)) err(where, 'haggle: ilk fiyatı kabul etmek zaten yetiyor');
      break; }
    case 'cyr': {
      const K = KRK(), mode = s.mode || 'build', SC = K.KRS[s.sc || 'ru']; if (!SC) { err(where, 'cyr: sc ru|gr'); break; } const MAP = SC.map, isKo = c => c >= '\uAC00' && c <= '\uD7A3', cyrOk = w => typeof w === 'string' && (s.sc === 'ja' ? K.krToks(w, 'ja').some(x => !x.sp) && K.krToks(w, 'ja').every(x => !x.sp || /[ \-|.0-9!]/.test(x.t)) : s.sc === 'ko' ? [...w].some(isKo) && [...w].every(c => isKo(c) || /[ \-|.0-9!]/.test(c)) : [...w].some(c => MAP[c] != null) && [...w].every(c => MAP[c] != null || /[ \-|.0-9!]/.test(c)));
      if (mode === 'compose' && (s.sc !== 'ko' || !cyrOk(s.w) || !isStr(s.m))) err(where, 'cyr compose: sc ko, w, m');
      if (mode === 'build' || mode === 'sign') { if (!cyrOk(s.w)) err(where, 'cyr: w büyük Kiril harfleriyle olmalı'); }
      if (mode === 'build' && !isStr(s.m)) err(where, 'cyr: m (anlam) gerekli');
      if (mode === 'sign' && (!Array.isArray(s.o) || !(s.a >= 0 && s.a < s.o.length))) err(where, 'cyr sign: o ve a');
      if (mode === 'drill' && (typeof s.L !== 'string' || [...s.L].some(c => MAP[c] == null) || !(s.n >= 4))) err(where, 'cyr drill: L harfler, n>=4');
      if (mode === 'menu') { if (!Array.isArray(s.items) || s.items.some(x => !cyrOk(x[0]) || !isStr(x[1])) || !(s.a >= 0 && s.a < s.items.length)) err(where, 'cyr menu: items [[kiril, anlam]], a'); }
      break; }
    case 'tavla': {
      const K = TVK(), pos = s.pos || {}, mode = s.mode || 'play';
      const pts = o => Object.entries(o || {}); let bad = false;
      for (const [k, v] of [...pts(pos.me), ...pts(pos.op)]) if (!(+k >= 1 && +k <= 24) || !Number.isInteger(v) || v < 1) bad = true;
      for (const k in pos.me || {}) if (pos.op && pos.op[k]) bad = true;
      if (bad) { err(where, 'tavla: pos hatalı'); break; }
      if (mode === 'game') break;
      const S0 = K.tvNew(pos); if (S0.om < 0 || S0.oo < 0) { err(where, 'tavla: 15 pulu aşıyor'); break; }
      if (s.dice && (s.dice.length !== 2 || s.dice.some(d => !(Number.isInteger(d) && d >= 1 && d <= 6)))) { err(where, 'tavla: dice [1-6,1-6]'); break; }
      if (mode === 'ask') { if (!Array.isArray(s.o) || s.o.length < 2 || !(s.a >= 0 && s.a < s.o.length)) err(where, 'tavla ask: o ve a gerekli'); break; }
      if (!s.dice || !s.goal || !Array.isArray(s.sol)) { err(where, 'tavla: dice, goal, sol gerekli'); break; }
      const all = K.tvDice(s.dice), M = new Map(), need0 = K.tvMax(S0, all, M); let S = S0, left = all, need = need0, okSeq = s.sol.length === need0;
      for (const [f, t] of s.sol) { const m = K.tvLegal(S, left, need, M, need0 === 1).filter(x => x[0] === f && x[1] === t).sort((a, b) => a[2] - b[2])[0]; if (!m) { okSeq = false; break; } S = K.tvMove(S, f, t); left = [...left]; left.splice(left.indexOf(m[2]), 1); need--; }
      if (!okSeq) { err(where, 'tavla: sol yasal bir tam hamle değil'); break; }
      if (!K.tvGoal(S0, S, s.goal)) err(where, 'tavla: sol hedefi tutmuyor');
      const F = [...K.tvFinals(S0, s.dice).values()]; if (F.every(f => K.tvGoal(S0, f.S, s.goal))) err(where, 'tavla: her hamle hedefi tutuyor (görev boş)');
      break; }
    case 'otads': {
      if (!Array.isArray(s.ads) || s.ads.length < 2 || !(s.a >= 0 && s.a < s.ads.length)) { err(where, 'otads: ads/a'); break; }
      s.ads.forEach((a, i) => { if (!isStr(a.t) || !isStr(a.line) || !isStr(a.ex) || !isStr(a.price)) err(where, `otads: ilan ${i + 1}`); });
      break; }
    case 'phchat': {
      if (!Array.isArray(s.turns) || !s.turns.length || !isStr(s.who)) { err(where, 'phchat: turns/who'); break; }
      s.turns.forEach((tu, i) => { const last = i === s.turns.length - 1, rs = (tu.o || []).map(o => o.r);
        if (!Array.isArray(tu.m) || !tu.m.length || rs.length < 2) err(where, `phchat: tur ${i + 1}`);
        if (!rs.includes('win')) err(where, `phchat: tur ${i + 1} kazanan cevap yok`);
        if (last && rs.includes('next')) err(where, 'phchat: son turda next olamaz');
        if (!last && !rs.includes('next')) err(where, `phchat: tur ${i + 1} devam yok`);
        (tu.o || []).forEach(o => { if (!['next', 'lose', 'win'].includes(o.r) || !isStr(o.t) || (o.r !== 'next' && !isStr(o.x))) err(where, `phchat: tur ${i + 1} cevap`); }); });
      break; }
    case 'pqgrid': {
      if (!['sum', 'six', 'hit'].includes(s.rule)) { err(where, 'pqgrid: rule'); break; }
      const n = PQX().pqxSet(s.rule, s.v).length; if (n < 1 || n > 30) err(where, 'pqgrid: ' + n + ' sonuç');
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'pqgrid: h/b');
      break; }
    case 'pqtree': {
      if (!(s.N > 0 && s.prev > 0 && s.prev < 1 && s.sens > 0 && s.sens <= 1 && s.fp > 0 && s.fp < 1)) { err(where, 'pqtree: N/prev/sens/fp'); break; }
      const V = PQX().pqfVals(s); if (!(V.pos > 0)) err(where, 'pqtree: pozitif yok');
      break; }
    case 'syflow': {
      const K = SYK(), tc = s.tech || {}, n = s.n || 12;
      if (!(tc.spin > 0 && tc.weave > 0)) { err(where, 'syflow: tech.spin/weave'); break; }
      const b = K.syBest(tc, n);
      if (K.syCloth(tc, n, s.start ?? Math.round(n / 2)) >= b.c - 1e-9) err(where, 'syflow: başlangıç zaten en iyi');
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'syflow: h/b');
      break; }
    case 'sycost': {
      const K = SYK(), m = s.machine, L = s.lands;
      if (!m || !(m.price > 0 && m.life > 0 && m.save > 0) || !Array.isArray(L) || L.length < 2) { err(where, 'sycost: machine/lands'); break; }
      if ((s.mode || 'mark') === 'mark') { const p = L.map(l => K.syPays(m, l)); if (p.every(x => x) || p.every(x => !x)) err(where, 'sycost: hepsi aynı sonuç'); }
      else { const l = L[s.land || 0], mx = K.syMaxPrice(m, l), a = Math.floor(mx / s.step) * s.step;
        if (!(a >= s.min && a <= s.max)) err(where, 'sycost: eşik aralık dışında ' + mx.toFixed(0));
        if (s.start <= mx) err(where, 'sycost: başlangıç zaten kâr ediyor'); }
      break; }
    case 'systeam': {
      const K = SYK();
      if (!Array.isArray(s.sites) || !s.sites.length) { err(where, 'systeam: sites'); break; }
      s.sites.forEach((x, i) => { const cs = Object.keys(K.SYENG).map(k => K.syEngCost(k, x)).filter(c => c != null).sort((a, b) => a - b);
        if (cs[1] - cs[0] < 1) err(where, `systeam: yer ${i + 1} için en ucuz iki seçenek çok yakın`); });
      break; }
    case 'ckmilk': {
      const K = CKK(), w = s.want;
      if (!w || !Array.isArray(w.vol)) { err(where, 'ckmilk: want.vol'); break; }
      const p = K.ckBot(w);
      if (K.ckJudge(K.ckSim(p), w).length) err(where, 'ckmilk: örnek usta geçemiyor');
      if (!K.ckJudge(K.ckSim([['air', 32]]), w).length) err(where, 'ckmilk: hep hava almak geçiyor');
      if (!K.ckJudge(K.ckSim([['sub', 32]]), w).length) err(where, 'ckmilk: hiç hava almamak geçiyor');
      if (!K.ckJudge(K.ckSim([...p, ['sub', 5]]), w).length) err(where, 'ckmilk: fazla ısıtmak geçiyor');
      break; }
    case 'kgout': case 'kgpis': case 'kgtrick': {
      const K = KGK(), cards = s.t === 'kgout' ? K.kgSeen(s) : s.t === 'kgpis' ? [...s.hand || [], ...s.seen || []] : [...s.table || [], ...s.hand || []];
      if (!isStr(s.h) || !isStr(s.b) || !Array.isArray(s.hand) || !s.hand.length) { err(where, s.t + ': h/b/hand'); break; }
      if (cards.some(c => !K.kgOk(c))) err(where, s.t + ': geçersiz kart ' + cards.find(c => !K.kgOk(c)));
      if (new Set(cards).size !== cards.length) err(where, s.t + ': aynı kart iki kez');
      if (s.t === 'kgout') { const o = K.kgOuts(s); if (!Array.isArray(s.need) || !o.length) err(where, 'kgout: işe yarayan kart yok'); }
      if (s.t === 'kgpis') { const a = K.kgPisAns(s); if (s.hand.length < 3 || !a.length || a.length >= s.hand.filter(c => K.kgRank(c) !== 'J').length) err(where, 'kgpis: tek doğru yok (' + a.join(',') + ')'); }
      if (s.t === 'kgtrick') { if (!Array.isArray(s.table) || !s.table.length || s.table.length > 3 || !['basic', 'batak'].includes(s.rule) || !['cheap', 'lose'].includes(s.goal)) { err(where, 'kgtrick: table/rule/goal'); break; }
        const a = K.kgTrickAns(s); if (!a.length || a.length >= s.hand.length) err(where, 'kgtrick: cevap yok ya da her kart doğru (' + a.join(',') + ')'); }
      break;
    }
    case 'gok': { const f = readFileSync(new URL('../src/mods/sky2.js', import.meta.url), 'utf8'), K = new Function(f.slice(f.indexOf('/*GOKCORE*/'), f.indexOf('/*GOKCORE-END*/')) + ';return {gkGezen,gkLST,gkAA,gkMs,GKS,GKC}')();
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'gok: h/b'); checkText(where, s.b); for (const c of [...s.ciz || [], ...s.ciz2 || []]) if (!K.GKC[c]) err(where, 'gok: bilinmeyen takımyıldız ' + c);
      if (s.hedef) { const ms = K.gkMs(s.zmn), q = K.GKS[s.hedef] || K.gkGezen(ms)[s.hedef]; if (!q) err(where, 'gok: bilinmeyen hedef ' + s.hedef); else { const [a, h] = K.gkAA(q[0], q[1], K.gkLST(ms, 29), 41); if (h < 4) err(where, `gok: ${s.hedef} ufkun altında (${h.toFixed(0)}°)`); const d = Math.abs((a - s.az + 540) % 360 - 180) * Math.cos(h * Math.PI / 180); if (s.hedef !== 'ay' && (d > 42 || Math.abs(h - s.alt) > 34)) err(where, `gok: ${s.hedef} ekranın dışında (yön ${a.toFixed(0)}, yükseklik ${h.toFixed(0)})`); } }
      break; }
    case 'hatirla': case 'sarayim': case 'yuru': case 'tut': if (!isStr(s.h) || !isStr(s.b)) err(where, s.t + ': h/b'); checkText(where, s.b); if (s.n && !(s.need >= 1 && s.need <= s.n && s.n <= 12)) err(where, s.t + ': n/need'); break;
    case 'chgame': case 'chtara': { const g = n => readFileSync(new URL('../src/mods/' + n, import.meta.url), 'utf8'), c1 = g('chess.js'), c2 = g('chess2.js'), K = new Function(c1.slice(0, c1.indexOf('/* pieces, drawn')) + c2.slice(c2.indexOf('/*CH2CORE*/'), c2.indexOf('/*CH2CORE-END*/')) + ';return {fenP,legal,cgBedava}')();
      if (!isStr(s.h) || !isStr(s.b)) err(where, s.t + ': h/b'); checkText(where, s.b);
      if (s.t === 'chgame' && s.fen && !K.legal(K.fenP(s.fen)).length) err(where, 'chgame: hamle yok');
      if (s.t === 'chtara') s.tur.forEach((f, i) => { const n = K.cgBedava(K.fenP(f), s.kim === 'w').length; if (n < 1 || n > 3) err(where, `chtara: ${i + 1}. konumda ${n} bedava taş`); }); break; }
    case 'dmgame': if (!isStr(s.h) || !isStr(s.b)) err(where, 'dmgame: h/b'); checkText(where, s.b); if (s.pos && !/^[wbWB.]{64}$/.test(s.pos)) err(where, 'dmgame: 64 karakterlik konum değil'); break;
    case 'tvatlas': { const f = readFileSync(new URL('../src/mods/tavla.js', import.meta.url), 'utf8'), K = new Function(f.slice(f.indexOf('/*TVCORE*/'), f.indexOf('/*TVCORE-END*/')) + ';return {tvNew,tvMove,tvKey,tvFinals}')();
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'tvatlas: h/b'); checkText(where, s.b);
      s.tur.forEach((q, i) => { const S0 = K.tvNew(q.pos || s.pos || { me: { 24: 2, 13: 5, 8: 3, 6: 5 }, op: { 1: 2, 12: 5, 17: 3, 19: 5 } }), F = K.tvFinals(S0, q.d); q.iyi.forEach(m => { if (!F.has(K.tvKey(m.reduce((Z, [f, t]) => K.tvMove(Z, f, t), S0)))) err(where, `tvatlas: ${i + 1}. zarda yasal olmayan cevap ${JSON.stringify(m)}`); }); }); break; }
    case 'dktara': case 'dkele': case 'dkcoz': { const g = n => readFileSync(new URL('../src/mods/' + n, import.meta.url), 'utf8'), x = g('sudoku.js'), y = g('sudoku2.js'), K = new Function(x.slice(x.indexOf('/*DKCORE*/'), x.indexOf('/*DKCORE-END*/')) + y.slice(y.indexOf('/*DK2CORE*/'), y.indexOf('/*DK2CORE-END*/')) + y.match(/^function dkAdim2.*$/m)[0] + ';return {dkCount,dkParse,dkMantik,dkZorunlu,dkAdim2}')();
      if (!isStr(s.h) || !isStr(s.b)) err(where, s.t + ': h/b'); checkText(where, s.b);
      for (const q of s.tur || [s]) if (K.dkCount(K.dkParse(q.g).a, 9, 2).cnt !== 1) err(where, s.t + ': tek çözümlü değil');
      if (s.t === 'dktara') s.tur.forEach((q, i) => { if (K.dkZorunlu(q.g, q.d).length < 2) err(where, `dktara: ${i + 1}. turda ${q.d} için az yer`); });
      if (s.t === 'dkele') s.tur.forEach((q, i) => { if (!K.dkAdim2(q.g, q.tek)) err(where, `dkele: ${i + 1}. konumda ${q.tek} yok`); });
      if (s.t === 'dkcoz' && !K.dkMantik(s.g).ok) err(where, 'dkcoz: öğretilen tekniklerle bitmiyor'); break; }
    case 'vavien': case 'mutfak': case 'ledsec': { if (!isStr(s.h) || !isStr(s.b)) err(where, s.t + ': h/b'); checkText(where, s.b);
      if (s.t === 'mutfak') { const W = n => (s.cih.find(c => c.n === n) || { w: NaN }).w, w = s.sol.reduce((a, n) => a + W(n), 0); if (!(w / 220 <= 16) || s.sol.length < s.min || s.ac.some(n => !s.sol.includes(n))) err(where, 'mutfak: örnek çözüm geçmiyor'); if (s.cih.reduce((a, c) => a + c.w, 0) / 220 <= 16) err(where, 'mutfak: hepsi birden sığıyor'); }
      break; }
    case 'kgel': case 'kgpisti': case 'kgakis': case 'kgihale': case 'kgceza': case 'kgbj': case 'kgkasa': case 'kgsay': case 'kgkaris': case 'kgyedi': case 'kgkonken': case 'kgfal': {
      const K = KTK(); if (!isStr(s.h) || !isStr(s.b)) { err(where, s.t + ': h/b'); break; } checkText(where, s.b);
      const el13 = e => { const c = e.split(' '); if (c.length !== 13 || new Set(c).size !== 13 || c.some(q => !K.kgOk(q))) err(where, `${s.t}: 13 kart değil: ${e}`); };
      if (s.t === 'kgel') { if (s.tur !== 'batak' && s.tur !== 'maca' && !K.KTT[s.tur]) err(where, 'kgel: tur'); if (s.tur === 'batak' && !s.ihale && !(s.koz && s.bid)) err(where, 'kgel: koz/bid ya da ihale'); if (s.el) el13(s.el); }
      if (s.t === 'kgfal' && !K.flDene(K.flKur(s.seed), 30, K.rng(5))) err(where, 'kgfal: bu dağıtım çözülemiyor');
      if (s.t === 'kgakis') for (const q of s.tur) if (!K.ktHafiza(q.n, q.seed)) err(where, 'kgakis: bu tohumla tek cevaplı el yok');
      if (s.t === 'kgihale' || s.t === 'kgceza') s.el.forEach(el13);
      if (s.t === 'kgceza') s.el.forEach((e, i) => { const o = K.ktCezalar(e.split(' '), 160), OR = { rifki: 80, kiz: 100, erkek: 120, kupa: 97.5, elalmaz: 162.5, son2: 90 }, r = Object.keys(OR).map(t => o[t] - OR[t]).sort((a, b) => a - b); if (r[1] - r[0] < 15) err(where, `kgceza: ${i + 1}. elde iki ceza birbirine yakın`); });
      break; }
    case 'ttisik': case 'ttsula': case 'ttiklim': case 'ttrecete': case 'ttsodyum': case 'ttplan': case 'tthesap': case 'ttsera': {
      const src = readFileSync(new URL('../src/mods/sera.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*TTCORE*/'), src.indexOf('/*TTCORE-END*/')) + ';return {ttDli,ttKwh,TTGUN,ttSu,ttIklim,ttRec,ttRecOk,ttNa,TTP};')();
      if (!isStr(s.h)) { err(where, s.t + ': h'); break; } checkText(where, s.b);
      if (s.t === 'ttisik') { let n = 0; for (let h = 0; h <= 24; h++) for (let p = 0; p <= 400; p += 20) { const d = K.ttDli(s.gunes, p, h); if (d >= s.dli[0] && d <= s.dli[1] && K.ttKwh(p, h) <= s.kwh && 24 - Math.max(h, s.gundouz || 10) >= s.kar) n++; } if (!n) err(where, 'ttisik: çözüm yok'); if (s.gunes >= s.dli[0]) err(where, 'ttisik: lambasız geçiyor'); }
      if (s.t === 'ttsula') { const ok = (m, a) => K.TTGUN.every(g => { const d = K.ttSu(m, a, g).d; return d >= 0.15 && d <= 0.35; }); if (!ok(1, 2.9)) err(where, 'ttsula: 2,9 ml çözüm değil'); for (let a = 10; a <= 100; a++) if (ok(0, a)) err(where, 'ttsula: saatle de oluyor'); }
      if (s.t === 'ttiklim') { const iyi = a => { const q = K.ttIklim(s.dis, a[0] / 100, a[1] / 100, a[2] / 100, a[3]); return q.T >= s.sic[0] && q.T <= s.sic[1] && q.vpd >= s.acik[0] && q.vpd <= s.acik[1]; }; if (!iyi(s.sol)) { const q = K.ttIklim(s.dis, s.sol[0] / 100, s.sol[1] / 100, s.sol[2] / 100, s.sol[3]); err(where, `ttiklim: çözüm tutmuyor ${q.T.toFixed(1)} ${q.vpd.toFixed(2)}`); } if (iyi([0, 0, 0, 0])) err(where, 'ttiklim: başta zaten iyi'); }
      if (s.t === 'ttrecete') { if (!K.ttRecOk(K.ttRec(s.sol, s.su), s.hedef)) err(where, 'ttrecete: örnek çözüm tutmuyor'); if (K.ttRecOk(K.ttRec([0, 0, 0, 0, 0], s.su), s.hedef)) err(where, 'ttrecete: boş geçiyor'); }
      if (s.t === 'ttsodyum') { const n = Math.max(...K.ttNa(s.na, s.sol[0], s.sol[1])); if (!(n < 8 && s.sol[1] <= s.en && s.sol[0] <= s.yag)) err(where, 'ttsodyum: örnek çözüm tutmuyor ' + n); if (Math.max(...K.ttNa(s.na, 0, s.en)) < 8) err(where, 'ttsodyum: yağmur suyu olmadan da oluyor'); }
      if (s.t === 'ttplan') s.tur.forEach((t, i) => { checkText(where, t.b); checkText(where, t.ex); const o = { ...K.TTP, ...(t.ayar || {}) }, g = o.isi + o.isci + o.diger + (t.yil ? o.yat / t.yil : 0), c = t.coz === 'verim' ? g / o.fiyat / 1000 : g / o.verim / 1000, v = Math.ceil(c / t.ar[2] - 1e-6) * t.ar[2]; if (v < t.ar[0] || v > t.ar[1] || t.bas === v) err(where, `ttplan ${i + 1}: cevap ${v} aralıkta değil ya da başta seçili`); if (!t.t.includes(String(v))) err(where, `ttplan ${i + 1}: metin "${t.t}", hesap ${v}`); });
      if (s.t === 'ttsera') { const oyna = f => { let S = s.bas, V = 0, P = 0; s.hafta.forEach((h, j) => { const e = h.o[f(h, j)][1]; S = Math.max(5, Math.min(100, S + (e.s || 0))); V = Math.max(0, V + (e.k || 0) + s.taban * S / 100); P += (e.p || 0) - s.gider; }); return V * s.fiyat + P; };
        const en = oyna(() => 0), k1 = oyna(() => 1), k2 = oyna(() => 2), uc = oyna((h, j) => j % 4 === 3 ? 1 : 0); if (en < s.hedef * 1.05) err(where, 'ttsera: en iyi yol hedefe yetmiyor ' + Math.round(en)); if (k1 >= s.hedef || k2 >= s.hedef) err(where, 'ttsera: kötü yol geçiyor'); if (process.env.TT) console.log('ttsera', Math.round(en), Math.round(uc), Math.round(k1), Math.round(k2)); s.hafta.forEach((h, i) => { checkText(where, h.b); h.o.forEach(o => checkText(where, o[2])); }); }
      break; }
    case 'fhsavun': case 'fhtop': case 'fhgemi': case 'fhlagim': {
      const src = readFileSync(new URL('../src/mods/kusatma.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*FHCORE*/'), src.indexOf('/*FHCORE-END*/')) + ';return {fhHasar,fhGemi};')();
      if (!isStr(s.h) || !isStr(s.b)) { err(where, s.t + ': h/b'); break; } checkText(where, s.b); checkText(where, s.ex);
      if (s.t === 'fhsavun') { const T = a => a.reduce((x, y) => x + y, 0), ac = v => v.map((q, i) => q >= s.ihtiyac[i] ? -1 : i).filter(i => i >= 0), iyi = v => { const a = ac(v); return !a.length || (s.feda != null && a.length === 1 && a[0] === s.feda); }; if (T(s.sol) > s.top || T(s.bas) > s.top || !iyi(s.sol) || iyi(s.bas)) err(where, 'fhsavun: çözüm ya da başlangıç yanlış'); if (s.feda != null && T(s.ihtiyac) <= s.top) err(where, 'fhsavun: feda gereksiz, herkese yetiyor'); if (s.sol.concat(s.bas).some(q => q % 2)) err(where, 'fhsavun: sayılar ikişer değişiyor'); s.neden.forEach(q => checkText(where, q)); }
      if (s.t === 'fhtop') { if (K.fhHasar(s.sol).n < s.hedef) err(where, 'fhtop: çözüm yıkmıyor'); if (K.fhHasar([[30, 6], [30, 6], [30, 6]]).n >= s.hedef || K.fhHasar([[8, 6], [30, 6], [52, 6]]).n >= s.hedef) err(where, 'fhtop: aynı yer ya da dağınık atış da geçiyor'); }
      if (s.t === 'fhgemi') { if (!(K.fhGemi(1, s.sol).saat <= 9)) err(where, 'fhgemi: çözüm geceye sığmıyor'); for (let k = 50; k <= 350; k += 10) if (K.fhGemi(0, k).saat <= 9) err(where, 'fhgemi: yağsız da oluyor'); }
      if (s.t === 'fhlagim') s.tur.forEach((q, i) => { if (!(q.tas >= 2 && q.yer >= 0 && q.yer <= 9 && isStr(q.ex))) err(where, 'fhlagim tur ' + (i + 1)); });
      break; }
    case 'flkadraj': case 'flkurgu': case 'flaks': case 'flisik': {
      if (!isStr(s.h)) { err(where, s.t + ': h'); break; } if (s.b) checkText(where, s.b); checkText(where, s.ex);
      (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); if (!isStr(q.b) || !isStr(q.ex)) err(where, `${s.t} ${i + 1}: b, ex`); });
      if (s.t === 'flkadraj') s.tur.forEach((q, i) => { const z = (q.z[0] + q.z[1]) / 2, x = Math.max(240 / z, Math.min(480 - 240 / z, q.x)), y = Math.max(135 / z, Math.min(270 - 135 / z, q.y)); if (Math.hypot(x - q.x, (y - q.y) * 1.3) > q.r) err(where, `flkadraj ${i + 1}: kenar yüzünden ortalanamıyor`); if (q.z[0] <= 2.4 && q.z[1] >= 2.4 && Math.hypot(330 - q.x, (100 - q.y) * 1.3) <= q.r) err(where, `flkadraj ${i + 1}: başta zaten doğru`); });
      if (s.t === 'flkurgu') { const ks = Object.keys(s.klip); s.dogru.forEach(d => { if (d.length !== s.n || new Set(d).size !== d.length || d.some(k => !ks.includes(k))) err(where, 'flkurgu: dogru ' + d); }); if (ks.length <= s.n) err(where, 'flkurgu: çeldirici plan yok'); if (!isStr(s.genel)) err(where, 'flkurgu: genel ipucu'); Object.values(s.ipucu || {}).forEach(q => checkText(where, q)); }
      if (s.t === 'flisik') s.tur.forEach((q, i) => { const ok = 0 >= q.ana[0] && 0 <= q.ana[1] && 20 >= q.yuk[0] && 20 <= q.yuk[1] && 0.8 >= q.dol[0] && 0.8 <= q.dol[1] && !q.ark; if (ok && i === 0) err(where, 'flisik: başta zaten doğru'); });
      break; }
    case 'ssyaris': case 'sssifre': case 'ssyorunge': case 'ssalarm': {
      const src = readFileSync(new URL('../src/mods/soguk.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*SSCORE*/'), src.indexOf('/*SSCORE-END*/')) + ';return {SSAB,ssOyna,ssUcus};')();
      if (!isStr(s.h)) { err(where, s.t + ': h'); break; } if (s.b) checkText(where, s.b); checkText(where, s.ex);
      (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'ssyaris') { const n = s.yil || 8; if (K.ssOyna(() => 0, s.denetim, n).r < s.hedef) err(where, 'ssyaris: durmak hedefe yetmiyor'); if (K.ssOyna(() => 1, s.denetim, n).r >= s.hedef || K.ssOyna((y, o) => o, s.denetim, n).r >= s.hedef && !s.denetim) err(where, 'ssyaris: silahlanarak da geçiliyor'); }
      if (s.t === 'sssifre' && ([...s.soz].some(c => !K.SSAB.includes(c)) || s.soz.length !== s.anahtar.length || s.anahtar.some(k => !(k > 0 && k < 29)))) err(where, 'sssifre: soz/anahtar');
      if (s.t === 'ssyorunge') s.tur.forEach((q, i) => { const v = { yorunge: 8.2, kacis: 11.4, dus: 5 }[q.tur]; if (!v || K.ssUcus(v).sonuc !== q.tur) err(where, `ssyorunge ${i + 1}: ${q.tur} olmuyor`); if (K.ssUcus(6).sonuc === q.tur && i === 0) err(where, 'ssyorunge: başta zaten doğru'); });
      if (s.t === 'ssalarm') s.tur.forEach((q, i) => { const T = q.kay.reduce((a, k) => a + k[2], 0); if (!(q.dk > 0) || q.kay.length < 3 || (T > 0) !== !!q.gercek) err(where, `ssalarm ${i + 1}: kanıtların toplamı cevapla uyuşmuyor`); q.kay.forEach(k => checkText(where, k[1])); if (q.kay.reduce((a, k) => a + (k[3] || 4), 0) <= q.dk) err(where, `ssalarm ${i + 1}: süre hepsine yetiyor`); });
      break; }
    case 'mraciklik': case 'mrpayanda': case 'mrsacak': case 'mrdeprem': {
      const src = readFileSync(new URL('../src/mods/mimari.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*MRCORE*/'), src.indexOf('/*MRCORE-END*/')) + ';return {mrDogru,mrPay,mrSac,mrPlan,mrKatCoz,mrKat};')();
      if (!isStr(s.h)) { err(where, s.t + ': h'); break; } checkText(where, s.ex);
      s.tur.forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex);
        if (s.t === 'mraciklik') { if (!K.mrDogru(q)) err(w, 'mraciklik: çözüm yok'); Object.values(q.ret || {}).forEach(v => checkText(w, v)); }
        if (s.t === 'mrpayanda' && K.mrPay(q, q.payanda ? 0.8 : 3, q.payanda ? 20 : 0)) err(w, 'mrpayanda: örnek çözüm tutmuyor');
        if (s.t === 'mrsacak') { let v = 0; for (let c = 0; c <= 30; c++) if (!K.mrSac(q, c / 10)) v++; if (!v || !K.mrSac(q, 0)) err(w, 'mrsacak: çözüm yok ya da başta çözülü'); }
        if (s.t === 'mrdeprem') { if (q.tip === 'plan' ? K.mrPlan([0, 2, 4, 6].slice(0, q.n)) : !K.mrKatCoz(q)) err(w, 'mrdeprem: çözüm yok'); } });
      break; }
    case 'djsentez': case 'djadim': case 'djesle': case 'djgecis': case 'djset': {
      const src = readFileSync(new URL('../src/mods/dj.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*DJCORE*/'), src.indexOf('/*DJCORE-END*/')) + ';return {djYol,djNe,djGec,DJIYI,djSesFark};')();
      if (!isStr(s.h)) { err(where, s.t + ': h'); break; } checkText(where, s.ex);
      if (s.t === 'djgecis') { checkText(where, s.b); if (K.djGec(K.DJIYI, 96)) err(where, 'djgecis: örnek geçiş tutmuyor'); break; }
      if (s.t === 'djset') { checkText(where, s.b); if (!K.djYol(s, [])) err(where, 'djset: çözüm yok'); break; }
      s.tur.forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex);
        if (s.t === 'djadim' && Object.values(q.v).some(r => !/^[x.]{16}$/.test(r))) err(w, 'djadim: her satır 16 adım');
        if (s.t === 'djsentez' && !['saw', 'square', 'sine'].includes(q.h.d)) err(w, 'djsentez: dalga');
        if (s.t === 'djesle' && (Math.abs(q.a / q.c - 1) > 0.058 || Math.abs(q.a - q.c) < 1)) err(w, 'djesle: hız farkı'); });
      break; }
    case 'ahpanel': case 'ahraf': case 'ahkesim': case 'ahbirles': case 'ahtabure': {
      const src = readFileSync(new URL('../src/mods/ahsap.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*AHCORE*/'), src.indexOf('/*AHCORE-END*/')) + ';return {ahPan,ahRaf,ahRafCoz,ahSig,ahPayCoz,ahJ,ahTab,AHK};')();
      if (!isStr(s.h) || !Array.isArray(s.tur)) { err(where, s.t + ': h, tur'); break; } checkText(where, s.ex);
      s.tur.forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex); if (!isStr(q.b) || !isStr(q.ex)) err(w, 'b, ex');
        if (s.t === 'ahpanel') { let v = 0; for (let g = 0; g <= 16; g++) if (!K.ahPan(q, g / 2)) v++; if (!v || !K.ahPan(q, 0)) err(w, 'ahpanel: çözüm yok ya da başta çözülü'); }
        if (s.t === 'ahraf') { checkText(w, q.no); if (!K.ahRafCoz(q).length || !K.ahRaf(q, { malz: q.malz, kal: q.kal, destek: 0 })) err(w, 'ahraf: çözüm yok ya da başta çözülü'); }
        if (s.t === 'ahkesim') { if (q.tip === 'pay' ? !K.ahPayCoz(q) : K.ahSig(q.L, Array(q.n).fill(q.bas))) err(w, 'ahkesim: çözüm yok ya da başta çözülü'); }
        if (s.t === 'ahbirles' && !K.ahJ(q)) err(w, 'ahbirles: tutan birleşme yok');
        if (s.t === 'ahtabure' && ![...Array(25).keys()].some(a => !K.ahTab(q, a, 2))) err(w, 'ahtabure: çözüm yok'); });
      break; }
    case 'sohbet':
      if (!isStr(s.h) || !isStr(s.kisi) || !Array.isArray(s.d)) { err(where, 'sohbet: h, kisi, d'); break; }
      s.d.forEach((d, i) => { const w = `${where}.${i + 1}`; if (!d.m || !d.m.length || !d.o || d.o.length < 2) err(w, 'sohbet: m ve en az iki o'); if (!d.o.some(o => o[3] !== 0)) err(w, 'sohbet: olur cevap yok'); d.m.forEach(t => checkText(w, t)); d.o.forEach(o => o.slice(0, 3).forEach(t => checkText(w, t))); });
      break;
    case 'tbsur': case 'tbsokak': {
      const src = readFileSync(new URL('../src/mods/tabela.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*TBCORE*/'), src.indexOf('/*TBCORE-END*/')) + ';return {tbPan,tbSon,tbYolBul,tbKapi};')();
      if (s.t === 'tbsokak') { if (!isStr(s.h)) err(where, 'tbsokak: h'); s.tur.forEach((q, i) => { const w = `${where}.${i + 1}`, yol = k => k === 'cad' ? q.cad : q.sok[k], h = yol(q.hedef.yol); checkText(w, q.b); checkText(w, q.ex); if (!h || Math.ceil(q.hedef.no / 2) > h.n) err(w, 'kapı o sokakta yok'); if (!yol(q.bas.yol) || q.bas.p >= yol(q.bas.yol).n) err(w, 'başlangıç sokağın dışında'); if (q.bas.yol === q.hedef.yol && K.tbKapi(q.bas.p, 1).includes(q.hedef.no)) err(w, 'kapı başta zaten önünde'); q.sok.forEach(k => { if (k.p >= q.cad.n) err(w, 'sokak caddenin dışında'); }); }); break; }
      const A = KURS.yolag; if (!A || !isStr(s.ad) || !isStr(s.ex)) { err(where, 'tbsur: ad, ex ve kursta yolag'); break; } checkText(where, s.b); checkText(where, s.ex); (s.not || []).forEach(q => checkText(where, q));
      if (!KURS._yolok) { KURS._yolok = 1; for (const [n, d] of Object.entries(A.dugum)) { if (d.k.length < 2 || d.k.length > 3) err(where, `kavşak ${n}: 2–3 tabela olmalı`); d.k.forEach((p, i) => { if (!['yesil', 'mavi', 'beyaz', 'kahve', 'sari'].includes(p.z) || p.y.length > 4) err(where, `kavşak ${n}.${i}: renk ya da satır`); const g = K.tbSon(A, n, i); if (!g) err(where, `kavşak ${n}.${i}: çıkmaz`); else K.tbPan(A, g).forEach(q => { if (g[0] === '~' && !A.dugum[q.git]) err(where, `ara yol ${g}: ${q.git} yok`); }); if (p.git && !A.dugum[p.git]) err(where, `kavşak ${n}: ${p.git} yok`); }); } }
      const y = K.tbYolBul(A, s.bas, s.hedef); if (!y) { err(where, 'tbsur: yol yok'); break; } if (y.length > 11) err(where, `tbsur: ${y.length} ayrım, çok uzun`); if (process.env.TBSUR) console.log(s.ad, y.map(([n, i]) => n + '>' + K.tbPan(A, n)[i].y[0]).join('  '));
      for (const n of Object.keys(A.dugum)) if (!K.tbYolBul(A, n, s.hedef)) err(where, `tbsur: ${n} kavşağından ${s.hedef} bulunamıyor`);
      break; }
    case 'elbsec': case 'elbyok': {
      if (!isStr(s.h) || !Array.isArray(s.tur)) { err(where, s.t + ': h ve tur'); break; }
      s.tur.forEach((q, i) => { const w = `tur ${i + 1}`; if (!isStr(q.b) || !isStr(q.ex)) err(where, w + ': b, ex'); checkText(where, q.b); checkText(where, q.ex);
        if (s.t === 'elbsec') { if (!Array.isArray(q.o) || !q.o[q.d] || q.o.some((o, k) => !isStr(o.t) || (k !== q.d && !isStr(o.no)))) err(where, w + ': o [t, no], d'); }
        else if (!['balik', 'yilan', 'yengec'].includes(q.ne) || !isStr(q.his) || !isStr(q.ad) || (q.ne === 'balik' && !q.cm)) err(where, w + ': ne, his, ad, cm'); });
      break;
    }
    case 'elbgun': {
      if (!isStr(s.h) || !isStr(s.b) || !s.sure || !Array.isArray(s.taslar)) { err(where, 'elbgun: h, b, sure, taslar'); break; }
      s.taslar.forEach((q, i) => { if (!isStr(q.ad) || !isStr(q.b) || !isStr(q.son) || (q.cm ? !isStr(q.kural) || !isStr(q.ne) : false) || (!q.gir && !isStr(q.neden))) err(where, `taş ${i + 1}: ad, b, son, kural/neden`); checkText(where, q.b); checkText(where, q.son); });
      break;
    }
    case 'rzkol': {
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'rzkol: h ve b');
      (s.tur || []).forEach((q, i) => { if (!isStr(q.b) || !isStr(q.ex) || !Array.isArray(q.e) || q.e.some(e => !['parmak', 'bilek', 'dirsek', 'omuz'].includes(e))) err(where, `tur ${i + 1}: b, ex, e [eklem]`); checkText(where, q.b); checkText(where, q.ex); });
      break;
    }
    case 'isyuru': {
      if (!isStr(s.h) || !s.hr || !Array.isArray(s.hr.bac)) err(where, 'isyuru: h ve hr.bac');
      else if (!Array.isArray(s.dur) || s.dur.length !== s.hr.bac.length + 1) err(where, 'isyuru: durak = bacak + 1');
      else s.dur.forEach((d, i) => { if (!isStr(d.t) || !isStr(d.b)) err(where, `durak ${i + 1}: t ve b`); checkText(where, d.b); if (d.sap && (!isStr(d.sap.s) || !Array.isArray(d.sap.o) || d.sap.o.length < 2 || d.sap.o.some(o => o.length !== 3))) err(where, `durak ${i + 1}: sap s ve o [ad, yön, neden]`); });
      break;
    }
    case 'isgez': case 'iskoy': case 'isyol': case 'iskat': case 'isgit': case 'issuz': case 'isgun': {
      const src = readFileSync(new URL('../src/mods/istanbul.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*ISCORE*/'), src.indexOf('/*ISCORE-END*/')) + ';return {isEn,isGunBak,ISGUN};')();
      const Y = KURS.yerler || {}, yer = (k, w) => { if (!Y[k]) err(w || where, `yer yok: ${k}`); }; if (!isStr(s.h) || !KURS.harita) { err(where, s.t + ': h ve kursta harita'); break; } if (s.b) checkText(where, s.b); checkText(where, s.ex);
      if (s.t === 'isgez') { s.yer.forEach(k => yer(k)); (s.av || []).forEach((a, i) => { [].concat(a.yer).forEach(k => { yer(k); if (!s.yer.includes(k)) err(where, `av ${i + 1}: ${k} listede yok`); }); checkText(where, a.b); checkText(where, a.ex); if (a.ip) checkText(where, a.ip); }); }
      if (s.t === 'iskoy') s.tur.forEach(q => { yer(q.yer); checkText(where, q.b); checkText(where, q.ex); });
      if (s.t === 'isyol') s.dur.forEach((d, i) => { if (d.yer) yer(d.yer); (d.yan || []).forEach(k => yer(k)); if (!d.yer && (!d.k || !isStr(d.t))) err(where, `durak ${i + 1}: k ve t`); for (const f of ['b', 'sol', 'sag']) checkText(where, d[f]); });
      if (s.t === 'iskat') { const L = s.kat.map(k => k.k); (s.yer || []).forEach(k => yer(k)); L.forEach(k => { if (!KURS.harita.yol[k] && !KURS.harita.hat[k] && !(KURS.harita.bolge || {})[k]) err(where, 'iskat: katman yok ' + k); }); (s.tur || []).forEach(q => { [].concat(q.kat).forEach(k => { if (!L.includes(k)) err(where, 'iskat tur: ' + k); }); checkText(where, q.b); checkText(where, q.ex); }); }
      if (s.t === 'isgit') s.tur.forEach((q, i) => { const e = K.isEn(KURS.ag, q.bas, q.son); if (!e) err(where, `isgit ${i + 1}: yol yok`); else if (e.yol.length > 5) err(where, `isgit ${i + 1}: çok aktarma`); checkText(where, q.b); checkText(where, q.ex); if (process.env.ISGIT) console.log(q.bas, q.son, JSON.stringify(e)); });
      if (s.t === 'issuz') s.tur.forEach((q, i) => { const U = s.semt.filter(m => q.ist.every(f => m.e.split(' ').includes(f))).map(m => m.yer).sort().join(); if (U !== [...q.uy].sort().join()) err(where, `issuz ${i + 1}: istekler ${U} veriyor, yazılan ${q.uy}`); checkText(where, q.b); checkText(where, q.ex); });
      if (s.t === 'isgun') { let n = 0, t = 0; const L = s.yer, lim = s.sinir || K.ISGUN; L.forEach(q => yer(q.yer)); for (const a of L) for (const b of L) for (const c of L) for (const d of L) { if (new Set([a, b, c, d]).size < 4) continue; t++; const r = K.isGunBak(Y, [a, b, c, d]); if (r.kapali < 0 && !r.eksik.length && r.dk <= lim) n++; }
        const r = K.isGunBak(Y, s.cozum.map(k => L.find(q => q.yer === k))); if (r.kapali >= 0 || r.eksik.length || r.dk > lim) err(where, 'isgun: örnek çözüm olmuyor ' + JSON.stringify(r)); if (n < 4 || n / t > 0.05) warn(where, `isgun: ${n}/${t} plan geçiyor`); }
      break; }
    case 'mnbordro': case 'mntaksit': case 'mnaraba': case 'mnraf': case 'mnyil': {
      const src = readFileSync(new URL('../src/mods/para3.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*P3CORE*/'), src.indexOf('/*P3CORE-END*/')) + ';return {p3Net,p3EnKisa,p3Km,p3Yil,p3YilOk,p3Hepsi};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); if (q.ex) checkText(`${where}.${i + 1}`, q.ex); (q.sec || []).forEach(z => checkText(`${where}.${i + 1}`, z[2])); });
      if (s.t === 'mnbordro') s.tur.forEach((q, i) => { if (q.tip === 'brut') { let n = 0; for (let b = 43000; b <= 150000; b += 500) { const v = K.p3Net(b, 1, s.kural).net; if (v >= q.hedef && v <= q.hedef * 1.025) n++; } if (!n || n > 6) err(where, `tur ${i + 1}: ${n} brüt uyuyor`); } else { const N = [...Array(12)].map((_, k) => K.p3Net(q.brut, k + 1, s.kural).net); if (!N.some((v, k) => k && v < N[k - 1] - 1)) err(where, `tur ${i + 1}: düşüş yok`); } });
      if (s.t === 'mntaksit') s.tur.forEach((q, i) => { const n = K.p3EnKisa(q); if (!n || n < 4 || n === q.bas) err(where, `tur ${i + 1}: süre ${n}`); });
      if (s.t === 'mnaraba') { const d = K.p3Km(s); if (!(d > 4000 && d < 28000)) err(where, 'mnaraba: kesişim ' + d); }
      if (s.t === 'mnraf') s.tur.forEach((q, i) => { const F = q.u.map(u => u[3] / u[1] * u[4]).sort((a, b) => a - b); if (F[1] - F[0] < F[0] * 0.01) err(where, `raf ${i + 1}: fark çok az`); });
      if (s.t === 'mnyil') { const H = K.p3Hepsi(s), n = H.filter(l => K.p3YilOk(s, K.p3Yil(s, l))).length; if (n < 3 || n / H.length > 0.15) err(where, `mnyil: ${n}/${H.length}`); }
      break; }
    case 'djbas': case 'djmiks': case 'djduzen': case 'djdilim': {
      const src = readFileSync(new URL('../src/mods/dj2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*DKCORE*/'), src.indexOf('/*DKCORE-END*/')) + ';return {dkBas,dkMiks,dkDuzen,DKS,DKK};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'djbas') s.tur.forEach((q, i) => { if (q.tip === 'kopya' && (q.h.length !== 16 || q.h.some((v, k) => v >= q.nota.length || (v >= 0 && K.DKK.includes(k))))) err(where, `bas ${i + 1}`); });
      if (s.t === 'djmiks') s.tur.forEach((q, i) => { let n = 0; for (let a = 0; a <= 10; a++) for (let b = 0; b <= 10; b++) for (let c = 0; c <= 10; c++) for (let d = 0; d <= 10; d++) if (K.dkMiks([a, b, c, d], [0, 0, 1, 1], q.kes) === 'tamam') n++; if (n < 20 || K.dkMiks(q.bas, [0, 0, 0, 0], q.kes) === 'tamam') err(where, `miks ${i + 1}: ${n}`); });
      if (s.t === 'djdilim') s.tur.forEach((q, i) => { if (q.sira.length !== 8 || [...q.sira].sort().join() !== [...q.bas].sort().join() || q.sira === q.bas || [...q.sira].some(c => !K.DKS[c])) err(where, `dilim ${i + 1}`); }); break; }
    case 'pydokun': case 'pypedal': case 'pyfa': case 'pyzemin':
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); if (!['dag', 'yanki', 'vals'].includes(q.tip) || !/^([A-G]#?\d ?){8,9}$/.test(q.n) || (q.tip === 'vals' && q.n.split(' ').length % 3)) err(where, `dokunuş ${i + 1}`); });
      if (s.t === 'pypedal' && (s.ak.length < 5 || s.ad.length !== s.ak.length)) err(where, 'pypedal: ak/ad');
      if (s.t === 'pyzemin') { const PC = n => ({ C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }[n[0]] + (n[1] === '#' ? 1 : 0)) % 12; s.ol.forEach((o, i) => { if (!o.uy.length || o.uy.some(u => !s.ak[u])) return err(where, `ölçü ${i + 1}: akor`); const L = o.n.split(' ').map(q => q.split(':')), top = L.reduce((a, q) => a + +q[1], 0); if (Math.abs(top - 4) > 0.01) err(where, `ölçü ${i + 1}: ${top} vuruş`); const say = u => L.reduce((a, q) => a + (s.ak[u].split('+').map(PC).includes(PC(q[0])) ? +q[1] : 0), 0); if (o.uy.some(u => say(u) < 1.5)) err(where, `ölçü ${i + 1}: akor ezgiyi taşımıyor`); }); } break;
    case 'dbakort': case 'dbyuvar': case 'dbcevap':
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); if (s.t === 'dbcevap' && (!/^D[DTk.]+$/.test(q.d) || (q.grp && [...q.grp].reduce((a, b) => a + +b, 0) !== q.d.length))) err(where, `cevap ${i + 1}`); });
      if (s.t === 'dbakort' && (s.bas.length !== 6 || new Set(s.bas).size < 3)) err(where, 'dbakort: bas'); break;
    case 'flmercek': case 'fltakip': case 'flkesme': case 'flstop': case 'flrenk': {
      const src = readFileSync(new URL('../src/mods/film2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*FMCORE*/'), src.indexOf('/*FMCORE-END*/')) + ';return {fmMerSon};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'flmercek') s.tur.forEach((q, i) => { let n = 0; const L = q.tip === 'yuz' ? [0.2, 3] : [0.7, 14]; for (let f = 16; f <= 135; f += 3) for (let d = L[0]; d <= L[1]; d += 0.05) if (K.fmMerSon(q, f, d) === 'tamam') n++; if (n < 8 || K.fmMerSon(q, q.bf, q.bd) === 'tamam') err(where, `mercek ${i + 1}: ${n}`); });
      if (s.t === 'flkesme') s.tur.forEach((q, i) => { if (!['el', 'ses'].includes(q.tip)) err(where, `kesme ${i + 1}`); });
      if (s.t === 'flrenk') s.tur.forEach((q, i) => { const o = { isi: 0, doy: 1, kon: 1 }; if (!isStr(q.ip) || ['isi', 'doy', 'kon'].every(k => o[k] >= q[k][0] && o[k] <= q[k][1])) err(where, `renk ${i + 1}`); }); break; }
    case 'alarama': case 'albutce': case 'alyirtik': case 'albalon': case 'alkur': {
      const src = readFileSync(new URL('../src/mods/almanya2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*ALCORE*/'), src.indexOf('/*ALCORE-END*/')) + ';return {alYil,alSon};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'alarama') s.tur.forEach((q, i) => { if (q.x.length !== q.k.length - 1 || q.k.some(k => k.length !== 5)) err(where, `kart ${i + 1}`); });
      if (s.t === 'albutce') s.tur.forEach((q, i) => { if (K.alYil(q, q.gonMin, q.mesMax) > q.yil || K.alYil(q, q.gonMin + (q.gonBas || 0), 0) <= q.yil) err(where, `bütçe ${i + 1}`); });
      if (s.t === 'alyirtik') s.tur.forEach((q, i) => { if (q.sat.length < 5 || q.sat.length > 7 || q.o.length < 3) err(where, `yırtık ${i + 1}`); });
      if (s.t === 'albalon') s.tur.forEach((q, i) => { let n = 0; for (let v = 800; v <= 5600; v += 100) if (K.alSon(q, v, 90) === 'uctu') n++; if (!n || K.alSon(q, q.bas, 100) === 'uctu') err(where, `balon ${i + 1}: ${n}`); }); break; }
    case 'amrsecim': case 'amrvagon': case 'amrsaat': case 'amrbant': case 'amrmarj': {
      const src = readFileSync(new URL('../src/mods/amerika.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*AMRCORE*/'), src.indexOf('/*AMRCORE-END*/')) + ';return {amrSec,amrYol,amrBolum,amrMarj};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach(q => { checkText(where, q.b); checkText(where, q.ex); });
      if (s.t === 'amrsecim') { let n = 0; const go = (G, k, r) => { if (k === s.eya.length) { const q = K.amrSec(s.eya, G); if (q.d >= q.gerek) { n++; if (q.oy >= 50) err(where, 'seçim: oy çoğunluğu'); } return; } for (let v = 0; v <= r; v++) { G[k] = v; go([...G], k + 1, r - v); } }; go([], 0, s.gez); if (!n || n > 40) err(where, `seçim yolu: ${n}`); }
      if (s.t === 'amrvagon') { if (K.amrYol({ d: 30, yem: 660, al: [0, 1, 2], mola: true }).son) err(where, 'vagon çözümsüz'); if (!K.amrYol({ d: 10, yem: 400, al: [2, 3], mola: false }).son) err(where, 'vagon kendiliğinden'); }
      if (s.t === 'amrsaat') s.tur.forEach((q, i) => { const d = q.bas + q.sur + (q.dil ? 60 : (q.c[1] - q.a[1]) * 4); if (Math.abs(d - q.dog) > q.tol) err(where, `saat ${i + 1}: ${d}`); });
      if (s.t === 'amrbant') s.tur.forEach((q, i) => { let en = 99; const b = q.bol >= 0, N = q.is.length + (b ? 1 : 0); for (let z = 0; z < 1 << N; z += 2) { const L = []; for (let j = 1; j < N; j++) if (z >> j & 1) L.push(j); if (L.length < q.isci) en = Math.min(en, K.amrBolum(q, L, b).mx); } if (en !== q.hedef) err(where, `bant ${i + 1}: ${en}`); });
      if (s.t === 'amrmarj') { let n = 0; for (let m = 10; m <= 100; m += 5) { const q = K.amrMarj(m / 100); if (q.bit < 0 && q.tepe >= 1250) n++; } if (!n) err(where, 'marj çözümsüz'); }
      break; }
    case 'iskfiyat': case 'iskyer': case 'isknakit': case 'iskhuni': case 'iskplan': {
      const src = readFileSync(new URL('../src/mods/isyeri.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*ISKCORE*/'), src.indexOf('/*ISKCORE-END*/')) + ';return {isFiyat,isYer,isYeni,isAy,isSon,isHuni,ISI};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach(q => { checkText(where, q.b); checkText(where, q.ex); });
      if (s.t === 'iskfiyat') s.tur.forEach((q, i) => { let n = 0; for (let f = 10; f <= 3000; f += 10) { const k = K.isFiyat(q, f).kal; if (k >= q.en && k <= q.cok) n++; } if (n < 3) err(where, `fiyat ${i + 1}: ${n}`); });
      if (s.t === 'iskyer') { const L = s.yer.map(q => K.isYer(s, q)); if (L.indexOf(Math.max(...L)) !== s.dogru || L[s.dogru] <= 0 || L.filter(v => v > 0).length !== 1) err(where, `yer ${L.map(Math.round)}`); }
      if (s.t === 'isknakit') { let en = 0; const go = (D, d) => { if (d === 6) { en = Math.max(en, K.isSon(D)); return; } for (const a of [100, 180, 260]) for (const p of [0, 1]) { const E = { ...D, al: [...D.al] }; K.isAy(E, a, p); if (!E.son) go(E, d + 1); } }; go(K.isYeni(), 0); if (en < s.hedef) err(where, `nakit en çok ${en}`); }
      if (s.t === 'iskhuni') { let n = 0; for (let a = 0; a < 5; a++) for (let b = a + 1; b < 5; b++) if (K.isHuni([a, b]).mal <= s.kar) n++; if (n !== 1) err(where, `huni ${n}`); }
      break; }
    case 'evkgez': case 'evkgunes': case 'evkkredi': case 'evkkira': case 'evklis': {
      const src = readFileSync(new URL('../src/mods/evara.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*EVKCORE*/'), src.indexOf('/*EVKCORE-END*/')) + ';return {evKredi,evBas,evIlkYil,evSart};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach(q => { checkText(where, q.b); checkText(where, q.ex); });
      if (s.t === 'evkgez') { const n = s.yer.reduce((a, q) => a + Object.values(q[2]).filter(v => v[1]).length, 0); if (!n || n >= s.hamle || s.hamle >= s.yer.length * 4) err(where, `gezi ${n}/${s.hamle}`); s.yer.forEach(q => Object.values(q[2]).forEach(v => checkText(where, v[0]))); }
      if (s.t === 'evkgunes') s.tur.forEach((q, i) => { let n = 0; for (let y = 0; y < 360; y += 15) if (q.sart.every(r => K.evSart(y, r))) n++; if (!n || n > 10 || q.sart.every(r => K.evSart(0, r))) err(where, `güneş ${i + 1}: ${n}`); });
      if (s.t === 'evkkredi') s.tur.forEach((q, i) => { let n = 0, m = 0; const st = q.fiy > 4000 ? 100 : 50; for (let p = 0; p <= Math.min(q.birikim, q.fiy); p += st) for (let a = 12; a <= 120; a += 12) { m++; if (!K.evKredi(q, p, a).hata) n++; } if (!n || n / m > 0.3) err(where, `kredi ${i + 1}: ${n}/${m}`); });
      if (s.t === 'evkkira') s.tur.forEach((q, i) => { const v = q.ara === 'yil' ? K.evIlkYil(q, 15) : K.evBas(q); if (v < q.ar[0] || v > q.ar[1]) err(where, `kira ${i + 1}: ${v}`); });
      if (s.t === 'evklis') [s.ortak, s.kira, s.satin].forEach(L => L.forEach(q => { checkText(where, q[0]); if (![1, 2, 3].includes(q[1])) err(where, 'liste ağırlığı'); }));
      break; }
    case 'dvtav': case 'dvdov': case 'dvsu': case 'dvagiz': case 'dvbile': {
      const src = readFileSync(new URL('../src/mods/demirci.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*DVCORE*/'), src.indexOf('/*DVCORE-END*/')) + ';return {dvYeni,dvVur,dvHata,dvTamam,DVHED,dvSu,dvAgiz,dvBYeni,dvBile};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); if (s.b !== undefined) checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex);
      if (s.t === 'dvtav' && !(s.vur >= 8 && s.tavmax >= 2 && s.vur / s.tavmax <= 5)) err(where, 'vur / tavmax');
      if (s.t === 'dvbile') { const S = K.dvBYeni(); for (const g of [0, 1, 2]) for (const y of 'LLLRRR') K.dvBile(S, g, y, s.aci, s.aci); K.dvBile(S, 3, 'L', s.aci, s.aci); if (S.k < 95 || S.c) err(where, `bile ${S.k}`); }
      (s.tur || []).forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex); let n = 0, m = 0;
        if (s.t === 'dvdov') { if (!K.DVHED[q.hedef]) return err(w, 'hedef'); let L = [K.dvYeni()], v = 0; const c = P => K.dvHata(P, q.hedef).reduce((a, e) => a + (e < -2.6 ? (e + 2.6) ** 2 * 50 : e > 2.6 ? e - 2.6 : 0), 0); while (v < q.vur && !L.some(P => K.dvTamam(P, q.hedef))) { v++; const M = new Map(); for (const P of L) for (const al of ['yuz', 'kenar', 'uc']) for (let k = 0; k < (al === 'uc' ? 1 : 14); k++) { const Q = K.dvVur(P, k, al); M.set(Q.join(), Q); } L = [...M.values()].sort((a, b) => c(a) - c(b)).slice(0, 200); } if (!L.some(P => K.dvTamam(P, q.hedef)) || v > q.vur - 1) err(w, `döv ${v}/${q.vur}`); return; }
        if (s.t === 'dvsu') for (let T = 650; T <= 1050; T += 10) for (const o of ['su', 'yag', 'hava']) for (let t = 0; t <= 420; t += 10) for (const d of [0, 1]) { m++; if (!K.dvSu(q, T, o, t, d)) n++; }
        if (s.t === 'dvagiz') for (let a = 8; a <= 40; a++) for (let k = 2; k <= 30; k++) { m++; if (!K.dvAgiz(q, a, k / 10)) n++; }
        if (!n || n / m > 0.25) err(w, `${s.t} ${n}/${m}`); });
      break; }
    case 'gybul': {
      const src = readFileSync(new URL('../src/mods/giyim.js', import.meta.url), 'utf8'), f = new Function(src.slice(src.indexOf('/*GYBUL*/'), src.indexOf('/*GYBUL-END*/')) + ';return gyBul;')();
      if (!isStr(s.h)) err(where, 'h');
      (s.tur || []).forEach((q, i) => { const w = `${where}.${i + 1}`; ['b', 'ex', 'ip'].forEach(k => { if (!isStr(q[k])) err(w, k); else checkText(w, q[k]); }); if (!GORSEL[q.g]) err(w, 'resim yok: ' + q.g);
        if (!q.p.length || q.p.some(p => f(q, p[0], p[1], 1) !== '')) err(w, 'p'); (q.y || []).forEach((y, k) => { if (!isStr(y[3])) err(w, 'y'); else checkText(w, y[3]); if (f(q, y[0], y[1], 1) !== k) err(w, `yanlış yer ${k + 1} başka bir yerin içinde`); });
        let n = 0; for (let a = 0; a < 40; a++) for (let b = 0; b < 40; b++) if (f(q, a / 40, b / 40, 0.8) === '') n++; if (n / 1600 > 0.2) err(w, 'doğru yer çok geniş'); });
      break; }
    case 'gykat': case 'gyliste': case 'gyara': {
      if (!isStr(s.h)) err(where, s.t + ': h'); if (s.b !== undefined) checkText(where, s.b); if (s.bos !== undefined) checkText(where, s.bos);
      (s.u || []).forEach((u, i) => { const w = `${where}.${u.t || i + 1}`; if (!GORSEL[u.g]) err(w, 'resim yok: ' + u.g); if (!isStr(u.t) || !(u.tr || []).length || !isStr(u.b) || !isStr(u.k)) err(w, 't, b, tr, k'); checkText(w, u.b); checkText(w, u.k); (u.yok || []).forEach(q => { if (q.length !== 2) err(w, 'yok'); }); if (s.gr && s.t === 'gykat' && !s.gr[u.z]) err(w, 'z'); });
      if (s.t !== 'gyara' && !(s.u || []).length) err(where, 'u');
      if (s.t === 'gyara') (s.tur || []).forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex); if (!GORSEL[q.g]) err(w, 'resim yok: ' + q.g); if (q.k.filter(k => k[1] === 'e').length < 2 || q.k.filter(k => k[1] === 'y').length < 2) err(w, 'e, y'); q.k.forEach(k => { if (k[1] === 'y') { if (!isStr(k[2])) err(w, 'neden: ' + k[0]); else checkText(w, k[2]); } }); });
      break; }
    case 'gysec': case 'gykalip': case 'gyrenk': case 'gykolye': case 'gydolap': case 'gytak': {
      const src = readFileSync(new URL('../src/mods/giyim.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*GYCORE*/'), src.indexOf('/*GYCORE-END*/')) + ';return {GYBED,gyKalip,GYR,gyRenk,gyKolye,GYD,GYBUT,GYHED,gyKombin,gyTutar,GYT,gyTak};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); if (s.b !== undefined) checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex);
      (s.tur || []).forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex); let n = 0, m = 0;
        if (s.t === 'gysec') { if (!q.o || q.o.length < 2 || q.o.length > 3 || !q.o[q.d]) return err(w, 'o, d'); q.o.forEach((o, k) => { if (!isStr(o.t) || (k !== q.d && !isStr(o.no))) err(w, 'o: t, no'); checkText(w, o.t); if (o.no) checkText(w, o.no); }); return; }
        if (s.t === 'gykalip') for (const b of K.GYBED) for (let d = -8; d <= 2; d++) for (let k = -4; k <= 2; k++) { m++; if (!K.gyKalip(q, b, d, k)) n++; }
        if (s.t === 'gyrenk') { const A = Object.keys(K.GYR), al = k => q.sabit[k] ? [q.sabit[k]] : A; for (const u of al('ust')) for (const a of al('alt')) for (const p of al('ayak')) { m++; if (!K.gyRenk(u, a, p)) n++; } if (n / m > 0.55) err(w, `renk ${n}/${m}`); if (!n) err(w, 'renk 0'); return; }
        if (s.t === 'gykolye') for (let L = 40; L <= 80; L++) for (let k = 1; k <= 10; k++) { m++; if (!K.gyKolye(q, L, k)) n++; }
        if (s.t === 'gytak') for (let v = 0; v < 1 << K.GYT.length; v++) { const S = new Set(K.GYT.map((_, k) => k).filter(k => v >> k & 1)); m++; if (!K.gyTak(q, S)) n++; }
        if (!n || n / m > 0.25) err(w, `${s.t} ${n}/${m}`); });
      if (s.t === 'gydolap') { let n = 0; for (let v = 0; v < 1 << K.GYD.length; v++) { const S = K.GYD.map((_, k) => k).filter(k => v >> k & 1); if (K.gyTutar(S) <= K.GYBUT && K.gyKombin(S) >= K.GYHED) n++; } if (n < 20 || n > 1500) err(where, `dolap ${n}`); }
      break; }
    case 'tiddeste': case 'tidtani': case 'tidharf': case 'tidkur': case 'tidcumle': case 'tidayna': {
      const src = readFileSync(new URL('../src/mods/isaret.js', import.meta.url), 'utf8'), al = k => src.slice(src.indexOf(`/*TID${k}*/`), src.indexOf(`/*TID${k}-END*/`));
      const K = globalThis.__TID ||= new Function(al('CORE') + al('DIC') + al('GAME') + ';Object.keys(TID).forEach(a=>{const e=tidAn(a,1);if(JSON.stringify(e).includes("null"))throw Error("bozuk işaret "+a);});return {TID,TIDS,TIDYZ,tidKurBak,tidCumBak};')();
      const var_ = (w, a) => { if (!K.TID[a]) err(w, 'işaret yok: ' + a); };
      if (s.h !== undefined && !isStr(s.h)) err(where, s.t + ': h'); if (s.b !== undefined) checkText(where, s.b);
      if (s.t === 'tiddeste') { if (!s.l?.length) err(where, 'l'); s.l.forEach((q, i) => { var_(`${where}.${i + 1}`, q.ad); checkText(`${where}.${i + 1}`, q.b); }); break; }
      if (s.t === 'tidayna') { if (!s.l?.length || !isStr(s.b) || !isStr(s.h)) err(where, 'h, b, l'); s.l.forEach(a => var_(where, a)); break; }
      if (!isStr(s.h) || !s.tur?.length) err(where, s.t + ': h, tur');
      s.tur.forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex);
        if (s.t === 'tidtani') { [].concat(q.c).forEach(a => var_(w, a)); if (q.o.length < 3 || new Set(q.o).size !== q.o.length) err(w, 'o'); q.o.forEach(o => { if (!K.TID[o]) checkText(w, o); }); if (!Array.isArray(q.c) && q.o[0] !== q.c && K.TID[q.o[0]]) err(w, 'ilk seçenek doğru olmalı'); if (q.yz && !K.TIDYZ[q.yz]) err(w, 'yz'); }
        if (s.t === 'tidharf') { [...q.s, ...(q.faz || '')].forEach(a => var_(w, a)); if (q.s.length > 7) err(w, 'uzun'); }
        if (s.t === 'tidkur') { var_(w, q.ad); q.sek.forEach(k => { if (!K.TIDS[k]) err(w, 'şekil ' + k); }); if (q.yer[0][1] || q.yer[0][2] || q.har[0][1] !== 'tam' || q.ip.length !== 3) err(w, 'yer, har, ip'); q.ip.forEach(t => checkText(w, t)); Object.values(q.es || {}).forEach(a => var_(w, a)); if (K.tidKurBak([0, 0, 0]) || !K.tidKurBak([0, 1, 0])) err(w, 'kur'); if (!K.TID[q.ad].k[0].trim().startsWith(q.sek[0] + ' ')) err(w, 'ilk şekil işaretin kendi şekli değil'); }
        if (s.t === 'tidcumle') { q.kel.concat(q.faz || []).forEach(a => var_(w, a)); if (new Set(q.kel).size !== q.kel.length) err(w, 'aynı işaret iki kez'); if (!K.TIDYZ[q.yz] || K.tidCumBak(q, q.kel, q.yz) || !K.tidCumBak(q, q.kel, q.yz === 'duz' ? 'ne' : 'duz')) err(w, 'kel, yz'); } });
      break; }
    case 'bdegoz': case 'bdemes': case 'bdedur': case 'bdeses': case 'bdefark': case 'bdeyalan': case 'bdegrup': {
      const src = readFileSync(new URL('../src/mods/beden.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*BDECORE*/'), src.indexOf('/*BDECORE-END*/')) + ';return {bdeYeni,bdeAdim,bdeNot,bdeMes,bdeDur,bdeSes};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); if (s.b !== undefined) checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex);
      (s.tur || []).forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); if (s.t !== 'bdeyalan') checkText(w, q.ex); if (q.ip !== undefined) checkText(w, q.ip);
        if (s.t === 'bdegoz') { const oyna = (a, b) => { const D = K.bdeYeni(), N = q.sure || 24; while (D.T < N) K.bdeAdim(D, .05, D.T % (a + b) < a); return K.bdeNot(D); }; if (oyna(3.2, 1.5)) err(w, 'iyi ritim geçmiyor: ' + oyna(3.2, 1.5)); for (const [a, b] of [[99, 0], [0, 99], [.4, .4], [9, 2]]) if (!oyna(a, b)) err(w, `kötü ritim geçiyor ${a}/${b}`); }
        if (s.t === 'bdemes') { let n = 0; for (let m = 2; m <= 30; m++) if (!K.bdeMes(q, m / 10)) n++; if (!n || n > 8 || !isStr(q.kim)) err(w, `mesafe ${n}`); }
        if (s.t === 'bdedur') { if (q.f.length !== 4 || q.hed.length !== 4 || !K.bdeDur(q, q.f).some(v => v) || K.bdeDur(q, q.hed).some(v => v)) err(w, 'f, hed'); }
        if (s.t === 'bdeses') { if (!isStr(q.ip) || q.es.some(k => k < 0 || k > q.soz.length - 2) || K.bdeSes(q, q.es)) err(w, 'es'); if (!K.bdeSes(q, q.soz.slice(1).map((_, k) => k))) err(w, 'her yerde durak geçiyor'); }
        if (s.t === 'bdefark') { if (q.o.length !== 3 || q.no.length !== 3) err(w, 'o, no'); q.o.concat(q.no.slice(1)).forEach(t => checkText(w, t)); [q.sohbet, q.soru].forEach(t => { if (!isStr(t) || t.split('\n').some(l => l.length > 23)) err(w, 'konuşma satırı uzun'); }); const a = JSON.stringify({ ...q.k, ...q.once }), b = JSON.stringify({ ...q.k, ...q.sonra }); if (a === b) err(w, 'fark yok'); }
        if (s.t === 'bdeyalan' && (![0, 1].includes(q.y) || !isStr(q.kisa) || !q.k)) err(w, 'k, y, kisa');
        if (s.t === 'bdegrup') { if (q.g.filter(g => g.ac).length !== 1) err(w, 'tek açık grup'); q.g.forEach(g => { if (!g.ac) checkText(w, g.no); if (g.k.some(([X, Y]) => g.x + X < 28 || g.x + X > 452 || g.y + Y < 28 || g.y + Y > 262)) err(w, 'grup kenardan taşıyor'); }); } });
      if (s.t === 'bdeyalan' && s.tur.filter(q => q.y).length * 2 !== s.tur.length) err(where, 'yarısı yalan olmalı');
      break; }
    case 'atyak': case 'atdurus': case 'atkomut': case 'atpist': case 'atayak': case 'atkalk': {
      const src = readFileSync(new URL('../src/mods/atbin.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*ATBCORE*/'), src.indexOf('/*ATBCORE-END*/')) + ';return {ATBY,ATBP,atbBolge,atbYuru,atbDurus,atbYeni,atbAdim};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); if (s.b !== undefined) checkText(where, s.b);
      const L = 'A F B M C H E K'.split(' '), dur = 'A F M C H K'.split(' ');
      (s.tur || []).forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex); if (q.ip !== undefined) checkText(w, q.ip); if (q.g !== undefined) checkText(w, q.g);
        if (s.t === 'atyak') { if (K.atbBolge(q.x, q.y)) err(w, 'başlangıç bir bölgenin içinde'); let yol = 0; for (let X = -3; X <= 3; X += .5) for (let Y = -2.8; Y <= 2.8; Y += .4) for (const Z of [[.7, .9], [.7, -.9]]) { if (q.duvar && (X > 2.8)) continue; if (!K.atbBolge(X, Y) && !K.atbYuru([q.x, q.y], [X, Y], true) && !K.atbYuru([X, Y], Z, true)) yol++; } if (!yol) err(w, 'omza yol yok'); }
        if (s.t === 'atdurus') { if (!q.f || q.f.length !== 4 || q.f.some(v => Math.abs(v) > 20 || v % 2) || !K.atbDurus(q.f).some(v => v)) err(w, 'f'); }
        if (s.t === 'atkomut') { const D = K.atbYeni(); let y = 0, k = 0, d = false, bek = 0; const ok = []; for (let t = 0; t < 4000 && k < q.h.length; t++) { const g = q.h[k], on = g[1] ? (D.y > g[1] ? 3 : 1.2) : (D.y > 1 ? 6.2 : 2.1); let b = false; bek = Math.max(0, bek - .05); if (D.m >= g[0] - on || (D.y === 0 && g[1] === 0 && Math.abs(D.m - g[0]) > 2.5)) { if (D.y < g[1] && !D.bek) b = true; d = D.y > g[1] && !D.cev; if (D.y === 0 && g[1] === 0 && D.m < g[0] - 2.5 && !D.bek) b = true; } else { d = false; if (D.y === 0 && !D.bek) b = true; } K.atbAdim(D, .05, b, d); if (g[1] === 0) { if (D.y === 0 && Math.abs(D.m - g[0]) <= 2.5) { ok.push(1); k++; } else if (D.m > g[0] + 2.5) { ok.push(0); k++; } } else if (D.m >= g[0] + 4) { ok.push(D.y === g[1] ? 1 : 0); k++; } } if (ok.length !== q.h.length || ok.includes(0) || D.hata > 1) err(w, `komut çözülemiyor: ${ok} hata ${D.hata}`); }
        if (s.t === 'atpist') { const Y = q.yol.split(' '); if (Y.length < 4 || Y.some(h => !K.ATBP[h])) err(w, 'yol'); Y.slice(1).forEach((h, n) => { const a = Y[n], ia = L.indexOf(a), ib = L.indexOf(h); if (ia >= 0 && ib >= 0 && ![1, 7].includes((ia - ib + 8) % 8)) err(w, `${a}→${h} komşu değil`); }); }
        if (s.t === 'atayak') { const G = K.ATBY[q.yur]; if (!G || q.sira.flat().length !== 4 || new Set(q.sira.flat()).size !== 4) return err(w, 'sira'); const m = q.sira.map(v => G[v[0]]); if (q.sira.some(v => v.some(z => G[z] !== G[v[0]])) || m.some((v, n) => n && v <= m[n - 1])) err(w, 'sıra çizimle uyuşmuyor'); }
        if (s.t === 'atkalk' && (!['sol', 'sag'].includes(q.el) || !(q.dev >= .6 && q.dev <= 1.6))) err(w, 'el, dev'); });
      break; }
    case 'ru1812': case 'rutren': case 'rubuz': case 'rukupon': {
      const src = readFileSync(new URL('../src/mods/rusya.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*RSCORE*/'), src.indexOf('/*RSCORE-END*/')) + ';return {rsYeni,rsAdim,rsCift,rsBuz,rsPara,rsCeyrek};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); if (s.b !== undefined) checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex);
      (s.tur || []).forEach(q => { checkText(where, q.b); checkText(where, q.ex); });
      if (s.t === 'ru1812') { let ok = 0; for (let v = 0; v < 1024; v++) { const D = K.rsYeni(); let r = '', w = v; for (let t = 0; t < 6 && !r; t++) { const a = w % 2; w >>= 1; let b = 0; if (t < 4) { b = w % 2; w >>= 1; } r = K.rsAdim(D, a, b); } if (!r) ok++; } if (!ok || ok / 1024 > .2) err(where, `1812: ${ok}`); }
      if (s.t === 'rutren') s.tur.forEach((q, i) => { let ok = 0, n = 0; for (let v = 0; v < 1 << (q.sure.length - 1); v++) { const S = q.sure.slice(1).map((_, k) => k).filter(k => v >> k & 1); if (S.length > q.hak) continue; n++; if (K.rsCift(q.sure, S) >= q.hedef) ok++; } if (!ok || ok / n > .5) err(where, `ray ${i + 1}: ${ok}/${n}`); });
      if (s.t === 'rubuz') s.tur.forEach((q, i) => { let ok = 0, n = 0; for (let y = 1; y <= 15; y++) for (let v = 10; v <= 60; v++) for (let g = 20; g <= 200; g += 10) { n++; if (!K.rsBuz(q, y / 10, v, g)) ok++; } if (!ok || ok / n > .15) err(where, `buz ${i + 1}: ${ok}/${n}`); });
      if (s.t === 'rukupon') { let ok = 0; const Y = ['para', 'dolar', 'mal']; for (let v = 0; v < 81; v++) { const D = K.rsPara(); let w = v; for (let t = 0; t < 4; t++) { K.rsCeyrek(D, Y[w % 3]); w = Math.floor(w / 3); } if (D.v >= 60) ok++; } if (!ok || ok > 12) err(where, `kupon ${ok}`); }
      break; }
    case 'enkemer': case 'ensu': case 'entaifa': case 'encini': {
      const src = readFileSync(new URL('../src/mods/endulus.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*ENDCORE*/'), src.indexOf('/*ENDCORE-END*/')) + ';return {enkBak,ensOk,entYeni,entAdim};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); if (s.b !== undefined) checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex);
      (s.tur || []).forEach(q => { checkText(where, q.b); checkText(where, q.ex); });
      if (s.t === 'enkemer' && (K.enkBak(4.4, 55, true) || !K.enkBak(4.4, 55, false) || !K.enkBak(1, 55, true))) err(where, 'kemer modeli');
      if (s.t === 'encini') s.tur.forEach((q, i) => { if (![0, 1, 2].includes(q.m) || ![0, 1, 2, 3].includes(q.k)) err(where, `çini ${i + 1}`); });
      if (s.t === 'ensu') s.tur.forEach((q, i) => { let n = 0; const dene = (S, k) => { if (k === q.tar.length) { if (K.ensOk(q, S)) n++; return; } for (let v = 1; v <= q.saat; v++) dene([...S, v], k + 1); }; dene([], 0); if (n < 1 || n > 3) err(where, `su ${i + 1}: ${n} çözüm`); });
      if (s.t === 'entaifa') { let ok = 0; for (let i = 0; i < 46656; i++) { const D = K.entYeni(); let v = i, r = ''; for (let t = 0; t < 6 && !r; t++) { r = K.entAdim(D, v % 2, Math.floor(v % 6 / 2)); v = Math.floor(v / 6); } if (!r) ok++; } if (!ok || ok / 46656 > 0.15) err(where, `taifa ${ok}`); }
      break; }
    case 'slkhilal': case 'slkgecit': case 'slkkese': case 'slkyildiz': {
      const src = readFileSync(new URL('../src/mods/selcuk.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*SLKCORE*/'), src.indexOf('/*SLKCORE-END*/')) + ';return {slYeni,slSaat,slKYeni,slKAdim};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); if (s.b !== undefined) checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex);
      if (s.t === 'slkyildiz') s.tur.forEach((q, i) => { checkText(where, q.b); checkText(where, q.ex); if (!isStr(q.ad) || !(q.n >= 5 && q.n <= 16 && q.k > 1 && q.k < q.n / 2 && q.k <= 7)) err(where, `yıldız ${i + 1}`); });
      if (s.t === 'slkkese') { let ok = 0, n = 0; const P = []; for (let a = 0; a < 6; a++) for (let b = a + 1; b < 6; b++) P.push([a, b]); for (let i = 0; i < 60000; i++) { const D = K.slKYeni(); let r = '', v = (i * 7919 + 13) % 11390625; for (let t = 0; t < 6 && !r; t++) { r = K.slKAdim(D, ...P[v % 15]); v = Math.floor(v / 15); } if (!r) { n++; if (D.ti >= s.hedef[0] && D.sa >= s.hedef[1]) ok++; } } if (!ok || ok / n > 0.35) err(where, `kese ${ok}/${n}`); }
      break; }
    case 'eksdinle': case 'ekskomp': case 'eksobd': case 'eksdebr': case 'eksyol': case 'ekskm': case 'eksdefter': case 'eksmuayene': case 'ekslis': {
      const src = readFileSync(new URL('../src/mods/eksper.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*EKSCORE*/'), src.indexOf('/*EKSCORE-END*/')) + ';return {eksGel,eksTop};')();
      const HS = new Set([...src.slice(src.indexOf('const EKSH='), src.indexOf('function eksCal')).matchAll(/^ (\w+):\[\[/gm)].map(m => m[1]));
      if (!isStr(s.h)) err(where, s.t + ': h'); if (s.b !== undefined) checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex);
      (s.tur || []).forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex);
        if (['eksdinle', 'ekskomp', 'eksdebr', 'eksyol'].includes(s.t)) { if (!Array.isArray(q.o) || q.o.length < 3 || new Set(q.o).size !== q.o.length) err(w, 'şıklar'); if (!Array.isArray(q.no) || q.no.length !== q.o.length) err(w, 'no'); (q.no || []).slice(1).forEach(v => checkText(w, v)); }
        if (s.t === 'eksdinle' && !HS.has(q.hasta)) err(w, `hasta yok: ${q.hasta}`);
        if (s.t === 'ekskomp' && !(q.kuru.length === 4 && q.yas.length === 4 && q.yas.every((v, k) => v >= q.kuru[k]))) err(w, 'basınç');
        if (s.t === 'eksobd') { if (!q.sat.some(r => r[3]) || q.sat.every(r => r[3])) err(w, 'satır'); q.sat.forEach(r => { if (!isStr(r[0]) || !isStr(r[1]) || !isStr(r[2])) err(w, 'satır metni'); if (r[4]) checkText(w, r[4]); }); }
        if (s.t === 'eksdebr' && !(q.kav > 10 && q.kav < 90)) err(w, 'kavrama');
        if (s.t === 'eksyol' && (!['tork', 'cift', 'cvt'].includes(q.kut) || (q.olay && !(['titre', 'firla', 'vur', 'uluma'].includes(q.olay[0]) && q.olay[1] < q.olay[2] && q.olay[2] < 12)))) err(w, 'yol');
        if (s.t === 'ekskm') { if (q.ip.length < 3 || !(q.ar[0] < q.ar[1] && q.ar[0] >= q.gos - 5)) err(w, 'km'); q.ip.forEach(r => checkText(w, r[1])); }
        if (s.t === 'eksmuayene') { const an = q.kon.filter(r => r[4]).reduce((a, r) => a + r[1], 0), tp = q.kon.reduce((a, r) => a + r[1], 0); if (an > q.dk || tp <= q.dk || !an) err(w, `süre ${an}/${q.dk}/${tp}`); q.kon.forEach(r => checkText(w, r[2])); if (!['al', 'paz', 'kac'].includes(q.kar)) err(w, 'karar'); } });
      if (s.t === 'eksdefter') { const t = s.ar.map(a => K.eksTop(a, s.km)); if (t[0] === t[1] || (t[0] < t[1]) === (s.ar[0].fiy < s.ar[1].fiy)) err(where, `defter ${t}`); s.ar.forEach(a => { if (a.is.every(q => K.eksGel(q, s.km)) || !a.is.some(q => K.eksGel(q, s.km))) err(where, 'defter: hepsi aynı'); }); }
      if (s.t === 'ekslis') [s.gen, ...Object.values(s.yak), ...Object.values(s.san)].forEach(L => L.forEach(q => { checkText(where, q[0]); if (![1, 2, 3].includes(q[1])) err(where, 'liste ağırlığı'); }));
      break; }
    case 'kuvbicim': case 'kuvkol': case 'kuvtempo': case 'kuvyedek': case 'kuvplan': case 'kuvilerle': case 'kuvseans': case 'kuvtest': {
      const src = readFileSync(new URL('../src/mods/kuvvet.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*KUVCORE*/'), src.indexOf('/*KUVCORE-END*/')) + ';return {kuvKolOk,kuvPlan,kuvYeni,kuvAdim};')();
      const HAR = new Set([...src.slice(src.indexOf('const KUVP='), src.indexOf('const KUVE=')).matchAll(/^ (\w+):\{z/gm)].map(m => m[1]));
      const HT = new Set([...src.slice(src.indexOf('const KUVE='), src.indexOf('const kuvPoz=')).matchAll(/(\w+):\['\w+',P=>/g)].map(m => m[1]));
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      const har = (h, i) => { if (!HAR.has(h) && h !== 'on') err(where, `${s.t} ${i + 1}: hareket yok ${h}`); };
      if (s.t === 'kuvbicim') s.tur.forEach((q, i) => { har(q.har, i); if (q.har !== 'on' && !HT.has(q.hata)) err(where, `hata yok: ${q.hata}`); });
      if (s.t === 'kuvkol') s.tur.forEach((q, i) => { let n = 0; for (let h = -60; h <= 140; h += 10) if (K.kuvKolOk(q, h)) n++; if (!n || n > 6 || K.kuvKolOk(q, 0)) err(where, `kol ${i + 1}: ${n}`); });
      if (s.t === 'kuvtempo') har(s.har, 0);
      if (s.t === 'kuvyedek') s.tur.forEach((q, i) => { if (q.har) har(q.har, i); if (!(q.max >= 5 && q.max <= 20)) err(where, `yedek ${i + 1}`); });
      if (s.t === 'kuvplan' && (K.kuvPlan([1, 0, 4, 1, 0, 0, 0], s.dk)[0] || !K.kuvPlan([0, 0, 0, 0, 0, 0, 0], s.dk)[0])) err(where, 'plan');
      if (s.t === 'kuvilerle') { let en = 0; for (let i = 0; i < 65536; i++) { const D = K.kuvYeni(); let v = i, ok = true; for (let k = 0; k < 8; k++) { ok = K.kuvAdim(D, v % 4) && ok; v = Math.floor(v / 4); } if (ok) en = Math.max(en, D.g); } if (en < s.hedef || s.hedef < 15) err(where, `ilerle: en çok ${en}`); }
      if (s.t === 'kuvseans') { if (!(s.din >= 20) || !Array.isArray(s.set) || s.set.length < 3) err(where, 'seans'); else s.set.forEach((q, i) => { har(q.har, i); if (!isStr(q.ad) || !(q.sn || isStr(q.t))) err(where, `seans ${i + 1}`); if (q.not) checkText(where, q.not); }); }
      if (s.t === 'kuvtest' && !['ilk', 'son'].includes(s.sakla)) err(where, 'test');
      break; }
    case 'dinsaat': case 'dinyari': case 'dinav': case 'dinkazi': case 'diniz': case 'dindenge': case 'dinboru': case 'dinagac': case 'dinson': {
      const src = readFileSync(new URL('../src/mods/dinozor.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*DINCORE*/'), src.indexOf('/*DINCORE-END*/')) + ';return {dnYas,dnYasOk,dnDengeOk,dnDal,dnSag,dnHiz};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      const n = i => `${s.t} ${i + 1}`;
      if (s.t === 'dinsaat') s.tur.forEach((q, i) => { if (!isStr(q.ad) || !(q.my > 0 && q.my < 4540) || Math.abs(1440 * (1 - q.my / 4540) - 720) <= (q.tol || 60)) err(where, n(i)); });
      if (s.t === 'dinyari') s.tur.forEach((q, i) => { let k = 0; for (let v = 0; v <= 100; v++) if (K.dnYasOk(q, v * q.yari / 20)) k++; if (!k || K.dnYasOk(q, 8 * q.yari / 20)) err(where, `${n(i)}: ${K.dnYas(q)}`); });
      if (s.t === 'diniz') s.tur.forEach((q, i) => { if (q.ayak % 5 || Math.abs(q.adim * 10 - Math.round(q.adim * 10)) > 1e-6 || (q.ayak === 20 && q.adim === 1)) err(where, n(i)); });
      if (s.t === 'dinagac') s.tur.forEach((q, i) => { if (!isStr(q.ad) || q.oz.some((k, j) => k !== j)) err(where, n(i)); });
      if (s.t === 'dindenge' && (K.dnDengeOk(48, 2) || !K.dnDengeOk(10, 5.5))) err(where, 'denge');
      break; }
    case 'jptufek': case 'jpsankin': case 'jpbaski': case 'jppirinc': case 'jpkilic': case 'jpkanban': case 'jptren': case 'jpbalon': {
      const src = readFileSync(new URL('../src/mods/japon.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*JPCORE*/'), src.indexOf('/*JPCORE-END*/')) + ';return {jtOk,jsOk,jrOk,jkSonuc,jnOk,jeOk};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      const say = (i, L, bas) => { if (!L.length || L.some(v => String(v) === String(bas))) err(where, `${s.t} ${i + 1}: ${L.length} çözüm`); };
      if (s.t === 'jptufek') s.tur.forEach((q, i) => { const L = []; for (const r of [1, 2, 3]) for (let d = 15; d <= 120; d += 5) if (K.jtOk(q, r, d)) L.push([r, d]); say(i, L, [1, 90]); });
      if (s.t === 'jppirinc') s.tur.forEach((q, i) => { const L = []; for (let h = 0; h <= 100; h += 5) if (K.jrOk(q, h / 100)) L.push(h); say(i, L, 0); });
      if (s.t === 'jpkanban') s.tur.forEach((q, i) => { const L = []; for (let k = 1; k <= 14; k++) for (const a of q.andon ? [0, 1] : [0]) if (K.jnOk(q, k, a)) L.push([k, a]); say(i, L, [12, 0]); });
      if (s.t === 'jptren') s.tur.forEach((q, i) => { const L = []; for (let k = 2; k <= 16; k++) if (K.jeOk(q, k)) L.push(k); say(i, L, 3); });
      if (s.t === 'jpsankin' && (K.jsOk(2400, 45, 0) || !K.jsOk(700, 40, 12))) err(where, 'sankin');
      if (s.t === 'jpkilic' && (K.jkSonuc(600, 10, 10) === '' || K.jkSonuc(770, 30, 4) !== '')) err(where, 'kılıç');
      break; }
    case 'hobyirmi': case 'hobsutun': case 'hobanahtar': case 'hobsayi': case 'hobdizi': case 'hobikili': case 'hobgoril': case 'hobfark': case 'hobbakis': case 'hobkara': case 'hobbarnum': case 'hobaci': case 'hobset': {
      const src = readFileSync(new URL('../src/mods/sihir.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*HOBCORE*/'), src.indexOf('/*HOBCORE-END*/')) + ';return {hobTopla,hobBul,hobDokuz,hobSonraki,HOBN,hobSet,hobAciOk,HOBK};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); if (s.ex !== undefined) checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      const D = [...Array(27).keys()];
      if (s.t === 'hobsutun') s.tur.forEach((q, i) => { const Y = K.hobBul(q.n); if (!Y) return err(where, `sütun ${i + 1}`); for (const c of [0, 13, 26]) { let L = D.slice(); for (const p of Y) L = K.hobTopla(L, L.indexOf(c) % 3, p); if (L.indexOf(c) + 1 !== q.n) err(where, `sütun ${i + 1}: matematik`); } });
      if (s.t === 'hobyirmi') D.slice(0, 21).forEach(c => { let L = D.slice(0, 21); for (let k = 0; k < 3; k++) L = K.hobTopla(L, L.indexOf(c) % 3, 1); if (L[10] !== c) err(where, '21 kart'); });
      if (s.t === 'hobsayi') for (let n = 10; n < 20; n++) if (K.hobDokuz([...Array(52).keys()], n) !== 8) err(where, 'dokuzuncu kart');
      if (s.t === 'hobdizi') { let c = 'CA'; const S = new Set(); for (let k = 0; k < 52; k++) { S.add(c); c = K.hobSonraki(c); } if (S.size !== 52 || s.tur.some(q => !S.has(q.k))) err(where, 'dizi'); }
      if (s.t === 'hobikili' && (s.oku.length < 2 || s.oku.some(n => n < 1 || n > 63))) err(where, 'ikili');
      if (s.t === 'hobbakis' && s.tur.some(q => !['sag', 'sol', 'seyirci'].includes(q.dogru) || !isStr(q.no))) err(where, 'bakış');
      if (s.t === 'hobaci') s.tur.forEach((q, i) => { const L = []; for (let t = -45; t <= 45; t += 5) if (K.hobAciOk(q, t)) L.push(t); if (!L.length || L.includes(0)) err(where, `açı ${i + 1}: ${L}`); });
      if (s.t === 'hobset') { let n = 0; const N = K.HOBN.length; for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) for (let c = 0; c < N; c++) if (new Set([a, b, c]).size === 3 && !K.hobSet([a, b, c])) n++; if (n < 5 || n > 60) err(where, `program: ${n}`); }
      break; }
    case 'vuyer': case 'vukalp': case 'vunabiz': case 'vutans': case 'vunefes': case 'vukan': case 'vuseker': case 'vuantikor': case 'vutepki': case 'vukor': case 'vuduy': case 'vubel': case 'vukahve': case 'vutahlil': {
      const src = readFileSync(new URL('../src/mods/vucut.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*VUCORE*/'), src.indexOf('/*VUCORE-END*/')) + ';return {VUO,VUG,VUY,VUH,vuNefOk,vuUyar,vuKahOk,vuTut,vuBel,vuDis};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'vuyer') s.tur.forEach((q, i) => { if (!K.VUO[q.yer]) err(where, `organ ${i + 1}: ${q.yer}`); });
      if (s.t === 'vutans') s.tur.forEach((q, i) => { if (!(q.sis > q.dia + 20 && q.sis < 170 && q.dia > 45)) err(where, `tansiyon ${i + 1}`); });
      if (s.t === 'vunefes') s.tur.forEach((q, i) => { let n = 0, z = 0; for (let f = 5; f <= 60; f++) for (let v = 200; v <= 2000; v += 50) { z++; if (K.vuNefOk(q, f, v)) n++; } if (n < 4 || n / z > 0.12 || K.vuNefOk(q, 30, 300)) err(where, `nefes ${i + 1}: ${n}/${z}`); });
      if (s.t === 'vukan') s.tur.forEach((q, i) => { if (!K.VUG.includes(q.al) || !K.VUG.some(g => K.vuUyar(g, q.al))) err(where, `kan ${i + 1}`); });
      if (s.t === 'vuseker') { let n = 0, z = 0, h = 0; for (let m = 1; m < 1024; m++) for (const y of [false, true]) { z++; const S = [...Array(10).keys()].filter(k => m >> k & 1); if (K.vuKahOk(S, y)) { n++; if (!y) h++; } } if (n / z < 0.01 || n / z > 0.35 || !h || K.vuKahOk([0, 8, 4], false)) err(where, `kahvaltı: ${n}/${z}, yürümeden ${h}`); }
      if (s.t === 'vuantikor') s.tur.forEach((q, i) => { if (q.sec.length < 4 || q.sec.length > 6 || q.sec.some(z => z.length !== 5) || K.vuTut(q.anti, q.sec[0]) !== 5 || q.sec.slice(1).some(z => K.vuTut(q.anti, z) === 5)) err(where, `antikor ${i + 1}`); });
      if (s.t === 'vubel') s.tur.forEach((q, i) => { const iyi = K.vuBel(q.bol ? 5 : q.kg, q.en, 10); if (iyi > 3400 || K.vuBel(q.kg, Math.max(q.en, 55), 60) <= 3400) err(where, `bel ${i + 1}: ${iyi}`); });
      if (s.t === 'vukahve') { let n = 0; for (let a = 7; a <= 22; a++) for (let b = a; b <= 22; b++) for (const i of [1, 2, 3]) for (const j of [0, 1, 2, 3]) { const P = { [a]: i }; if (j && b > a) P[b] = j; else if (j) continue; if (K.VUH.every(q => q[1](P))) n++; } if (n < 2 || n > 200) err(where, `kahve: ${n}`); if (K.VUH.every(q => q[1]({ 8: 3 }))) err(where, 'kahve: tek içecek yetiyor'); }
      if (s.t === 'vutahlil') s.tur.forEach((q, i) => { const d = q.sat.filter(K.vuDis).length; if (!d || d === q.sat.length || q.o.length !== 3 || q.no.length !== 3 || !isStr(q.soru)) err(where, `tahlil ${i + 1}`); if (q.o[0].length > Math.max(q.o[1].length, q.o[2].length) + 6) err(where, `tahlil ${i + 1}: doğru şık çok uzun`); });
      break; }
    case 'rzcizgi': case 'rzkopya': case 'rzgoz': case 'rzufuk': case 'rzkutu': case 'rzton': case 'rzisik': case 'rztara': case 'rzyuz': case 'rzdefter': {
      const src = readFileSync(new URL('../src/mods/cizim.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*RZCORE*/'), src.indexOf('/*RZCORE-END*/')) + ';return {rzNok,rzBenzer,rzInsan,rzKacis,RZI,RZY,rzHata};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      const sinir = P => P.every(([x, y]) => x >= -2 && x <= 202 && y >= -2 && y <= 202);
      if (s.t === 'rzcizgi') s.tur.forEach((q, i) => { if (q.is.length < 3 || !q.is.every(t => sinir(K.rzNok(t))) || !(q.esik > 2 && q.esik < 14)) err(where, `çizgi ${i + 1}`); });
      if (s.t === 'rzkopya') s.tur.forEach((q, i) => { const H = q.yol.map(K.rzNok), d = K.rzBenzer([K.rzNok('E 100 100 80 80')], H).p; if (!H.every(sinir) || !(q.sus || []).map(K.rzNok).every(sinir) || q.esik > 88 || d >= q.esik) err(where, `kopya ${i + 1}: daire %${d}, eşik ${q.esik}`); });
      if (s.t === 'rzufuk') s.tur.forEach((q, i) => q.ki.forEach(([x, y]) => { const h = K.rzInsan(q, y); if (h < 14 || h > 232 || y <= q.H || x < 20 || x > 460) err(where, `ufuk ${i + 1}: ${h.toFixed(0)}`); }));
      if (s.t === 'rzkutu') s.tur.forEach((q, i) => ['sol', 'sag'].forEach(k => { const g = K.rzKacis(q, k); if (g.y < 14 || g.y > 276 || Math.abs(g.y - q.on[1]) < 12 || (k === 'sol' ? g.xv > q.sol[0] : g.xv < q.sag[0])) err(where, `kutu ${i + 1} ${k}: ${g.y.toFixed(0)} ${g.xv.toFixed(0)}`); }));
      if (s.t === 'rzisik') s.tur.forEach((q, i) => { if (!K.RZI[q.cisim] || K.rzHata(q.cisim, K.RZI[q.cisim][1]) || !K.rzHata(q.cisim, K.RZI[q.cisim][1].map(() => 2))) err(where, `ışık ${i + 1}`); });
      if (s.t === 'rztara' && (s.hedef.length !== 3 || s.hedef.some(v => v < 0.1 || v > 0.8))) err(where, 'rztara: hedef');
      if (s.t === 'rzdefter' && !(s.en >= 3)) err(where, 'rzdefter: en');
      if (s.t === 'rzgoz' && s.tur.some(q => !['bol', 'aci', 'oran'].includes(q.tip) || !(q.esik > 1))) err(where, 'rzgoz');
      break; }
    case 'mggoc': case 'mgat': case 'mgricat': case 'mgyam': case 'mgman': case 'mggel': case 'mgkervan': {
      const src = readFileSync(new URL('../src/mods/mogol.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*MGCORE*/'), src.indexOf('/*MGCORE-END*/')) + ';return {mgCarp,mgDizi,maYeni,maAdim,maOk,maCoz,mrYeni,mrAdim,mrHiz,myEn,myKotu,mnOk,mtSonuc,mvKos,MGA};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'mggoc') s.tur.forEach((q, i) => { const n = K.mgDizi(4).filter(p => K.mgCarp(q, p) >= q.hedef).length; if (n < 1 || n > 2) err(where, `göç ${i + 1}: ${n} çözüm`); });
      if (s.t === 'mgat') s.tur.forEach((q, i) => { if (!K.maCoz(q)) err(where, `at ${i + 1}: çözüm yok`); const D = K.maYeni(q); let ok = true; for (let k = 0; k < q.km / 10; k++) ok = K.maAdim(D, 0, 1) && ok; if (ok && K.maOk(q, D)) err(where, `at ${i + 1}: hep aynı at yetiyor`); });
      if (s.t === 'mgricat') { const kos = f => { const D = K.mrYeni(); for (let k = 0; k < 1500; k++) { const r = K.mrAdim(D, f(D), 0.033); if (r) return r; if (D.uz >= 85) return 'oldu'; } return 'surdu'; }; const r = [6, 7, 7.5, 8, 8.5, 9, 12].map(v => kos(() => v)); if (r.includes('oldu') || kos(D => D.gap < 120 ? K.mrHiz(D) + 1 : K.mrHiz(D) - 0.5) !== 'oldu') err(where, `ricat: ${r}`); }
      if (s.t === 'mgyam') s.tur.forEach((q, i) => { const S = K.myEn(q); if (!S || S.length !== q.n || K.myKotu(q, S)) err(where, `yam ${i + 1}: ${S}`); });
      if (s.t === 'mgman') s.tur.forEach((q, i) => { let n = 0, z = 0; for (let M = 2; M <= 12; M += 0.5) for (let a = 25; a <= 65; a++) { z++; if (K.mnOk(M, q.m, a, q.d)) n++; } if (n < 6 || n / z > 0.25 || K.mnOk(4, q.m, 45, q.d)) err(where, `mancınık ${i + 1}: ${n}/${z}`); });
      if (s.t === 'mggel') { let n = 0; for (let a = 5; a <= 20; a += 0.5) for (let b = 5; b <= 20; b += 0.5) if (K.mtSonuc(a, b) === 'oldu') n++; if (n < 4 || n > 80 || K.mtSonuc(12, 13) === 'oldu') err(where, `gelgit: ${n}`); }
      if (s.t === 'mgkervan') { const A = Object.keys(K.MGA); let n = 0, z = 0; const git = L => { if (L.length === s.et.length) { z++; const q = K.mvKos(s, i => L[i]); if (q.gun <= s.gun && q.mal >= s.mal) n++; return; } for (const a of A) git([...L, a]); }; git([]); if (n < 2 || n / z > 0.03) err(where, `kervan: ${n}/${z}`); A.forEach(a => { const q = K.mvKos(s, () => a); if (q.gun <= s.gun && q.mal >= s.mal) err(where, `kervan: hep ${a} yetiyor`); }); }
      break; }
    case 'ikradar': case 'ikenigma': case 'ikwald': case 'ikhava': case 'ikkiskac': case 'ikpasifik': {
      const src = readFileSync(new URL('../src/mods/savas2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*IKCORE*/'), src.indexOf('/*IKCORE-END*/')) + ';return {irGerek,irAdim,irYeni,ieYer,ihOlur,ipEn};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'ikradar') { const kos = f => { const D = K.irYeni(s.hv); s.ak.forEach(a => K.irAdim(D, a, f(a))); return D.isabet <= 1.5 && D.kayip <= 1; }; const r = [kos(K.irGerek), kos(() => 1), kos(() => 2), kos(() => 3), kos(() => 0)]; if (r.join() !== 'true,false,false,false,false') err(where, `radar: ${r}`); }
      if (s.t === 'ikenigma') s.tur.forEach((q, i) => { const Y = K.ieYer([...q.sif], q.tah); if (Y.length !== 1 || !Y[0]) err(where, `şifre ${i + 1}: ${Y}`); });
      if (s.t === 'ikhava' && s.gun.filter(K.ihOlur).length !== 1) err(where, 'ikhava: tek uygun gün olmalı');
      if (s.t === 'ikpasifik' && (!KURS.pas || !(K.ipEn()[0] <= s.en && s.en < 45))) err(where, `ikpasifik: en az ${K.ipEn()}`); break; }
    case 'abtakvim': case 'abfren': case 'abantifriz': case 'abfar': case 'abboya': case 'abmasraf': {
      const src = readFileSync(new URL('../src/mods/bakim2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*AB2CORE*/'), src.indexOf('/*AB2CORE-END*/')) + ';return {abGun,abIn,abDon,abKar,abTop,abUcuz};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'abtakvim') s.tur.forEach((q, i) => { const n = q.is.filter(r => K.abGun(q, r)).length; if (n < 1 || n === q.is.length) err(where, `takvim ${i + 1}: ${n}`); });
      if (s.t === 'abfren') { const kos = f => { const D = { x: 0, v: 60 / 3.6, T: 80, mT: 80, mv: 60 }; for (let k = 0; k < 9000 && D.x < s.km * 1000; k++) { const [g, b] = f(D); K.abIn(D, g, b, 0.1); if (D.T > 420) return 'sicak'; if (D.v * 3.6 > 88) return 'hizli'; } return 'indi'; };
        const r = [kos(D => [5, D.v * 3.6 > 65]), kos(() => [5, false]), kos(D => [3, D.v * 3.6 > 66 && D.T < 250]), kos(() => [3, false])]; if (r[0] !== 'sicak' || r[1] !== 'hizli' || r[2] !== 'indi') err(where, `fren modeli: ${r}`); }
      if (s.t === 'abantifriz') s.tur.forEach((q, i) => { const x = (50 - q.c0) / (100 - q.c0) * q.L, c = K.abKar(q, x); if (Math.abs(c - 50) > 0.1 || K.abDon(c) > -33 || K.abKar(q, 0) >= q.ar[0]) err(where, `antifriz ${i + 1}: ${c} ${K.abDon(c)}`); });
      if (s.t === 'abboya') s.tur.forEach((q, i) => { if (Object.keys(q.p).length !== 11 || q.o.length < 3) err(where, `boya ${i + 1}`); });
      if (s.t === 'abmasraf') { const W = s.tur.map(q => { const U = K.abUcuz(s, q); if (U[1][0] - U[0][0] < 8000) err(where, `masraf farkı az: ${U}`); return U[0][1]; }); if (new Set(W).size < Math.min(2, s.tur.length)) err(where, `masraf: hep aynı ${W}`); } break; }
    case 'tmvida': case 'tmtablo': case 'tmmentese': case 'tmsilikon': case 'tmkombi': case 'tmdevril': {
      const src = readFileSync(new URL('../src/mods/tamir2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*TM2CORE*/'), src.indexOf('/*TM2CORE-END*/')) + ';return {TMUC,tmCivi,tmDuser,tmGerek,tmBoncuk};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'tmvida') s.tur.forEach((q, i) => { if (!K.TMUC[q.bas]) err(where, `vida ${i + 1}`); });
      if (s.t === 'tmtablo') s.tur.forEach((q, i) => { const [x, y] = K.tmCivi(q); if (x % 1 || y % 1 || x < 12 || x + (q.n - 1) * (q.en + q.ar) > q.dv - 12 || y < 105 || y > 215 || Math.abs(x - Math.round(q.dv / 5)) <= 3) err(where, `tablo ${i + 1}: ${x} ${y}`); });
      if (s.t === 'tmmentese') s.tur.forEach((q, i) => { if (!(q.u || q.a || q.y) || [q.u, q.a, q.y].some(v => Math.abs(v) > 3)) err(where, `menteşe ${i + 1}`); });
      if (s.t === 'tmdevril' && (K.tmGerek(s).length !== s.n || s.es.filter(e => K.tmDuser(e, s.g)).length <= s.n)) err(where, `devril: gereken ${K.tmGerek(s)}`); break; }
    case 'dhboy': case 'dhsaat': case 'dhucus': case 'dhgemi': case 'dhkomsu': {
      const src = readFileSync(new URL('../src/mods/dunya.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*DHCORE*/'), src.indexOf('/*DHCORE-END*/')) + ';return {DHK,DGN,dhUygun,dhBuyuk,dhUzak,dgEn,dhKomsular,dhEnAz};')();
      if (!isStr(s.h) || !KURS.harita) { err(where, s.t + ': h ve kursta harita'); break; } (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'dhboy') s.tur.forEach((q, i) => { if (!KURS.harita.il[q.kim] || q.o.length < 3) err(where, `boy ${i + 1}`); });
      if (s.t === 'dhsaat') s.tur.forEach((q, i) => { let n = 0; for (let t = 0; t < 24; t += 0.5) if (K.dhUygun(q, t)) n++; if (q.kent.some(k => !K.DHK[k]) || n < 1 || n > 24) err(where, `saat ${i + 1}: ${n} uygun yarım saat`); });
      if (s.t === 'dhucus') s.tur.forEach((q, i) => { const Y = K.dhBuyuk(q.bas.slice(1), q.son.slice(1), 80), d = q.o.map(p => K.dhUzak(Y, p.slice(1))); if (d[0] > 700 || d.slice(1).some(v => v < 1800)) err(where, `uçuş ${i + 1}: ${d.map(Math.round)}`); });
      if (s.t === 'dhgemi') s.tur.forEach((q, i) => { if (!(K.dgEn(q.bas, q.son, q.kapali)[0] > 0)) err(where, `gemi ${i + 1}`); });
      if (s.t === 'dhkomsu') { const N = K.dhKomsular(KURS.harita.il); s.tur.forEach((q, i) => { const n = K.dhEnAz(N, q.bas, q.son)[0]; if (!(n >= 2 && n <= 8)) err(where, `komşu ${i + 1}: ${n}`); }); } break; }
    case 'fhhisar': case 'fhikmal': case 'fhkur': {
      const src = readFileSync(new URL('../src/mods/fetih2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*FH2CORE*/'), src.indexOf('/*FH2CORE-END*/')) + ';return {fhGen,fhTopEn,fhStok,FHK,fhYeni,fhDonem};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'fhhisar') s.tur.forEach((q, i) => { let n = 0; for (let k = 0; k <= 30; k += 0.5) if (K.fhGen(k) <= q.menzil) n++; if (q.is === 'yer' ? n < 1 || n > 4 : !(K.fhTopEn(q.hedef) > 5 && K.fhTopEn(q.hedef) < 42)) err(where, `hisar ${i + 1}`); });
      if (s.t === 'fhikmal') { let n = 0, t = 0; for (let a = 0; a <= 3000; a += 100) for (let g = 0; g <= 5; g++) for (let d = 0; d <= 3000; d += 100) { t++; const q = K.fhStok(a, g, d); if (q.mn >= 0 && q.para <= s.para) n++; } if (n / t < 0.02 || n / t > 0.2) err(where, `ikmal: çözüm oranı ${n / t}`); }
      if (s.t === 'fhkur') { let n = 0; const C = K.FHK.map(q => q[0]).flatMap((a, i, L) => L.slice(i + 1).map(b => [a, b])), go = (S, k) => { if (!S) return; if (k === 6) { if (S.h >= s.hedef) n++; return; } for (const c of C) go(K.fhDonem(S, c), k + 1); }; go(K.fhYeni(), 0); if (n / 1e6 < 0.01 || n / 1e6 > 0.2) err(where, `kur: çözüm oranı ${n / 1e6}`); } break; }
    case 'vbyol': case 'vbdefter': case 'vbdeney': case 'vbsnow': case 'vbasi': case 'vbegri': {
      const src = readFileSync(new URL('../src/mods/veba2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*VB2CORE*/'), src.indexOf('/*VB2CORE-END*/')) + ';return {VYN,vyEn,vyVar,vdAlarm,vdGizli,vsKus,vsYol,veEgri};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'vbyol') s.tur.forEach((q, i) => { const [en] = K.vyEn(q.hedef, q.n); if (!K.VYN[q.hedef] || en < q.en || en > q.en * 1.25) err(where, `yol ${i + 1}: en iyi ${en}, istenen ${q.en}`); });
      if (s.t === 'vbdefter') s.tur.forEach((q, i) => { if (q.is === 'alarm' ? K.vdAlarm(q) < 1 : !(K.vdGizli(q) > q.tol)) err(where, `defter ${i + 1}`); });
      if (s.t === 'vbsnow') s.tur.forEach((q, i) => { const c = q.tul.map((_, k) => q.olum.filter(p => K.vsYol(q, p) === k).length); if (c.indexOf(Math.max(...c)) !== q.dogru || c[q.dogru] < q.olum.length * 0.6) err(where, `tulumba ${i + 1}: ${c}`); });
      if (s.t === 'vbegri') { let n = 0, t = 0; for (let a = 5; a <= 80; a++) for (let b = 5; b <= s.gun; b++) { t++; if (K.veEgri(s.R, a, b).top <= s.kap) n++; } if (n / t < 0.02 || n / t > 0.3) err(where, `eğri: çözüm oranı ${n / t}`); } break; }
    case 'gtakort': case 'gtduy': case 'gtayar': case 'gttuner': case 'gttab': case 'gtnota': case 'gtvurus': case 'gtkapo': case 'gtsayac': case 'gtsarki': case 'gtdogac': {
      const src = readFileSync(new URL('../src/mods/gitar.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*GTCORE*/'), src.indexOf('/*GTCORE-END*/')) + ';return {gtMidi,gtTab,gtKapoEn,gtPuan,gtPerde};')();
      const SEK = /^[x0-9]{6}$/;
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'gtakort') s.tur.forEach((q, i) => { if (!SEK.test(q.sekil) || !/^[0-4]{6}$/.test(q.par) || [...q.sekil].some((c, k) => (c > '0' && c !== 'x') !== (q.par[k] > '0'))) err(where, `akor ${i + 1}: ${q.sekil} ${q.par}`); });
      if (s.t === 'gtduy') s.tur.forEach((q, i) => { if (!Array.isArray(q.cal) || q.cal.some(c => !/^(a:[x0-9]{6}|h:[xz0-9]{6}|n:[\d,-]+|d:.+|m:.+|s:\d,\d+,\d+,(kay|ger|cek))$/.test(c)) || q.o.length < 2 || new Set(q.o).size !== q.o.length) err(where, `duy ${i + 1}`); });
      if (s.t === 'gttab') s.tur.forEach((q, i) => { if (K.gtTab(q.tab).some(([a, b, c]) => !(a >= 1 && a <= 6) || !(b >= 0 && b <= (q.son || 5)) || !(c > 0)) || K.gtTab(q.tab).length > 20) err(where, `tab ${i + 1}`); });
      if (s.t === 'gtvurus') s.tur.forEach((q, i) => { if (!/^[DU-]{8}$/.test(q.kal) || !SEK.test(q.akor) || !(q.bpm >= 50 && q.bpm <= 120)) err(where, `vuruş ${i + 1}`); const W = [...q.kal].map((c, k) => [k * 0.4, c]).filter(w => w[1] !== '-'); const a = K.gtPuan(W, W.map(w => [w[0] + 0.09, w[1]])), b = K.gtPuan(W, W.map((w, k) => [w[0] + (k % 2 ? 0.2 : -0.2), w[1]])); if (a < 0.99 || b > 0.5) err(where, `vuruş puanı ${a} ${b}`); });
      if (s.t === 'gtkapo') s.tur.forEach((q, i) => { if (K.gtKapoEn(q.ses) < 1) err(where, `kapo ${i + 1}: ${K.gtKapoEn(q.ses)}`); });
      if (['gtsarki', 'gtdogac'].includes(s.t) && s.akor.some(a => !SEK.test(a[1]) || !(a[2] > 0))) err(where, 'akor dizisi');
      if (s.t === 'gttuner') for (const m of [40, 45, 50, 55, 59, 64]) { const f = 440 * 2 ** ((m - 69) / 12), b = Float32Array.from({ length: 4096 }, (_, i) => [1, 2, 3, 4].reduce((t, h) => t + Math.sin(2 * Math.PI * f * h * i / 48000 + h) / h * 0.2, 0)), g = K.gtPerde(b, 48000); if (Math.abs(1200 * Math.log2(g / f)) > 4) err(where, `akort aleti: ${f.toFixed(1)} → ${g.toFixed(1)}`); } break; }
    case 'bhhalka': case 'bhyonet': case 'bhgumruk': case 'bhsepet': {
      const src = readFileSync(new URL('../src/mods/buhran2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*BH2CORE*/'), src.indexOf('/*BH2CORE-END*/')) + ';return {hkTop,hkEn,byYeni,byAdim,bySon,ggOyna,spYuz};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'bhhalka') s.tur.forEach((q, i) => { if (q.is === 'tahmin') { const t = K.hkTop(q.pay); if (t < 150 || t > 750) err(where, `halka ${i + 1}: ${t}`); } else { const e = K.hkEn(q); if (!(e >= 10 && e <= 80)) err(where, `halka ${i + 1}: destek ${e}`); } });
      if (s.t === 'bhyonet') { const P = f => { const D = K.byYeni(); let r = ''; for (let y = 0; y < 7 && !r; y++) { K.byAdim(D, f(y)); r = K.bySon(D); } return r; }; const a = P(y => ({ f: y < 1 ? 0 : -1, b: y > 0 && y < 5 ? 1 : 0, a: y < 1 ? 1 : 0 })), b = P(y => ({ f: y === 1 ? 1 : 0, b: y === 2 ? -1 : 0, a: 1 })), c = P(() => ({ f: -1, b: 1, a: 0 })); if (a !== 'tamam' || b === 'tamam' || c === 'tamam') err(where, `yönet: ${a} ${b} ${c}`); }
      if (s.t === 'bhgumruk' && !(K.ggOyna(() => 0) >= s.hedef && K.ggOyna(() => 40) < s.hedef && K.ggOyna(() => 20) < s.hedef)) err(where, 'gümrük: hedef');
      if (s.t === 'bhsepet') s.tur.forEach((q, i) => { const y = K.spYuz(q)[2]; if (Math.abs(y) < 5 || y < -58 || y > 115) err(where, `sepet ${i + 1}: ${y}`); }); break; }
    case 'srdeb': case 'srkatil': case 'srsolla': case 'srviraj': case 'sryakit': {
      const src = readFileSync(new URL('../src/mods/surus2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*SR2CORE*/'), src.indexOf('/*SR2CORE-END*/')) + ';return {dbAdim,dbYeni,ktArabalar,ktBak,ktYol,slGerek,vrG,ykEnAz};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'srdeb') s.tur.forEach((q, i) => { const kos = f => { const D = K.dbYeni(); for (let k = 0; k < 1800; k++) { const r = K.dbAdim(D, ...f(k / 60), 1 / 60); if (r) return r; } return 'uzun'; }; const F = (c, g, eb) => [c, g, q.egim, eb]; const a = kos(t => F(t < 2 ? 1 - t * 0.3 : t < 4 ? 0.4 : Math.max(0, 0.4 - (t - 4) * 0.2), 0.35, q.egim > 0 && t < 3)), b = kos(t => F(Math.max(0, 1 - t * 4), 0, false)); if (a !== 'tamam' || b === 'tamam') err(where, `debriyaj ${i + 1}: ${a} / ${b}`); });
      if (s.t === 'srkatil') { const A = K.ktArabalar(s.ara), dene = f => { let x = 0, v = 15, t = 0; while (x < K.ktYol) { v = f(t, x, v) ? Math.min(32, v + 3.2 / 60) : Math.max(12, v - 0.9 / 60); x += v / 60; t += 1 / 60; if (K.ktBak(A, t, x, v).ok) return x; } return 0; }; const a = dene(() => true), b = dene((t, x, v) => v < 25), c = dene(() => false); if (process.env.BL) console.log('katılım', a, b, c); if (!(a || b)) err(where, 'katılım: boşluk yok'); if (c) err(where, 'katılım: gazsız da oluyor'); }
      if (s.t === 'srsolla') s.tur.forEach((q, i) => { if (!isStr(q.yan) || (q.ev === 1) !== (!q.tepe && q.d >= K.slGerek + 100)) err(where, `sollama ${i + 1}: ${q.d} / ${K.slGerek.toFixed(0)}`); });
      if (s.t === 'srviraj') s.tur.forEach((q, i) => { if (!(q.lo < q.hi) || K.vrG(q.hi, q.R) > q.mu * 0.92 || K.vrG(130, q.R) < q.mu) err(where, `viraj ${i + 1}: ${K.vrG(q.hi, q.R).toFixed(2)} / ${q.mu}`); });
      if (s.t === 'sryakit') s.tur.forEach((q, i) => { const m = K.ykEnAz(q); if (m < 86 || m > 132) err(where, `yakıt ${i + 1}: ${m}`); }); break; }
    case 'bdsmayin': case 'bdsbaraj': case 'bdskonvoy': case 'bdstel': {
      const src = readFileSync(new URL('../src/mods/savas1.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*BDSCORE*/'), src.indexOf('/*BDSCORE-END*/')) + ';return {bdSonuc,bbOyna,bkKos};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); checkText(where, s.ex);
      if (s.t === 'bdsmayin') { const v = (x, y, g) => { const r = K.bdSonuc(s, x, y, g); return [r.tar, r.vur.filter(Boolean).length]; }; const c = v(s.coz[0], s.coz[1], s.par); if (c[0] || c[1] < 3) err(where, `mayın: çözüm ${c}`); let ok = 0, n = 0, dik = 0; for (let x = 0; x < 480; x += 8) for (let y = 0; y < 290; y += 8) { n++; const a = v(x, y, s.par), b = v(x, y, s.dik); if (!a[0] && a[1] >= 3) ok++; if (!b[0] && b[1] >= 3) dik++; } if (process.env.BL) console.log('mayın', c, ok, dik, n); if (ok / n > 0.12 || ok < 4) err(where, `mayın: ${ok}/${n} yer geçiyor`); }
      if (s.t === 'bdsbaraj') s.tur.forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); const a = K.bbOyna(q, D => D.b - D.m > 34), b = K.bbOyna(q, () => true), c = K.bbOyna(q, D => D.b - D.m > 150); if (a[0] !== 'tamam' || b[0] === 'tamam' || c[0] === 'tamam') err(where, `baraj ${i + 1}: ${a} | ${b} | ${c}`); if (process.env.BL) console.log('baraj', a, b, c); });
      if (s.t === 'bdskonvoy') { const a = K.bkKos(0, s.seed[0]).bat, b = K.bkKos(1, s.seed[1]).bat; if (process.env.BL) { const o = k => { let t = 0; for (let i = 1; i <= 300; i++) t += K.bkKos(k, i * 7).bat; return t / 300; }; console.log('konvoy', a, b, 'ortalama', o(0), o(1)); } if (!(a > b + 5)) err(where, `konvoy: ${a} / ${b}`); }
      if (s.t === 'bdstel') { s.mesaj.forEach(m => { if (!s.kod[m]) err(where, `kod ${m} yok`); }); if (s.son.o.length !== 3 || !isStr(s.son.x) || !isStr(s.son.t)) err(where, 'telgraf: son'); } break; }
    case 'gktel': case 'gkyor': case 'gkomur': case 'gkgel': {
      const src = readFileSync(new URL('../src/mods/sky3.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*GK3CORE*/'), src.indexOf('/*GK3CORE-END*/')) + ';return {tlOk,yrOk,omYildiz,gelBoy};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); s.tur.forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex);
        if (s.t === 'gktel') { const n = q.ep.filter(e => K.tlOk(q, e)); if (n.length !== 1) err(where, `teleskop ${i + 1}: uygun mercek ${n}`); }
        if (s.t === 'gkyor') { let n = 0; for (let k = 80; k <= 240; k++) if (K.yrOk(q.is, k / 20)) n++; if (n < 2) err(where, `yörünge ${i + 1}: ${n} hız`); }
        if (s.t === 'gkomur' && (!(q.lo < q.hi) || q.lo < 0.12 || q.hi > 40 || !isStr(q.az) || !isStr(q.cok))) err(where, `yıldız ${i + 1}`);
        if (s.t === 'gkgel' && !['buyuk', 'kucuk'].includes(q.is)) err(where, 'gelgit: is'); }); break; }
    case 'elolc': case 'eldenge': case 'elpano': case 'elgunes': {
      const src = readFileSync(new URL('../src/mods/elek3.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*ELCORE*/'), src.indexOf('/*ELCORE-END*/')) + ';return {olPot,olBip,edArz,egSim,egOk,egFiyat,EGP,EGA};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); });
      if (s.t === 'elolc') s.tur.forEach((q, i) => { if (q.el[0].tip !== 'pil' || q.el.length < 4 || !(q.ar.i < q.el.length) || !q.el.some(e => e.tip === 'yuk')) err(where, `alet ${i + 1}`); if (q.ar.t === 'kopuk') { const n = q.el.length; if (K.olBip(q, q.ar.i, (q.ar.i + 1) % n) !== Infinity) err(where, `alet ${i + 1}: arıza ölçülemiyor`); } });
      if (s.t === 'eldenge') { checkText(where, s.b); checkText(where, s.ex); const F = s.saat.map(q => q.t - s.komur - q.g - q.r); if (F.some(f => f < 1 || f > s.hmax + s.gmax)) err(where, 'eldenge: saat çözülemez'); const top = F.reduce((a, f) => a + f, 0); if (top > s.su + s.gaz) err(where, `eldenge: ${top} > ${s.su + s.gaz}`); const gmin = F.reduce((a, f) => a + Math.max(0, f - s.gmax), 0); if (gmin > s.su) err(where, 'eldenge: su yetmez'); if (process.env.BL) console.log('denge', F, top); }
      if (s.t === 'elpano') s.tur.forEach((q, i) => { if (!(q.ar < q.hat.length) || q.en < Math.ceil(Math.log2(q.hat.length))) err(where, `pano ${i + 1}`); });
      if (s.t === 'elgunes') s.tur.forEach((q, i) => { const L = []; for (const p of K.EGP) for (const a of K.EGA) L.push([p, a, K.egOk(q, p, a), Math.min(...K.egSim(q, p, a)).toFixed(2), K.egFiyat(p, a)]); const n = L.filter(l => l[2]).length; if (n < 1 || n > 2) err(where, `güneş ${i + 1}: ${n} çözüm`); if (process.env.BL) console.log(JSON.stringify(L)); }); break; }
    case 'blmuc': case 'bltakim': case 'blboy': {
      const src = readFileSync(new URL('../src/mods/balik.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*BLCORE*/'), src.indexOf('/*BLCORE-END*/')) + ';return {blOyna};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); s.tur.forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex);
        if (s.t === 'blmuc') { const iyi = D => !D.kac, hep = () => true, hic = () => false, a = K.blOyna(q, 0.3, iyi), b = K.blOyna(q, 1, iyi), c = K.blOyna(q, 0.05, iyi), d = K.blOyna(q, 0.3, hic); if (a[0] !== 'tamam') err(where, `balık ${i + 1}: doğru oynayan ${a}`); if (a[1] > 90 || a[1] < 12) err(where, `balık ${i + 1}: süre ${a[1].toFixed(0)}`); if (b[0] === 'tamam') err(where, `balık ${i + 1}: sıkı fren de geçiyor`); if (c[0] === 'tamam') err(where, `balık ${i + 1}: gevşek fren de geçiyor`); if (d[0] === 'tamam') err(where, `balık ${i + 1}: sarmadan geçiyor`); if (process.env.BL) console.log(q.balik, a, b, c, d); }
        if (s.t === 'bltakim') q.kat.forEach(k => { if (!k.o.some(o => o[1]) || k.o.every(o => o[1])) err(where, `${k.ad}: doğru/yanlış`); k.o.forEach(o => { if (!o[1] && !isStr(o[2])) err(where, `${k.ad}/${o[0]}: neden`); checkText(where, o[2] || undefined); }); });
        if (s.t === 'blboy' && ![0, 1].includes(q.al)) err(where, 'blboy: al 0|1'); }); break; }
    case 'rmsayi': {
      const src = readFileSync(new URL('../src/mods/roma2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*ROCORE*/'), src.indexOf('/*ROCORE-END*/')) + ';return {roOku,roYaz,roOlur};')();
      if (!isStr(s.h)) err(where, 'rmsayi: h'); s.tur.forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); const y = K.roYaz(q.sayi); if (K.roOku(y) !== q.sayi || !K.roOlur(y, q.sayi) || y.length > 14) err(where, `taş ${i + 1}: ${q.sayi}`); }); break; }
    case 'oshazine': {
      const src = readFileSync(new URL('../src/mods/osmanli.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*OSCORE*/'), src.indexOf('/*OSCORE-END*/')) + ';return {osOyna,osHepsi};')();
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'oshazine: h, b'); checkText(where, s.b); checkText(where, s.ex); s.tur.forEach((t, i) => { checkText(`${where}.${i + 1}`, t.b); t.sec.forEach(q => { checkText(`${where}.${i + 1}`, q[3]); if (q.length !== 4) err(where, 'sec: 4 alan'); }); });
      const T = K.osHepsi(s), n = T.filter(l => K.osOyna(s, l).pay <= s.esik).length; if (n < 2 || n / T.length > 0.5) err(where, `oshazine: ${n}/${T.length} yol geçiyor`); if (K.osOyna(s, s.tur.map(() => 0)).pay <= s.esik) err(where, 'oshazine: hep ilk seçenek geçiyor'); break; }
    case 'ghcephe': {
      if (!isStr(s.h) || !isStr(s.b) || !KURS.harita) { err(where, 'ghcephe: h, b ve kursta harita'); break; } checkText(where, s.b);
      s.alan.split(' ').forEach(k => { if (!KURS.harita.il[k]) err(where, 'ghcephe: parça yok ' + k); }); (s.goster || '').split(' ').filter(Boolean).forEach(k => { if (!(KURS.yerler || {})[k]) err(where, 'yer yok: ' + k); });
      if (s.renk.length !== 2 || s.adlar.length !== 2 || s.kare.length < 3) err(where, 'ghcephe: renk, adlar 2; kare ≥ 3'); s.kare.forEach((k, i) => { if (!isStr(k.t) || !/^(-?[\d.]+,-?[\d.]+ ?){2,}$/.test(k.p)) err(where, `kare ${i + 1}: t ve p`); checkText(where, k.b); });
      (s.tur || []).forEach((q, i) => { checkText(where, q.b); checkText(where, q.ex); if (q.ip) checkText(where, q.ip); q.kare.forEach(j => { if (!s.kare[j]) err(where, `tur ${i + 1}: kare ${j}`); }); }); break; }
    case 'sskopru': case 'sstakip': case 'ssinis': case 'sscap': {
      const src = readFileSync(new URL('../src/mods/soguk2.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*SOCORE*/'), src.indexOf('/*SOCORE-END*/')) + ';return {soTon,soCap};')();
      if (!isStr(s.h)) err(where, s.t + ': h'); if (s.b) checkText(where, s.b); checkText(where, s.ex); (s.tur || []).forEach((q, i) => { checkText(`${where}.${i + 1}`, q.b); checkText(`${where}.${i + 1}`, q.ex); if (q.ip) checkText(where, q.ip); });
      if (s.t === 'sskopru') s.tur.forEach((q, i) => { let ol = 0, tum = 0; for (const a of [3, 4, 5, 6, 8, 12]) for (const u of [0, 1]) for (const p of [1, 2, 3]) for (const m of [0, 1]) { tum++; if (K.soTon(a, u, p, m).ton >= q.hedef) ol++; } if (K.soTon(3, 1, 3, 1).ton < q.hedef) err(where, `tur ${i + 1}: olmuyor`); if (K.soTon(8, 0, 1, 0).ton >= q.hedef || ol / tum > 0.4) err(where, `tur ${i + 1}: fazla kolay ${ol}/${tum}`); });
      if (s.t === 'sscap') s.tur.forEach((q, i) => { const a = K.soCap(15), b = K.soCap(50000); if (!(q.r[0] < q.r[1] && q.r[0] > a && q.r[1] <= b + 0.5)) err(where, `tur ${i + 1}: aralık`); });
      if (s.t === 'sstakip') s.tur.forEach((q, i) => { const n = q.yer.length, A = q.yer.map(y => y[1].map(k => k.split(' ')[1])), g = A[n - 1][q.a]; if (!A.every(L => L.includes(g))) err(where, `tur ${i + 1}: takipçi her durakta değil`); A[n - 1].forEach((k, j) => { if (j !== q.a && A.filter(L => L.includes(k)).length >= n) err(where, `tur ${i + 1}: ikinci aday ${j}`); }); if (q.yer.some(y => y[1].length !== 5)) err(where, 'beş kişi'); });
      break; }
    case 'ghil': {
      if (!isStr(s.h) || !KURS.harita || !KURS.harita.il) { err(where, 'ghil: h ve kursta harita.il'); break; } if (!Array.isArray(s.tur) || s.tur.length < 3) err(where, 'ghil: en az 3 tur');
      (s.tur || []).forEach((q, i) => { [].concat(q.il).forEach(k => { if (!KURS.harita.il[k] || !KURS.harita.ilad[k]) err(where, `ghil ${i + 1}: il yok ${k}`); }); if (q.b) checkText(where, q.b); checkText(where, q.ex); }); break; }
    case 'kzkagni': case 'kzsakarya': case 'kztaarruz': case 'kzlozan': {
      const src = readFileSync(new URL('../src/mods/kurtulus.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*KZCORE*/'), src.indexOf('/*KZCORE-END*/')) + ';return {kzYol,kzSak0,kzSak,kzSakSon,kzTaa,kzMasa,KZGER,KZKAZ};')();
      if (!isStr(s.h)) { err(where, s.t + ': h'); break; } if (s.b) checkText(where, s.b); checkText(where, s.ex);
      if (s.t === 'kzkagni') s.tur.forEach((q, i) => { checkText(where, q.b); checkText(where, q.ex); const v = [...Array(11).keys()].filter(n => K.kzYol(q.gun, n).ton >= q.hedef); if (!v.length || v.includes(0) || v.includes(10) || v.length > 5) err(where, `kzkagni ${i + 1}: hedef yanlış (${v})`); });
      if (s.t === 'kzsakarya') { const oyna = p => { const D = K.kzSak0(s.yedek); for (let i = 0; i < s.sira.length && !K.kzSakSon(D, s.sira.length); i++) K.kzSak(D, s.sira[i], p[i]); return K.kzSakSon(D, s.sira.length); };
        if (oyna(s.cozum) !== 'tamam') err(where, 'kzsakarya: örnek çözüm kazanmıyor'); for (const k of ['tepe', 'diren', 'hat']) if (oyna(s.sira.map(() => k)) === 'tamam') err(where, 'kzsakarya: tek düğme hep kazanıyor: ' + k); }
      if (s.t === 'kztaarruz' && (K.kzTaa(13, 1, 1, 1) || !K.kzTaa(13, 0, 1, 1) || !K.kzTaa(13, 1, 0, 1) || !K.kzTaa(13, 1, 1, 0) || !K.kzTaa(10, 1, 1, 1))) err(where, 'kztaarruz: bir düğmenin işi yok');
      if (s.t === 'kzlozan') { const iyi = v => { const q = K.kzMasa(v); return q.g <= K.KZGER && q.k >= K.KZKAZ; }; if (!iyi([...'dddeee']) || iyi([...'dddddd']) || iyi([...'eeeeee'])) err(where, 'kzlozan: ayar bozuk'); }
      break; }
    case 'rmev': case 'rmkemer': case 'rmpara': {
      const src = readFileSync(new URL('../src/mods/roma.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*RMCORE*/'), src.indexOf('/*RMCORE-END*/')) + ';return {RMKAT,rmDogru,rmHata,rmImp0,rmImp,RMIYI};')();
      if (!isStr(s.h)) { err(where, s.t + ': h'); break; } checkText(where, s.ex);
      if (s.t === 'rmpara') { checkText(where, s.b); const run = p => { const D = K.rmImp0(); for (const a of p) if (!D.son) K.rmImp(D, a); return D.son; };
        if (run(K.RMIYI) !== 'tamam') err(where, 'rmpara: örnek yol kazanmıyor'); for (const a of ['v', 'm', 'g']) if (run(Array(8).fill(a)) === 'tamam') err(where, 'rmpara: tek hamle hep kazanıyor'); break; }
      s.tur.forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex);
        if (s.t === 'rmev' && K.rmDogru(q) < 0) err(w, 'rmev: uygun kat yok');
        if (s.t === 'rmkemer') { let v = 0; for (let e = 20; e <= 100; e++) for (let d = 0; d <= 20; d++) if (!K.rmHata(q, e, d / 20)) v++; if (!v) err(w, 'rmkemer: çözüm yok'); if (!K.rmHata(q, 60, 0)) err(w, 'rmkemer: başta zaten çözülü'); } });
      break; }
    case 'tmrez': case 'tmdubel': {
      const src = readFileSync(new URL('../src/mods/tamir.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*TMCORE*/'), src.indexOf('/*TMCORE-END*/')) + ';return {TMDB,TMDUV,tmTut};')();
      if (!isStr(s.h)) { err(where, s.t + ': h'); break; } checkText(where, s.ex);
      s.tur.forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex); checkText(w, q.no);
        if (s.t === 'tmrez' && [q.f != null, q.k != null, q.v != null].filter(Boolean).length !== 1) err(w, 'tmrez: tek arıza olmalı (f, k ya da v)');
        if (s.t === 'tmdubel') { if (!K.TMDUV[q.duvar]) err(w, 'tmdubel: duvar'); const ok = (p, n) => K.tmTut(q.duvar, p, q.kg, q.kol, q.boy, n); if (!K.TMDB.some((_, p) => [1, 2, 3, 4, 5, 6].some(n => ok(p, n)))) err(w, 'tmdubel: çözüm yok'); if (ok(0, 1)) err(w, 'tmdubel: başta zaten tutuyor'); } });
      break; }
    case 'tani':
      if (!isStr(s.h) || !Array.isArray(s.tur) || s.tur.length < 2) { err(where, 'tani: h ve en az 2 tur'); break; }
      s.tur.forEach((q, i) => { const w = `${where}.${i + 1}`; checkText(w, q.b); checkText(w, q.ex); if (!isStr(q.b) || !isStr(q.ex) || !Array.isArray(q.o) || q.o.length < 2 || new Set(q.o).size !== q.o.length || !q.o[q.d || 0]) err(w, 'tani: b, ex, o, d'); for (const [k, v] of Object.entries(q.a || {})) if (v && !v.k) err(w, `tani: '${k}' öğesinde k yok (sahne her turda silinir)`); if (q.g && !GORSEL[q.g]) err(w, `görsel yok: ${q.g}`); if (q.ses && !MODSRC.includes(`SES.${q.ses}=`)) err(w, `ses yok: ${q.ses}`); if (q.no && q.no.length !== q.o.length) err(w, 'tani: no her şık için bir tane'); });
      if (!s.sabit) { const uz = s.tur.filter(q => q.o.length > 2 && q.o.every((o, k) => k === (q.d || 0) || o.length < q.o[q.d || 0].length - 6)).length; if (uz > s.tur.length / 2) err(where, 'tani: doğru şık çoğu turda en uzun şık'); }
      break;
    case 'isle':
      if (!isStr(s.h) || !isStr(s.b) || !Array.isArray(s.is) || s.is.length < 4) { err(where, 'isle: h, b ve en az 4 iş'); break; }
      s.is.forEach((q, i) => { checkText(`${where}.${i + 1}`, q.ok); checkText(`${where}.${i + 1}`, q.er); if (!isStr(q.t) || !isStr(q.ok) || (i && !isStr(q.er))) err(where, `isle ${i + 1}: t, ok, er`); }); break;
    case 'abses': if (!isStr(s.b) || !['balata', 'aks', 'bilya', 'kayis'].includes(s.ar) || s.o.length < 3 || s.no.length !== s.o.length - 1) err(where, 'abses: ar/o/no'); break;
    case 'abcubuk': if (!isStr(s.b) || !(s.bas < 0.5) || !(s.litre > 0) || s.bas + 0.25 / s.litre * Math.ceil((0.5 - s.bas) * s.litre * 4) > 1) err(where, 'abcubuk: çözüm yok'); break;
    case 'nktut': case 'nkbosluk': case 'nkzehir': case 'nkdugme': case 'nkdoz': {
      const src = readFileSync(new URL('../src/mods/reaktor.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*NKCORE*/'), src.indexOf('/*NKCORE-END*/')) + ';return {nkDenge,nkTutAdim,nkPay,nkAz,nkSinir,nkDoz,nkBosAdim};')();
      if (!isStr(s.h) || !isStr(s.b)) { err(where, s.t + ': h/b'); break; } checkText(where, s.b);
      if (s.t === 'nktut') { // a patient player who aims at the middle of the band must succeed; doing nothing must not
        const [lo, hi] = s.bant, mid = (lo + hi) / 2; let P = s.bas, tut = 0, N = Math.round(K.nkDenge(P, 0, 0)), son = 0;
        for (let t = 0; t < 90 && tut < s.sn; t += 0.05) { if (t - son > 0.5) { const h = Math.round(K.nkDenge(mid, t, s.kay)); N += Math.max(-2, Math.min(2, h - N)); son = t; } P = K.nkTutAdim(P, Math.max(0, Math.min(60, N)), t, s.kay, 0.05); tut = P >= lo && P <= hi ? tut + 0.05 : 0; }
        if (tut < s.sn) err(where, 'nktut: aralık tutturulamıyor'); if (s.bas >= lo && s.bas <= hi) err(where, 'nktut: başta zaten aralıkta'); }
      if (s.t === 'nkbosluk') { let a = 200, b = 200; for (let i = 0; i < 160; i++) { a = K.nkBosAdim(a, 0.7, 1, 0.05); b = K.nkBosAdim(b, 0.7, -1, 0.05); } if (!(a > 600 && b < 200)) err(where, 'nkbosluk: iki reaktör ayrışmıyor'); }
      if (s.t === 'nkzehir') { if (K.nkPay(0.5) >= 15 || K.nkPay(9.5) >= 15 || K.nkPay(24.5) < 15) err(where, 'nkzehir: bekleme süresi tutmuyor'); }
      if (s.t === 'nkdugme') { const n = K.nkSinir(); if (n !== 15) err(where, `nkdugme: modeldeki sınır ${n}, metindeki 15`); for (let i = 2; i <= 30; i++) if (K.nkAz(i).boom !== (i < n)) err(where, 'nkdugme: tek bir sınır yok'); }
      if (s.t === 'nkdoz') { let var1 = false, kolay = false; for (const a of [0, 1]) for (const o of [0, 1]) for (let t = 30; t <= 150; t += 5) { const q = K.nkDoz(a, o, t); if (q.doz <= 250 && q.yuk && Math.ceil(s.is / q.yuk) <= s.kisi) { var1 = true; if (a === 0 && o === 0) kolay = true; } } if (!var1 || kolay) err(where, 'nkdoz: çözüm yok ya da ilk donanımla da oluyor'); }
      break; }
    case 'vbgrow': {
      const K = VBK();
      if (!isStr(s.h) || !isStr(s.b) || !s.base || !Array.isArray(s.ms) || s.ms.length < 2 || !(s.budget > 0)) { err(where, 'vbgrow: h/b/base/ms/budget'); break; }
      s.ms.forEach((m, i) => { if (!isStr(m.n) || !['c', 'd', 'p'].includes(m.f) || !(m.x > 0) || !(m.cost >= 0)) err(where, 'vbgrow: önlem ' + (i + 1)); });
      if (K.vbR(s.base, s.ms, s.ms.map(() => false)).R < 1) err(where, 'vbgrow: başta R zaten 1’in altında');
      if (!K.vbGrowBest(s)) err(where, 'vbgrow: bütçeyle R<1 olmuyor');
      break; }
    case 'vbport': {
      if (!isStr(s.h) || !isStr(s.b) || !Array.isArray(s.inc) || !(s.inc[0] >= 0 && s.inc[1] > s.inc[0])) { err(where, 'vbport: h/b/inc'); break; }
      if (VBK().vbPortAns(s) > (s.max || 40)) err(where, 'vbport: cevap kaydırıcının dışında');
      break; }
    case 'vbwage': {
      if (!isStr(s.h) || !isStr(s.b) || !Array.isArray(s.rivals) || s.rivals.length < 2 || !(s.pool > 0 && s.need > 0 && s.step > 0)) { err(where, 'vbwage: alanlar'); break; }
      if (VBK().vbWageAns(s) == null) err(where, 'vbwage: hiçbir ücret yetmiyor');
      break; }
    case 'bblev': {
      if (!isStr(s.h) || !isStr(s.b) || !Array.isArray(s.path) || s.path.length < 3 || !['reach', 'survive'].includes(s.goal)) { err(where, 'bblev: alanlar'); break; }
      const a = BBK().bbLevAns(s); if (a == null) err(where, 'bblev: cevap yok'); else if (s.goal === 'reach' && a === s.kmin) err(where, 'bblev: borçsuz da hedefe varılıyor');
      break; }
    case 'bbrun': {
      const K = BBK(), m = s.mode || 'reserve';
      if (!isStr(s.h) || !isStr(s.b) || !(s.shock > 0) || !(s.cap > 0)) { err(where, 'bbrun: alanlar'); break; }
      if (m === 'reserve' && K.bbRunAns(s) == null) err(where, 'bbrun: hiçbir oran yetmiyor');
      if (m === 'tools') { if (!Array.isArray(s.tools) || !Array.isArray(s.sol)) err(where, 'bbrun: tools/sol'); else { if (K.bbRun(s, s.r, s.sol).fail) err(where, 'bbrun: sol batıyor'); if (!K.bbRun(s, s.r, []).fail) err(where, 'bbrun: önlemsiz de ayakta'); } }
      if (m !== 'reserve' && !(s.r >= 0)) err(where, 'bbrun: r');
      break; }
    case 'fmsort': {
      const ks = (s.bins || []).map(b => b.k);
      if (ks.length < 2 || !Array.isArray(s.items) || s.items.length < 4) { err(where, 'fmsort: bins/items'); break; }
      s.items.forEach((it, i) => { if (!ks.includes(it.a) || !it.t || !it.i || !it.ex) err(where, 'fmsort: kart ' + (i + 1)); });
      break;
    }
    case 'yog': {
      const K = FMK(), w = s.want || {}, base = Object.assign({ heat: 70, temp: 60, spoon: 1, hours: 3 }, s.fix || {});
      const okR = r => (!w.set || r.set) && (w.thick == null || r.thick >= w.thick) && (!w.sour || (r.sour >= w.sour[0] && r.sour <= w.sour[1])) && (!w.nowhey || !r.whey);
      if (!s.sol) { err(where, 'yog: sol gerekli'); break; }
      if (Object.keys(s.sol).some(k => s.fix && k in s.fix)) err(where, 'yog: sol sabit bir değeri değiştiriyor');
      if (!okR(K.fmYog(Object.assign({}, base, s.sol)))) err(where, 'yog: sol istenen sonucu vermiyor');
      if (okR(K.fmYog(base))) err(where, 'yog: başlangıç zaten doğru');
      break; }
    case 'brine': {
      if (!(s.water > 0 && s.lo > 0 && s.lo < s.hi)) err(where, 'brine: water, lo < hi gerekli');
      const g0 = s.g0 || 10, p = g0 / (s.water * 10); if (p >= s.lo && p <= s.hi) err(where, 'brine: başlangıç zaten doğru');
      break; }
    case 'sudoku': {
      const K = DKK(); if (typeof s.g !== 'string' || ![16, 36, 81].includes(s.g.length) || /[^.1-9]/.test(s.g)) { err(where, 'sudoku: g 16/36/81 karakter olmalı'); break; }
      const { n, a } = K.dkParse(s.g); if (a.some(v => v > n)) err(where, 'sudoku: rakam büyük');
      const r = K.dkCount(a, n, 2); if (r.cnt !== 1) { err(where, `sudoku: ${r.cnt} çözüm var, tam 1 olmalı`); break; }
      const C = K.dkCands(a, n), U = K.dkUnits(n), mode = s.mode || 'solve';
      if (mode === 'find') { const i = s.cell[0] * n + s.cell[1]; if (a[i]) err(where, 'sudoku: hedef hücre dolu'); else if (s.tech === 'naked' && C[i].length !== 1) err(where, `sudoku: hedef hücrede ${C[i].length} aday var, son aday değil`); else if (s.tech === 'pair' && C[i].length < 2) err(where, 'sudoku: ikili görevi tek adaylı olmamalı'); }
      else if (mode === 'pick') { const u = U[s.unit]; if (!u) { err(where, 'sudoku: unit geçersiz'); break; } if (u.some(i => a[i] === s.d)) err(where, 'sudoku: rakam bölgede zaten var'); const sp = u.filter(i => !a[i] && C[i].includes(s.d)); if (sp.length !== 1) err(where, `sudoku: ${s.d} için ${sp.length} yer var, gizli tek değil`); }
      else if (mode !== 'solve') err(where, 'sudoku: mode solve|find|pick');
      break; }
    case 'robot': {
      const K = RBK();
      if (!Array.isArray(s.map) || !s.map.length) { err(where, 'robot: map gerekli'); break; }
      const all = s.map.join('');
      if ((all.match(/S/g) || []).length !== 1 || (all.match(/G/g) || []).length !== 1) err(where, 'robot: tam bir S ve bir G olmalı');
      if (/[^#.SG*]/.test(all)) err(where, 'robot: haritada bilinmeyen karakter');
      const W = K.rbWorld(s.map, s.dir), cmds = s.cmds || ['F', 'L', 'R'];
      const used = P => P.flatMap(n => [n.k, ...[n.b, n.a, n.e].filter(Boolean).flatMap(used)]);
      if (!Array.isArray(s.sol)) { err(where, 'robot: sol gerekli'); break; }
      const u = [...new Set(used(s.sol))].filter(k => !cmds.includes(k)); if (u.length) err(where, `robot: sol izin verilmeyen blok kullanıyor: ${u}`);
      const r = K.rbRun(W, s.sol); if (!r.ok) err(where, `robot: sol çalışmıyor (${r.fail})`);
      if (s.max && K.rbCount(s.sol) > s.max) err(where, `robot: sol ${K.rbCount(s.sol)} blok, max ${s.max}`);
      if (s.prog && K.rbRun(W, s.prog).ok) err(where, 'robot: düzeltilecek program zaten çalışıyor');
      const R0 = []; s.map.forEach(r2 => { if (r2.length !== s.map[0].length) R0.push(1); }); if (R0.length) err(where, 'robot: satırlar aynı uzunlukta olmalı');
      break; }
    case 'mix': {
      const K = RNK(), pal = s.pal || ['Y', 'R', 'B', 'W', 'K'];
      if (!s.rec || !Object.keys(s.rec).length) { err(where, 'mix: rec gerekli'); break; }
      for (const [k, w] of Object.entries(s.rec)) { if (!K.RNP[k]) err(where, `mix: bilinmeyen boya ${k}`); else if (!pal.includes(k)) err(where, `mix: ${k} palette yok`); if (!(Number.isInteger(w) && w > 0)) err(where, 'mix: ölçüler pozitif tam sayı'); }
      if (!isStr(s.q)) err(where, 'mix: q gerekli');
      break; }
    case 'rgb':
      if (!Array.isArray(s.c) || s.c.length !== 3 || s.c.some(v => !Number.isInteger(v) || v < 0 || v > 255 || v % 5)) err(where, 'rgb: c üç tane 0–255 arası, 5’in katı sayı olmalı');
      break;
    case 'contrast': {
      const K = RNK(); if (!/^#[0-9a-f]{6}$/i.test(s.bg || '')) { err(where, 'contrast: bg #rrggbb olmalı'); break; }
      const bg = K.rnHexIn(s.bg), min = s.min || 4.5, cr = l => K.rnCR(K.rnHsl(s.hue || 0, s.sat || 0, l), bg);
      let any = false; for (let l = 0; l <= 100; l += 2) if (cr(l) >= min + 0.3) any = true;
      if (!any) err(where, 'contrast: hiçbir yazı açıklığı yeterli kontrastı vermiyor');
      if (cr(s.L0 != null ? s.L0 : 50) >= min) err(where, 'contrast: başlangıç zaten okunur');
      break; }
    case 'wheel':
      if (!(Number.isInteger(s.base) && s.base >= 0 && s.base < 12)) err(where, 'wheel: base 0–11');
      if (!['comp', 'analog', 'triad'].includes(s.ask)) err(where, 'wheel: ask comp|analog|triad');
      break;
    case 'kelvin': {
      if (!(s.lo >= 2200 && s.hi <= 6500 && s.lo < s.hi)) err(where, 'kelvin: 2200 ≤ lo < hi ≤ 6500');
      const k0 = s.k0 || 6500; if (k0 >= s.lo && k0 <= s.hi) err(where, 'kelvin: başlangıç zaten doğru aralıkta');
      if (!isStr(s.q)) err(where, 'kelvin: q gerekli');
      break; }
    case 'yuoku': case 'yusec': { const g = readFileSync(new URL('../src/mods/yunan2.js', import.meta.url), 'utf8'), oku = new Function(g.slice(g.indexOf('/*YUCORE*/'), g.indexOf('/*YUCORE-END*/')) + ';return yuOku')();
      if (s.t === 'yuoku') s.tur.forEach((q, i) => { const r = oku(q.w); if (r !== q.y) err(where, `yuoku ${i + 1}: ${q.w} "${r}" okunur, "${q.y}" yazılmış`); if (!q.x || q.x.length !== 3 || new Set([q.y, ...q.x]).size !== 4 || !isStr(q.m)) err(where, `yuoku ${i + 1}: üç ayrı yanlış okuma ve anlam gerekli`); });
      else if (!s.lev[s.a] || s.lev.some(q => !q.w || !isStr(q.m))) err(where, 'yusec: lev, a'); break; }
    case 'rndeger': if (!Array.isArray(s.tur) || s.tur.some(t => t.length < 3 || t.some(c => !/^#[0-9a-f]{6}$/.test(c)))) err(where, 'rndeger: tur renkleri'); break;
    case 'rnikiz': if (!s.a || !s.b2) err(where, 'rnikiz: zeminler'); break;
    case 'rnart': break;
    case 'rnspot': s.tur.forEach((q, i) => { if (!isStr(q.q) || !(/^R?G?B?$/.test(q.on || '') && q.on || /^[RGB]$/.test(q.lamba || ''))) err(where, `rnspot: ${i + 1}. tur`); }); break;
    case 'mzvur': case 'mztempo': case 'mzyaz': case 'mzbir': case 'mzsec': case 'pyakis': case 'pybul': case 'pyduy': case 'pyyakin': case 'pydoga': {
      const NOTA = /^([A-G]#?-?\d(\+[A-G]#?-?\d)*|-)(:\d*\.?\d+)?$/, nota = (t, ad) => String(t).trim().split(/\s+/).forEach(q => { if (!NOTA.test(q)) err(where, `${ad}: "${q}" nota değil`); });
      const ses = (q, ad) => { if (!q) return err(where, ad + ': ses yok'); if (q.s) nota(q.s, ad); if (typeof q.bas === 'string') nota(q.bas, ad); if (q.v) { const L = Object.values(q.v).map(r => r.length); if (new Set(L).size > 1) err(where, ad + ': satır boyları farklı'); Object.keys(q.v).forEach(r => { if (!['kk', 'sn', 'hh', 'oh', 'al', 'cr', 'to', 'gh', 'tk', 'D', 'T', 'k', 'S', 'be', 'zl', 'da', 'cu', 'zi', 'k1', 'k2', 'sp'].includes(r)) err(where, ad + ': ses satırı ' + r); }); } if (q.mel) nota(q.mel, ad); if (q.d && !/^[DTkS.]+$/.test(q.d)) err(where, ad + ': d'); if (!q.s && !q.v && !q.d && !q.c) err(where, ad + ': boş ses'); if (q.grp && [...String(q.grp)].reduce((a, b) => a + +b, 0) !== (q.d || Object.values(q.v)[0]).length) err(where, ad + ': grp toplamı'); };
      if (!isStr(s.h)) err(where, s.t + ': h gerekli');
      if (s.t === 'mzvur') { ses(s, 'mzvur'); const n = s.d ? s.d.length : Object.values(s.v)[0].length; if (!s.grp && n % (s.sub || 2)) err(where, 'mzvur: ölçü boyu sub katı değil'); if (s.v && (s.ben || ['kk', 'sn']).some(r => !(s.v[r] || '').includes('x'))) err(where, 'mzvur: ben satırı boş'); }
      if (s.t === 'mzyaz') ses(s, 'mzyaz');
      if (['mztempo', 'mzbir'].includes(s.t)) s.tur.forEach((q, i) => ses(q.ses, `${i + 1}. tur`));
      if (s.t === 'mztempo') s.tur.forEach((q, i) => { if (q.bpm !== q.ses.bpm) err(where, `${i + 1}. tur: bpm farklı`); });
      if (s.t === 'mzsec') s.tur.forEach((q, i) => { (q.iki || [q.ses]).forEach(x => ses(x, `${i + 1}. tur`)); if (!q.o || q.o.length < 2 || !isStr(q.q)) err(where, `${i + 1}. tur eksik`); });
      if (s.t === 'pyakis') { if (!s.pad) { nota(s.nota, 'nota'); const M = n => { const r = /^([A-G])(#?)(-?\d)$/.exec(n); return 12 * (+r[3] + 1) + { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }[r[1]] + (r[2] ? 1 : 0); }, [a, b] = (s.alan || ['C4', 'C5']).map(M); s.nota.trim().split(/\s+/).forEach(q => { const n = q.split(':')[0]; if (n !== '-' && (M(n) < a || M(n) > b)) err(where, `pyakis: ${n} klavyenin dışında`); }); } else if (s.nota.trim().split(/\s+/).some(q => q[0] !== '-' && !s.pad[+q.split(':')[0] - 1])) err(where, 'pyakis: ped yok');
        const top = t => t.trim().split(/\s+/).reduce((x, q) => x + +(q.split(':')[1] || 1), 0); for (const k of ['es', 'ust']) if (s[k]) { nota(s[k], k); if (Math.abs(top(s[k]) - top(s.nota)) > 0.01) err(where, `pyakis: ${k} ${top(s[k])} vuruş, nota ${top(s.nota)}`); } if (s.parmak && s.parmak.split(' ').length !== s.nota.trim().split(/\s+/).length) err(where, 'pyakis: parmak sayısı'); }
      if (s.t === 'pydoga') { nota(s.es, 'es'); nota(s.yak, 'yak'); }
      break; }
    case 'kpcoz': case 'kpkarar': case 'kpev': { const g = n => readFileSync(new URL('../src/mods/' + n, import.meta.url), 'utf8'), a = g('cube.js'), b = g('cube2.js');
      const K = globalThis.__KP ||= new Function(a.slice(a.indexOf('/*RKCORE*/'), a.indexOf('/*RKCORE-END*/')) + b.slice(b.indexOf('/*KPCORE*/'), b.indexOf('/*KPCORE-END*/')) + ';return {kpKur,kpHedef,kpCozum,kpUyg,KPH,rkParse,rkNew,kpPar,kpAd,kpNorm}')();
      try {
        if (s.t === 'kpcoz' && !s.serbest) { const S = K.kpKur(s), h = s.hedef || 'solved'; if (!K.KPH.includes(h) && !h.startsWith('piece:')) { err(where, 'kpcoz: hedef bilinmiyor'); break; } if (!s.min && K.kpHedef(S, h)) err(where, 'kpcoz: başlangıç zaten hedefte'); if (s.koc !== 0) { const r = K.kpCozum(S, K.KPH.indexOf(h) + 1); if (!r || !K.kpHedef(r.S, h)) err(where, 'kpcoz: koç hedefe ulaşamıyor'); } if (s.cip) K.rkParse(s.cip); }
        if (s.t === 'kpkarar') s.tur.forEach((q, i) => { const S = K.kpKur(q); if (!S || q.o.length < 2 || q.o.some(o => !isStr(o[0]) || !isStr(o[2]))) err(where, `kpkarar: ${i + 1}. tur eksik`); q.o.forEach((o, j) => { const X = K.kpUyg(S, o[1] || ''); if (q.hedef && K.kpHedef(X, q.hedef) !== (j === 0)) err(where, `kpkarar: ${i + 1}. tur, "${o[0]}" ${j ? 'da' : ''} hedefi ${j ? 'tutturuyor' : 'tutturmuyor'}`); }); });
        if (s.t === 'kpev') { const ad = new Set(K.kpPar(K.rkNew()).map(K.kpAd)); s.tur.forEach(q => { if (!K.kpKur(q) || !ad.has(K.kpNorm(q.p))) err(where, 'kpev: parça yok: ' + q.p); }); }
      } catch (e) { err(where, 'küp: ' + e.message); }
      break; }
    case 'cube': {
      const K = RKK();
      try {
        const sol = K.rkParse(s.sol);
        if (sol.some(m => !/^[RLUDFBy]$/.test(m.f))) err(where, 'sol sadece R L U D F B y hamleleri kullanmalı (düğmeler bunlar)');
        const S0 = K.rkDo(K.rkNew(), s.setup || '');
        if (!s.min && K.rkGoal(S0, s.goal || 'solved')) err(where, `başlangıç zaten "${s.goal}" hedefinde`);
        if (s.min && sol.reduce((a, m) => a + (m.q === 2 ? 2 : 1), 0) < s.min) err(where, 'sol, min hamleden kısa');
        if (!K.rkGoal(K.rkDo(S0, s.sol), s.goal || 'solved')) err(where, `sol hedefe ("${s.goal}") ulaşmıyor`);
        if (s.algo) K.rkParse(s.algo);
      } catch (e) { err(where, 'cube: ' + e.message); }
      break; }
    case 'pexp': {
      const need = { coin: ['n', 'k'], next: ['k'], dice2: ['sum'], six: ['n'], monty: [], bday: ['n'], test: ['prev', 'sens', 'fp'], lotto: ['pick', 'of', 'm'], rul: [] }[s.kind];
      if (!need) { err(where, `pexp kind "${s.kind}" bilinmiyor`); break; }
      need.forEach(k => { if (!isNum(s[k])) err(where, `pexp ${s.kind}: ${k} sayı olmalı`); });
      if (s.kind === 'test' && [s.prev, s.sens, s.fp].some(v => !(v > 0 && v < 1))) err(where, 'test oranları 0–1 arası olmalı');
      if (s.kind === 'dice2' && !(s.sum >= 2 && s.sum <= 12)) err(where, 'sum 2–12 olmalı');
      if (!isStr(s.q)) err(where, 'pexp: q gerekli');
      if (s.tol != null && !(s.tol > 0)) err(where, 'tol pozitif olmalı');
      break; }
    case 'rgen': case 'monty':
      if (s.n != null && !(Number.isInteger(s.n) && s.n >= 3)) err(where, 'n en az 3 tam sayı olmalı');
      break;
    case 'phish': {
      if (!['sms', 'mail', 'wa', 'call'].includes(s.kind)) err(where, `phish kind "${s.kind}" geçersiz`);
      if (!Array.isArray(s.parts) || !s.parts.length || s.parts.some(p => !Array.isArray(p) || typeof p[0] !== 'string')) { err(where, 'phish: parts [[metin, neden?]] olmalı'); break; }
      if (s.from && (!Array.isArray(s.from) || !isStr(s.from[0]))) err(where, 'phish: from [ad, neden?] olmalı');
      if (typeof s.fake !== 'boolean') err(where, 'phish: fake true/false olmalı');
      const nf = s.parts.filter(p => p[1]).length + (s.from && s.from[1] ? 1 : 0) + (s.att && s.att[1] ? 1 : 0);
      if (s.fake && !nf) err(where, 'sahte mesajda işaret yok');
      if (s.need != null && s.need > nf) err(where, `need (${s.need}) işaret sayısından (${nf}) büyük`);
      if (!isStr(s.ex)) err(where, 'phish: ex gerekli');
      break; }
    case 'url': {
      const m = /^(https?:\/\/)?([^/?#]+)/.exec(s.u || '');
      if (!m || m[2].split('.').length < 2) err(where, `url geçersiz: ${s.u}`);
      if (!isStr(s.ex)) err(where, 'url: ex gerekli');
      break; }
    case 'sheet': {
      if (!Array.isArray(s.grid) || !s.grid.length || !s.want || !s.sol) { err(where, 'sheet: grid, want, sol gerekli'); break; }
      const K = SHK(), raw = K.shRaw(s.grid); Object.assign(raw, s.sol); const v = K.shBook(raw);
      for (const [a, w] of Object.entries(s.want)) { if (!(a in s.sol)) err(where, `${a}: sol içinde yok`); else if (!K.shSame(v(a), w)) err(where, `${a}: sol ${JSON.stringify(v(a))} veriyor, want ${JSON.stringify(w)}`); }
      break; }
    case 'drill': {
      const K = ['add2', 'sub2', 'tbl', 'mul1', 'addnear', 'change', 'x11', 'sq5', 'x5', 'near', 'pct', 'disc', 'cart', 'base', 'mix'];
      if (!K.includes(s.kind)) err(where, `bilinmeyen soru türü "${s.kind}"`);
      if (!Number.isInteger(s.n) || s.n < 3 || s.n > 20) err(where, 'n 3-20 arası tam sayı olmalı');
      if (!Number.isInteger(s.need) || s.need < 1 || s.need > s.n) err(where, 'need 1..n olmalı');
      if (s.tol !== undefined && !(s.tol > 0 && s.tol < 0.3)) err(where, 'tol 0-0,3 arası olmalı');
      if (s.bench !== undefined && !['start', 'end'].includes(s.bench)) err(where, 'bench start ya da end');
      break;
    }
    case 'chain': {
      if (!isStr(s.q) || !Array.isArray(s.parts) || !s.parts.length) { err(where, 'chain için q ve parts gerekli'); break; }
      const OP = { '+': (a, b) => a + b, '−': (a, b) => a - b, '×': (a, b) => a * b, '÷': (a, b) => a / b }, num = x => +x.replace(/\./g, '');
      s.parts.forEach((p, i) => { if (!isStr(p.l) || !Number.isInteger(p.a) || p.a < 0) return err(where, `parts[${i}]: l ve pozitif tam sayı a gerekli`);
        const m = p.l.match(/^([\d.]+) ([+−×÷]) ([\d.]+)$/); if (m && OP[m[2]](num(m[1]), num(m[3])) !== p.a) err(where, `parts[${i}]: ${p.l} = ${OP[m[2]](num(m[1]), num(m[3]))}, ${p.a} değil`); });
      if (s.area) { const [a, b, c] = s.area; if (a * c !== s.parts[0].a || b * c !== s.parts[1]?.a) err(where, 'area ile ilk iki satır uyuşmuyor'); }
      break;
    }
    case 'board': {
      const PK = ['wire', 'bulb', 'battery', 'switch', 'res', 'led', 'fuse'], used = {}, at = new Map();
      if (!['light', 'series', 'parallel', 'switch', 'and', 'or', 'led'].includes(s.goal)) err(where, `bilinmeyen hedef "${s.goal}"`);
      for (const [k, v] of Object.entries(s.parts || {})) if (!PK.includes(k) || !Number.isInteger(v) || v < 1) err(where, `parts.${k} geçersiz`);
      const put = (nm, [e, p, f], fixed) => { if (!Number.isInteger(e) || e < 0 || e > 16) return err(where, `${nm}: kenar ${e} 0-16 dışında`);
        if (p === 'erase') { const q = at.get(e); if (!q) err(where, `${nm}: ${e} kenarında silinecek parça yok`); else if (q.fixed) err(where, `${nm}: sabit parça silinemez`); else { at.delete(e); if (!q.fixed) used[q.p]--; } return; }
        if (!PK.includes(p)) return err(where, `${nm}: bilinmeyen parça "${p}"`);
        if (at.has(e)) return err(where, `${nm}: ${e} kenarı dolu`);
        at.set(e, { p, fixed }); if (!fixed) { used[p] = (used[p] || 0) + 1; if (used[p] > (s.parts?.[p] || 0)) err(where, `${nm}: "${p}" stoğu yetmiyor`); } };
      (s.fixed || []).forEach(x => put('fixed', x, true));
      (s.pre || []).forEach(x => put('pre', x, false));
      if (!Array.isArray(s.sol) || !s.sol.length) err(where, 'board için sol gerekli');
      else s.sol.forEach(x => put('sol', x, false));
      break;
    }
    case 'scene': {
      const N = s.nodes || {}, start = s.start || 'a';
      if (!N[start]) { err(where, `başlangıç düğümü "${start}" yok`); break; }
      let ends = 0;
      for (const [id, n] of Object.entries(N)) {
        if (!isStr(n.t) || !Array.isArray(n.o) || !n.o.length) err(`${where}.${id}`, 't ve o gerekli');
        for (const c of n.o || []) {
          if (!isStr(c.l)) err(`${where}.${id}`, 'seçenek metni (l) yok');
          if (!c.bad && !c.go) err(`${where}.${id}`, `"${c.l}": go ya da bad gerekli`);
          if (c.go && c.go !== 'end' && !N[c.go]) err(`${where}.${id}`, `go="${c.go}" diye bir düğüm yok`);
          if (c.go === 'end') ends++;
        }
        if (!(n.o || []).some(c => c.go)) err(`${where}.${id}`, 'ilerleyen (go) seçenek yok: senaryo burada kilitlenir');
      }
      if (!ends) err(where, 'hiçbir seçenek senaryoyu bitirmiyor (go: "end")');
      break;
    }
    case 'soapq': case 'breadq':
      checkChoice(where, s);
      break;
    case 'chessq':
      checkChoice(where, s);
      checkChess(where, s);
      break;
    case 'anlat': {
      const kinds = new Set([...MODSRC.matchAll(/^(?: (\w+):|ACT\.(\w+)=)\(x,a\)=>/gm)].map(m => m[1] || m[2]));
      if (!isStr(s.h)) err(where, 'anlat: h gerekli');
      if (s.story && !STORIES[s.story]) err(where, `anlat: bilinmeyen çizim "${s.story}"`);
      if (!Array.isArray(s.beats) || !s.beats.length || s.beats.some(b => !isStr(b.b))) { err(where, 'anlat: beats listesi'); break; }
      if (s.bicim) { if (!['oku', 'kartlar', 'zaman', 'adim', 'soru'].includes(s.bicim)) err(where, 'anlat: bicim'); if (s.bicim !== 'oku' && s.beats.slice(s.giris ? 1 : 0).some(b => !isStr(b.t))) err(where, 'kart ve zaman çizgisinde her öğeye t (başlık) gerekli');
        s.beats.forEach((b, i) => { const w = `${where}.${i + 1}`; checkText(w, b.b); if (b.b.length > (s.bicim === 'oku' ? 460 : 300)) warn(w, `uzun (${b.b.length})`); if (b.g && !GORSEL[b.g]) err(w, `görsel yok: ${b.g}`);
          for (const [id, q] of Object.entries(b.a || {})) if (q && q.k && !kinds.has(q.k)) err(w, `${id}: bilinmeyen oyuncu "${q.k}"`); if (s.bicim !== 'oku' && !b.g && !b.a && !i) err(w, 'görsel ya da çizim yok'); }); break; }
      if (s.story && s.beats.length !== STORIES[s.story]) err(where, `anlat ${s.story}: ${STORIES[s.story]} adım olmalı`);
      s.beats.forEach((b, i) => { const w = `${where}.${i + 1}`; checkText(w, b.b); if (b.b.length > 215) warn(w, `uzun adım (${b.b.length})`);
        if (b.g && !GORSEL[b.g]) err(w, `görsel yok: ${b.g}`);
        if (!s.story && !b.g && !b.a && i === 0) err(w, 'ilk adımda çizim ya da görsel yok');
        for (const [id, a] of Object.entries(b.a || {})) if (a) { if (a.k && !kinds.has(a.k)) err(w, `${id}: bilinmeyen oyuncu "${a.k}"`); if (a.k === 'resim' && !GORSEL[a.n]) err(w, `görsel yok: ${a.n}`); } });
      }
      break;
    case 'takas': {
      if (!isStr(s.h) || !isStr(s.b) || !s.var || !s.ist || !Array.isArray(s.tez) || !Array.isArray(s.sol)) { err(where, 'takas: h, b, var, ist, tez, sol gerekli'); break; }
      const H = { ...s.var };
      s.sol.forEach(i => { const t = s.tez[i]; for (const k in t.al) { H[k] = (H[k] || 0) - t.al[k]; if (H[k] < 0) err(where, `takas çözümü: ${k} yetmiyor (${t.k})`); } for (const k in t.ver) H[k] = (H[k] || 0) + t.ver[k]; });
      for (const k in s.ist) if ((H[k] || 0) < s.ist[k]) err(where, `takas çözümü ${k} hedefini tutmuyor`);
      break; }
    case 'karar':
      if (!isStr(s.h) || !Array.isArray(s.d) || !s.d.length) { err(where, 'karar: h ve d gerekli'); break; }
      s.d.forEach((d, i) => { checkText(`${where}.${i + 1}`, d.b); if (d.g && !GORSEL[d.g]) err(where, `görsel yok: ${d.g}`); if (!Array.isArray(d.o) || d.o.length < 2 || d.o.some(o => !isStr(o[0]) || !isStr(o[1]))) err(where, `karar ${i + 1}: en az iki seçenek, her birinin sonucu`); });
      break;
    case 'dokus': { const src = readFileSync(new URL('../src/mods/coffee.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*DKCORE*/'), src.indexOf('/*DKCORE-END*/')) + ';return {dkBot,dkJudge};')(), b = K.dkJudge(K.dkBot(s), s);
      checkText(where, s.b); if (b.length) err(where, 'dokus: örnek döküş geçmiyor: ' + b.join(' ')); break; }
    case 'cek': { const src = readFileSync(new URL('../src/mods/coffee.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*CEKCORE*/'), src.indexOf('/*CEKCORE-END*/')) + ';return {cekIyi};')(), v = Object.assign({ g: s.iyi, str: 2, t: 1, dk: 4 }, s.start);
      checkText(where, s.b); if (K.cekIyi(s, v)) err(where, 'cek: başlangıç zaten iyi');
      if (Object.keys(s.sol).some(k => !s.kon.includes(k)) || !K.cekIyi(s, { ...v, ...s.sol })) err(where, 'cek: sol geçmiyor'); break; }
    case 'tehlike': case 'frenle': case 'takip': { const src = readFileSync(new URL('../src/mods/surus.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*SRCORE*/'), src.indexOf('/*SRCORE-END*/')) + ';return {SRS,srFren,srEl,srYer};')();
      if (s.t === 'tehlike') { checkText(where, s.b); const q = K.SRS[s.sahne]; if (!q) { err(where, 'tehlike: sahne yok'); break; }
        for (let t = q.ip; t <= q.son; t += 0.1) { const [, z] = K.srYer(s.sahne, t); if (!(z > 3)) err(where, `tehlike ${s.sahne}: ${t.toFixed(1)}. saniyede tehlike arabanın önünde değil`); } }
      if (s.t === 'frenle') { checkText(where, s.b); const v = s.hiz, d = s.d - 1; if (!v.includes(s.en) || K.srFren(s.en, 0.6, s.mu, d).vur > 0) err(where, 'frenle: hedef hızda durulamıyor'); if (K.srFren(v[v.length - 1], 0.25, s.mu, d).vur === 0) err(where, 'frenle: en yüksek hız da duruyor'); }
      if (s.t === 'takip') s.tur.forEach((q, i) => { if (!(q.v && q.sn && q.en && isStr(q.ex))) err(where, `takip ${i + 1}`); });
      break; }
    case 'bnduzen': { const src = readFileSync(new URL('../src/mods/band.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*BDCORE*/'), src.indexOf('/*BDCORE-END*/')) + ';return {bnDuz};')();
      checkText(where, s.b); if (K.bnDuz(s.sol)) err(where, 'bnduzen: örnek düzen geçmiyor'); if (!K.bnDuz(s.bas)) err(where, 'bnduzen: başlangıç zaten geçiyor'); break; }
    case 'basi': checkText(where, s.b); break;
    case 'dokun': { const kinds = new Set([...MODSRC.matchAll(/^(?: (\w+):|ACT\.(\w+)=)\(x,a\)=>/gm)].map(m => m[1] || m[2]));
      if (!s.a || !s.yer || !(s.d || []).length) { err(where, 'dokun: a, yer, d gerekli'); break; }
      for (const q of [s.a, ...s.d.flatMap(d => [d.a || {}, d.son || {}])]) for (const [id, v] of Object.entries(q)) if (v && v.k && !kinds.has(v.k)) err(where, `dokun ${id}: bilinmeyen oyuncu "${v.k}"`);
      s.d.forEach((d, i) => { checkText(`${where}.${i + 1}`, d.b); if (!s.yer[d.hedef] || !isStr(d.ok)) err(where, `dokun ${i + 1}: hedef/ok`); for (const k of Object.keys(d.yan || {})) if (!s.yer[k]) err(where, `dokun ${i + 1}: yan "${k}"`); });
      break; }
    case 'karisim': { const src = readFileSync(new URL('../src/mods/parfum.js', import.meta.url), 'utf8');
      const K = new Function(src.slice(src.indexOf('/*PFCORE*/'), src.indexOf('/*PFCORE-END*/')) + ';return {PFM,PFA,pfBak};')(), n = o => Object.values(o).reduce((a, b) => a + b, 0);
      checkText(where, s.b); if (s.mal.some(k => !K.PFM[k]) || Object.keys(s.sol).some(k => !s.mal.includes(k)) || s.hed.some(h => h.aile && !K.PFA[h.aile])) { err(where, 'karisim: bilinmeyen madde/aile'); break; }
      const b = K.pfBak(s, s.sol); if (b.length || n(s.sol) > (s.max || 12)) err(where, 'karisim: örnek formül geçmiyor: ' + b.join(' '));
      if (s.bas && !K.pfBak(s, s.bas).length) err(where, 'karisim: başlangıç zaten geçiyor');
      if (s.mal.some(k => !K.pfBak(s, { [k]: 6 }).length)) err(where, 'karisim: tek madde yetiyor'); break; }
    case 'usta':
      (s.d || []).forEach((d, i) => { checkText(`${where}.${i + 1}`, d.b); if (!MODSRC.includes(`${d.hedef}:[`) || !isStr(d.ok)) err(where, `usta ${i + 1}: hedef/ok`); });
      if (!(s.d || []).length) err(where, 'usta: adım gerekli'); break;
    case 'kavur':
      checkText(where, s.b); if (!Array.isArray(s.want) || !(s.want[1] - s.want[0] >= 7) || s.want[1] > 248) err(where, 'kavur: want aralığı');
      if (!Array.isArray(s.g) || s.g.length !== 11 || s.g.some(n => !GORSEL[n])) err(where, 'kavur: 11 görsel gerekli'); break;
    case 'bardak':
      checkText(where, s.b || s.h); (s.sip || []).forEach((q, i) => { const lo = Object.values(q.want).reduce((a, r) => a + r[0], 0); if (!isStr(q.q) || lo > 270 || Object.values(q.want).some(r => r[0] % 30 || r[0] > r[1])) err(where, `bardak ${i + 1}: tarif`); });
      if (!(s.sip || []).length) err(where, 'bardak: sip gerekli'); break;
    case 'parca':
      if (!isStr(s.h)) err(where, 'parca: h gerekli');
      break;
    case 'cift':
      checkChoice(where, s);
      if (!Array.isArray(s.p) || s.p.length !== 2) err(where, 'cift: iki kare gerekli');
      break;
    case 'fosh': case 'fopick': case 'fodx': {
      const camSrc = MODSRC.slice(MODSRC.indexOf('const SCN={'));
      const okScene = id => new RegExp('\\n ' + id + ':\\{name:').test(camSrc);
      if (!okScene(s.scene)) { err(where, `bilinmeyen sahne "${s.scene}"`); break; }
      if (s.body && !['ff', 'apsc', 'phone'].includes(s.body)) err(where, 'body: ff | apsc | phone');
      if (s.t === 'fosh') {
        if (!isStr(s.h) || !isStr(s.b)) err(where, 'fosh için h ve b gerekli');
        const G = ['exp', 'focus', 'freeze', 'pan', 'silk', 'trail', 'bokeh', 'deep', 'clean', 'steady', 'size', 'empty'];
        if (!Array.isArray(s.goal) || !s.goal.length || s.goal.some(g => !G.includes(g))) err(where, 'fosh: goal listesi');
        if (s.goal && s.goal.includes('focus') && !s.target) err(where, 'focus hedefi için target gerekli');
        if (s.goal && s.goal.includes('size') && !(s.bg && Array.isArray(s.szr))) err(where, 'size için bg ve szr gerekli');
        if (!s.sol) err(where, 'sol gerekli: bot görevi bununla çözer');
      } else if (s.t === 'fopick') {
        if (!isStr(s.q) || !Array.isArray(s.shots) || s.shots.length < 2 || s.shots.length > 4) err(where, 'fopick: q ve 2–4 kare');
        if (!Number.isInteger(s.a) || s.a < 0 || s.a >= (s.shots || []).length) err(where, 'fopick: a');
        if (!isStr(s.ex)) warn(where, 'açıklama (ex) yok');
      } else checkChoice(where, s);
      break; }
    case 'camq':
      checkChoice(where, s);
      checkCam(where, s);
      break;
    case 'guess':
      checkChoice(where, s);
      break;
    case 'fill':
      checkChoice(where, s);
      if ((s.q.match(/___/g) || []).length !== 1) err(where, 'boşluk doldurmada cümlede tam bir ___ olmalı');
      break;
    case 'tf':
      if (!Array.isArray(s.items) || !s.items.length) err(where, 'doğru/yanlış turu boş');
      else s.items.forEach((x, i) => { if (!isStr(x.s)) err(`${where}.${i + 1}`, 'ifade yok'); checkText(`${where}.${i + 1}`, x.ex); });
      break;
    case 'mcq':
      checkChoice(where, s);
      if (s.chord !== undefined) checkChord(where, s);
      break;
    case 'listen':
      checkChoice(where, s);
      if (!isStr(s.say) || !isStr(s.lang)) err(where, 'listen için say ve lang gerekli');
      break;
    case 'order':
      if (!Array.isArray(s.items) || s.items.length < 2) err(where, 'en az 2 madde gerekli');
      else if (dupes(s.items).length) err(where, `aynı madde iki kez: ${dupes(s.items).join(', ')}`);
      break;
    case 'match': {
      if (!Array.isArray(s.pairs) || s.pairs.length < 2) { err(where, 'en az 2 çift gerekli'); break; }
      if (s.pairs.some(p => !Array.isArray(p) || p.length !== 2 || !isStr(p[0]) || !isStr(p[1]))) err(where, 'her çift [sol, sağ] olmalı');
      const L = s.pairs.map(p => p[0]), R = s.pairs.map(p => p[1]);
      if (dupes(L).length || dupes(R).length) err(where, 'eşleştirmede tekrar eden öğe var: cevap belirsiz olur');
      break;
    }
    case 'cards':
      if (!Array.isArray(s.cards) || !s.cards.length) err(where, 'kart yok');
      else s.cards.forEach((c, i) => { if (!isStr(c.f) || !isStr(c.b)) err(`${where}.cards[${i}]`, 'f ve b gerekli'); });
      break;
    case 'estimate': {
      for (const k of ['min', 'max', 'step', 'answer', 'tol']) if (!isNum(s[k])) err(where, `${k} sayı olmalı`);
      if (s.min >= s.max) err(where, 'min < max olmalı');
      if (s.answer < s.min || s.answer > s.max) err(where, `cevap ${s.answer} aralığın dışında`);
      const k = (s.answer - s.min) / s.step;
      if (Math.abs(k - Math.round(k)) > 1e-9 && s.tol < s.step / 2) err(where, `cevap ${s.answer} kaydırıcının adımlarına denk gelmiyor (step ${s.step}, tol ${s.tol})`);
      if (!isStr(s.unit)) err(where, 'unit gerekli');
      break;
    }
    case 'compare': case 'accent': case 'sound':
      if (!isStr(s.q)) err(where, 'soru (q) yok');
      break;
    case 'watch':
      if (!isNum(s.bpm)) err(where, 'bpm gerekli');
      checkPattern(where, s.pattern);
      break;
    case 'build':
      if (!isNum(s.bpm)) err(where, 'bpm gerekli');
      if (!Array.isArray(s.accept) || !s.accept.length) { err(where, 'accept listesi gerekli'); break; }
      s.accept.forEach((p, i) => checkPattern(`${where}.accept[${i}]`, p));
      (s.hints || []).forEach((h, i) => {
        if (!isStr(h.t)) err(`${where}.hints[${i}]`, 'ipucu metni yok');
        if (h.fill && !['hh', 'sn', 'kk'].includes(h.fill)) err(`${where}.hints[${i}]`, `fill="${h.fill}" geçersiz`);
      });
      break;
    case 'tap':
      if (!isNum(s.bpm) || !Number.isInteger(s.n) || !Number.isInteger(s.need)) err(where, 'bpm, n ve need gerekli');
      else if (s.need > s.n) err(where, `need (${s.need}) toplam vuruştan (${s.n}) büyük`);
      if (s.sub !== undefined && ![1, 2].includes(s.sub)) err(where, 'sub 1 ya da 2 olmalı');
      break;
    case 'play': {
      if (!isNum(s.bpm) || !Number.isInteger(s.need)) err(where, 'bpm ve need gerekli');
      checkPattern(where, s.part, ['kk', 'sn']);
      if (s.part && LANE.test(s.part.kk || '') && LANE.test(s.part.sn || '')) {
        const notes = ([...s.part.kk].filter(c => c === 'x').length + [...s.part.sn].filter(c => c === 'x').length) * (s.bars || 2);
        if (s.need > notes) err(where, `need (${s.need}) çalınacak nota sayısından (${notes}) büyük`);
      }
      break;
    }
    case 'mission':
      if (!isStr(s.h) || !isStr(s.b)) err(where, 'mission için h ve b gerekli');
      if (s.timer !== undefined && (!Number.isInteger(s.timer) || s.timer <= 0)) err(where, 'timer pozitif saniye olmalı');
      break;
  }
}

const loaded = loadCourses(root);
for (const e of loaded.errs) errors.push(e);
const ids = [];
/* ders filmi (src/mods/dersfilmi.js) */
function checkFilm(w, f, ids) {
  if (!isStr(f.ad) || !isStr(f.alt)) err(w, 'ad ve alt gerekli');
  if (!Array.isArray(f.k) || !f.k.length || !f.k[0].bl) return err(w, 'k listesi bir bölümle (bl) başlamalı');
  const pics = JSON.parse(readFileSync(join(root, 'courses/gorsel/kaynak.json'), 'utf8'));
  f.k.forEach((b, i) => {
    const k = `${w} #${i + 1}`, kinds = ['q', 'dk', 'kr', 'kd', 'sr'].filter(t => b[t]);
    if (b.tk) return;
    const t = b.b || b[kinds[0]];
    if (!isStr(t)) return err(k, 'metin yok');
    if (t.length > 300) err(k, `metin çok uzun (${t.length})`);
    for (const x of [t, b.ok, ...(Array.isArray(b.no) ? b.no : Object.values(b.no || {}))]) if (x && (x.match(/\*\*/g) || []).length % 2) err(k, 'kapanmamış **');
    if (b.g && !pics[b.g]) err(k, `görsel yok: ${b.g}`);
    if (kinds.length > 1) err(k, 'tek soru türü olmalı');
    if (kinds.length && !b.kr && !ids.includes(b.ders)) err(k, `ders: "${b.ders}" bulunamadı`);
    if (b.q && !(Array.isArray(b.o) && b.o.length > 1 && isStr(b.ok) && (b.no || []).length === b.o.length - 1)) err(k, 'q: o, ok ve her yanlış için no gerekli');
    if (b.dk && !(b.yer && b.yer[b.hedef] && isStr(b.ok) && Object.keys(b.yer).every(y => y === b.hedef || isStr((b.no || {})[y])))) err(k, 'dk: yer, hedef, ok ve her yanlış yer için no gerekli');
    if (b.kr && !(b.o || []).every(o => isStr(o[0]) && isStr(o[1]))) err(k, 'kr: o [etiket, sonuç] listesi');
    if (b.kd && !(b.min < b.max && isStr(b.birim) && Array.isArray(b.son) && b.son.at(-1)[0] >= b.max && b.son.some(r => r[1]))) err(k, 'kd: min, max, birim, son');
    if (b.sr && !(b.o.length > 2 && (b.no || []).length === b.o.length && isStr(b.ok))) err(k, 'sr: o, no, ok');
  });
}
for (const c of loaded.courses) {
  const where = `${c._where} [${c.id}]`;
  if (!/^[a-z0-9-]+$/.test(c.id || '')) err(where, 'kurs id yalnızca küçük harf, rakam ve - olmalı');
  ids.push(c.id);
  if (!isStr(c.title) || !isStr(c.sub)) err(where, 'title ve sub gerekli');
  if (!CATS.some(k => k.id === c.cat)) err(where, `bilinmeyen kategori "${c.cat}"`);
  if (!isStr(c.icon)) err(where, 'icon gerekli');
  if (!(c.review || []).length) warn(where, 'tekrar kartı (r:) yok');
  if (!THEMES.has(c.theme)) err(where, `bilinmeyen tema "${c.theme}"`);
  if (!['isaret', 'beden', 'atbin', 'rusya', 'demircilik', 'iyi-giyinmek', 'endulus', 'ikds', 'mogol', 'cizim', 'vucut', 'sihir', 'japon', 'dinozor', 'kuvvet', 'eksper', 'selcuk', 'evara', 'isyeri', 'amerika', 'kit', 'cam', 'dunya', 'gitar', 'bds', 'balik', 'osmanli', 'istanbul', 'turkiye', 'tabela', 'chess', 'soap', 'aid', 'money', 'piano', 'drive', 'sky', 'bread', 'coffee', 'circuit', 'mental', 'memory', 'breath', 'sheet', 'phish', 'prob', 'cube', 'color', 'robot', 'sudoku', 'ferment', 'tavla', 'cyr', 'haggle', 'sql', 'photo', 'dama', 'darbuka', 'greek', 'hangul', 'kana', 'hydro', 'drift', 'band', 'germany', 'oto', 'yelken', 'sanayi', 'veba', 'buhran', 'cernobil', 'bakim', 'fetih', 'film', 'soguk', 'tamir', 'roma', 'dj', 'mimari', 'milli', 'ahsap', 'kagit', 'parfum', 'none'].includes(c.hero)) err(where, `hero bilinmiyor: "${c.hero}"`);
  (c.review || []).forEach((r, i) => { if (!isStr(r.k) || !isStr(r.v)) err(`${where}.review[${i}]`, 'k ve v gerekli'); });
  if (dupes((c.review || []).map(r => r.k)).length) err(where, 'tekrar kartlarında aynı k iki kez: ilerleme bu anahtarla saklanır');
  const lessonIds = [];
  for (const u of c.units || []) for (const l of u.lessons || []) {
    const lw = `${where} › ${l.id}`;
    lessonIds.push(l.id);
    if (!TAGS.has(l.tag)) err(lw, `bilinmeyen etiket "${l.tag}"`);
    if (!Number.isInteger(l.mins) || l.mins <= 0) err(lw, 'mins pozitif tam sayı olmalı');
    if (!Array.isArray(l.steps) || !l.steps.length) err(lw, 'adım yok');
    else l.steps.forEach((s, i) => (KURS = c, 0) || checkStep(`${lw} #${i + 1} (${s.t})`, s));
  }
  if (c.film) checkFilm(`${where} film`, c.film, lessonIds);
  if (c.film) { const y = join(root, 'courses/ses', c.id + '.json'), S = existsSync(y) ? JSON.parse(readFileSync(y, 'utf8')) : { d: {} }, eks = filmCumle(c.film).filter(x => !S.d[x.k]);
    if (eks.length) err(`${where} film`, `${eks.length} cümlenin ses kaydı yok (scripts/film_ses.py çalıştır), ilki: "${eks[0].t}"`); }
  if (dupes(lessonIds).length) err(where, `aynı ders id'si iki kez: ${dupes(lessonIds).join(', ')}`);
}
if (dupes(ids).length) err('courses', `aynı kurs id'si iki kez: ${dupes(ids).join(', ')}`);
const order = ids;

for (const w of warnings) console.log('uyarı  ' + w);
for (const e of errors) console.log('HATA   ' + e);
console.log(errors.length ? `\n${errors.length} hata, ${warnings.length} uyarı.` : `Tamam: ${order.length} kurs geçerli${warnings.length ? `, ${warnings.length} uyarı` : ''}.`);
process.exit(errors.length ? 1 : 0);
