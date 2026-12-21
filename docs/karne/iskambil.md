# İskambil: deste ve oyunlar (iskambil)
Puanlar (1–10): Gerçek beceri 5 · Derinlik 4 · Görsel ve his 4 · Doğruluk ve dil 6 · Genel 5
Karar: derinleştir. Pişti, batak, king ve 21'deki el kararları gerçek bir beceriye dokunuyor. Ama her biri tek hamlelik bulmaca; hafıza işi tabloyla kullanıcının elinden alınmış, hiçbir oyun baştan sona oynanmıyor. Tarih ve briç kısmı ise kart, kart, soru akışından ibaret.

## Acemi gözüyle
- **L00_S00–L00_S04 ve L01_S00–L01_S02:** Ard arda sekiz bilgi kartı (araya yalnızca L00_S05 giriyor). Kartı atar, kartı alır, hiçbir şeye dokunmazsın. Kursa "kartlar nereden geldi" anlatısıyla giriliyor; bir acemi daha ilk dakikada masaya oturmak isterdi. Her ekranın alt yarısı boş beyaz duruyor.
- **L00_S05:** "Sıradaki kart maça gelirse kazanacaksın" deniyor ama hangi oyun olduğu belli değil. Bağlamı olmayan bir olasılık bulmacası. Satır ve sütun başlığına dokununca bütün satırın seçildiğini ancak yanlış yapınca öğreniyorsun (2. ekrandaki ipucu). Bunu ilk ekranda söylemek gerekir.
- **L02_S00–L02_S05:** Pişti beş statik kartla anlatılıyor, oyuncu kendi elinden tek kart bile oynamıyor. L02_S04'teki tek "alıştırma" bir toplama işlemi (2+1+2+3+10+3). Kaydırıcıyı 0–40 arasında tam 21'e getirmek telefonda zahmetli, üstelik hiçbir beceri ölçmüyor.
- **L03_S01, L03_S03:** "Kart saymak" dersinde oynanmış kartlar hazır bir tabloda gri işaretli geliyor. Saymayı ve hatırlamayı uygulama yapıyor, sen yalnızca sütuna bakıyorsun. Doğru cevap ancak bot çözünce kartların altında beliren "rakipte ≤ 0" etiketiyle görünüyor. Gerçek masada bu tablo olmayacak.
- **L06_S02, L06_S04:** Briç eli düz metin olarak yazılmış ve satır sonunda ♦ işareti kartlarından ayrılıyor ("· ♦ / K 8 2"). Okumak yorucu, oysa kursun güzel bir kart bileşeni var. L06_S04'te doğru şık "Pas: 10 puan" puanı kendisi söylüyor; saymana gerek kalmıyor.
- **L07_S04:** Kumar kaybı hesabı da düz aritmetik. Kaydırıcı 1.000'den başlıyor, 120'ye 10'luk adımlarla tam isabet etmek gerekiyor.

## Uzman gözüyle
- **Batak (L04_S01, L04_S05):** Hesap, sağdaki oyuncu henüz kart atmamışken yapılıyor. L04_S01'de sen üçüncü sıradasın; kupa kızı attığında papaz hâlâ sağdaki oyuncuda olabilir, yani "Kız eli alır" kesin değil. L04_S05'te ikinci sıradasın ve sinek 10'u kız, papaz ya da vale geçebilir. Gerçek batakçı tam bunu tartar: "Ucuza al mı, garantiye al mı?" Kurs bu asıl kararı atlıyor, yanlış bir kesinlik öğretiyor. Ayrıca oyunun tekli mi eşli mi olduğu söylenmiyor ("Karşı" ortağın mı?).
- **Batak ihalesi ve el değerlendirmesi hiç yok.** Türkiye'de batak oynayan birinin asıl zorlandığı yer "kaç el derim?" sorusu. Kozu ilk açma yasağı (koz çıkmadan koz açılmaz) da anlatılmıyor.
- **King (L05_S00, L05_S03):** Ceza listesinde "el almaz" (rakamsız) yok, ama hemen sonraki alıştırma (L05_S01) "El almaz oyunu" diye başlıyor. 20 elin yapısı, kimin hangi oyunu seçtiği ve koz oyunlarında puan stratejisi yok. L05_S02, bazı masalarda rengin yoksa rıfkıyı atmanın zorunlu olduğunu kendisi söylüyor (bildiğim kadarıyla yaygın King kurallarında zorunlu). O hâlde L05_S03'te karar yok, kural uygulanıyor.
- **Pişti:** Asıl ustalık en son dağıtımda: deste bitince rakibin elindeki kartlar hesapla tam bilinir. Ayrıca kart sayısı bonusunu kimin aldığını takip etmek ve son yerin kime kalacağı da önemli. Bunlar hiç yok. "Valeyi tut" alıştırması da yine tabloya bakmaktan ibaret.
- **Briç (L06):** Yüksek kart puanından (HCP) ve "12'yle aç"tan öteye geçmiyor. Manş için 25 puan, dağılım puanı, yer (dummy) eli ve "briçin asıl zevki elin oynanmasıdır" yok. Bir meraklı için bu ders boş.
- **21 (L07):** Temel strateji tablosu (basic strategy) yalnızca bir hücreyle (16'ya karşı 7) temsil ediliyor. Çift (double), bölme (split) ve blackjack'in 3:2 ödenmesi gibi oyuncu lehine kurallar anlatılmıyor. Bu yüzden "kasanın avantajı yalnızca sıradan gelir" fikri eksik kalıyor. Hi-Lo sayımı tek cümleyle geçiştiriliyor; kursun en güçlü "vay be" konusu boşa gidiyor.

## Yapay alıştırmalar
- **L00_S05 (maça outları):** Hangi oyunda, neden maça lazım? Bağlam yok. Gerçeği şu olur: bir batak ya da pişti durumunda "rakipte bu renkten kaç kart kalmış olabilir?" diye sormak, yani bilgiyi bir karara bağlamak.
- **L02_S04 (pişti puan toplama):** Toplama işlemi. Gerçeği şu olur: oyun sonu iki yığını gösterip "en çok kart bonusunu kim alır, puanları say" demek. Daha iyisi, kısa bir pişti elini bota karşı oynatıp puanı oyunun kendisi saydırmak.
- **L03_S01, L03_S03 (boş masaya kart):** Oynanmış kartlar tabloda hazır, yani hafıza egzersizi değil. Gerçeği şu olur: kartlar birer birer masaya akar ve kaybolur, sonra tablo olmadan "boş masaya ne atarsın?" diye sorulur. Doğrudan bot rakibe karşı tam bir pişti eli de olabilir.
- **L04_S01, L04_S03, L04_S05 (batak eli):** Hep "en ucuz alan kart" kuralı uygulanıyor, ama sonrakiler henüz oynamamışken kesinlik varsayılıyor. Gerçeği şu olur: 13 kartlık tam bir el, ihale verilir ve bota karşı oynanır. Sonunda "dediğin kadar aldın mı?" sorusu olur.
- **L05_S03 (rıfkıyı at):** Kural bazı masalarda zaten zorunlu, ortada karar yok. Gerçeği şu olur: rıfkı oyununda kupaların nasıl tüketileceğini (kupa papazını kimin elinde ve ne zaman düşüreceğini) planlatan çok elli bir senaryo.
- **L06_S02, L06_S04 (puan say, aç/pas):** Bilgi kartında "12 ve üstü aç" deniyor, hemen ardından aynı şey soruluyor (öğret-aynısını sor). Şıklar puanı da ele veriyor. Gerçeği şu olur: süreli, art arda 10 el gelir; hepsini say ve aç/pas kararı ver. Ortağın açtığı bir ele cevap vermek de eklenebilir.
- **L07_S04 (kayıp hesabı):** Aritmetik. Gerçeği şu olur: 1.000 elin hızlıca simüle edildiği bir bakiye grafiği. Yanlış oynayan ile temel stratejiyle oynayanın bakiyesi yan yana erir.
- **L01_S03 (sihirbaz MCQ):** Saçma iki şıkla (3 karıştırma 7'den iyi, kartlar hep aynı kalır) cevap bariz.

## Hatalar
- **L00_S02, L00_S03:** `*coppa*`, `*carreau*`, `*valet*` yıldızlarıyla birlikte ekrana basılıyor; italik işaretlemesi işlenmiyor. Ya italik düzgün işlenmeli ya da yıldızlar kaldırılmalı.
- **L00_S00, L08_S00:** Bayrak emojileri "CN", "IT", "FR" harfleri olarak görünüyor (en azından bu ekran görüntülerinde). Bayrak yerine çizilmiş bir harita ya da ikon kullanılmalı.
- **L01_S04, L04_S04, L06_S00, L07_S01, L08_S02:** Akış (flow) görselinde üçüncü kutu alt satıra kayıyor, ok ilk satırın sonunda boşlukta asılı kalıyor. Akış dikey dizilmeli ya da kutular daraltılmalı.
- **L01_S04, L02_S00, L07_S00:** "Kapalı kart" ikonu (🂠) bir abaküs ya da renkli çubuk gibi görünüyor. Gerçek bir kart sırtı çizilmeli.
- **L01_S02:** Başlık "Elden elden aktarmak", kutu "elden ele aktarmak" diyor. Doğrusu "Elden ele aktarmak".
- **L04_S01:** "Kız eli alır" kesin değil, sağdaki oyuncu henüz oynamadı ve papaz onda olabilir. Doğru söylem: "Şimdilik en yüksek kart kız; papaz sağdaysa kaybedersin, as garantiydi". Ya da senaryoyu dördüncü sıraya taşımak.
- **L04_S05:** "Sinek 10 alıyor" denirken iki oyuncu daha oynayacak. Aynı düzeltme gerekli.
- **L05_S03:** "Eli kız alıyor" denirken sağdaki oyuncu henüz oynamadı (papaz ya da as onda olabilir). Ayrıca rıfkı oyununda bu atış çoğu kuralda zorunlu; "Hangi kartı atarsın?" sorusu kural sorusu olarak yeniden yazılmalı.
- **L05_S00:** Ceza listesinde "el almaz" eksik, ama L05_S01 bu oyunu kullanıyor. Listeye eklenmeli.
- **L07_S02:** "bu oyunun en kötü eli budur" ifadesi muhtemelen yanlış. En kötü beklentili el genelde kasa 10 (ya da as) gösterirken 16; 7'ye karşı 16 değil. Şöyle olmalı: "16, oyunun en kötü toplamıdır".
- **L07_S03:** "Kasanın kazancı bu sıradan gelir" kısmen doğru. Oyuncuya avantaj sağlayan kurallar (3:2 ödeme, çift, bölme) bu avantajın bir kısmını geri veriyor, ve %0,5 kurallara bağlı. "Kurallara göre yaklaşık %0,5" diye yumuşatılmalı.
- **L06_S02:** Kaydırıcı en uçta (30) başlıyor, L02_S04'te 0'da. Tutarsız. Başlangıç ortada olmalı ya da sayı girişi kullanılmalı.
- **L06_S02, L06_S04:** Briç eli metin olarak bölünüyor, renk işareti satır sonunda yalnız kalıyor. Kart bileşeniyle ya da renk başına satırla gösterilmeli.
- **L03_S00:** "Hiç kalmamış bir sayıyı boş masaya atarsan pişti yapılamaz" cümlesi, vale ile alınan tek kartın bazı masalarda pişti sayıldığını göz ardı ediyor. "Aynı sayıyla pişti yapılamaz" demek daha doğru.
- **Genel:** Derslerde 5–6 adım var, `mins` 6–9 yazıyor. Gerçek süre büyük olasılıkla 3–4 dakika; 8–12 dakikalık hedefin çok altında.

## En iyi anlar
- **Kart bileşeni ve 52'lik dokunmatik ızgara (L00_S05, L07_S02):** Temiz, okunur, gerçek kart hissi veriyor. "Seni batırmayan kartlara dokun" sonrasında 20/49 ≈ %41 hesabını görmek gerçekten öğretici.
- **"Boş masaya rakipte kalmayan sayıyı at" fikri (L03_S01, L03_S03) ve king'de "almayan en büyük kartı boşalt" (L05_S01):** Ertesi gün masada kullanılabilecek gerçek taktikler; doğru tohum bunlar.
- **Tarih kartlarındaki sağlam "vay be" bilgileri:** Topkapı'daki Memlük destesi ve polo sopası rengi (L00_S01), Nintendo'nun hanafuda şirketi olarak doğması (L08_S01), Bayer-Diaconis'in 7 karıştırması (L01_S01).

## Bu kurs nasıl harika olur?
- **Yapı "masaya otur" olmalı, ders anlatısı değil.** Her Türk oyunu (pişti, batak, king) için oyun kurallarını oynarken öğreten ve bota karşı oynanan tam bir el olsun. Bilgi kartları oyunun içine, tam hata yapıldığı anda ipucu olarak çıksın. Tarih bölümü sona ya da oyunların arasına kısa "kart arası" bölümleri olarak serpiştirilsin.
- **Ana simülasyon, hafıza açılıp kapanan pişti.** Kartlar masaya animasyonla akar ve kaybolur. İlk elde "oynananlar" tablosu açıktır, sonraki ellerde kapanır, son elde rakibin elini tahmin etmen istenir ("rakipte şu 4 kart var, değil mi?"). Ritim kursundaki gibi tekrar ederek gelişen gerçek bir beceri.
- **Batak için ihale atölyesi.** 13 kart gelir; "kaç el alırım?" sorusunu cevaplarsın, eli oynarsın ve ihale tutturma oranın ders boyunca takip edilir. Batak ve king ellerinde sağdaki ve soldaki oyuncunun da gerçekten kart attığı, sonucu belirsiz eller olsun.
- **21'de temel strateji tablosunu oyunla ezberlet,** ardından 1.000 elin bakiye grafiği. Son derste Hi-Lo sayımı: kartlar hızla akar, sayıyı tutarsın, sonra "şimdi bahsi büyütür müsün?" diye sorulur. Thorp'un hikâyesi ve MIT ekibi burada "vay be" anı olur.
- **Görsel kimlik:** Yeşil çuha masa sahnesi, kart dağıtma ve karıştırma animasyonu, kart sesi ve dokunuşta titreşim. Karıştırma dersinde ise 1, 3 ve 7 karıştırmadan sonra renkli bir destenin hâlâ ne kadar sıralı olduğu görünsün, yani riffle shuffle'ın görselleştirilmesi. Memlük destesi gerçek görselleriyle, ve gerçek harita üzerinde Kahire'den Venedik'e, oradan Paris'e giden bir yol.
