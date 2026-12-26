# Tam denetim (26 Aralık 2026'da başladı)

Kullanıcı sayfa sayfa hata bildirmek istemiyor. Her kursun bütün yazısı baştan sona okunur, resimli sayfalarına bakılır, bulunan hata üretici dosyada düzeltilir.

Her sayfada sorulanlar:
1. Sayılan şeyler tam mı? (Haliç'te dört köprü varken biri anlatılmıştı.) Değilse “en çok kullanılanlar” gibi bir söz var mı?
2. İlk kez geçen yer, terim, birim, kişi açıklandı mı? Yerse haritada işaretli mi?
3. Resim cümlede söyleneni mi gösteriyor?
4. Sorunun cevabı daha önce öğretildi mi? Tek doğru cevap mı var? Soru gerekli mi?
5. Bilgi doğru mu, önceki sayfayla çelişiyor mu?
6. Cümle bir şey söylüyor mu, yoksa boş mu?

Metin dökümü: `python -X utf8 tests/metin.py <kurs>`

| Kurs | Durum | Bulunan ve düzeltilen |
|---|---|---|
| istanbul-kulturu | metin okundu | Haliç’te dört köprü; ada sayısı, M2 durak sayısı söylendi; Orient Express, “üç büyükler” açıklandı; dikilitaşın yaşı düzeldi |
| navigasyonsuz-istanbul | metin okundu | not #15; sınav haritalarında başlangıç noktası işaretli |
| kurtulus-cumhuriyet | metin okundu | “İtilaf” yerine kursun kendi terimi |
| ev-tamiri | metin okundu | duvar türleri “en sık dördü” oldu |
| ahsap-isleri | metin okundu | hata bulunmadı |
| araba-bakimi | metin okundu | hata bulunmadı |
| araba-dili | metin okundu | crossover, hafif ticari, yarı otomatik, e-CVT, LPG eklendi |
| direksiyon | metin okundu | hata bulunmadı |
| drift | metin okundu | debriyaj vurma eklendi |
| topraksiz-tarim | metin okundu | gel-git, aeroponik, kule, akuaponik eklendi |
| iskambil | metin okundu | hata bulunmadı |
| fotograf | metin okundu | hata bulunmadı |
| kahve | metin okundu | arabika ve robusta, ülke, moka pot, AeroPress, soğuk demleme, hazır kahve, macchiato, cortado, mocha |
| ekmek | metin okundu | un ve maya türleri |
| ilk-yardim | metin okundu | iki yeni ders: kalp krizi, alerji şoku, zehirlenme, elektrik; kırık, kafa darbesi, sıcak çarpması, donma, ısırık |
| para | metin okundu | mevduat, fon, altın, döviz, hisse, ev kartları; kredi notu |
| elektrik | metin okundu | hata bulunmadı |
| istanbul-1453 | metin okundu | hata bulunmadı |
| roma-hayat | metin okundu | hata bulunmadı |
| kara-veba | metin okundu | hata bulunmadı |
| sanayi-neden | metin okundu | hata bulunmadı |
| buyuk-buhran | metin okundu | hata bulunmadı |
| almanya-1945 | metin okundu | hata bulunmadı |
| soguk-savas-tarihi | metin okundu | hata bulunmadı |
| cernobil-gecesi | metin okundu | hata bulunmadı |
| mimari-oku | metin okundu | zaman çizgisine 16. yüzyıl ve 1980 sonrası |
| film-cek | metin okundu | kamera hareketleri (çevirme, kaydırma, zoom, elde) |
| muzik-grubu | metin okundu | hata bulunmadı |
| elektronik-dj | metin okundu | hata bulunmadı |
| piyano | metin okundu | “herkes kullanır” yanlıştı; pentatonik adı |
| ritim | metin okundu | üçlü ölçü, vals |
| darbuka-ritim | metin okundu | çiftetelli, ayyub, şak, yuvarlama |
| nefes | metin okundu | burun mu ağız mı; kimler nefes tutmasın |
| gokyuzu | metin okundu | Merkür sayılmamıştı; sekiz evre adı, halkalı tutulma, ilkbahar ve sonbahar yıldızları, uzay istasyonu sorudan önce öğretiliyor, kayan yıldız, Samanyolu |
| hafiza | metin okundu | hikâye zinciri anlatılmadan soruluyordu; baş harf, ezgi |
| renk | metin okundu | tek renk ve üçlü uyum; tablonun adı |
| parfumler | metin okundu | limon kolonyası ve 80 derece |
| sabun | metin okundu | üç yapım yolu; badem ve iç yağı; pH iki yerde farklıydı |
| satranc | metin okundu | diziliş, hamle yazımı, beraberlik yolları, dört açılış |
| dama-turk | metin okundu | diziliş ve kazanma; “arka sıra” resimle çelişiyordu |
| tavla-oyna | metin okundu | diziliş, çift zar adları, hapis, gülbahar; hareket azaltma açıkken tahta çizilmiyordu |
| sudoku-teknik | metin okundu | üçlü, kılıçbalığı, değişik tahtalar |
| kup | metin okundu | 2×2 ve 4×4 |
| yelkenli | metin okundu | dar apaz, sekiz rüzgâr adı, ön yelken, mandar, camadan, koç boynuzu |
| yunan-oku | metin okundu | ΤΣ, ΤΖ, ΓΓ |

Fotoğraflar (26 Aralık 2026): 45 kursun bütün fotoğrafları cümleleriyle yan yana bakıldı. Düzelen: Bostancı iskelesi (cümleyle çelişiyordu, kalktı), Galatasaray Lisesi, Tünel, İnci Küpeli Kız.

Çizimler (26 Aralık 2026): anlatım sayfalarındaki 2.395 çizim tarandı, boş çizim yok (`python -X utf8 tests/cizimler.py <klasör>`). 42 kursun çizimlerine cümleleriyle birlikte tek tek bakıldı; İstanbul kursları ayrıca, Fotoğraf yalnız boşluk taramasıyla. Düzelen: tavlada tahtanın altında kalan olasılık yazısı, turnike çizimde dirseğe çok yakındı, Almanya, drift, ekmek, hafıza, yelkenli, ahşap ve buhran kurslarında üst üste binen yazılar.

Yapılmayan: alıştırmaların ve karar sayfalarının çizimlerine bu turda tek tek bakılmadı; bot hepsini oynuyor ama göze hitap eden kusuru görmez. Gerçek telefonda denenmedi.
