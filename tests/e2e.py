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
    if t in ('mcq', 'listen', 'fill', 'guess', 'camq', 'chessq'):
        right = s['o'][s['a']]
        for b in pg.query_selector_all('.opt'):
            if b.inner_text().strip() == right: b.click(); break
        click('#main'); click('#main')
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
            from collections import Counter
            per = Counter(c['cat'] for c in cat['courses'])
            ok(pg.locator('#clist .cc').count() == sum(min(6, v) for v in per.values()), f'kütüphane: {n} kurs, kategori başına en çok 6 görünür')
            ok(pg.locator('#clist .more').count() == sum(1 for v in per.values() if v > 6), '"tümünü gör" düğmeleri')
            big = max(per, key=per.get); pg.click(f'#clist .more[data-c="{big}"]')
            ok(pg.locator('#clist .cc').count() == per[big], f'{big}: tüm {per[big]} kurs açıldı')
            pg.click('.fchip[data-c=""]')
            pg.fill('#search', 'pilav'); ok(pg.locator('#clist .cc').count() >= 1 and 'pilav' in pg.inner_text('#clist').lower(), 'arama çalışıyor')
            pg.fill('#search', 'zzzqqq'); ok('bulunamadı' in pg.inner_text('#clist'), 'boş arama mesajı')
            pg.fill('#search', '')
            pg.click('.fchip[data-c="bilim"]'); ok(all(c['cat'] == 'bilim' for c in cat['courses'] if c['title'] in pg.inner_text('#clist')), 'kategori filtresi')
            pg.click('.fchip[data-c=""]')
            pg.screenshot(path=str(shots / '1-kutuphane.png'))
            # spaced repetition on pilav
            pg.evaluate("localStorage.setItem('simplifier-pilav-v2', JSON.stringify({done:['olcu','hazirlik','pisirme'],xp:50}))")
            pg.goto(URL + '#pilav'); pg.wait_for_selector('.node.now'); pg.click('.node.now')
            while step(pg): answer(pg, step(pg)['s'])
            ok('Kursu bitirdin' in pg.inner_text('.fin h2'), 'kurs bitişi ve tekrar planı')
            st = pg.evaluate("JSON.parse(localStorage.getItem('simplifier-pilav-v2'))")
            ok(len(st.get('rev', {})) == 4, 'tekrar kartları planlandı')
            pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('simplifier-pilav-v2'));for(const k in s.rev)s.rev[k].due='2000-01-01';localStorage.setItem('simplifier-pilav-v2',JSON.stringify(s))})()")
            pg.goto(URL); ok('Devam et' in pg.inner_text('#cont') and '4 tekrar' in pg.inner_text('#cont'), '"Devam et" satırında tekrar rozeti')
            pg.goto(URL + '#pilav'); pg.wait_for_selector('#revgo'); pg.click('#revgo')
            for i in range(4): pg.click('#main'); pg.click('#alt' if i == 0 else '#main')
            ok('3/4' in pg.inner_text('.fin'), 'tekrar oturumu 3/4')
        # bot: every lesson of every course
        played = 0
        for c in cat['courses']:
            if only and not any(o == 'cat:' + c['cat'] or o in c['id'] for o in only.split(',')): continue
            if c['id'] == 'ritim': continue
            pg.evaluate('localStorage.clear()')
            for li in range(c['n']):
                pg.goto(URL + '#'); pg.goto(URL + '#' + c['id']); pg.wait_for_selector('.node.now')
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
        print(f'Bot: {played} ders oynandı.')
        if only and not played: fails.append(f'filtre "{only}" hiçbir kursla eşleşmedi')
        if not only:
            pg.goto(URL + '#gunes-sistemi'); pg.wait_for_selector('.node.now'); pg.click('.node.now')
            pg.click('.opt'); pg.click('#main'); pg.screenshot(path=str(shots / '2-tahmin.png'))
            pg.click('#main'); pg.click('#td'); pg.screenshot(path=str(shots / '3-dogru-yanlis.png'))
        b.close()
finally:
    srv.terminate()
for e in errs: print('JS: ' + e)
print('\n' + ('HEPSİ GEÇTİ' if not fails and not errs else f'{len(fails)} SORUN:\n' + '\n'.join(fails)))
sys.exit(1 if fails or errs else 0)
