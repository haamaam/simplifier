# Simplifier

Herhangi bir konuyu sıfırdan, adım adım öğreten tek sayfalık kurs uygulaması.
Kurslar yalnızca veri: `courses/*.json`. Motor: `src/app.js`. Görünüm: `src/styles.css`.

## Komutlar

| Komut | Ne yapar |
|---|---|
| `npm run build` | Kursları doğrular, JS sözdizimini kontrol eder, `dist/index.html` üretir (tek dosya, çift tıklayıp açılır) |
| `npm run validate` | Yalnızca kurs verisini doğrular (cevap indeksleri, davul desenleri, akor/parmak dizileri…) |
| `npm run test:timing` | Eski ve yeni ritim puanlayıcısını gecikme senaryolarında karşılaştırır |
| `npm run test:e2e` | Edge'de uçtan uca test (Python Playwright gerekir), ekran görüntüleri `tests/shots/` |

## Yeni kurs eklemek

1. `courses/<id>.json` oluştur (`id` dosya adıyla aynı olmalı); örnek için `pilav.json`a bak.
2. `courses/index.json` listesine `<id>` ekle.
3. `npm run build`. Doğrulayıcı hatalı veriyi hangi derste ve adımda olduğunu yazarak durdurur.

Adım tipleri: info, mcq, listen, order, match, cards, estimate, compare, accent, sound, watch, build, tap, play, mission
(+ motorun kendi ürettiği `recall`: aralıklı tekrar kartı).

## Aralıklı tekrar

Kurs bitince `review` kartları ertesi güne planlanır (Leitner: kutu 0–4, aralık 1/2/4/8/16 gün).
"Bildim" kartı bir kutu ileri, "Bilmiyordum" kutu 0'a (yarın) gönderir. İlerleme tarayıcıda, `localStorage`'da.

## Telefona uygulama olarak yükleme (Android)

Site: https://haamaam.github.io/simplifier/ — Chrome'da aç → ⋮ menü → **Uygulamayı yükle** (ya da "Ana ekrana ekle").
`main` dalına her gönderimde GitHub Actions siteyi derleyip yayınlar; yüklü uygulama bir sonraki açılışta yeni sürümü alır.
İnternet yokken son açılan sürüm çalışır. `npm run test:pwa` yüklenebilirliği ve çevrimdışı açılmayı test eder.
