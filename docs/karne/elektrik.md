# Elektrik ve devreler (elektrik)
Puanlar (1–10): Gerçek beceri 4 · Derinlik 3 · Görsel ve his 4 · Doğruluk ve dil 6 · Genel 4
Karar: derinleştir. Devre tahtası doğru bir çekirdek, ama üstüne kurulan içerik okul kitabının ilk 5 sayfası kadar: 5 kısa ders, 36 dakika, uzmana tek yeni şey yok.

## Acemi gözüyle
- L00_S03: "Seri bağlı iki ampul" sorusu, "seri" kelimesi daha öğretilmeden (L01'de geliyor) 1. derste soruluyor. Acemi terimi bilmiyor, tahmin ediyor. Yanlış denemeden sonraki ekran ilkiyle aynı; ne seçildiği, ne olduğu görünmüyor.
- L00_S01, L01_S00, L01_S02, L02_S00–S02, L03_S02: tahta her seferinde aynı 3×4 nokta ızgarası, aynı bej kutu, aynı köşede aynı pil. Altı tahta egzersizi görsel olarak birbirinin kopyası. Hata geri bildirimi de sayaç düzeyinde: "Ampulü devreye koy", "İki ampulü de kullan", "2 anahtar kullan". Neden çalışmadığını söylemiyor. Tek iyi istisna L00_S05'teki "Kısa devre! Pil ısınıyor." etiketi.
- L01_S03 → L01_S04: Önce "Ev neden paralel bağlı?" diye soruluyor, sonra cevabı bir bilgi kartı öğretiyor. Kartın metni MCQ açıklamasının kelimesi kelimesine aynısı ("Seri bağlı bir evde buzdolabını prizden çekince…"). Doğru şık da en uzun şık, akıl yürütmeden bulunuyor (aynı şey L04_S04'te de var).
- L03_S03 → L03_S04: Kart formülü (9−2)÷0,02 gösteriyor, hemen ardından slider aynı formülü 6 V ile istiyor. Acemi sayıları yerine koyuyor, ne yaptığını anlamıyor. L03_S06 da aynı şekilde: formül soru metninin içinde, parantezle veriliyor.
- L02_S02: "Kapı açılınca lamba yansın" deniyor, sonra "anahtar kapanınca". Kapı açıldığında anahtarın kapanması acemiye ters geliyor, hiç açıklanmıyor.
- L04: 5 dakikalık son ders, kursun en işe yarar kısmı (sigorta, kaçak akım rölesi, çoklu priz). Asıl değerli olan bu kısım en kısa ve tahtasız kalmış.

## Uzman gözüyle
- Kurs pil-ampul oyuncağında kalıyor. Ev elektriğinde gerçek beceri olan konular hiç yok: faz/nötr/toprak, topraklı priz, kablo kesiti (1,5 / 2,5 mm²) ve neden 16 A, kWh ve fatura hesabı, AC/DC, multimetre ile ölçme, adaptör etiketini okuma (5 V 2 A, mAh, Wh). Bir amatör bu kursta yeni bir şey öğrenmiyor.
- Ohm yasası, ampul ve LED karşılaştırması ve direnç hesabı birer kartla geçiliyor. Diyot eğrisi, LED'in neden 2 V'ta "açıldığı", rengine göre farklı eşik gerilimi (kırmızı ~2 V, mavi/beyaz ~3 V) yok. Direncin gücü (P = I²R) yok, standart direnç serisi ve renk kodu yok. Gerçek hobi elektroniğine geçen kişinin ilk öğrenmesi gerekenler bunlar.
- VE/VEYA (L02) güzel bir köprü ama orada bitiyor. Merdiven otomatiği (vavien anahtar, yani iki ayrı yerden aynı lambayı yakmak) hem en gerçek hem de en "vay be" uygulama, ve tahtaya çok uygun. Eksik. DEĞİL kapısı ve röle/transistör ile "anahtarı elektrik çevirir" fikri de yok.
- L02_S01: Gerçek pres iki el kumandası basit seri anahtar değildir: iki düğmeye yaklaşık 0,5 s içinde birlikte basılmalı, biri bantla sabitlenmesin diye her döngüde bırakılmalıdır. "Tam olarak böyle bağlanır" ifadesi fazla basitleştirilmiş.
- Kısa devre, sigorta ve kaçak akım konuları doğru ama yüzeysel. Sigortanın eğrisi (B/C, kısa süreli aşıma tolerans), rölenin faz ile nötr arasındaki farkı ölçtüğü, neden kuşun telde ölmediği gibi "işte bu yüzden" anları yok.

## Yapay alıştırmalar
- L00_S01, L01_S00, L01_S02, L02_S00: Çözüm tek bir halka, ızgara 3×4 ve parça sayısı tam veriliyor. Kişi devreyi anlamadan noktaları birleştirip deniyor. Gerçek alıştırma: hazır, bozuk bir devrede sorunu bulmak (kopuk kablo, ters LED, gevşek uç); ya da "bu iki ampulden hangisi daha parlak yanar?" diye önce tahmin edip sonra kurarak görmek.
- L00_S03 / L01_S05 / L04_S02 (doğru-yanlış): Hepsi bir önceki kartın cümlesini ters çeviriyor. Bunun yerine tahtada aynı devre çalıştırılsın, kullanıcı bir ampulü söksün ya da kısa devre etsin, ne olduğunu görsün.
- L01_S03, L02_S04: Kasa sorusu, iki adım önce tahtada yaptırılan pres VE devresinin aynısı. Bilgi tekrarı, beceri değil. Gerçek alıştırma: vavien anahtarı tahtada kurmak.
- L03_S04, L03_S06: Formül bir önceki kartta ya da soru metninde veriliyor; slider yalnızca hesap makinesi işi. Gerçek alıştırma: elindeki 5 V USB, 9 V pil ve 12 V araba prizi için kırmızı ve mavi LED'lere doğru direnci rafta satılan değerlerden (100/220/330/470 Ω) seçmek; LED yanıyor mu, sönük mü, yanıp gidiyor mu, tahtada görmek.
- L04_S04: Tek bir çarpma/bölme sorusu. Gerçek alıştırma: mutfak tezgâhına cihazları (su ısıtıcısı, tost, fırın, buzdolabı) sürükleyip 16 A'lik hatta toplam akımı canlı izlemek; sigorta atınca hangi cihazı çıkaracağını seçmek.
- L04_S05 (görev): Gerçek dünyaya iyi bir bağlantı, ama uygulama içinde öncesinde pratiği yok (sigorta kutusunun nasıl göründüğü, hangi kolun röle olduğu gösterilmiyor).

## Hatalar
- L03_S03: Başlık "LED'in direnci" yanlış. Hesaplanan, LED'in değil seri bağlanan akım sınırlama direncinin değeri. Düzeltme: "Hangi direnç?" ya da "Akım sınırlama direnci". Ayrıca 350 Ω satılan bir değer değil; 330 ya da 390 Ω olduğunu söylemek gerekir.
- L03_S02 ile L03_S03 tutarsız: Tahtada 220 Ω ile "~17 mA" deniyor, yani pil yaklaşık 6 V olmalı. Sonraki kart 9 V pil kullanıyor; 9 V'ta 220 Ω yaklaşık 32 mA verir ve 20 mA'lik LED için "güvende" olmaz. Tahtadaki pilin gerilimi hiç yazılmıyor. Düzeltme: pilin üstüne voltaj yazılsın, kartlar aynı değeri kullansın.
- L01_S00 açıklaması: "akım yarıya yakın düştü" ve "gücün dörtte biri" birlikte söyleniyor. Tam dörtte bir, akım tam yarıya düşerse doğru; akım "yarıya yakın" ise güç dörtte birden biraz fazla olur (ısınan telin direnci değişir). Düzeltme: "yaklaşık dörtte biri".
- L00_S03: Seri kavramı öğretilmeden soruluyor. Soru L01_S01'in sonrasına taşınmalı.
- L01_S04: L01_S03'ün açıklamasıyla aynı cümle; ders öğretmeden önce soruyor. Kart MCQ'nun önüne alınsın, MCQ açıklaması değiştirilsin.
- L01_S03 ve L04_S04: Doğru şık belirgin biçimde en uzun şık. Şıklar benzer uzunluğa getirilsin.
- L04_S02 (2. madde): "Elektrik kablosuna basmış biri" net değil; yalıtımlı bir kabloya basmak insanı çarpmaz. Düzeltme: "Elektrik çarpan ve cihazdan kopamayan birini kurtarırken…". "Kuru sopa" önerisi yalnızca ev gerilimi için geçerli, yüksek gerilim hattında güvenli değil; bunu belirtmek iyi olur.
- L04_S01: "Banyosu ve mutfağı olan her evde röle bulunmalı" garip bir ifade, banyosu ve mutfağı her evde var. Düzeltme: "Her evin panosunda 30 mA'lik kaçak akım rölesi bulunmalı."
- L04_S00 düğüm b: İlk düğümde "su ısıtıcısı", sonra "ısıtıcı" deniyor. L04_S04'te "ısıtıcı" ile "su ısıtıcısı" iki ayrı cihaz. Aynı ad kullanılsın.
- L04_S05: "Sigorta kutunun yerini" → "Sigorta kutusunun yerini" (yazım hatası).
- L02_S00 açıklaması: "hep faz kablosunu keser" → "faz kablosunu kesmelidir" (yanlış bağlanmış tesisatlar var; asıl öğretilecek uyarı bu).
- L01_S01: Akış görselinde "Geri" öğesi ikinci satıra düşmüş, ok boşlukta asılı kalıyor. Öğeler tek satıra sığmalı ya da halka biçiminde çizilmeli.
- L00_S00, L00_S02, L00_S04, L03_S00–S05 ve L04 kartları: Görsel kutu ekranın üst üçte birini kaplıyor, ekranın yarısından fazlası boş beyaz. Emoji ve kutulu karşılaştırma, devre konusu için çok zayıf bir görsel.
- L03_S04, L03_S06: Slider varsayılan olarak en sağda (500 Ω / 30 A); çubuk dolu göründüğü için cevap verilmiş izlenimi oluşuyor. Ortadan başlasın.
- L00_S03, L01_S05, L04_S02: "Yanlış deneme" ekranı ilkiyle aynı; seçim ya da geri bildirim görünmüyor. Bu ekran görüntüsü botun yanlışlıkla bir şey yakalamamasından olabilir, ama kontrol edilmeli.

## En iyi anlar
- L00_S05 "Arkadaşının devresi": hazır, bozuk bir devre, "Kısa devre! Pil ısınıyor." uyarısı ve Sil aracıyla hata ayıklama. Kursun gerçek beceriye en yakın anı; bu biçim çoğaltılmalı.
- L02_S01–S02: Seri anahtar = VE, paralel anahtar = VEYA fikrinin elle kurularak bulunması ve pres ile araba kapısı gibi gerçek bağlamlar. Doğru bir "vay be" tohumu.
- L04_S01–S02: Sigortanın insanı korumadığı, 50 mA'in 16 A'lik sigortayı attırmadığı bilgisi. Çoğu insanın bilmediği, hayat kurtaran bir fark.

## Bu kurs nasıl harika olur?
- Yapı: "Oyuncak devre → evin tesisatı → hobi elektroniği" şeklinde üç perde ve 8–10 ders. Her perdenin kendi sahnesi olsun: masa üstü deney tahtası (breadboard), bir evin kesit planı (pano, prizler, lambalar), Arduino tarzı bir proje kutusu.
- Merkez simülasyon: canlı akım tahtası. Kablolarda akan noktaların hızı akımla, ampulün parlaklığı güçle değişsin, aşırı akımda kablo kızarıp dumanlansın, LED "pat" diye yansın (ses ve titreşim ile). Her yerleştirmede anlık tepki gelsin, "Devreyi dene" düğmesine gerek kalmasın. Arıza bulma görevleri en az yapım görevleri kadar olsun.
- Ev perdesi: sürükle-bırak mutfak ve pano. Cihazları prizlere tak, hat akımı canlı yükselsin, sigorta atsın; kaçak akım rölesi testi, ıslak el senaryosu, kWh sayacının dönüşü, "bu ay faturada ısıtıcı kaç TL tuttu?" hesabı. Vavien anahtar bulmacası (iki ayrı yerden tek lamba) kesinlikle olsun.
- Hobi perdesi: renk koduyla direnç okuma oyunu, LED rengine göre direnç seçimi, 9 V pil ile 4×AA pil arasında mAh karşılaştırması, USB adaptör etiketinden telefonun kaç saatte dolacağını tahmin. Bu dersler multimetreyle ölçme diliyle bağlansın.
- "Vay be" içerik: elektronların aslında saniyede milimetreler hızla ilerlemesi (sürüklenme hızı) ama lambanın anında yanması; kuşun telde neden ölmediği; Edison ile Tesla'nın AC/DC kavgası ve 220 V ile 110 V'un kökeni; insanı öldürenin gerilim değil akım olması ve kuru deri ile ıslak deri direnci arasındaki yaklaşık yüz katlık fark (bu değer doğrulanmalı).
