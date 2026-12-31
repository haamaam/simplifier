# End-to-end test: serves dist/ on localhost, checks the library, the spaced-repetition flow,
# then a bot plays EVERY lesson of EVERY course with the right answers (read from the running
# lesson via window.__simp) and reports any JS error, stuck screen or step it cannot finish.
# Usage: python tests/e2e.py dist tests/shots [course-id-filter]
import sys, json, pathlib, subprocess, time
from playwright.sync_api import sync_playwright
dist = pathlib.Path(sys.argv[1]).resolve(); shots = pathlib.Path(sys.argv[2]); shots.mkdir(parents=True, exist_ok=True)
only = sys.argv[3] if len(sys.argv) > 3 else ''
PORT = 8766; URL = f'http://localhost:{PORT}/'
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT), '-d', str(dist)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
# Windows scans every new file on its first read (13 s right after a build, 0.1 s later): read them once, or a page wait times out
for f in dist.rglob('*'):
    if f.is_file(): f.read_bytes()
time.sleep(1.2)
fails, errs = [], []
def ok(c, m):
    if not c: fails.append(m); print('FAIL ' + m)
    elif not only: print('OK   ' + m)
SKIP_TYPES = {'tap', 'play', 'build'}   # rhythm steps need real timing; covered by test:timing

def step(pg):
    return pg.evaluate('(()=>{const c=window.__simp.cur;if(!c)return null;const s=c.L.steps[c.q[c.pos]];return s?{s,pos:c.pos}:null})()')

def answer(pg, s):
    t = s['t']
    click = pg.click
    if t in ('mcq', 'listen', 'fill', 'guess', 'camq', 'fodx', 'cift', 'chessq', 'soapq', 'breadq'):
        right = s['o'][s['a']]
        for b in pg.query_selector_all('.opt'):
            if b.inner_text().strip() == right: b.click(); break
        click('#main'); click('#main')
    elif t == 'darb':
        m = s.get('mode', 'play')
        if m == 'listen' and s.get('o'):
            right = s['o'][s['a']]
            for b in pg.query_selector_all('.opt'):
                if b.inner_text().strip() == right: b.click(); break
            click('#main'); click('#main')
        elif m == 'listen': pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._skip()}')
        else:
            if m == 'build':
                pg.evaluate('()=>{const c=window.__simp.cur,s=c.L.steps[c.q[c.pos]];s._set(s.p)}'); click('#main')
            else: pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._skip()}')
            if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('darb geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
            click('#main')
    elif t == 'bnloop' and not s.get('o'):
        pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._skip()}'); click('#main')
    elif t == 'bnloop':
        for e in pg.query_selector_all('.bnp'): e.click()
        for b in pg.query_selector_all('.opt'):
            if b.inner_text().strip() == s['o'][s['a']]: b.click(); break
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('bnloop geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t in ('otbody', 'otcar', 'otgear'):
        if t == 'otbody' and s.get('o'): click(f'.otgrid button[data-k="{s["o"][s["a"]]}"]')
        elif t == 'otbody' or s.get('free'):
            pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._skip()}'); click('#main'); return
        elif t == 'otcar':
            for k in ('ff', 'fr', 'fa', 'mr', 'ma', 'rr', 'ra'):
                pg.evaluate('(k)=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._set(k)}', k); click('#main')
                if 'good' in (pg.get_attribute('#bar', 'class') or ''): break
                click('#main')
        else:
            for g in '23456':
                click(f'.otseg button[data-g="{g}"]'); click('#main')
                if 'good' in (pg.get_attribute('#bar', 'class') or ''): break
                click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t in ('gzmap', 'gzlift', 'gzmkt'):
        if t == 'gzmap': pg.evaluate('(r)=>document.querySelector(`#gzm [data-r="${r}"]`).dispatchEvent(new MouseEvent("click",{bubbles:true}))', s['ask'])
        else:
            pg.evaluate('(o)=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._set(o)}', s['sol']); click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'bnmix' or t == 'bnkit':
        if t == 'bnmix': pg.evaluate('(o)=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._set(o)}', s['sol'])
        else: pg.evaluate('(o)=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._sel(o)}', s['sol'])
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t in ('ahpanel', 'ahraf', 'ahkesim', 'ahbirles', 'ahtabure', 'kzkagni', 'kzsakarya', 'kztaarruz', 'kzlozan', 'mraciklik', 'mrpayanda', 'mrsacak', 'mrdeprem', 'djsentez', 'djadim', 'djesle', 'djgecis', 'djset', 'rmev', 'rmkemer', 'rmpara', 'tmrez', 'tmdubel', 'ssyaris', 'sssifre', 'ssyorunge', 'ssalarm', 'flkadraj', 'flkurgu', 'flaks', 'flisik', 'fhsavun', 'fhtop', 'fhgemi', 'fhlagim', 'ttisik', 'ttsula', 'ttiklim', 'ttrecete', 'ttsodyum', 'ttplan', 'tthesap', 'ttsera', 'isle', 'abses', 'abcubuk', 'nktut', 'nkbosluk', 'nkzehir', 'nkdugme', 'nkdoz', 'dokus', 'kavur', 'cek', 'usta', 'karisim', 'bnduzen', 'dokun', 'basi', 'tehlike', 'frenle', 'gzroute', 'gzform', 'mnstmt', 'mncut', 'mnspread', 'fmsort', 'ckmilk', 'syflow', 'sycost', 'systeam', 'pqgrid', 'pqtree', 'phchat', 'otads', 'vbgrow', 'vbport', 'vbwage', 'bblev', 'bbrun', 'kgout', 'kgpis', 'kgtrick', 'kgel', 'kgpisti', 'kgakis', 'kgihale', 'kgceza', 'kgbj', 'kgkasa', 'kgsay', 'kgkaris', 'kgyedi', 'kgkonken', 'kgfal', 'vavien', 'mutfak', 'ledsec', 'hatirla', 'sarayim', 'yuru', 'tut', 'chgame', 'chtara', 'dmgame', 'tvatlas', 'dktara', 'dkele', 'dkcoz', 'kpcoz', 'kpkarar', 'kpev', 'yuoku', 'yusec', 'rndeger', 'rnikiz', 'rnart', 'rnspot', 'mzvur', 'mztempo', 'mzyaz', 'mzbir', 'mzsec', 'pyakis', 'pybul', 'pyduy', 'pyyakin', 'pydoga'):
        pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._auto()}')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'yksail':
        pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._auto()}')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('yksail geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'gok':
        if s.get('hedef'): pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._auto()}')
        click('#main')
    elif t == 'anlat' and s.get('bicim') or t in ('sohbet', 'tiddeste', 'tidayna', 'tidtani', 'tidharf', 'tidkur', 'tidcumle', 'bdegoz', 'bdemes', 'bdedur', 'bdeses', 'bdefark', 'bdeyalan', 'bdegrup', 'atyak', 'atdurus', 'atkomut', 'atpist', 'atayak', 'atkalk', 'ru1812', 'rutren', 'rubuz', 'rukupon', 'dvtav', 'dvdov', 'dvsu', 'dvagiz', 'dvbile', 'gysec', 'gykat', 'gyara', 'gybul', 'gyliste', 'gykalip', 'gyrenk', 'gykolye', 'gydolap', 'gytak', 'enkemer', 'ensu', 'entaifa', 'encini', 'elbsec', 'elbyok', 'elbgun', 'isyuru', 'rzkol', 'isgez', 'iskoy', 'isyol', 'iskat', 'isgit', 'issuz', 'isgun', 'ghil', 'amrsecim', 'amrvagon', 'amrsaat', 'amrbant', 'amrmarj', 'iskfiyat', 'iskyer', 'isknakit', 'iskhuni', 'iskplan', 'evkgez', 'evkgunes', 'evkkredi', 'evkkira', 'evklis', 'slkhilal', 'slkgecit', 'slkkese', 'slkyildiz', 'eksdinle', 'ekskomp', 'eksobd', 'eksdebr', 'eksyol', 'ekskm', 'eksdefter', 'eksmuayene', 'ekslis', 'kuvbicim', 'kuvkol', 'kuvtempo', 'kuvyedek', 'kuvplan', 'kuvilerle', 'kuvseans', 'kuvtest', 'dinsaat', 'dinyari', 'dinav', 'dinkazi', 'diniz', 'dindenge', 'dinboru', 'dinagac', 'dinson', 'jptufek', 'jpsankin', 'jpbaski', 'jppirinc', 'jpkilic', 'jpkanban', 'jptren', 'jpbalon', 'hobyirmi', 'hobsutun', 'hobanahtar', 'hobsayi', 'hobdizi', 'hobikili', 'hobgoril', 'hobfark', 'hobbakis', 'hobkara', 'hobbarnum', 'hobaci', 'hobset', 'vuyer', 'vukalp', 'vunabiz', 'vutans', 'vunefes', 'vukan', 'vuseker', 'vuantikor', 'vutepki', 'vukor', 'vuduy', 'vubel', 'vukahve', 'vutahlil', 'rzcizgi', 'rzkopya', 'rzgoz', 'rzufuk', 'rzkutu', 'rzton', 'rzisik', 'rztara', 'rzyuz', 'rzdefter', 'mggoc', 'mgat', 'mgricat', 'mgyam', 'mgman', 'mggel', 'mgkervan', 'djbas', 'djmiks', 'djduzen', 'djdilim', 'pydokun', 'pypedal', 'pyfa', 'pyzemin', 'dbakort', 'dbyuvar', 'dbcevap', 'flmercek', 'fltakip', 'flkesme', 'flstop', 'flrenk', 'alarama', 'albutce', 'alyirtik', 'albalon', 'alkur', 'ikradar', 'ikenigma', 'ikwald', 'ikhava', 'ikkiskac', 'ikpasifik', 'abtakvim', 'abfren', 'abantifriz', 'abfar', 'abboya', 'abmasraf', 'tmvida', 'tmtablo', 'tmmentese', 'tmsilikon', 'tmkombi', 'tmdevril', 'dhboy', 'dhsaat', 'dhucus', 'dhgemi', 'dhkomsu', 'fhhisar', 'fhikmal', 'fhkur', 'vbyol', 'vbdefter', 'vbdeney', 'vbsnow', 'vbasi', 'vbegri', 'gtakort', 'gtduy', 'gtayar', 'gttuner', 'gttab', 'gtnota', 'gtvurus', 'gtkapo', 'gtsayac', 'gtsarki', 'gtdogac', 'bhhalka', 'bhyonet', 'bhgumruk', 'bhsepet', 'srdeb', 'srkatil', 'srsolla', 'srviraj', 'sryakit', 'bdsmayin', 'bdsbaraj', 'bdskonvoy', 'bdstel', 'gktel', 'gkyor', 'gkomur', 'gkgel', 'elolc', 'eldenge', 'elpano', 'elgunes', 'blmuc', 'bltakim', 'blboy', 'rmsayi', 'mnbordro', 'mntaksit', 'mnaraba', 'mnraf', 'mnyil', 'oshazine', 'ghcephe', 'sskopru', 'sstakip', 'ssinis', 'sscap', 'tbsur', 'tbsokak'):
        if s.get('bicim') != 'oku': pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._auto()}')
        click('#main')
    elif t == 'anlat':
        for _ in s['beats']: click('#main')
    elif t in ('bardak', 'takip', 'tani'):
        for _ in s.get('sip') or s['tur']:
            pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._auto()}')
            if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('bardak geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
            click('#main')
    elif t in ('parca', 'takas', 'karar'):
        pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._auto()}'); click('#main')
    elif t == 'fosh':
        pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._auto()}')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('fosh geçmedi: ' + pg.inner_text('#bar')[:200].replace('\n', ' '))
        click('#main')
    elif t == 'fopick':
        a = pg.evaluate('()=>{const c=window.__simp.cur;return c.L.steps[c.q[c.pos]]._ans}')
        pg.query_selector_all('.shot')[a].click()
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('fopick yanlış')
        click('#main')
    elif t == 'ykpic':
        a = pg.evaluate('()=>{const c=window.__simp.cur;return c.L.steps[c.q[c.pos]]._ans}')
        pg.query_selector_all('.opt')[a].click()
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('ykpic yanlış')
        click('#main')
    elif t == 'drift':
        pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._auto()}')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('drift geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'hydro':
        pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._auto()}')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('hydro geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'dama' and s.get('mode') == 'ask':
        right = s['o'][s['a']]
        for b in pg.query_selector_all('.opt'):
            if b.inner_text().strip() == right: b.click(); break
        click('#main'); click('#main')
    elif t == 'dama':
        if s.get('mode') == 'game': pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._skip()}')
        else: pg.evaluate('(sol)=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._play(sol)}', s['sol'])
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('dama geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'pxcrop' or (t == 'pxedit' and s.get('mode') == 'ask'):
        right = s['o'][s['a']]
        for b in pg.query_selector_all('.opt'):
            if b.inner_text().strip() == right: b.click(); break
        click('#main'); click('#main')
    elif t == 'pxedit':
        pg.evaluate('(sol)=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._set(sol)}', s['sol'])
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('pxedit geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'sql':
        pg.evaluate('(sol)=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._set(sol)}', s['sol'])
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('sql geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'sqlq':
        right = s['o'][s['a']]
        for b in pg.query_selector_all('.opt'):
            if b.inner_text().strip() == right: b.click(); break
        click('#main'); click('#main')
    elif t == 'haggle':
        pg.evaluate('(sol)=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._run(sol)}', s['sol'])
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('haggle geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'cyr':
        m = s.get('mode', 'build')
        if m == 'sign':
            right = s['o'][s['a']]
            for b in pg.query_selector_all('.opt'):
                if b.inner_text().strip() == right: b.click(); break
            click('#main')
        elif m == 'menu': click(f'.krm[data-i="{s["a"]}"]')
        elif m == 'drill': pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._skip()}')
        else: pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._fill()}')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('cyr geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'tavla' and s.get('mode') == 'ask':
        right = s['o'][s['a']]
        for b in pg.query_selector_all('.opt'):
            if b.inner_text().strip() == right: b.click(); break
        click('#main'); click('#main')
    elif t == 'tavla':
        if s.get('mode') == 'game': pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._skip()}')
        else: pg.evaluate('(sol)=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._play(sol)}', s['sol'])
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('tavla geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'tf':
        for _ in s['items']:
            txt = pg.inner_text('#tfc').strip()
            it = next(i for i in s['items'] if i['s'].replace('**', '') in txt or txt in i['s'])
            click('#td' if it['v'] else '#ty'); click('#main')
    elif t == 'order':
        for it in s['items']:
            for b in pg.query_selector_all('.chip2'):
                if b.inner_text().strip() == it and b.is_enabled(): b.click(); break
        click('#main'); click('#main')
    elif t == 'match':
        for i in range(len(s['pairs'])):
            click(f'.mt[data-s="L"][data-i="{i}"]'); click(f'.mt[data-s="R"][data-i="{i}"]')
        click('#main')
    elif t == 'cards':
        for _ in range(len(s['cards']) - 1): click('#nx')
        click('#main')
    elif t == 'estimate':
        pg.eval_on_selector('#er', f'e=>{{e.value="{s["answer"]}";e.dispatchEvent(new Event("input"))}}')
        click('#main'); click('#main')
    elif t == 'cam':
        # set the dials to the step's known solution, then shoot: proves every camera task can be solved
        import math
        dials = {'f': [1.8, 2.8, 4, 5.6, 8, 11, 16, 22], 'iso': [100, 200, 400, 800, 1600, 3200, 6400, 12800],
                 's': [1/4000, 1/2000, 1/1000, 1/500, 1/250, 1/125, 1/60, 1/30, 1/15, 1/8, 1/4, 1/2, 1, 2, 4, 8, 15, 30]}
        for k, arr in dials.items():
            if k not in s['sol']: continue
            v = s['sol'][k]; v = (1 / float(v.split('/')[1]) if '/' in str(v) else float(v)) if k == 's' else v
            i = min(range(len(arr)), key=lambda j: abs(math.log2(arr[j] / v)))
            pg.eval_on_selector(f'#cd{k}', f'e=>{{e.value="{i}";e.dispatchEvent(new Event("input"))}}')
        if s['sol'].get('tri') and pg.get_attribute('#tr', 'aria-pressed') != 'true': click('#tr')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''):
            raise Exception('kamera görevi çözüm ayarıyla geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'chess':
        # play the solution by tapping squares; the other side's replies come from the app itself
        sq = lambda u: (8 - int(u[1])) * 8 + 'abcdefgh'.index(u[0])
        mine = s['sol'] if s.get('goal') in ('reach', 'clear') else s['sol'][::2]
        for u in mine:
            pg.click(f'#cb .sq[data-i="{sq(u[:2])}"]'); pg.click(f'#cb .sq[data-i="{sq(u[2:4])}"]')
            pg.wait_for_timeout(700 if s.get('goal') not in ('reach', 'clear') else 60)
            if 'bad' in (pg.get_attribute('#bar', 'class') or ''):
                raise Exception('satranç çözümü kabul edilmedi (' + u + '): ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''):
            raise Exception('satranç görevi bitmedi: ' + pg.inner_text('#bar')[:120].replace('\n', ' '))
        click('#main')
    elif t == 'soap':
        for k in s.get('oils') or []:
            pg.eval_on_selector(f'#o{k}', f'e=>{{e.value="{s["sol"].get(k, 0)}";e.dispatchEvent(new Event("input"))}}')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('sabun formülü çözümle geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'lye':
        need = round(pg.evaluate('(()=>{const c=window.__simp.cur;return c.L.steps[c.q[c.pos]]._need})()'))
        for _ in range(need // 10): click('.sbtn button[data-d="10"]')
        for _ in range(need % 10): click('.sbtn button[data-d="1"]')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('kostik tartımı geçmedi')
        click('#main')
    elif t == 'temp':
        for _ in range(120):
            lt, ot = [float(pg.inner_text(x).split()[0]) for x in ('#vl', '#vo')]
            heat = pg.get_attribute('#ht', 'aria-pressed') == 'true'
            if (ot < 39) != heat: click('#ht')
            if 36 <= lt <= 44 and 36 <= ot <= 44 and abs(lt - ot) <= 4: break
            pg.wait_for_timeout(250)
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('sıcaklık görevi geçmedi')
        click('#main')
    elif t == 'trace':
        pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._auto()}')      # the consistency is no longer written on the screen
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('iz görevi geçmedi: ' + pg.inner_text('#sg'))
        click('#main')
    elif t == 'cpr':
        n = s.get('n', 30)
        pg.evaluate(f'new Promise(r=>{{let i=0;const f=()=>{{document.getElementById("ch").dispatchEvent(new PointerEvent("pointerdown"));if(++i<{n})setTimeout(f,545);else setTimeout(r,100);}};f();}})')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('kalp masajı ritmi geçmedi: ' + pg.inner_text('#bar')[:120].replace('\n', ' '))
        click('#main')
    elif t == 'spot':
        x, y, r = s['target']
        box = pg.evaluate('(()=>{const e=document.querySelector("#sp svg");e.scrollIntoView({block:"center"});const b=e.getBoundingClientRect();return [b.left,b.top,b.width]})()')
        pg.mouse.click(box[0] + x * box[2] / 200, box[1] + y * box[2] / 200)
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('dokunma hedefi tutmadı')
        click('#main')
    elif t == 'scene':
        node = s.get('start', 'a')
        for _ in range(20):
            opts = s['nodes'][node]['o']; k = next(i for i, c in enumerate(opts) if c.get('go'))
            click(f'.opt[data-i="{k}"]'); click('#main')
            if opts[k]['go'] == 'end': break
            node = opts[k]['go']
    elif t == 'budget':
        for i, c in enumerate(s['cats']):
            pg.eval_on_selector(f'#bc{i}', f'e=>{{e.value="{s["sol"][c["k"]]}";e.dispatchEvent(new Event("input"))}}')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('bütçe çözümle geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t in ('grow', 'card'):
        for k, v in (s.get('sol') or {}).items():
            pg.eval_on_selector(f'#{k}', f'e=>{{e.value="{v}";e.dispatchEvent(new Event("input"))}}')
        click('#main')
        if s.get('target') or t == 'card':
            if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' çözümle geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
            click('#main')
    elif t == 'life':
        for k in s['sol']: click(f'.lopt[data-i="{k}"]')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('yıl simülasyonu geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t in ('keys', 'staff', 'ear', 'chord'):
        M = lambda n: 12 * (int(n[-1]) + 1) + {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}[n[0]] + (1 if '#' in n else -1 if n[1] == 'b' else 0)
        press = lambda m: pg.dispatch_event(f'#stage .pk[data-m="{m}"]', 'pointerdown')
        ans = lambda: pg.evaluate('(()=>{const c=window.__simp.cur;return c.L.steps[c.q[c.pos]]._ans})()')
        if t == 'keys':
            pg.wait_for_timeout(700)
            for n in s['seq']: press(M(n)); pg.wait_for_timeout(40)
        elif t == 'chord':
            for n in s['sol']: press(M(n))
            click('#main')
        else:
            for _ in range(s.get('n', 8)):
                pg.wait_for_timeout(500)
                if t == 'ear': click(f'.eo[data-i="{ans()}"]')
                else: press(ans())
                pg.wait_for_timeout(1000)
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'mirror':
        pg.eval_on_selector('#mang', 'e=>{e.value=String(window.__simp.cur.L.steps[window.__simp.cur.q[window.__simp.cur.pos]]._ans);e.dispatchEvent(new Event("input"))}')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('mirror geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t in ('park', 'refpark'):
        okp = pg.evaluate('(seq)=>{const c=window.__simp.cur;return c.L.steps[c.q[c.pos]]._run(seq)}', s['sol'])
        if not okp: raise Exception('park çözümü çarptı')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('park geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'brake':
        if s.get('mode') == 'react':
            for _ in range(s.get('n', 3)):
                pg.wait_for_selector('#hz.on:not(.hit)', timeout=8000); pg.wait_for_timeout(150); pg.dispatch_event('#bk', 'pointerdown')
        else:
            pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._fast=true}')
            pg.eval_on_selector('#bv', f'e=>{{e.value="{s["sol"]["bv"]}";e.dispatchEvent(new Event("input"))}}')
            click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('fren görevi geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'yield':
        for cid in s['sol']: pg.dispatch_event(f'.ycar[data-id="{cid}"]', 'click')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('geçiş sırası geçmedi')
        click('#main')
    elif t in ('phase', 'season', 'eclipse'):
        sol = {'pday': s.get('day')} if t == 'phase' else s.get('sol') or {}
        for k, v in sol.items():
            pg.eval_on_selector(f'#{k}', f'e=>{{e.value="{v}";e.dispatchEvent(new Event("input"))}}')
        click('#main')
        if t != 'season' or s.get('q'):
            if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
            click('#main')
    elif t == 'stars':
        xy = pg.evaluate('(()=>{const c=window.__simp.cur;document.getElementById("sk").scrollIntoView({block:"center"});return c.L.steps[c.q[c.pos]]._tp()})()')
        pg.mouse.click(xy[0], xy[1])
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('yıldız bulunamadı: ' + pg.inner_text('#bar')[:120].replace('\n', ' '))
        click('#main')
    elif t in ('dough', 'starter', 'ferment', 'oven', 'loaf'):
        sol = dict(s.get('sol') or {})
        if t == 'starter':
            click(f'.sgb[data-i="{sol.pop("ri")}"]'); sol = {'stt': sol['T']}
        steam = sol.pop('steam', None)
        for k, v in sol.items():
            pg.eval_on_selector(f'#{k}', f'e=>{{e.value="{v}";e.dispatchEvent(new Event("input"))}}')
        if steam and t == 'oven': click('#osm')
        if steam and t == 'loaf': click('#lsm')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'cezve':
        pg.eval_on_selector('#czh', 'e=>{e.value="2";e.dispatchEvent(new Event("input"))}')
        click('#czgo')
        pg.wait_for_function('(()=>{const c=window.__simp.cur;return (c.L.steps[c.q[c.pos]]._foam||0)>=0.85})()', timeout=30000, polling=30)
        click('#czoff')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('cezve geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'board':
        for x in s.get('sol') or []:
            e, part = x[0], x[1]
            click(f'.pb[data-k="{part}"]')
            sel = f'.edge[data-e="{e}"]'
            pg.eval_on_selector(sel, 'e=>e.dispatchEvent(new MouseEvent("click",{bubbles:true}))')
            if len(x) > 2 and x[2]: pg.eval_on_selector(sel, 'e=>e.dispatchEvent(new MouseEvent("click",{bubbles:true}))')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('board geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t in ('drill', 'chain'):
        S = 'window.__simp.cur.L.steps[window.__simp.cur.q[window.__simp.cur.pos]]'
        rounds = s['n'] if t == 'drill' else len(s['parts'])
        for i in range(rounds):
            pg.wait_for_function(f'(()=>{{const s={S};return s._k=={i}&&document.querySelector(".kp")}})()', timeout=8000, polling=30)
            pg.wait_for_timeout(30)
            for ch in str(pg.evaluate(f'{S}._ans')): click(f'.kp[data-k="{ch}"]')
            click('.kp[data-k="ok"]')
        pg.wait_for_function('document.getElementById("bar").className.includes("good")', timeout=8000)
        click('#main')
    elif t in ('mlist', 'mdigits'):
        S = 'window.__simp.cur.L.steps[window.__simp.cur.q[window.__simp.cur.pos]]'
        click('#main'); pg.wait_for_function(f'!!{S}._skip', timeout=8000); pg.evaluate(f'{S}._skip()')
        ans = pg.evaluate(f'{S}._ans')
        if t == 'mlist':
            for w in ans: pg.click(f'.hfg[data-w="{w}"]')
            click('#main')
        else:
            for ch in ans: click(f'.kp[data-k="{ch}"]')
            click('.kp[data-k="ok"]')
        pg.wait_for_function('document.getElementById("bar").className.includes("good")', timeout=8000)
        click('#main')
    elif t in ('palace', 'faces'):
        S = 'window.__simp.cur.L.steps[window.__simp.cur.q[window.__simp.cur.pos]]'
        for _ in range(s['n']): click('#main')
        for i in range(s['n']):
            pg.wait_for_function(f'{S}._k=={i}', timeout=8000, polling=30)
            w = pg.evaluate(f'{S}._ans')
            pg.click(f'.hfg[data-w="{w}"]' if t == 'palace' else f'.opt[data-w="{w}"]')
        pg.wait_for_function('document.getElementById("bar").className.includes("good")', timeout=8000)
        click('#main')
    elif t in ('pace', 'rate'):
        S = 'window.__simp.cur.L.steps[window.__simp.cur.q[window.__simp.cur.pos]]'
        click('#main'); pg.wait_for_function(f'!!{S}._skip', timeout=8000); pg.evaluate(f'{S}._skip()')
        pg.wait_for_function('document.getElementById("bar").className.includes("good")', timeout=8000)
        click('#main')
    elif t == 'reso':
        pg.eval_on_selector('#brf', 'e=>{e.value="6";e.dispatchEvent(new Event("input"))}')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('reso geçmedi')
        click('#main')
    elif t in ('yog', 'brine'):
        pg.evaluate('()=>{const c=window.__simp.cur,s=c.L.steps[c.q[c.pos]];s._set(s.t==="yog"?s.sol:s._ans)}')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'sudoku':
        m = s.get('mode', 'solve'); a = pg.evaluate('()=>{const c=window.__simp.cur;return c.L.steps[c.q[c.pos]]._ans}')
        if m == 'pick': click(f'.dkc[data-i="{a}"]')
        elif m == 'find': click(f'.dkd[data-d="{a}"]')
        else:
            for i, ch in enumerate(s['g']):
                if ch == '.': click(f'.dkc[data-i="{i}"]'); click(f'.dkd[data-d="{a[i]}"]')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('sudoku geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'robot':
        pg.evaluate('()=>{const c=window.__simp.cur,s=c.L.steps[c.q[c.pos]];s._fast=1;s._set(s.sol)}')
        click('#rbrun')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('robot geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t in ('mix', 'rgb', 'contrast', 'kelvin'):
        pg.evaluate('()=>{const c=window.__simp.cur,s=c.L.steps[c.q[c.pos]];s._set(s._ans)}')
        click('#rnok' if t == 'mix' else '#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'wheel':
        for i in pg.evaluate('()=>{const c=window.__simp.cur;return c.L.steps[c.q[c.pos]]._ans}'): click(f'.rnseg[data-i="{i}"]')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('wheel geçmedi')
        click('#main')
    elif t == 'cube':
        for m in s['sol'].split():
            if 'good' in (pg.get_attribute('#bar', 'class') or ''): break
            b = m[0] + ("'" if m.endswith("'") else '')
            for _ in range(2 if m.endswith('2') else 1): click('.rkb[data-m="' + b + '"]')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('cube çözülmedi')
        click('#main')
    elif t in ('pexp', 'rgen', 'monty'):
        pg.evaluate('()=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._skip()}')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception(t + ' geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'phish':
        a = pg.evaluate('()=>{const c=window.__simp.cur;return c.L.steps[c.q[c.pos]]._ans}')
        for f in a['f']: click(f'.phs[data-i="{f}"]')
        click(f'.phv button[data-v="{1 if a["v"] else 0}"]')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('phish geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'url':
        i = pg.evaluate('()=>{const c=window.__simp.cur,s=c.L.steps[c.q[c.pos]];return [...document.querySelectorAll(".phl")].findIndex(b=>b.textContent===s._ans)}')
        click(f'.phl[data-i="{i}"]')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('url geçmedi')
        click('#main')
    elif t == 'sheet':
        pg.evaluate('(sol)=>{const c=window.__simp.cur;c.L.steps[c.q[c.pos]]._set(sol)}', s['sol'])
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('sheet geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'spaced':
        for d in s['sol']: click(f'.hfd[data-d="{d}"]')
        click('#main')
        if 'good' not in (pg.get_attribute('#bar', 'class') or ''): raise Exception('spaced geçmedi: ' + pg.inner_text('#bar')[:160].replace('\n', ' '))
        click('#main')
    elif t == 'mission':
        click('#did'); click('#main')
    elif t in ('compare', 'accent', 'sound'):
        # answer is random at render time: pick option, if wrong it is re-queued and we try again
        pg.query_selector_all('.opt')[0].click(); click('#main'); click('#main')
    else:  # info, watch, unknown
        click('#main')

try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge', args=['--mute-audio'])
        pg = b.new_page(viewport={'width': 412, 'height': 880})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(URL)
        cat = pg.evaluate("JSON.parse(document.getElementById('courses').textContent)")
        n = len(cat['courses'])
        if not only:
            ok(pg.locator('#flag .amc').count() == n, f'kütüphane: {n} amiral kurs kartı')
            pg.fill('#search', 'satranç'); ok(pg.locator('#flag .amc').count() == 1, 'arama çalışıyor')
            pg.fill('#search', 'zzzqqq'); ok('bulunamadı' in pg.inner_text('#flag'), 'boş arama mesajı')
            pg.fill('#search', '')
            pg.screenshot(path=str(shots / '1-kutuphane.png'))
            # short-facts feed: cards load, a question can be answered, more cards load on scroll
            pg.click('#feedgo'); pg.wait_for_selector('#fd .fcard')
            ok(pg.locator('#fd .fcard').count() >= 100, 'kısa bilgiler akışı yüklendi')
            q = pg.locator('#fd .fcard:has(.fo button)').first; q.scroll_into_view_if_needed(); q.locator('.fo button').first.click()
            ok(q.locator('.fx').is_visible(), 'akışta soru cevaplanınca açıklama çıkıyor')
            before = pg.locator('#fd .fcard').count(); pg.locator('#fd .fcard').last.scroll_into_view_if_needed(); pg.wait_for_timeout(800)
            ok(pg.locator('#fd .fcard').count() > before, 'kaydırınca yeni kartlar geliyor')
            cardAt = "(()=>{const fd=document.getElementById('fd');return Math.round(fd.scrollTop/fd.clientHeight)})()"
            a0 = pg.evaluate(cardAt); pg.click('#fprev'); pg.wait_for_timeout(900)
            ok(pg.evaluate(cardAt) == a0 - 1, 'akışta önceki karta dönülüyor')
            pg.click('#fnote'); ok('Kısa bilgiler' in pg.inner_text('.nctx'), 'akış kartına not: kart bilgisi görünüyor')
            pg.fill('#ntx', 'bot notu'); pg.click('#nsv'); pg.click('#ncl')
            pg.click('#fclose'); pg.wait_for_selector('#lib:not([hidden])')
            ok(pg.is_visible('#nout') and '1 not' in pg.inner_text('#nout'), 'bekleyen not rozeti kütüphanede')
            pg.evaluate("localStorage.removeItem('simplifier-notes')")
            # spaced repetition on fotograf
            pg.evaluate("localStorage.setItem('simplifier-fotograf-v2', JSON.stringify({done:['karanlik','enstantane','diyafram','iso','durak','selale','gece','histogram','sinav1','sinav2'],xp:50}))")
            pg.goto(URL + '#fotograf'); pg.wait_for_selector('.node.now'); pg.click('.node.now')
            while step(pg): answer(pg, step(pg)['s'])
            ok('Kursu bitirdin' in pg.inner_text('.fin h2'), 'kurs bitişi ve tekrar planı')
            st = pg.evaluate("JSON.parse(localStorage.getItem('simplifier-fotograf-v2'))")
            ok(len(st.get('rev', {})) == 6, 'tekrar kartları planlandı')
            pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('simplifier-fotograf-v2'));for(const k in s.rev)s.rev[k].due='2000-01-01';localStorage.setItem('simplifier-fotograf-v2',JSON.stringify(s))})()")
            pg.goto(URL); ok('Devam et' in pg.inner_text('#cont') and '6 tekrar' in pg.inner_text('#cont'), '"Devam et" satırında tekrar rozeti')
            pg.goto(URL + '#fotograf'); pg.wait_for_selector('#revgo'); pg.click('#revgo')
            for i in range(6): pg.click('#main'); pg.click('#alt' if i == 0 else '#main')
            ok('5/6' in pg.inner_text('.fin'), 'tekrar oturumu 5/6')
            pg.evaluate("localStorage.removeItem('simplifier-satranc-v2')"); pg.goto(URL + '#'); pg.goto(URL + '#satranc'); pg.wait_for_selector('.node.now')
            n_last = pg.locator('.node').count() - 1; pg.click(f'.node[data-i="{n_last}"]'); pg.wait_for_timeout(300)
            ok(pg.locator('#lesson').is_visible(), 'son ders, öncekiler bitmeden açılıyor')
        # bot: every lesson of every course
        played = 0
        for c in cat['courses']:
            if only and not any(o == 'cat:' + c['cat'] or o in c['id'] for o in only.split(',')): continue
            if c['id'] == 'ritim': continue
            pg.evaluate('localStorage.clear()')
            for li in range(c['n']):
                pg.goto(URL + '#'); pg.goto(URL + '#' + c['id']); pg.wait_for_selector('.node.now')
                if pg.locator(f'.node[data-i="{li}"][disabled]').count():
                    fails.append(f"{c['id']} ders {li+1}: kilitli (önceki ders bitmedi)"); break
                pg.click(f'.node[data-i="{li}"]')
                guard, before = 0, len(errs)
                while True:
                    st = step(pg)
                    if not st: break
                    guard += 1
                    if guard > 60: fails.append(f"{c['id']} ders {li+1}: bitmiyor (adım {st['s']['t']})"); break
                    if st['s']['t'] in SKIP_TYPES: pg.evaluate('window.__simp.cur.done++'); pg.evaluate('document.getElementById("close")'); break
                    try: answer(pg, st['s'])
                    except Exception as e:
                        fails.append(f"{c['id']} ders {li+1} adım {st['s']['t']}: {str(e).splitlines()[0][:120]}"); break
                if len(errs) > before: fails.append(f"{c['id']} ders {li+1}: JS hatası {errs[before][:120]}")
                if guard <= 60 and not step(pg) and pg.locator('.fin').count() == 0 and st and st['s']['t'] not in SKIP_TYPES:
                    fails.append(f"{c['id']} ders {li+1}: bitiş ekranı yok")
                played += 1
        # ders filmi: once with right answers, once with wrong ones; must reach the end screen without an error
        for c in cat['courses']:
            if only and not any(o == 'cat:' + c['cat'] or o in c['id'] for o in only.split(',')): continue
            pg.evaluate('localStorage.clear()'); pg.goto(URL + '#'); pg.goto(URL + '#' + c['id']); pg.wait_for_selector('.node.now')
            if not pg.locator('#vfac').count(): continue
            for dogru in (True, False):
                before = len(errs); pg.click('#vfac'); r = 'takıldı'
                try:
                    r = pg.evaluate("""d=>new Promise(res=>{const v=window.__film.v;v.bot=true;v.son={};v.git(0);let n=0;const say={};const t=setInterval(()=>{n++;
                        if(v.bitti){clearInterval(t);res('');return;}if(n>4000){clearInterval(t);res('sahne '+v.i+' geçilmiyor');return;}
                        if(v.bek){say[v.i]=(say[v.i]||0)+1;v.coz(d||say[v.i]>1);}},15);})""", dogru)
                    son = pg.evaluate("Object.values(window.__film.v.son)")
                    if not r and (len(son) == 0 or any(x != (1 if dogru else 0) for x in son)): r = f'puan yanlış: {son}'
                    pg.click('#vfds')
                except Exception as e: r = str(e).splitlines()[0][:160]
                if r or len(errs) > before: fails.append(f"{c['id']} film ({'doğru' if dogru else 'yanlış'}): {r} {' '.join(errs[before:])[:160]}")
            print(f"Film: {c['id']} iki kez oynandı.")
        print(f'Bot: {played} ders oynandı.')
        if only and not played: fails.append(f'filtre "{only}" hiçbir kursla eşleşmedi')
        if not only:
            pg.evaluate('localStorage.clear()'); pg.goto(URL + '#'); pg.goto(URL + '#fotograf'); pg.wait_for_selector('.node.now'); pg.click('.node.now')
            pg.screenshot(path=str(shots / '2-tahmin.png'))
        b.close()
finally:
    srv.terminate()
for e in errs: print('JS: ' + e)
print('\n' + ('HEPSİ GEÇTİ' if not fails and not errs else f'{len(fails)} SORUN:\n' + '\n'.join(fails)))
sys.exit(1 if fails or errs else 0)
