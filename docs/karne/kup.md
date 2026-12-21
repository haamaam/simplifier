# Rubik küp (kup)
Puanlar (1–10): Gerçek beceri 6 · Derinlik 3 · Görsel ve his 4 · Doğruluk ve dil 5 · Genel 5
Karar: derinleştir (çevrilebilen sanal küp doğru bir temel ve gerçek bir beceriye götürüyor, ama her alıştırma "çiplerdeki algoritmayı kopyala"ya iniyor, iki talimat yanlış, hiç gerçek karışık küp yok ve konunun "vay be" tarafı neredeyse sıfır)

## Acemi gözüyle
- L00_S04 ve L01_S02: daha ikinci derste talimat yanlış (aşağıda Hatalar). Acemi metnin dediğini yapıyor, küp çözülmüyor, suçu kendinde arıyor. Kursun en kritik güven anında güveni kırıyor.
- L00_S00, L00_S01, L00_S03: küçük "Alttan, arkadan" çizimi çok küçük, üst yüzüne "L" yazıyor (sol yüz yukarıda gibi duruyor); acemi bu çizimi okuyamıyor. "Büyük çizim üstten-önden-sağdan..." açıklaması (L00_S01) bir resmi tarif eden düz metin; çizimin üstünde ok ya da vurgu yok. Küpü parmakla döndürüp arkasına bakma yok, sadece y düğmesi var.
- L02_S03, L03_S01–S04, L04_S01–S02, L05_S01–S04, L06_S01–S02, L07_S01–S02, L08_S01, L08_S03: algoritma sağ üstte çip olarak duruyor, ipucu da sırayı tek tek söylüyor. Acemi düşünmeden sırayla düğmelere basıyor; ne olduğunu görmeden geçiyor. "Gördüm, tanıdım, karar verdim" anı yok.
- L01_S03: 24 kez düğmeye bas. Telefonda R U R' U' parmak hafızası oluşmaz (gerçek küpte bilek ve işaret parmağıyla yapılır); bu adım sıkıcı bir tıklama maratonu.
- Bütün cube adımlarında ikinci ekran ilkiyle aynı: "Hamle yap" düğmesi gri ve hiçbir geri bildirim yok. Yanlış hamle yapınca ne olduğunu söyleyen bir ses, titreşim ya da "bu hamle beyaz artıyı bozdu" uyarısı yok. "Hamle yap" etiketinin ne işe yaradığı da anlaşılmıyor.
- L09_S01 → L09_S02: önce sırayı soruyor, sonra aynı sırayı bilgi kartı olarak gösteriyor. Sıra ters; ayrıca L09_S02 dokuz dersin sonunda yeni hiçbir şey söylemiyor.

## Uzman gözüyle
- Kursta bir kez bile gerçekten karışık küp yok. Her durum çözülmüş küpe tek bir algoritmanın tersi uygulanarak kurulmuş; L09_S00 bile "alt iki katman bitmiş" hâlden başlıyor. Açıklamada "her adımda gerçek bir karışık küp seni bekliyor" deniyor; bu doğru değil. Rastgele karıştırmadan baştan sona bir çözüm, kursun varlık sebebi olmalıydı.
- Beyaz artı ve beyaz köşelerde gerçek hayatta en çok takılınan durumlar eksik: orta katmandaki beyaz kenar, alt katmanda ters duran ya da yanlış yerdeki beyaz kenar, alt katmanda yanlış yuvadaki köşe. Acemiler genelde artıya "papatya" (sarı merkezin çevresine dört beyaz kenar) ile başlar; bu da yok. L02_S04'teki "artıyı bitir" üç kez aynı kolay durum (beyaz üstte, F2).
- Hiçbir şeyin neden çalıştığı anlatılmıyor. R U R' U' neden alt katmanı bozmadan köşe döndürüyor, R' D' R D neden sonunda alt katmanı geri getiriyor (6 tekrarda kimlik), "kur, yap, geri al" (konjugat) ve komütatör fikri hiç yok. Bunlar keen amatöre "vay be" anını verecek tek şey; L01_S02'nin ex'i ("algoritmalar bir şeyi bozar, başka bir şeyi düzeltir") buna değiniyor ama iş orada bitiyor.
- Sonraki basamak yok: parmak hareketleri (finger tricks), ileriye bakma (look-ahead), 2-look OLL/PLL, F2L sezgisi, CFOP/Roux gibi yöntemlerin ne olduğu. Kurs "yeni başlayan yöntemi"nde bitiyor; 8–12. derslerde keen amatöre bir şey kalmıyor.
- Kültür ve "vay be" içerik tamamen eksik: Ernő Rubik ve 1974 Budapeşte, 43 kentilyon durum, "Tanrı sayısı" 20 (2010'da bilgisayarla kanıtlandı), parçaları sökülüp rastgele takılan bir küpün yalnızca 1/12 ihtimalle çözülebilmesi, rekorlar, gözü kapalı ve tek elle çözüm, WCA karıştırma kuralları. Bunların hiçbiri yok.
- Küp mekaniği yok: merkezlerin neden yerinde durduğu (iç çekirdek), kenar ve köşelerin neden asla yer değiştiremediği. L00_S00 bunu bir cümleyle söylüyor ama göstermiyor.

## Yapay alıştırmalar
- L00_S02 (mcq): "Beyaz-kırmızı kenar nerede durur?" bilgi kartının bir cümlesini geri soruyor. Gerçeği: karışık küpte bir kenara dokun, sonra gideceği yere dokun.
- L01_S01 (mcq): "R U'yu nasıl geri alırsın?" sorusunu, hemen ardından gelen L01_S02 zaten sanal küpte yaptırıyor; çoktan seçmeli hâli gereksiz. Gerçeği: "Küp 3 hamleyle bozuldu, hangi hamlelerle?" diye küpe bakarak tahmin ettir.
- L01_S03 (24 düğme): telefonda düğmeye basarak parmak hafızası oluşmuyor. Gerçeği: 6 tekrarı otomatik oynat, her turda nelerin değiştiğini göster; parmak çalışmasını "gerçek küple yap, süreni gir" görevine taşı.
- L03_S01, L03_S02, L03_S04, L05_S01, L06_S01, L07_S01, L08_S01: durum hazır, algoritma ekranda çip olarak duruyor, dersin metni "şunu yap" diyor. Bu bir tanıma becerisi değil, düğmeleri kopyalama. Gerçeği: çipleri gizle; önce "bu durumda hangi algoritma, kaç kez, küpü nasıl tutarsın?" kararını ver, sonra uygula. Yanlış tutuşta (L şekli yanlış köşede, eşleşen kenarlar önde) algoritmanın neyi bozduğunu göster.
- L06_S03, L07_S03, L08_S02, L09_S01 (mcq): doğru şık her seferinde en uzun ve en ayrıntılı şık; dikkatli okuyan düşünmeden bulur. L07_S03'teki "hiçbir köşe yerinde değil" durumu sorulup hiç küpte çözdürülmüyor. Gerçeği: o durumu sanal küpte ver.
- L09_S03 (tf): tek bir doğru-yanlış ifadesi, bilgi değil tahmin; cevabın kesin olduğu da tartışmalı. Gerçeği: kendi süreni ölç ve kaydet; bir hafta sonra yeniden ölçünce grafiğini göster.

## Hatalar
- **L00_S04 ipucu yanlış.** Karıştırma `F U'`, çözüm `U F'`. İpucu "önce ön yüz, sonra üst" diyor; doğrusu "önce üst (U), sonra ön (F')". Ders tam da "son yapılan önce geri alınır" kuralını öğretirken kuralı çiğniyor.
- **L01_S02 metni ve açıklaması yanlış.** Ekranda "Küp üç hamleyle bozuldu: R, U, F" yazıyor, ex de çözümü "F' U' R'" veriyor. Oysa gerçek karıştırma `F' U' R'`, çözüm `R U F`. Metni izleyen kullanıcı F' U' R' yapıyor ve küp çözülmüyor. Düzeltme: metne "F', U', R'" yaz, ex'e "R U F" yaz (ya da setup'ı `R U F` yapıp çözümü `F' U' R'` bırak).
- L08_S02 ex: "Küpü bütün olarak çevirmek (y) her şeyi bozar." L01_S00 ise "y bütün küpü çevirir, hiçbir şeyi bozmaz" diyor; ikisi çelişiyor. Doğrusu: "y yapınca sağ öndeki köşe değişir ve yarım kalan köşenin alt katmanı geri gelmez." Yanlış şık da (küpü çevirip başka köşeye geçmek) U ile geçmekten ayrı tutulmalı.
- L07_S01 ve L07_S02: "diğer üçü dönüyor", "üç köşe öteki yöne dönmeli". Bir sonraki ders "dönük köşe"yi yön (oryantasyon) anlamında kullanıyor; burada kastedilen yer değiştirme. Düzeltme: "diğer üçü sırayla yer değiştirmeli", "üç köşe ters sırada yer değiştirmeli".
- L05_S03 ipucu: "U ile çevir" diyor, ama L zaten sol arkada (çözümde U yok). Ya durumu döndür ya da ipucunu "L zaten sol arkada mı? Değilse U ile çevir" yap.
- L05_S01/S02: "yatay" ve "dik" çizgi, çapraz açıyla çizilmiş üst yüzde ayırt edilemiyor. Üst yüzü düz kare olarak gösteren bir çizim (OLL şeması) ekle ya da "önden sağa uzanan" gibi küpe göre tarif et.
- L09_S03: "bir haftalık pratikle 2 dakikanın altına iner" ifadesi kesin doğru diye işaretlenmiş; kişiden kişiye çok değişir, tek bir doğru cevabı yok (emin değilim, ama çoğu acemi için iddialı). ex'teki "hepsi bu katman mantığıyla başladı" da fazla genel; Roux gibi blok kurma yöntemleriyle başlayanlar var. Kaldır ya da yumuşat.
- L02_S04: karıştırmada y' olduğu için ön yüz mavi oluyor; L00_S00'da "yeşil önde" kuralı öğretilmişti. Acemi küpün döndürüldüğünü fark etmiyor. Ya y'yi karıştırmadan çıkar ya da "küp döndürülmüş" diye belirt.
- Küçük arka çizim (tüm cube adımları): "L" etiketi üst yüzde duruyor, yazılar 6–7 px, okunmuyor. Daha büyük yap ya da dokununca büyüyen bir arka görünüm koy.
- L04_S00: iki algoritma küçük madde işaretli metinde ve araya "vs" konmuş; birbirine karşı seçenekmiş gibi duruyor. Her birini kendi T görseliyle (kenar sağa ya da sola kayarken) göster.
- Adım başlıkları tekrar ediyor: "Önce hizala" L02_S02 ve L04_S03'te aynı.
- L09_S00 ve L09_S04 dışında hiçbir adımda ses, titreşim ya da hamle animasyonu görünmüyor (JSON'da da yok).

## En iyi anlar
- Çevrilebilen sanal küp ve hedef denetimi (`goal: cross/f1/f2/ycross...`): dokunarak öğrenme fikri doğru ve gerçek beceriye aktarılıyor. Kursun omurgası bu olmalı.
- L08_S00, L08_S01 ve L08_S02: "alt katman bozulur, korkma, son köşede düzelir" uyarısı, acemilerin gerçekten en çok bıraktığı yeri hedefliyor. Uygulayıcının bileceği türden bir bilgi.
- L01_S00 ve L01_S02'deki "ters sırayla, ters yönde" fikri (hatası düzeltilirse) algoritmaları anlamanın doğru giriş kapısı.

## Bu kurs nasıl harika olur?
- **Yapı:** ders başına bir katman değil, "karışık küp → kendin çöz" döngüsü. Her ders, gerçekten rastgele (WCA tarzı) karıştırılmış bir küpün o aşamasıyla başlasın. Algoritma çipi ilk denemede görünsün, sonra kaybolsun; son derste baştan sona ipucusuz tam çözüm ve süre yapılsın. Mission, sanal küpteki süreyle gerçek küpteki süreyi karşılaştırsın.
- **Merkezdeki etkinlik "durumu tanı":** küp gösterilsin, kullanıcı önce durumu seçsin (nokta, L, çizgi; sağa ya da sola T; hangi köşe yerinde), küpü doğru tutsun (U ile), sonra algoritmayı yapsın. Yanlış tutuşta algoritma oynasın ve neyi bozduğu kırmızıyla vurgulansın. Tanımak, ezberlemekten önemli bir beceri.
- **"Neden çalışıyor" dersi (keen amatör için):** R' D' R D hamlesini 6 kez yapınca küpün başa döndüğünü canlı göster (her turda takip edilen köşe parlasın). Ardından "kur, yap, geri al" (konjugat) ve komütatör fikrini öğret ve kullanıcıya kendi köşe çevirme hamlesini buldur. Sonra 2-look OLL/PLL ve sezgisel F2L'ye bir köprü ders ekle.
- **Görsel ve his:** küpü parmakla sürükleyerek çevirme, katman dönüş animasyonu ve tık sesi, doğru hamlede hafif titreşim, üst yüz için düz OLL şeması, kursun kendi kimliği (örneğin 80'lerin kutu ambalajı tasarımı).
- **"Vay be" kartları (her biri bir etkileşimle):** 43 kentilyon durum (her saniye bir durum deneseydin...), Tanrı sayısı 20, parçaları sökülüp takılan küpün 1/12 ihtimalle çözülebilmesi (küçük bir "parçayı ters tak, çözülmez" simülasyonu), Rubik'in 1974'te öğrencilerine uzay geometrisi göstermek için yaptığı model ve kendi icadını çözmesinin aylar sürmesi, güncel 3x3 rekorunun 3–4 saniye civarında olması (yazmadan önce son rekoru doğrula), gözü kapalı çözümün nasıl ezberlendiği.
