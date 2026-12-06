import sys, json, pathlib
from playwright.sync_api import sync_playwright
page_url = pathlib.Path(sys.argv[1]).resolve().as_uri()
shots = pathlib.Path(sys.argv[2])
errs = []
def ok(cond, msg):
    print(('OK   ' if cond else 'FAIL ') + msg)
    if not cond: errs.append(msg)
with sync_playwright() as p:
    b = p.chromium.launch(channel='msedge')
    pg = b.new_page(viewport={'width': 430, 'height': 900})
    pg.on('pageerror', lambda e: errs.append('JS: ' + str(e)))
    pg.on('console', lambda m: m.type == 'error' and errs.append('console: ' + m.text))
    pg.goto(page_url)
    ok(pg.locator('.cc').count() == 5, 'kütüphanede 5 kurs')
    ok(pg.title() == 'Simplifier', 'sekme başlığı Simplifier')
    pg.screenshot(path=str(shots / '1-kutuphane.png'), full_page=True)

    # estimate: slider must not rest on the answer
    pg.goto(page_url + '#pilav'); pg.wait_for_selector('.node.now')
    pg.click('.node.now'); pg.click('#main')
    val = pg.eval_on_selector('#er', 'e => e.value')
    ok(val != '3', f'pilav tahmin kaydırıcısı cevapta başlamıyor (başlangıç {val})')
    pg.eval_on_selector('#er', 'e => { e.value = "3"; e.dispatchEvent(new Event("input")); }')
    pg.click('#main'); ok(pg.locator('.lbar.good').count() == 1, 'doğru tahmin kabul edildi')
    pg.click('#main'); ok(pg.locator('.fin').count() == 1, 'ders bitiş ekranı')
    pg.keyboard.press('Escape')
    ok(pg.locator('#lesson').is_hidden(), 'Escape dersi kapatıyor')

    # SRS: finish the last pilav lesson -> cards seeded for tomorrow
    pg.evaluate("localStorage.setItem('simplifier-pilav-v2', JSON.stringify({done:['olcu','hazirlik','pisirme'],xp:50,last:'',streak:0}))")
    pg.reload(); pg.wait_for_selector('.node.now')
    pg.click('.node.now')
    pg.click('#main')                               # info
    pg.click('.opt[data-i="3"]'); pg.click('#main'); pg.click('#main')   # mcq (doğru: 3)
    pg.click('#did'); pg.click('#main')             # mission
    ok('Kursu bitirdin' in pg.inner_text('.fin h2'), 'ilk tamamlamada "Kursu bitirdin"')
    ok('Yarın 4 kısa tekrar' in pg.inner_text('.fin'), 'tekrar kartları yarına planlandı')
    pg.screenshot(path=str(shots / '2-kurs-bitti.png'), full_page=True)
    st = pg.evaluate("JSON.parse(localStorage.getItem('simplifier-pilav-v2'))")
    ok(len(st['rev']) == 4 and all(r['b'] == 0 for r in st['rev'].values()), 'rev kayıtları kutu 0')
    pg.click('#main')
    ok('Bugünlük tekrar yok' in pg.inner_text('#units'), 'bugün tekrar yok mesajı')

    # make cards due today, run the review
    pg.evaluate("""(() => { const s = JSON.parse(localStorage.getItem('simplifier-pilav-v2'));
        for (const k in s.rev) s.rev[k].due = '2000-01-01'; localStorage.setItem('simplifier-pilav-v2', JSON.stringify(s)); })()""")
    pg.goto(page_url); ok('4 tekrar hazır' in pg.inner_text('#clist'), 'kütüphanede "4 tekrar hazır" rozeti')
    pg.goto(page_url + '#pilav'); pg.wait_for_selector('#revgo')
    pg.screenshot(path=str(shots / '3-tekrar-hazir.png'), full_page=True)
    pg.click('#revgo')
    for i in range(4):
        pg.click('#main')                                    # cevabı göster
        if i == 0: pg.screenshot(path=str(shots / '4-tekrar-kart.png'))
        pg.click('#alt' if i == 0 else '#main')              # 1 bilmiyordum, 3 bildim
    ok('Tekrar tamamlandı' in pg.inner_text('.fin'), 'tekrar bitiş ekranı')
    ok('3/4' in pg.inner_text('.fin'), 'tekrar skoru 3/4')
    st = pg.evaluate("JSON.parse(localStorage.getItem('simplifier-pilav-v2'))")
    boxes = sorted(r['b'] for r in st['rev'].values())
    ok(boxes == [0, 1, 1, 1], f'Leitner kutuları {boxes}')
    # replaying a finished lesson must not claim the course is finished again
    pg.click('#main'); pg.click('.node[data-i="0"]'); pg.click('#main')
    pg.eval_on_selector('#er', 'e => { e.value = "3"; e.dispatchEvent(new Event("input")); }')
    pg.click('#main'); pg.click('#main')
    ok('Ders tamamlandı' in pg.inner_text('.fin h2'), 'tekrar oynanan ders "Kursu bitirdin" demiyor')

    # every course: open every unlocked/first lesson screen without errors
    for cid in ['ritim', 'almanca', 'arac', 'gitar']:
        pg.goto(page_url + '#' + cid); pg.wait_for_selector('.node.now'); pg.click('.node.now')
        ok(pg.locator('.stage h2').count() == 1, f'{cid}: ilk ders açılıyor')
        pg.keyboard.press('Escape')
    pg.goto(page_url + '#ritim'); pg.wait_for_selector('.node.now')
    pg.screenshot(path=str(shots / '5-ritim.png'), full_page=True)
    b.close()
print('\n' + ('HEPSİ GEÇTİ' if not errs else 'SORUNLAR:\n' + '\n'.join(errs)))
