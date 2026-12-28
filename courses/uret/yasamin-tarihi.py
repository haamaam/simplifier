"""Dinozorlar ve yaşamın tarihi. Tarihler yuvarlak; kaynakların ayrıldığı yerde metin bunu söyler. Bilgiler Aralık 2026."""
from ortak import *
F=FF('din-')
def res(n,w=420,**k): return dict(k='resim',x=240,y=145,n='din-'+n,w=w,cer=1,**k)
COL=dict(zf=ob('fon',240,145,z=-9,c='#efdcb4'),zz=ob('zemin',240,238,z=-8,c='#c9a56a'))
ORM=dict(zf=ob('fon',240,145,z=-9,c='#d9ead2'),zz=ob('zemin',240,238,z=-8,c='#7f9a55'))
DEN=dict(zf=ob('fon',240,145,z=-9,c='#4f8fb0'),zz=ob('zemin',240,250,z=-8,c='#c9b98a'))
KGT=dict(zf=ob('fon',240,145,z=-9,c='#f3ecdc'))
LAB=dict(zf=ob('fon',240,145,z=-9,c='#e3e9ec'),zz=ob('zemin',240,240,z=-8,c='#aeb6ba'))
UZ=dict(zf=ob('fon',240,145,z=-9,c='#141c30'))
def rex(x,y=238,/,**k): return ob('dinrex',x,y,**k)
def uzun(x,y=238,/,**k): return ob('dinuzun',x,y,**k)
def boy(x,y=238,/,**k): return ob('dinboynuz',x,y,**k)
def sa(my,x=240,y=132,/,**k): return ob('dinsaatc',x,y,my=my,**k)
def kat(k,x=240,y=145,/,**q): return ob('dinkatman',x,y,kat=k,**q)
def bil(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(c='#b5762a',sapka='fotr',sc='#8a6a3a',yuz='duz'),**k)))
KATM='#d9c08a:en üst, en genç:y|#b98a5a:kum taşı:r|#8a8f96:kül:k|#a5765a:çamur taşı:a|#6b5a4a:en alt, en yaşlı:t'

# ───────── 1
saat=D('saat','Dünyanın bir günü',9,
 A('Dört buçuk milyar yıl',
  T('Dünya **4,54 milyar** yaşında. Bu sayı hiçbir şey anlatmaz; kimse milyarı hissedemez. O yüzden bütün geçmişi **bir güne** sığdıralım: gezegen gece yarısı doğdu, şimdi yine gece yarısı.',**KGT,a=sa(4400,240,128)),
  T('Bu ölçüde bir saat **190 milyon** yıl, bir saniye 53 bin yıl. Bütün yazılı tarih, piramitlerden bugüne, saniyenin **onda biri**.',yeni=1,**KGT,a=kt(130,130,'1 saat\n190 milyon yıl',180,90,'#fff1cc',z1=20),b=kt(350,130,'1 saniye\n53 bin yıl',180,90,'#dfe8f4',z1=20))),
 dict(t='dinsaat',h='Saati kur',tur=[
  dict(ad='ilk canlı izi',my=3480,tol=100,b='Avustralya’da, **3,48 milyar** yıllık kayada mikropların bıraktığı katmanlar var. Günün hangi saatinde? Tahmin et.',ex='Sabah altıya varmadan. Dünya soğur soğumaz yaşam başlamış; sonra uzun, çok uzun bir **mikrop** çağı.'),
  dict(ad='hayvan patlaması',my=539,tol=60,b='Gözü, kabuğu, bacağı olan hayvanlar bir anda çoğalıyor: **539 milyon** yıl önce. Saat kaç?',ex='**21.09**. Günün yirmi bir saati boyunca Dünya’da bir solucan bile yoktu; çıplak gözle göreceğin şey yosundan ibaretti.'),
  dict(ad='ilk dinozorlar',my=233,tol=40,b='**233 milyon** yıl önce, köpek boyunda, iki ayaklı, hızlı bir hayvan. Saati kur.',ex='**22.46**. Gitmeleri 23.39. Bir saatten az sürdü; ama o “bir saat” **167 milyon** yıl.')]),
 A('Kim kiminle yaşadı?',
  T('Şaşırtıcı bir hesap: Stegosaurus 150 milyon, **T. rex** 67 milyon yıl önce yaşadı. T. rex zamanca Stegosaurus’a değil, **sana** daha yakın.',**KGT,a=ob('cizgi',50,170,x2=430,y2=170,c='#6b5a3a',w=5),b=ob('daire',70,170,w=9,c=OR),c=ob('daire',292,170,w=9,c=K),d=ob('daire',425,170,w=9,c=Yy),e=yazi(84,205,'Stegosaurus\n150',16),f=yazi(292,205,'T. rex\n67',16),g=yazi(420,205,'sen\n0',16)),
  T('İnsan mı? Bizim türümüz **300 bin** yaşında: gece yarısına altı saniye kala. Kurs boyunca saat köşede dursun.',yeni=1,**KGT,a=ob('kisi',150,238,s=1.4),b=sa(0.4,340,130))),
 tani('Ölçeği kavradın mı?',
  q3('Bir filmde mağara adamı **dinozordan** kaçıyor. Aradaki boşluk ne kadar?',dict(**COL,a=dict(kisi(130,238,adim=1)),b=rex(330,s=.9)),['65 milyon yıldan çok','Birkaç bin yıl','Bir milyon yıl kadar'],'En eski insansılar bile 7 milyon yıl önce. Ama bir ihtimal var: insan bugün de **dinozorla** yaşıyor. Hangi dinozor, on dördüncü derste.',['','Piramitler o kadar uzak.','O zaman Homo erectus vardı.']),
  q3('“Dinozorlar başarısızdı, yok oldular.” Saate bakarak ne dersin?',dict(**KGT,a=sa(66)),['İnsandan 500 kat uzun sürdüler','Doğru, kısa sürdüler','Hiç yaşamadılar'],'167 milyon yıl, bizim 0,3 milyonumuza karşı. Üstelik bir kolları **hâlâ** burada.',['','Bir saat gibi görünen şey, 167 milyon yıl.','Kemikleri müzede.'])),tag='Yap')

# ───────── 2
kaya=D('kaya','Taştan kitap',10,
 A('Alttaki yaşlıdır',
  F('**Büyük Kanyon**: ırmak yolun kenarını kesmiş, sayfalar ortaya çıkmış. Her şerit bir zamanlar deniz dibi, çöl ya da çamurdu. Alttaki şerit iki milyar, üstteki 270 milyon yıllık.','kanyon'),
  T('Çamur çamurun **üstüne** çöker. O yüzden bozulmamış bir yığında alttaki daha yaşlıdır. Basit ama güçlü: 1669’da Danimarkalı hekim **Steno** yazdı.',yeni=1,**KGT,a=kat(KATM)),
  T('Bazı canlılar kısa yaşadı ama her yere yayıldı: **ammonit** gibi. İki ülkede aynı ammoniti görürsen kayalar aynı yaşta. Buna kılavuz fosil denir; jeologlar böyle dünyayı dolaşmadan **eşleştirir**.',yeni=1,**KGT,a=kat('#d9c08a:Fransa:y|#a5765a:ammonit:a|#6b5a4a:trilobit:t',130,145,w=200,h=170),b=kat('#d9c08a:Ankara:r|#a5765a:ammonit:a|#6b5a4a:trilobit:t',360,145,w=200,h=170))),
 tani('Katmanı oku',
  q3('Kemik iki **kül** tabakasının arasında. Alttaki kül 72, üstteki 68 milyon yıllık. Hayvan ne zaman öldü?',dict(**KGT,a=kat('#c9b58a:kum|#8a8f96:kül, 68 milyon:k|#b98a5a:kemik:r|#8a8f96:kül, 72 milyon:k|#6b5a4a:çamur'.replace('kum|','kum:y|'))),['68 ile 72 milyon arasında','72 milyondan önce','68 milyondan sonra'],'Kemiğin yaşı doğrudan ölçülmez; **altındaki ve üstündeki** kül ölçülür. Yanardağlar farkında olmadan tarih atar.',['','O, alttaki külden de aşağıda olurdu.','O, üst külün de üstünde olurdu.']),
  q3('Bir yerde **yaşlı** fosil üstte, genç fosil altta. Akla ilk ne gelir?',dict(**KGT,a=kat('#6b5a4a:trilobit (yaşlı):t|#a5765a:ammonit:a|#d9c08a:yaprak (genç):y')),['Katmanlar sonradan devrilmiş','Steno’nun kuralı bütünüyle yanlışmış','Trilobit geri dönmüş'],'Dağlar oluşurken katmanlar **kıvrılıp** ters dönebilir. Çamurdaki çatlak ve dalga izleri hangi yüzün üst olduğunu gösterir.',['','Kural bozulmadı, yığın ters çevrildi.','Yok olan tür geri gelmez.'])),
 A('Kristaldeki saat',
  T('Kül içinde küçük **zirkon** kristalleri olur. Kristal doğarken içine uranyum alır, kurşunu dışarıda bırakır. Uranyum zamanla kurşuna döner: **ne kadar kurşun, o kadar yıl**.',**LAB,a=ob('kutu',150,140,w=110,h=110,t='zirkon',c='#dfe8f4',z1=20),b=ob('ok',215,140,x2=285,y2=140,w=5),c=ob('kutu',360,140,w=130,h=110,t='uranyum\n→ kurşun',c='#f2ddd0',z1=20)),
  T('Bu dönüşümün hızı sıcaktan, basınçtan etkilenmez. Yarısının dönmesi için geçen süreye **yarı ömür** denir. İki yarı ömür sonra geriye hiç kalmaz sanma: yarısının yarısı, yani **dörtte biri** kalır.',yeni=1,**KGT,**{f'c{i}':cb(80+i*80,160/2**i,f'{i}.' if i else 'baş',f'%{[100,50,25,12.5,6.25][i]:g}'.replace('.',','),c='#c8453a',w=50) for i in range(5)},s=yazi(330,90,'her adım\nbir yarı ömür',17))),
 dict(t='dinyari',h='Kristalin yaşı',tur=[
  dict(ana='uranyum-235',kiz='kurşun-207',yari=704,kalan=50,b='Uranyum-235’in yarı ömrü **704 milyon yıl**. Kristalde atomların **yarısı** kalmış. Kaç yaşında?',ex='Bir yarı ömür. Bu, hayvanların ortaya çıkmasından az önce demek.'),
  dict(ana='uranyum-235',kiz='kurşun-207',yari=704,kalan=25,b='Başka bir kristal; kalan **dörtte bir**. Acele etme, kaç kez yarıya inmiş?',ex='İki kez: 1.408 milyon yıl. Çoğu kişi 25’i görünce “üç çeyrek yarı ömür” der; her seferinde **kalanın** yarısı gider.'),
  dict(ana='karbon-14',kiz='azot-14',yari=0.00573,kalan=12.5,b='Şimdi bir mamut dişi. Karbon-14’ün yarı ömrü yalnız **5.730 yıl**; kalan **yüzde 12,5**.',ex='Üç yarı ömür, 17 bin yıl. Dinozora karbon testi **yapılmaz**: 50 bin yıl sonra ölçülecek karbon kalmaz.')]),tag='Yap')

# ───────── 3
fosil=D('fosil','Taş olmak zordur',10,
 B('adim','Bir kemik nasıl fosil olur?',
  T('Ölen hayvanların neredeyse hepsi iz bırakmadan kaybolur. Bir çalışmaya göre T. rex’lerin **80 milyonda birinin** kemiğini bulduk.',**COL,a=rex(240,s=1)),
  ZZ('Ölmek yetmez','Leş açıkta kalırsa çakal, böcek ve yağmur bitirir. **Çabuk gömülmesi** gerek: sel çamuru, kum fırtınası, göl dibi.',**ORM,a=ob('cizgi',160,226,x2=300,y2=226,c='#f2e8d0',w=9),b=yazi(240,150,'🌧️',80)),
  ZZ('Üstü örtülür','Havasız çamurda et çürür, **kemik** kalır. Üstüne metrelerce çamur biner ve taşlaşır.',**KGT,a=kat('#c9b58a:yeni çamur|#b98a5a:kum|#a5765a:kemik:r|#6b5a4a:eski taban')),
  ZZ('Su iş başında','Yeraltı suyu kemiğin gözeneklerine **mineral** taşır. Molekül molekül dolar; binlerce yılda kemik ağırlaşır, taş olur, ama biçimi aynı kalır.',**KGT,a=ob('cizgi',130,140,x2=350,y2=140,c='#8a7a64',w=34),b=yazi(240,80,'💧 💧 💧',40)),
  ZZ('Yükselir','Milyonlarca yıl sonra yer kabuğu bu katmanı **yukarı** iter, rüzgâr ve ırmak üstünü soyar.',**KGT,a=kat('#a5765a:kemik yüzeyde:r|#6b5a4a:eski taban:t')),
  ZZ('Biri geçerken görür','Ve tam o yıllarda oradan geçen biri, kahverengi bir taşın **fazla düzgün** olduğunu fark eder. Yüz yıl gecikse kemik ufalanmıştı.',**COL,a=bil(180),b=ob('cizgi',270,232,x2=330,y2=226,c='#e8dcc0',w=9)),giris=1),
 A('Yalnız kemik değil',
  F('**Kehribar**: ağaç reçinesine yapışan böcek, tüyüne kadar durur. Ama içindeki DNA **milyonlarca yıl** dayanmaz. Jurassic Park’ın en zayıf halkası bu.','amber'),
  F('**Taşlaşmış dışkı**. İçinde kırık kemik, balık pulu, tohum var. Bir T. rex’e ait olduğu düşünülen iki kiloluk örnek, kemikleri **ezip yuttuğunu** gösterdi.','kopro'),
  F('Kanada’da bir maden kepçesine takılan **Borealopelta**: denize sürüklenip sırtüstü batmış; derisi, zırhı ve son yemeği olan **eğrelti otu** duruyor.','borea')),
 dict(t='dinkazi',h='Kazı sırası sende',b='Kayanın altında bir **kafatası ve boyun** var. Çekiç kalın kayayı kırar, fırça yalnız **sarı kumu** alır. Kemiği kırmadan yüzde 80’ini çıkar.',ex='Gerçekte bu iş haftalar sürer; son santimler diş fırçası ve iğneyle açılır. Sonra kemik **alçı** gömlekle sarılır, laboratuvara gider.'),
 A('Kıyıdaki kız',
  F('**Mary Anning**, İngiltere’nin güneyinde yoksul bir marangozun kızı. Fırtınadan sonra kayalıklarda fosil toplayıp satardı. 12 yaşındayken ilk tam **ihtiyozoru** çıkardı.','anning'),
  T('Bilginler ondan alıp makale yazdı, adını **anmadan**; kadın diye derneğe de alınmadı. 1847’de öldü. Bugün İngiltere’nin en etkili bilim kadınları arasında sayılıyor, köyünde heykeli var.',yeni=1,**DEN,a=dict(kisi(150,238,kad=1,c='#4a5a3a',sapka='esarp',sc='#e8dcc0')),b=ob('belge',330,150,w=110,h=130,t='makale\n(adı yok)',z1=16))),
 tani('Kayıt neden eksik?',
  q3('Fosillerin çoğu **deniz** canlısı. Bu, karada az canlı olduğunu mu gösterir?',dict(a=res('trilo',360)),['Hayır, denizde gömülmek kolay','Evet, o çağlarda kara neredeyse boştu','Evet, kara kemiği erir'],'Dağ başında ölen hayvanın üstünü örtecek çamur yoktur. Bildiğimiz dinozorlar da çoğunlukla **ırmak kıyısında** ölenler. Eksik kayıt, yanıltan bir kayıttır.',['','Dağ dinozorlarını belki hiç bilmeyeceğiz.','Kemik karada da taşlaşır, gömülürse.']),
  q3('Bahçede kahverengi, içi **sünger gibi** gözenekli bir taş buldun. Ne yaparsın?',dict(**ORM,a=dict(kisi(150,238)),b=ob('daire',320,226,w=14,c='#7a5a3a')),['Fotoğraflar, müzeye haber veririm','İçini görmek için çekiçle kırar bakarım','Temizleyip satarım'],'Gözenek kemik işareti olabilir. Fosilin değeri **bulunduğu katmandadır**; yerinden sökülen kemik, sayfa numarası yırtılmış bir yapraktır. Türkiye’de fosil devlet malıdır.',['','İki parça olur, bilgi gider.','Hem yasak hem kayıp.'])),tag='Yap')

# ───────── 4
mikrop=D('mikrop','Üç milyar yıl yosun',8,
 A('Yalnız mikrop',
  F('Bu çizgili taşı **mikroplar** ördü: yapışkan bir halı, üstüne çamur, üstüne yeni halı. Adı stromatolit. Avustralya’daki 3,48 milyar yıllık örnek, en eski yaşam izlerinden sayılıyor.','strom'),
  T('Yaşam nerede başladı? Bilmiyoruz. Güçlü adaylar **okyanus dibindeki sıcak bacalar** ve sığ sıcak göletler. Bildiğimiz şu: bugünkü her canlı aynı genetik alfabeyi kullanıyor, yani hepimiz **tek bir atadan** geliyoruz.',yeni=1,a=ob('dincan',240,145,tur='tek')),
  T('Bu atanın adı **LUCA**. Domates, mantar, sen: hücrelerinde aynı dört harf, aynı enerji molekülü (ATP). Dört milyar yıldır hiç kopmamış bir zincirin **son halkasısın**.',yeni=1,**KGT,a=yazi(100,160,'🍅',60),b=yazi(200,160,'🍄',60),c=yazi(300,160,'🐟',60),d=ob('kisi',400,190,s=1.1),e=yazi(240,230,'aynı dört harf',22,K))),
 A('Zehirli gaz: oksijen',
  T('2,4 milyar yıl önce bazı mikroplar güneşle suyu parçalamayı öğrendi. Atıkları **oksijendi**. O güne kadar oksijensiz yaşayanlar için bu gaz **zehirdi**: çoğu gitti ya da çamura çekildi.',a=ob('dincan',240,145,tur='oksijen')),
  T('Oksijen önce denizdeki demiri **pasladı**. O pas bugün dünyadaki demir madenlerinin çoğu. Tencerendeki demir, iki milyar yıllık bir mikrop atığının hediyesi.',yeni=1,**KGT,a=kat('#8a3a2a:demirli:|#c9b0a0:demirsiz:|#8a3a2a:demirli:|#c9b0a0:demirsiz:|#8a3a2a:demirli:')),
  T('Bir mikrop bir başkasını yuttu ama **sindirmedi**. İçerideki, enerji üretmeye devam etti; bugün adı **mitokondri**. Her hücrende yüzlercesi var, kendi DNA’larıyla. Böyle büyük hücreler doğdu.',yeni=1,**LAB,a=ob('daire',240,140,w=80,c='#b9d3b0'),b=ob('daire',215,125,w=22,c='#d9874a'),c=ob('daire',270,160,w=22,c='#d9874a'),d=yazi(385,140,'mitokondri',18))),
 tani('Uzun sessizlik',
  q3('Yaşam 3,5 milyar yıl önce başladı, hayvanlar 0,6 milyar yıl önce. Aradaki **bekleyişi** en iyi ne açıklar?',dict(**KGT,a=sa(1700)),['Oksijen çok yavaş birikti','Dünya soğumamıştı','Yaşam bir süre durdu'],'Büyük beden hızlı yakıt ister, yakmak **oksijen** ister. Hava ancak son çeyrekte bugünküne yaklaştı.',['','Su 4 milyar yıldır sıvı.','Zincir hiç kopmadı.']),
  q3('Mitokondrinin bir zamanlar **ayrı** bir canlı olduğuna kanıt hangisi?',dict(**LAB,a=ob('daire',240,140,w=70,c='#d9874a')),['Kendi DNA’sı ve kendi bölünmesi var','Hücrenin en büyük parçası','Yalnız hayvanlarda bulunur'],'DNA’sı bakterininkine benziyor ve yalnız **annenden** geçiyor. Anne soyunu bu yüzden binlerce kuşak geriye izleyebiliyoruz.',['','Çekirdek daha büyük.','Bitkide ve mantarda da var.'])),tag='Öğren')

# ───────── 5
evrim=D('evrim','Sen kuşsun',10,
 dict(t='dinav',h='Gözüne çarpanı ye',b='Aç bir **kuşsun**. Ağaç kabuğunda kelebekler var. Her kuşakta altısını yakala; kalanlar **yavrular**. Altı kuşak boyunca sürünün rengine ne olduğuna bak.',ex='Hiçbir kelebek renk **değiştirmedi**. Gözüne çarpan yavru bırakamadı, o kadar. Kabuk ağarınca aynı şey tersine oldu. Doğal seçilimin tamamı bu.'),
 A('İngiltere’deki aynısı',
  F('**Benekli güve**, 1800’lerin İngilteresi. Fabrika isi ağaçları kararttı; siyah güveler yüzde birden **yüzde doksana** çıktı. 1956’daki temiz hava yasasından sonra yeniden azaldılar. Sen az önce ikisini de yaptın.','biston'),
  F('**Darwin** 1859’da yazdı. Malzemesi basitti: güvercin yetiştiricileri, bir gemi yolculuğu, yirmi yıl düşünmek. “Çok yavru doğar, hepsi biraz **farklıdır**, az kısmı yaşar.”','darwin'),
  F('Galápagos **ispinozları**: tek bir atadan, her adada başka yemek, başka gaga. 1977 kuraklığında yalnız sert tohum kalınca iri gagalılar yaşadı; ortalama gaga **bir kuşakta** ölçülür biçimde büyüdü.','ispinoz')),
 fms('Doğru mu anlatılmış?','Evrimle ilgili duyduğun cümleler. Hangisi yerinde?',[('d','Doğru anlatım'),('y','Yanlış anlatım')],
  ('🦒','Zürafa boynunu uzata uzata uzun boyunlu yavru doğurdu.','y','Çabayla kazanılan şey yavruya **geçmez**. Uzun boyunlu doğan daha çok yavru bıraktı.','Halterci kaslı bebek mi doğurur?'),
  ('🧬','Yavrular ana babanın aynısı değildir; küçük farklar rastgele çıkar.','d','Fark **rastgele**, ayıklama rastgele değil.','Kelebekler baştan aynı renkte miydi?'),
  ('🐒','İnsan bugünkü maymundan geldi.','y','Kuzeniz: ortak bir **atadan** ayrıldık. Deden, kuzeninin torunu olamaz.','Kuzenin senin deden mi?'),
  ('🦠','Antibiyotik kullandıkça dirençli mikroplar çoğaldı.','d','Aynı oyun: ilaç sensin, mikrop **kelebek**. İlacı yarım bırakmak, güçlü olanı seçmektir.','Kim hayatta kaldı?'),
  ('📈','Evrim canlıları hep daha “gelişmiş” yapar.','y','Mağara balığı gözünü **kaybetti**; orada işe yarayan buydu. Yön yok, o yere uyum var.','Karanlıkta göz ne işe yarar?')),
 tani('Kuralı uygula',
  q3('Bir adada tavşanlar **ak**. Kar artık yağmıyor, zemin kahverengi. Yüz yıl sonra?',dict(**ORM,a=yazi(150,200,'🐇',80),b=yazi(330,150,'🦅',80)),['Koyu renkliler çoğunluk olur','Hepsi üzülüp kahverengiye döner','Renk aynı kalır'],'Yeter ki aralarında **başta** birkaç koyu olsun. Çeşitlilik yoksa seçilecek bir şey de yoktur: küçük topluluklar bu yüzden kolay yok olur.',['','Tek tek hiçbir tavşan değişmez.','Kartal en çok akları görür.']),
  q3('Oyunda bir kuşakta hepsini **aynı** renkte bıraksaydın ne olurdu?',dict(**KGT,**{f'p{i}':ob('dinpul',90+i*75,140,v=.5,w=1.1) for i in range(5)}),['Seçilim duracak gibi yavaşlardı','Daha hızlı uyum sağlarlardı','Yeni bir tür çıkardı'],'Yakıt **farklılıktır**. Çita ve pandanın sorunu tam bu: genleri birbirine çok benziyor.',['','Seçenek yoksa hız da yok.','Tür olmak binlerce kuşak ve ayrılık ister.'])),tag='Yap')

# ───────── 6
kambriyen=D('kambriyen','Göz açılınca',8,
 A('Sessiz bahçe',
  F('**Dickinsonia**, 560 milyon yaşında, tabak kadar. Ağzı yok, gözü yok, düşmanı yok. İçinde hâlâ **kolesterol** izi bulundu: demek ki hayvandı. Denizin dibinde mikrop halısının üstünde yatıyordu.','edia'),
  F('539 milyon yıl önce kayalar bir anda **kabuk, diken, bacak** dolar. Yirmi milyon yılda bugünkü hayvan gruplarının neredeyse hepsi sahnede. Buna **Kambriyen patlaması** denir. Trilobitler 270 milyon yıl sürecek.','trilo')),
 B('kartlar','Denizde yeni komşular',
  F('Kol boyunda, iki tırtıklı kol, 16 bin mercekli **göz**. Çağının en büyük avcısı. İlk bulunduğunda kolu karides, ağzı denizanası sanılmıştı: üç ayrı hayvan diye **üç ad** aldı.','anoma','Anomalocaris','avcı'),
  F('**Beş gözlü**, hortumlu. 1972’de bir toplantıda çizimi gösterilince salon kahkahaya boğuldu.','opab','Opabinia','gülünç ama gerçek'),
  F('Yıllarca **baş aşağı** çizildi: dikenlerini bacak sandılar. Kuyruğunu da baş.','hallu','Hallucigenia','ters çevrilen'),
  ZZ('Pikaia','Beş santimlik, yassı, kılçıksız bir şerit. Sırtında bir **ip**: omurganın öncüsü. O gün ona basan olsaydı, sen olmayabilirdin.',i='uzak kuzen',**DEN,a=yazi(240,170,'🐟',70))),
 A('Neden o an?',
  T('Tek neden yok. Oksijen artmıştı. Ve bir yenilik: **avlanmak**. Biri diş çıkarınca öbürü kabuk çıkarır; biri **göz** açınca öbürü saklanmayı öğrenir. Bir yarış başladı ve hiç bitmedi.',**DEN,a=kt(130,120,'diş, göz',150,70,'#f2ddd0',z1=22),b=ob('ok',210,110,x2=270,y2=110,w=5),c=ob('ok',270,135,x2=210,y2=135,w=5),d=kt(350,120,'kabuk, kaçış',160,70,'#dfe8cf',z1=22))),
 tani('Patlama mı?',
  q3('“Patlama” 20 milyon yıl sürdü. Saatte kaç dakika eder?',dict(**KGT,a=sa(530)),['Altı dakika kadar','İki saat','Bir saniye'],'Jeoloji için “ani”, biz için hayal edilemez uzun. Bu iki ölçeği **karıştırmamak**, kursun yarısı.',['','O, 380 milyon yıl ederdi.','53 bin yıl çok az.']),
  q3('Hallucigenia ters çizildi. Bilim **kötü** mü çalıştı?',dict(a=res('hallu',380)),['Hayır, yeni fosille düzeltti','Evet, böyle bir yönteme güvenilmez','Evet, fosiller uydurma'],'Çin’den çıkan daha iyi örnekler bacakları gösterdi. Yanlışını **kendi bulan** bir yöntem, hiç yanılmadığını söyleyenden güvenilirdir.',['','Düzelten de bilimdi.','Taş orada, bakabilirsin.'])),tag='Öğren')

# ───────── 7
kara=D('kara','Yüzgeçten parmağa',9,
 A('Önce yeşil',
  T('470 milyon yıl önce kara **çıplaktı**: rüzgâr, kaya, sessizlik. İlk çıkanlar yosuna benzer küçük bitkiler ve mantarlar oldu; kayayı ufalayıp **toprak** yaptılar. Ardından kırkayaklar, akrepler.',**COL,a=ob('dag',160,238,s=1),b=yazi(340,225,'🌱🌱🌱',34)),
  F('Denizde ise **balıklar çağı**. Altı yedi metreye varan zırhlı Dunkleosteus’un dişi yoktu; kemik bıçakları vardı ve **kendi türünü** de yiyordu. Sığ bataklık daha güvenliydi.','dunk'),
  F('**Tiktaalik**, 375 milyon yaşında. Pulu ve solungacı var, yani balık. Ama **boynu**, bileği ve ciğeri de var. Yüzgecinin içindeki kemikler: bir kol, iki ön kol, bilek. Kendi koluna bak.','tikt')),
 A('Bulunacağı önceden biliniyordu',
  T('Araştırmacılar 380 milyon yıl öncesinde yalnız balık, 363 milyon yıl öncesinde bacaklı hayvan görüyordu. Ara geçiş, **375 milyon** yıllık ırmak kayalarında olmalıydı. Haritaya baktılar: Kanada’nın kuzeyi.',**KGT,a=kat('#a5b98a:363 milyon, bacaklı:r|#e8c87a:375 milyon, ?:|#7a9ab0:380 milyon, balık:')),
  T('Beş yaz, buz ve kutup ayısı. 2004’te bir kayanın yanından bir **burun** çıktı. Bilimin en güçlü yanı: geçmiş hakkında **tahmin** yapıp gidip bakabilmek.',yeni=1,zf=ob('fon',240,145,z=-9,c='#dfeaf2'),zz=ob('zemin',240,238,z=-8,c='#f4f7fa'),a=bil(160,c='#c8372d',sapka='bere',sc='#2f5a8a'),b=ob('cizgi',270,228,x2=330,y2=220,c='#a8703a',w=12)),
  F('**Sölekant** da etli yüzgeçli bir balık. 66 milyon yıl önce yok oldu sanılıyordu. 1938’de Güney Afrika’da bir müze görevlisi balıkçının ağında **canlısını** gördü.','coel')),
 fms('Kendinde ara','Bedeninde denizden kalanlar. Hangisi o yolculuğun izi?',[('e','Balık atadan'),('h','Sonradan')],
  ('💪','Kolunda bir, ön kolunda iki kemik','e','Tiktaalik’te, kanatta, balinada **aynı sıra**.','Yüzgeçteki sıralama neydi?'),
  ('😮','Hıçkırık','e','Solungaçla soluyan kurbağa yavrusundaki **reflekse** çok benziyor; bir görüşe göre ondan kalma.','Kim hem su hem hava yutar?'),
  ('🥛','Süt','h','Memelilere özgü, 200 milyon yıl kadar önce. Ter bezinden **dönüştü**.','Balık emzirir mi?'),
  ('👂','Orta kulaktaki küçük kemikler','e','Atanın **çene** kemikleriydi; duymak için küçüldüler.','Eskiden neyi tutuyorlardı?'),
  ('💇','Saç','h','Kıl, sıcakkanlı atalarda çıktı.','Pullu atanın tüyü var mıydı?')),
 tani('Geçiş türü',
  q3('“Yarım bacak **ne işe yarar**?” sorusuna en iyi cevap?',dict(a=res('tikt',400)),['Sığ suda dibi itmeye yarar','Hiçbir işe yaramaz','Karada koşmaya yarar'],'Her ara basamak **o gün** işe yaradığı için vardı. Tiktaalik bacak “hazırlamıyordu”; bataklıkta başını sudan çıkarıyordu.',['','Yaramasa seçilmezdi.','Daha erken; koşan yok.']),
  q3('Karaya çıkanların önündeki en büyük **üç** dert?',dict(**COL,a=yazi(240,190,'🐸',90)),['Kurumak, ağırlık, soluk almak','Karanlık, gürültü, tuz','Avcı, kar, rüzgâr'],'Deri, iskelet, akciğer. Kurbağa kuruma derdini hiç **çözemedi**: hâlâ suya yumurtlar. Çözen, bir sonraki dersin kahramanı.',['','Bunlar denizde de var.','Karada henüz büyük avcı yoktu.'])),tag='Öğren')

# ───────── 8
komur=D('komur','Dev böcekler, kömür ve yumurta',8,
 A('Bataklık ormanı',
  F('320 milyon yıl önce. Otuz metrelik **Lepidodendron**: ağaç değil, bugün parmak boyunda olan kibrit otunun akrabası. Düşen gövdeleri bataklıkta çürümeden kaldı, sıkıştı: **Zonguldak kömürü** bu ormandır.','lepi'),
  F('Havada oksijen bugünkünün **bir buçuk katı** kadardı. **Arthropleura**: iki buçuk metrelik bir kırkayak. Kanat açıklığı 70 santim olan yusufçuklar uçuyordu.','arthro'),
  T('Böcek ciğersiz solur; havayı bedenindeki **borulardan** alır. Boru uzadıkça oksijen ortaya yetişmez. Bol oksijen dev böceğe izin verdi; bugün karıncanın araba kadar olamamasının bir nedeni bu.',yeni=1,**ORM,a=yazi(130,190,'🐜',60),b=ob('ok',190,170,x2=250,y2=170,w=5),c=yazi(350,195,'🐜',130),d=ob('carpi',350,150,w=50))),
 A('Yanında havuz taşımak',
  T('Kurbağa yumurtası kurur. 315 milyon yıl önce bir grup, yumurtayı **kabuk ve zarla** çevirdi: içinde kendi küçük göleti. Artık sudan uzaklaşmak serbest.',**COL,a=yazi(240,190,'🥚',110)),
  T('Bu grup erkenden **ikiye** ayrıldı. Bir kol: kertenkele, timsah, **dinozor**, kuş. Öbür kol: tuhaf yelkenliler ve sonunda **sen**. Dinozorlarla akrabalığımız, 315 milyon yıl önceki o yumurtada kalıyor.',yeni=1,**KGT,a=ob('cizgi',60,150,x2=180,y2=150,c='#6b5a3a',w=7),b=ob('cizgi',180,150,x2=330,y2=80,c='#6b5a3a',w=7),c=ob('cizgi',180,150,x2=330,y2=220,c='#6b5a3a',w=7),d=yazi(395,80,'🦎🐊🦖',34),e=yazi(395,225,'🐁🐘🧍',34)),
  F('**Dimetrodon**, yelkenli, oyuncak kutularının vazgeçilmezi. Dinozor değil: ilk dinozordan **40 milyon** yıl önce öldü. Üstelik kafatasında gözün arkasında **tek** delik var; seninki gibi. O, bizim taraftan.','dime')),
 tani('Kimin akrabası?',
  q3('Oyuncakçıda dinozor rafında **Dimetrodon** duruyor. Hangi rafa daha yakın?',dict(a=res('dime',400)),['İnsan ve kedi rafına','T. rex rafına','Kertenkele rafına'],'Göz arkasındaki tek delik memeli kolunun işareti. Elini **şakağına** koy, dişini sık: o deliğin kasını hissedeceksin.',['','O kolda iki delik var.','Yürüyüşü benzer, kafatası değil.']),
  q3('Kömür yaktığımızda aslında **neyi** geri veriyoruz?',dict(a=res('lepi',250)),['300 milyon yıl önce gömülen karbonu','Bugünkü ormanın karbonunu','Yanardağın karbonunu'],'O bataklıklar havadan karbon çekip gömdü; Dünya **soğudu**. Biz iki yüzyılda geri çıkarıyoruz; yön ters.',['','O zaten dolaşımda.','Kömür bitkidir.'])),tag='Öğren')

# ───────── 9
buyuk=D('buyuk','Büyük Ölüm',8,
 A('252 milyon yıl önce',
  F('Bütün karalar tek parça: **Pangea**. İçi uçsuz bucaksız çöl. Kuzeydeki Sibirya’da yer yarıldı ve bir milyon yıla yakın **lav** aktı: Türkiye’nin birkaç katı bir alan, yer yer kilometrelerce kalın.','pang'),
  T('Öldüren lav değil, **gazdı**. Lav, yolundaki kömür yataklarını pişirdi. Karbondioksit fırladı, deniz on dereceye yakın ısındı, asitlendi, **oksijensiz** kaldı.',yeni=1,**KGT,a=kt(80,130,'lav\n+ kömür',120,80,'#f2ddd0',z1=18),b=ob('ok',145,130,x2=175,y2=130,w=5),c=kt(240,130,'CO₂\nısınma',120,80,'#f6cfae',z1=18),d=ob('ok',305,130,x2=335,y2=130,w=5),e=kt(400,130,'havasız,\nasitli deniz',130,80,'#cfe0ea',z1=18)),
  T('Denizdeki türlerin **yüzde 80–95’i** yok oldu. Trilobitler bitti. Böcekler bile azaldı. Ormanların toparlanması **on milyon yıl** sürdü; o döneme ait kömür yatağı yok, çünkü orman yoktu.',yeni=1,**KGT,a=ob('kalabalik',240,200,n=20,w=20,c='#c9c0ae'),b=ob('kalabalik',240,200,n=1,w=20,c='#2f7d43'),c=yazi(240,110,'en ağır tahmin: yirmide biri kaldı',22,K))),
 A('Domuz gibi bir kahraman',
  F('**Lystrosaurus**: domuz boyunda, iki dişli, çirkin. Felaketten sonra bazı yerlerde kara hayvanlarının **onda dokuzu** oydu. Oyuk kazıyor, az havayla yetiniyor, ne bulursa yiyordu.','lystro'),
  T('Aynı hayvanın kemiği **Afrika, Hindistan ve Antarktika’da** çıkıyor. Yüzerek geçmedi; o zaman orası tek karaydı. Kıtaların kaydığına en güzel kanıtlardan.',yeni=1,**KGT,a=kt(90,140,'Afrika',110,70,'#e8dcc0',z1=20),b=kt(240,140,'Hindistan',120,70,'#e8dcc0',z1=20),c=kt(395,140,'Antarktika',130,70,'#e8dcc0',z1=20)),
  F('540 milyon yılın **nabzı**: her sivri uç bir yok oluş. Beşi çok büyük: 445, 372, **252**, 201 ve 66 milyon yıl önce. En yüksek olanı az önce anlattığım.','kan')),
 tani('Felaketin mantığı',
  q3('Yok oluştan sonra **kimler** kalıyor? Lystrosaurus’a bakıp bir kural çıkar.',dict(a=res('lystro',360)),['Az yiyen, her şeyi yiyen, saklanan','En büyük ve en güçlü olanlar','En zeki olanlar'],'Güç, düzen sürerken işe yarar. Düzen bozulunca **seçici olmayan** yaşar. Bu kuralı 66 milyon yıl önce yeniden kullanacaksın.',['','Büyükler hep ilk gider.','Zekâ açlığı doyurmaz.']),
  q3('Permiyen sonu ile bugün arasındaki **ortak** nokta?',dict(**KGT,a=kt(130,130,'o zaman\nlav + kömür',180,90,'#f2ddd0',z1=20),b=kt(350,130,'bugün\nbaca + kömür',180,90,'#f2ddd0',z1=20)),['Gömülü karbonun havaya çıkması','Göktaşı çarpması','Kıtaların birleşmesi'],'Toplam miktar o zaman çok daha fazlaydı; ama **yılda** salınan bugün büyük olasılıkla daha çok. Hız, uyum sağlayacak zamanı belirler.',['','O, bir sonraki büyük felaket.','Bugün ayrılıyorlar.'])),tag='Öğren')

# ───────── 10
ilkdino=D('ilkdino','İlk dinozorlar',9,
 A('Boş kalan dünya',
  F('**Eoraptor**, Arjantin, 231 milyon yıl önce. Köpek boyunda, on kilo. Büyük Ölüm’ün boşalttığı dünyada pek de önemli biri değil: asıl patronlar iri **timsah akrabaları**.','eor'),
  T('Dinozoru dinozor yapan boyu değil, **kalçası**. Uyluk kemiği, kalçadaki **delikten** geçip dik iner. Timsahın bacağı yana açılır, karnı yere yakındır. Dik bacak: az yorul, uzun koş.',yeni=1,**KGT,a=ob('cizgi',90,120,x2=170,y2=120,c='#8a7a5a',w=22),b=ob('cizgi',90,120,x2=60,y2=170,c='#c8453a',w=11),c=ob('cizgi',170,120,x2=200,y2=170,c='#c8453a',w=11),d=yazi(130,225,'timsah: yana',18),e=ob('cizgi',310,110,x2=390,y2=110,c='#8a7a5a',w=22),f=ob('cizgi',320,115,x2=320,y2=190,c='#2f7d43',w=11),g=ob('cizgi',380,115,x2=380,y2=190,c='#2f7d43',w=11),h=yazi(350,225,'dinozor: dik',18)),
  T('**201 milyon** yıl önce bir yok oluş daha: Atlantik açılırken lav aktı, timsah akrabalarının çoğu gitti. Dinozorlar daha “üstün” olduğu için değil, belki **tüyleri** sayesinde soğuğa dayanıp kaldıkları için kazandı.',yeni=1,**COL,a=rex(150,s=.8,c='#8a6a4a',c2='#6b4f35',kk=5),b=yazi(370,190,'🌋',90))),
 dict(t='dinagac',h='Kim nereden ayrıldı?',tur=[
  dict(ad='Kertenkele',oz=[0,1],b='Gövde aşağıdan yukarı büyüyor; yeşil işaretler **yeni çıkan** özellikler. Yeni hayvanın listesine bak, gövdede ayrıldığı yeri seç.',ex='Kertenkele, yumurtadan sonra ama kalçadaki delikten **önce** ayrılır. Yani dinozor değil.'),
  dict(ad='Stegosaurus',oz=[0,1,2],b='**Stegosaurus**: kalçasında delik var, ama ayağı üç parmaklı ve içi boş kemikli değil.',ex='Triceratops’la aynı dalda: **kuş kalçalı** otçullar. Adı kafa karıştırır; kuşlar bu daldan **gelmez**.'),
  dict(ad='Velociraptor',oz=[0,1,2,3,4],b='**Velociraptor**: ön kol kemiğinde tüy köklerinin bağlandığı **boğumlar** bulundu.',ex='Kanadında uçuş tüyü olan ama uçamayan, hindi boyunda bir avcı. Filmdeki pullu, insan boyu hayvan **değil**.')]),
 fms('Dinozor mu?','Kural: kalçada delik, bacaklar dik. Karada yaşadı.',[('e','Dinozor'),('h','Değil')],
  ('🦕','Diplodocus','e','Uzun boyunlu otçul, kalça **tam kural**.','Bacakları nasıl?'),
  ('🐊','Timsah','h','Yakın akraba ama bacakları **yana** açılır.','Karnı yere değiyor mu?'),
  ('🦇','Pteranodon, uçan sürüngen','h','Kuzen. Kanadı uzamış bir **parmağa** gerili deri.','Uçan sürüngenler ayrı bir dal.'),
  ('🐬','İhtiyozor, yunusa benzeyen','h','Denize dönen bir sürüngen. **Doğuran** bir sürüngen hem de.','Karada yürüyebilir miydi?'),
  ('🐧','Penguen','e','Kuşlar dinozordur; kalçasındaki **delik** hâlâ orada.','Kuşlar hangi daldan?'),
  ('⛵','Dimetrodon, yelkenli','h','Bizim taraftan, **40 milyon** yıl önce gitmişti.','Sekizinci dersi hatırla.')),
 tani('Ağacı oku',
  q3('Ağaçta **serçeye** en yakın olan hangisi?',dict(**KGT,a=yazi(240,180,'🐦',90)),['T. rex','Timsah','Triceratops'],'T. rex ile serçenin ayrıldığı yer, T. rex ile Triceratops’unkinden **yukarıda**. Yani T. rex, tavuğa Triceratops’tan daha yakın akraba.',['','Dinozor bile değil.','Dal daha aşağıda ayrıldı.']),
  q3('Dinozorların ilk 30 milyon yılı **sönük** geçti. Sonra ne değişti?',dict(a=res('eor',380)),['Rakipler bir felakette gitti','Birden çok zekileştiler','Dişleri yeni çıktı'],'Tarihin tekrarı: büyük boşluklar çoğu zaman **yarışla** değil, felaketle açılır. Memeliler de aynı sırayı bekliyor.',['','Beyinleri küçüktü.','Baştan beri vardı.'])),tag='Yap')

# ───────── 11
kemik=D('kemik','Kemik savaşları',8,
 A('Dev kertenkele',
  F('Londra, 1854: dünyanın ilk dinozor heykelleri. **Iguanodon** burnunda boynuzla, su aygırı gibi. Elde birkaç kemik ve bir **diken** vardı.','cryst'),
  F('1878’de Belçika’da bir kömür madeninde **otuz sekiz** Iguanodon birden çıktı. Diken burunda değil, **başparmaktaymış**. Bu kez de kanguru gibi diktiler; kuyruğu bükebilmek için kemiklerini kırdılar.','iguan'),
  T('“Dinozor” adını 1842’de İngiliz **Richard Owen** koydu: Yunanca “korkunç büyük kertenkele”. İkisi de yanlış: kertenkele değiller ve çoğu **insandan küçüktü**.',yeni=1,**KGT,a=kt(240,120,'deinos + sauros',260,70,'#fff',z1=28),b=yazi(240,200,'korkunç + kertenkele',22,K))),
 kk('Otto, Marsh’ın kazı ustası, 1879','Rakip tepede',
  dict(z='Wyoming, sonbahar',b='Patronun **Marsh** ile rakibi **Cope** birbirinden nefret ediyor. Mevsim bitti, tepede hâlâ yarım iskelet var. Telgraf: “**Geri kalanı kır**, Cope almasın.”',a=dict(**COL,a=bil(130,t='sen'),b=ob('cizgi',230,226,x2=330,y2=220,c='#e8dcc0',w=10),c=bil(400,c='#5a5a62',t='rakip')),
   o=[['Kırarım, emir emirdir','Gerçekte iki tarafın adamları da kemik **parçaladı**, kuyuları taşla doldurdu.'],['Üstünü örtüp giderim','Patron öğrenirse işinden olursun; ama kemik yüz yıl daha bekleyebilir.']]),
  dict(z='Aynı yıllar',b='Marsh **başsız** bir gövdeye başka yerden bulunan kafayı takıp “Brontosaurus” diye yayımlamak istiyor. Acele: Cope’tan önce.',a=dict(),
   o=[['Yayımlayalım, sonra bakarız','Yanlış kafa müzelerde **yüz yıl** kaldı; 1979’da değiştirildi.','son','Tarihte olan'],['Kafayı bulana kadar bekleyelim','Cope iki ay sonra kendi yanlışını yayımlardı: o da bir deniz sürüngeninin başını **kuyruğuna** takmıştı.','son','Aceleci rakip']]),
  ex='İkisi toplam **130’dan çok** tür adlandırdı: Stegosaurus, Triceratops, Diplodocus. İkisi de parasız öldü. Bilim onların **kininden** kazandı, dikkatsizliğinden kaybetti.'),
 A('İki düşman',
  F('Solda **Marsh**, sağda **Cope**. Cope beynini müzeye bıraktı: “Ölçün, benimki daha büyük.” Marsh meydan okumayı kabul etmedi.','cope'),
  F('Bugün bir kemik, topraktan çıktıktan sonra bir kişiye **aylarca** iş çıkarır. İçine bakmak için tomografi, yaşını okumak için kemik kesiti: ağaç gibi **halkaları** var.','lab')),
 tani('Canlandırmak',
  q3('Yalnız kemikten hayvan çizen sanatçı **neyi** uydurmak zorunda?',dict(a=res('tri',400)),['Kas kalınlığı, deri ve renk','Bacak sayısı','Boyunun uzunluğu'],'Su aygırının iskeletini görsen o yanakları **tahmin edemezdin**. Eski çizimler derisi kemiğe yapışık, aç hayvanlar gibi.',['','Kemikler söyler.','Omurlar sayılabilir.']),
  q3('Kemik halkaları bir T. rex’in 14 ile 18 yaş arası **günde iki kilo** aldığını gösterdi. Bu ne düşündürür?',dict(a=res('trex',400)),['Hızlı büyüyen, sıcak bir bedeni','Timsah gibi yavaş bir hayvanı','Yüz yıl yaşadığını'],'Kertenkele ömür boyu yavaş büyür. Bu tempo **kuşa ve memeliye** yakın. İncelenenlerin en yaşlısı otuz dolayındaydı: hızlı yaşa, erken öl.',['','Timsah yılda birkaç kilo alır.','Halkalar otuz dolayını gösteriyor.'])),tag='Öğren')

# ───────── 12
dev=D('dev','Yürüyen köprüler',9,
 A('Yetmiş ton',
  F('**Patagotitan**, Arjantin: burundan kuyruğa 37 metre, 60–70 ton. On fil. Müzeye sığmadığı için başı **koridora** uzanıyor.','patag'),
  T('Kara memelileri 20 tonu hiç aşmadı; bu grup, yani **sauropodlar**, 100 milyon yıl boyunca aştı. Bir şeyi farklı yapıyorlardı. Aslında **beş** şeyi.',yeni=1,**ORM,a=uzun(190,s=.95),b=ob('kisi',420,238,s=.36))),
 B('kartlar','Devliğin tarifi',
  ZZ('Boş kemik','Omurlarının içi **hava keseciği** dolu, kuş gibi. Boyun, göründüğünün yarısı ağırlıkta.',i='1 hafiflik',**KGT,a=ob('daire',240,145,w=80,c='#e8dcc0'),b=ob('daire',215,130,w=24,c='#cfe0ea'),c=ob('daire',265,130,w=22,c='#cfe0ea'),d=ob('daire',240,175,w=20,c='#cfe0ea')),
  ZZ('Tek yönlü nefes','Kuşlar gibi: hava ciğerden hep **aynı yönde** geçer, içeride bayat hava kalmaz. On metrelik boynun sonunda bile taze soluk.',i='2 soluk',**KGT,a=ob('ok',80,130,x2=400,y2=130,w=9,c='#4f8fb0'),b=yazi(240,190,'giriş → ciğer → çıkış',22)),
  ZZ('Çiğnemeden yut','Başı küçük, çünkü yalnız **koparıyor**. Çiğnemek iri çene, iri baş ister. İş, günlerce mayalayan dev karında.',i='3 küçük baş',**ORM,a=uzun(230,s=.95),b=ob('agac',60,238,s=1.6)),
  ZZ('Yerinde dur, boynu gezdir','Bir adım atmadan **bir evin** çevresini otlar. Enerji, yürümek yerine büyümeye gider.',i='4 uzun boyun',**ORM,a=uzun(260,s=.95),b=ob('agac',90,238,s=1.1)),
  ZZ('Çok yumurta','Fil on yılda birkaç yavru yapar; bir felakette toparlanamaz. Sauropod her yıl **onlarca** yumurta bırakır. Dev ama kolay çoğalan.',i='5 yumurta',**COL,a=yazi(240,190,'🥚🥚🥚🥚',60))),
 dict(t='dindenge',h='Şimdi iki ayak üstünde',b='Dört ayaklı dev kolay. Ya **sekiz tonluk** bir avcı iki ayakta nasıl durur? Eski müzeler onu dik dikerdi. Gövdeyi ve kuyruğu ayarla, bırak.',ex='Gövde **yatay**, kuyruk havada: bir tahterevalli. 1970’lerde anlaşıldı; müzeler iskeletleri söküp yeniden dikti. Kuyruk ağırlık değil, **denge çubuğu**.'),
 tani('Fizik izin veriyor mu?',
  q3('Bir hayvanın **boyunu iki katına** çıkarsan ağırlığı kaç katına çıkar?',dict(**KGT,a=kt(120,170,'1',60,60,'#dfe8cf',z1=22),b=kt(330,140,'2',120,120,'#dfe8cf',z1=30)),['Sekiz kat','İki kat','Dört kat'],'En, boy, derinlik: 2×2×2. Bacak kesiti ise yalnız dört kat artar. O yüzden dev hayvanın bacağı **sütun** gibidir; karıncayı büyütsen çökerdi.',['','Yalnız uzamıyor, genişliyor da.','Derinliği unuttun.']),
  q3('Boynu dokuz metre yukarıda. Kan beyne nasıl çıkıyor?',dict(**ORM,a=uzun(240,s=1)),['Çoğu boynunu yatay tuttu','İkinci bir kalbi vardı','Beyni karnındaydı'],'Dik boyun, insanınkinin **beş altı katı** tansiyon isterdi. Eklemlere bakılırsa pek çoğu boynu öne uzatıyordu; ne kadar kaldırdıkları hâlâ tartışılıyor.',['','Kanıt yok.','“İkinci beyin” eski bir efsane.'])),tag='Yap')

# ───────── 13
avci=D('avci','Kral',9,
 A('Kemik kıran',
  F('**Sue**: bulunan en eksiksiz T. rex’lerden. 12 metre, sekiz dokuz ton. Muz boyunda dişleri kesmez, **delip kırar**. Isırığı bir arabayı ezecek güçte: timsahınkinin iki üç katı.','trex'),
  T('Gözleri **öne** bakar: iki göz aynı şeyi görünce uzaklık ölçülür. Kulağı ve koku bölgesi beyninde kocaman. “Kıpırdamazsan görmez” bir film uydurması; seni **koklardı** zaten.',yeni=1,**COL,a=rex(280,s=1.05),b=dict(kisi(70,238,s=.62,yuz='saskin'))),
  T('Hız? Bu ağırlıkta gerçekten koşsaydı bacak kemikleri kırılırdı. Çoğu tahmin saatte **20–30 kilometre**. Sen kısa mesafede kaçabilirsin; bir Triceratops kaçamaz.',yeni=1,**KGT,a=cb(110,140,'insan','25–35',c='#8a9aba'),b=cb(240,110,'T. rex','20–30',c=K),c=cb(370,170,'devekuşu','70',c=Yy))),
 A('Kol meselesi',
  T('Kolu bir metre, ama **senin** kolundan güçlü: iki yüz kilo kaldırabilirdi. Neden küçüldü? Baş bütün işi üstlenince kol gereksiz ağırlıktı; bir başka fikir: sürü yemekte **ısırılmasın** diye.',**KGT,a=kt(130,130,'baş büyür',150,70,'#f2ddd0',z1=20),b=ob('ok',210,130,x2=270,y2=130,w=5),c=kt(350,130,'kol küçülür',160,70,'#dfe8f4',z1=20)),
  T('Avcı mı, leşçi mi? İkisi de. Bir Edmontosaurus’un kuyruğunda, içinde **T. rex dişi** kalmış ve çevresi **iyileşmiş** bir yara var. Yani canlıyı kovaladı ve kaçırdı.',yeni=1,**KGT,a=ob('cizgi',90,140,x2=390,y2=140,c='#cbb68c',w=26),b=ob('daire',240,140,w=17,c='#c8a07a'),c=yazi(240,205,'diş, iyileşen kemiğin içinde',18,K)),
  T('Bir hesaba göre aynı anda **20 bin** kadar T. rex yaşıyordu; toplam 2,4 milyon yılda bir iki buçuk milyar. Bugün elimizde yüz kadarının kemiği var.',yeni=1,**COL,**{f'r{i}':rex(100+i*95,s=.45) for i in range(4)})),
 B('soru','Öteki avcılar',
  F('T. rex’ten uzun, belki 14 metre. Sırtında yelken, çenesi **timsah** gibi, kemiği ağır, kuyruğu kürek: balık avcısı. 2026’da Nijer’den başı **ibikli** ikinci bir türü tanıtıldı.','spino','Spinosaurus yüzer miydi?'),
  F('Hindi boyunda, tüylü. İkinci parmağındaki **orak pençe** havada tutulurdu. Moğolistan’da bir Protoceratops’la **boğuşurken** kum altında kalmış bir çift bulundu.','velo','Velociraptor ne kadardı?'),
  ZZ('Nanotyrannus var mıydı?','Kırk yıl “küçük T. rex mi, **ayrı tür** mü?” diye tartışıldı. 2025’te *Nature*’da çıkan bir çalışma, 20 yaşında ve büyümesi bitmiş küçük bir bireyi inceledi: **ayrı tür**. Yeni iskeletler sınayacak.'.replace('*',''),**KGT,a=rex(150,s=.55,kk=5),b=rex(350,s=1))),
 tani('Kanıtı tart',
  q3('T. rex’in **sürüyle** avlandığını söylemek için ne isterdin?',dict(**COL,a=rex(130,s=.6),b=rex(250,s=.7),c=rex(380,s=.6)),['Yan yana giden, aynı günlük izler','Aynı müzede duran iki iskelet','Bir filmdeki sahne'],'Kanada’da üç büyük tiranozorun **birlikte** yürüdüğü izler var. Bir ipucu; ama birlikte yürümek ile plan yapmak ayrı şeyler.',['','Müzeye biz koyduk.','Yönetmen kanıt sunmaz.']),
  q3('Kemikte **iyileşmemiş** diş izleri var. Ne kesindir?',dict(**KGT,a=ob('cizgi',90,140,x2=390,y2=140,c='#cbb68c',w=26),b=yazi(240,150,'⋮⋮⋮',40,K)),['O etin yendiği','O hayvanı onun öldürdüğü','Hayvanın kaçtığı'],'Avlamış da olabilir, leş bulmuş da. İyileşme varsa hayvan **canlıydı**. Bir dedektif gibi: ne gördüğün ile ne çıkardığını ayır.',['','Leşe de aynı iz kalır.','Kaçsa kemik iyileşirdi.'])),tag='Öğren')

# ───────── 14
tuy=D('tuy','Penceredeki dinozor',10,
 A('1996, bir köylünün taşı',
  F('Çin’in kuzeydoğusunda bir çiftçi göl kayasını yardı: **Sinosauropteryx**. Sırtı boyunca, kemikten başka bir şey: ince, kıl gibi **tüyler**. Uçamayan bir dinozorda tüy.','sino'),
  T('Tüy uçmak için **çıkmadı**. Önce kıl gibi ince teller: sıcak tutar. Sonra dallı, yumuşak hav. Sonra düz yüzeyli tüy: gösteriş ve kuluçka. En sonunda **eğri** uçuş tüyü.',yeni=1,**KGT,a=ob('dintuy',75,130,k2=1,t='ısı'),b=ob('dintuy',185,130,k2=2,t='hav'),c=ob('dintuy',295,130,k2=3,t='gösteriş'),d=ob('dintuy',405,130,k2=4,t='uçuş')),
  F('**Microraptor**: karga boyunda, kollarında **ve bacaklarında** kanat. Dört kanatlı bir planör. Tüyündeki renk kesecikleri siyah ve **parlaktı**, sığırcık gibi.','micro')),
 A('Renk nasıl biliniyor?',
  T('Tüyün rengini **melanozom** denen kesecikler verir. Sosis biçimli olan siyah, yuvarlak olan kızıl. Biçimi taşta kalmış. 2010’da Sinosauropteryx’in kuyruğu okundu: **kızıl-kahve ve ak halkalı**.',**LAB,a=ob('daire',130,140,w=40,c='#a5522a'),b=yazi(130,215,'yuvarlak: kızıl',17),c=ob('cizgi',300,140,x2=380,y2=140,c='#1d1d22',w=34),d=yazi(340,215,'uzun: siyah',17)),
  F('**Archaeopteryx**, 150 milyon yıllık, Almanya. Kanadı ve uçuş tüyü kuş; **dişi, pençesi ve uzun kemikli kuyruğu** sürüngen. Darwin’in kitabından iki yıl sonra bulundu; bundan iyi bir hediye olamazdı.','arke')),
 B('kartlar','Kuşta ne aramalı?',
  F('Kazuarın **ayağına ve başına** bak. Bu bir akraba benzetmesi değil; aile fotoğrafı.','kazuar','Kazuar','ibik ve pençe'),
  ZZ('Lades kemiği','Tavuktaki **V biçimli** kemik T. rex’te de var. Uçarken yay gibi çalışır; uçmayanda göğsü taşırdı.',i='sofrada',**KGT,a=ob('cizgi',240,90,x2=180,y2=200,c='#b59f78',w=16),b=ob('cizgi',240,90,x2=300,y2=200,c='#b59f78',w=16)),
  F('Yumurtalarının üstünde, kolları açık **ölmüş** bir Citipati. Kum tepesi çökmüş, kalkmamış. Tavuk da aynı pozda oturur.','yuva','Kuluçka','Moğolistan'),
  ZZ('Bilek','Kanadın katlanması için **yarım ay** biçimli bir bilek kemiği gerekir. Velociraptor’da da var: avını kavrayan hareket, kanat çırpmanın atası.',i='kanat',**KGT,a=ob('cizgi',120,180,x2=230,y2=120,c='#b59f78',w=16),b=ob('daire',240,115,w=13,c=OR),c=ob('cizgi',252,120,x2=360,y2=180,c='#b59f78',w=16))),
 tani('Balkona bak',
  q3('“Dinozorlar **yok oldu**” cümlesini tek sözcükle düzelt.',dict(**KGT,a=yazi(240,185,'🐦',100)),['“Uçamayan” dinozorlar yok oldu','“Büyük” kuşlar yok oldu','“Bütün” dinozorlar yok oldu'],'Bugün **11 bin** kuş türü var: memeli türlerinin neredeyse iki katı. Dinozorlar çağı bir bakıma sürüyor; sabah pencerene konuyor.',['','Kuşlar kaldı.','O zaman serçe nereden geldi?']),
  q3('Bir fosilde tüy izi **yok**. Hayvan tüysüzdü diyebilir misin?',dict(a=res('velo',360)),['Hayır, kum taşı tüyü saklamaz','Evet, olsa görünürdü','Evet, hepsi pulluydu'],'Velociraptor kum taşında yatıyor; tüyünü **kemikteki boğumlardan** öğrendik. Kanıtın yokluğu, yokluğun kanıtı değildir.',['','İnce göl çamuru gerekir.','Çoğunun tüyü, bazısının pulu vardı.'])),tag='Öğren')

# ───────── 15
iz=D('iz','İzden hıza',9,
 A('Hayvanın bıraktığı an',
  F('Kemik ölümü, iz **yaşamı** saklar. Bu eğik kaya bir zamanlar düz çamurdu. Bir öğleden sonra birileri geçti, güneş kuruttu, ertesi sel üstünü örttü.','izler'),
  T('Üç parmaklı ve pençeli: **etçil**. Üç parmaklı, küt: iki ayaklı otçul. Tabak gibi yuvarlak: **sauropod**. İzin yaratıcısını tür adıyla bilemeyiz; ayakkabı numarası gibi, sahibini değil **ailesini** söyler.',yeni=1,**COL,a=ob('dinizc',110,140,tip='teropod',w=80,t='etçil'),b=ob('dinizc',240,140,tip='kus',w=60,t='kuş'),c=ob('dinizc',370,140,tip='sauropod',w=90,t='uzun boyunlu'))),
 A('Kumsaldaki matematikçi',
  T('1976’da İngiliz zoolog **Alexander** çocuklarını kumsalda yürüttü, koşturdu, ölçtü. Fil, at, devekuşu: hepsinde aynı bağ. **Kalça yüksekliği** ile **adım boyu** hızı veriyor.',**COL,a=dict(ob('kisi',140,238,s=1.4,boy='cocuk',adim=1)),b=bil(300),c=ob('belge',400,150,w=70,h=90,t='hız',z1=18)),
  T('Kalçayı izden nasıl bilirsin? İskeletlerde kalça, ayak boyunun **dört katı** kadar. 50 santimlik ayak, iki metrelik kalça. Adım, kalçanın iki katından kısaysa yürüyor, **üç katını** geçince koşuyor.',yeni=1,**KGT,a=ob('dinizc',110,150,tip='teropod',w=60,t='50 cm'),b=yazi(200,155,'× 4 =',26),c=ob('cizgi',300,70,x2=300,y2=230,c=K,w=5),d=yazi(380,155,'2 m kalça',22))),
 dict(t='diniz',h='İzi ölç',tur=[
  dict(ayak=50,adim=2.6,tip='teropod',b='Çamurda düzgün aralıklı izler. Mavi çerçeveyi ize, kırmızı çizgiyi **aynı ayağın** iki izine uydur.',ex='Altı yedi kilometre: bizim hızlı **yürüyüşümüz**. Bulunan izlerin neredeyse hepsi yürüyüştür; hayvan çamurda koşmaz, sen de koşmazsın.'),
  dict(ayak=35,adim=5.6,tip='teropod',b='Bu kez izler **çok seyrek**. Bir şey acele etmiş.',ex='Koşuyor. İspanya’nın La Rioja bölgesinde benzer izlerden saatte **45 kilometreye** varan hız hesaplandı. Yeni bir çalışma uyarıyor: ıslak zeminde formül hızı **fazla** gösterebilir.'),
  dict(ayak=80,adim=3,tip='sauropod',b='Dev, yuvarlak izler. Ayak **80 santim**.',ex='Beş kilometre. Altmış ton, sakin sakin, senin gezinti hızında. Acelesi yok; ona **kim** ne yapabilir?')]),
 tani('Sahneyi kur',
  q3('Yan yana giden **on bir** sauropod izi. Küçük ayaklar ortada, büyükler kenarda. Ne düşündürür?',dict(**COL,**{f's{i}':ob('dinizc',80+i*55,100+(i%2)*70,tip='sauropod',w=30+(i in(0,6))*26) for i in range(7)}),['Yavruları içeride yürüyen sürü','On bir hayvanın kavgası','Aynı hayvanın on bir turu'],'Teksas’taki ünlü yol böyle yorumlandı. Bazı araştırmacılar “ortadakiler belki **sonradan** geçti” der. Üst üste binen izlere bakılır: hangisi hangisine basmış?',['','İzler paralel ve düzenli.','Ayak boyları farklı.']),
  q3('Otçul izinin üstünde etçil izi var. **Kovalamaca** mı?',dict(**COL,a=ob('dinizc',150,150,tip='sauropod',w=80),b=ob('dinizc',175,140,tip='teropod',w=50,c='#5a4326')),['Belki; belki de saatler sonra geçti','Kesin, yakalamak üzere','Hayır, etçiller iz bırakmaz'],'Üstteki **sonra** basmıştır, o kadar. Hız ve yön birlikte değişiyorsa kovalamaca güçlenir.',['','Zaman farkını iz söylemez.','İzlerin çoğu onların.'])),tag='Yap')

# ───────── 16
aile=D('aile','Yuva, sürü, ses',9,
 A('İyi anne kertenkele',
  F('Montana, 1978: bir tepede onlarca **yuva**, içlerinde yavrular. Yavruların bacağı zayıf ama **dişi aşınmış**: demek ki yuvada besleniyorlardı. Adı **Maiasaura**, “iyi anne kertenkele”.','maia'),
  T('Yuvalar birbirinden bir yetişkin boyu uzakta: kuş kolonisi gibi. Üstüne oturamazdı, üç ton. Yumurtayı **çürüyen bitkiyle** örtüp ısıttı; bugün bazı kuşlar da böyle yapar.',yeni=1,**COL,**{f'y{i}':yazi(90+i*100,(150,200)[i%2],'🥚',46) for i in range(4)})),
 A('İbiğin içi boş',
  F('**Parasaurolophus**: başından geriye bir buçuk metrelik ibik. Yüz yıl boyunca şnorkel, kılıç, silah dendi. Ucunda delik **yok**. Kesince içinden boru çıktı: burundan ibiğe, geri, gırtlağa.','para'),
  T('Uzun, kıvrık bir boru: **trombon**. Uzun boru kalın ses verir. Kalın ses ormanda ağaca takılmaz, **kilometrelerce** gider. Filler de böyle konuşur; çoğunu biz duyamayız.',yeni=1,**ORM,a=yazi(130,180,'🎺',80),b=ob('halka',300,150,w=30,h=4,c='#2f5a8a'),c=ob('halka',300,150,w=60,h=4,c='#2f5a8a'),d=ob('halka',300,150,w=90,h=4,c='#2f5a8a'))),
 dict(t='dinboru',h='İbiği çal',tur=[
  dict(boy=2.9,b='Yetişkinin ibiğindeki boru, gidiş dönüş. “Aranan ses”i dinle; **boruyu** uzatıp kısaltarak aynı sesi bul. (Kulaklık iyi olur; telefon hoparlörü kalın sesi zayıf verir.)',ex='59 titreşim: bir **kontrbasın** en kalın telleri. 1997’de bilgisayar tomografisiyle aynı şey yapıldı; ses, alçak bir gemi düdüğüne benziyordu.'),
  dict(boy=1.2,b='Bu, **yavrunun** ibiği: daha kısa. Aranan ses daha ince.',ex='143 titreşim. Yavru ve yetişkin **farklı** ses çıkarıyordu: karanlıkta “kim orada?” sorusunun cevabı.')]),
 fms('Ne işe yarardı?','Boynuz, plaka, kalkan. Bugünkü hayvanlara bakıp en olası **ilk işi** seç.',[('g','Gösteriş, tanıma'),('s','Savunma'),('b','Beslenme')],
  ('🦏','Triceratops’un kalkanı','g','Kalkanda rakip **boynuz yaraları** da var; geyik boynuzu gibi. Yavruda küçük, yetişkinde kocaman: ergenlik işareti.','Yavruda neden küçük?'),
  ('🔨','Ankylosaurus’un kuyruk topuzu','s','Bir bacağı **kırabilirdi**. Birbirlerine de vurdukları düşünülüyor.','Elli kiloluk kemik top ne yapar?'),
  ('🍃','Stegosaurus’un sırt plakaları','g','İnce ve damarlı; zırh için **fazla kırılgan**. Renk değiştirip gösteriş yapmış olabilir.','Kırılgan kalkan olur mu?'),
  ('🦆','Ördek gagalıların yüzlerce dişi','b','Dişler üst üste dizili bir **değirmen**; aşınan düşer, alttaki çıkar.','Ne öğütüyor?'),
  ('🌵','Stegosaurus’un kuyruk dikenleri','s','Bir Allosaurus’un omurunda **tam o biçimde** bir delik bulundu.','Dikenin deliğe uyması ne demek?')),
 tani('Davranış taşlaşır mı?',
  q3('Yavruların dişi **aşınmış**, bacağı zayıf. Neden önemli?',dict(a=res('maia',380)),['Yuvada başkası besliyordu demek','Yavrular avlanıyordu demek','Yavrular hastaydı demek'],'İki küçük gözlem birleşince **ana babalık** çıkıyor. Bilim çoğu zaman böyle: tek kemik değil, iki ipucunun kesiştiği yer.',['','Bacakları koşmaya yetmiyordu.','Hepsi aynı durumda.']),
  q3('Kocaman ibik avcıya da “buradayım” der. Neden yine de **seçildi**?',dict(a=res('para',360)),['Eş bulmaya katkısı riskten büyüktü','İbikle su soluyordu','Avcı yoktu'],'Tavus kuşunun kuyruğu gibi: yaşamak yetmez, **yavru bırakmak** gerekir. Darwin buna eşeysel seçilim dedi.',['','Ucunda delik yok.','T. rex’in akrabaları oradaydı.'])),tag='Yap')

# ───────── 17
deniz=D('deniz','Dinozor olmayan devler',8,
 A('Denize dönenler',
  F('**İhtiyozor**: karada yürüyen bir sürüngenin torunu. Suya döndü ve balığa, yunusa benzedi. Yumurta için karaya çıkamazdı: **doğurdu**. Bazı fosillerde yavru doğarken taşlaşmış.','ichth'),
  T('Köpek balığı, ihtiyozor, yunus: biri balık, biri sürüngen, biri memeli. Aynı biçim, **üç ayrı** yoldan. Su, hızlı yüzene aynı kalıbı dayatır. Buna **yakınsama** denir.',yeni=1,**DEN,a=yazi(100,165,'🦈',70),b=yazi(240,170,'🐟',70),c=yazi(380,165,'🐬',70)),
  F('**Mosasaurus**: otobüsten uzun bir deniz kertenkelesi; en yakın akrabası bugünkü **varan ve yılan**. 1770’lerde Hollanda’da bir taş ocağında bulunan çenesi, yok oluş fikrini başlatanlardan oldu.','mosa')),
 A('Gökte',
  F('**Pterodactylus**. Kanadı deri; onu geren tek bir **yüzük parmağı**. Omurgalılar arasında ilk uçan onlar: kuşlardan 70 milyon yıl önce.','ptero'),
  F('**Quetzalcoatlus**: kanat açıklığı on metre, yerde **zürafa** boyunda. Kalkmak için dört ayağıyla sıçrıyordu, sırıkla atlar gibi. Uçan en büyük hayvanlardan.','quetz')),
 A('Peki ya burası?',
  T('Dinozorlar yaşarken Anadolu’nun çoğu **Tetis** adlı bir okyanusun dibiydi ve parça parça adalardı. O yüzden bizde bol bol **ammonit** var; kesin tanınmış bir dinozor iskeleti ise henüz **yok**.',**DEN,a=kt(130,110,'ada',90,50,'#d9c08a',z1=18),b=kt(300,90,'ada',70,40,'#d9c08a',z1=18),c=kt(380,170,'ada',80,44,'#d9c08a',z1=18),d=yazi(230,205,'Tetis Okyanusu',24,'#fff')),
  T('Ama bir dev var: 1999’da **Kastamonu Devrekani’de**, Beyler Barajı kıyısında bir **Mosasaurus** çenesi bulundu. 15 metrelik hayvan, dinozorların son günlerinde Karadeniz’in yerindeki denizde yüzüyordu.',yeni=1,**DEN,a=yazi(240,150,'Devrekani, 1999',30,'#fff'),b=yazi(240,205,'68 milyon yıl kadar önce',20,'#dff0f7')),
  F('Ankara’nın taş ocaklarında, Haymana’da, Bilecik mermerinde kıvrık kabuk görürsen **ammonittir**. Bankanın, metronun mermer duvarına da bak: şehirde fosil avı bedava.','ammon')),
 tani('Yakınsama avı',
  q3('Kuş, yarasa ve pterozorun kanadı. **Ortak** olan ne?',dict(**KGT,a=yazi(100,160,'🐦',60),b=yazi(240,160,'🦇',60),c=dict(k='resim',x=390,y=145,n='din-ptero',w=130,cer=1)),['Kol aynı atadan, kanat ayrı ayrı','Kanat da kol da tek bir uçan atadan','Üçü de tüylü'],'Kuşta tüy, yarasada **dört** parmak, pterozorda **tek** parmak. Aynı koldan üç ayrı çözüm.',['','Ortak ataları yürüyordu.','Yalnız kuşta tüy var.']),
  q3('Mermer duvarda spiral gördün, ama ortası **odacık odacık**. Salyangoz mu?',dict(a=res('ammon',250)),['Ammonit, odacıkları var','Evet, deniz salyangozunun eskisi','Bir bitki kökü'],'Mürekkep balığının akrabası; hayvan yalnız **son** odada yaşar, gerisi yüzdürme tankı. Salyangozun kabuğu bölmesizdir.',['','Onun içi tek boşluk.','Kök böyle düzenli kıvrılmaz.'])),tag='Öğren')

# ───────── 18
son=D('son','Bir bahar günü',10,
 A('66 milyon yıl önce',
  T('Göktaşı **on kilometre** çapında: ucu denize değdiğinde arkası hâlâ yolcu uçaklarının yüksekliğinde. Saniyede yirmi kilometre. Meksika’nın Yukatan kıyısına indi.',**UZ,a=ob('dinmeteor',300,110,s=1.3),b=ob('daire',60,330,w=140,c='#2f6a92')),
  F('Açtığı çukur **180 kilometre**. Bugün altı deniz, üstü orman; yer altındaki halkayı petrol arayanlar buldu. Bölgedeki doğal kuyular (senote) tam **kenarında** dizilidir.','carpma'),
  F('Dünyanın her yerinde aynı ince **kil çizgisi**. İçinde yeryüzünde az, göktaşlarında çok bulunan **iridyum** var. 1980’de Alvarez baba oğul bunu buldu. Çizginin altında dinozor var, üstünde yok.','sinir')),
 B('zaman','Sonraki iki yıl',
  ZZ('İlk dakikalar','11 büyüklüğünde deprem, yüz metreyi aşan dalgalar. Kuzey Dakota’da balıkların solungacında o gün yağan **cam boncuklar** bulundu. Kemiklerinin halkası mevsimi de söyledi: **bahar**.',i='dakika',**DEN,a=yazi(240,180,'🌊',110)),
  ZZ('İlk saatler','Göğe savrulan kaya geri yağarken havayı **fırın ızgarası** gibi ısıttı. Açıkta olan yandı; toprağın on santim altı serindi.',i='saat',zf=ob('fon',240,145,z=-9,c='#c8502a'),a=yazi(240,180,'🔥',110)),
  ZZ('İlk haftalar','İnce toz ve kurum güneşi kapattı. Bir modele göre fotosentez iki haftada durdu ve **620 gün** geri gelmedi. Sıcaklık on beş derece düştü.',i='hafta',**GECE,a=yazi(240,180,'🌑',100)),
  ZZ('Aylar','Yaprak yok, otçul yok, etçil yok. Yerde **leş, tohum, mantar**. Küçükler bunlarla geçindi. Denizde ince kabuklular eridi, ammonitler bitti.',i='ay',**GECE,a=yazi(150,180,'🍄',70),b=yazi(320,180,'🌰',70)),
  ZZ('Yıllar','İlk yeşeren **eğrelti otu**. Yanık arazide bugün de öyle olur. Türlerin dörtte üçü gitmişti.',i='yıl',**ORM,a=yazi(240,200,'🌿',110))),
 dict(t='dinson',h='Bir beden seç, dayan',b='Göktaşı düşmek üzere. **Dört** özellik seç ve 620 günü geçir. Şimdiki seçim bir otçul dinozora benziyor; birden çok çözüm var.',ex='Sekiz birleşim yaşıyor: küçük, **tohum ve böcek** yiyen, saklanan; ya da yavaş yakıp suda bekleyen timsah. İlk tarif, o gün ayağının altında gezen **memeliydi**.'),
 tani('Neden onlar?',
  q3('Kuşlar da dinozordu. Neden **bir kısmı** kaldı?',dict(**GECE,a=yazi(240,180,'🐤',100)),['Yerde yaşayan, tohum yiyenler kaldı','Uçup göktaşının düştüğü yerden kaçtılar','Soğuğu sevdikleri için'],'Ormanlar yanınca **ağaç kuşları** gitti. Dişli kuşlar da. Gaga ve tohum: bugünkü bütün kuşlar o birkaç yerden bitmenin torunu.',['','Gidecek bir yer yoktu; felaket her yerdeydi.','Soğuk tek dert değildi.']),
  q3('Aynı yıllarda Hindistan’da dev lavlar da akıyordu. Suçlu **hangisi**?',dict(**KGT,a=yazi(130,170,'☄️',80),b=yazi(350,170,'🌋',80)),['Ana darbe göktaşı, lav tartışmalı','Yalnız lav; göktaşının etkisi olmadı','İkisi de değil, hastalık'],'Kil çizgisi ile yok oluş **aynı** anda. Lav binlerce yıl önce başlamış, sonra da sürmüş; ortamı ne kadar yıprattığı hâlâ araştırılıyor.',['','Zamanlama göktaşına uyuyor.','Hastalık denizle karayı birden vurmaz.'])),tag='Yap')

# ───────── 19
memeli=D('memeli','Sıra küçüklerde',8,
 A('Gececi',
  T('Memeliler dinozorlarla **aynı** zamanlarda çıktı ve 150 milyon yıl küçük kaldı. Gündüz devlerindi; onlar **gece** yaşadı. İzi hâlâ sende: çoğu memeli renkleri kötü görür, iyi duyar, iyi koklar.',**GECE,a=yazi(150,200,'🐁',70),b=rex(340,s=.9,c='#3f4a34',c2='#2f3826')),
  T('Göktaşından yüz bin yıl sonra en büyük memeli **sıçan**, yedi yüz bin yıl sonra elli kiloluk. On milyon yılda yarasa, balina ve at ataları. Boş dükkânlar hızla **kiralandı**.',yeni=1,**KGT,a=cb(100,14,'0,1 milyon','sıçan',c='#8a6a4a'),b=cb(240,60,'0,7 milyon','50 kg',c='#8a6a4a'),c=cb(380,160,'25 milyon','15 ton',c='#8a6a4a'))),
 A('İki büyük dönüş',
  F('**Basilosaurus**, 40 milyon yaşında, 15 metre. Adı “kral kertenkele”, ama bir **balina**; Mısır’da çölün ortasında. Yanında minicik **arka bacakları** var, dizi ve ayağıyla.','basil'),
  T('Kurt boyunda, su kenarında gezen toynaklı bir hayvan; sonra timsah gibi yüzen; sonra bacağı küçülen; sonra Basilosaurus. **On milyon yıl**. Balina nefes almak için hâlâ yukarı çıkar: karadan kalma ciğer.',yeni=1,**DEN,a=kt(75,120,'yürüyen',110,56,'#e8dcc0',z1=17),b=kt(195,140,'timsah gibi',110,56,'#e8dcc0',z1=16),c=kt(315,160,'küçük bacak',110,56,'#e8dcc0',z1=16),d=yazi(420,190,'🐋',60)),
  F('**At**: ormanda, tilki boyunda, dört parmaklı. Orman çekilip **ot** yayılınca bacak uzadı, parmak bire indi, diş yükseldi. Ama düz bir çizgi değil: çoğu dalı kurumuş bir **çalı**. Bugün tek dal kaldı.','at')),
 fms('Hangi dükkân?','Dinozorlardan boşalan işe hangi memeli girdi?',[('d','Uzun boyunlu otçul'),('a','İri etçil'),('u','Deniz avcısı')],
  ('🦒','Zürafa','d','Ağacın üst katını **yine** boyun kiraladı.','Neyi yiyor?'),
  ('🐅','Kaplan','a','İki ayak yerine dört, tek ısırık yerine **pençe ve diş**.','Kimin yerinde?'),
  ('🐋','Katil balina','u','Mosasaurus’un işi. İkisi de **karadan** dönmüş, nefes almaya çıkar.','Denizin tepesindeki kim?'),
  ('🐘','Paraceratherium: 5 metre omuz, boynuzsuz gergedan','d','Gelmiş geçmiş en büyük kara memelisi; **15–20 ton**. Türkiye’de de kemikleri var.','Ağaç tepesine kim uzanır?')),
 tani('Rastlantı',
  q3('Göktaşı **on dakika** sonra gelse derin okyanusa düşecekti. Muhtemel sonuç?',dict(**KGT,a=ob('dinmeteor',150,110),b=rex(340,s=.8)),['Daha az toz, belki dinozorlar sürerdi','Hiçbir şey değişmezdi','Dünya ikiye ayrılırdı'],'Yukatan’ın kayası **kükürt ve petrol** doluydu; kurum ve asit ondan. Aynı taş, başka yer, başka tarih. Bu satırları kimse okumuyor olabilirdi.',['','Yeryüzünün yalnız sekizde biri bu kadar tehlikeliydi.','On kilometre bunun için çok küçük.']),
  q3('Balinanın içindeki **işe yaramaz** kalça kemiği neyi gösterir?',dict(a=res('basil',420)),['Atasının bacaklı olduğunu','İleride bacak çıkacağını','Kemik hastalığını'],'Beden, geçmişin **tamamını silmez**. Sende de var: kuyruk sokumu.',['','Evrim ileriye hazırlık yapmaz.','Her balinada var.'])),tag='Öğren')

# ───────── 20
insan=D('insan','Gece yarısına bir dakika',9,
 A('İki ayak',
  F('**Lucy**, Etiyopya, 3,2 milyon yıl. Bir metre on santim. Beyni şempanze kadar, ama **kalçası ve dizi** bizim gibi: yürüyordu. Demek ki önce ayağa kalktık, sonra **akıllandık**.','lucy'),
  F('**Laetoli**, Tanzanya, 3,66 milyon yıl. Taze volkan külünün üstünde yan yana iki kişi, biri belki küçük. Parmaklar yanda değil, **önde**. Bir ara biri durup yana dönmüş, sonra devam etmiş.','laet'),
  T('Beyin iki milyon yılda **üç katına** çıktı. Et ve pişmiş yemek, taş alet, kalabalık. Beyin bedenin yüzde ikisi, ama yakıtın **beşte birini** yer: pahalı bir organ, ancak zengin sofrada büyür.',yeni=1,**KGT,a=cb(110,58,'Lucy','450 cc',c='#8a9aba'),b=cb(240,115,'H. erectus','900 cc',c='#8a9aba'),c=cb(370,172,'sen','1350 cc',c=K))),
 A('Yolun üstündeki ülke',
  T('**Çankırı, Çorakyerler**: 8,7 milyon yıllık bir kuyruksuz maymun yüzü, *Anadoluvius*. Bulanlar, insan soyunun kökünün bir bölümünün **Avrupa ve Anadolu’da** olabileceğini savunuyor; çoğunluk hâlâ Afrika diyor.'.replace('*',''),**COL,a=yazi(130,190,'🦧',90),b=kt(330,140,'8,7 milyon\nÇankırı',170,90,'#fff',z1=22)),
  T('**Denizli, Kocabaş**: mermer (traverten) keserken testerenin altından bir **kafatası** çıktı: Homo erectus, bir milyon yıldan eski. Afrika’dan çıkanlar buradan geçti. Alnındaki izler belki **verem**.',yeni=1,**COL,a=yazi(130,190,'💀',90),b=kt(330,140,'1 milyondan eski\nDenizli',190,90,'#fff',z1=21)),
  T('**Manisa, Kula**: volkan külünde ayak izleri. İnsan ve **köpek**, yan yana. 4.700 yıl kadar önce, Tunç Çağı; yanardağı seyretmeye gitmiş olabilirler. Bugün müzede ve arazide görülebiliyor.',yeni=1,**COL,a=yazi(130,170,'👣',80),b=yazi(240,170,'🐾',70),c=kt(380,140,'4.700 yıl\nKula',130,90,'#fff',z1=20))),
 A('Tek kalan',
  T('100 bin yıl önce Dünya’da en az **beş** insan türü vardı: biz, Neandertal, Denisova, küçük Flores ve Luzon insanı. Bugün bir. Ama bütünüyle gitmediler: Afrika dışındaki herkeste **yüzde iki** kadar Neandertal geni var.',**KGT,**{f'k{i}':dict(kisi(80+i*80,238,c=c,s=s)) for i,(c,s) in enumerate([('#3f6fa8',1),('#8a5a4a',.92),('#6a7a4a',.95),('#a5834a',.62),('#7a5a7a',.62)])}),
  F('**Mamut**: son topluluk Sibirya’nın kuzeyindeki Wrangel adasında, **piramitler dikilirken** hâlâ yaşıyordu. Soğuk çekildi, biz mızrakla geldik; ikisi birden.','mamut')),
 tani('Sıra ve neden',
  q3('Hangisi **önce** geldi?',dict(a=res('laet',260)),['Dik yürümek','Büyük beyin','Taş alet'],'En az dört milyon yıl önce yürüyorduk; alet 3,3, büyük beyin 2 milyondan sonra. Eller **boşalınca** alet mümkün oldu.',['','Lucy’nin beyni küçüktü.','Eller önce boş kalmalıydı.']),
  q3('Neandertal geni bugün **sende** varsa bu ne demek?',dict(**KGT,a=dict(kisi(170,238,c='#8a5a4a')),b=dict(kisi(310,238))),['Atalarımız onlarla çocuk yapmış','Neandertal’den türedik','Ölçüm hatası'],'50 bin yıl kadar önce, büyük olasılıkla **Ortadoğu’da**. Bu genlerin bazısı bağışıklıkta hâlâ iş görüyor.',['','Ayrı bir dal; kuzen.','Binlerce kişide aynı parça çıktı.'])),tag='Öğren')

# ───────── 21
bugun=D('bugun','Altıncı mı?',8,
 A('Bir kuşun son yılı',
  F('**Dodo**: Mauritius adasında, düşmansız, uçmayı unutmuş koca bir güvercin. 1598’de gemiler geldi; domuz ve sıçan yumurtalarını yedi. 1680’lerden sonra **gören yok**. Yüz yıl bile sürmedi.','dodo'),
  T('Türler her zaman yok olur; sakin zamanda memelilerde **iki yüz yılda bir** kadar. Son yüzyılda bilinen kayıplar bunun onlarca, belki **yüz katı** hızda.',yeni=1,**KGT,a=cb(150,4,'olağan','1',c='#8a9aba'),b=cb(330,170,'son yüzyıl','onlarca kat',c=K)),
  T('Beş büyük yok oluşta türlerin en az **dörtte üçü** gitti. Bugün kayıtlı kayıp yüzde birin altında. Yani altıncının **içinde** miyiz? Çoğu uzman “bu hızla sürerse yüzyıllar içinde oraya varır” diyor.',yeni=1,**KGT,a=ob('cizgi',60,150,x2=420,y2=150,c='#cbbfae',w=22),b=ob('cizgi',60,150,x2=66,y2=150,c=K,w=22),c=ob('cizgi',330,120,x2=330,y2=180,c='#1d1d22',w=3),d=yazi(330,205,'büyük yok oluş: %75',17),e=yazi(80,205,'bugün',17,K))),
 fms('Kim daha çok tehlikede?','Geçmişteki yok oluşlardan çıkardığın kural: iri, seçici, tek yerde yaşayan ilk gider.',[('t','Kırılgan'),('d','Dayanıklı')],
  ('🐼','Yalnız bambu yiyen panda','t','**Seçici** ve az yavru. Koruma sayesinde sayısı artıyor.','Bambu biterse?'),
  ('🪳','Her şeyi yiyen hamamböceği','d','Lystrosaurus’un bugünkü **karşılığı**.','Neyi yemez ki?'),
  ('🐻‍❄️','Buz üstünde fok avlayan kutup ayısı','t','İri ve **tek** bir av yöntemine bağlı.','Buz giderse?'),
  ('🐀','Her limanda yaşayan sıçan','d','Bizimle birlikte **yayıldı**.','Bir ada batsa bitmez.'),
  ('🦎','Tek bir adada yaşayan kertenkele','t','Yok oluşların çoğu **adalarda** oldu.','Kaçacak yeri var mı?')),
 A('Geri gelir mi?',
  T('Dinozor DNA’sı yok: en eski okunabilen DNA **iki milyon** yıllık. Mamut içinse taze sayılacak parçalar var. Şirketler file mamut geni ekliyor; çıkan şey mamut değil, **kıllı fil** olur.',**LAB,a=yazi(130,190,'🐘',80),b=yazi(240,170,'+ gen =',26),c=yazi(360,190,'🦣',80)),
  T('Tersinden de deneniyor: tavuk embriyosunda eski genleri **susturulmuş** hâlden uyandırıp diş ve dinozor bileği çıkaranlar oldu. Dinozor, tavuğun içinde yazılı ama **kapalı** duruyor.',yeni=1,**LAB,a=yazi(150,190,'🐔',90),b=ob('ok',220,160,x2=280,y2=160,w=5),c=rex(380,230,s=.6))),
 tani('Bizim payımız',
  q3('Göktaşından **farkımız** ne?',dict(**KGT,a=yazi(130,170,'☄️',80),b=dict(kisi(340,238))),['Ne yaptığımızı biliyoruz','Biz göktaşından çok daha hızlıyız','Hiç fark yok'],'Göktaşı duramazdı. Ozon deliği **durduruldu**, balina avı yasaklandı ve kambur balina geri geldi. Bilmek, bir seçenek demek.',['','Göktaşı bir günde yaptı.','Vazgeçebilen var.']),
  q3('Bir arı türü yok olsa sana **ne**?',dict(**ORM,a=yazi(150,170,'🐝',80),b=yazi(330,180,'🍎',80)),['Meyvenin çoğu böceğe bağlı','Hiçbir şey, başka böcekler de var','Yalnız bal pahalanır'],'Permiyen’de zincirin **altı** kopunca üstü de düştü. Besin ağı, tek tek türlerden değil bağlardan yapılır.',['','Sofranı düşün.','Balı başka arı yapar; elmayı düşün.'])),tag='Öğren')

# ───────── 22
film=D('film','Filmi düzelt',7,
 A('1993',
  T('Jurassic Park çıktığında **iyi** bir bilimdi: dinozorlar hızlı, sıcakkanlı, kuş gibiydi. O filmi izleyen çocukların bir bölümü bugün paleontolog. Ama otuz yılda çok şey değişti.',**GECE,a=rex(300,s=1.1),b=ob('kutu',90,180,w=110,h=60,t='🎬',c='#2b2b30',z1=34))),
 fms('Film mi, bilim mi?','2026’da bildiğimize göre bu sahne duruyor mu?',[('d','Hâlâ doğru'),('y','Düzeltilmeli')],
  ('🦖','T. rex, kıpırdamayan insanı göremiyor.','y','Gözü **kartal** ayarında; ayrıca koklardı.','Koku bölgesi ne kadar büyüktü?'),
  ('🦃','Velociraptor insan boyunda ve pullu.','y','**Hindi** boyunda ve tüylü. Filmdeki, akrabası Deinonychus’un boyunda.','Ön kolundaki boğumlar neydi?'),
  ('🏃','Dinozorlar kuşlara benziyor, sürü hâlinde koşuyor.','d','Yatay gövde, denge kuyruğu, **kuş** ayağı: o zaman yeniydi.','Tahterevalliyi hatırla.'),
  ('🦟','Kehribardaki sivrisinekten dinozor DNA’sı.','y','DNA iki milyon yıldan sonra **okunmaz**; 66 milyonda hiç kalmaz.','En eski DNA kaç yaşında?'),
  ('🐸','Yakasını açıp zehir tüküren Dilophosaurus.','y','İki kanıt da **yok**; gerçeği altı metre boyundaydı.','Hangi kemik bunu gösterirdi?'),
  ('🐘','Brachiosaurus arka ayağına kalkıyor.','y','Ağırlığı **önde**; en zor kalkacak olan o. Diplodocus belki yapabilirdi.','Ön bacağı uzun olan nasıl kalkar?')),
 A('Bilgi nasıl değişir?',
  T('**1854**: burnu boynuzlu su aygırı. **1880**: kanguru. **1970**: yatay koşucu. **2000**: tüylü. Her adım bir yenisinin **yanlışıydı** ve her adımda gerçeğe yaklaştık.',**KGT,a=kt(75,130,'1854\ndört ayak',110,70,'#f2ddd0',z1=17),b=kt(190,130,'1880\ndik',110,70,'#f6e6c0',z1=17),c=kt(305,130,'1970\nyatay',110,70,'#e6ecc8',z1=17),d=kt(420,130,'2000\ntüylü',100,70,'#cfe6d2',z1=17)),
  T('Yılda **kırk elli** yeni dinozor adlandırılıyor; haftada bir. Bildiğimiz türlerin yarısı son otuz yılda bulundu. Sen bu cümleyi okurken bir müze deposunda çekmecede **bekleyen** var.',yeni=1,a=res('lab',400))),
 tani('Haber okumak',
  q3('Başlık: “**En büyük dinozor bulundu!**” Haberin içinde ilk neye bakarsın?',dict(**KGT,a=ob('gazete',240,145,ust='BİLİM',t='EN BÜYÜK\nDİNOZOR!',w=190,h=140,z1=24)),['Kaç kemik bulunduğuna','Çizimin ne kadar etkileyici olduğuna','Yazarın yaşına'],'Tek bir uyluktan boy hesaplanır, hata payı **yüzde 25** olabilir. “En büyük” unvanı bu yüzden birkaç yılda bir el değiştirir.',['','Çizim, kemiğin yüzde beşini gösterir.','Önemli olan yöntem.']),
  q3('İki bilim insanı **zıt** şeyler söylüyor. Bu bilimin zayıflığı mı?',dict(**LAB,a=bil(150,sapka='',c='#3f6fa8'),b=bil(330,sapka='',c='#a34a3a')),['Hayır, sınayacak veri aranıyor','Evet, demek ki ikisi de hiçbir şey bilmiyor','Evet, birine para verilmiş'],'Nanotyrannus kırk yıl böyle durdu. Tartışmayı bağıran değil, **kemik halkası** çözdü.',['','Neyi bilmediklerini biliyorlar.','Kanıtla gelen iddia tartışılır.'])),tag='Öğren')

# ───────── 23
sinav=D('sinav','Gece yarısı',11,
 dict(t='dinsaat',h='Son kez saat',tur=[
  dict(ad='Büyük Ölüm',my=252,tol=30,b='Sibirya lavları, denizin **yüzde 80–95’i**. 252 milyon yıl önce.',ex='22.40. Dinozorlardan altı dakika önce.'),
  dict(ad='göktaşı',my=66,tol=18,b='Bir bahar günü: **66 milyon** yıl önce.',ex='23.39. Memelilerin yirmi bir dakikası var.')]),
 dict(t='dinagac',h='Ağaca yerleştir',tur=[
  dict(ad='Semender',oz=[0],b='**Semender**: dört ayaklı, yumurtası jöle gibi, suya bırakır.',ex='Kurbağanın yanı. Kabuklu yumurta, sudan kurtuluşun biletiydi; onda yok.'),
  dict(ad='Allosaurus',oz=[0,1,2,3],b='**Allosaurus**: üç parmaklı, içi boş kemikli etçil; kanadı, uçuş tüyü yok.',ex='T. rex’in dalı. Bu grubun adı **teropod**: “yaban ayağı”. Kuşlar da bu grubun içinde.'),
  dict(ad='Penguen',oz=[0,1,2,3,4,5],b='**Penguen**.',ex='En uç dal. Uçmuyor, ama tüyü, gagası, boş kemikli **ataları** onu serçenin yanına koyuyor.')]),
 dict(t='order',q='Eskiden yeniye sırala.',items=['İlk mikrop izi','Oksijenin birikmesi','Kambriyen patlaması','Tiktaalik','Dimetrodon','T. rex'],ex='3,48 milyar; 2,4 milyar; 539, 375, 285 ve 67 milyon. Dimetrodon ile T. rex arasında **218 milyon** yıl var.'),
 dict(t='diniz',h='Son iz',tur=[dict(ayak=75,adim=4.2,tip='teropod',b='75 santimlik, üç parmaklı izler. T. rex boyunda bir hayvan. Ne hızla gidiyordu?',ex='Dokuz kilometre dolayında. Peşinde değil, yolundaydı. Yine de **kenara çekil**.')]),
 tani('Büyük resim',
  q3('Yaşamın tarihini en iyi hangi **şekil** anlatır?',dict(**KGT,a=yazi(100,160,'🪜',60),b=yazi(240,160,'🌳',60),c=yazi(380,160,'⭕',60)),['Dallanan, çoğu dalı kurumuş ağaç','Yukarı çıkan merdiven','Kendini yineleyen çember'],'Merdivenin tepesi yok. Her yaşayan tür bir dalın **ucu**: bakteri de sen de aynı süredir yoldasınız.',['','“En gelişmiş” diye bir basamak yok.','Yok olan tür geri gelmedi.']),
  q3('Pencerende bir **serçe**. Kurstan sonra ona bakınca ne görüyorsun?',dict(**KGT,a=yazi(240,185,'🐦',100)),['66 milyon yılı atlatmış bir dinozor','Küçük, önemsiz bir hayvan','Gelecekte T. rex olacak bir kuş'],'Dik kalça, boş kemik, üç parmaklı ayak, lades kemiği. Göktaşından, karanlıktan, buzdan geçti; şimdi **ekmek kırıntısı** arıyor.',['','Onun atası felaketten sağ çıktı.','Evrim geri sarmaz.'])),tag='Yap')

ID='yasamin-tarihi'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Dinozorlar ve yaşamın tarihi',sub='',cat='doga',icon='🦖',theme='turuncu',hero='dinozor',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Zamanı okumak','4,5 milyar yılı bir güne sığdır, kayayı oku, kemiği çıkar.',[saat,kaya,fosil]),
 ('Bölüm 2: Dinozorlardan önce','Mikroptan yumurtaya, evrimin nasıl işlediğine.',[mikrop,evrim,kambriyen,kara,komur,buyuk]),
 ('Bölüm 3: Dinozorlar','Kim dinozor, nasıl yürüdü, ne renkti, nasıl ses çıkardı?',[ilkdino,kemik,dev,avci,tuy,iz,aile,deniz]),
 ('Bölüm 4: Son ve sonrası','Göktaşı, memeliler, insan ve bugün.',[son,memeli,insan,bugun,film,sinav])],
 sub='Dünyanın geçmişini bir güne sığdır, kristalin yaşını oku, kuş olup güve avla, kemiği kırmadan çıkar, izden hız hesapla, ibikten ses çal, göktaşından sonraki 620 günü yaşa.',
 review=[dict(k='Bir gün ölçeği',v='1 saat = 190 milyon yıl. Hayvanlar 21.09, dinozorlar 22.46–23.39.'),dict(k='Katman kuralı',v='Bozulmamış yığında alttaki daha yaşlı.'),dict(k='Yarı ömür',v='Kalanın yarısının dönüştüğü süre; iki yarı ömürde dörtte bir kalır.'),dict(k='Doğal seçilim',v='Farklı doğanlardan o yere uyanlar daha çok yavru bırakır.'),dict(k='Tiktaalik',v='375 milyon yıllık, boynu ve bileği olan balık.'),dict(k='Büyük Ölüm',v='252 milyon yıl önce, Sibirya lavları; deniz türlerinin yüzde 80–95’i.'),dict(k='Dinozor nedir?',v='Kalçasında delik olan, dik bacaklı sürüngen. Kuşlar da içinde.'),dict(k='Dimetrodon',v='Dinozor değil; memeli tarafından, daha eski.'),dict(k='Sauropod',v='Uzun boyunlu dev otçul: boş kemik, tek yönlü nefes.'),dict(k='Teropod',v='Üç parmaklı, içi boş kemikli grup: T. rex, Velociraptor, kuşlar.'),dict(k='Melanozom',v='Tüyde renk kesecikleri; biçimi rengi söyler.'),dict(k='İzden hız',v='Kalça ≈ ayak × 4; adım kalçanın 3 katını geçerse koşuyor.'),dict(k='Yakınsama',v='Ayrı soyların aynı biçime varması: köpek balığı, ihtiyozor, yunus.'),dict(k='İridyum çizgisi',v='66 milyon yıl önceki göktaşının dünya çapındaki izi.')])
