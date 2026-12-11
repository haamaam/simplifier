# Takes three phone-sized screenshots of the built app and puts them side by side in one PNG for progress reports.
import sys, subprocess, time, pathlib, base64
from playwright.sync_api import sync_playwright
dist = pathlib.Path(sys.argv[1]).resolve(); out = pathlib.Path(sys.argv[2]).resolve()
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8767', '-d', str(dist)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2); U = 'http://localhost:8767/'
def step(pg): return pg.evaluate('(()=>{const c=window.__simp.cur;return c?c.L.steps[c.q[c.pos]]:null})()')
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge', args=['--mute-audio']); pg = b.new_page(viewport={'width': 390, 'height': 780}, device_scale_factor=2)
        shots = []
        pg.goto(U); pg.wait_for_timeout(600); shots.append(pg.screenshot())
        pg.goto(U + '#' + (sys.argv[3] if len(sys.argv) > 3 else 'yuzde')); pg.wait_for_selector('.node.now'); pg.wait_for_timeout(300); shots.append(pg.screenshot())
        pg.click('.node.now'); s = step(pg)
        for b2 in pg.query_selector_all('.opt'):
            if b2.inner_text().strip() == s['o'][s['a']]: b2.click()
        pg.click('#main'); pg.wait_for_timeout(250); shots.append(pg.screenshot())
        imgs = ''.join(f'<img src="data:image/png;base64,{base64.b64encode(x).decode()}">' for x in shots)
        pg2 = b.new_page(viewport={'width': 1230, 'height': 800})
        pg2.set_content(f'<body style="margin:0;background:#1d1514;display:flex;gap:15px;padding:15px">{imgs.replace("<img", "<img style=\"width:390px;border-radius:18px\"")}</body>')
        pg2.wait_for_timeout(300); pg2.screenshot(path=str(out), full_page=True); b.close()
finally: srv.terminate()
print(out)
