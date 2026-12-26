from kur import *
_E=os.path.dirname(os.path.abspath(__file__))+'/sabun.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku('sabun')).items() for i,s in enumerate(ss) if s['t'] in('soap','lye','temp','trace','soapq')},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
KR='#b5483a';YS='#2f7d43';TR='#b85a00';GR='#6b645c';MV='#2f76a8'
def eski(k,**q): return dict(E[k],**q)
def bak(look,q,o,ex,a=0): return dict(t='soapq',q=q,look=look,o=o,a=a,sh=1,ex=ex)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)

nedir=D('nedir','Yağ nasıl sabun olur?',9,
 A('Kiri kim söküyor?',
  T('Elin yağlı, suya tutuyorsun: su kayıp gidiyor. Çünkü **su ile yağ karışmaz**. Araya bir aracı gerek.',k=ob('misel',240,145,n=0,w=52),s1=ob('ok',90,80,x2=170,y2=115,c=MV,t='su'),s2=ob('ok',90,210,x2=170,y2=175,c=MV)),
  T('Aracı **sabun**. Her parçasının iki ucu var: mavi baş **suyu** sever, sarı kuyruk **yağı** sever.',yeni=1,m=ob('sab',220,130,w=3.2),a=yazi(135,205,'suyu sever',18,MV),b=yazi(320,205,'yağı sever',18,TR)),
  T('Kuyruklar kire saplanır, başlar dışarıda kalır. Kirin etrafı mavi başlarla kaplanır; artık su onu **alıp götürebilir**.',yeni=1,k=ob('misel',240,148,n=16,w=38,kapla=1,f=dict(kapla=0))),
  T('İyi sabun kiri söker ama cildin kendi yağını **bırakır**. Bu kursta öyle bir sabunun tarifini kendin çıkaracaksın.',y=yazi(240,28,'kir gitsin, cilt kalsın',19,YS))),
 A('Yağ + kostik',
  T('Sabun, yağdan yapılır. Zeytinyağına **kostik** (sodyum hidroksit) karıştırınca yağ parçalanır, iki yeni şey doğar: **sabun ve gliserin**.',a=ob('beher',90,230,dol=0.7,c='#d9cf6a',t='yağ'),p=yazi(165,180,'+',34),b=ob('beher',235,230,dol=0.4,c='#cfe6f2',t='kostikli su'),o=ok(300,180,350,180),c=ob('kalipsabun',410,232,s=0.75,c='#e9dba0',t='sabun + gliserin',z1=17)),
  G('Kostik böyle beyaz taneler halinde satılır. Tek başına **çok yakıcıdır**: deriyi ve gözü yakar. Ama yağla buluşunca değişir.','sab-kostik'),
  T('Doğru tartılırsa kostiğin **tamamı** yağla birleşir. Bitmiş sabunda kostik kalmaz. Etikette “kostiksiz” yazan katı sabun da vaktiyle kostikle yapılmıştır.',yeni=1,a=ob('kalipsabun',240,220,s=1.5,c='#e9dba0'),y=yazi(240,50,'kostik: 0',24,YS)),
  T('Kostiğin iki türü var: **sodyumlu** ve **potasyumlu**. Yağ aynı kalsa da hangisini koyduğun, elindekinin kalıp mı krem mi olacağını belirler. Bu kursta katı kalıbın türünü, sodyumluyu kullanacağız.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='sodyum hidroksit',c='#d9f0dd',z1=17),k2=ob('kutu',355,120,w=205,h=88,t='potasyum hidroksit',c='#f2d9a8',z1=17)),
  T('**Gliserin** nemi tutar, cildi yumuşatır. Fabrikalar çoğu zaman onu ayırıp satar; elde yapılan sabunda **içinde kalır**.',y=dict(t='gliserin içinde'))),
 dict(t='anlat',h='Evde sabunun üç yolu',bicim='kartlar',b='Üçünde de sonuç sabundur; süre ve zorluk değişir. Bu kurs birincisini öğretiyor.',beats=[
  dict(t='Soğuk işlem',i='bu kurs',b='Yağ ve kostikli su ılıkken karışır, kalıpta kendi kendine sabunlaşır. **4–6 hafta** bekler. Her şeyi sen seçersin, yüzü pürüzsüz çıkar.',yeni=1,a=dict(a=ob('kalipsabun',240,215,s=1.5,c='#e9dba0',t='4–6 hafta'))),
  dict(t='Sıcak işlem',i='tencerede pişer',b='Aynı karışım kısık ateşte birkaç saat **pişirilir**; sabunlaşma ocakta biter. Birkaç günde kullanılır ama hamuru koyudur, yüzü pürüzlü olur.',yeni=1,a=dict(a=ob('kalipsabun',240,215,s=1.5,c='#cdb882',t='birkaç gün'))),
  dict(t='Erit, dök',i='kostiksiz iş',b='Hazır sabun bazı alıp eritir, renk ve koku katıp kalıba dökersin. Kostiğe **dokunmazsın**; çocukla yapılacak yol budur. Ama yağları başkası seçmiştir.',yeni=1,a=dict(a=ob('kalipsabun',240,215,s=1.5,c='#dff0ee',t='1 saat')))]),
 S('Arkadaşın “kostik zehir, ben kostiksiz, doğal sabun yapacağım; zeytinyağını kaynatıp kalıba dökerim” diyor. Sonuç?',['Soğuyunca yine yağ olur, sabun olmaz','Yumuşak ama kullanılır bir sabun olur','Kaynatma kostiğin yerini tutar','Gliserinli, şeffaf bir sabun olur'],'Yağı sabuna çeviren kostiktir. Kaynatmak yalnız hızlandırır. Eskiden bu işi **odun külünden** süzülen küllü su yapardı.'),
 S('Sıvı arap sabunu da yağdan yapılır ama taş gibi sertleşmez, jöle gibi kalır. En olası neden?',['Başka bir kostikle yapılır: potasyumlu','İçine hiç kostik konmaz','Zeytinyağı yerine su kullanılır','Yeterince beklenmemiştir'],'Sodyumlu kostik **katı**, potasyumlu kostik (KOH) **yumuşak** sabun verir. İkisinin miktarı da farklıdır; tarifte birini ötekinin yerine koyamazsın.'))

guv=D('guvenlik','Kostik günü',9,
 A('Üç kural',
  T('Kostik suya değince birkaç saniyede **80 dereceyi** geçer ve göz yakan bir buhar çıkarır. Bunu bilen için tehlike küçüktür.',a=ob('beher',240,225,dol=0.6,c='#cfe6f2',buhar=1,tane=1),y=yazi(400,120,'80 °C+',26,KR)),
  T('**Bir: hep kostiği suya dök.** Tersini yaparsan, az su bir anda kaynar ve **yüzüne sıçrar**.',yeni=1,a=ob('beher',130,215,dol=0.6,c='#cfe6f2',tane=1,t='kostik → su'),t=ob('tik',130,55,w=16),b=ob('beher',350,215,dol=0.15,c='#ffffff',buhar=1,t='su → kostik'),x=ob('carpi',350,60,w=16)),
  T('**İki: alüminyum kullanma.** Kostik onu yer, **yanıcı hidrojen** gazı çıkar. Paslanmaz çelik ya da kalın PP plastik (altında 5 yazar) kullan.',yeni=1,k1=kt(130,130,'alüminyum\ntencere',c='#ffd9cf'),x=ob('carpi',130,210,w=16),k2=kt(350,130,'çelik ya da\nPP plastik (5)',c='#d9f0dd'),t=ob('tik',350,210,w=16)),
  T('**Üç: sıçrarsa bol akan su.** En az 15–20 dakika. **Sirke dökme**: asit ile kostik birleşince ısı çıkar, yanık derinleşir.',yeni=1,k1=kt(130,130,'akan su\n15–20 dk',c='#cfe6f5'),t=ob('tik',130,210,w=16),k2=kt(350,130,'sirke, limon',c='#ffd9cf'),x=ob('carpi',350,210,w=16))),
 dokun('Tezgâhı hazırla',dict(z=dict(k='zemin',x=240,y=222,z=-5,c='#c9a77c'),g=ob('gozluk',70,60),e=ob('eldiven',180,64),p=ob('pencere',420,75),s=ob('beher',90,222,dol=0,s=0.85,t='su kabı'),ko=ob('kutu',235,196,w=74,h=52,t='KOSTİK',c='#fff4cf',z1=15),al=ob('kutu',375,198,w=104,h=48,t='alüminyum',c='#c9cfd4',z1=15)),
  dict(gozluk=[70,60,'Gözlük',36],eldiven=[180,64,'Eldiven',36],pencere=[420,75,'Pencere',44],su=[90,175,'Plastik su kabı',42],kostik=[235,196,'Kostik kutusu',38],alum=[375,198,'Alüminyum tencere',42]),
  dict(b='Kostik kutusunu daha açmadın. Bir tane sıçrasa **kör edebilecek** yer neresi, onu ne korur?',hedef='gozluk',ok='Normal gözlük yetmez: yanları kapalı **koruyucu gözlük**.',son=dict(g=dict(x=240,y=30,s=0.8)),yan=dict(kostik='Daha korunmadın.',eldiven='O da gerek ama önce geri dönüşü olmayan yer: göz.')),
  dict(b='Sıra ellerinde. Kollar da örtülü olacak.',hedef='eldiven',ok='Uzun lastik eldiven, uzun kollu eski bir giysi, kapalı ayakkabı.',son=dict(e=None),yan=dict(kostik='Çıplak elle değil.')),
  dict(b='Birazdan kostikli sudan **buhar** çıkacak. Mutfak kapalı.',hedef='pencere',ok='Buharın üstüne eğilme, açık pencereye yakın çalış. Çocuk ve kedi odada olmasın.',son=dict(p=dict(acik=1)),yan=dict(kostik='Buhar nereye gidecek?')),
  dict(b='İki kap var. Suyu hangisine koyarsın?',hedef='su',ok='**Soğuk** su. Ilık suyla başlarsan karışım kaynamaya yaklaşır.',son=dict(s=dict(dol=0.55)),yan=dict(alum='Kostik alüminyumu yer, yanıcı gaz çıkar.',kostik='Önce su hazır olsun; kostik ona dökülecek.')),
  dict(b='Su hazır, tartıldı.',hedef='kostik',ok='Azar azar, karıştırarak **suya** döktün. Su bulandı, ısındı, birkaç dakikada berraklaştı.',son=dict(s=dict(buhar=1,tane=1),ko=dict(x=150,y=60,r=-60)),yan=dict(alum='O kabı bugün dolaba kaldır.')),
  ex='Hazırlık beş dakika sürer; kostik kazalarının çoğu bu beş dakikayı atlayanlarda olur.'),
 karar('Bir damla sıçradı',
  dict(z='Bileğinde',b='Karıştırırken bileğine bir damla kostikli su geldi. Kaygan bir his var, birazdan yanmaya başladı.',a=dict(k=kisi(150,235,onluk=1,yuz='saskin'),s=ob('beher',330,235,dol=0.55,c='#cfe6f2',buhar=1)),
   o=[['Musluğun altına tutarım','Akan su kostiği götürdü.'],['Üstüne sirke dökerim','Bir an daha çok yandı: asitle birleşince ısı çıktı. Yine suya koştun.'],['Silip işe devam ederim','Kostik silinmez, derine işler. On dakika sonra kızarıklık su toplamıştı.']]),
  dict(z='Ne kadar?',b='Yanma üç dakikada geçti. Hâlâ suyun altındasın.',a=dict(k=dict(yuz='mutlu')),
   o=[['En az 15 dakika tutarım','Kaygan his tamamen gitti. İz kalmadı.','son','Doğru yaptın'],['Geçtiyse yeter','Acı sinir uçlarını yanıltır; kostik içeride çalışmayı sürdürdü. Akşam sağlık ocağındaydın.','son','Erken bırakıldı']]),
  ex='**Göze** gelirse suyu kesmeden **112**. Yutulursa kusturma; **114** Zehir Danışma ya da 112.'),tag='Yap')

yaglar=D('yaglar','Her yağın huyu',9,
 A('Yağların karakteri',
  T('Her yağdan sabun olur ama **aynı** sabun olmaz. Zeytinyağı: yumuşacık cilt, az ve kremsi köpük. İlk aylarda **yumuşak** bir kalıp.',a=ob('kalipsabun',240,215,s=1.4,c='#e7e0a8',yum=0.7,t='%100 zeytinyağı')),
  T('**Hindistan cevizi yağı:** taş gibi sert, bol köpüklü. Ama öyle iyi temizler ki cildin yağını da söker; fazlası **gerginlik** yapar.',a=dict(c='#fbf8ef',yum=0,t='%100 hindistan cevizi')),
  T('**Shea ve kakao yağı:** sertlik ve krem gibi köpük. **Hint yağı:** az miktarda bile köpüğü çoğaltır ve kalıcı yapar.',a=dict(c='#f0e4c8',yum=0.1,t='karışım')),
  T('**Badem yağı** cildi yumuşatır ama kalıbı yumuşak bırakır; az konur. **İç yağı** (sığırdan) sert ve kremsi bir kalıp verir, ucuzdur; köyde evde kaynatılan sabun çoğu zaman ondan yapılırdı.',a=dict(c='#efe6d6',yum=0.2,t='badem ya da iç yağı')),
  T('Ayçiçeği gibi hafif yağlar yumuşak kalır ve çabuk **acır**: sabunda turuncu lekeler, bayat yağ kokusu. O yüzden en çok **%15–20**.',a=dict(c='#f3ecc0',yum=0.8,t='%100 ayçiçeği'))),
 A('Tezgâhı okumak',
  T('Birazdan yağların oranını değiştireceksin. Her kaydırıcı **beş çubuğu birden** oynatır, çünkü her yağın beş huyu vardır.',a=kt(120,140,'bir yağı\nartır',150,70),o=ok(200,140,250,140),b=ob('cubuk',290,200,w=26,h=90,c='#7ab08a',t=''),c=ob('cubuk',325,200,w=26,h=60,c='#7ab08a'),d=ob('cubuk',360,200,w=26,h=110,c='#d98a5a'),e=ob('cubuk',395,200,w=26,h=40,c='#7ab08a'),g=ob('cubuk',430,200,w=26,h=75,c='#7ab08a')),
  T('**Yeşil bant** iyi sabun aralığıdır. Yağların toplamı hep **%100** olmalı. Birini artırdıysan ötekini azalt.',y=yazi(300,40,'hepsi yeşil banda',19,YS))),
 eski('dengele0',h='Zeytinyağı sabununu düzelt',b='Zeytinyağı sabununu seviyorsun ama ilk haftalarda yumuşak ve köpüksüz. Zeytin **en az %50** kalsın, beş özellik de yeşil banda girsin.'),
 bak(dict(col='#fbf8ef'),'Arkadaşın %60 hindistan cevizi yağıyla sabun yapmış. Bol köpürüyor ama kullananların elleri geriliyor. Neyi değiştirsin?',['Hindistan cevizini %20–25’e indirsin','Daha çok kostik koysun','Biraz ayçiçeği yerine su eklesin','Sabunu daha sıcak dökmeyi denesin'],'Temizleme gücü bant dışında: cildin yağını da söküyor. Yerine zeytin ya da shea koyarsa köpük kalır, gerginlik gider.'),
 eski('dengele3',kicker='',h='Palmsız, bitkisel',b='Müşterin **palm yağı** istemiyor (ormanlar kesiliyor), hayvansal yağ da yok. Ayçiçeği **en fazla %20**. Beş özellik yeşilde olsun.'),tag='Yap')

kagit=D('kagit','Tarif kâğıdı: kostik ve su',10,
 A('Her yağın sayısı',
  T('Fazla kostik **cildi yakar**, az kostik sabunu yağlı bırakır. Bu yüzden göz kararı olmaz: **hesap** gerekir. Neyse ki tek çarpma.',a=ob('terazi',240,235,sol='yağ',sag='kostik',s=1.3)),
  T('Her yağın bir **SAP sayısı** var: 1 gramını sabuna çeviren kostik. Zeytinyağı **0,135**, hindistan cevizi **0,183**.',yeni=1,a=kt(130,130,'zeytinyağı\n0,135',170,80,'#eef0c4',z1=20),b=kt(345,130,'hindistan cevizi\n0,183',190,80,'#fbf8ef',z1=20)),
  T('500 gram zeytinyağı: 500 × 0,135 = **67,5 gram** kostik. Birkaç yağ varsa her birini ayrı çarp, topla.',yeni=1,y=yazi(240,150,'500 × 0,135 = 67,5 g',28,TR))),
 eski('sap2',h='İlk tartı',b='Her yağın gramını SAP sayısıyla çarp, topla ve o kadar kostik tart. (Telefonunun hesap makinesini kullan.)',ex='Her satırı çarp, topla: hepsi bu.'),
 A('Güvenlik payı: süper yağ',
  T('Terazi biraz şaşarsa ne olur? Usta bilerek kostiği **%5 az** koyar. Yağın yüzde beşi sabunlaşmadan kalır: buna **süper yağ** denir.',a=ob('cubuk',170,220,h=150,w=80,c='#e0b060',t='yağın tamamına',d='%100'),b=ob('cubuk',320,220,h=142,w=80,c='#7ab08a',t='senin kostiğin',d='%95')),
  T('İki işe yarar: tartı hatasını **yutar**, cilde yumuşaklık bırakır. %10’u geçme: sabun yağlı olur, çabuk acır.',y=yazi(240,30,'%3–7 arası güvenli',19,YS))),
 eski('sap4',h='Bir kiloluk tarif',b='Klasik dörtlü, **%5 süper yağ**. Önce çarpıp topla, sonra sonucu **0,95** ile çarp.',ex='143 g kostik, dört ayrı yağ: artık gerçek bir tarif okuyabiliyorsun.'),
 A('Su ne işe yarar?',
  T('Su sabunun malzemesi değil, kostiğin **aracıdır**: taneleri eritir ve yağa taşır, sonra haftalar içinde uçup gider. Kolay kural: su, kostiğin **iki katı**.',a=ob('beher',150,225,dol=0.3,c='#ffffff',t='kostik 143 g'),b=ob('beher',330,225,dol=0.6,c='#cfe6f2',t='su 286 g')),
  T('**Az su**: çabuk koyulaşır, erken kurur; acemiye zaman kalmaz. **Çok su**: yavaş koyulaşır, geç kurur, üstünde beyaz tozlar olabilir.',yeni=1,k1=kt(130,140,'az su\nhızlı',160,80,'#ffe2c4',z1=21),k2=kt(350,140,'çok su\nyavaş',160,80,'#cfe6f5',z1=21))),
 S('Tarifteki hindistan cevizi yağı bitti. 300 gramının yerine aynı ağırlıkta **zeytinyağı** koyacaksın; kostiği değiştirmedin. Ne olur?'.replace('**',''),['Kostik fazla gelir: sabun yakıcı olur','Hiçbir şey: ağırlık aynı','Kostik az gelir: sabun yağlı kalır','Yalnız rengi değişir'],'300 × 0,183 = 55 g isterdi, zeytin 300 × 0,135 = 40 g ister. **15 gram** kostik boşta kalır. Yağ değişti mi hesap baştan.'),tag='Yap')

iz=D('iz','Karıştır: sıcaklık ve iz',9,
 A('İki kap buluşuyor',
  T('Bir kapta **80 derecelik** kostikli su, ötekinde eritilmiş yağlar. İkisi de **35–45** dereceye gelince birleştirilir.',a=ob('beher',130,225,dol=0.5,c='#cfe6f2',buhar=1,t='kostikli su'),b=ob('beher',350,225,dol=0.75,c='#e3d27a',t='yağlar'),y=yazi(240,45,'35–45 °C',24,TR)),
  T('Çok sıcaksa karışım bir anda koyulaşır. Çok soğuksa **katı yağlar donar**, pütürlü kalır. İki kap arasında en çok beş derece fark olsun.',a=dict(buhar=0),y=dict(t='fark ≤ 5 °C'))),
 eski('sicaklik1',b='Ocağı açıp kapatarak yağları ısıt; kostikli su kendi kendine soğuyor. İkisi de yeşilken ve farkları **en çok 5 °C** iken karıştır.'),
 A('İz: sabunun “tamam” demesi',
  T('El blenderıyla karıştırırken yağ ve su birleşir, karışım koyulaşır. Kaldırıp **damlat**: damla yüzeyde iz bırakıyorsa sabunlaşma başlamıştır.',a=ob('beher',240,235,dol=0.6,c='#efe3c4',s=1.4),d=ob('daire',240,60,w=9,c='#efe3c4',an='zipla')),
  T('Damla hemen kayboluyor: **erken**. Bir an görünüp siliniyor: **hafif iz**, boza gibi; renk girdabı için. Üstte bekliyor: **orta iz**, muhallebi gibi; katman için.',yeni=1,k1=kt(90,140,'kaybolur\nerken',130,76,'#e8e4da'),k2=kt(240,140,'bir an kalır\nhafif iz',140,76,'#fff1cc'),k3=kt(395,140,'bekler\norta iz',130,76,'#f2d9a8')),
  T('Blenderı **kısa kısa** çalıştır, arada elle karıştır. İz bir geldi mi hızlanır, geri dönüşü yoktur.',y=yazi(240,50,'3 saniye çalıştır, damlat, bak',19,TR)),
  T('Eklediğin her şey izi etkiler: katı yağ ve yüksek sıcaklık çabuklaştırır, fazla su **yavaşlatır**. En dengesizi kokudur; bazı esanslar dakikaları saniyelere indirir.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='hızlandırır:\nısı, bazı esanslar',c='#f8ded8',z1=16),k2=ob('kutu',355,120,w=205,h=88,t='yavaşlatır:\nfazla su',c='#cfe6f5',z1=16))),
 eski('sicaklik3',h='Girdap yapacaksın',b='İki rengi birbirine karıştırmadan dolaştırmak için karışım **akmalı** ama ayrılmamalı. Doğru anda dök. Durum yazmıyor: **damlaya** bak.'),
 eski('sicaklik4',h='İki katlı sabun',b='Alttaki katman, üstüne dökülecek ikinci rengi **taşımalı**. Doğru anı damladan anla.'),
 bak(dict(col='#efe3c4',lumpy=1),'Gül esansını ekledin. Karışım beş saniyede kaşıkla kesilecek kadar katılaştı. En olası suçlu?',['Esans: çiçeksi kokular hızlandırır','Su fazla: karışım kendini topladı','Süper yağ: fazla yağ dondurdu','Blender: hava kabarcığı yaptı'],'Buna **donma** denir. Hızlıca kalıba bastır; çirkin ama kullanılır. Yeni bir esansı önce küçük bir kapta dene.'),tag='Yap')

kur=D('kur','Kalıp, bekleyiş ve klinik',10,
 A('Kalıpta neler oluyor?',
  T('Döktün, bitti sandın. Oysa sabunlaşma kalıpta **24–48 saat** sürer ve karışım kendi kendine ısınır.',a=ob('kalip',240,215,s=1.5,dol=1),y=yazi(240,50,'24–48 saat',22,TR)),
  T('Ortası çok ısınırsa koyu, yarı saydam olur: **jel evresi**. Zararı yok. Havluya sararsan her yer jelleşir, renk **eşit** çıkar.',a=dict(jel=0.7),y=dict(t='orta: jel, kenar: değil')),
  T('Sertleşince **eldivenle** çıkar ve dilimle. Sabun oldu ama daha hazır değil: içi su dolu, cilt için hâlâ sert.',yeni=1,a=ob('kalipsabun',120,215,s=0.74,c='#efe3c4'),b=ob('kalipsabun',240,215,s=0.74,c='#efe3c4'),c=ob('kalipsabun',360,215,s=0.74,c='#efe3c4'))),
 A('Altı hafta raf',
  T('Dilimleri aralıklı diz, hava alsın. **4–6 haftada** su uçar; sabun sertleşir, yumuşak yıkar ve uzun dayanır. Buna **kür** denir.',a=ob('kalipsabun',150,215,s=1.2,c='#efe3c4',yum=0.4,t='1. hafta'),o=ok(235,165,275,165),b=ob('kalipsabun',360,215,s=1.05,c='#f6eed8',t='6. hafta')),
  G('Nablus’ta ustalar sabunu böyle **kuleler** halinde dizer: her kalıbın dört yanından hava geçsin. Kural mutfak rafında da aynı.','sab-nablus'),
  T('Yalnız zeytinyağından yapılan sabun ağır olgunlaşır: 6 haftada kullanılır ama **altıncı aydan sonra** güzelleşir.',yeni=1,a=ob('kalipsabun',150,215,s=1.2,c='#e7e0a8',yum=0.5,t='6 hafta'),o=ok(235,165,275,165),b=ob('kalipsabun',360,215,s=1.1,c='#efe9bd',t='6 ay'))),
 A('Raftaki sabun konuşur',
  T('Kostiğin izini **pH** ile sürersin: 7 ortadadır, sabun **9–10** çıkar, bu doğaldır. 12’nin üstü, orada yağla birleşmemiş **kostik** var demektir: cildi yakar.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='sabun: 9–10',c='#d9f0dd',z1=20),k2=ob('kutu',355,120,w=205,h=88,t='kostik: 13',c='#f8ded8',z1=20)),
  T('Yüzeydeki **beyaz toz**, son damla kostiğin havayla birleşmesidir: soda külü. Yalnız dış yüzde olur ve silinir. İçeride **sert cepler** ise iyi karışmamış hamurdur.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='dışta, silinir:\nsoda külü',c='#d9f0dd',z1=16),k2=ob('kutu',355,120,w=205,h=88,t='içte, sert:\nkostik cebi',c='#f8ded8',z1=16)),
  T('**Gliserin** havadaki nemi çeker; nemli günde sabunun üstünde boncuk boncuk su toplanır: terleme. **Acıma** başkadır: yağ bozulur, turuncu leke ve bayat koku yapar.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='kokusuz damla:\nterleme',c='#d9f0dd',z1=16),k2=ob('kutu',355,120,w=205,h=88,t='turuncu, bayat koku:\nacıma',c='#f2c9a0',z1=16)),
  T('Kesince ortada koyu bir halka görürsen ortası ısınıp **jelleşmiş**, kenarı soğuk kalmıştır. Görüntüsü bozuktur, sabunu değil.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='orta: jel',c='#d9c98a',z1=16),k2=ob('kutu',355,120,w=205,h=88,t='kenar: jelleşmemiş',c='#efe9bd',z1=16))),
 bak(dict(col='#efe3c4',gel=1),'Klinik 1. Kesitte ortada koyu bir daire var. Kesiminden önce kalıbın üstü açık, mutfak serindi.',['Kısmi jel: güvenli, kullan','Kostik cebi: at','Acıma: yağı bayatlamış','Terleme: kurumamış'],'Ortası ısındı, kenarlar soğuk kaldı. Yalnız görüntü. Bir dahakine havluya sar.'),
 bak(dict(col='#e9dba0',ash=1),'Klinik 2. Ertesi sabah üstü beyaz ve tozlu; altı normal. Parmakla silinince çıkıyor.',['Soda külü: sil, kullan','Küf: at','Kostik cebi: at','Kısmi jel: havluya sar'],'Havadaki karbondioksit yüzeydeki kostikle birleşti. Buhar tutmak ya da ince bir dilim almak yeter.'),
 bak(dict(col='#efe3c4',pocket=1),'Klinik 3. İçinde sert beyaz cepler var. pH şeridi o noktalarda 13 gösteriyor.',['Kostik cebi: at','Soda külü: sil, kullan','Kısmi jel: güvenli, kullan','Terleme: kuru yere al'],'Kostik karışmamış, orada bekliyor. İyi bir sabun **9–10** gösterir. Bunu yıkanmak için kurtarmaya çalışma.'),
 bak(dict(col='#efe3c4',sweat=1),'Klinik 4. Yağmurlu bir hafta. Raftaki sabunların üstünde berrak damlacıklar var, kokusu normal.',['Terleme: kuru yere al','Acıma: yağı bayatlamış','Kostik cebi: at','Kısmi jel: güvenli, kullan'],'İçindeki **gliserin** havadaki nemi çekiyor. Banyoda bekletme; sil, havadar yere al. Damla turuncu ve kötü kokulu olsaydı acıma derdik.'),tag='Yap')

senin=D('senin','Ustalar ve senin tarifin',9,
 A('Bu topraklarda sabun',
  G('Halep’te sabun **pişirilerek** yapılır: zeytinyağı kazanda günlerce kaynar, en sonda **defne yağı** eklenir.','sab-kazan'),
  G('Sıcak hamur yere dökülür. Ustalar soğuyunca üstüne çıkıp tırmık gibi bir aletle **dev levhayı** kalıplara böler.','sab-kes'),
  G('Sonra aylarca kurur. Yeşil sabunun **dışı** havayla böyle altın rengine döner, içi yeşil kalır. Gördüğün, kalıbın dış yüzü.','sab-ic'),
  G('Mardin’de bir dükkân. Bu bölgenin kendi yağı da var: yabani menengiçten çıkan **bıttım**; koyu, kendine has kokulu bir sabun verir.','sab-mardin')),
 A('Koku ve renk',
  T('Kokuyu **hafif izde** ekle. Uçucu yağlar için üst sınır, yağ ağırlığının **%3’ü**: 500 grama 15 gram. Fazlası cildi yakar.',a=ob('beher',150,230,dol=0.6,c='#efe3c4',t='500 g yağ'),b=kt(345,140,'koku\nen çok 15 g',170,80,'#e3d7f2',z1=20)),
  T('**Tarçın ve karanfil** ayrı: tahriş eder, %0,5 bile çok olabilir. Limon ve portakal ise birkaç haftada **uçup gider**.',yeni=1,k1=kt(130,140,'tarçın, karanfil\nçok az',180,80,'#ffd9cf'),k2=kt(350,140,'limon, portakal\nkokusu kalmaz',180,80,'#fff1cc')),
  T('Renk için **kil**, zerdeçal, kakao yeter. Tozu önce bir kaşık yağda ez; doğrudan atarsan topak topak kalır.',yeni=1,a=ob('kalipsabun',120,205,s=0.74,c='#d9a08a',t='kırmızı kil'),b=ob('kalipsabun',240,205,s=0.74,c='#e8c860',t='zerdeçal'),c=ob('kalipsabun',360,205,s=0.74,c='#a87a5a',t='kakao'))),
 S('Kızın için 800 gram yağlık bir parti yapıyorsun. Marketten aldığın mum esansının şişesinde “cilt” geçmiyor. Ne yaparsın?',['Kullanmam: cilde uygunluğu yazmıyor','Yarısını koyarım, az olunca zararsız','Kostik nasılsa zararlısını parçalar','Kür bitince uçar, sorun kalmaz'],'Muma uygun koku **yakmak** için denenmiştir, deriye değmek için değil. Sabuna uygun olanın belgesinde sabun için üst oran yazar.'),
 eski('koku-renk4',h='Kendi sabunun',b='Hedefini seç: en az **üç farklı yağ**, beş özellik de yeşilde. Tutturunca 500 gramlık **tarif kâğıdın** çıkacak.',ex='İşte yapabileceğin gerçek bir tarif:',kagit=500),tag='Yap')

yaz('sabun',[('Bölüm 1: Kimya ve güvenlik','Yağ nasıl sabuna döner, kostikle nasıl çalışılır',[nedir,guv]),('Bölüm 2: Tarif','Yağları seç, kostiği hesapla',[yaglar,kagit]),('Bölüm 3: Kazan başı','Karıştır, dök, bekle',[iz,kur]),('Bölüm 4: Senin sabunun','Ustalardan öğren, kendi tarifini çıkar',[senin])],
 sub='Yağ, su ve kostikten gerçek sabun. Kostikle güvenle çalış, her yağın huyunu tanı, tarifini gram gram hesapla, izi damladan yakala ve kusurlu sabunu kesitinden tanı.',
 review=[dict(k='Sabunun iki ucu',v='Bir ucu suyu, bir ucu yağı sever; kiri sarar, su götürür.'),dict(k='Kostik ve su',v='Hep kostik suya. Tersi kaynayıp sıçrar.'),dict(k='Kostik sıçradı',v='15–20 dakika akan su. Sirke yok. Göze gelirse suyu kesmeden 112.'),dict(k='Alüminyum',v='Kostikle hidrojen çıkarır; çelik ya da PP plastik kullan.'),dict(k='Hindistan cevizi yağı',v='Sert ve bol köpüklü; %20–25’i geçince cildi gerer.'),dict(k='SAP sayısı',v='Yağın gramı × SAP = kostik. Zeytinyağı 0,135. Yağ değişirse hesap baştan.'),dict(k='Süper yağ',v='Kostiği %5 az koymak: tartı hatasını yutar, cildi yumuşatır.'),dict(k='İz',v='Damla bir an kalırsa hafif iz (girdap), beklerse orta iz (katman).'),dict(k='Kür',v='4–6 hafta havadar raf; saf zeytinyağı sabunu altı ayda güzelleşir.'),dict(k='Beyaz toz mu, beyaz cep mi?',v='Üstteki toz soda külü: silinir. İçteki sert cep kostik: atılır.')])
