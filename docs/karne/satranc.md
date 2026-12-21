# Satranç: taşlardan taktiğe (satranc)
Puanlar (1–10): Gerçek beceri 6 · Derinlik 3 · Görsel ve his 4 · Doğruluk ve dil 4 · Genel 5
Karar: derinleştir. Gerçek tahta ve bilgisayara karşı mat alıştırmaları sağlam bir temel. Ama içerik bir kural kitapçığının ilk 20 sayfası kadar, bulmacalar çok kolay, en az bir bulmaca çözümsüz ve bilgi kartlarındaki oklar yanlış yerde.

## Acemi gözüyle
- **Oklar taşları göstermiyor (L00_S00, L00_S02, L02_S00, L02_S01, L02_S04, L05_S00).** "Kale a1'de" deniyor ama ok b3'ten başlıyor. Vezir d4'te, okların merkezi d5'te. Piyon e2'de, ok e3'ten e5'e çiziliyor. Rok okları 1. sıra yerine 3. sırada. Kuralı ilk kez gören biri kaleyi yanlış yerden yürüyor sanır. Kursun en zararlı hatası bu.
- **Taşlar öğretilmeden kullanılıyor.** L00_S03'te siyah atın tehdit ettiği karelerden kaçmam isteniyor ama at bir sonraki derste (L01) öğretiliyor. Metin de "at çevresindeki kareleri tehdit ediyor" diyor; at yanındaki kareleri değil, L karelerini tehdit eder. L01_S03'te piyonların çapraz tehdidi kullanılıyor ama piyon L02'de öğretiliyor.
- **Yanlış hamlede tahta hiçbir şey söylemiyor.** L00_S01, L04_S02, L07_S02 gibi bütün `chess` adımlarında yanlış denemeden sonraki ekran, açılış ekranıyla birebir aynı. Neden yanlış olduğunu gösteren bir ok ya da kısa not yok; `why` metni yalnız L04_S01, L08_S04 ve L10_S02'de var.
- **Cevap sorunun içinde.** L03_S03'te doğru şık "d5'teki kendi vezirine: c3'teki at ona saldırıyor" ve tahtadaki ok da aynı şeyi gösteriyor; düşünmeden seçilir. L03_S01 ve L08_S00'da da doğru şık en uzun ve en açıklayıcı olanı; şık uzunluğu cevabı ele veriyor.
- **Öğretmeden soruluyor.** L07_S00 "çatal" kelimesi hiç geçmeden çatal soruyor, sonra L07_S01 aynı konumu aynı cevapla oynatıyor (önce bilgiyi ver, sonra aynısını sor kalıbı). L08_S00 da "açmaz"ı tanımlamadan soruyor; terim ancak geri bildirimde öğreniliyor.
- **Ders 3–7 dakika** (home.png: "11 kısa ders, yaklaşık 58 dakika"). Hedef ders başına 8–12 dakika. Çoğu ders 4–5 adımda bitiyor, bir şey oturmadan ders kapanıyor.

## Uzman gözüyle
- **Kuralların yarısı eksik.** Geçerken alma (en passant) hiç yok; yeni başlayan biri internette ilk oyununda bununla karşılaşıp "hata var" der. Piyonun vezirden başka taşa terfisi, üç kez tekrar ve 50 hamle kuralı, dokunulan taşın oynanması kuralı, saat kullanımı da yok.
- **Oyun sonu tek bir ezberden ibaret.** Merdiven matı ve vezirle mat var. Ama oyuncuyu en çok geliştiren iki kavram yok: kare kuralı (piyon kaçar mı, kafadan hesap) ve muhalefet (şah + piyon karşı şah). L02_S03 "Siyah şah yetişebilecek mi?" diye soruyor ama piyon e7'de ve şah a3'te; tek dokunuşluk bir hamle, soru boşa gidiyor. Kare kuralını öğretmek için hazır duran bir yer.
- **Taktik listesi yüzeysel.** Çatal, açmaz, şiş ve açılan saldırı var. Savunmacıyı yok etme, saptırma, aşırı yüklenme, ara hamle ve X-ışını yok; kulüp oyuncusunun puan kazandığı motifler bunlar. Taktik sınavı (L09) da yeni bir şey sormuyor: L09_S00 aynı arka sıra matının (L04_S02) yeniden çizimi, L09_S03 ise korumasız bir veziri tek hamlede almak.
- **"Vay be" ve kültür yok.** Oyun bir kültür nesnesi ama kursta hiç tarih, insan ya da hikâye yok. Akla gelenler: vezirin neden "vezir" olduğu (Farsça ferz; eskiden çapraz yalnız bir kare giderdi, 15. yüzyılda bugünkü güçlü veziri doğuran "deli vezir" satrancı), Kasparov – Deep Blue (1997), Fischer – Spassky (1972), olası oyun sayısının evrendeki atom sayısını aşması (Shannon sayısı), at turu.
- **Fazla iddialı ve yuvarlak genellemeler.** "Bu tek alışkanlık, başlangıç seviyesindeki kayıpların yarısını önler" (L03_S03) diyor ama kaynağı yok. "Şah + vezir matının son resmi hep budur" (L04_S03) yanlış: vezir şahın yanına, kendi şahıyla korunarak da mat eder (örneğin Vg7#).
- **Açılış dersi bilgi kartı ağırlıklı.** L10 dört bilgi kartı ve bir görevden oluşuyor; açılış ilkeleri tahtada oynatılmıyor. Rakibin hatalı açılışını cezalandırmak (erken çıkan veziri kovalamak gibi) oynanarak öğretilebilirdi.

## Yapay alıştırmalar
- **L02_S03 (Piyon vezir olsun).** Tek hamle (e7–e8), karar yok, siyah şah çok uzakta. Gerçek alıştırma: piyon ve şah farklı yerlerde dursun, oyuncu kareyi kafada çizip "piyon kaçar mı?" diye karar versin, sonra bilgisayara karşı oynayarak görsün.
- **L00_S04, L01_S04, L02_S02 (kıpırdamayan piyonları toplamak).** Hareket ezberi için kabul edilebilir ama gerçek oyunda kıpırdamayan, korumasız piyon olmaz. Daha iyisi: piyonlar korunuyor olsun ve "yalnız korunmayanı al" kuralı aynı anda öğretilsin.
- **L07_S00 → L07_S01.** Aynı konum önce şıkla sorulup cevabı veriliyor, hemen ardından aynısı oynatılıyor. Gerçek alıştırma: önce çatalı tahtada göster, sonra oyuncu her seferinde farklı ve gizli bir çatalı kendi bulsun.
- **L08_S01 (Veziri çivile).** Sonunda tahtada şah karşı şah kalıyor; yani 5 verip 9 almanın oyunda bir anlamı kalmıyor, sonuç berabere. Gerçek alıştırma: piyonlar olan ve açmazdan sonra kazanılmış bir oyun sonuna geçilen bir konum.
- **L09_S03 (Son soru).** Vezir korumasız ve doğrudan kalenin hattında. Sınavın son sorusu olarak tek bakışlık. Gerçek alıştırma: iki hamlelik bir saptırma ya da savunmacıyı yok etme.
- **L03_S00 (kartlar).** Taş değerleri düz yazı olarak, tahtasız. Gerçek alıştırma: tahtada üç takas önerisi gelsin, oyuncu hangisinin kârlı olduğunu seçip oynasın.

## Hatalar
- **L09_S01: bulmaca çözümsüz.** FEN 4k3/8/8/4p3/8/3B1N2/8/4K3 b. Siyah e5–e4 oynarsa beyaz fil d3'ten e4'ü doğrudan alır (Fxe4) ve çatal hiç oluşmaz. Çözümdeki 2.Ad4 beyazın en iyi hamlesi değil; "bir hafif taş kazan" görevi yanlış. Düzeltme: e4 karesi korunsun (örneğin siyaha d5'te bir piyon ekle; bu durumda e4'ü d5 piyonu korur) ya da beyaz fil e4'ü görmeyen bir kareye konsun.
- **L08_S02, birinci madde: yanlış.** "Arkasında şah olan açmazdaki taş yasal olarak hiç oynayamaz: Doğru" denmiş. Mutlak açmazdaki kale, fil ya da vezir açmaz hattı boyunca oynayabilir, hatta açmaza alan taşı alabilir. Hiç oynayamayan yalnız at (ve çoğu durumda piyon). Bir önceki alıştırma (L08_S01) bunu kendisi gösteriyor: açmazdaki vezir Vxe1 oynuyor. Düzeltme: "Arkasında şah olan açmazdaki at hiç oynayamaz" ya da "...taş yalnız açmaz hattı üzerinde oynayabilir".
- **L08_S01 metni: yanlış.** "Vezir kıpırdayamasın" deniyor ama vezir e hattında kıpırdayabiliyor ve çözümde de kıpırdıyor. Düzeltme: "Veziri şahına çivile; kurtulmak için ancak kaleni alabilir."
- **L08_S04 açıklaması: dil yanlış.** "Siyahın filini almaya bile vakti olmadı" yazıyor, oysa siyahın fili yok. Düzeltme: "Siyahın fili almaya bile vakti olmadı."
- **L10_S01: anlam belirsiz.** "Satranç tarihinin en çok oynanan ikinci hamlesidir" cümlesi "en çok oynanan ikinci hamle" olarak da okunabilir. Düzeltme: "1.e4 e5'ten sonra en çok oynanan hamledir."
- **L04_S03: yanlış genelleme.** "Son resmi hep budur" denmiş. Düzeltme: "En sık görülen son resim budur."
- **L00_S03: yanlış ifade.** "Çevresindeki kareleri tehdit ediyor" denmiş; at yanındaki kareleri tehdit etmez. Düzeltme: "L çizerek gittiği kareleri tehdit ediyor." At dersi bu alıştırmadan önce gelmeli ya da burada fil yerine kale engel olmalı.
- **L02_S01: eksik bilgi.** "Son sıraya varınca vezire dönüşür" deniyor. Düzeltme: "...istediğin taşa, genelde vezire dönüşür." Geçerken alma da bu karta eklenmeli.
- **Görsel hata: oklar kayık (L00_S00, L00_S02, L02_S00, L02_S01, L02_S04, L05_S00).** Bilgi kartlarındaki (w:chess) oklar taşın karesinden başlamıyor; bir iki sıra yukarı, bazen bir sütun sağa kaymış. L02_S04'te şah ve kale okları üst üste binip tek bir çift başlı oka dönüşüyor. `chessq` ekranlarında (L03_S01, L08_S00) oklar doğru; demek ki hata bilgi kartı tahtasının koordinat hesabında.
- **Düzen hatası: şık kesiliyor (L03_S03, L07_S00, L10_S01).** Şıklar tahtanın hemen altına yapışıyor. L03_S03'te üçüncü şık kesik ("…c3'teki at ona" ile bitiyor), kaydırmadan okunmuyor. Geri bildirim paneli de şıkların üstünü kapatıyor.
- **Dil: "Az kaldı!" yanıltıcı (bütün chessq ekranları).** Açıkça yanlış bir şık seçilse de (örneğin "h4" ya da "Vezir h5") başlık "Az kaldı!" diyor. Düzeltme: "Doğrusu: …" ya da "Olmadı. Doğrusu: …".
- **L09_S00: başlık ile görev uyuşmuyor.** Başlık "Hangi taktik?" ama oyuncudan taktiğin adı hiç istenmiyor; görev yalnız mat etmek. Düzeltme: başlığı "Beyaz kazanır" yap ya da çözümden sonra taktiğin adını seçtir.

## En iyi anlar
- **L06_S03 (Bilgisayara karşı, 12 hamlede vezirle mat) ve L05_S03 (8 hamlede merdiven).** Rakip gerçekten kaçıyor ve bu beceri doğrudan gerçek oyuna aktarılıyor. Kursun darbuka kursuna en yakın anları bunlar.
- **L10_S02 (Çoban matı) ve L04_S01 (Doğru kaçış).** Tipik yanlış hamleye özel `why` açıklaması var ("At f6 veziri kovalıyor ama f7'yi korumuyor…"). Bütün `chess` adımlarına yayılmalı.
- **L03_S02 ve L10_S03.** "Korumasız taş var mı?" ve "Rakibim ne tehdit ediyor?" alışkanlıkları gerçekten oyun kazandırır; L10_S05'teki görev de bunları gerçek bir oyuna taşıyor.

## Bu kurs nasıl harika olur?
- **Yapı: "oyna, kaybet, düzelt" döngüsü.** Her bölüm küçük bir mini oyunla bitsin: yalnız piyonlar (piyon savaşı), sonra piyonlar ve atlar, sonra tam oyun. Bilgisayar seviyesi bölümden bölüme artsın. Kural kartları en aza insin, kural oynarken çıksın (geçerken alma, rok hakkının kaybı gibi). Dersler 8–12 dakikaya, 8–12 adıma çıksın.
- **Ana etkinlik: göz taraması.** Her konumda oyuncu önce rakibin tehdit ettiği karelere, sonra kendi korumasız taşlarına dokunsun, ancak ondan sonra hamle yapabilsin. L10_S03'teki kontrol listesi bir kart değil, oyunun mekaniği olsun. Hız turu: 60 saniyede kaç korumasız taş bulabilirsin.
- **Oyun sonu bölümü.** Kare kuralı (kare tahtada çizilsin, piyonla şah yarışı canlandırılsın), muhalefet, Lucena köprüsü. Bunlar uzmana bile "vay be" dedirtir ve her oyunda işe yarar.
- **Sahne ve his.** Taş alınınca ses ve titreşim; şah çekilince kırmızı titreme; mat olunca şahın devrilme animasyonu. Bölüm aralarında tarih sahneleri: Hint çaturangası, İran şatrancı ve "şah mat" sözünün kökü ("şah öldü" ya da "şah çaresiz" diye çevrilir; köken tartışmalı), Osmanlı'da satranç, Fischer–Spassky ve Kasparov–Deep Blue. Her sahnede o maçtan oynanabilir tek bir kritik konum olsun.
- **Usta oyunlarından gerçek bulmacalar.** Ölümsüz Oyun (Anderssen, 1851), Opera Oyunu (Morphy, 1858) ve Légal tuzağı. Oyuncu kritik hamleyi kendisi bulsun, ardından oyunun hikâyesi anlatılsın. Kurgu konumlar yerine gerçek oyunlar hem derinlik hem kimlik kazandırır.
