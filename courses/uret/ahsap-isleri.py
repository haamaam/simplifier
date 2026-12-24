from kur import *
K='#b5302a';Y='#2f7d43';OR='#b85a00';M='#2f5a8a';G1='#4a463e'
ID='ahsap-isleri'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Ahşap işleri',sub='',cat='uretim',icon='🪚',theme='yesil',hero='ahsap',flag=True,review=[],units=[]),ensure_ascii=False))
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',17),**k)
def tah(x,y,/,**k): return dict(dict(k='ahtahta',x=x,y=y),**k)
def lam(tur,**k): return dict(dict(k='ahlam',x=240,y=130,tur=tur),**k)
ATO=dict(zf=ob('fon',240,145,z=-9,c='#e9e0cc'),zz=ob('zemin',240,240,z=-8,c='#b0895c'))
def sen(x=120,/,**k): return kisi(x,238,**dict(dict(c='#c8773a',t='sen'),**k))
AC='#fff1cc';YE='#d9f0dd';KI='#f8ded8';MA='#dfe8f4';AH='#efd9b0'

tahta=D('tahta','Tahta canlıydı',10,
 A('Bir demet pipet',
  T('Raf sarkar, masa çatlar, çekmece yazın sıkışır. Bunların nedeni çoğu zaman kötü işçilik değil, **ağacı tanımamaktır**. Bu kurs oradan başlıyor.',**ATO,k=sen(120,yuz='saskin'),c1=ob('cizgi',230,120,x2=330,y2=140,c='#d9b07a',w=14),c2=ob('cizgi',330,140,x2=430,y2=120,c='#d9b07a',w=14)),
  T('Ağaç, suyu kökten yaprağa taşıyan milyonlarca ince borudan oluşur. Bu borulara **lif** denir. Tahtadaki uzun çizgiler onların yönüdür.',yeni=1,a=tah(240,120,w=360,h=110),o=ok(110,215,370,215,'lif yönü',c=K)),
  G('Kesilmiş gövde. Halkaların her biri **bir yıldır**: açık renkli kısım ilkbaharda, koyu kısım yazın büyür. Tahtanın yüzündeki desen, bu halkaların nasıl kesildiğidir.','ahs-halka'),
  T('Bir pipet demetini düşün. **Boyuna** çekince kopmaz. **Enine** ayırmak ise kolaydır. Tahta da öyledir: lif boyunca, enine göre on kat kadar güçlüdür.',yeni=1,a=tah(130,120,w=190,h=60,t='boyuna: güçlü'),b=tah(360,120,w=190,h=60,en=1,t='enine: kolay kırılır'))),
 A('Tahta nefes alır',
  T('Tahta havadaki nemi çeker ve bırakır. Yazın **şişer**, kışın kaloriferde **daralır**. Buna “tahta çalışır” denir ve yüz yıllık masada bile sürer.',a=tah(240,120,w=300,h=90),y=yazi(240,215,'yaz: geniş · kış: dar',19,M)),
  T('Pipet gibi: şişince **boyu** değişmez, **eni** değişir. 40 santim enindeki bir tabla yıl içinde yarım santime yakın oynar; iki metrelik boyu neredeyse hiç.',a=dict(h=112),o=ok(420,64,420,176,'en',c=K,iki=1,tx=26,ty=8),o2=ok(90,196,390,196,'boy: aynı',c=G1,iki=1,ty=26),y=None),
  G('Kurumaya bırakılmış tahtalar. Aralarına çıta konur ki **iki yüzü eşit** kurusun; biri çabuk kurursa tahta kepçe gibi kıvrılır. Aldığın tahtayı da birkaç gün iş yapacağın odada beklet.','ahs-kuru')),
 A('Tahta görünüp tahta olmayanlar',
  T('Ağaçtan olduğu gibi kesilen tahtaya **masif** denir. Güzel ve onarılabilir; ama çalışır.',a=tah(240,120,w=300,h=70,cins='mese',t='masif')),
  G('**Kontrplak**: ince ağaç yaprakları, lifleri birbirine **dik** yapıştırılmış. Her kat komşusunu tutar; bu yüzden neredeyse hiç çalışmaz ve iki yönde de güçlüdür.','ahs-kontrplak'),
  G('**MDF**: ağaç tozu ve tutkal. Düz ve ucuz, suyu hiç sevmez. **Sunta** ise iri talaş ve tutkaldan; en ucuzu ve en zayıfı. İkisinde de **lif yoktur**.','ahs-mdf')),
 dict(t='tani',h='Tahta ne diyor?',tur=[
  dict(b='Bir **kesme tahtasını** iki parçadan yapıştıracaksın. Bir parçanın lifi boydan, ötekininki enden gidiyor. Yaz gelince ne olur?',a=dict(a=tah(150,125,w=170,h=100),b=tah(326,125,w=170,h=100,en=1)),o=['Biri uzar biri uzamaz, çatlar','İkisi birlikte uzar, sorun olmaz','İki kat güçlü bir tahta olur'],ex='Biri o yönde şişer, komşusu şişmez; arada kalan **tutkal hattı** zorlanır. Aynı düzlemde yapıştırılan parçaların lifi aynı yöne bakar.',no=['','Lif boyunca uzama neredeyse yoktur.','Kontrplak bunu ince yapraklarla başarır; kalın parçalar birbirini yener.']),
  dict(b='**Banyo dolabına** kapak yapacaksın, boyanacak. Ucuz olsun diye MDF düşünüyorsun. En zayıf yeri neresi?',a=dict(a=tah(240,120,w=240,h=130,cins='mdf',duz=1,t='MDF kapak')),o=['Su alırsa şişip dağılması','Yazın enine genleşip sıkışması','Lif boyunca ikiye yarılması'],ex='Şişen MDF kuruyunca **eski hâline dönmez**. Banyoda kenarları iyice boyanır ya da suya dayanıklı kontrplak seçilir.',no=['','Lifi yok, bu yüzden çok az oynar.','Yarılacak lif yok.'])]),
 dict(t='ahpanel',h='Tablaya yer bırak',tur=[
  dict(b='Dolap kapağı: ortada 40 santimlik **masif** tabla, çevresinde oyuklu bir çerçeve. Kış, tahta **%7** nemli. Tabla oyuğun içinde serbest. Her yanda kaç milimetre boşluk bırakırsın?',w=400,malz='masif',nem=7,ex='Kışın yapılan kapak yazın **genişler**, o yüzden boşluk gerekir. Tabla çerçeveye yapıştırılmaz; oyuğun içinde yüzer.'),
  dict(b='Aynı kapak, bu kez **yazın** yapıyorsun: tahta %11 nemli. Boşluk yine aynı mı olsun?',w=400,malz='masif',nem=11,ex='Tahta zaten şişkin; bundan sonra daha çok **daralacak**. Aynı kapağın doğru boşluğu, yapıldığı mevsime göre değişir.')],
  ex='Tahtanın nemini ucuz bir ölçer gösterir. Buradaki çalışma oranı ortalama; ağaca ve kesime göre değişir.'),
 A('Ustaların yanıtı',
  G('Bursa Ulu Cami’de bir kapı. Tek büyük tahta yok: birbirine **oyukla geçmiş** onlarca küçük parça. Tekniğin adı **kündekâri**.','ahs-kundekari'),
  G('Bir kündekâri ustası, 20. yüzyıl. Parçalar tek tek kesilip **tutkalsız ve çivisiz** dizilir. Selçuklu’dan beri aynı yöntem.','ahs-usta')),
 S('Altı yüzyıllık bir kündekâri kapı onlarca yaz ve kış gördü. Neden çatlamadı?',['Her parça oyuğunda oynuyor','Küçük parçalar nem almıyor','Parçalar lifsiz ağaçtan kesilmiş'],'Az önce tek tablaya bıraktığın boşluğu usta **her parçaya** bırakmış. Oynama küçük parçalara bölününce hiçbiri zorlanmıyor.'),tag='Yap')

raf=D('raf','Sarkmayan raf',9,
 A('Rafın düşmanı uzunluk',
  T('Yüklenen raf ortasından eğilir. Üst yüzü ezilir, alt yüzü çekilir. Kitap **ağırdır**: bir metre raf 25–30 kilo eder.',**ATO,a=ob('kutu',90,170,w=20,h=140,c='#b98a55'),b=ob('kutu',390,170,w=20,h=140,c='#b98a55'),c1=ob('cizgi',100,130,x2=240,y2=150,c='#d9b07a',w=14),c2=ob('cizgi',240,150,x2=380,y2=130,c='#d9b07a',w=14),y=yazi(240,110,'25 kg',22,K)),
  T('**Uzunluk iki katına** çıkınca, kitaplar da iki kat olur ve sarkma **on altı** kat büyür. Uzun rafın sorunu kalınlık değil, uzunluktur.',yeni=1,a=ob('cubuk',150,215,h=10,w=90,c='#5f9f68',t='80 cm',d='1'),b=ob('cubuk',330,215,h=160,w=90,c='#c8372d',t='160 cm',d='16')),
  T('**Kalınlık iki katına** çıkınca sarkma **sekizde bire** iner. Yani biraz kalınlaştırmak çok işe yarar.',yeni=1,a=ob('cubuk',150,215,h=160,w=90,c='#c8372d',t='15 mm',d='8'),b=ob('cubuk',330,215,h=20,w=90,c='#5f9f68',t='30 mm',d='1')),
  T('Malzeme de önemli. Aynı yükte sunta en çok, sonra MDF, kontrplak, en az **masif** sarkar. Lif rafın **boyunca** gitmeli; enine konan tahta kırılır.',yeni=1,a=ob('cubuk',80,215,h=150,w=70,c='#d3bb8f',t='sunta'),b=ob('cubuk',185,215,h=100,w=70,c='#c9ab7e',t='MDF'),c=ob('cubuk',290,215,h=43,w=70,c='#dcbd86',t='kontrplak'),d=ob('cubuk',395,215,h=33,w=70,c='#e6c48c',t='masif çam'))),
 dict(t='ahraf',h='Kitapları diz',tur=[
  dict(b='80 santimlik raf, 25 kilo kitap, kalınlık **18 mm**. Göz, boyun üç yüzde birinden az sarkmayı fark etmez. Malzemeyi seç, maliyet bütçeyi aşmasın.',L=80,kg=25,malz='sunta',kal=18,sabit=dict(kal=18,destek=0),butce=2.0,ex='Çam, sunta ile aynı kalınlıkta **dört kat** az sarkar. Hazır kitaplıkların rafı çoğu zaman suntadır; ortaları bu yüzden çöker.',no='Bu malzeme bu yüke az geliyor. Lifi rafın boyunca giden bir **malzeme** dene.'),
  dict(b='Raf boyanacak, elinde yalnız **MDF** var. Aynı boy, aynı yük. Bu kez kalınlığı ayarla.',L=80,kg=25,malz='mdf',kal=18,sabit=dict(malz='mdf',destek=0),butce=1.8,ex='Zayıf malzeme kalınlıkla telafi edilir: 18 mm yerine **30 mm** almak sarkmayı beşte bire indirdi.',no='MDF bu kalınlıkta yetmiyor. **Kalınlığı** artır.'),
  dict(b='Duvardan duvara **160 santim**, 50 kilo kitap, masif çam. Önce kalınlaştırmayı dene, sonra başka bir yol ara.',L=160,kg=50,malz='cam',kal=18,sabit=dict(malz='cam'),butce=4.4,ex='Ortaya bir ayak, 160 santimlik rafı iki tane 80’liğe çevirir. En ucuz güçlendirme, **uzunluğu bölmektir**.',no='İki kat uzunluk on altı kat sarkma demek. Kalınlık buna yetişemiyor; **uzunluğu** kısaltmanın bir yolu var mı?')],
  ex='Sayılar öğretmek için yuvarlak, oranlar gerçek. Ustaların kısa kuralı: 18 mm rafı **80 santimden** uzun yapma.'),
 dict(t='tani',h='Atölyede iki raf',tur=[
  dict(b='Müşteri **ayaksız**, 120 santimlik ince bir raf istiyor. Kalın tahta kaba duruyor. Ön kenarın altına boydan boya, dik duran 4 santimlik bir çıta yapıştırdın. İşe yarar mı?',a=dict(a=tah(240,110,w=340,h=16),b=tah(240,134,w=340,h=26,cins='mese',t='ön çıta, dik')),o=['Evet, raf kalınlaşmış olur','Hayır, çıta yalnız süs olur','Evet, ama yalnız suntada'],ex='Kalınlık sarkmayı küpüyle azaltır; dik duran dar bir çıta, yalnız kenarda bile olsa çok iş görür. Önden bakan da rafı **kalın** sanır.',no=['','Dik çıta rafın kalınlığına eklenir.','Bu kural bütün malzemelerde geçerli.']),
  dict(b='Bir tabure oturağını **ince çamdan** kestin. Lif ayaktan ayağa değil, **enine** gidiyor. Oturunca ne beklersin?',a=dict(a=tah(240,115,w=220,h=80,en=1,t='lif enine')),o=['Lif boyunca ikiye ayrılır','Sarkar ama asla kırılmaz','Hiç fark etmez, tahta tahtadır'],ex='Pipet demetinin **yanına** basmak gibi. Oturakta, rafta, merdivende lif her zaman iki destek arasında uzanır.',no=['','Enine zayıf olan tahta uyarmadan kırılır.','İki yön arasında on kat fark var.'])]),
 S('160 santimlik sarkan bir raf için en ucuz ve en etkili çare hangisi?',['Ortasına bir destek koymak','Rafı ters çevirmek','Kalın bir kat vernik sürmek'],'Ters çevirince birkaç ay düz görünür, sonra öteki yana sarkar. Vernik ise **taşımaz**, yalnız korur.'),tag='Yap')

olcu=D('olcu','Ölç, çiz, kes',10,
 A('Çizgi nereye?',
  T('Ustaların ilk kuralı: **iki kez ölç, bir kez kes**. Kısa kesilen tahta uzamaz. Hatanın çoğu testerede değil, kalemde başlar.',**ATO,k=sen(110),a=tah(320,150,w=230,h=50),y=ob('cizgi',360,120,x2=360,y2=180,c=K,w=3)),
  T('**Gönye**: iki kolu tam 90 derece duran alet. Çizgi onunla çekilir. Göz kararı “dik” olan bir kesim, dört köşeli kutuda mutlaka açık verir.',yeni=1,a=tah(240,150,w=320,h=80),g1=ob('cizgi',200,96,x2=200,y2=200,c='#6b7380',w=12),g2=ob('cizgi',200,96,x2=320,y2=96,c='#6b7380',w=12),y=yazi(356,102,'gönye',17,M)),
  T('Her seferinde metreyle ölçme. İlk parçayı doğru kes, ötekilere **onu örnek** al. Dört ayağın hepsi 45,1 santim olabilir; önemli olan **eşit** olmaları.',yeni=1,a=tah(200,80,w=240,h=30,cins='mese',t=''),b=tah(200,140,w=240,h=30),c=tah(200,200,w=240,h=30),o=ob('cizgi',320,60,x2=320,y2=220,c=K,w=3),y=yazi(390,145,'hepsi\nilkine göre',17,K))),
 A('Testere tahta yer',
  T('Testerenin açtığı yarığa **testere izi** denir. Genişliği 2–3 milimetre; o kadar tahta talaş olur. Çizginin **neresinden** kestiğin bu yüzden önemlidir.',a=tah(240,120,w=340,h=70),b=ob('kutu',240,120,w=10,h=84,c='#b5302a',cc='#b5302a'),y=yazi(240,215,'3 mm talaş',20,K)),
  T('İşine yarayacak parça çizginin bir yanında, atık öteki yanındadır. Testereyi çizginin **atık yanına** koy. Atığa bir çarpı çiz, karışmasın.',yeni=1,a=tah(160,120,w=200,h=70,t='işe yarayan'),b=tah(355,120,w=170,h=70,cins='sunta',t='atık'),x=ob('carpi',355,120,w=18),c=ob('cizgi',261,76,x2=261,y2=164,c=K,w=3))),
 dict(t='ahkesim',h='Tahtayı paylaştır',tur=[
  dict(tip='boy',L=2400,n=3,alt=770,ust=800,bas=800,b='2400 milimetrelik tahtadan **üç eşit raf** çıkacak. Üçe bölersen 800 eder. Boyu ayarla: hepsi çıksın, boşuna da kısalmasın.',ex='İki kesim **6 mm** yedi; üç rafa 2394 kaldı, her biri 798. 800 diye başlayan, son rafı 794 bulur ve hepsini yeniden keser.'),
  dict(tip='pay',L=2400,n=2,p=[1200,900,800,690,600,550],b='Altı parça, iki tahta. Her parçaya dokunup **hangi tahtadan** çıkacağını seç. Kesim izlerini de hesaba kat.',ex='Buna **kesim planı** denir. Tahta almadan önce kâğıtta yapılır; çoğu zaman bir tahta tasarruf ettirir.')],
  ex='Büyük parçayı önce yerleştir. Küçükler her boşluğa sığar, büyükler sığmaz.'),
 A('El testeresi',
  G('Bizim testereler **iterken** keser. Dişleri ileriye bakar. Geri çekerken bastırma; dişi köreltir, kesimi çarpıtır.','ahs-testere'),
  G('Japon testeresi ise **çekerken** keser. Gerilen ağız bükülmez, bu yüzden daha ince olabilir. İnce iz, az talaş, temiz kesim: yeni başlayan için kolaydır.','ahs-japon'),
  T('Başlangıç: başparmağını siper et, dişi çizgiye koy, birkaç kısa ve **hafif** hareketle bir yuva aç. Sonra testerenin bütün boyunu kullan. Bastırma, bırak dişler yesin.',yeni=1,a=ob('ahtestere',240,120,s=1.1)),
  G('**İşkence**: tahtayı tezgâha sıkan kelepçe; türü çoktur. Oynayan tahta hem eğri kesilir hem elini keser. Son santimde atık parçayı tut, yoksa kopup lif sıyırır.','ahs-iskence')),
 dict(t='tani',h='Kesim neden kötü çıktı?',tur=[
  dict(b='Dört ayak kestin. Hepsini metreyle **tek tek** ölçtün. Tabure bir köşeden sallanıyor. En olası neden?',a=dict(a=ob('ahtab',240,220,h=130)),o=['Her ölçüde küçük bir fark oldu','Testere izi 3 milimetreydi','Ayakların lifi boyuna gidiyordu'],ex='Dört ayrı ölçüm, dört küçük hata. İlk ayağı örnek alsaydın hata **hepsinde aynı** olur, tabure düz dururdu.',no=['','İz hepsinde aynıydı.','Ayakta lif zaten boyuna olmalı.']),
  dict(b='Raf 80 santim olacaktı, **3 milimetre kısa** çıktı. Ölçü doğru, çizgi doğru. Ne oldu?',a=dict(a=tah(240,125,w=300,h=60),b=ob('kutu',330,125,w=9,h=76,c='#b5302a',cc='#b5302a')),o=['Çizginin yanlış yanından kesildi','Tahta kesilirken nemden kısaldı','Gönye 90 derece değildi'],ex='Üç milimetre tam bir **testere izidir**. İz, işe yarayan parçadan yenmiş.',no=['','Tahta boyuna kısalmaz.','Bozuk gönye eğri kesim yapar, boyu eşit kısaltmaz.'])]),
 S('Marketten kestirilen altı parça alıyorsun. Kâğıda ne yazarsın?',['Net boylar, izi siz hesaba katın','Her boya onar milimetre eklenmiş hâli','Yalnız toplam uzunluk'],'Kesim makinesinin izi de 3–4 mm. Görevli bunu programa girer; sen **bitmiş** boyu verirsin. Eklersen her parça uzun çıkar.'),tag='Yap')

rende=D('rende','Life göre çalışmak',8,
 A('Kediyi ters okşamak',
  T('Lif çoğu zaman tahtanın yüzüne tam paralel değildir; hafifçe **yükselerek** yüzeye çıkar. Yandan bakınca eğik çizgiler görürsün.',a=ob('ahrende',240,120,dur=1)),
  T('Rendeyi lifin **yükseldiği yöne** sür: bıçak lifleri yatırarak keser, kâğıt gibi uzun bir talaş çıkar.',a=dict(dur=0,t='lif yönünde')),
  T('Ters yönde bıçak lifin altına girer, kaldırır ve **koparır**. Yüzey çukur çukur olur. Çare kuvvet değil: tahtayı çevir.',yeni=1,b=ob('ahrende',240,120,kars=1,t='life karşı: koparır')),
  G('**Rende**: altından çok az çıkan bir bıçak. Yüzeyi düzler ve inceltir. Bıçak bir kâğıt kalınlığı kadar çıkmalı; fazlası takılır.','ahs-rende')),
 A('Zımpara da bir kesicidir',
  G('Zımpara kâğıdının numarası **kum** sıklığıdır. Küçük sayı iri kumdur: 80 hızlı yer, derin çizer. 120 orta. 180–240 ince: çizgiyi siler.','ahs-zimpara'),
  T('Numara **atlama**. 180, 80’in derin çizgisini silemez; yalnız parlatır. Çizgi, cila sürünce ortaya çıkar. Her kâğıt, bir öncekinin izini silene kadar çalışır.',yeni=1,a=ok(100,130,220,130,'80 → 120',c=Y),b=ok(260,130,380,130,'120 → 180',c=Y),x=yazi(240,215,'80 → 180: çizik kalır',20,K)),
  T('Her zaman **lif boyunca** zımparala. Enine giden her tane, lifleri keser ve gözle görünen bir çizik bırakır.',yeni=1,a=tah(130,120,w=190,h=80,t='boyunca'),b=tah(360,120,w=190,h=80,t='enine'),o=ok(60,120,200,120,c=Y,iki=1),o2=ok(360,90,360,150,c=K,iki=1),t1=ob('tik',130,60,w=14),x1=ob('carpi',360,60,w=13))),
 dict(t='tani',h='Hangi yöne?',tur=[
  dict(b='Rende her itişte **takılıyor**, yüzeyde küçük çukurlar var. Yandan bakıyorsun: çizgiler sana doğru yükseliyor. Ne yaparsın?',a=dict(b=ob('ahrende',240,120,kars=1)),o=['Öteki uçtan rendelerim','Bıçağı biraz daha çıkarırım','Daha çok bastırırım'],ex='Lif sana doğru yükseliyorsa sen **ona karşı** itiyorsun. Çevirince aynı bıçak, aynı kuvvet temiz keser.',no=['','Daha derin giren bıçak daha büyük parça koparır.','Kuvvet koparmayı artırır.']),
  dict(b='Masayı 80, sonra doğrudan 220 ile zımparaladın. Elinle pürüzsüz. **Vernik** sürünce yüzlerce çizgi belirdi. Neden?',a=dict(a=tah(240,120,w=320,h=100,cins='mese'),y=yazi(240,215,'80 → 220',22,K)),o=['80’in çizgileri altta kalmıştı','Vernik tahtayı çizdi','Tahta yaz geldiği için şişti'],ex='El, 80’in izini 220’nin düzlüğü altında duymaz. Vernik ışığı kırınca göz görür. Arada **120 ve 180** gerekirdi.',no=['','Vernik sıvıdır, çizmez.','Şişme çizgi yapmaz.']),
  dict(b='İki tahta çerçevede **dik** birleşiyor; birinin lifi yatay, ötekininki dikey. Son zımparada hangi sırayla gidersin?',a=dict(a=tah(180,130,w=200,h=60),b=tah(320,130,w=70,h=170,en=1)),o=['Sırayla, her birini kendi lifince','İkisini birden çapraz bir hareketle','Yalnız birleşme çizgisini, daireyle'],ex='Önce **içeri giren** parçayı, sonra ona dayanan parçayı kendi lifi boyunca. Taşan çizikleri ikinci geçiş siler.',no=['','Çapraz gidiş ikisini de enine çizer.','Daire, her yöne çizik demektir.'])]),
 S('Zımparadan sonra tahtayı nemli bezle silip kurutuyor, sonra son kez ince zımpara yapıyorlar. Ezilen lifler suyla kabarır. Bu ne işe yarar?',['Kabarma ciladan önce olup biter','Tahtanın rengi kalıcı olarak açılır','Tahta bir daha hiç nem almaz'],'Yapmazsan ilk kat su bazlı vernik aynı işi yapar ve yüzey **diken diken** olur. Lifi şimdi kaldır, şimdi kes.'),tag='Yap')

birlesim=D('birlesim','Parçaları birleştirmek',11,
 A('Tutkalın sırrı',
  T('Beyaz ahşap tutkalı, tahtanın kendisinden **güçlüdür**; ama yalnız lifler yan yana durunca. Yan yüzleri yapıştırılmış iki tahtayı kırarsan başka yerden kırılır.',a=tah(240,95,w=300,h=50),b=tah(240,146,w=300,h=50,cins='mese'),y=yazi(240,220,'yan yüze yan yüz: çok güçlü',19,Y)),
  T('Tahtanın **ucunda** ise borular açıktır. Tutkal içeri emilir, yüzeyde bir şey kalmaz. Uç uca yapıştırma elle kopar.',yeni=1,l=lam('alin',ac=0.5,t='uca tutkal: zayıf')),
  T('Tutkal sıkıştırılmak ister: ince bir çizgi hâlinde taşana kadar **işkenceyle** sık, yarım saat bekle, taşanı nemli bezle sil. Tam güç için bir gün.',yeni=1,a=tah(240,110,w=260,h=40),b=tah(240,151,w=260,h=40,cins='mese'),c=ob('kutu',150,130,w=16,h=130,c='#6b7380'),d=ob('kutu',330,130,w=16,h=130,c='#6b7380'))),
 A('Dört birleşme',
  T('**Vida**: en kolayı. Önce vidanın gövdesinden ince bir **kılavuz delik** aç; yoksa tahta lif boyunca yarılır. Sürekli esneyen yerde deliğini genişletip gevşer.',l=lam('vida',t='vida')),
  G('**Kavela**: yuvarlak ahşap çubuk. Üstündeki oluklar tutkalın yayılması için. Hazır mobilyadan çıkan küçük silindirler budur.','ahs-kavela'),
  T('İki parçaya **karşılıklı** delik açılır, kavela tutkalla ikisine birden girer. Dışarıdan hiçbir şey görünmez.',yeni=1,l=lam('kavela',t='kavela')),
  T('**Lamba-zıvana**: bir parçanın ucunda dil, ötekinde ona uyan yuva. Dil geniş olduğu için **yana eğilmeye** çok dayanır. Sandalye ayakları böyledir.',yeni=1,l=lam('zivana',t='lamba-zıvana')),
  G('**Kırlangıç kuyruğu**: ucu genişleyen dişler. Tutkal kurusa bile **çekince çıkmaz**, çünkü geniş uç dar yerden geçemez. Eski çekmecelerin önüne bak.','ahs-kirlangic'),
  T('Hangisi? İki soru sor. Kuvvet parçayı **çekiyor** mu, **eğiyor** mu? Ve ne kadar? İşi gören **en kolay** birleşme, doğru birleşmedir.',yeni=1,a=kt(130,120,'çekme\nçekmece önü',190,84,MA),b=kt(350,120,'eğme\nsandalye ayağı',190,84,AC))),
 dict(t='ahbirles',h='Birleşmeyi zorla',tur=[
  dict(b='Atölye için **alet kutusu**. Köşelere en çok 15 kilo çekme biner; görünüşü önemli değil.',yon='cek',kg=15,ex='Vida burada yeterli. Kırlangıç da tutardı, ama iki saatini alırdı.'),
  dict(b='Salon için **kitaplık**. Raf ile yan levha arasında 30 kilo eğme var ve dışarıdan **hiçbir şey görünmesin**.',yon='egil',kg=30,giz=1,ex='İki kavela ve tutkal, dışı tertemiz. Delikleri karşılıklı getirmek için ucuz bir **kavela mastarı** işi kolaylaştırır.'),
  dict(b='**Sandalye** ayağı ile oturak kuşağı. Biri arkaya yaslanınca birleşmeyi 70 kiloyla eğiyor, yıllarca.',yon='egil',kg=70,ex='Zıvananın geniş dili yükü büyük bir yüzeye yayar. Vidalı sandalye bir yılda **gıcırdamaya** başlar.'),
  dict(b='Dolu bir **çekmecenin önü**. Her gün 80 kiloya varan ani çekişler geliyor.',yon='cek',kg=80,ex='Kuyruk, çekiş yönüne **kapalı** tek birleşmedir. Yüzyıllık çekmeceler tutkalı kurusa da bu yüzden dağılmaz.')],
  ex='Kilolar öğretmek için yuvarlandı; sıralama ve neden gerçek.'),
 dict(t='tani',h='Bu birleşme neden bozuldu?',tur=[
  dict(b='Tahtanın **ucuna yakın** bir yere vidayı doğrudan sürdün. Tahta, vidadan uca kadar lif boyunca yarıldı.',a=dict(a=tah(240,120,w=320,h=60),v=ob('daire',370,120,w=8,c='#6b7380'),c=ob('cizgi',370,120,x2=400,y2=122,c=K,w=4)),o=['Kılavuz delik açılmamış','Vida tahtaya göre kısaymış','Tutkal kurumadan vidalanmış'],ex='Vida lifleri **kama** gibi iter. Kılavuz delik ona yer açar. Uca yakınsa vidanın sivri ucunu biraz körletmek de yardım eder.',no=['','Kısa vida yarmaz, tutmaz.','Yarığın tutkalla ilgisi yok.']),
  dict(b='Geniş **masif masa tablasını**, alttaki çerçeveye boydan boya yapıştırdın. İlk kış ortadan çatladı.',a=dict(a=tah(240,100,w=340,h=70,cins='mese'),b=tah(240,150,w=300,h=22),c=ob('cizgi',90,102,x2=390,y2=98,c=K,w=4)),o=['Tabla daralacak yer bulamamış','Tutkal tahtadan zayıf kalmış','Tabla fazla kalın seçilmiş'],ex='Tabla enine daralmak istedi, çerçeve bırakmadı. Tabla, **uzun delikli** küçük parçalarla vidalanır: tutar ama kaymasına izin verir.',no=['','Tersi oldu: tutkal tuttu, tahta çatladı.','Kalınlık çatlatmaz.'])]),
 S('Eski bir çekmecenin tutkalı tamamen kurumuş, yine de önü yerinden çıkmıyor. Hangi birleşme olmalı?',['Kırlangıç kuyruğu','Kavela ve tutkal','Uç uca tutkal'],'Tutkala değil **biçime** dayanan tek seçenek bu. Usta işini, malzemesi eskidiğinde de tutacak gibi kurmuş.'),tag='Yap')

cila=D('cila','Koruyan son kat',8,
 A('Cila neden var?',
  T('Çıplak tahta suyu, yağı ve kahve lekesini içine çeker. Cila bu boruların ağzını kapatır. **Hiçbiri** nemi bütünüyle durdurmaz; yalnız yavaşlatır.',a=tah(130,120,w=190,h=80,t='çıplak'),b=tah(360,120,w=190,h=80,cins='mese',t='cilalı'),d=ob('daire',130,110,w=16,c='#7a4a2a')),
  T('**Yağ** (keten, tung): tahtanın içine girer. Doğal durur, çizilince o yere yeniden sürersin. Bardak izine karşı zayıftır.',yeni=1,a=kt(120,120,'yağ\niçine girer',180,90,AH),b=kt(360,120,'onarımı kolay\nsuya zayıf',190,90,YE)),
  T('**Vernik**: üstünde sert bir film yapar. Su ve ısıya dayanır. Çizilirse bütün yüzeyi zımparalaman gerekebilir.',a=dict(t='vernik\nüstünde film'),b=dict(t='suya güçlü\nonarımı zor',c=MA)),
  T('**Balmumu**: güzel kokar, ipek gibi olur, neredeyse hiç korumaz. Yağın ya da verniğin üstüne **son dokunuş** olarak sürülür.',a=dict(t='balmumu\nson dokunuş'),b=dict(t='yumuşak\nkorumaz',c=KI))),
 A('Yangın çıkaran bez',
  T('Keten yağı kururken havadaki oksijenle birleşir ve **ısı** çıkarır. Buruşturulup çöpe atılan yağlı bez, bu ısıyı içinde tutar ve saatler sonra **kendi kendine** alev alabilir.',**ATO,a=ob('daire',240,206,w=30,c='#c9a25a'),b=ob('daire',240,172,w=15,c='#ff8a1f'),y=yazi(240,80,'kibrit yok, yine de yanar',19,K)),
  T('Kural: yağlı bezi **açıp tek kat** halinde dışarıda kurut ya da su dolu kapaklı bir kutuya koy. Atölye yangınlarının bilinen nedenlerindendir.',yeni=1,**ATO,l=ob('cizgi',80,90,x2=400,y2=90,c='#4a3f2c',w=3),a=ob('kutu',160,122,w=60,h=60,c='#d9c08a'),b=ob('kutu',240,122,w=60,h=60,c='#d9c08a'),c=ob('kutu',320,122,w=60,h=60,c='#d9c08a'))),
 dict(t='fmsort',q='Hangi cila?',b='Üç cilanın huyunu biliyorsun. Bu eşyaya hangisi en çok yakışır?',bins=[dict(k='y',n='Yağ'),dict(k='v',n='Vernik'),dict(k='b',n='Yalnız balmumu')],items=[
  dict(i='☕',t='Her gün sıcak bardak konan, çocukların su döktüğü yemek masası.',a='v',ex='Su ve ısı: **film** gerekir. Mat vernik, plastik gibi görünmeden korur.',no='Hangisi suya ve ısıya en dayanıklıydı?'),
  dict(i='🔪',t='Bıçak darbesi alan kesme tahtası.',a='y',ex='Bıçak filmi **çizip soyar**, parçası yemeğe karışır. Gıdaya uygun mineral yağ ayda bir yenilenir.',no='Film, bıçağın altında ne olur?'),
  dict(i='🖼️',t='Duvarda duran, kimsenin dokunmadığı küçük çerçeve.',a='b',ex='Koruma gerekmiyor; yalnız **yumuşak parlaklık**.',no='Bu eşyanın korunmaya ihtiyacı var mı?'),
  dict(i='🪑',t='Sık çizilen, yerinde onarılacak ahşap sandalye.',a='y',ex='Çizilen yeri zımparala, yağ sür, **bitti**. Vernikte bütün sandalye sökülürdü.',no='Hangisi yer yer onarılabilirdi?'),
  dict(i='🛁',t='Banyodaki ahşap raf.',a='v',ex='Buhar her yüzden girer; **alt yüzü ve kenarları** da verniklemek şart.',no='Banyonun en büyük derdi ne?')]),
 dict(t='isle',h='Vernik kat kat',b='Sehpa zımparalandı. Dükkândaki gibi pürüzsüz bir vernik için **sırayı** kur.',a=dict(**ATO,a=tah(240,130,w=320,h=90,t='zımparalı sehpa')),**{'is':[
  dict(t='Tozu nemli bezle al, odayı sakinleştir',ok='Havada uçuşan toz, ıslak verniğe konup **pütür** olur.',a=dict(a=dict(t='tozsuz'))),
  dict(t='İlk katı ince sür, lif boyunca',ok='İnce kat çabuk kurur, akmaz. Tahta bu katı **içti**.',er='Tozun üstüne vernik sürersen onu yüzeye hapsedersin.',a=dict(a=dict(cins='mese',t='1. kat'))),
  dict(t='Kuruyunca 240’la hafifçe geç',ok='Kabaran lifler gitti. Yüzey matlaştı ama düzleşti; yeni kat da daha iyi **tutunur**.',er='Zımparalanacak bir kat henüz yok.',a=dict(a=dict(t='mat ve düz'))),
  dict(t='Tozu al, ikinci katı sür',ok='Şimdi parlaklık geldi.',er='Kabarık lifin üstüne kat atarsan pütür **büyür**.',a=dict(a=dict(t='2. kat'))),
  dict(t='Bir gün bekle, masaya koy',ok='Dokununca kuru olmak yetmez; **sertleşmesi** günler sürer.',er='Yaş verniğe konan bardak iz bırakır.',a=dict(a=dict(t='bitti')))]},ex='İki üç ince kat, bir kalın kattan her zaman iyidir.'),
 S('Akşam keten yağıyla masa yağladın. Elinde üç yağlı bez kaldı. Ne yaparsın?',['Açıp dışarıda tek tek asarım','Katlayıp çöp kutusuna atarım','Bir poşete koyup dolaba kaldırırım'],'Yayılan bez ısısını havaya verir. Çöp ve poşet ise onu **yorgan gibi** sarar.'),tag='Yap')

tabure=D('tabure','İlk tabureni kur',10,
 A('Bir tabure ne ister?',
  T('Tabure küçük ama acımasızdır: üstüne 100 kilo oturur, yana uzanır, arkaya yaslanır. Bu yüzden bütün öğrendiklerin **aynı anda** gerekir.',**ATO,a=ob('ahtab',330,238,h=120),k=sen(120)),
  T('Ayakları hafifçe **dışa aç**. Böylece yere bastığı alan büyür. Ağırlık bu alanın içinde kaldıkça tabure devrilmez.',yeni=1,a=ob('ahtab',130,220,h=130,aci=0,t='dik: dar taban'),b=ob('ahtab',350,220,h=130,aci=12,t='açık: geniş taban')),
  T('**Kayıt**, ayakları birbirine bağlayan yatay çubuktur. O olmazsa dört ayak yalnız üstten tutulur ve hepsi birden yana yatar.',yeni=1,a=ob('ahtab',130,220,h=130,ray=0,t='kayıtsız'),b=ob('ahtab',350,220,h=130,ray=2,t='kayıtlı')),
  T('Neden işe yarar? Dört çubukluk bir kare elinde **eşkenar dörtgene** kayar. Kayıt, birleşme sayısını iki katına çıkarır; her biri eğilmeye karşı bir kol daha olur.',yeni=1,a1=ob('cizgi',90,80,x2=190,y2=80,w=9,c='#a8713f'),a2=ob('cizgi',70,200,x2=170,y2=200,w=9,c='#a8713f'),a3=ob('cizgi',90,80,x2=70,y2=200,w=9,c='#a8713f'),a4=ob('cizgi',190,80,x2=170,y2=200,w=9,c='#a8713f'),b1=ob('cizgi',300,80,x2=400,y2=80,w=9,c='#a8713f'),b2=ob('cizgi',300,150,x2=400,y2=150,w=9,c='#c98a4a'),b3=ob('cizgi',300,80,x2=300,y2=200,w=9,c='#a8713f'),b4=ob('cizgi',400,80,x2=400,y2=200,w=9,c='#a8713f'))),
 dict(t='ahtabure',h='Otur ve yana uzan',tur=[
  dict(b='45 santimlik **tabure**. Ayakların açısını ve kayıtları ayarla. Oturan kişi yana uzanacak.',h=45,e=18,ex='On derece dolayı bir açı ve dört yanda kayıt. Marangozlar açıyı ölçmek yerine **şablon** kullanır: hepsi aynı olsun yeter.'),
  dict(b='Bu kez 75 santimlik **bar taburesi**. Kişi yüksekte oturuyor ve daha çok uzanıyor. Ama ayaklar da daha uzun: fazla açarsan herkes takılır.',h=75,e=26,ex='Yükseldikçe iki sınır birbirine **yaklaşır**: devrilmeyen açı ile takılınmayan açı. Bar taburelerinin zor bir iş olması bundandır.')],
  ex='Aynı kural vinçte, kamyonda ve karavanda geçerli: ağırlık merkezi yükseldikçe **taban genişler**.'),
 dict(t='isle',h='Tabureni topla',b='Parçalar kesildi: oturak, dört ayak, dört kayıt. Zıvanalar açıldı. **Hangi sırayla** birleştirirsin?',a=dict(**ATO,a=yazi(240,120,'9 parça',26,OR)),**{'is':[
  dict(t='Hepsini tutkalsız kur, dene',ok='Bir kayıt yarım milimetre uzunmuş; şimdi düzelttin. Tutkaldan sonra **geri dönüş** yok.',a=dict(a=dict(t='kuru deneme'))),
  dict(t='Sök, iç yüzleri zımparala',ok='Kurulduktan sonra köşelere zımpara **giremez**.',er='Önce uyduklarını gör; uymayanı zımparalamak boşa gider.',a=dict(a=dict(t='içler temiz'))),
  dict(t='İki yan çerçeveyi tutkalla, sık',ok='İki ayak ve bir kayıt: düz zeminde, **gönyede**. Bir gecede kurudu.',er='İç yüzler hâlâ kaba.',a=dict(a=ob('ahtab',240,220,h=120,ray=1,t='yan çerçeveler'))),
  dict(t='İkisini kalan kayıtlarla birleştir',ok='Dokuz parçayı aynı anda tutmaya çalışmadın; tutkal da **kurumadan** yetişti.',er='Önce yanlar kendi başına dursun.',a=dict(a=dict(ray=2,t='ayakta'))),
  dict(t='Oturağı oynayabileceği gibi bağla',ok='Uzun delikli parçalarla vidaladın: masif oturak yazın **genişleyebilir**.',er='Oturak, ayakta duran bir çerçeveye konur.',a=dict(a=dict(t='oturak takıldı'))),
  dict(t='Düz yere koy, sallanan ayağı kısalt',ok='Üç ayağın altına ince karton sürdün, dördüncüyü çizdin, kestin. **Sallanmıyor**.',er='Bütün parçalar yerinde olmadan ayak ölçülmez.',a=dict(a=dict(t='bitti')))]},ex='Üç şeyi unutma: kuru dene, küçük gruplar hâlinde tutkalla, **oturağı serbest** bırak.'),
 dict(t='tani',h='Bir yıl sonra',tur=[
  dict(b='Tabure yalnız **bir yöne** sallanıyor; öteki yön taş gibi. Neresine bakarsın?',a=dict(a=ob('ahtab',240,220,h=130,ray=1)),o=['O yöndeki kayıtlara','Oturağın cilasına','Ayakların açısına'],ex='Kayıt kendi doğrultusunu tutar. Gevşeyen zıvanayı sök, eski tutkalı **kazı**, yenisini sür. Yeni tutkal eski tutkala tutunmaz.',no=['','Cila taşımaz.','Açı değişmez; iki yönde de aynıydı.']),
  dict(b='Kışın oturağın ortasında **lif boyunca** ince bir çatlak belirdi. Oturak ayaklara doğrudan yapıştırılmıştı.',a=dict(a=tah(240,120,w=260,h=110,cins='mese'),c=ob('cizgi',130,122,x2=350,y2=118,c=K,w=4)),o=['Daralmak istedi, bırakılmadı','Üstüne çok ağır biri oturdu','Tahta fazla sert bir ağaçtandı'],ex='Kırılma oturunca, enine ve aniden olurdu. Bu ise **kışın**, sessizce: ilk dersteki tabla.',no=['','Ağırlık çatlağı iki ayak arasında ve ani olur.','Sertlik çalışmayı önlemez.'])]),
 S('Dört ayaklı tabure eğri zeminde sallanır, üç ayaklı sallanmaz. Öyleyse neden hepsi üç ayaklı değil?',['Yana uzanınca kolay devrilir','Üç ayak ağırlığı taşıyamaz','Yapımı çok daha pahalıdır'],'Üç nokta her zaman yere basar; ama üçgenin kenarı, karenin kenarına göre merkeze **daha yakındır**. Ahırda üç ayak, mutfakta dört.'),tag='Yap')

basla=D('basla','Tezgâhın başına geç',8,
 A('Önce parmakların',
  T('El testeresiyle bile üç kural: tahta **sabit**, eller bıçağın **arkasında**, gözlük takılı. Keskin alet kör aletten güvenlidir; kör alet zorlatır, zorlanan el **kayar**.',**ATO,k=sen(110),a=tah(310,150,w=220,h=46),b=ob('kutu',240,150,w=16,h=90,c='#6b7380'),y=yazi(320,80,'eller bıçağın arkasında',17,K)),
  T('İnce **toz** görünmez ama ciğerde kalır. Meşe ve kayın tozu kanser yapan maddeler listesindedir; MDF tozunda tutkal da vardır. **FFP2 maske** tak, pencereyi aç.',yeni=1,a=kt(120,120,'zımpara tozu',180,80,KI),b=kt(360,120,'FFP2 maske\naçık pencere',190,80,YE),o=ok(216,120,260,120)),
  T('Daire testere ve freze başka bir dünya. İlk işlerini **el aletiyle** yap, düz kesimi markete bırak. Makineyi videodan değil, yanında duran birinden öğren.',yeni=1,a=kt(120,120,'el aletleri\nşimdi',180,84,YE),b=kt(360,120,'daire testere\nöğreten biriyle',190,84,KI))),
 A('On alet yeter',
  T('Ölçmek için **metre ve gönye**. Kesmek için **Japon testeresi**. Delmek ve vidalamak için **akülü matkap**.',a=kt(90,120,'ölç\nmetre, gönye',140,84,MA),b=kt(240,120,'kes\ntestere',140,84,AH),c=kt(390,120,'del\nmatkap',140,84,AC)),
  T('Tutmak için dört **işkence**. Bitirmek için **zımpara takozu**, tutkal ve bir kutu yağ. Rende ve iskarpela, yani düz ağızlı oyma bıçağı, ikinci ayın işi.',a=dict(t='tut\n4 işkence'),b=dict(t='bitir\nzımpara, yağ'),c=dict(t='sonra\nrende, iskarpela')),
  T('Tahta seçerken ucundan, **tek gözle** boyuna bak: yay gibi mi, burgu gibi mi? Büyük budak kırılma yeridir. Islak ve ağır tahta evde **eğilecektir**.',yeni=1,**ATO,a=tah(250,120,w=330,h=40),b=ob('daire',330,120,w=11,c='#6b4526'),y=yazi(330,180,'budak',17,K),o=ok(40,120,78,120,'bak',c=M,ty=-4))),
 karar('İlk proje',
  dict(z='Cumartesi, yapı market',b='Bütçen kısıtlı. İlk işin ne olsun?',a=dict(**ATO,a=sen(120),b=tah(340,140,w=170,h=24)),
   o=[['Küçük bir raf ya da kutu','Üç kesim, dört vida, bir kat yağ. Pazar akşamı duvarda duruyordu.'],['Altı kişilik meşe masa','Kereste pahalı, parça çok. İki hafta sonra yarım kalmıştı; sen de önce **küçük bir kutu** yaptın.']]),
  dict(z='Tahta reyonu',b='İki çam tahta var. Biri ucuz, budaklı ve hafif **burgulu**. Öteki yüzde otuz pahalı, düz.',a=dict(b=dict(w=150),c=tah(340,190,w=150,h=24,cins='mese')),
   o=[['Düz olanı alırım','Kesimler oturdu. Fark, bir akşamlık emeğinden **ucuzdu**.'],['Ucuzu alır, düzeltirim','Burguyu rendeyle almak bir günün gitti, tahta 18’den 13 milimetreye indi.']]),
  dict(z='Pazar akşamı',b='Raf bitti. Bir köşede **iki milimetrelik** boşluk var. Yalnız sen görüyorsun.',a=dict(c=None,b=dict(w=190,t='ilk raf')),
   o=[['Altına tarihi yazar, asarım','Üç yıl sonra o boşluğa bakıp ne kadar yol aldığını gördün.','son','İlk raf'],['Söker, yeniden başlarım','İkincisi daha iyi oldu. Yine de birincinin tahtasından bir **kesme takozu** çıkardın.','son','İkinci raf']])),
 dict(t='tani',h='Atölyeye bak',tur=[
  dict(b='Arkadaşın küçük bir parçayı **eliyle tutarak** kesiyor, öteki eli testerenin tam önünde. Testere kör, abanıyor. İlk neyi düzeltirsin?',a=dict(**ATO,k=kisi(130,238,c='#5a7a5a',t='arkadaşın'),a=ob('ahtestere',330,150,s=0.7)),o=['Parçayı işkenceyle sabitlerim','Daha hızlı kesmesini söylerim','Eldiven takmasını isterim'],ex='Sabit parça iki eli de **serbest** bırakır ve bıçağın önünden çeker. Sonra sıra testereyi değiştirmekte.',no=['','Hız, kayan eli daha derin keser.','Eldiven testere dişini durdurmaz, dönen makinede ise eli **içeri çeker**.']),
  dict(b='Küçük bir odada iki saattir **MDF** zımparalıyorsun. Burnun beyaz, gözün yanıyor. Pencere kapalı, soğuk girmesin diye.',a=dict(**ATO,k=sen(130,yuz='uzgun'),a=tah(330,150,w=190,h=40,cins='mdf',duz=1,t='MDF')),o=['Durur, havalandırır, FFP2 takarım','Islak bir bezi burnuma tutarım','Bitmek üzere, biraz daha dayanırım'],ex='Bez iri tozu tutar, ciğere giden **ince tozu** tutmaz. İşi bahçede ya da balkonda yapmak en iyi süzgeçtir.',no=['','İnce toz bezin dokusundan geçer.','Zarar o dakika değil, yıllar içinde birikir.'])]),
 S('Eline ilk kez bir tahta aldın. Kesmeden önce sorulacak en yararlı soru hangisi?',['Lif hangi yöne gidiyor?','Bu ağaç kaç yaşında?','En koyu yeri neresi?'],'Kesim, rende, zımpara, birleşme, yük, çalışma: bu kursta her yanıt **life** çıktı.'),tag='Yap')

yaz(ID,[('Bölüm 1: Malzeme','Lif, nem, sarkma.',[tahta,raf]),('Bölüm 2: Tezgâh','Ölçmek, kesmek, düzlemek, birleştirmek, cilalamak.',[olcu,rende,birlesim,cila]),('Bölüm 3: Kendi işin','İlk tabure ve ilk hafta sonu.',[tabure,basla])],
 sub='Tahtanın neden çatladığını, rafın neden sarktığını dene ve gör. Testere izini hesapla, birleşmeyi zorla, tabureni kur, üstüne oturup yana uzan.',
 review=[dict(k='Tahta hangi yönde çalışır?',v='Eninde. Boyu neredeyse hiç değişmez.'),dict(k='Kontrplak neden oynamaz?',v='Katların lifi birbirine dik; her kat komşusunu tutar.'),dict(k='Raf iki kat uzarsa',v='Sarkma on altı kat artar. En ucuz çare ortaya destek.'),dict(k='Testere izi',v='Her kesim 2–3 mm yer. Çizginin atık yanından kes.'),dict(k='Rende takılıyorsa',v='Life karşı gidiyorsun; tahtayı çevir.'),dict(k='Zımpara sırası',v='80, 120, 180. Numara atlama, lif boyunca git.'),dict(k='Tutkal nerede tutmaz?',v='Tahtanın ucunda; borular tutkalı emer.'),dict(k='Kırlangıç kuyruğu',v='Çekişe biçimiyle direnir. Çekmece önü.'),dict(k='Lamba-zıvana',v='Eğilmeye dayanır. Sandalye ayağı.'),dict(k='Yağlı bez',v='Kendi kendine yanabilir. Açıp dışarıda kurut.'),dict(k='Kayıt ne işe yarar?',v='Ayakları bağlar; tabure yana yatmaz.')])
