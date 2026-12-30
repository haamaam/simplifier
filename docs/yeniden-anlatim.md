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
| topraksiz-tarim | 23 Ara: kullanıcı isteğiyle üç yollu uzun kurs (23 ders): temel, ev ve balkon, küçük arazi, profesyonel; src/mods/sera.js, kaynaklar WUR, Cornell, UF, Bakanlık fizibilite raporu |
| yelkenli | baştan yazıldı (22 Ara) |
| araba-dili, hafiza, nefes | baştan yazıldı (22 Ara) |
| satranc, dama-turk, tavla-oyna, sudoku-teknik | baştan yazıldı (22 Ara): tam oyunlar ve hatayı nedeniyle söyleyen koç (chess2, dama2, tavla2, sudoku2) |
| kup | baştan yazıldı (22 Ara): cube2.js, parmakla çevrilen küp, çözücü koç, kendi küpünü girme |
| piyano, ritim, darbuka-ritim | baştan yazıldı (22 Ara): muzik2.js (ortak ses ve zamanlama), piano2.js (düşen notalar, kulaktan çalma) |
| renk | baştan yazıldı (22 Ara): color2.js (değer, yanılsama, ışık ve gölge) |
| yunan-oku | baştan yazıldı (22 Ara): yunan2.js, okunuşlar kurala göre denetleniyor |

**32 kursun hepsi baştan yazıldı.** Sıradaki iş: kullanıcının notlarına göre düzeltme.

Bütün kurslarda yapılan: ödevler kaldırıldı.

### Yeni kurslar (kullanıcı seçimi, 22 Ara 2026)
Sıra: Çernobil gecesi (bitti, 22 Ara: `cernobil-gecesi`, src/mods/reaktor.js) · Arabanı tanı, bakımını yap (bitti, 22 Ara: `araba-bakimi`, src/mods/bakim.js; ortak adımlar `tani` ve `isle` _sahne.js’de) · İstanbul 1453 (bitti, 23 Ara: `istanbul-1453`, src/mods/kusatma.js) · Film nasıl çekilir (bitti, 23 Ara: `film-cek`, src/mods/film.js) · Soğuk Savaş (bitti, 23 Ara: `soguk-savas-tarihi`, src/mods/soguk.js) · Evde tamirat (bitti: `ev-tamiri`, tamir.js) · Roma'da bir hayat (bitti: `roma-hayat`, roma.js) · Elektronik müzik ve DJ'lik (bitti: `elektronik-dj`, dj.js) · Mimariyi oku (bitti: `mimari-oku`, mimari.js). Dokuz kursun hepsi 23 Aralık'ta tamam.

### İkinci seçim (24 Ara 2026)
Kurtuluş Savaşı ve Cumhuriyet (bitti: `kurtulus-cumhuriyet`, 18 ders, src/mods/kurtulus.js; Anadolu haritası `kzharita` başka tarih kurslarında da kullanılabilir) · Ahşap işleri (bitti: `ahsap-isleri`, 8 ders, src/mods/ahsap.js).

### 26 Aralık 2026
İstanbul kültürü (`istanbul-kulturu`, 22 ders, src/mods/istanbul.js, courses/uret/istanbul_yerler.py): gerçek harita (OpenStreetMap, ODbL; `veri/istanbul-harita.json`), gezme, iğne batırma, vapur ve metro turu, yol kurma, semt süzme, gün planlama.

Navigasyonsuz İstanbul (`navigasyonsuz-istanbul`, 15 ders, src/mods/tabela.js, courses/uret/istanbul_tabela.py): 58 kavşaklık yönlü ağ, tabela metinleri OpenStreetMap `destination` etiketlerinden, renk ve mesafe kuralları KGM'nin erişme kontrollü yol standardından. `tbsur` (sürüş, ara yoldan dönüş), `tbsokak` (kapı numarası). `TBSUR=1 node scripts/validate.mjs` her görevin en kısa yolunu yazar.

### Üçüncü seçim (27 Ara 2026)
Yeni, hepsi ayrıntılı: Türkiye'yi tanı → Osmanlı'nın son yüzyılı → Balık tutmak → Birinci Dünya Savaşı ve Çanakkale → Gitar → Dünya haritası → İkinci Dünya Savaşı → Arıcılık.
Derinleşenler: Satranç (7 → 19 ders, courses/uret/satranc_ek.py; bulmacalar tests/chess_check.py ve uygulamanın kendi motoruyla denendi).
Bitti: Türkiye'yi tanı (`turkiyeyi-tani`, 22 ders, src/mods/cografya.js, courses/uret/turkiye_yerler.py; harita verisi `cografya_veri.py` ile Natural Earth + OpenStreetMap + SRTM'den üretilir, aynı motor başka ülke ve dünya haritalarını da taşır: `C.harita.pro`).
Aralarda kısa kalan kurslar derinleşir: Satranç, Soğuk Savaş, Para, Roma, Elektrik, Gökyüzü, Direksiyon, Büyük Buhran, Kara Veba, İstanbul 1453, Film, Mimari, Yelkenli, Tavla, Darbuka, Piyano, DJ, Parfüm, Ev tamiri, Araba bakımı ve ötekiler. Derinleştirmek yeni bilgi ve alıştırma demektir, cümle uzatmak değil.
Olduğu gibi kalanlar: Sudoku, Dama, Rubik küp, Nefes, Ritim, Yunan alfabesi, Fotoğraf.

## Anlatım biçimi (kullanıcı, 26 Aralık: “hep 1-2-3 sayfa yan yana, tek düze”)
Biçim konudan çıkar; art arda iki ders aynı biçimde başlamaz.
- Neden–sonuç zinciri, kısa: sayfa sayfa `anlat` (en çok 6 sayfa).
- Dönemler, yıllar: `anlat` + `bicim:'zaman'` (her öğede `t` yıl).
- Birbirinden bağımsız örnekler, türler, karıştırılanlar: `bicim:'kartlar'` (`t` ad, `i` küçük satır; `g` ve `a` birlikte olabilir).
- Yer, hava, gezi yazısı: `bicim:'oku'` (tek uzun sayfa, `t` ara başlık).
- Görgü, konuşma, pazarlık: `sohbet`.
- Yapılış, parça tanıtma, sıralı kural: `bicim:'adim'` (resim üstte kalır, adımlar altta birikir; `t` adım adı). Sırası önemliyse kart değil bu seçilir.
- “Neden, nasıl, ne zaman” soran içerik: `bicim:'soru'` (`t` okurun soracağı soru; istenen sırayla açılır, cevap kendi başına anlaşılmalı).
- `kartlar`, `zaman`, `adim`, `soru` sayfalarında ses düğmesi (`ses`) çalışır.
- Var olan sayfanın biçimi `courses/uret/bicim.json` içinde değiştirilir (anahtar `ders|başlık`); 26 Aralık’ta 42 kursta 248 sayfa. Fotoğraf kursu kullanıcının onayladığı hâliyle duruyor.
- Yeni CSS sınıfı açmadan önce adın `src/styles.css` içinde olmadığına bakılır (`srl` ve `srg` doluydu, sayfa bozuldu).
- Yer ve yön: `isgez`, `iskoy`, `isyol` (kursta `harita` ve `yerler` gerekir).
- İşlem, alet: yaptırılır (`isle`, kendi modülü).

## Harita ve derinleştirme (27 Aralık 2026)
- **Soğuk Savaş** 7 → 20 ders; **Osmanlı'nın son yüzyılı** yeni, 19 ders. İkisi de siyasi harita kullanır.
- Hazır harita verileri `courses/uret/veri/`: `turkiye` (iller), `dunya` (bugünkü ülkeler), `dunya2` (iki Almanya, iki Vietnam), `eski` (eski sınırlar için parçalar; `eski_veri.py`). Araçlar `osmanli_ortak.py` içinde: `harita(bolge)`, `yerkur`, `M`, `ZZ`, `gez`, `ilk`.
- Bir yılın devletleri `bolge` ile (parça listesi), tek sayfalık renk `boya='KOD:#renk …'` ile, ok ve cephe `oklar`, `cizgi` ile, renk açıklaması `lej` ya da `lejek` ile yazılır.
- `ghcephe`: zaman kaydırıcılı cephe haritası. `$TEMP/geo/cep.py` bütün karelerini tek resimde gösterir; cephe her zaman böyle gözle denetlenir.
- Uzun dosya (kurs metni) Windows kabuğundan geçmez, Write aracıyla yazılır.

## Yeni kurs yazma akışı
1. `docs/karne/<id>.md` ve kursun JSON'u okunur; iyi alıştırmalar `courses/uret/<id>.eski.json` içine alınır.
2. Görseller: Wikimedia kategorilerinden (arama servisi yavaş), curl ile; lisans ve kaynak `kaynak.json` içinde. Görselin ne olduğu gözle doğrulanır (22 Ara'da iki görsel sanılandan başka çıktı).
3. `courses/uret/<id>.py` (kur.py yardımcılarıyla) → `courses/<id>.json`.
4. `tests/observer.py` ile her adım görüntülenir ve tek tek bakılır; yön, ölçü ve sıra hataları burada çıkar.
5. `python tests/gorunurluk.py <dist kopyası> out.json <id> light` ve aynısı `dark` ile: görünmeyen, taşan, üst üste binen yazıları bulur. Sonra aşağıdaki kontrol listesi tek tek geçilir.
6. `scripts/ship.ps1 <id> "mesaj"` test eder, yayınlar ve yayının tamamlandığını doğrular.

## Kontrol listesi: daha önce yapılmış hatalar
22 Aralık'ta 32 kursun hepsi baştan denetlendi. Aşağıdakilerin her biri gerçekten bulunmuş bir hatadır; yeni kursta yayından önce bakılır.

**Görünmeyen yazı**
- Gece teması ayrıca açılıp bakılır. Açık renkli kutunun yazı rengi de elle koyu verilmeli; yoksa gece beyaz üstüne beyaz kalır (karaborsa, Kara Veba, marul tankı, sudoku). Ortak liste `src/styles.css` sonunda.
- Renkli ya da beyaz yazı, arkasındaki gerçek renge göre seçilir: sarının ve açık mavinin üstüne koyu, gri yolun üstüne parlak sarı.
- Tuvale çizilen yazı telefonda 9 pikselden küçük olmaz. `aT` bunu kendisi büyütür, ama büyüyen yazının sığdığına gözle bakılır.

**Yerleşim**
- Etiket resmin dışına taşmaz, başka etiketin üstüne binmez.
- Fotoğrafın yanındaki cümle fotoğrafta **görülenle** çelişmez; yerleştirdikten sonra bir kez daha bakılır. (Çömelen işçiye “eğilmeden çalışıyor” yazılmıştı.)
- **Harita sayfası** (not #15): cümlede adı geçen her yer haritada işaretli; “buradasın” denen nokta işaretli; çevresinde tanınan komşu adlar ve yol adları görünür. “Eski şehir”, “surların içi” gibi bir ad ilk geçtiğinde **nerede olduğu** söylenir ve alan boyanır.
- Bir yerin fotoğrafı **o yerin** fotoğrafıdır; tabela fotoğrafı varsa cümledeki yazı tabelada okunur. Komşu yolun tabelası konmaz.
- Geçmişi anlatan haritada bugünün yolları görünmez (`eski=1`).
- Araç kullandıran sayfada nerede olduğunu gösteren küçük harita ve isteyince açılan ipucu bulunur.
- `tani`, `ttsera` gibi sahne sahne ilerleyen adımlarda önceki sahnenin çizimi silinir (`yeni:1`).
- Etiket kendi nesnesine, başka bir nesneden daha yakın durur. (Jüpiter yazısı Mars'ın yanına düşmüştü.)
- Simge ile adı satır sonunda birbirinden kopmaz (`white-space:nowrap`).

**Mantık ve bilgi**
- "Şunu oynasaydın" ya da "bu da olur" denen her hamle motorla denenir. (Satrançta mat denen hamle mat değildi.)
- Sayı, yaş aralığı ve oran; kartta, soruda ve açıklamada aynıdır. Aralıklar çakışmaz, arada boşluk kalmaz (9–12 ve 13–17).
- Eşik veren cümlede her durum açıktır: hangisi kolay, hangisi dikkat ister (park boşluğu 1,5 ve 2 araba boyu).
- Hangi yüz, hangi parça, hangi yön olduğu tek anlama gelir. Tarif gerçek nesneyle ya da modelle baştan sona denenir (küpte beyaz kenar).
- Kişi, yıl ve sayı kaynaktan doğrulanır; kesin değilse "dolaylarında" denir.
- Sorunun tek doğru cevabı vardır ve doğru şık en uzun şık değildir.

**Önce öğret, sonra sor (not #13, 24 Aralık)**
- Birim ilk geçtiği yerde açıklanır: adı, neyi ölçtüğü, büyük sayının ne demek olduğu (mS/cm, ppm, mol, kPa, mmol, knot, ohm). Kısaltma da öyle.
- “Şu özelliktekini al” denirse o özelliğin ne işe yaradığı da söylenir (sıcaklık telafisi, ayar).
- Her soruda sorulur: cevap için gereken bilgi bu sayfadan **önce** verildi mi? Hastalık, böcek, tür, arıza adı soruluyorsa hepsi önce tanıtılır. Bir iddia sorgulanıyorsa kanıt sorunun içindedir.
- Aynı cümleyi geri sorma: bilgi genel verilir, soru bir duruma uygular.
- Alıştırmada her düğmenin bir işi olur, istenen her hedef oyuncunun hamlesini ister. Bir hedef kendiliğinden tutuyorsa model bozuktur. `python tests/bos.py` hiçbir şey yapmadan geçilen adımları listeler; hedeflerin tek tek gerektiği elle denenir.
- Yeni kurs yayından önce üretici dosyası baştan sona okunur; her soru ve alıştırma için “bunu nereden bilecek?” diye sorulur. Son dört kursta ses, ton, dübel, güneş açısı ve deprem alıştırmaları anlatımdan önce geliyordu (24 Aralık).
- Kavram, onu kullanan alıştırmadan önceki derste değilse taşınır (nem açığı iki ders sonra anlatılıyordu).

**Anlatım kopmaz (not #14, 24 Aralık)**
- Her olay bir öncekinin sonucu olarak anlatılır: kim, nerede, neden, sonra ne oldu. “Kabul etti”, “işgal edildi” gibi sonuç cümlesinden önce nasıl olduğu gelir. Taraf değiştiren biri varsa (saray, Meclis) neden değiştiği söylenir.
- Bir kurum tek kişi gibi anılmaz: “Osmanlı” değil, saray / hükümet / Meclis. Terim ilk geçtiği yerde karşılığıyla verilir.
- Rol yapılan karar sahnesinde kim olduğun her durumda üstte yazar: `kk('Kâzım Karabekir', …)`. Kim, nerede, elinde ne var, ne kaybedersin; bunlar yoksa sahne yazılmaz. Gerçekten ikilem olmayan yere karar konmaz.
- Basit, cevabı belli soru konmaz. Ders sorusuz bitebilir; anlatım yetiyorsa yeter.
- Haritada her rengin karşılığı göstergede yazar, **boyanmayan yerin kime ait olduğu da** (`kalan='…'`).
- İçi boş cümle yok (“işlerin çoğunu kadınlar ve yaşlılar yapıyordu” gibi hiçbir yere bağlanmayan).
- Önceki sayfayla çelişki aranır (ordusu olan bir harekete “silahsız” denmişti).
- `python hiz.py` benzeri hareketsiz tarama ile bütün sayfalar sırayla okunur; hikâye yalnız bu sayfalardan anlaşılıyor mu diye bakılır.

**Taraf tutma, konudan taşma (kullanıcı, 24 Aralık)**
- Hassas ya da tartışmalı bir konu kursun olay zincirine gerekmiyorsa hiç açılmaz. Gerekiyorsa yalnız olayı anlamaya yetecek kadar, bir iki yalın cümleyle geçer.
- Yorum olgu gibi yazılmaz. “X böyledir” yerine kimin ne dediği yazılır; tarafların görüşü yan yana verilir. Kurs hüküm vermez, okuru bir görüşe götüren soru sormaz.
- Duygu yükleyen sözler (felaket, kahraman, susturuldu, yok oldu) anlatıcının ağzına konmaz.
- Kesin olan ile tahmin ayrılır: sayı tartışmalıysa öyle denir.

**Kod**
- `tani` her turda sahneyi siler: ikinci turun `a` alanında her öğe `k` ile baştan yazılır, yoksa sahne boş kalır (doğrulayıcı bakıyor).
- Oyuncuya `x`, `y`, `k`, `s`, `r`, `o` adlı özel alan verilmez; konum ya da türle çakışır, çizim kaybolur (kubbede `y:1`, apartmanda `k:1`).
- Oyuncu alanı `ters` de ayrılmıştır: çizimi (yazısıyla) aynalar. Yeni alan adı vermeden önce _sahne.js'te aranır.
- İlk seçimde yanlış yapmak da denenir: henüz “önceki” yokken hata iletisi `null` okuyup çökmüştü (DJ gecesi).
- Sesli kursta hoparlöre giden sinyalin tepe değeri ölçülür; birkaç ses üst üste binince kırpılıyordu.
- Adımdan çıkınca sayaç, ses ve çizim döngüsü durur; geç kalan geri çağrı eleman arayıp hata vermez.
- Çizim döngüsü tuvalin kimlik adına değil, kendisine bakar; sonraki adım aynı adı kullanabilir.
- CSS sınıf adı başka bir modülde var mı diye aranır; kısa ad çakışması başka kursu bozar.
- Ortak bir dosya (`_sahne.js`, `styles.css`) değişince onu kullanan bütün kurslar yeniden taranır.

Taramanın bilinen yanlış alarmları: hareketli karelerde aynı yazının kendisiyle çakışması, değişen göstergeler (70 km/sa ile 0 km/sa), renk kursundaki bilerek soluk örnekler, iskambildeki üstü çizili harfler.

## Derinleştirme, ikinci tur (27 Aralık 2026)

- **Balık tutmak** (yeni, 21 ders): `balik1.py`, `balik2.py`, `src/mods/balik.js` (blmuc, bltakim, blboy). Boy ve dönem rakamları 6/2 tebliğ ve Eylül 2026 değişikliği.
- **Elektrik** 6 → 21 ders: `elektrik_ek.py`, `src/mods/elek3.js` (elolc ölçü aleti, eldenge şebeke, elpano kaçak avı, elgunes güneş paneli).
- **Gökyüzü** 8 → 22 ders: `gokyuzu_ek.py`, `src/mods/sky3.js` (gktel, gkyor, gkomur, gkgel). `gkTurlu` çok turlu adımların ortak iskeleti: yeni adımlarda kullan.
- **Birinci Dünya Savaşı ve Çanakkale** (yeni, 18 ders): `bds1.py`, `bds2.py`, `src/mods/savas1.js` (bdsmayin, bdsbaraj, bdskonvoy, bdstel). Gelibolu haritaları yükseklik karolarından çizildi (`bds-h-*`, köşeler `veri/gelibolu.json`); `PG(ad, enlem, boylam)` sahne noktası verir.
- **Direksiyon başında** (8 → 20 ders): `direksiyon_ek.py`, `src/mods/surus2.js` (srdeb, srkatil, srsolla, srviraj, sryakit).
- **1929 Büyük Buhran** (6 → 18 ders): `buhran_ek.py`, `src/mods/buhran2.js` (bhhalka, bhyonet, bhgumruk, bhsepet).
- **Gitar** (yeni, 22 ders): `gitar1.py, gitar2.py`, `src/mods/gitar.js` (gtakort, gtduy, gtayar, gttuner, gttab, gtnota, gtvurus, gtkapo, gtsayac, gtsarki, gtdogac).
- **Kara Veba ve karantina** (6 → 19 ders): `veba_ek.py`, `src/mods/veba2.js` (vbyol, vbdefter, vbdeney, vbsnow, vbasi, vbegri).
- **İstanbul 1453** (7 → 18 ders): `fetih_ek.py`, `src/mods/fetih2.js` (fhhisar, fhikmal, fhkur).
- **Dünya haritası** (yeni, 24 ders): `dunya1.py, dunya2.py`, `src/mods/dunya.js` (dhboy, dhsaat, dhucus, dhgemi, dhkomsu).
- **Evde tamirat** (7 → 19 ders): `tamir_ek.py`, `src/mods/tamir2.js` (tmvida, tmtablo, tmmentese, tmsilikon, tmkombi, tmdevril).
- **Arabanı tanı** (7 → 18 ders): `bakim_ek.py`, `src/mods/bakim2.js` (abtakvim, abfren, abantifriz, abfar, abboya, abmasraf).
- **İkinci Dünya Savaşı** (yeni, 21 ders; aynı adlı eski kısa kursun yerine geçti): `ikd1.py, ikd2.py`, `src/mods/savas2.js` (ikradar, ikenigma, ikwald, ikhava, ikkiskac, ikpasifik).
- **Savaş sonrası Almanya** (8 → 19 ders): `almanya_ek.py`, `src/mods/almanya2.js` (alarama, albutce, alyirtik, albalon, alkur).
- **Film nasıl çekilir?** (7 → 19 ders): `film_ek.py`, `src/mods/film2.js` (flmercek, fltakip, flkesme, flstop, flrenk).
- **Darbuka** (7 → 18 ders): `darbuka_ek.py`, `src/mods/muzik3.js` (dbakort, dbyuvar, dbcevap).
- **Piyano ve kulak** (11 → 21 ders): `piyano_ek.py`, `src/mods/piano3.js` (pydokun, pypedal, pyfa, pyzemin).
- **Elektronik müzik ve DJ’lik** (7 → 17 ders): `elektronik_ek.py`, `src/mods/dj2.js` (djbas, djmiks, djduzen, djdilim).

Kullanıcının dokuz kursluk son listesi 27 Aralık’ta bitti. Derinleştirilmeyecekler (kullanıcının seçimi): tavla, Çernobil, mimari, drift, ekmek, yelkenli, parfüm, sabun, hafıza, renk, müzik grubu.

Yükleme sırası: `src/mods` alfabetik birleşir. Bir dosya, kendinden sonra gelen dosyadaki `const` tabloya en üst düzeyde dokunursa bütün sayfa boş kalır; doğrulayıcı bunu görmez, yalnız tarayıcı görür. İşlev içinden kullanmak serbesttir.

Tuzaklar: yeni `HERO` için `bind` gerekli (yoksa kurs “yüklenemedi” der); çok turlu adımda `s._auto` olmazsa e2e düşer; `bar` düğmesi kapatma alanı `dis`; portrelerde kur.py başı keser, üstten kırp.

## Yeni kurslar (28 Aralık 2026)

- **Moğollar ve İpek Yolu** (23 ders): `mogol1.py, mogol2.py, mogollar.py`, harita `mog_veri.py`, `src/mods/mogol.js` (mggoc, mgat, mgricat, mgyam, mgman, mggel, mgkervan). Haritadaki 1200’ler sınırları yaklaşıktır; `kes()` kadrajı harita kenarında tutar.
- **Çizim yapmak** (23 ders): `cizim-yapmak.py`, `src/mods/cizim.js` (rzcizgi, rzkopya, rzgoz, rzufuk, rzkutu, rzton, rzisik, rztara, rzyuz, rzdefter). Kutu iki kaçış noktasıyla çizilir; tek kaçışlı hâli ufkun üstünde yanlış görünüyordu.
- **İnsan vücudu** (22 ders): `insan-vucudu.py`, `src/mods/vucut.js` (vuyer, vukalp, vunabiz, vutans, vunefes, vukan, vuseker, vuantikor, vutepki, vukor, vuduy, vubel, vukahve, vutahlil). Tarama ve aşı bilgileri Aralık 2026 tarihlidir, yılda bir bakılmalı.
- **Sihirbazlık** (19 ders): `sihirbazlik.py`, `src/mods/sihir.js` (hobyirmi, hobsutun, hobanahtar, hobsayi, hobdizi, hobikili, hobgoril, hobfark, hobbakis, hobkara, hobbarnum, hobaci, hobset). Bul karayıda ikinci paralı elden sonra kazanmak yoktur; bilerek öyle.
- **Kurtuluş Savaşı ve Cumhuriyet** 19 → 26 ders (kullanıcı isteği): başa `kurtulus_once.py` ile 1876–1918 özeti (İttihat ve Terakki, Balkanlar, Babıâli, savaşa giriş, cepheler, üç paşa). Haritası Osmanlı kursunun siyasi haritasıdır. Kural: tarih kursu, ana olaydan önceki 30–40 yılın hızlı özetiyle başlar.
- **Japonya: samuraydan Sony’ye** (26 ders): `japonya1.py, japonya2.py, japonya.py`, harita `jap_veri.py` (beylikler bugünkü il sınırlarıyla, yaklaşık), `src/mods/japon.js` (jptufek, jpsankin, jpbaski, jppirinc, jpkilic, jpkanban, jptren, jpbalon). Kabartma resmi `kaynak.json`’da kayıtlı değilse harita düz çizilir; yeni harita yaparken ekle. Nüfus ve borsa sayıları Aralık 2026.
- **Dinozorlar ve yaşamın tarihi** (23 ders; id `yasamin-tarihi`, çünkü `dinozorlar` eski kısa kartta var): `yasamin-tarihi.py`, `src/mods/dinozor.js` (dinsaat, dinyari, dinav, dinkazi, diniz, dindenge, dinboru, dinagac, dinson). Bilgiler Aralık 2026 (Nanotyrannus, Spinosaurus mirabilis).
- **Evde kuvvet: aletsiz antrenman** (18 ders): `evde-kuvvet.py`, `src/mods/kuvvet.js` (kuvbicim, kuvkol, kuvtempo, kuvyedek, kuvplan, kuvilerle, kuvseans, kuvtest; `kuvfig` on iki hareketi çizer). Doz bilgisi Aralık 2026; sağlık uyarıları ilk derste ve on ikinci derstedir. İlk ölçüm `simplifier-kuvvet` anahtarıyla telefonda saklanır.
- **Araba alırken: kendi eksperin ol** (28 ders, id `araba-alirken`): `eksper1.py, eksper2.py, araba-alirken.py`, `src/mods/eksper.js` (eksdinle, ekskomp, eksobd, eksdebr, eksyol, ekskm, eksdefter, eksmuayene, ekslis). Kurallar Motorlu Kara Taşıtlarının Ticareti Hakkında Yönetmelik’in 25.12.2026 hâlinden; fiyatlar Aralık 2026 servis ilanlarından kaba aralık, yılda bir bakılmalı. Kontrol listesi `simplifier-eksper` anahtarıyla telefonda saklanır. Tuzak: soru resminde cevabın parçası vurgulu (`par`) kalmasın.
- **Selçuklular ve Anadolu** (21 ders): `sel1.py, sel2.py, selcuklular.py`, harita `sel_veri.py` (Anadolu 28 yöre, kentlerin yakınlığına göre Voronoi; sınırlar yaklaşık; Bizans, Haçlı, beylik haritaları için yeniden kullanılabilir), `src/mods/selcuk.js` (slkhilal, slkgecit, slkkese, slkyildiz). Harita kenarı 46,5 K ve 69 D: geniş kadrajda `en` 35–37, `km` en çok 4000. Yedi maddeden uzun gösterge haritayı kapatır; adları haritaya yaz.
- **Ev kiralamak ve almak** (18 ders, id `ev-kiralamak-almak`): `ev1.py, ev2.py`, `src/mods/evara.js` (evkgez, evkgunes, evkkredi, evkkira, evklis; tapu kaydı ve son sınav için `eksobd`, `eksmuayene` yeniden kullanıldı). Kira kuralları Borçlar Kanunu metninden, projeden satış 6502 md. 40–46’dan; kredi payları ve kira artış sınırı Aralık 2026, yılda bir bakılmalı. Üç evlik liste `simplifier-ev` anahtarında durur.
- **Kendi işini kurmak** (16 ders, id `kendi-isini-kurmak`): `kendi-isini-kurmak.py`, `src/mods/isyeri.js` (iskfiyat, iskyer, isknakit, iskhuni, iskplan). Vergi sınırları kaynaklarda çeliştiği için rakam yazılmadı; Bağ-Kur tutarı ve TÜİK oranları Aralık 2026, yılda bir bakılmalı. Nakit oyununda hep vadeli satan batar, hep peşin satan hedefin biraz altında kalır. Plan `simplifier-isim` anahtarında durur. Tuzak: `kutular` diye bir oyuncu yok, resim sessizce boş kalır; `yazi('📦')` kullan.
- **Amerika: koloniden süper güce** (28 ders, id `amerika`): `ame1.py, ame2.py, amerika.py`, harita `ame_veri.py` (48 eyalet; eski sınırlar bugünkü eyaletlere yuvarlandı), `src/mods/amerika.js` (amrsecim, amrvagon, amrsaat, amrbant, amrmarj). Güncel oranlar 2025–26, yılda bir bakılmalı. Tuzaklar: bölge anahtarı `hepsi` ayrılmış sözcük, bütün bölgeleri çizer; `yaz` etiketleri `|` ile ayrılır; `deniz` için `ruz=0` ver; `okuz` öküz değil harf çizer; `fmsort` metninde `**` işlenmez.
- **Not #16 (29 Ara 2026):**
  - `osmanli-son-yuzyil` 19 dersten 22 derse yeniden kuruldu (`osmanli3.py` eklendi): başta 1683–1801 özeti ve kursun tek sorusu, her dersin ilk kartında kim tahtta ve önceki dersten bu derse ne değişti (`KP`), 1908 yazı gün gün, 1909 üç kırılmayla. Kural: tarih dersi önceki dersin bıraktığı yerden başlar; kişi ve örgüt karardan önce tanıtılır.
  - `istanbul-kulturu` yürüyüşleri `isyuru` adımıyla (`src/mods/yuruyus.js`) gerçek sokak haritasında: yürüyen nokta, yön sorusu, durak fotoğrafı. Veri `yuruyus-*.json`, OpenStreetMap (ODbL; haritadaki kaynak yazısı kalmalı). Kural: gezi anlatımı harita, yol ve resmi aynı ekranda verir.
  - `cizim-yapmak` kalem dersi: `src/mods/cizim2.js` (rztutus, rzcizgi2, rzegim, `rzkol`). Kural: uygulama sayfası eli, aleti ve hareketi çizer, "şimdi şunu yap" diye söyler.
- **Balık tutmak** 21 → 27 ders (30 Ara 2026, kullanıcı isteği): “Irmakta elle balık” bölümü, `balik3.py`, `src/mods/elbalik.js` (elbtas, elbirmak, elbayak, elbtut; `elbsec` taş seç, `elbyok` elini sok, `elbgun` bir öğleden sonra). Kullanıcı: “abartma, Türkiye'yi ve ırmaktaki balıkları düşün, araştırma ve alıştırma lazım”. Boy ve sayı 6/2 tebliğin çizelge 5–6 resimlerinden okundu; tebliğ elle tutmayı ne serbest ne yasak sayar, kurs bunu açıkça söyler. Yöntem Görele ve Denizli anlatılarından.
- **Endülüs** (20 ders, id `endulus`, 30 Ara 2026): `and1.py, and2.py, endulus.py`, harita `and_veri.py` (İber yarımadası 24 yöre + Mağrib; `bol2` batı boylamları için 20 derece kaydırır; sınırlar yaklaşık), `src/mods/endulus.js` (enkemer, ensu, entaifa, encini; çizimler enkmr, encn, ensutun, enpalm, enud, enustur, enpara, engemi, enkanal). Tuzak: `blok` santral, `gtgitar` gitar, `gkgnom` güneş saati, `rmsikke` portreli para çizer; ada bakıp kullanma, ekranda gör. Efsaneler (gemileri yakma, Ziryâb, Boabdil’in annesi) metinde efsane diye geçer; ordu ve göç sayıları tahmin aralığıyla.
- **İyi giyinmek** (17 ders, id `iyi-giyinmek`, 30 Ara 2026): `giy1.py, giy2.py, iyi-giyinmek.py`, `src/mods/giyim.js`. Giydirilen erkek figürü `gyadam` (kalıp hataları om/be/ko/bo/pb ile çizilir), yandan duruş `gyyan`, boyun `gyboyun` (8 px = 1 cm, zincir boyu gerçek hesapla iner), el `gyel`, atkı `gyatki`, el işi `gyis`, kumaş `gykumas`. Oyunlar gysec (resimden seç, başka kurslarda da kullanılabilir), gykalip, gyrenk, gykolye, gydolap, gytak. “Göz payı” ve dolap birimleri kursun kendi ölçüsü, metinde söylenir.
- **Demircilik ve bıçak** (18 ders, id `demircilik`, 30 Ara 2026): `dem1.py, dem2.py, demircilik.py`, `src/mods/demirci.js`. Oyunlar dvtav (tav al, sıcakken döv), dvdov (hacmi korunan çubuk), dvsu (su verme + meneviş), dvagiz (açı + kalınlık), dvbile (taş sırası, çapak). Sıcaklık → renk tek işlevden: `dvRenk`. Bıçak biçimleri `dvcesit`, yapım aşamaları `dvbicak`. Karar sayfalarında önceki sahnenin kişileri kalmasın diye `BOS` (None) verilir. İki müze fotoğrafı yatırıldı (dem-tut, dem-yatagan).
- **Rusya: çarlardan bugüne** (22 ders, id `rusya`, 30 Ara 2026): `rus_veri.py` (57 parça, 180° doğusu sürekli), `rus1.py, rus2.py, rusya.py`, `src/mods/rusya.js`. Oyunlar ru1812 (çekil/savaş, yak/bırak), rutren (tek hatta makas), rubuz (Ladoga buzu: h = 11√P cm-ton, 35 km/sa dalga), rukupon (Şubat–Aralık 1992; ocak sıçraması oyunun dışında). Karar sahneleri `bos()` ile: her sahnenin oyuncuları ayrı ad alır, yoksa etiket ve sakal bir sonrakine geçer. `torba` topraksız tarım torbası çizer, çuval için `rucuval`, bavul `ruvaliz`. Kırım, 1932–33 ve 2022 iki tarafın sözüyle, hükümsüz; son dersin bilgisi Aralık 2026, eskirse `putin` ve `bugun` güncellenir (ateşkes, Akkuyu).
- **Ata binmek** (18 ders, id `ata-binmek`, 30 Ara 2026): `at1.py, at2.py, ata-binmek.py`, `src/mods/atbin.js`. At yandan `atbCiz` (varsayılan kır = Duman; yürüyüşler dur, adeta, suratli, dortnal, rahvan; ayak vuruş fazları `ATBY`), hazır sahne `atbsah` {yer, pz (yedek, fircala, toynak, bin0–bin3, in3, kol, kolan…), bin, egim, isaret}. Yanındaki insan `atbIns`: eklem noktalarıyla her poz verilebilir (Beden dili için de kullanılabilir). Oyunlar atyak, atdurus, atkomut, atpist, atayak, atkalk. Sayfa etiketi `t`, seçim sorusunda `sus=1` ile susar. Eski `at` oyuncusu deveye benzer, kullanma. Fiyatlar 2026 ilanlarından, eskirse `ilkgun` güncellenir; güvenli tekme uzaklığı (3 m) “yaklaşık” diye verilir.
- **Beden dili** (18 ders, id `beden-dili`, 30 Ara 2026): `bed1.py, bed2.py, bed3.py, beden-dili.py`, `src/mods/beden.js` (ön ek `bde`; `bd` başka kursların). Önden insan `bdeIns` {kol, sol, sag, ayak, omuz, one, ifade, bx, by, ceket, kad…}, yüz `bdeYz`, el `bdeel`, tokalaşma `bdetok`, yukarıdan insanlar `bdekus`, yandan iki kişi `bdeyan` (`atbIns` + `duz:1`). Oyunlar bdegoz, bdemes, bdedur, bdeses, bdefark, bdeyalan, bdegrup. Yalan oyununda işaretler cevaba bilerek bağlı değil; puan gösterilir, yanlış sayılmaz. Hikâye sırası: salı fuaye (Defne), perşembe görüşme, cumartesi Kerem'in daveti. Karar sahnelerinde `kk2` listede olmayan oyuncuyu siler.
- **İşaret dili** (18 ders, id `tid-isaret-dili`, 30 Ara 2026): `isd1.py, isd2.py, tid-isaret-dili.py`, `src/mods/isaret.js` (ön ek `tid`). İki elli 3 boyutlu iskelet; işaret sözlüğü `TID` (29 harf, 0–10, 20, sözcükler) MEB TİD Sözlüğü'nün 2019 PDF'lerine tek tek bakılarak kuruldu, fotoğraf alınmadı. Sözlükte görülmeyen işaret EKLENMEZ. Oyunlar tiddeste (çalış), tidtani (oku), tidharf (parmak alfabesi), tidkur (şekil + yer + hareket), tidcumle (sıra + yüz), tidayna (ön kamera, kayıt yok). Oyuncular `tidk`, `tid`. Cümleler kaynaklardaki kurallardan (özne-nesne-yüklem, olumsuz sonda, evet/hayır sorusunda kaş yukarı, ne sorusunda aşağı) kuruldu; bir TİD konuşanı görmedi. Eski ince `isaret-dili` kursu ayrı, ona dokunulmadı.
- **İyi giyinmek, yeniden** (17 → 32 ders, 30 Ara 2026, kullanıcı: “yalnız ayırt edici parçaları istemiştim, gerçek görsellerle, derin”): ayırt edici parçalar `giy3.py` (fark, köken, zincir, uç, boyunluk, yüzük, taş, saat, bilek) ve `giy4.py` (atkı, baş, ayrıntı, iki katalog, arama, çözümleme); genel on ders sona “Ek” olarak alındı, ders kimlikleri değişmedi. Yalnız erkek fotoğrafı ve erkek arama kelimesi. Yeni adımlar: `gykat` (fotoğraflı katalog + kopyalanan arama kelimeleri + kalp listesi), `gyliste`, `gyara` (fotoğraftan arama cümlesi kur), `gybul` (fotoğrafta parçaya dokun). Uzun fotoğraflar telefonda kesilmesin diye .95 orana bulanık kenarla genişletildi; `PAY` işaret yerini çevirir. `tani` adımında `kis:1` fotoğrafı küçültür, şıklar ekrana sığar. El işi çizimleri `gybandana`, `gymendil`.
