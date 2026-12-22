"""Observer: photographs every step of every course the way a learner sees it.

  python tests/observer.py dist <out dir> [id,id,...] [first-last lesson]

For each course it writes <out>/<id>/home.png and one image per step, <out>/<id>/L03_S02.png,
with up to three phone screens side by side:
  1. the step as it opens,
  2. after a wrong attempt (a wrong option in multiple choice, otherwise "Kontrol et" as is),
  3. after the bot solves it (only for steps that expose s._auto).
<out>/<id>/index.md lists the lessons, the steps and their image files, for the reviewers.
Audio is muted."""
import sys, json, subprocess, time, pathlib, base64
from playwright.sync_api import sync_playwright

dist = pathlib.Path(sys.argv[1]).resolve(); out = pathlib.Path(sys.argv[2]).resolve()
root = pathlib.Path(__file__).resolve().parent.parent
only = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else None
lo, hi = map(int, sys.argv[4].split('-')) if len(sys.argv) > 4 else (0, 999)   # optional lesson range, e.g. 12-18
courses = []
for f in sorted((root / 'courses').glob('*.json')):
    c = json.loads(f.read_text(encoding='utf-8'))
    if c.get('flag') and (not only or c['id'] in only): courses.append(c)

srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8771', '-d', str(dist)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2); U = 'http://localhost:8771/'
GET = '()=>{const c=window.__simp.cur;return c.L.steps[c.q[c.pos]]}'

def bar_state(pg):
    return pg.evaluate('()=>{const b=document.getElementById("bar"),m=document.getElementById("main");return {cls:b?b.className:"",main:m?m.textContent.trim():"",dis:m?m.disabled:true}}')

try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge', args=['--mute-audio'])
        pg = b.new_page(viewport={'width': 390, 'height': 844})
        sheet = b.new_page(viewport={'width': 1230, 'height': 874})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        def save(shots, path):
            imgs = ''.join(f'<img style="width:390px;border-radius:14px" src="data:image/png;base64,{base64.b64encode(x).decode()}">' for x in shots)
            sheet.set_viewport_size({'width': 400 * len(shots) + 10, 'height': 864})
            sheet.set_content(f'<body style="margin:0;background:#1d1514;display:flex;gap:10px;padding:10px">{imgs}</body>')
            sheet.wait_for_timeout(150); sheet.screenshot(path=str(path))
        for c in courses:
            cid = c['id']; d = out / cid; d.mkdir(parents=True, exist_ok=True)
            pg.goto(U + '#' + cid); pg.wait_for_selector('.node'); pg.wait_for_timeout(500)
            pg.screenshot(path=str(d / 'home.png'))
            idx = [f"# {c['title']} ({cid})", '', c.get('sub', ''), '', 'home.png: kurs sayfası', '']
            li = 0
            for u in c['units']:
                idx.append(f"## {u['title']}")
                for l in u['lessons']:
                    idx.append(f"### Ders {li}: {l['title']} [{l.get('tag', '')}]")
                    for si, s in enumerate(l['steps'] if lo <= li <= hi else []):
                        name = f'L{li:02d}_S{si:02d}.png'
                        try:
                            pg.evaluate(f'window.__simp.open({li},{si})'); pg.wait_for_timeout(700)
                            shots = [pg.screenshot()]
                            if s['t'] == 'anlat':
                                pg.wait_for_timeout(1600); shots = [pg.screenshot()]
                                for _ in s['beats'][1:]:
                                    pg.click('#main'); pg.wait_for_timeout(2300); shots.append(pg.screenshot())
                            elif s['t'] not in ('info', 'mission'):
                                has_auto = pg.evaluate(f'()=>!!({GET})()._auto')
                                if s['t'] in ('mcq', 'tf') or pg.query_selector('.opt:not([disabled])'):
                                    right = s['o'][s['a']] if s.get('o') and isinstance(s.get('a'), int) else None
                                    for o in pg.query_selector_all('.opt:not([disabled])'):
                                        if o.inner_text().strip() != right: o.click(); break
                                st = bar_state(pg)
                                if not st['dis'] and st['main'] not in ('Devam', 'Geç', ''):
                                    pg.click('#main'); pg.wait_for_timeout(900)
                                shots.append(pg.screenshot())
                                if has_auto:
                                    pg.evaluate(f'window.__simp.open({li},{si})'); pg.wait_for_timeout(500)
                                    pg.evaluate(f'()=>({GET})()._auto()'); pg.wait_for_timeout(1500)
                                    shots.append(pg.screenshot())
                            save(shots, d / name)
                        except Exception as e:
                            errs.append(f'{cid} {li}:{si} {e}')
                        idx.append(f"- {name} · {s['t']}" + (f" · {s.get('h') or s.get('q', '')}"[:90]))
                    li += 1
            (d / 'index.md').write_text('\n'.join(idx), encoding='utf-8')
            print(cid, li, 'ders', flush=True)
        b.close()
        print('hatalar:', errs[:20])
finally:
    srv.terminate()
