"""Araba alırken, 1. yarı: gitmeden önce, motor, yakıt türleri. Ömür rakamları kaba aralıktır; fiyatlar Aralık 2026 ilanları.
Kural kaynağı: Motorlu Kara Taşıtlarının Ticareti Hakkında Yönetmelik, 25/12/2026 değişikliğiyle (md. 16, 17, 18, 26)."""
from ortak import *
GRJ=dict(zf=ob('fon',240,145,z=-9,c='#e2e6ea'),zz=ob('zemin',240,246,z=-8,c='#9aa1a8'))
KGT=dict(zf=ob('fon',240,145,z=-9,c='#f1efe6'))
DMN=dict(zf=ob('fon',240,145,z=-9,c='#a9bac6'))
SOK=dict(zf=ob('fon',240,145,z=-9,c='#dbe6ea'),zz=ob('zemin',240,240,z=-8,c='#8f959c'))
def oto(x,y=238,tip='sedan',c='#3f78b8',/,s=1,**k): return ob('araba',x,y,tip=tip,c=c,s=s,**k)
def krt(b,l,x=240,y=145,/,**k): return ob('ekskart',x,y,b=b,l=l,**k)
def sil(par='',x=240,y=140,/,**k): return ob('ekssil',x,y,par=par,**k)
def kis(x,y=236,/,**k): return dict(kisi(x,y,**dict(dict(c='#2f6b8a'),**k)))
def dinle(h,*t): return dict(t='eksdinle',h=h,tur=[dict(hasta=q[0],b=q[1],o=q[2],ex=q[3],no=q[4]) for q in t])

OMR=[('buji',38,'60'),('triger',60,'60–120'),('debriyaj',92,'80–200'),('sübap l.',108,'150'),('motor',165,'300+')]
def omur(k): return {f'o{i}':cb(64+i*88,h,t,d if i==k else '',c='#c8573a' if i==k else '#b9bfc4',w=62) for i,(t,h,d) in enumerate(OMR)}
# ───────── 1
sen=D('sen','Önce sen: hangi araba sana uyar?',9,
 A('Araba değil, geçmiş alıyorsun',
  T('İkinci el arabada aynı model, aynı yıl, aynı fiyat iki araba yan yana durur. Biri beş yıl daha sorunsuz gider, öbürü üç ay sonra **motor** ister. Fark boyada değil, nasıl kullanıldığındadır.',**SOK,a=oto(125,238,s=.76),b=oto(355,238,'sedan','#3f78b8',s=.76)),
  T('Bu kursta alıcı **sensin**. Usta değilsin, olman da gerekmiyor. Hangi belirtinin hangi pahalı parçayı gösterdiğini bileceksin; ustaya doğru soruyu soracaksın.',yeni=1,**SOK,a=kis(130,t='sen'),b=oto(330)),
  T('Pahalı olan dört şey var: **motor, şanzıman, dizelin yakıt ve egzoz sistemi, gövde**. Kursun sırası bu. Geri kalanı (lastik, fren, akü) pazarlık konusudur, vazgeçme sebebi değil.',yeni=1,**KGT,a=krt('Pahalı dörtlü','-Motor\n-Şanzıman\n-Dizel enjeksiyon ve egzoz\n-Gövde: şasi, direk, pas'))),
 B('kartlar','Motoru yakıtına göre seç',
  ZZ('Atmosferik benzinli','Turbosu olmayan benzinli. Havayı kendi emer; parça azdır, tamiri ucuzdur. Yılda **15 bin** kilometrenin altı ve kısa şehir yolu için en az dert çıkaran.',i='az yol, şehir',**GRJ,a=sil(t='turbo yok')),
  ZZ('Küçük turbo benzinli','1.0–1.5 litre, turbolu. Az yakar, iyi çeker. Yağ kalitesine **hassastır**; geçmişi belgesizse riskli.',i='karma kullanım',**GRJ,a=ob('eksturbo',240,140)),
  ZZ('LPG’li','Benzinli motora gaz sistemi eklenmiş. Yakıtı ucuz; ama fazladan tank, regülatör, enjektör ve **sübap** kontrolü ister.',i='çok yol, dar bütçe',**GRJ,a=ob('ekslpg',240,140)),
  ZZ('Dizel','Uzun yolun arabası. Her gün beş kilometre gidene **zararlıdır**: egzozundaki kurum filtresi ısınamaz, tıkanır.',i='yılda 20 bin km üstü, uzun yol',**GRJ,a=ob('eksdpf',240,140,kurum=.6))),
 B('kartlar','Şanzımanı alışkanlığına göre seç',
  ZZ('Manuel','Debriyaj pedalı var. Debriyajı aşınır ama tamiri **bellidir** ve öbürlerine göre ucuzdur.',i='en ucuz tamir',**GRJ,a=ob('eksdeb',240,140,et=1)),
  ZZ('Klasik otomatik','Motorla vitesler arasında yağ dönen bir **tork konvertörü** var. Yumuşak. Yağı değişmişse uzun ömürlü.',i='rahat, dayanıklı',**GRJ,a=ob('ekskonv',240,145)),
  ZZ('Çift kavrama','DSG, EDC, PowerShift, DCT adlarıyla bilinir. Hızlı ve tutumlu. Zayıf yeri **dur kalk** trafiği.',i='yolda iyi, trafikte yorulur',**GRJ,a=ob('ekscift',240,145)),
  ZZ('CVT','Basamak yok: iki koni ve bir çelik kayış. Pürüzsüz. Kayış kayarsa tamiri **komple** olur.',i='şehir, sakin sürüş',**GRJ,a=ob('ekscvt',240,140))),
 fms('Bu kişiye hangisi?','Yılda kaç kilometre, nasıl yollar? Motoru buna göre ver.',[('b','Benzinli'),('l','LPG’li'),('d','Dizel')],
  ('👩‍🏫','Okula 4 km, yılda 6 bin','b','Dizel bu yolda **hiç** ısınmaz; LPG montajı da kendini ödemez.','Motor dört kilometrede ısınır mı?'),
  ('🚚','Her gün Gebze–Bolu, yılda 45 bin','d','Uzun ve sabit yol: filtre kendini temizler, düşük tüketim farkı **çıkarır**.','Uzun yolun motoru hangisi?'),
  ('🧑‍🔧','Şehir içi pazarlama, yılda 28 bin','l','Dur kalk dizeli yorar. Çok kilometrede ucuz yakıt **kazandırır**.','Kısa kısa ama çok kilometre.'),
  ('👵','Haftada bir pazara','b','En basit motor. Asıl düşmanı kilometre değil **beklemek**: akü, yağ ve lastik yaşlanır.','En az parça hangisinde?')),
 tani('Sen seç',
  q3('Her gün **3 kilometre** iş yolu. Dizel araba aynı yaştaki benzinliden ucuza düşmüş. Alır mısın?',dict(**SOK,a=oto(240,238,'hatch','#7a8a5a')),['Hayır, filtre bu yolda tıkanır','Evet, dizel az yakar','Evet, dizel motor uzun ömürlüdür'],'Az yakması bu yolda birkaç yüz lira eder; tıkanan **filtre** ve egzoz sistemi on binlerce. Ucuzluğun nedeni de çoğu zaman budur.',['','Üç kilometrede dizelin tüketim farkı küçücük kalır.','Uzun ömür **uzun yolda** doğrudur.']),
  q3('Bütçen 800 bin lira. Arabaya ne kadar ayırırsın?',dict(**KGT,a=krt('Bütçe','?Araba\n?İlk bakım\n?Noter, sigorta, vergi',240,140)),['700 bin, kalanı ilk masraflara','800 bin, sonrasına o gün bakarım','850 bin, biraz borçla'],'İlk bakım, lastik, sigorta ve noter derken arabanın **yüzde 10–15’i** ilk iki ayda gider. Parası kalmayan, trigeri erteler.',['','İlk arızada elin boş kalır.','Arabaya yetişmeyen para tamire hiç yetişmez.'])))

# ───────── 2
ilan=D('ilan','İlanı ve telefonu çöz',9,
 B('soru','İlanda yazan, demek istediği',
  ZZ('“Boyasız” mı, “hatasız” mı?','**Boyasız**: hiçbir parça boyanmamış. **Hatasız**: satıcının görüşü. “Lokal boyalı” bir bölgenin, “değişen” parçanın yenilendiği anlamına gelir. Hangi parça olduğunu sor.',**KGT,a=krt('İlan','?Hatasız, tertemiz\n+Boyasız\n?2 parça lokal boya\n-Bagaj değişen')),
  ZZ('“Motor, şanzıman kusursuz”?','Ölçüm değil, **söz**. “Son ekspertiz raporunu ve triger faturasını gönderir misiniz?” de. Belgesi olan hemen yollar.',**KGT,a=krt('İlan','?Motor yürür kusursuz\n?Şanzıman saat gibi\n+Servis bakımlı, faturalı')),
  ZZ('“Masrafsız”?','Çoğu ilanda yazar, hiçbirinde aynı anlama gelmez. Sor: “Son **on bin** kilometrede ne yapıldı, ne yapılacak?”',**KGT,a=krt('İlan','?Masrafsız, bin git')),
  ZZ('“Rot balans yaptırılacak”?','Bir yana **çekiyor** demektir. Basit bir ayar da olabilir, eğri bir salıncak ya da kaza kalıntısı da. Not al, bakılacaklar listene ekle.',**KGT,a=krt('İlan','?Rot balans ister\n?Ufak tefek işleri var')),
  ZZ('Fiyat neden düşük?','Benzerlerinden **yüzde 15** ucuzsa bir nedeni vardır: ağır hasar kaydı, rehin, yorgun şanzıman ya da **sahte ilan**. Nedeni söylemeyene gitme.',**KGT,a=krt('Aynı model','+640 bin\n+655 bin\n-520 bin, ACİL\n+630 bin'))),
 soh('Telefon: gitmeden ele','Satıcı','İlandaki dizel, çift kavramalı arabayı arıyorsun. Yol iki saat. Telefonda eleyebildiğini ele.',
  (['Buyurun, araba duruyor. Çok arayan var.'],['Araba sizin üstünüze mi, ne zamandır sizde?','Üstüme. Dört yıldır kullanıyorum.',1,'İyi başlangıç: dört yıl kullanan, arabayı **bilir**. İki aydır elinde olan neden satıyor?'],['En son ne olur?','Gelin görün, konuşuruz.',0,'Görmeden indirim istenmez; hem kozunu harcadın hem bir şey öğrenmedin.']),
  (['Bakımları hep yaptırdım.'],['Son yağ ve şanzıman yağı faturasının fotoğrafını alabilir miyim?','Motor yağı var. Şanzıman yağı… ona dokunulmaz ki, ömürlük.',1,'Öğrendin: şanzıman yağı **hiç değişmemiş**. Bu tipte pahalıya patlayabilir; listenin başına yaz.'],['Tamam, güveniyorum.','Güvenin abi, araba emanet gibi.',0,'Belge istemek ayıp değil. Söz, faturanın yerini tutmaz.']),
  (['Yarın gelin, hazır edeyim.'],['Yarın sabah gelirim; ben gelene kadar çalıştırmayın, soğuk görmek istiyorum.','Olur, dokunmam.',1,'Altın cümle. Soğuk motor **saklayamaz**. İtiraz eden satıcıyı not et.'],['Ben gelene kadar bir ısıtın.','Tabii, sıcacık olur.',0,'Tam tersi! Zor çalışma, zincir sesi ve duman **ilk marşta** duyulur.'])),
 tani('Gidilir mi?',
  q3('Satıcı: “Ruhsat **kardeşimin** üstüne, o yurt dışında; ben satıyorum.”',dict(**SOK,a=kis(160,c='#8a5a3a',t='satıcı'),b=oto(340)),['Noter vekâletini görmeden gitmem','Sorun değil, parayı ona veririm, o iletir','Kapora yollayıp ayırtırım'],'Başkasının arabası, **noter vekâletiyle** satılır. “Kardeş, yeğen, eniştem” dolandırıcılıkta en sık geçen kelimelerdir.',['','Para, ruhsat sahibinin hesabına gitmeli.','Görmediğin arabaya kapora yok.']),
  q3('İki ilan: biri 8 fotoğraf, hepsi ıslak ve gece. Öbürü 25 fotoğraf, çizikleri de çekmiş.',dict(**KGT,a=krt('A ilanı','-Islak zemin, gece\n-Motor fotoğrafı yok',125,145,w=210),b=krt('B ilanı','+Çizikler çekilmiş\n+Fatura fotoğrafı var',360,145,w=210)),['Önce B’ye giderim','Önce A’ya giderim','Fotoğraf fark etmez'],'Kusurunu kendisi gösteren satıcı, çoğu zaman gizlemediği için gösterir. Su ve karanlık **boya farkını** saklar.',['','Islak kaporta her zaman güzel görünür.','Fotoğraf, ilk dürüstlük sınavıdır.'])))

# ───────── 3
kayit=D('kayit','Kilometre yalan söyler mi?',10,
 A('Üç kayıt, üç ayrı şey',
  T('Gitmeden önce plakayı sorgularsın. Her kayıt **başka** bir şeyi bilir; hiçbiri her şeyi bilmez.',**KGT,a=krt('Plaka sorgusu','?Hasar kaydı\n?Muayene kilometreleri\n?Rehin, haciz')),
  T('**Hasar kaydı** (eski adıyla TRAMER): sigortaya bildirilen kazalar. **5664**’e SMS ile sorulur; Aralık 2026’da sorgu başına 275 lira. Elden yapılan tamir burada **görünmez**.',yeni=1,**KGT,a=krt('Hasar kaydı','+2023: sol çamurluk\n-2021: 185.000 TL, ön\n?Kayıtsız tamir: yok')),
  T('**Muayene kilometreleri**: her muayenede yazılan sayı. e-Devlet’teki PTT hizmetinden, 2013’ten bu yana. Sıralı artmalı; bir yerde **düşüyorsa** pazarlık değil, veda sebebidir.',yeni=1,**KGT,a=krt('Muayene','+2020   58.400\n+2022   97.100\n-2024   84.000',w=260)),
  T('**Rehin ve haciz**: bankaya borcu olan araba satılamaz. Noterde çıkar ama yol parasına yazık; satıcıdan e-Devlet ekranını iste.',yeni=1,**KGT,a=krt('Ruhsat durumu','+Rehin yok\n+Haciz yok'))),
 B('adim','Sayıyı aşınmadan oku',
  T('Kayıt yoksa ya da eskiyse arabanın içi konuşur. Usta olmana gerek yok.',**GRJ,a=oto(240)),
  ZZ('Direksiyon','Derisi **parlamış**, dikişleri erimişse en az 150 bin. 60 bindeki direksiyon hâlâ mattır. Yeni kılıf geçirilmişse altını sor.',**GRJ,a=ob('ekskabin',240,150,par='direksiyon')),
  ZZ('Pedal lastikleri','Dişleri silinmiş fren pedalı 120–150 bin ister. **Yepyeni** pedal lastiği ise değiştirilmiş demektir: neden?',**GRJ,a=ob('ekskabin',240,150,par='pedal')),
  ZZ('Koltuğun kapı yanı','Sürücü her inişte aynı kenara sürtünür. Çökme ve çatlak, taksi gibi **çok inip binilmiş** arabayı gösterir.',**GRJ,a=ob('ekskabin',240,150,par='koltuk')),
  ZZ('Yağ etiketi','Kaputun altında ya da kapı direğinde “sonraki bakım: 168.000” yazan etiket kalmış olabilir. En ucuz **dedektif** budur.',**GRJ,a=krt('Yağ değişimi','?Tarih: 03.2025\n-Sonraki: 168.000 km')),
  ZZ('Yılla çarp','Türkiye’de otomobil yılda kabaca **10–15 bin** yapar. On yaşında 45 bin mümkündür, ama kanıtını satıcı göstermeli.',**KGT,a=yazi(240,165,'10 yıl × 13 bin ≈ 130 bin',26)),giris=1),
 dict(t='ekskm',h='Gerçekte kaç?',tur=[
  dict(gos=78,b='On yaşında bir sedan. Yerlere dokun, ipuçlarını oku, **gerçek** kilometreyi kaydırıcıyla tahmin et.',ip=[['Muayene kaydı','2022 muayenesi: **141.000 km**.'],['Direksiyon','Üstü ayna gibi parlak, dikiş yer yer açılmış.'],['Yağ etiketi','Silinmiş ama “…bakım **176.000**” okunuyor.'],['Yıllık kullanım','Satıcı: “Yılda **on bin** yaparım.”']],ar=[170,200],ex='141 binden sonra dört yıl geçmiş: 40 bin daha. Etiket de onu söylüyor. Gösterge **100 bin** geri alınmış. Bu suçtur; pazarlık etme, çık.'),
  dict(gos=62,b='Altı yaşında hatchback, tek kullanıcı. “Annem kullandı” diyor.',ip=[['Muayene kaydı','Geçen yılki muayene: **53.000 km**.'],['Pedallar','Dişler belirgin, kenarlar keskin.'],['Koltuk','Kapı yanı diri, çatlak yok.'],['Servis defteri','Her yıl bir kaşe; sonuncusu **61.400**.']],ar=[60,75],ex='Her ipucu aynı sayıyı söylüyor. Dürüst gösterge böyledir: **62–65 bin**. Az gitmiş arabada bu kez **yaşa** bak: lastik tarihi, akü, triger yılı.')]),
 tani('Kayıtlar çelişince',
  q3('Hasar kaydı tertemiz ama sağ iki kapı **farklı tonda**. Ne demek?',dict(**GRJ,a=oto(240,238,'sedan','#8a9aa8')),['Elden tamir','Güneş soldurması','Kayıt yanlış, sorun yok'],'Kasko yoksa ya da elden ödendiyse kayda **düşmez**. Temiz kayıt “kaza yok” değil, “bildirilen yok” demektir.',['','Güneş iki kapıyı seçmez, bütün yanı soldurur.','Göz, kayıttan daha yenidir.']),
  q3('Kayıtta **bir** büyük hasar var: “2020, 95.000 TL”. Araba o yıl 300 bin ediyordu.',dict(**KGT,a=krt('Hasar kaydı','-2020: 95.000 TL\n?Ağır hasar kaydı: yok')),['Parça listesini isterim','Hasarlı araba alınmaz, hiç bakmam','Eski olay, önemsiz'],'Tutar arabanın üçte biri: ciddi. Yine 5664’ten, tarihle birlikte **PARCA** sorgusu, ekspere giden kazada hangi parçaların değiştiğini gösterir. Far ve tampon mu, **şasi** mi?',['','İyi onarılmış bir far–kaput hasarı ucuza iyi araba olabilir.','Şasi eğrisi yıl geçince düzelmez.'])))

# ───────── 4
eks=D('eks','Ekspertiz neyi görür, neyi görmez?',9,
 A('Fotoğraf çeker, kehanet etmez',
  T('**Ekspertiz**: bağımsız bir iş yerinin arabayı ölçüp rapor yazması. Boya kalınlığı, motor gücü, süspansiyon, fren, hata kodları. O **günkü** hâli yazar; üç ay sonrasını değil.',**GRJ,a=oto(125,238,s=.76),b=krt('Rapor','+Boya\n+Motor gücü\n+Fren, süspansiyon\n?Şanzıman ömrü',370,140,w=200)),
  T('Bir saatlik testte **görünmeyenler**: soğuk motor sesi (araba sıcak gelir), ısınınca kayan şanzıman, dolmak üzere olan kurum filtresi, yaklaşan triger. Bunları **sen** yoklayacaksın.',yeni=1,**GRJ,a=krt('Raporda yok','-Soğuk marş sesi\n-Isınınca titreme\n-Kurum filtresi doluluğu\n-Triger yaşı')),
  T('Merkezi **sen** seç, parayı sen öde, raporu sen al. “Bizim çocuklar yapıyor” denen yere gitme. **TSE** hizmet yeterlilik belgesi olsun; duvarda asılıdır.',yeni=1,**GRJ,a=kis(130,t='sen'),b=krt('Duvarda','+TSE Hizmet Yeterlilik\n  Belgesi, TS 13805',330,130,w=250))),
 B('kartlar','Yasa ne veriyor?',
  ZZ('Galeriden alırsan','Araba sekiz yaşın ve 160 bin kilometrenin altındaysa galeri, satıştan önceki **on gün** içinde ekspertiz raporu almak zorunda.',i='8 yaş ve 160 bin km altı',**KGT,a=krt('Galeri','+Rapor zorunlu\n+3 ay / 5.000 km garanti')),
  ZZ('Garanti','Aynı arabalarda **motor, şanzıman, elektrik ve elektronik** üç ay ya da beş bin kilometre galerinin garantisindedir. Onarım en çok 45 iş günü.',i='3 ay ya da 5.000 km',**KGT,a=krt('Garanti dışı','-Debriyaj, balata, kayış\n-Conta, amortisör, akü\n-Raporda yazan arıza',w=280)),
  ZZ('Raporda yazan','Raporda yazılı arıza garantiden **düşer**. “Şanzımanda vuruntu” satırını okumadan imzalarsan sonra hak arayamazsın.',i='satır satır oku',**KGT,a=krt('Rapor','?Şanzıman: hafif vuruntu\n+Motor: normal')),
  ZZ('Kişiden alırsan','Rapor da garanti de zorunlu değil. Satıcı, sakladığı kusurdan yine de **iki yıla kadar** sorumlu tutulabilir; ama fark edince **hemen** yazılı bildirmen ve kanıtlaman gerekir.',i='yük sende',**KGT,a=krt('Kişiden satış','-Zorunlu rapor yok\n-Garanti yok\n?Gizli ayıp: kanıt sende'))),
 B('adim','Merkezde nasıl durursun?',
  T('Rapor basılıp eline verilmesin; **başında dur**, sor.',**GRJ,a=oto(240)),
  ZZ('Kaldırıcının altına gir','İzin iste. Ustadan **sızıntıyı, şasi uçlarını, körükleri** parmağıyla göstermesini iste. Telefonla çek.',**GRJ,a=ob('eksalt',240,130,et=1)),
  ZZ('Cihaz çıktısını iste','Hata kodları ekrandan silinebilir. “**Silmeden önce** çıktısını alın.” Kodların kaç kilometre önce silindiğini de sor.',**GRJ,a=krt('Cihaz','?Kayıtlı kod: 2\n-Son silinme: 14 km önce')),
  ZZ('Güç testini yorumlat','Araba silindirler üstünde tam gaz verilir (**dyno**). Fabrika gücünün yüzde 90’ı yaşlı motor için iyidir; asıl bak: çizgi **düzgün** mü, çukur var mı?',**GRJ,a=ob('ekskad',240,125,v=.7,kir=.85,u='tam gaz')),
  ZZ('Ek ölçüm iste','Temel pakette olmayabilir: **kompresyon testi**, dizelde enjektör ve filtre değerleri, otomatikte sıcak yol testi. Şüphen varsa parasını ver.',**GRJ,a=krt('Ek ölçümler','+Kompresyon\n+Enjektör geri dönüş\n+Filtre doluluğu')),giris=1),
 tani('Rapor elinde',
  q3('Rapor: “Motor %94, şanzıman **normal**.” Yolda ikinci vitese geçerken vuruyor.',dict(**KGT,a=krt('Rapor','+Motor: %94\n+Şanzıman: normal')),['Kendime inanırım','Rapora inanırım','Raporu yeniden bastırırım'],'“Normal”, o gün **hata kodu yoktu** demektir. Vuruntu bir belirtidir; şanzıman ustasına götür, raporla değil arabayla.',['','Rapor arabayı sürmedi, sen sürdün.','Aynı cihaz aynı cümleyi yazar.']),
  q3('Galeri: “Bu araba **dokuz** yaşında, rapor da garanti de yok, kanun böyle.” Doğru mu?',dict(**SOK,a=ob('dukkan',240,220,ad='GALERİ',c='#2f4a6b')),['Doğru; ben yaptırırım','Yanlış, galeride her zaman garanti var','Doğru, o hâlde gerek yok'],'Sekiz yaşı geçen arabada zorunluluk kalkar. **Yasak** değil: paranı ver, yaptır. İzin vermeyen galeriden çık.',['','8 yaş ya da 160 bin üstü garantiden düşer.','Yaşlı araba rapora **daha çok** muhtaç.'])))

# ───────── 5
motor=D('motor','Motor nasıl yaşlanır?',9,
 A('Bir silindirin içi',
  T('**Piston** yukarı iner çıkar, yakıt yanınca aşağı itilir. Çevresindeki ince halkalar **segman**: yanan gazı yukarıda, yağı aşağıda tutar. Boşluk kâğıttan incedir.',**GRJ,a=sil('segman')),
  T('Üstteki iki mantar **sübap**: biri hava alır, öbürü egzozu atar. Kapanınca sızdırmamalı. Aradaki ince levha **silindir kapak contası**: yanma, su ve yağı birbirinden ayırır.',yeni=1,**GRJ,a=sil('conta')),
  T('Alttaki **krank** pistonların inip kalkmasını dönmeye çevirir. Yağ üstünde yüzer; metale değmez. Yağ basıncı düşerse **dakikalar** içinde sarar.',yeni=1,**GRJ,a=sil('krank'))),
 A('Ömrü kilometre değil, yağ yazar',
  T('Aynı motor biri 400 bin yapar, öbürü 150 binde biter. Bakımlı benzinli çoğu motor **250–300 bini**, dizel **300–400 bini** görür. Kısaltan şeyler sayılı.',**KGT,a=cb(100,150,'400 bin','bakımlı',c='#2f7d43'),b=cb(240,105,'250 bin','ortalama',c='#c8a05a'),c=cb(380,62,'150 bin','ihmal',c='#c8573a')),
  T('**Geç değişen yağ**: çamurlaşır, incecik kanalları tıkar. **Soğukken gazlamak**: yağ yukarı çıkmadan metal metale sürter. **Hararet**: bir kez bile kapağı eğebilir.',yeni=1,**GRJ,a=sil('yag')),
  T('**Kısa mesafe**: motor ısınmaz, yağa yakıt ve su karışır. 60 bindeki şehir arabası, 160 bindeki uzun yol arabasından **yorgun** olabilir.',yeni=1,**SOK,a=oto(125,238,'hatch','#c8573a',t='60 bin, hep şehir',s=.76),b=oto(355,238,'sedan','#2f7d83',t='160 bin, uzun yol',s=.76))),
 B('adim','Yağ sana ne der?',
  T('Kaputu aç. Bu beş bakış **bedava**, üç dakika sürer.',**GRJ,a=ob('kaput',240,140)),
  ZZ('Çubuk','Düzey MIN’in altındaysa motor yağ **yakıyor** ya da sahibi hiç bakmıyor; ikisi de kötü. Dizelde yağın siyah olması olağandır.',**GRJ,a=ob('yagcubugu',240,140,v=-.2)),
  ZZ('Çubuğun kokusu','Benzin ya da mazot kokuyor ve düzey MAX’ın **üstünde**: yağa yakıt karışmış. Sık kısa yol ya da yarım kalan filtre temizliği.',**GRJ,a=ob('yagcubugu',240,140,v=1.35)),
  ZZ('Kapağın içi','Aç, ışık tut. Bal rengi iz: iyi. **Siyah zift** gibi kabuk: yağ yıllarca geç değişmiş. Sütlü krema: su karışmış olabilir.',**GRJ,a=ob('kaput',240,140,sec='kapak')),
  ZZ('Üflüyor mu?','Motor çalışırken yağ kapağını **gevşet**, üstüne bırak. Hafif titrer: olağan. Zıplıyor, duman püskürtüyorsa segmanlar gaz kaçırıyor.',**GRJ,a=sil('segman',mavi=1)),
  ZZ('Fatura','Son üç yağ değişiminin **tarihi ve kilometresi**. Araları 15 bini geçiyorsa motorun yaşını kilometresinden büyük say.',**KGT,a=krt('Yağ faturaları','+2024   118.000\n-2025   146.000\n?2026   158.000',w=270)),giris=1),
 tani('Hangisi genç?',
  q3('A: 95 bin, yağı üç kez değişmiş. B: 170 bin, her 10 binde fatura. Fiyat aynı.',dict(**SOK,a=oto(125,238,'sedan','#c8573a',t='A · 95 bin',s=.76),b=oto(355,238,'sedan','#2f7d83',t='B · 170 bin',s=.76)),['B daha iyi olabilir','A, çünkü kilometresi yarısı kadar','İkisi aynı'],'A, yağını ortalama **30 binde** bir görmüş. Kilometre arabanın yaşı, yağ ise **sağlığıdır**.',['','Sayı küçük, zarar büyük.','Aynı değiller: birinin kanıtı var.']),
  q3('Yağ kapağının içinde biraz **krema** var. Hava soğuk, araba hep kısa yolda kullanılmış; su eksilmiyor.',dict(**GRJ,a=ob('kaput',240,140,sec='kapak')),['Uzun yol yapıp yeniden bakarım','Kesin conta yanmış, hiç uğraşmam','Önemsiz, silerim'],'Kısa yolda nem kapakta yoğuşur. Yarım saat sür, sil, yine bak. **Su eksiliyor** ya da çubukta da krema varsa iş ciddi: conta.',['','Conta için su eksilmesi, beyaz duman gibi **ikinci** kanıt gerekir.','Silmek kanıtı da siler.'])))

# ───────── 6
soguk=D('soguk','Soğuk marş: motorun itirafı',10,
 A('Neden soğuk?',
  T('Gece boyunca yağ aşağı süzülür, parçalar büzülür, aralıklar **açılır**. İlk marşta yorgun motor bunu sesle ve dumanla söyler. On dakika sonra ısınır, susar.',**DMN,a=ob('eksegz',250,120,r='mavi')),
  T('Varınca ilk iş: kaputa **elini koy**. Ilıksa motor önceden çalıştırılmış. “Yıkamaya götürdüm” diyebilir; o zaman bir kahve iç, iki saat bekle ya da ertesi sabah gel.',yeni=1,**GRJ,a=ob('kaput',260,140),b=yazi(110,190,'🖐️',70)),
  T('Marşa **başkası** bassın; sen egzozun arkasında dur. Ne kadar sürede çalıştı? İlk iki saniyede ne duydun? Ne renk duman çıktı?',yeni=1,**DMN,a=ob('eksegz',210,120,r='beyaz',q=.6),b=kis(420,t='sen'))),
 B('kartlar','Dört ses',
  ZZ('Şıkırtı','Anahtarlık sallanıyor gibi, ilk **bir iki saniye**. Motorun ucundaki zincir gevşemiş, gergisi yağ bekliyor. Her sabah oluyorsa zincir seti yaklaşmış.',i='zincir',**GRJ,a=ob('ekskay',240,140,tur='zincir',gev=1)),
  ZZ('Tık tık','Üstten, ince ve düzenli; ısınınca **kaybolur**. Sübap iticisi yağ alana kadar tıkırdar. Çoğu zaman yağ değişimiyle hafifler.',i='itici, genelde ucuz',**GRJ,a=sil('supap')),
  ZZ('Tok vuruntu','Alttan, **tok**, gaz verince artar, ısınınca **geçmez**. Krank yatağı. Motor içi en pahalı ses. Sürme, alma.',i='yatak, tehlikeli',**GRJ,a=sil('krank')),
  ZZ('Ritimli tak tak','Dizelde rölantide hep aynı aralıkla. Bir **enjektör** fazla ya da eksik püskürtüyor.',i='enjektör',**GRJ,a=sil('enj',dizel=1))),
 dinle('Dinle, izle, teşhis et',
  ('zincir','Turbo benzinli, 128 bin. Sabah, motor buz gibi. Durumları sırayla dene, sonra teşhisi seç.',['Zincir gevşemiş','Sübap iticisi yağsız','Krank yatağı sarmış'],'İlk iki saniyelik metal şıkırtı zincirin imzasıdır. Seti 2026’da kabaca **18–35 bin** lira; bazı motorlarda motor indiği için kat kat fazla.',['','Tık tık **ince ve düzenli** olurdu, ısınınca tümden susardı.','Yatak sesi **toktur** ve gaz verince artar.']),
  ('itici','Atmosferik benzinli, 140 bin. Satıcı “soğukken öyle yapar” diyor.',['Sübap iticisi','Zincir gevşemiş','Segmanlar bitmiş'],'Satıcı haklı. Doğru yağ ve filtreyle çoğu düzelir. Sesin **ısınınca tamamen** kesilmesi rahatlatıcı kanıttır.',['','Zincir şıkırdar ve ısınınca da **hışırtı** kalır.','Segman ses değil **mavi duman** verir.']),
  ('saglam','Dizel sedan, 165 bin. Hava 4 derece, egzozdan beyazımsı bir şey çıkıyor.',['Yalnız su buharı','Conta yanmış','Segmanlar yağ yakıyor'],'Soğukta her motor buhar çıkarır; birkaç dakikada **kesilir**. Kokusuz ve ince. Kusursuz arabayı da tanımak gerekir.',['','Conta dumanı ısınınca da **bitmez**.','Yağ dumanı **mavidir** ve kokar.'])))

# ───────── 7
duman=D('duman','Dumanın rengi',9,
 B('kartlar','Üç renk, üç sıvı',
  ZZ('Mavi: yağ','Yanma odasına yağ sızıyor. Yanık yağ, eski motosiklet kokusu. Üç kaynağı var: **segman**, sübap lastiği, turbo.',i='yağ yakıyor',**DMN,a=ob('eksegz',250,120,r='mavi')),
  ZZ('Beyaz: su','Isındıktan sonra da süren yoğun beyaz duman. Tatlımsı koku: antifriz. **Kapak contası** ya da çatlak.',i='su kaçıyor',**DMN,a=ob('eksegz',250,120,r='beyaz',q=1)),
  ZZ('Siyah: yakıt','Fazla yakıt, az hava. Dizelde tam gazda hafif siyahlık eski motorda olağandır; **bulut** ise enjektör, hava kaçağı ya da turbo.',i='fazla yakıt',**DMN,a=ob('eksegz',250,120,r='siyah',q=1)),
  ZZ('İnce buhar','Soğuk havada ilk dakikalar. Kokusuz, çabuk dağılır. **Sorun değil**.',i='yalnız nem',**DMN,a=ob('eksegz',250,120,r='buhar',q=.35))),
 A('Mavi dumanın üç kaynağı',
  T('Hep mavi mi, **ne zaman** mavi? Fiyatı bu belirler. **Segman** kaçırıyorsa gazda sürekli duman vardır. Motor sökülür: revizyon.',**GRJ,a=sil('segman',mavi=1)),
  T('**Sübap lastiği**, sübabın sapından yağ sızmasını önleyen küçük bir keçedir. Sertleşirse motor dururken yağ damlar; sonra gazda **tek puf** çıkar ve kesilir. Tamiri çok daha ucuz.',yeni=1,**GRJ,a=sil('supap')),
  T('Deneme: motor sıcak, **iki dakika** rölantide beklet, sonra birden gaza bas. Bir puf ve temiz: sübap lastiği. Bastıkça süren duman: segman ya da turbo.',yeni=1,**DMN,a=ob('eksegz',190,120,r='mavi',q=.8),b=ob('ekskad',400,110,v=.5,u='gaz')),
  T('Yağ tüketimini de sor. Üreticilerin çoğu bin kilometrede **yarım litreye** kadar “olağan” der; gerçekte iyi bir motor iki yağ değişimi arasında bir litre bile istemez.',yeni=1,**GRJ,a=ob('yagcubugu',240,140,v=.15))),
 dinle('Duman avı',
  ('supap','Atmosferik benzinli, 15 yaşında. Satıcı “arada bir duman atar” diyor.',['Sübap lastikleri','Segmanlar bitmiş','Kapak contası yanmış'],'Gazda temiz, yalnız **bekledikten sonra** bir puf. Motor inmeden yapılabilir; pazarlıkta düş, vazgeçme.',['','Segman olsaydı 2500 devirde **sürekli** tüterdi.','Conta dumanı beyazdır.']),
  ('segman','Turbo benzinli, 150 bin. Satıcı: “Yağına bir litre ekliyorum, o kadar.”',['Segmanlar kaçırıyor','Sübap lastiği, ucuza yapılır','Yalnız soğuktan, ısınınca geçer'],'Sürekli mavi, üfleyen kapak, zayıf marş: üç kanıt. Revizyonun yalnız **işçiliği** 40–60 bin lira; parçayla katlanır. Vazgeçilir.',['','Sübap lastiği gazda **temiz** kalırdı.','Beş dakika sonra da bitmedi.']),
  ('conta','Dizel, 190 bin. “Radyatör suyunu yeni değiştirdim” diyor.',['Kapak contası','Soğuk hava buharı','Enjektör arızası'],'Isınınca bitmeyen beyaz, taş gibi hortum, kapta kabarcık: yanma gazı suya geçiyor. Kapak **eğilmişse** fatura büyür; “yeni su” da şüpheli.',['','Buhar beş dakikada kesilirdi.','Enjektör siyah duman ve titreme verir.'])))

# ───────── 8
komp=D('komp','Kompresyon: motorun tansiyonu',9,
 A('Motorun içini sökmeden ölçmek',
  T('Piston havayı sıkıştırır; iyi motor bunu **kaçırmadan** yapar. Bujinin yerine bir gösterge takılır, marşa basılır, basınç okunur. Birimi **bar**: 1 bar, üstümüzdeki havanın basıncı kadardır.',**GRJ,a=sil('buji',150),b=ob('ekskad',370,125,v=.55,u='12 bar')),
  T('Benzinlide çoğu motor **10–14 bar** gösterir, dizelde **20–35**. Tam sayı motordan motora değişir. Asıl kural: dört silindir birbirine **yakın** olmalı.',yeni=1,**KGT,a=cb(90,120,'12,1','',c='#4a7fb5'),b=cb(190,118,'11,9','',c='#4a7fb5'),c=cb(290,121,'12,2','',c='#4a7fb5'),d=cb(390,117,'11,8','',c='#4a7fb5')),
  T('En yüksekle en düşük arasındaki fark **yüzde 10’u** geçerse nedeni aranır. Yüzde 20’yi geçerse motor o silindirden açılacak demektir.',yeni=1,**KGT,a=cb(90,120,'12,1','',c='#4a7fb5'),b=cb(190,84,'8,4','',c='#c8573a'),c=cb(290,121,'12,2','',c='#4a7fb5'),d=cb(390,117,'11,8','',c='#4a7fb5'))),
 A('Bir kaşık yağın bildiği',
  T('Düşük çıkan silindire **bir çay kaşığı** yağ damlatılıp yeniden ölçülür. Yağ, segmanın çevresini geçici olarak kapatır.',**GRJ,a=sil('segman')),
  T('Basınç **yükseldiyse** kaçak segmandan. **Değişmediyse** kaçak yukarıda: sübap. Yan yana **iki** silindir birlikte düşükse aralarındaki conta yanmıştır.',yeni=1,**GRJ,a=sil('supap',150),b=krt('Yağdan sonra','+Yükseldi: segman\n?Aynı kaldı: sübap\n-Yan yana ikisi: conta',355,140,w=230)),
  T('Bu testi alıcı yaptırabilir; bir saatlik iştir. **Sürekli duman, titreme, güçsüzlük** gördüysen ya da araba çok pahalıysa iste. Satıcı “gerek yok” derse gerek vardır.',yeni=1,**GRJ,a=kis(130,t='sen'),b=kis(340,c='#6a6a5a',t='usta'))),
 dict(t='ekskomp',h='Ölç, damlat, karar ver',tur=[
  dict(kuru=[12.1,11.9,8.2,12.0],yas=[12.6,12.4,11.7,12.5],b='1.6 benzinli, rölantide titriyor. Önce dördünü **kuru** ölç, sonra yağ düğmesini açıp düşük olanı yeniden ölç.',o=['3. silindirin segmanları','3. silindirin sübabı','Kapak contası'],ex='8,2’den 11,7’ye çıktı: yağ boşluğu kapattı, kaçak **segmanda**. Alt motor işi; bu fiyata alınmaz.',no=['','Sübap kaçırsaydı yağ **bir şey değiştirmezdi**.','Conta için yan yana **iki** silindir düşük olmalı.']),
  dict(kuru=[11.8,7.4,11.9,12.0],yas=[12.3,7.6,12.4,12.5],b='LPG’li bir araba, 180 bin. Gazda ve benzinde aynı titreme.',o=['2. silindirin sübabı','2. silindirin segmanları','Motor sağlam'],ex='Yağ işe yaramadı: kaçak **yukarıda**. LPG’li yaşlı motorda klasik tablo. Kapak iner, sübap işlenir; motor inmez. Fiyatı belli bir tamir.',no=['','Segman olsaydı yağla **yükselirdi**.','Öbürlerinden yüzde 38 düşük.']),
  dict(kuru=[28,19,19,27],yas=[29,20,20,28],b='1.5 dizel. Suyu eksiliyor ama yere damlamıyor.',o=['2 ile 3 arasındaki conta','İki silindirin de segmanları','Dört enjektör birden'],ex='Yan yana iki silindir, aynı sayı, yağ etkisiz, su **eksiliyor**: gaz birinden öbürüne geçiyor. Kapak düzlenir, conta değişir; çatlak çıkarsa fatura ikiye katlanır.',no=['','Yağ ikisini de yükseltirdi.','Enjektör basıncı **düşürmez**.'])]),
 tani('İster misin?',
  q3('Satıcı: “Kompresyon testi motoru **bozar**, yaptırmam.”',dict(**GRJ,a=kis(150,t='sen'),b=kis(330,c='#8a5a3a',t='satıcı')),['Yanlış; vazgeçerim','Doğru, ısrar etmem','İndirim isterim, testsiz alırım'],'Bujiler sökülür, marşa basılır, geri takılır. Zarar vermez. Reddedilen her test bir **cevaptır**.',['','Servisler bunu her gün yapar.','Neyin indirimini istediğini bilmiyorsun.']),
  q3('Dört silindir: 9,8 · 9,9 · 9,7 · 9,8 bar. Üretici yenisi için **12** diyor. Araba 240 bin.',dict(**KGT,a=cb(90,98,'9,8','',c='#4a7fb5'),b=cb(190,99,'9,9','',c='#4a7fb5'),c=cb(290,97,'9,7','',c='#4a7fb5'),d=cb(390,98,'9,8','',c='#4a7fb5')),['Eşit yorulmuş; yağ tüketimini sorarım','Birbirine eşit olduğu için motor yeni gibi','Bir silindir bozuk'],'Eşitlik iyi haber: tek bir arıza yok. Ama hepsi **birlikte** aşınmış; ömrünün son bölümünde. Fiyat 240 binlik motorun fiyatı olmalı.',['','Eşitlik ayrı, düzey ayrı: ikisi de düşük.','Hiçbiri ötekinden ayrılmıyor.'])))

# ───────── 9
triger=D('triger','Kayış mı, zincir mi?',9,
 A('Kopunca motor biter',
  T('Krank ile üstteki sübap mili **aynı anda** dönmeli. Onları bağlayan kayış ya da zincire **triger** denir. Koparsa pistonlar açık kalan sübaplara çarpar: çoğu motorda sonu revizyondur.',**GRJ,a=ob('ekskay',150,140,tur='kayis',et=1),b=ob('ekskay',360,140,tur='kayis',kop=1)),
  T('İlk sorun şu olsun: “Bu motorda **kayış mı, zincir mi** var?” Bilmeyen satıcıya kızma; motor kodunu ruhsattan al, internette “motor kodu + triger” diye ara.',yeni=1,**GRJ,a=kis(130,t='sen'),b=krt('Ruhsat','?Motor kodu\n?Şasi numarası',330,130,w=220))),
 B('kartlar','Üç tür',
  ZZ('Kuru kayış','Lastik, plastik kapağın ardında. Ömrü modele göre **60–180 bin km** ya da **5–10 yıl**. Yaş çok unutulur. Set değişimi 2026’da 6–15 bin lira.',i='süresi belli, ucuz',**GRJ,a=ob('ekskay',240,140,tur='kayis',et=1)),
  ZZ('Zincir','Çelik, motorun içinde, yağla çalışır. “Ömürlük” denir; ama yağ geç değişirse **uzar**. Soğukta şıkırdar, bazen eksantrik hata kodu verir. Set 18–35 bin, zor motorda daha çok.',i='yağına bağlı',**GRJ,a=ob('ekskay',240,140,tur='zincir',et=1)),
  ZZ('Islak kayış','Lastik kayış, ama **yağın içinde**. Bazı 1.0–1.2 turbo benzinlilerde. Yanlış ya da eski yağ kayışı ufalar; kırıntılar yağ süzgecini tıkar, motor **yağsız** kalır.',i='en çok soru soracağın',**GRJ,a=ob('ekskay',240,140,tur='islak',et=1))),
 A('“Yapıldı” sözünün kanıtı',
  T('“Trigeri yeni değişti.” Sor: **hangi kilometrede, hangi tarihte, fatura nerede, devirdaim de değişti mi?** Devirdaim suyu dolaştıran pompadır; çoğu motorda kayış onu da çevirir.',**KGT,a=krt('Fatura','+Triger seti: 121.300 km\n+Devirdaim\n+Tarih: 05.2024')),
  T('Fatura yoksa **yapılmamış say** ve parasını fiyattan düş. Aldığın hafta da değiştir. Bu bir tahmin değil, sigortadır.',yeni=1,**KGT,a=krt('Hesap','?Fiyat: 610 bin\n-Triger + devirdaim: 12 bin\n+Teklifin: 598 bin'))),
 fms('Alır almaz ne yaparsın?','Triger bilgisi elinde. Karar ver.',[('d','Hemen değiştir'),('b','Bekleyebilir'),('i','İçine baktır')],
  ('📄','Kuru kayış, 3 yıl önce, 40 bin km, faturalı','b','Ömrünün **başında**. Tarihini telefonuna yaz.','Hangi sınıra yakın?'),
  ('🕰️','Kuru kayış, 95 bin km, 11 yaşında, hiç değişmemiş','d','Kilometresi az, **yaşı** dolmuş. Lastik takvime göre çatlar.','İki sınırdan hangisi doldu?'),
  ('🛢️','Islak kayışlı 1.2 turbo, 110 bin, yağ faturası yok','i','Yağ kapağından ya da karterden kayışa ve **süzgece** bakılır. Temiz çıkmazsa alma.','Kırıntı nereye gider?'),
  ('⛓️','Zincirli, 140 bin, soğukta sessiz, 10 binde bir yağ','b','Sessiz zincire **dokunulmaz**. Yağını sıklaştır.','Belirti var mı?')),
 tani('Risk nerede?',
  q3('Zincirli motor için satıcı: “Zincir **ömürlük**, sesi de olağan.” Her soğuk marşta iki saniye şıkırtı var.',dict(**GRJ,a=ob('ekskay',240,140,tur='zincir',gev=1)),['Set parasını düşerim','Ömürlük parça bozulmaz, sorun yok','Yağ değiştirince geçer'],'Ses, uzamış zincirin ya da zayıf gerginin işaretidir. Diş **atlarsa** sonuç kayış kopmasıyla aynıdır.',['','Ömürlük, “motor ömrü kadar” demek; motorun ömrünü de o belirler.','Uzayan metal kısalmaz.']),
  q3('Fatura: “Triger **kayışı** değişti.” Gergi, rulman, devirdaim yazmıyor. Ne düşünürsün?',dict(**KGT,a=krt('Fatura','+Triger kayışı\n?Gergi: —\n?Devirdaim: —')),['Yarım iş; set olarak yenilenir','Kayış yeni olduktan sonra gerisi önemsiz','Fatura varsa tamamdır, hiç kurcalamam'],'Eski gergi rulmanı dağılırsa **yeni** kayışı da atar. İşçiliğin çoğu aynı yeri açmaktır; o yüzden set birlikte değişir.',['','Kayışı geren parça dağılırsa kayış durmaz.','Faturada **ne** yazdığına da bakılır.'])))

# ───────── 10
hararet=D('hararet','Hararet geçmişi',8,
 A('Bir kez yetti',
  T('Alüminyum kapak aşırı ısınınca **eğilir**. Sahibi su koyup yürür, birkaç ay sonra satar. İzi silinmez; nereye bakacağını bilen görür.',**GRJ,a=ob('kaput',240,140,buhar=1)),
  T('Soğutma suyu üç iş yapar: ısı taşır, kışın donmaz, içini **paslandırmaz**. İçine çeşme suyu konmuşsa rengi solar ya da pas rengi olur. Bu, ihmalin en kolay kanıtıdır.',yeni=1,**GRJ,a=ob('kaput',240,140,sec='su',su=.2))),
 B('adim','Soğutma sistemini yokla',
  T('Motor **soğukken** başla. Sıcakken kapağı açma: kaynar su fışkırır.',**GRJ,a=ob('kaput',240,140,sec='su')),
  ZZ('Rengi','Pembe, yeşil, mavi: hepsi olur. **Kahverengi** pas, **yağlı** bir halka ise yağ karışması demek.',**GRJ,a=ob('eksdamla',150,140,c='#c0668a',t='iyi'),b=ob('eksdamla',340,140,c='#7a4a22',t='pas')),
  ZZ('Düzeyi','MIN altındaysa sor: “En son ne zaman eklediniz?” Kapalı sistem **su yemez**. Ayda bir ekleniyorsa bir yere gidiyordur.',**GRJ,a=ob('kaput',240,140,sec='su',su=.05)),
  ZZ('Kabarcık','Kapak açık, motor çalışır, birkaç dakika izle. Sürekli **gaz kabarcığı** geliyorsa yanma gazı suya geçiyor: conta.',**GRJ,a=sil('su')),
  ZZ('Hortum','Motor ısınınca üst hortumu sık. Sert ama **esner**: iyi. Taş gibi ve hemen sertleştiyse basınç contadan geliyor.',**GRJ,a=ob('kaput',240,140)),
  ZZ('Trafikte beklet','Yol testinden sonra on dakika rölantide bırak, klimayı aç. **Fan** devreye girmeli, ibre kıpırdamamalı.',**GRJ,a=ob('panel',240,140,isi=.5,hiz=0)),
  ZZ('Yeni parçaya sor','Eski motorda pırıl pırıl radyatör ya da hortum: “**Neden** değişti?” Kaza da olabilir, hararet de.',**GRJ,a=ob('kaput',240,140,sec='su',su=.6)),giris=1),
 tani('İbre konuşuyor',
  q3('Yolda ibre **hiç yükselmiyor**, 20 dakikada bile soğuk tarafta. Kalorifer ılık.',dict(**GRJ,a=ob('panel',240,140,isi=.12,hiz=90)),['Termostat açık kalmış; ucuz iş','Motor çok sağlam, serin çalışıyor','Kapak contası yanmış'],'**Termostat**, su ısınana kadar yolu kapatan küçük bir kapıdır. Açık kalırsa motor hep soğuk çalışır, çok yakar. Parçası ucuz; ama kaç yıldır böyle?',['','Motor **90 derece** ister; serin çalışmak aşındırır.','Conta ısıtır, soğutmaz.']),
  q3('Soğutma suyu kabı bomboş, satıcı: “**Yazın hep eksilir**.” Yerde leke yok.',dict(**GRJ,a=ob('kaput',240,140,sec='su',su=0)),['Basınç testi isterim','Doldururuz, sorun yok','Daha iyi antifriz koyarız, geçer'],'Yere damlamıyorsa ya **yanıyor** (conta) ya da içeri sızıyor. Basınç testi on beş dakika sürer ve kaçağı gösterir.',['','Kapalı devre buharlaşmaz.','Antifriz delik kapatmaz.'])))

# ───────── 11
atmos=D('atmos','Tür 1: atmosferik benzinli',8,
 A('Basit olanın gücü',
  T('1.4, 1.6 litre; turbosu yok, yakıt emme borusuna püskürür. 2000’lerin ve 2010’ların milyonlarca arabası. Bozulacak parça **az**, ustası her sokakta.',**SOK,a=oto(240,238,'sedan','#8a9aa8')),
  T('Zayıf yanı güç değil **yaş**: bu arabalar artık on, on beş yaşında. Motoru öldüren çoğu zaman bir kaçak ya da unutulan triger olur.',yeni=1,**GRJ,a=ob('ekskay',240,140,tur='kayis',et=1))),
 B('kartlar','Beş durak',
  ZZ('Titreyen rölanti','Buji, **bobin** (kıvılcımın gerilimini üreten parça) ya da kirli gaz kelebeği. Çoğu ucuz. Geçmezse kompresyon testi.',i='çoğu ucuz',**GRJ,a=ob('ekskad',240,125,v=.14,tit=.02,u='rölanti')),
  ZZ('Yağ sızıntısı','Üst kapak contası terler: önemsiz, ucuz. Motorla şanzımanın **birleştiği** yerden damlıyorsa krank keçesi: şanzıman iner.',i='yerine bak',**GRJ,a=ob('eksalt',240,130,et=1,damla='#7a4a1c,-120')),
  ZZ('Yağ tüketimi','15 yaşında, bin kilometrede 200–300 gram: yaşanır. **Yarım litreyi** geçiyorsa segman ve sübap lastiği sorgulanır.',i='ölçüsü önemli',**GRJ,a=ob('yagcubugu',240,140,v=.1)),
  ZZ('Katalitik konvertör','Egzozdaki temizleyici. Sarı lamba ve “verim düşük” kodu, güçsüzlük, kükürt kokusu. Yağ yakan motor onu **boğar**.',i='pahalı parça',**GRJ,a=ob('eksalt',240,130,par='egz')),
  ZZ('Triger','Bu motorların çoğunda **kuru kayış**. Yaşına bak; belge yoksa değiştir.',i='ilk masraf',**GRJ,a=ob('ekskay',240,140,tur='kayis'))),
 B('zaman','Kaba ömür çizelgesi',
  ZZ('Bobin, buji','Buji türüne göre değişir. İkisi birden **3–8 bin** lira.',**KGT,**omur(0)),
  ZZ('Triger seti','Çoğu modelde **60–120 bin** ya da altı yıl dolayı; önce hangisi dolarsa. Kesin sayı kitapçıkta.',**KGT,**omur(1)),
  ZZ('Debriyaj','Şehirde **80**, uzun yolda **200 bin**. Onu kilometre değil, kalkış sayısı bitirir.',**KGT,**omur(2)),
  ZZ('Sübap lastiği','Lastik yaşlanır, sertleşir: on, on iki yıldan sonra bekleyince **mavi puf**.',**KGT,**omur(3)),
  ZZ('Motorun kendisi','Yağı düzenliyse **300 bini** aşanı çoktur. Öbür dördü bu yolda en az birer kez değişmiş olur.',**KGT,**omur(4))),
 tani('Eski ama iyi mi?',
  q3('13 yaşında 1.6, 172 bin. Rölantide titriyor, cihaz “**2. silindir ateşleme kaçırıyor**” diyor. İlk ne denenir?',dict(**GRJ,a=sil()),['Bobin değiş tokuşu','Motoru açtırıp içine bakmak','Arabayı hemen bırakmak'],'İkinci silindirin bobini birinciyle değiştirilir; hata **birinciye geçerse** suçlu bobindir. Beş dakika, bedava. Geçmezse kompresyon.',['','Önce ucuzu elenir.','Belki bin liralık bir parça.']),
  q3('Motorun üstü **pırıl pırıl** yıkanmış, silikonlanmış. Araba 14 yaşında.',dict(**GRJ,a=ob('kaput',240,140)),['Sürüp yeniden bakarım','Titiz sahip, motor bakımlı demek','Motoru yıkamak zararlı, almam'],'Yıkanmış motor sızıntıyı saklar. Isınınca **taze** yağ ışıldar. Kaldırıcıda alttan da bak: orayı kimse silikonlamaz.',['','Titizlik olabilir, kanıt değil.','Tek başına vazgeçme sebebi değil.'])))

# ───────── 12
turbob=D('turbob','Tür 2: küçük turbo benzinli',10,
 A('Küçük motor, büyük basınç',
  T('1.0–1.5 litre motor, egzozla dönen bir **turbo** sayesinde iki litrelik gibi çeker. Turbo dakikada **iki yüz bin** kez dönebilir; onu ayakta tutan incecik bir yağ filmi.',**GRJ,a=ob('eksturbo',240,140)),
  T('Çoğunda yakıt doğrudan silindire püskürür (**direkt enjeksiyon**). Tutumludur; ama sübapların arkasını yıkayan benzin kalmaz, orada **kurum** birikir.',yeni=1,**GRJ,a=sil('enj',direkt=1)),
  T('Sonuç: bu motorlar kilometreye değil **yağa** yaşlanır. Katalogda yazan 30 bin kilometrelik yağ aralığı ikinci sahip için iyi haber değildir. 10–15 binde bir değişmişini ara.',yeni=1,**KGT,a=krt('Yağ aralığı','+Her 10–15 bin km\n-Her 30 bin km\n-“Lamba yanınca”'))),
 B('kartlar','Pahalı dörtlü',
  ZZ('Turbo','Gazla yükselen **siren** sesi, mavi duman, çekmeme. Yağı temizse çoğu zaman motor kadar yaşar; sorunlar sıkça **150 binden** sonra. Revizyonu 6–18 bin, yenisi kat kat fazla.',i='dinle',**GRJ,a=ob('eksturbo',240,140,mavi=1)),
  ZZ('Islak kayış ya da zincir','Hangisi olduğunu **motor koduyla** öğren. İkisi de yağa bağlı; ikisi de ihmale bağışlamaz.',i='öğren',**GRJ,a=ob('ekskay',240,140,tur='islak')),
  ZZ('Yağ yakma','Bazı serilerin ilk yıllarında segman tasarımı yağ kaçırırdı. **Model yılını** ara; üretici sonradan düzeltmiş olabilir.',i='yıla bak',**GRJ,a=sil('segman',mavi=1)),
  ZZ('Sübap kurumu','Soğukta tekleme, boğuk gaz tepkisi, 100 bin dolayında. **Ceviz kabuğu** püskürtülerek temizlenir; motor inmez.',i='temizlenir',**GRJ,a=sil('supap',direkt=1))),
 B('adim','Turboyu yolda sına',
  T('Motor **ısınmış** olsun. Boş, düz bir yol; hız sınırının içinde.',**SOK,a=oto(240,238,'hatch','#c8573a')),
  ZZ('Üçüncü vites, 1500 devir','Gaza **yarıya kadar** bas. Çekiş 1800–2000 dolayında dolgunlaşmalı.',**GRJ,a=ob('ekskad',240,125,v=.3,kir=.85,u='1800')),
  ZZ('Düzgün mü?','Dalga dalga geliyorsa hortum kaçağı ya da **basınç valfi**. Hiç gelmiyorsa turbo ya da sensör.',**GRJ,a=ob('ekskad',240,125,v=.45,tit=.03,kir=.85,u='dalga')),
  ZZ('Dinle','Hafif ıslık olağan. **Ambulans** gibi yükselip alçalan ses, aşınmış yatak.',**GRJ,a=ob('eksturbo',240,140,hiz=12)),
  ZZ('Ağzına bak','Eksperde hava hortumu çıkarılır: içinde yağ **filmi** olağan, yağ **birikintisi** değil. Mil parmakla yukarı aşağı oynamamalı.',**GRJ,a=ob('eksturbo',240,140,hiz=0,mavi=1)),
  ZZ('Durdurmadan önce','Sert sürüşten sonra yarım dakika rölantide beklet. Satıcı bunu **kendiliğinden** yapıyorsa iyi bakmış.',**GRJ,a=kis(240,c='#8a5a3a',t='satıcı')),giris=1),
 dinle('Turbo mu, zincir mi?',
  ('turbo','1.4 turbo, 155 bin. Satıcı: “Turbo sesi işte, keyiflisi.”',['Turbo yatağı aşınmış','Zincir gevşemiş','Sağlıklı turbo ıslığı'],'Yükselen siren, mavi duman ve **çekmeme** bir arada. Neden bozulduğunu sor: yağ borusu tıkalıysa yeni turbo da **ölür**.',['','Zincir ilk marşta şıkırdar; bunda soğukta ses yok.','Sağlıklı ıslık hafiftir; duman ve güçsüzlük getirmez.'])),
 tani('Yağ defteri',
  q3('1.0 turbo, 88 bin, yetkili servis bakımlı: 28 bin, 57 bin, 86 binde yağ. Nasıl bulursun?',dict(**KGT,a=krt('Servis kaydı','?28.000 yağ\n?57.000 yağ\n?86.000 yağ')),['Aralık uzun; kayışa baktırırım','Yetkili servis bakımlı, hemen alırım','Kötü, dokunmam'],'Kitapçığa uygun, motora **uzun**. Islak kayış varsa süzgece baktır, temizse al ve aralığı yarıya indir.',['','Servis kaşesi, yağın 29 bin km beklediği gerçeğini değiştirmez.','Baktırmadan kesip atma.']),
  q3('İki aynı 1.4 turbo. Biri “çip” takılı, 140’tan **190 beygire** çıkarılmış; daha hızlı ve aynı fiyat.',dict(**SOK,a=oto(125,238,'hatch','#8a9aa8',t='fabrika',s=.76),b=oto(355,238,'hatch','#c8372d',t='çipli',s=.76)),['Fabrika hâlini','Çipliyi, aynı paraya fazladan güç','Hangisi daha parlaksa'],'Yazılımla artırılan basınç; turboya, pistona ve en çok **kavramaya** biner. Üstelik nasıl sürüldüğünü de anlatır.',['','O gücü parçaların ömründen alır.','Parlaklık bir öğleden sonra sürer.'])))

# ───────── 13
lpg=D('lpg','Tür 3: LPG’li',10,
 A('Gazın yolu',
  T('LPG tankta **sıvıdır**. Regülatörde buharlaşır, basıncı düşer; filtreden geçer; küçük enjektörlerle motora verilir. Motor soğukken benzinle çalışır, 30–40 derecede gaza **geçer**.',**GRJ,a=ob('ekslpg',240,140)),
  T('Regülatörü ısıtan, motorun **sıcak suyu**. O yüzden LPG arızası bazen soğutma suyunda başlar: su eksikse regülatör donar, araba gazda boğulur.',yeni=1,**GRJ,a=ob('ekslpg',240,140,par='reg')),
  T('Gaz, benzin gibi sübapları yıkayıp soğutmaz. Yumuşak yuvalı motorlarda egzoz sübabı zamanla yuvasına **gömülür**: tam kapanmaz, basınç kaçar. LPG’li arabanın en pahalı sorusu budur.',yeni=1,**GRJ,a=sil('supap'))),
 B('adim','Yedi bakış',
  T('Benzin deposunda da benzin olsun: iki yakıtı da **deneyeceksin**.',**GRJ,a=ob('ekslpg',240,140)),
  ZZ('Ruhsat','Yakıt hanesinde **“Benzin-LPG”** yazmalı. Yazmıyorsa montaj projesiz: muayene, sigorta ve ceza sorunu.',**KGT,a=krt('Ruhsat','+Yakıt: BENZİN-LPG')),
  ZZ('Tankın doğum tarihi','Üstündeki etikette **imal** ay/yıl yazar. Muayenede genellikle imalden sonra **10 yıl** aranır. Sekiz yaşındaysa yakın masraf.',**GRJ,a=ob('ekslpg',240,140,par='tank')),
  ZZ('Koku','Bagajda, kaput altında gaz kokusu **yok** olmalı. Bağlantılara sabunlu su sık: baloncuk kaçaktır.',**GRJ,a=yazi(240,180,'🫧',90)),
  ZZ('Geçiş','Benzinden gaza geçerken hafif bir **tık**; sarsılma ya da stop etme değil.',**GRJ,a=ob('ekskad',240,125,v=.14,u='geçiş')),
  ZZ('İki yakıtta rölanti','Benzinde düzgün, gazda titriyorsa sorun **LPG sisteminde**: ucuz. İkisinde de titriyorsa sorun **motorda**.',**GRJ,a=ob('ekskad',150,125,v=.14,t='benzin',u=''),b=ob('ekskad',340,125,v=.14,tit=.03,t='gaz',u='')),
  ZZ('Sübap kontrolü','**Sübap ayarı** (kapanma boşluğu) en son ne zaman ölçüldü? LPG’lide 40–60 binde bir iyi olur. Boşluk **kapanmışsa** gömülme başlamış.',**GRJ,a=sil('supap')),
  ZZ('Montajı kim yaptı?','Markası, faturası, bölgede servisi var mı? Toplama parçalı sistemin **yazılımını** kimse ayarlamaz.',**KGT,a=krt('LPG faturası','+Marka, seri no\n+Montaj belgesi\n+Son filtre: 12 bin km önce',w=290)),giris=1),
 B('kartlar','Parçaların ömrü',
  ZZ('Filtreler','Gaz filtresi her **10–20 bin** kilometrede. Bin lira dolayı. Değişmezse enjektörü bitirir.',i='10–20 bin km',**GRJ,a=ob('ekslpg',240,140,par='fil')),
  ZZ('Gaz enjektörü','60–120 bin. Tıkırtı artar, silindirler dengesiz beslenir, gazda titrer. Takım değişir.',i='60–120 bin km',**GRJ,a=ob('ekslpg',240,140,par='enj')),
  ZZ('Regülatör','80–150 bin. İçindeki **zar** sertleşir: gazda boğulma, gaz kokusu, geç geçiş.',i='80–150 bin km',**GRJ,a=ob('ekslpg',240,140,par='reg')),
  ZZ('Tank ve çok yollu valf','Takvimle yaşlanır; kilometreyle ilgisi yok. Değişim ve **yeniden montaj belgesi** birlikte.',i='imalden 10 yıl',**GRJ,a=ob('ekslpg',240,140,par='tank'))),
 dinle('Suçlu gaz mı, motor mu?',
  ('lpgsis','Dört yıllık LPG montajı. İki yakıtta da dene.',['LPG sistemi','Sübap yuvası gömülmüş','Buji ve bobin'],'Benzinde kusursuz: motor **sağlam**. Filtre, enjektör, ayar: birkaç bin lira ile çözülür. İyi pazarlık malzemesi.',['','Sübap kaçırsaydı **benzinde de** titrerdi.','Kıvılcım iki yakıtta da aynı; benzinde de aksardı.']),
  ('lpgsub','170 bin, 9 yıldır LPG’li. “Gazda biraz titrer, normal” diyor.',['Sübap basınç kaçırıyor','LPG enjektörü kirli','Regülatör zarı sertleşmiş'],'Titreme **iki yakıtta** da var. Kompresyon testi iste. Kapak işi çıkacak; fiyatı bu masraf düşülmüş değilse alma.',['','Benzinde kullanılmayan parça benzinde titretmez.','Regülatör benzinde devre dışıdır.'])),
 tani('LPG’liyi tart',
  q3('Direkt enjeksiyonlu bir turbo motora **ucuz** LPG takılmış. Neden dikkat?',dict(**GRJ,a=sil('enj',direkt=1)),['Benzin enjektörü soğuyamaz','Turbolu motor LPG ile çalışamaz','Dikkat gerekmez'],'Bu motorlarda benzin enjektörü yanma odasının içindedir ve içinden geçen benzinle **soğur**. Uygun sistem gazda da biraz benzin püskürtür. Marka ve montaj yerini sorgula.',['','Çalışır; uygun kit olduktan sonra.','Bu tür, montajın en çok fark ettiği türdür.']),
  q3('Tankın üstünde **“2017/03”** yazıyor. Aralık 2026’dasın. Teklifin?',dict(**GRJ,a=ob('ekslpg',240,140,par='tank',t='imal: 2017/03')),['Tank ve belge parasını düşerim','Daha on yıl var','Tarih önemsiz, araba yeni montajlı'],'Birkaç ay sonra on yılı doluyor. Muayeneden önce yenilemek gerekecek. **Takıldığı** değil, **üretildiği** tarih sayılır.',['','Dokuz yıl dokuz ay geçmiş.','Rafta bekleyen tank da yaşlanır.'])))

# ───────── 14
dizel=D('dizel','Tür 4: dizel, püskürtme ve turbo',10,
 A('Kıvılcımsız motor',
  T('Dizelde buji yok. Hava öyle sıkıştırılır ki **ısınır**; püsküren mazot kendiliğinden yanar. Bunun için yakıt **1.600–2.000 bar** basınçla, saç telinden ince deliklerden verilir.',**GRJ,a=sil('enj',dizel=1)),
  T('Bu iğneleri **enjektör**, basıncı üreten parçayı **yüksek basınç pompası** diye bil. Bir damla su ya da kir ikisini de çizer. O yüzden mazot filtresi faturası sor: 20–30 binde bir.',yeni=1,**GRJ,a=sil('enj',dizel=1,t='enjektör')),
  T('Kural: dizelde motorun kendisi uzun yaşar, **çevresi** pahalıdır. Enjektörler, turbo, çift kütleli volan, kurum filtresi. 150–200 bin arası hepsi **aynı yıllarda** gelir.',yeni=1,**KGT,a=krt('150–250 bin km arası','-4 enjektör\n-Turbo\n-Debriyaj + volan\n-Kurum filtresi',w=270))),
 B('kartlar','Ömür ve belirti',
  ZZ('Enjektör','Kabaca **150–300 bin**. Uzun marş, ritimli vuruntu, siyah duman, artan yağ düzeyi. Revizyonu tanesi 3,5–7 bin; dördü birden düşün.',i='150–300 bin km',**GRJ,a=sil('enj',dizel=1)),
  ZZ('Yüksek basınç pompası','Bozulurken **metal tozu** bırakır; toz bütün sistemi gezer. O zaman pompa, enjektörler, depo, borular birlikte. Dizelin en kötü faturası.',i='seyrek ama ağır',**GRJ,a=krt('Mazot filtresi','-İçinde parlak talaş')),
  ZZ('Turbo','Dizelde kanatçıkları hareketlidir; **kurumla** sıkışır. Yolda birden güç kesilir, kontağı kapatıp açınca döner. Temizlik ya da revizyon.',i='150–250 bin km',**GRJ,a=ob('eksturbo',240,140)),
  ZZ('EGR','Egzozun bir kısmını motora geri yollayan valf. Kurumla dolar: sarsıntılı düşük devir. Temizlenir ya da değişir.',i='100–150 bin km',**DMN,a=ob('eksegz',250,120,r='siyah',q=.6)),
  ZZ('Isıtma bujisi','Kışın ilk marş için havayı ısıtır. Bozuksa soğukta uzun marş ve beyaz duman, **ısınınca hiç**. Ucuz; ama eski motorda sökerken kırılabilir.',i='ucuz',**GRJ,a=sil('buji',dizel=1))),
 A('Enjektörün karnesi',
  T('Motor bilgisayarı rölantide her silindire ufak **düzeltme** yapar: birine biraz fazla, birine biraz az yakıt. Cihazda “enjektör düzeltme” diye görünür, birimi **mg/strok**: her püskürtmede miligram.',**GRJ,a=krt('Enjektör düzeltme','+1. silindir  +0,3\n+2. silindir  −0,5\n-3. silindir  +3,1\n+4. silindir  −0,8',w=280)),
  T('Sıfıra yakın olan iyidir. Çoğu motorda **±1 dolayı** rahat, **±3’e** yaklaşan şüphelidir. Kesin sınır üreticinin kitabındadır; senin aradığın **tek başına** ayrılan satır.',yeni=1,**GRJ,a=krt('Enjektör düzeltme','+1. silindir  +0,3\n+2. silindir  −0,5\n-3. silindir  +3,1\n+4. silindir  −0,8',w=280)),
  T('İkinci test **geri dönüş**: her enjektörün fazla yakıtı küçük şişelere akıtılır. Birinin şişesi öbürlerinin **iki katı** dolduysa içi aşınmıştır.',yeni=1,**GRJ,a=cb(110,55,'1','',c='#d8b23a'),b=cb(200,60,'2','',c='#d8b23a'),c=cb(290,130,'3','',c='#c8573a'),d=cb(380,52,'4','',c='#d8b23a'))),
 dict(t='eksobd',h='Cihaz ekranında av',tur=[
  dict(b='1.6 dizel, 210 bin. Motor sıcak, rölantide. **Şüpheli** satırlara dokun.',sat=[['Motor sıcaklığı','89 °C','85–100 °C',0],['1. enjektör düzeltme','+0,4 mg','±1 dolayı',0],['2. enjektör düzeltme','−3,2 mg','±1 dolayı',1],['3. enjektör düzeltme','+0,9 mg','±1 dolayı',0],['4. enjektör düzeltme','+1,1 mg','±1 dolayı',0,'1,1 sınırın hemen kıyısında; tek başına **sıçrayan** satır başka.'],['Rölanti devri','820','750–900',0]],ex='İkinci enjektör **fazla** püskürtüyor; bilgisayar onu kısıyor. Yağa mazot karıştırır, pistonu yakabilir. Geri dönüş testi iste, revizyon parasını düş.'),
  dict(b='Aynı tip, başka araba. Satıcı “hiç hata kodu yok” diye övünüyor.',sat=[['Kayıtlı hata kodu','0','0',0,'Sıfır olması gereken bu. Ama **ne zaman** sıfırlandı?'],['Kodlar silineli','11 km','yüzlerce km',1],['Akü gerilimi','14,1 V','13,8–14,7 V',0],['Hazırlık testleri','3 / 8 bitti','hepsi bitmiş',1],['Motor sıcaklığı','91 °C','85–100 °C',0]],ex='Kodlar bu sabah **silinmiş**; araba kendini sınamayı bitirememiş. Neyin silindiğini öğrenmenin yolu: elli kilometre sürüp yeniden okumak ya da çıkıp gitmek.')]),
 dinle('Dizeli dinle',
  ('enjektor','1.5 dizel, 230 bin, eski servis arabası. Sabah 7 derece.',['Bir enjektör bozuk','Isıtma bujileri bitmiş','Triger zinciri gevşemiş'],'Isınınca **süren** ritimli vuruntu ve tam gazda siyah bulut. Cihazda düzeltme değerlerine bak; hangisi olduğunu söyler.',['','Isıtma bujisi yalnız **soğukta** dert çıkarır; ısınınca geçerdi.','Zincir ritimli değil, sürekli şıkırdar.'])))

# ───────── 15
filtre=D('filtre','Dizelin egzozu: kurum filtresi',9,
 A('Kendini yakan süzgeç',
  T('2010’dan sonraki dizellerin çoğunda egzozda **kurum filtresi** var (DPF ya da FAP). İnce delikli seramik; siyah dumanı tutar. Dolunca kendini **yakarak** temizler.',**GRJ,a=ob('eksdpf',240,140,kurum=.7)),
  T('Buna **rejenerasyon** denir: egzoz 600 dereceye çıkarılır, on beş dakika kadar sürer. Birkaç yüz kilometrede bir olur. Bunun için **aralıksız** yol gerekir.',yeni=1,**GRJ,a=ob('eksdpf',240,140,kurum=.7,yan=1)),
  T('Hep kısa yolda yarım kalır. Yakılmak için püsküren fazladan mazot **yağa** iner: yağ incelir, düzeyi yükselir. Tıkanma turboyu da boğar.',yeni=1,**GRJ,a=ob('yagcubugu',240,150,v=1.35,t='yağ artıyor!')),
  T('Yanan kurumdan geriye **kül** kalır; o yanmaz, birikir. 150–250 bin arasında filtre külle dolar: sökülüp yıkanır ya da değişir. Yani her filtrenin bir **sonu** var.',yeni=1,**GRJ,a=ob('eksdpf',240,140,kurum=.4,kul=.55))),
 B('kartlar','Dört kontrol',
  ZZ('İçi boşaltılmış mı?','Yasaya aykırı ama yapılıyor: “filtre iptal”. Egzoz ağzı **zift gibi** siyah, gazda duman. Filtreli dizelin borusu içten neredeyse temizdir. Muayenede ve bilgisayarda çıkar.',i='parmağını sür',**DMN,a=ob('eksegz',250,120,r='siyah',q=.9)),
  ZZ('Doluluk','Cihaz **kurum** ve **kül** miktarını gösterir. Kül sınırına yakınsa filtre parasını düş.',i='cihazla',**GRJ,a=ob('eksdpf',240,140,kurum=.5,kul=.6)),
  ZZ('Son temizlik','“Son rejenerasyondan beri” kaç kilometre? 300–800 rahat. Her **100 kilometrede** bir yapıyorsa filtre dolmuş ya da bir sensör bozuk.',i='cihazla',**GRJ,a=krt('Cihaz','+Son temizlik: 410 km önce\n-Ortalama aralık: 95 km',w=290)),
  ZZ('AdBlue','2015 sonrası bazı dizellerde ikinci bir depo: **mavi kapak**. Azot oksidi temizleyen sıvı. Pompa ve depo arızası pahalı; “AdBlue: X km sonra çalışmaz” yazısını kontrol et.',i='mavi kapak',**GRJ,a=yazi(240,180,'💧',100))),
 dict(t='eksobd',h='Filtre ekranı',tur=[
  dict(b='2.0 dizel SUV, 190 bin, “hep şehir içinde, eşim kullandı”. Şüphelileri bul.',sat=[['Kurum doluluğu','% 58','% 0–80',0,'Kurum inip çıkar; yarı dolu olması **olağan**.'],['Kül birikimi','% 92','% 80 altı',1],['Son temizlikten beri','70 km','300–800 km aralık',0,'Yeni temizlenmiş olabilir; tek başına suç değil. **Ortalama** aralık ne diyor?'],['Ortalama temizlik aralığı','105 km','300–800 km',1],['Yağ seviyesi','MAX üstü','MIN–MAX',1]],ex='Kül dolmuş, aralık kısalmış, mazot yağa inmiş. Üçü **aynı** hikâye. Filtre, yağ ve belki turbo. Bu fiyata alınmaz; indirimi de belirsiz.')]),
 tani('Kısa yolun izi',
  q3('Durduğunda fan **deli gibi** dönüyor, koku var, rölanti biraz yüksek. Satıcı telaşsız.',dict(**GRJ,a=ob('panel',240,140,isi=.5,hiz=0)),['Temizlik yarıda kesildi','Motor hararet yapmış, conta gidiyor','Turbo yanmış'],'Bu üçü rejenerasyonun imzası; arıza değil. **Kontağı kapatma**, on dakika daha sür. Ama ne sıklıkta olduğunu cihazdan öğren.',['','İbre ortada; fan filtre için dönüyor.','Turbo siren gibi öter, çekmez.']),
  q3('Egzoz ağzına parmağını sürdün: **kapkara**. 2016 model dizel. Satıcı “dizel bu, olur” diyor.',dict(**DMN,a=ob('eksegz',250,120,r='siyah',q=.6)),['Filtre çıkarılmış olabilir','Olağan, dizelin egzozu hep kara olur','Yalnız yağ yakıyor'],'Filtreli arabada kurum içeride kalır. Kaldırıcıda filtrenin gövdesinde **kaynak izi** aranır. Geri taktırmak onlarca bin lira; muayene ve ceza da cabası.',['','2000 model için doğruydu.','Yağ mavi tüter; is tabakası kurumdur.'])))
