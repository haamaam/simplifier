# Renders the app icon (PNG) with Edge via Playwright. Run once; output is committed in src/pwa/.
import pathlib, sys
from playwright.sync_api import sync_playwright
out = pathlib.Path(__file__).resolve().parent.parent / 'src' / 'pwa'
html = """<html><head><link href="https://fonts.googleapis.com/css2?family=Nunito:wght@900&display=block" rel="stylesheet">
<style>html,body{margin:0}.i{width:512px;height:512px;background:#d9322a;display:grid;place-items:center;position:relative;overflow:hidden}
.i::after{content:"";position:absolute;inset:auto -10% -38% -10%;height:60%;background:#a8211b;border-radius:50% 50% 0 0}
.s{position:relative;z-index:1;width:300px;height:300px;border-radius:50%;background:#fff;box-shadow:0 22px 0 #7d1a14;display:grid;place-items:center;
font:900 210px/1 Nunito,sans-serif;color:#d9322a;padding-bottom:14px;box-sizing:border-box}
.d{position:absolute;z-index:2;width:62px;height:62px;border-radius:50%;background:#e7ad3e;right:116px;top:116px;box-shadow:0 8px 0 #b07e18}</style></head>
<body><div class="i"><div class="s">S</div><div class="d"></div></div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch(channel='msedge')
    pg = b.new_page(viewport={'width': 512, 'height': 512})
    pg.set_content(html); pg.wait_for_timeout(1500)
    pg.screenshot(path=str(out / 'icon-512.png'))
    pg.set_viewport_size({'width': 512, 'height': 512})
    b2 = pg.locator('.i')
    pg2 = b.new_page(viewport={'width': 192, 'height': 192}, device_scale_factor=1)
    pg2.set_content(html.replace('<body>', '<body style="zoom:.375">')); pg2.wait_for_timeout(1500)
    pg2.screenshot(path=str(out / 'icon-192.png'))
    b.close()
print('ok')
