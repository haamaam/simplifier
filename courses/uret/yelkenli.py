from kur import *
ID='yelkenli'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t'] in('yksail','ykpic')},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
SR='#ffd95a';W='#ffffff'
def eski(k,**q): return dict(E[k],**q)
DN=ob('deniz',240,145,z=-9)
def tk(x,y,yon,**k): return ob('tekne',x,y,yon=yon,**k)
def Y(x,y,t,z=17,c=W,**k): return yazi(x,y,t,z,c,**k)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
SM=dict(k='daire',w=9,c='#ff8a1a')

gun1=D('dumen','İlk gün: dümen',9,
 A('Teknenin dili',
  T('Teknede her şeyin bir adı var, çünkü rüzgârda bağırırken **tek kelime** yetmeli. Beş parça öğren, gerisi gelir.',b=ob('yandan',240,170)),
  T('**Direk** ayakta durur. **Bumba** yelkenin altındaki yatay çubuk; sağa sola savrulur. Adını **başına** çarpınca unutmazsın: eğil.',b=dict(par='bumba')),
  T('**İskota**, bumbayı çekip bırakan ip. Gaz pedalın bu: **çek**, yelken içeri gelir; bırak, yani **laçka et**, dışarı açılır.',b=dict(par='iskota')),
  T('Suyun altında **salma** var: yassı bir levha. Rüzgâr yandan iterken teknenin yana kaymasını o önler; kuvveti **ileriye** çevirir.',b=dict(par='salma')),
  T('**Yeke**, dümenin kolu. Ön tarafa **pruva**, arkaya **kıç** denir. Öne bakarken sağ **sancak**, sol **iskele**.',b=dict(par='yeke'))),
 A('Yeke ters çalışır',
  T('Yekeyi **sola** itersen dümenin ucu sağa gider, su kıçı sola iter ve pruva **sağa** döner. Beş dakikada elin öğrenir.',d=DN,t=tk(240,170,0,dum=-32,s=1.5,motor=1),o=ok(300,70,365,95,'pruva sağa',c=SR,tx=45,ty=-6)),
  T('Bir kural yeter: **gitmek istemediğin** yana it. Küçük hareket yap, bekle, düzelt.',o=None,t=dict(dum=32),o2=ok(180,70,115,95,'pruva sola',c=SR,tx=30,ty=-22))),
 eski('dumen3',q='İki şamandıra',b='Yelken kendi ayarlanıyor; sen yalnız **yekeyi** tut. Şamandıraları sırayla dolaş.'),
 eski('dumen4',q='Slalom',b='Üç şamandıra, sağ sol. Dönüşe **erken** başla: tekne arabaya benzemez, kayarak döner.'),tag='Yap')

yel=D('iskota','Yelkeni doldurmak',10,
 A('Yelken torba değil, kanat',
  T('Rüzgâr **arkadan** esiyorsa yelken bir paraşüttür: iter. Kolay ama yavaş.',d=DN,t=tk(240,150,180,s=1.4,hiz=1)),
  T('Rüzgâr **yandan** esince yelken uçak kanadına döner: hava kıvrılarak geçer, tekneyi **çeker**. En hızlı gidiş budur.',t=dict(yon=90)),
  T('Bumba hep rüzgârın **gittiği** yana açılır: **rüzgâr altı**. Rüzgârın geldiği yana da **rüzgâr üstü** denir.',y=Y(240,60,'rüzgâr üstü',17,SR),z=Y(240,265,'rüzgâr altı',17,SR))),
 A('Doğru ayar',
  T('Çok **laçka**: yelken bayrak gibi **titrer**, güç yok. Çok **çekili**: hava yelkene yapışamaz, tekne yatar ama gitmez.',d=DN,a=tk(130,150,90,ayar=1,s=1.1,t='titriyor'),b=tk(350,150,90,ayar=-1,s=1.1,t='boğuluyor')),
  T('Ustaların tek cümlesi: **titreyene kadar bırak, durana kadar çek**. Tam titremenin bittiği yer en iyi ayardır.',yeni=1,d=DN,a=tk(240,150,90,s=1.4,hiz=1)),
  T('Yelkende küçük **ipler** de var. İkisi de düz uçuyorsa hava iki yüzden düzgün geçiyor. Rüzgâr üstündeki sallanıyorsa **çek**, rüzgâr altındaki sallanıyorsa **bırak**.',a=dict(ip=1,s=2.1))),
 eski('iskota2',q='Rüzgâr tam yandan',b='Yelken sonuna kadar açık ve titriyor. İskotayı çekerek **en hızlı** ayarı bul, üç saniye tut.'),
 eski('iskota3',q='Rüzgâr önden, çaprazlama',b='Aynı iş, ama rüzgâr 50 dereceden geliyor. Yelken bu kez daha içeride durmalı.'),
 A('Arkadan rüzgârda kural değişir',
  T('Rüzgâr arkadan gelirken yelken **titremez**, o yüzden az önceki kural çalışmaz. Bumbayı rüzgâra neredeyse **dik** olana kadar aç.',d=DN,a=tk(240,140,-150,s=1.5,hiz=1))),
 eski('iskota4',q='Rüzgâr arkadan, çaprazlama',b='Yelken fazla çekili, tekne sürünüyor. Aç ve hızlandığını gör.'),
 S('Rüzgâr yandan, tam ayarda gidiyordun. Dümeni çevirip rüzgâra biraz daha yaklaştın; yelkenin ön kenarı titremeye başladı. İlk hareketin?',['İskotayı çekerim','İskotayı bırakırım','Yekeyi hiç oynatmam, geçer','Öne doğru yürürüm'],'Rüzgâr artık daha önden geliyor; yelken de **onunla birlikte** içeri gelmeli. Rüzgâra yaklaş: çek. Uzaklaş: bırak.'),tag='Yap')

aci=D('acilar','Rüzgâra göre yol',9,
 A('Rüzgârın saati',
  T('Rüzgâr yukarıdan esiyor. Dümdüz ona doğru gidemezsin: yaklaşık **45 derecelik** dilim **kör noktadır**. Yelken titrer, tekne durur.',d=DN,a=tk(240,160,0,s=1.2,t='kör nokta')),
  T('Kör noktanın hemen kenarı **orsa**: rüzgâra en dar gidiş. Yelken içeride, tekne yatık, su sıçrar.',a=dict(yon=47,hiz=1,t='orsa')),
  T('Biraz daha açılırsan **dar apaz**: orsa ile yandan rüzgârın arası. Yelkeni bir parça bırakırsın, tekne hemen hızlanır.',a=dict(yon=67,t='dar apaz')),
  T('Rüzgâr tam yandan: **apaz**. En rahat, en hızlı yol. Yelken yarı açık.',a=dict(yon=90,t='apaz')),
  T('Çaprazlama arkadan: **geniş apaz**. Yelken epey açık.',a=dict(yon=138,t='geniş apaz')),
  T('Tam arkadan: **pupa**. Yelken sonuna kadar açık. Beş rota bu kadar: orsa, dar apaz, apaz, geniş apaz, pupa.',a=dict(yon=180,t='pupa'))),
 eski('acilar5',q='İki açı, iki ayar',b='İlk şamandıra apazda, ikincisi daha **rüzgâr altında**. Dönünce iskotayı da değiştirmeyi unutma.'),
 A('Yüzüne vuran rüzgâr',
  T('Rüzgârsız günde bisiklete binince yüzüne rüzgâr vurur. Tekne de öyle: hissettiğin, gerçek rüzgârla **kendi hızının** toplamıdır. Adı **görünür rüzgâr**.',d=ob('deniz',240,145,z=-9,ruz=0),a=tk(240,160,90,s=1.2,hiz=1),o1=ok(120,40,120,110,'gerçek',c=W,tx=-34),o2=ok(400,160,320,160,'kendi hızın',c='#a8dcff',ty=-6)),
  T('İkisi birleşince rüzgâr **öne kayar**. Yani tekne hızlandıkça yelkeni biraz daha **çekmen** gerekir.',o3=ok(330,60,262,118,'hissettiğin',c=SR,tx=88,ty=-14)),
  T('Arkadan rüzgârda tersi olur: rüzgârla birlikte gittiğin için hava **sakin** gelir. Sonra dönersin ve birden fırtına varmış gibi olur.',yeni=1,d=DN,a=tk(240,150,180,s=1.4,hiz=1,t='15 esiyor, 10 hissediyorsun'))),
 eski('gorunur5',q='Kalkış',b='Tekne duruyor, yelken duran tekne için doğru ayarda. Hızlandıkça ne olduğuna bak ve **yetiş**.'),
 dict(t='anlat',h='Büyük teknede dört kelime daha',bicim='kartlar',b='Küçük teknede bir yelken yeter. Daha büyüğüne binince şunları duyarsın.',beats=[
  dict(t='Ön yelken',i='flok, cenova',b='Direğin **önündeki** ikinci yelken. Küçüğüne **flok**, büyüğüne **cenova** denir. Arkadaki büyük yelkenin adı **ana yelken**.',yeni=1,a=dict(b=ob('yandan',240,170,flok=1,par='flok'))),
  dict(t='Mandar',i='yelkeni kaldırır',b='Yelkeni direğe **yukarı çeken** halat. İskota yelkeni içeri dışarı, mandar yukarı aşağı oynatır.',yeni=1,a=dict(b=ob('yandan',240,170,par='mandar'))),
  dict(t='Camadan',i='yelkeni küçültür',b='Rüzgâr sertleşince yelkenin alt kısmını indirip bağlarsın; alan küçülür, tekne daha az yatar. Denizcilerin kuralı: **aklına geldiyse vakti gelmiştir**.',yeni=1,a=dict(b=ob('yandan',240,170,cam=1,par='yelken'))),
  dict(t='Koç boynuzu',i='halatı tutar',b='Halatın bağlandığı iki boynuzlu demir. Çevresinden bir tur, sonra çapraz bir **sekiz**, sonda ters bir ilmek. Tekne iskeleye böyle bağlanır.',g='yel-koc')]),
 S('Rüzgâr arkandan esiyor, tişörtle güneşleniyorsun, her şey sakin. Dönüp rüzgâra karşı eve gideceksin. Dönmeden önce ne yaparsın?',['Montu giyer, camadan vurmayı düşünürüm','Hiçbir şey: hava zaten sakin','Yelkeni sonuna kadar açık bırakırım','Rüzgâr dinene kadar bekleyip dönerim'],'15 knot rüzgârda 5 knotla kaçarken **10** hissedersin; dönüp üstüne gidince **20**. Rüzgâr değişmedi, sen değiştin. Dönüş yolu her zaman daha serttir.'),tag='Yap')

tra=D('tramola','Rüzgâra karşı eve dönmek',10,
 A('Zikzak',
  T('Hedef tam rüzgâr üstünde. Dümdüz gidemezsin ama **45 dereceyle** bir yana, sonra öbür yana gidebilirsin. Merdiven çıkar gibi.',d=DN,h=dict(SM,x=240,y=30),a1=ob('cizgi',240,270,x2=330,y2=180,c=SR,w=3,dash=1),a2=ob('cizgi',330,180,x2=210,y2=60,c=SR,w=3,dash=1),a3=ob('cizgi',210,60,x2=240,y2=30,c=SR,w=3,dash=1),t=tk(285,225,45,s=0.7,hiz=1)),
  T('Köşede pruvayı **rüzgârın içinden** geçirip öbür yana dönersin. Buna **tramola** denir. Bumba da öbür tarafa geçer: **eğil**.',t=dict(x=270,y=120,yon=-45))),
 A('Takılmadan dönmek',
  T('Dönüşün ortasında yelken boşalır, seni yalnız **hızın** taşır. O yüzden önce hızlan, sonra kararlı dön. Yarıda bırakma.',d=DN,a=tk(110,200,50,s=0.9,hiz=1,t='1 hızlan'),b=tk(240,90,2,s=0.9,t='2 geç'),c=tk(370,200,-50,s=0.9,hiz=1,t='3 topla')),
  T('Kör noktada kaldın mı panik yok: tekne geri geri gider. Yekeyi bir yana tut, pruva açılınca yelkeni doldur.',yeni=1,d=DN,a=tk(240,150,0,s=1.3,dum=30))),
 eski('tramola4',q='Rüzgâr üstündeki şamandıra',b='Şamandıra tam yukarıda. Dümdüz gitmeyi denersen durursun. Zikzakla ulaş.'),
 A('Rüzgâr da kıpırdar',
  T('Rüzgâr hiç tam aynı yerden esmez, 5–10 derece oynar. Bazen seni hedefe **yaklaştırır**, bazen **uzaklaştırır**.',d=DN,h=dict(SM,x=360,y=40),a=tk(200,190,38,s=1,hiz=1,t='şans: hedefe dönük')),
  T('Seni uzağa iterse **hemen tramola at**: öbür yanda aynı değişim sana yarar. Yarışları kazandıran sır, budur.',h=dict(x=240),a=dict(yon=62,t='itiliyorsun: dön'))),
 S('Orsa gidiyorsun, yelken tam ayarda. Rüzgâr on derece öne döndü, yelken titredi; titremesin diye dümeni kırınca pruvan hedeften iyice uzaklaştı. En iyi karar?',['Tramola atarım: öbür yan şimdi daha kısa','Aynen giderim, rüzgâr geri döner','Yelkeni iyice çekip aynı yöne zorlarım','Yelkeni bırakıp beklerim'],'Rüzgâr bir tarafı **cezalandırınca** öteki tarafı ödüllendirir. Zorlarsan yavaşlarsın, kör noktaya girersin.'),
 eski('tramola5',q='İki şamandıra, rüzgâra karşı',b='Kaç tramola atacağına sen karar ver. Az tramola hız kazandırır, geç kalan tramola yol kaybettirir.'),tag='Yap')

kav=D('kavanca','Rüzgâr arkadayken dönmek',8,
 A('Kavança',
  T('Rüzgâr arkadayken dönersen rüzgârın içinden bu kez **kıç** geçer. Adı **kavança**. Aynı dönüş değil: yelken hiç boşalmaz.',d=DN,a=tk(240,130,150,s=1.4,hiz=1)),
  T('Rüzgâr yelkenin **arkasına** geçtiği an bumba, bir yandan öbürüne bütün gücüyle **savrulur**. Yelkencilikte baş yaralanmalarının çoğu buradan gelir.',a=dict(yon=-150),y=Y(240,265,'BAŞINI EĞ!',24,SR)),
  T('Güvenli yolu: “Kavança!” diye bağır, iskotayı **çek** (bumba ortaya gelsin), dön, sonra yavaşça **bırak**.',yeni=1,k1=kt(90,130,'1 çek',120,60,'#fff',z1=22),o1=ok(153,130,177,130),k2=kt(240,130,'2 dön',120,60,'#fff',z1=22),o2=ok(303,130,327,130),k3=kt(390,130,'3 bırak',120,60,'#fff',z1=22))),
 eski('kavanca2',q='Kontrollü kavança',b='Şamandıra arkada, öbür yanda. Bumba sonuna kadar açık. **Önce çek**, sonra dön.'),
 eski('kavanca3',q='İki kavança',b='Bir sağa, bir sola. Her birinde aynı sıra.'),
 S('Rüzgâr sertleşti, dalga var, arkadan geliyor. Rotanı sola almalısın ve bu bir kavança demek. Teknede iki acemi var. En akıllıcası?',['Rüzgâra doğru dönüp tramola ile dolanırım','Hızlıca kavança atarım, çabuk biter','Yelkeni açık bırakıp dümeni kırarım','Acemileri bumbayı tutmaya yollarım'],'Uzun yol, güvenli yol. Rüzgâr üstüne dönüp tramola atınca bumba yelken **boşken** geçer. Ustalar da sert havada bunu yapar.'),tag='Yap')

yol=D('yol','Ani rüzgâr ve kalabalık',10,
 A('Koyu su geliyor',
  T('Suda koyu, kırışık bir leke yaklaşıyor: orada rüzgâr **daha sert**. Birkaç saniyen var. Denizi okumak budur.',d=ob('deniz',240,145,z=-9,koyu=0.4),a=tk(240,215,50,s=1.1,hiz=1)),
  T('Rüzgâr **iki katına** çıkınca yelkendeki kuvvet **dört katına** çıkar. 10’dan 15 **knota** çıkınca kuvvet iki katını aşar (1 knot, saatte 1,85 km).',d=dict(koyu=1.6),y=Y(395,120,'2 kat rüzgâr\n4 kat kuvvet',18,SR)),
  T('Tekne yatmaya başlarsa: iskotayı **bırak**. Yelken titrer, güç boşalır, tekne doğrulur. Sonra yavaşça yeniden çek.',a=dict(ayar=1),y=dict(t='bırak!'))),
 eski('bora4',q='Koyu suyu bekle',b='Şamandıraya giderken üstüne ani rüzgârlar gelecek. Geleni **gör**, iskotayı hazır tut.'),
 A('Kim yol verir?',
  T('Önce kural: rüzgâr **sağından** geliyorsa **sancak kontrasın**, soldan geliyorsa **iskele kontra**. Bumban hep öbür yandadır.',d=DN,a=tk(130,150,-50,s=1.1,t='sancak kontra'),b=tk(350,150,50,s=1.1,t='iskele kontra')),
  T('Yollar kesişirse **iskele kontra, sancak kontraya** yol verir. Karşıdakinin bumbasına bak: kime ait olduğunu o söyler.',a=dict(x=350,y=190,t='yol hakkı'),b=dict(x=130,y=190,t='yol verir')),
  T('İkisi de **aynı** kontradaysa **rüzgâr üstündeki** yol verir: rüzgârı o keser, manevra yeri de onda.',yeni=1,d=DN,a=tk(250,70,95,s=0.95,t='üstte: yol verir'),b=tk(290,185,85,s=0.95,t='altta: yol hakkı'))),
 eski('yol3'),eski('yol4'),
 eski('yol7'),
 S('Yol hakkı sende. Karşıdaki tekne yaklaşıyor, hiç yön değiştirmiyor; dümencisi telefonuna bakıyor. Ne yaparsın?',['Seslenir, erkenden belirgin biçimde kaçarım','Yoluma devam ederim: kural benden yana','Son anda dönmek için beklerim','Biraz hızlanıp önünden geçerim'],'Yol hakkı, **çarpma hakkı değildir**. Kurallar da son sözü buna bırakır: çatışmayı önlemek herkesin görevi. Kocaman gemiler ise dar geçitte sana hiç yol veremez.'),tag='Yap')

den=D('kazazede','Gerçek denizde bir gün',10,
 A('Denize adam düştü',
  T('**Bağır**, yüzen bir şey at, bir kişi **gözünü ondan ayırmasın** ve koluyla göstersin. Dalgada bir baş on saniyede kaybolur.',d=DN,a=tk(330,130,90,s=1.1,hiz=1),h=ob('halka',130,170,w=14,h=7,c='#ff4a3a'),k=ob('daire',130,170,w=6,c='#f3c9a0')),
  T('Dönüşte ona **rüzgâr altından** yaklaş ve son metrelerde iskotayı **bırak**. Yelken boşalır, tekne yanında durur.',a=dict(x=235,y=190,yon=-48,hiz=0,ayar=1),h=dict(x=185,y=125),k=dict(x=185,y=125)),
  T('Rüzgâr üstünden gelirsen tekne üstüne **sürüklenir** ve yelken boşalmaz. Hızla geçip gidersin.',a=dict(x=185,y=62,yon=170,ayar=0,hiz=0),y=Y(330,80,'✗ üstüne sürüklenir',17,'#ffb0a0'))),
 eski('kazazede2',q='Dön ve al',b='Kazazede arkanda. Dolan, **rüzgâr altından** yaklaş, yanında **dur**.'),
 A('Bizim denizin huyu',
  T('Türkçede sekiz yönden esen rüzgârın ayrı adı var. Üçünü her gün duyarsın: **poyraz**, **lodos**, **karayel**. Hepsinin yeri şu.',d=ob('fon',240,145,z=-9,c='#eaf3f8'),h=ob('halka',240,145,w=52,h=3,c='#8fa9b8'),**{f'r{i}':yazi(240+q[0],150+q[1],q[2],15,'#1f4a63') for i,q in enumerate([(0,-88,'YILDIZ (kuzey)'),(120,-56,'POYRAZ'),(150,0,'GÜNDOĞUSU (doğu)'),(125,58,'KEŞİŞLEME'),(0,98,'KIBLE (güney)'),(-120,58,'LODOS'),(-150,0,'GÜNBATISI (batı)'),(-120,-56,'KARAYEL')])}),
  T('**Poyraz** kuzeydoğudan eser: serin, düzgün, yazın Marmara’nın her günkü rüzgârı. **Lodos** güneybatıdan: ılık, dengesiz, **sert dalgalı**.',yeni=1,d=ob('fon',240,145,z=-9,c='#eaf3f8'),h=ob('daire',240,145,w=16,c='#2f6f98'),s0=yazi(240,185,'sen',15,'#1f4a63'),o1=ok(300,105,262,130),o2=ok(180,185,218,160),k1=kt(375,75,'poyraz\nkuzeydoğu',180,80,'#cfe6f5',z1=20),k2=kt(105,215,'lodos\ngüneybatı',180,80,'#f5d2b0',z1=20)),
  T('Ege’de yazın **meltem**: öğlene doğru başlar, ikindide coşar, akşam diner. Acemi için en iyi saat **sabahtır**.',yeni=1,a=ob('cubuk',100,220,h=30,w=70,c='#7db4d6',t='sabah'),b=ob('cubuk',240,220,h=100,w=70,c='#5a94c0',t='öğle'),c=ob('cubuk',380,220,h=165,w=70,c='#2f6a9a',t='ikindi'))),
 karar('Çıkalım mı?',
  dict(z='Sabah 10',b='Kiralık küçük tekne, sen ve bir arkadaşın. Hava pırıl pırıl, deniz çarşaf. Tahminde “öğleden sonra güneybatıdan 25 knot” yazıyor.',a=dict(d=DN,a=tk(240,150,90,s=1.3)),
   o=[['Çıkarız, 12’de dönmek üzere','11.40’ta kıyıdaydınız. 13.00’te deniz köpürüyordu.'],['Çıkarız, hava bozarsa döneriz','Bozduğunda kıyıdan bir saat uzaktaydınız ve rüzgâr tam karşıdan esiyordu.'],['Bugün kalır, başka gün geliriz','Bir gün kaybettiniz. Hiç kimse pişman olmadı.']]),
  dict(z='Can yeleği',b='Arkadaşın “iyi yüzerim, terletir” diyor.',a=dict(a=dict(yon=60)),
   o=[['O takmasa da olur, ben takarım','Bumba başına çarptı, sersemledi. İyi yüzücü ama baygın yüzülmez.','son','Yüzmek yetmez'],['Yelek takılmadan iskeleden ayrılmam','Söylendi, taktı. Öğlen unutmuştu bile.','son','Kaptan sensin']]),
  ex='Denizde en büyük beceri manevra değil, **karada verilen karar**. Eğitimi bir kulüpte al: Optimist ya da ILCA ile başlatırlar.'),
 eski('parkur1',q='Son sınav: tam parkur',b='Önce rüzgâra karşı zikzak, sonra apaz, sonra kavança. Arada ani rüzgâr da var. Bütün bir hafta, tek parkurda.'),tag='Yap')

yaz(ID,[('Bölüm 1: Dümen ve yelken','Yeke, iskota, rüzgârın açısı',[gun1,yel,aci]),('Bölüm 2: Dönüşler','Rüzgâra karşı ve rüzgârla',[tra,kav]),('Bölüm 3: Gerçek deniz','Ani rüzgâr, yol hakkı, kurtarma',[yol,den])],
 sub='Yekeyi parmağında hisset: yelkeni doldur, rüzgâra karşı zikzak çık, bumbayı savurmadan dön, koyu suyu gör. Son gün tam parkur ve denize düşen birini almak.',
 review=[dict(k='Yeke',v='Ters çalışır: sola itersen pruva sağa döner.'),dict(k='İskota ayarı',v='Titreyene kadar bırak, titreme durana kadar çek.'),dict(k='Arkadan rüzgâr',v='Yelken titremez; bumbayı rüzgâra neredeyse dik aç.'),dict(k='Kör nokta',v='Rüzgâra yaklaşık 45 dereceden dar gidilmez.'),dict(k='Görünür rüzgâr',v='Hızlandıkça öne kayar: yelkeni çek. Kaçarken az, dönerken çok hissedersin.'),dict(k='Tramola',v='Pruva rüzgârın içinden geçer. Hızlı gir, kararlı dön.'),dict(k='Kavança',v='Kıç rüzgârdan geçer. Çek, dön, bırak; başını eğ.'),dict(k='Ani rüzgâr',v='Koyu su. Tekne yatarsa iskotayı bırak.'),dict(k='Yol hakkı',v='İskele kontra sancak kontraya; aynı kontrada rüzgâr üstündeki yol verir.'),dict(k='Denize adam düştü',v='Rüzgâr altından yaklaş, iskotayı bırakıp yanında dur.'),dict(k='Bizim rüzgârlar',v='Poyraz kuzeydoğu, lodos güneybatı ve dalgalı, meltem ikindide coşar.')])
