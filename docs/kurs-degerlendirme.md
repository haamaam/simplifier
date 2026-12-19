# Amiral kursların değerlendirmesi

2026-12-15 tarihinde, not #7'den sonra yazıldı. Her kurs aynı ölçütlerle değerlendirilir. Sayılar `courses/*.json` dosyalarından hesaplandı; yorumlar kursların içeriğine bakılarak yazıldı.

## Öğretim şeması v2 (not #8, 2026-12-15)

Not #8 drift kursunda üç şeyi gösterdi: Türkçe çeviri kokuyor, anlatım görselsiz tek bir karta yığılmış, simülasyon ne yapılacağını göstermiyor. Sorun tek kursta değil, şemanın kendisinde: 389 anlatım kartının yalnız %9'u görselli, 150'si 260 karakteri geçiyor. Yeni şema:

1. **Kart = tek fikir + görsel.** En çok 2–3 kısa cümle (~200 karakter). Görsel ya bir çizim ya da dokunulan küçük bir model (ör. sürtünme çemberinde noktayı sürüklemek). Görsel üstte, metin altta.
2. **Kartlar hızlı geçer.** Sola kaydırınca sonraki kart. Uzun bir kart yerine üç kısa kart.
3. **Simülasyondan önce ekran turu.** Ekranın kendisi numaralı etiketlerle gösterilir; yazıyla "sol alttaki ped" diye anlatılmaz.
4. **Simülasyonda canlı koç.** Ekranın altında o anda ne yapman gerektiği yazar ("Arka kaymaya başladı: gazı bırak").
5. **Önce kolay deneme.** İlk görev tek bir kontrolle ve hatası bağışlanan bir hedefle başlar.
6. **Doğal Türkçe.** Konuşur gibi yaz; terim ilk geçtiği yerde açıklanır; çeviri kokan kalıplar yok ("tutuş dairesi" değil "sürtünme çemberi"; "payı bölüşür" değil "gücü paylaşır"). Her kartı sesli oku: kulağa kitap çevirisi gibi geliyorsa yeniden yaz.

Denetim: `node scripts/audit.mjs` her kursun görselli kart oranını ve uzun kart sayısını verir; `node scripts/audit.mjs <kurs>` kart kart döker. Bir kurs ancak bütün anlatım kartları görselli ve kısa olunca v2'ye geçmiş sayılır. validate artık `w` ve `fig` adlarını kaynaktan denetliyor.

**v2'ye geçenler (2026-12-19): bütün 40 amiral kurs.** `node scripts/audit.mjs` toplamı: 574 kart, görselsiz 0, uzun 0, soru zinciri 0, 3 adımdan kısa ders 0, soruyla başlayan ders 0. Her kursun commit mesajı ne değiştiğini kart kart söyler (`git log --oneline -- courses/<id>.json`).

Kart şekilleri (`w`): `vis` (flow, compare, timeline, scale, bars, split, formula, icons, big, steps, hist) ve kursa özel çizimler: `gzfig` (Almanya haritası), `pfig` (piyano tuşları, nota, Dinle), `tvfig` (tavla tahtası), `chess` (satranç tahtası, üstte), `kfig` (küp), `dmfig` (dama tahtası), `drfig` (darbuka ritim satırları, Dinle), `dffig`, `ykfig`, `brewmap`, `moon`, `cam`…

## Notların özeti (#1–#8)

Bütün notlar yeniden okundu (2026-12-19). Her kural hangi nottan geldiği ve nasıl denetlendiğiyle:

| # | Kural | Not | Denetim |
|---|---|---|---|
| 1 | Bariz, önemsiz, “milyoner” bilgisi yok: “bilsem ne, bilmesem ne” dedirten kart çıkar; her kart bir karar ya da beceri kazandırır | #1, #2, #4 | elle; akıştaki kartlar `_doc` ölçütüyle |
| 2 | Bağlam açık: soru “durum ne, olay ne” sorusunu kendisi cevaplar; kesin cevabı olmayan soru yok | #3, #6, #7 | elle |
| 3 | Önce öğret, sonra sor. Soru sorup cevabı kalın yazan kart yok; atlanan adım yok; kartın söylediğini aynen soran soru yok, soru uygulatır (başka sayılar, yeni durum) | #6, #7 | soru işaretli kart taraması + elle |
| 4 | Her kartta görsel, görsel üstte; çok bilgi tek karta yığılmaz, kaydırılan kısa kartlara bölünür | #5, #7, #8 | audit: görselsiz, uzun |
| 5 | Terim ilk geçtiği yerde açıklanır (French press, SPF, oran) | #4, #5 | elle |
| 6 | Soru zinciri değil alıştırma: “soru cevaplayarak vakit kaybetmek yerine öğrenirken yapılan alıştırma” | #7 | audit: zincir |
| 7 | Simülasyon gerçeğe aktarılır ve özgüven verir: ekranda hayal etmesi zor ama gerçekte kolay olanı sorma; ekran turu, canlı koç, gerçekçi rakamlar, gerçek hayat görevi | #3, #8 | elle |
| 8 | Ders hemen bitmez: en az 4 adım; ders soruyla başlamaz | #3 | audit: kısa ders, soruyla başlayan |
| 9 | Doğal Türkçe; bilgi doğru olmalı (yanlış ya da şüpheli bilgi düzeltilir ya da çıkar) | #3, #8 | sesli okuma + elle |

## Ölçütler

Her ölçüt 1 (zayıf), 2 (yeterli) ya da 3 (iyi) puan alır.

| Ölçüt | Soru | 3 puan için |
|---|---|---|
| **Sıra** | Önce öğretiyor mu? | Hiçbir soru, öğretilmemiş bir şeyi sormuyor. Her soru bağlamını kendisi veriyor. |
| **Yaparak** | Öğrenme bir alıştırmanın içinde mi oluyor? | Derslerin çoğunda bilgi bir araçta, bir hedefle ve sonucunu görerek kullanılıyor. Soru zinciri yok. |
| **Aktarım** | Gerçek hayata geçiyor mu? | Alıştırmalar gerçek ortamdaki kararla aynı biçimde. Rakamlar gerçekçi, modelin sınırları söyleniyor. |
| **Geri bildirim** | Yanlışın nedeni görülüyor mu? | Yanlışın sonucu araçta görülüyor (raf boşalıyor, tekne devriliyor). "Yanlış" demekle yetinilmiyor. |
| **Değer** | Google'ın ilk sonucunun veremeyeceği bir şey mi? | Karar ve beceri öğretiyor. Ezber ya da bariz bilgi yok. |

Soru tipleri (mcq, doğru-yanlış, eşleştirme, sıralama, tahmin) kötü değildir. Kötü olan, alıştırma yerine **art arda gelen** sorulardır. Bir alıştırmanın içinde kararı ölçen bir soru iyidir.

## Durum (2026-12-15, v2 öncesi)

Aşağıdaki tablo v2 dönüşümünden önceki hâli gösterir; zincir sütunu artık her kursta 0.

Sütunlar: ders sayısı, adım sayısı, adımların yüzde kaçının anlatım, soru ve alıştırma olduğu, art arda iki ve daha fazla sorunun geldiği yer sayısı (zincir).

| Kurs | Ders | Adım | Anlatım % | Soru % | Alıştırma % | Zincir | Sıra | Yaparak | Aktarım | Geri bildirim | Değer | Toplam |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mayala | 5 | 21 | 14 | 48 | 38 | 4 | 2 | 1 | 3 | 3 | 3 | 12 |
| kahve | 7 | 29 | 28 | 45 | 28 | 4 | 2 | 2 | 3 | 3 | 3 | 13 |
| para | 12 | 47 | 30 | 45 | 26 | 8 | 2 | 1 | 3 | 2 | 3 | 11 |
| pazarlik-masa | 8 | 30 | 27 | 43 | 30 | 2 | 2 | 2 | 3 | 3 | 3 | 13 |
| sans | 8 | 33 | 18 | 42 | 39 | 5 | 2 | 2 | 2 | 3 | 3 | 12 |
| dolandiricilik | 10 | 40 | 13 | 38 | 50 | 5 | 2 | 2 | 3 | 2 | 3 | 12 |
| araba-dili | 9 | 43 | 33 | 37 | 30 | 7 | 2 | 2 | 2 | 3 | 2 | 11 |
| almanya-1945 | 7 | 31 | 42 | 35 | 23 | 5 | 3 | 2 | 2 | 3 | 2 | 12 |
| elektrik | 5 | 23 | 22 | 35 | 43 | 3 | 2 | 2 | 2 | 3 | 3 | 12 |
| sudoku-teknik | 6 | 26 | 19 | 35 | 46 | 3 | 2 | 2 | 3 | 2 | 2 | 11 |
| muzik-grubu | 6 | 29 | 41 | 34 | 24 | 2 | 3 | 2 | 3 | 3 | 3 | 14 |
| gokyuzu | 7 | 36 | 19 | 33 | 47 | 4 | 2 | 2 | 2 | 3 | 2 | 11 |
| nefes | 9 | 36 | 33 | 33 | 33 | 3 | 2 | 2 | 3 | 2 | 2 | 11 |
| drift | 6 | 25 | 36 | 32 | 32 | 3 | 2 | 3 | 2 | 3 | 2 | 12 |
| ilk-yardim | 8 | 34 | 24 | 32 | 44 | 4 | 2 | 2 | 3 | 2 | 3 | 12 |
| ekmek | 8 | 35 | 23 | 31 | 46 | 3 | 2 | 2 | 3 | 3 | 3 | 13 |
| topraksiz-tarim | 7 | 29 | 34 | 31 | 34 | 3 | 2 | 3 | 3 | 3 | 3 | 14 |
| direksiyon | 10 | 40 | 20 | 30 | 50 | 2 | 2 | 2 | 2 | 3 | 3 | 12 |
| program | 7 | 27 | 15 | 30 | 56 | 1 | 2 | 3 | 2 | 3 | 2 | 12 |
| hafiza | 11 | 46 | 35 | 26 | 39 | 2 | 2 | 3 | 3 | 2 | 3 | 13 |
| sabun | 8 | 39 | 28 | 26 | 46 | 4 | 2 | 3 | 3 | 3 | 3 | 14 |
| tablo | 10 | 42 | 26 | 26 | 48 | 1 | 2 | 3 | 3 | 3 | 3 | 14 |
| fotograf | 11 | 46 | 24 | 24 | 52 | 3 | 2 | 3 | 3 | 3 | 3 | 14 |
| renk | 7 | 34 | 12 | 21 | 68 | 0 | 2 | 3 | 2 | 3 | 2 | 12 |
| ritim | 7 | 38 | 34 | 21 | 45 | 2 | 3 | 3 | 2 | 3 | 2 | 13 |
| kup | 10 | 45 | 22 | 16 | 62 | 1 | 3 | 3 | 3 | 3 | 2 | 14 |
| foto-duzenle | 7 | 27 | 22 | 15 | 63 | 1 | 2 | 3 | 3 | 3 | 3 | 14 |
| dama-turk | 6 | 23 | 26 | 13 | 61 | 0 | 3 | 3 | 3 | 3 | 2 | 14 |
| piyano | 13 | 48 | 25 | 13 | 63 | 2 | 2 | 3 | 2 | 3 | 3 | 13 |
| tavla-oyna | 9 | 42 | 24 | 12 | 64 | 1 | 2 | 3 | 3 | 3 | 3 | 14 |
| yelkenli | 10 | 42 | 33 | 12 | 55 | 1 | 3 | 3 | 2 | 3 | 3 | 14 |
| yunan-oku | 8 | 39 | 15 | 10 | 74 | 3 | 3 | 3 | 3 | 3 | 2 | 14 |
| sql-sorgu | 7 | 33 | 21 | 9 | 70 | 0 | 3 | 3 | 3 | 3 | 3 | 15 |
| hangul-oku | 9 | 63 | 25 | 8 | 67 | 0 | 3 | 3 | 3 | 3 | 2 | 14 |
| hesap | 12 | 39 | 26 | 8 | 67 | 0 | 2 | 3 | 3 | 3 | 3 | 14 |
| satranc | 11 | 50 | 22 | 6 | 72 | 0 | 3 | 3 | 3 | 3 | 3 | 15 |
| darbuka-ritim | 7 | 29 | 21 | 3 | 76 | 0 | 3 | 3 | 2 | 3 | 2 | 13 |
| kana-oku | 6 | 47 | 23 | 2 | 74 | 0 | 3 | 3 | 3 | 3 | 2 | 14 |
| kiril-oku | 8 | 46 | 17 | 2 | 80 | 0 | 3 | 3 | 3 | 3 | 2 | 14 |

Puanlarla ilgili notlar:
- Tahmin soruları (2026-12-15'te karta çevrildi) çıktıktan sonra "Sıra" çoğu kursta 2'dir. Kalan sorunlar: anlatımın hemen ardından aynı bilgiyi geri soran sorular.
- "Görev" kartları (mission) gerçek hayatta yapılacak işi söyler ama uygulamada bir alıştırma değildir. Yaparak puanına katkısı yoktur.
- Para, mayala ve kahvenin simülatörleri güçlü, ama derslerin çoğu bu simülatörü kullanmayan soru zincirleriyle ilerliyor. En kolay kazanç burada.

## Çevirme sırası

En düşük "Yaparak" puanından başlayarak. Her kursta yapılacak iş: soru zincirlerini, kursun kendi aracında hedefi olan bir göreve ya da yeni, küçük bir alıştırmaya çevirmek.

1. **para** ✓ (2026-12-15): ekstreyi kategorilere ayırma, yıllık kesinti planı (keyif sınırıyla), 500 olası on yılla çeşitlendirme (10 ve 3 yıllık hedef). Soru zincirleri çıktı.
2. **mayala** ✓: termometresiz yoğurt (kaydırıcılar elin hissini gösteriyor), mutfakta 8 durumluk ye / temizle / at ayıklaması; 6 soru kaldırıldı ya da anlatıma katıldı.
3. **kahve** ✓: kör demleme (grafik yok, sadece tat; ne değişeceğine sen karar veriyorsun), kör French press, termometresiz süt köpürtme (latte ve cappuccino; hava alma zamanı, el hissiyle durma). Kavruma sorusu anlatıma katıldı.
4. **sans** ✓: 36 kareli zar tablosunda sonuçları işaretleyerek sayma (toplam 7, en az bir 6, tavlada 6 ve 7 hane uzaktan vurma), "tersinden say" ve de Méré hesabı; test sorusu 1000 kişilik kutulara dağıtılarak çözülüyor (iki taban oranı); doğum günü çift sayısını hesaplayarak başlıyor. Kalan tahmin (pexp) adımları artık öğretilen bir yöntemin uygulaması ya da sezgi ölçümü (seri, kumarbaz, monty).
5. **dolandiricilik** ✓: üç canlı konuşma akışı ("bankadan arıyoruz" + onay kodu SMS’i, "anne bu yeni numaram", "emniyetten arıyoruz"); her turda cevap seç, yanlışta sonrasını gör ve geri al, ancak kapatıp resmî kanaldan doğrulayınca biter.
6. **araba-dili** ✓: ilan seçme (kısaltmalara dokununca anlamı açılıyor; ton başına beygirle en atik araba, karlı ilçede bütçe ve kış lastiğiyle aile arabası).
7. **pazarlik-masa**, **elektrik**, **gokyuzu**, **sudoku-teknik**, **ilk-yardim**, **nefes**: zincirleri tek tek ele al.

Yeni kurslar bu işle dönüşümlü yapılır. Sıradaki yeni kurslar ağırlıkla tarih olacak (kullanıcı isteği, 2026-12-15).
