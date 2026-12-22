# Yeniden anlatım (başlangıç: 2026-12-22)

Kullanıcı Fotoğraf'taki adım adım anlatımı onayladı ve bütün kursların buna göre düzeltilmesini istedi. Ölçüt, bütün notlardan (#1–#11) ve konuşmalardan:

1. **Neden öğreniyorum?** Ders bir merakla ya da gerçek bir durumla açılır. Bilinen, önemsiz, "bilsem ne bilmesem ne" bilgi yok.
2. **Göster ve adını koy.** Her parça, kişi, alet, terim ilk geçtiği yerde çizilir ve adlandırılır (çizimin içindeki yazılar dahil). Bir ayar söz konusuysa nerede olduğu gösterilir.
3. **Adım atlama.** Bir dokunuş = bir fikir = bir iki cümle (`anlat`). Ne, nerede, artınca ne olur, neden, ne zaman işe yarar.
4. **Tutarlı örnek.** Aynı kişi, aynı başlangıç; karşılaştırmalar aynı yerden başlar. Görsel cümleyi gerçekten kanıtlar.
5. **Gerçek görsel.** Tarih, sanat, doğa: kamu malı fotoğraf ya da tablo (`g`), kaynağı `courses/gorsel/kaynak.json` içinde. Emoji kartı kavram anlatamaz.
6. **Ödev yok.** Zor ya da malzeme isteyen iş verilmez.
7. **Yaparak öğren.** Az önce söyleneni soran soru yok; karar gerektiren uygulama var. Soru sorulacaksa durum önce anlatılır, kesin cevabı olur, şıklar inandırıcıdır.
8. **Düzgün Türkçe.** Çeviri kokan, devrik, belirsiz cümle yok.

Araçlar: `src/mods/_sahne.js` (oyuncular ACT, görsel yakınlaştırma, işaretler), `tests/observer.py` (her adımın görüntüsü).

## Durum
| Kurs | Durum |
|---|---|
| fotograf | bitti (22 Ara), kullanıcı 1–6. dersleri gördü |
| almanya-1945, kara-veba, buyuk-buhran, drift | baştan yazıldı (22 Ara), kullanıcı henüz görmedi |
| sanayi-neden | baştan yazıldı (22 Ara), kullanıcı henüz görmedi |
| kahve | baştan yazıldı; not #12 üzerine Ninja Luxe Café Pro ile yeniden kuruldu (22 Ara) |
| parfumler | yeni kurs (22 Ara, kullanıcı isteği) |
| direksiyon | baştan yazıldı (22 Ara): sürücü koltuğundan görünüm, src/mods/surus.js |
| muzik-grubu | baştan yazıldı (22 Ara): tek grup hikâyesi, düzenleme görevi |
| para | baştan yazıldı (22 Ara): Türkiye kuralları internetten doğrulandı (oranlar her yılbaşı gözden geçirilmeli) |
| ilk-yardim | baştan yazıldı (22 Ara): ERC 2025 kılavuzuna göre; genel `dokun` adımı eklendi |
| **ekmek** | bitti |
| **iskambil** (kullanıcı: önemli, ayrı özen) | bitti: 19 ders; pişti, batak, king, maça kızı, pis yedili, konken, solitaire baştan sona oynanıyor (kagit2.js, kagit3.js), koç rastgele dağıtımlarla değerlendiriyor |
| sabun, elektrik | baştan yazıldı (22 Ara) |
| gokyuzu | baştan yazıldı (22 Ara): gerçek gökyüzü (src/mods/sky2.js), tarih ve saate göre hesaplanıyor |
| topraksiz-tarim, yelkenli | baştan yazıldı (22 Ara) |
| araba-dili, hafiza, nefes | baştan yazıldı (22 Ara) |
| satranc, dama-turk, tavla-oyna, sudoku-teknik | baştan yazıldı (22 Ara): tam oyunlar ve hatayı nedeniyle söyleyen koç (chess2, dama2, tavla2, sudoku2) |
| kup | baştan yazıldı (22 Ara): cube2.js, parmakla çevrilen küp, çözücü koç, kendi küpünü girme |
| piyano, ritim, darbuka-ritim | baştan yazıldı (22 Ara): muzik2.js (ortak ses ve zamanlama), piano2.js (düşen notalar, kulaktan çalma) |
| renk | baştan yazıldı (22 Ara): color2.js (değer, yanılsama, ışık ve gölge) |
| yunan-oku | baştan yazıldı (22 Ara): yunan2.js, okunuşlar kurala göre denetleniyor |

**32 kursun hepsi baştan yazıldı.** Sıradaki iş: kullanıcının notlarına göre düzeltme.

Bütün kurslarda yapılan: ödevler kaldırıldı.

## Yeni kurs yazma akışı
1. `docs/karne/<id>.md` ve kursun JSON'u okunur; iyi alıştırmalar `courses/uret/<id>.eski.json` içine alınır.
2. Görseller: Wikimedia kategorilerinden (arama servisi yavaş), curl ile; lisans ve kaynak `kaynak.json` içinde. Görselin ne olduğu gözle doğrulanır (22 Ara'da iki görsel sanılandan başka çıktı).
3. `courses/uret/<id>.py` (kur.py yardımcılarıyla) → `courses/<id>.json`.
4. `tests/observer.py` ile her adım görüntülenir ve tek tek bakılır; yön, ölçü ve sıra hataları burada çıkar.
5. `scripts/ship.ps1 <id> "mesaj"` test eder, yayınlar ve yayının tamamlandığını doğrular.
