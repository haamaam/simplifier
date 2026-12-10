# Checks the built app is installable as a PWA and opens offline. Serves dist/ on localhost.
import subprocess, sys, time, pathlib
from playwright.sync_api import sync_playwright
dist = pathlib.Path(sys.argv[1]).resolve()
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765', '-d', str(dist)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5); fails = []
def ok(c, m): print(('OK   ' if c else 'FAIL ') + m); c or fails.append(m)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge', args=['--mute-audio']); ctx = b.new_context(); pg = ctx.new_page()
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('http://localhost:8765/')
        pg.wait_for_function('navigator.serviceWorker.controller !== null', timeout=15000)
        ok(True, 'service worker kuruldu ve sayfayı kontrol ediyor')
        cdp = ctx.new_cdp_session(pg)
        ie = cdp.send('Page.getInstallabilityErrors')['installabilityErrors']
        ie = [x for x in ie if x['errorId'] != 'in-incognito']  # test browser is always incognito
        ok(not ie, 'yüklenebilir (installability hatası yok)' + ('' if not ie else f': {ie}'))
        ctx.set_offline(True); pg.reload()
        ok(pg.locator('.cc').count() == 5, 'internet yokken açılıyor, 5 kurs görünüyor')
        ctx.set_offline(False)
        ok(not errs, 'JS hatası yok' + ('' if not errs else f': {errs}'))
        b.close()
finally:
    srv.terminate()
print('HEPSİ GEÇTİ' if not fails else 'SORUN VAR')
