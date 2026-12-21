# Hafıza: liste, sayı, isim (hafiza)
Puanlar (1–10): Gerçek beceri 6 · Derinlik 4 · Görsel ve his 4 · Doğruluk ve dil 6 · Genel 5
Karar: derinleştir (iskelet doğru, gerçekten ezberletiyor; ama ölçüm hileli, saray "senin" sarayın değil, uzman içeriği ve kült hikâyeler yok, görseller boş)

## Acemi gözüyle
- Kurs gerçekten "yaptırıyor": liste izle-seç (L00_S02, L02_S03), numara yaz (L01_S01–S02), sarayda yürü (L04_S01), yüz-isim (L08_S01). Darbuka modeline en yakın kurslardan biri. Ama her alıştırmadan önce/sonra gelen MCQ'lar (L01_S03, L02_S02, L03_S02, L04_S02, L07_S01, L09_S02, L10_S02) doğru cevabı en uzun şık olan, düşünmeden tıklanan sorular; ritmi öldürüyor.
- Bilgi kartlarının hepsi ekranın üst üçte birinde bitiyor, alt yarı bomboş (L00_S00, L00_S01, L05_S01, L06_S00, L09_S03, L10_S00). Tek bir emoji ve bir cümle: "boring" şikâyetinin ta kendisi.
- L04_S01 "Altı durak": örnek evde duraklar sadece numaralı daireler; "Ayakkabılık", "Askılık" ekranda yok, boş odalarda halkalar var. Yer yönteminin özü durağı canlı görmek; acemi neyle sahne kuracağını bilemiyor. Ayrıca 6 duraklık alıştırmada 10 duraklık harita çiziliyor, 7–10 boşta.
- L05_S00 "kendi evinde 10 durak seç" diyor, hemen ardından L05_S02 yine aynı örnek evi kullanıyor. "Kendi sarayın" dersinde kendi sarayını hiç girmiyorsun; ders başlığı boşa düşüyor.
- L03_S00 "listeyi reyon sırasına diz" öğretiyor, L03_S01 eşyaları rastgele sırada 4'er saniye gösteriyor (ilk eşya Çay). Öğretilen şey alıştırmada yapılamıyor. İpucu da "süt ekmeğin üstüne dökülüyor" diyor ama listede süt/ekmek olmayabilir.
- L10_S01 son ölçüm: 12 eşya, 3 saniye, ipucu "kapıda, ayakkabılıkta…" ama saray 10 duraklı; 3 saniyede acemi sahne kuramaz. Kursun büyük "önce/sonra" anı büyük ihtimalle zayıf bir farkla ya da hiç farksız bitiyor.

## Uzman gözüyle
- Ölçüm tanıma (recognition) ölçüyor, hatırlama (recall) değil: 12 eşya + ~10 çeldiricili ızgaradan seçmek serbest hatırlamadan çok daha kolay. L00_S00'daki "12'den 5–7" serbest hatırlama rakamı bu teste uymuyor; başlangıç puanı tavana yakın çıkar, teknik farkı görünmez. Üstelik `memory.js` son ölçümde başarısız olursan "yeni listeyle tekrar dene" diyor ve karşılaştırmayı ancak geçince gösteriyor; "fark teknikte" iddiası tekrar denemeyle şişiyor.
- Sayı-şekil sistemi (L06) acemi aracı. Gerçek pratisyenin öğrettiği şey Major sistemi (rakam → ünsüz ses, 00–99 arası 100 resim) ve resimleri saray duraklarına koymak. Kursun yöntemiyle "27 = kuğu bumerang fırlatıyor" sahnesi 27 ile 72'yi ayırt etmiyor; 4 haneli PIN'i "tek sahne" yapmak (L06_S05) sırayı kaybettirir. Sıra sorunu hiç konuşulmuyor.
- İsimler (L08) yalnızca anlamlı Türkçe isimlerle (Deniz, Kaya, Ece) çalıştırılıyor; zor olan anlamsız/yabancı isimler (Mert örneği sadece kartta) hiç pratik edilmiyor. Sınav 4 şıklı seçme; gerçek hayatta şık yok, ismi sen üretirsin. Yüzler rastgele üretilmiş ve arka plan rengi farklı; isim yüze değil renge bağlanabiliyor.
- Eksik derinlik: Simonides'in çöken ziyafet salonu (yer yönteminin kuruluş hikâyesi), Ad Herennium'un "imagines agentes" kuralı, Matteo Ricci'nin Çin'deki hafıza sarayı, Şereşevski, Joshua Foer'in bir yılda ABD şampiyonu olması, Dresler 2017 (40 gün loci eğitimiyle sıradan insanların 26'dan ~62 kelimeye çıkması ve beyin bağlantılarının şampiyonlara benzemesi), kart ezberinde 12–13 saniyelik dünya rekoru, PAO sistemi. "Vay be" anı yok; L02_S00'daki "52 kart, 1 dakikadan kısa" rekoru küçümsüyor.
- Unutma eğrisi (L09_S00) Ebbinghaus'un "tasarruf" (yeniden öğrenme kolaylığı) yüzdelerini, anlamsız hecelerde, "hatırlanan oran" gibi sunuyor. Anlamlı malzeme çok daha yavaş unutulur. L09_S01 simülasyonu ise tekrarsız eğriyi iki günde %0'a indiriyor; az önceki kartın "6 gün sonra %25"iyle çelişiyor.
- Bölüm 5 hafıza tekniklerinden "sınav çalışması"na kayıyor (aralıklı tekrar, geri çağırma). Bunlar değerli ama palas/numara becerisine bağlanmıyor: "sarayını 1-3-7 gün sonra yeniden yürü" gibi bir alıştırma yok.

## Yapay alıştırmalar
- L01_S03 (IBAN MCQ): doğru cevap hem en uzun hem tek mantıklı şık. Gerçeği: ekranda 26 karakterlik bir IBAN göster, sesli okuma yerine kullanıcı grupları dörderli yazarak not alsın, bir rakamı yanlış duyulmuş hâliyle kontrol etsin.
- L02_S02 (Anahtar → Karpuz): "hangisi daha akılda kalıcı" sorusu cevabı kartta zaten öğretilmiş şeyi soruyor. Gerçeği: iki eşya göster, kullanıcı 4 sahne parçasından (abartı / hareket / ses / saçma) kendi sahnesini kursun, 2 dakika sonra sorulsun.
- L03_S02 (7. halka kopunca ne olur): bilgi yoklaması. Gerçeği: zincir listesinde bilerek bir halkayı kısa göster, kullanıcı kopmayı kendisi yaşasın, sonra aynı liste sarayda.
- L04_S02 (durak seçimi MCQ): cevap bariz. Gerçeği: kullanıcının yazdığı 10 durağı kontrol eden bir adım ("iki dolap kapağı benzer, birini değiştir").
- L06_S02 / L06_S04 (eşleştirme): etiketin içinde kelime yazıyor ("🪝 kanca"), az önce görülen tabloya bakmadan bile emoji eşlemesi; ikinci ekranda yalnızca 5 eşleme. Gerçeği: rakam yanıp söner, kullanıcı resmi zamanlı seçer (hız kazanımı), sonra resimden rakama ters yönde.
- L07_S01 (18 Mart MCQ): "rakamları toplarım: 9" saçma çeldirici; ayrıca ay (Mart) sisteme hiç girmiyor. Gerçeği: 3 arkadaşın doğum günü göster, kullanıcı ay için de resim (Mart = 3 = dudak) kursun, sonra tarihleri yazsın.
- L07_S03, L09_S04 (doğru/yanlış): "doğum yılını şifre yapmak iyi fikir mi" herkesin bildiği şey (not #1–2 ölçütüne takılır).
- L10_S02 (teknikleri unutmamak MCQ): bariz. Yerine son ölçümü 1 gün sonra açılan gecikmeli bir test yapmak gerçek kalıcılığı ölçer.
- L08_S01 / L08_S03 (yüzler): 4 şıktan seçme. Gerçeği: ismi klavyeyle yaz, ya da yüzler bir "parti sahnesi"nde tekrar karışık sırayla ve konuşma cümlesi içinde gelsin.

## Hatalar
- L09_S00: Ebbinghaus yüzdeleri tasarruf skoru, hatırlama oranı değil; "bir günde yarıdan fazlası gider" anlamsız heceler için. Düzelt: "anlamsız heceleri yeniden öğrenme kolaylığı…" ya da grafiği "anlamsız heceler" diye etiketle.
- L09_S01: simülasyon tekrarsız eğriyi ~2 günde %0'a indiriyor (S0=1,2 gün), L09_S00'daki "6 gün sonra %25" ile çelişiyor. Başlangıç kararlılığını büyüt ya da kartın rakamlarını modelle uyumlu yap.
- L09_S03: zaman çizelgesi "2. gün / 1 hafta / 1 ay", kursun kendi kuralı (review, L09_S01) "1, 3, 7, 15". Tek takvime indir.
- L00_S00 + L00_S02: "12'den 5–7" serbest hatırlama rakamı, ızgaradan tanıma testine uygulanıyor; "çoğu kişi 5 ile 8 arasında kalır" (ex) bu test için büyük ihtimalle yanlış (tanımada çok daha yüksek çıkar). Ya testi yazarak hatırlamaya çevir ya da rakamı kaldır.
- L10_S01: ipucu "kapıda, ayakkabılıkta, askılıkta…" ama 12 eşya, sarayda 10 durak var. Ya listeyi 10 yap ya da iki eşyayı bir durağa koymayı öğret.
- L01_S02: ipucu sabit "sıfır beş yüz otuz iki, dört yüz on sekiz…" ama gösterilen numara 0579 753 45 66. İpucunu gösterilen numaradan üret ya da genelleştir.
- L03_S01: ipucu "süt ekmeğin üstüne dökülüyor" rastgele listeyle eşleşmiyor (ekranda ilk eşya Çay). Ayrıca reyon sırası tekniği uygulanamıyor; listeyi önce toplu göster, kullanıcı sıralasın.
- L08_S03: Ece (kadın ismi) yüzünde bıyık çıkmış; yüz üreticisi isimden bağımsız bıyık/sakal ekliyor. İsimlere cinsiyet ekle ya da bıyık/sakalı erkek isimlerine sınırla.
- L01_S03: Türk IBAN'ı 26 karakter ama 2'si harf (TR); "26 haneli" yerine "26 karakterlik".
- L07_S00: 4-3-2-2 gruplu numarada son "95" grubu alt satıra kayıyor (0551 193 56 / 95). Rakam boyutunu küçült ya da grupları tek satıra sığdır.
- L06_S03 ve L05_S00: "flow" görseli satır sonunda boşa işaret eden ok bırakıyor, üçüncü öğe alta kayıyor ("27 → kuğu+bumerang →" sonra boşluk; "… →" sonra "Yatak" alt satırda). Dikey akışa çevir.
- L04_S01: altı duraklı alıştırmada 10 duraklı plan; kullanılmayan 7–10 kaldırılsın. Durakların hiçbirinde eşya çizimi yok.
- L02_S00: başlık "Şampiyonların sırrı teknik" bozuk okunuyor; "Şampiyonların sırrı: teknik". Görseldeki joker emojisi "52 kart" için yanlış simge (joker destede sayılmaz).
- L06_S04: soru metni yalnızca "Devamı."; "5–9'u resmiyle eşleştir" yaz.
- Mlist ekranlarında "12 şey" (L00_S02, L03_S01, L10_S01) ama kartlarda "12 eşya"; tutarlı yap.

## En iyi anlar
- Gerçek ölçüm-teknik-ölçüm kurgusu ve L01_S01 → L01_S02 kıyası: aynı süre, aynı uzunluk, gruplamanın farkını kullanıcı kendi elinde hissediyor. Kursun en iyi "yaparak öğren" anı.
- L04_S01 / L05_S02 saray yürüyüşü: kendi hızında yerleştir, sonra durak durak geri yürü. Doğru mekanik; sadece görselleştirilmesi zayıf.
- L09_S01 tekrar planlayıcısı: günlere dokunup eğrinin değişmesini izlemek tam istenen "sistemi oynayarak neden-sonuç" türü. Model düzeltilirse kalmalı.

## Bu kurs nasıl harika olur?
- Yapı: "Bir hafıza sporcusunun 6 haftası" gibi bir yol. Başta gerçek serbest hatırlama testi (yazarak). Ortada her bölüm bir yarışma disiplini (kelime listesi, sayı, isim-yüz, kart). Sonda 24 saat sonra açılan gecikmeli test ve kişisel grafik ("26 → 62", Dresler çalışmasıyla karşılaştırma).
- Merkez aktivite: kullanıcının KENDİ sarayı. L05'te kullanıcı evinin 10 durağını yazar ya da ikonlardan seçer, bu duraklar kursun geri kalanında (market, numara, isim, son ölçüm) hep kullanılır. Kurs ilerledikçe saray 20–30 durağa büyür (ev + iş yolu).
- Sahneler: illüstre, odaları eşyalarıyla çizilmiş bir ev. Eşya durağa konunca küçük animasyon (karpuz ayakkabılıktan fışkırır), dokunuşta ses ve titreşim. Geri yürürken durak kararıp aydınlanıyor. Yüz-isim için kalabalık bir parti sahnesi; kişiler 10 dakika sonra karışık sırayla geri gelir.
- Sayılar: sayı-şekli giriş olarak tut, ardından Türkçe Major sistemi (0=s/z, 1=t/d, 2=n, 3=m, 4=r, 5=l, 6=ş/c, 7=k/g, 8=f/v, 9=p/b) ve 00–99 arası hazır resim kartları. Hız alıştırması: rakam çifti yanıp söner, resmi 2 saniyede seç; resmi saray durağına koy, telefon/IBAN/plaka gerçek akışla ezberlensin.
- "Vay be" içerik: Simonides ve çöken salon (yöntemin doğuşu, kült hikâye), Ad Herennium'un 2.000 yıllık "hareketli, çirkin, komik resim" kuralı, Ricci'nin Ming sarayına sunduğu hafıza sarayı, Aborijin şarkı yolları, Şereşevski'nin unutamama derdi, Foer'in sıradan gazeteciyken şampiyon olması, 12 saniyede deste rekoru. Her biri bir tekniğin girişine bağlı olsun, trivia kartı olarak değil.
