from kur import *
import elektrik_ek as EK
_E=os.path.dirname(os.path.abspath(__file__))+'/elektrik.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku('elektrik')).items() for i,s in enumerate(ss) if s['t']=='board'},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
KR='#b5483a';YS='#2f7d43';TR='#b85a00';GR='#6b645c';MV='#2f76a8'
def eski(k,**q): return dict(E[k],**q)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def dv(**k): return ob('devre',k.pop('x',240),k.pop('y',150),**k)
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)

halka=D('halka','Akım bir halkadır',9,
 A('Lamba neden yanar?',
  T('Pilin iki ucu var: **artı** ve **eksi**. Lamba, ancak elektrik bir uçtan çıkıp lambadan geçip öteki uca **dönebilirse** yanar. Yol bir halkadır.',d=dv(hiz=1,br=0.9)),
  T('Halkanın **herhangi bir yerini** kes: lamba hemen söner. Akım yolun yarısına kadar gidip beklemez; ya bütün halkada akar ya hiç.',d=dv(hiz=0,br=0,kop=1)),
  T('Lamba akımı **harcamaz**. Lambadan önce ne kadar akıyorsa sonra da o kadar akar. Harcanan **enerjidir**: ışığa ve ısıya döner.',d=dv(hiz=1,br=0.9,kop=0),y=Y(240,32,'lambadan önce = sonra')),
  T('Teldeki elektronlar aslında **salyangozdan yavaş** ilerler: saniyede milimetreden az. Ama tel baştan sona doludur; biri itilince **hepsi birden** kımıldar.',y=dict(t='dolu hortum: açar açmaz akar'))),
 eski('yak1',h='İlk halkan',b='Pil yerinde. Kabloları ve ampulü koy, halkayı kapat. İki nokta arasına dokununca seçtiğin parça oraya gelir.'),
 A('Kısa devre',
  T('Akım **kolay yolu** sever. İki uç arasına çıplak bir tel gelirse, lambadan geçmek yerine telden koşar.',d=dv(hiz=3,br=0,kisa=1,sicak=1)),
  T('Önünde onu yavaşlatan bir şey olmayınca akım **çok büyür**. Tel ve pil ısınır. Evde kısa devre çok kısa sürede **yangın** başlatabilir.',y=Y(240,32,'engel yok: akım dev gibi',19,KR))),
 eski('yak4',h='Arkadaşının devresi',b='Ampul yanmıyor, pil ısınıyor. Arızayı bul: **Sil** ile yanlış kabloyu kaldır, sonra ampulü bağla.'),
 S('9 voltluk yedek pili cebine attın, yanında anahtarların ve bozuk paralar var. Bir süre sonra cebin ısındı. Ne olmuş?',['Metal, pilin iki ucunu birleştirmiş','Pil vücut ısısıyla dolmuş','Anahtarlar pilin elektriğini emmiş','Pil hava alınca kendiliğinden ısınmış'],'Anahtar bir **kısa devre** teli olmuş. 9 voltluk pilde iki uç yan yana durur, bu yüzden çok kolaydır; yedek pilin uçlarını bantla.'))

yol=D('yol','Bir yol mu, iki yol mu?',9,
 A('Arka arkaya: seri',
  T('İki lambayı **aynı halkaya** arka arkaya koy. Akım ikisinden de sırayla geçer. Buna **seri** bağlama denir.',d=dv(amp=2,hiz=0.5,br=0.3)),
  T('Yolda iki engel var: akım kabaca **yarıya** iner. İki lamba da **aynı** sönüklükte yanar; ikincisi daha az elektrik almaz.',y=Y(240,28,'akım yarı, ikisi de eşit'))),
 eski('seri0',h='Arka arkaya bağla',b='İki ampul, tek halka. İkisi de aynı anda yansın; ne kadar parlak olduklarına da bak.'),
 A('Yan yana: paralel',
  T('Şimdi her lambaya **kendi yolunu** ver. İkisi de pile doğrudan bağlı; ikisi de **tam parlak** yanar. Buna **paralel** denir.',d=dv(yan=1,hiz=1,br=0.95)),
  T('Birini söksen öteki yanmaya devam eder. Bedeli var: pilden **iki kat** akım çıkar, pil iki kat hızlı biter.',y=Y(240,32,'her yol akım ister'))),
 eski('seri3',h='Yan yana bağla',b='İki ampul de **tam parlak** yansın. Her birinin pile kendi yolu olsun.'),
 S('Eski bir yılbaşı ışığında tek ampul patladı, dizinin tamamı söndü. Evdeki salon lambası patlayınca ise buzdolabı çalışmayı sürdürüyor. Neden?',['Işık dizisi seri, ev tesisatı paralel','Ev elektriği daha güçlü olduğu için','Buzdolabı kendi pilini kullandığı için','Dizideki ampuller küçük olduğu için'],'Seri dizide patlayan ampul **halkayı keser**. Evde her priz ve lamba ayrı bir yoldur; biri kesilince öteki etkilenmez.'),
 S('Bir çoklu prize durmadan yeni cihaz takıyorsun. Hepsi tam güçte çalışıyor. Duvardaki ortak kabloda ne olur?',['Akımlar toplanır, kablo ısınmaya başlar','Akım cihazlara bölünür, kablo rahatlar','Hiçbir şey: her cihaz kendi yolunu kullanır','Voltaj artar, lambalar daha parlak yanar'],'Yollar ayrı ama hepsi **aynı kablodan** besleniyor. Evdeki sigorta tam bu yüzden var; birazdan ona geleceğiz.'),tag='Yap')

anah=D('anahtar','Anahtarla karar vermek',10,
 A('Anahtar bir köprüdür',
  T('Anahtar, halkadaki küçük bir **köprü**. Köprü kalkınca (**açık**) akım geçmez, inince (**kapalı**) geçer. Dikkat: “kapalı devre” **çalışan** devredir.',d=dv(kop=1),y=Y(240,30,'köprü kalkık: AÇIK → sönük')),
  T('Evde lamba düğmesi **faz** telini, yani elektriği getiren teli kesmelidir. Ama eski evlerde yanlış bağlanmış olabilir: ampul değiştirirken düğmeye güvenme, **sigortayı indir**.',d=dv(hiz=1,br=0.9,kop=0),y=dict(t='köprü inik: KAPALI → yanıyor'))),
 eski('anahtar0',h='Lamba anahtarı',b='Halkaya bir anahtar ekle. Kapalıyken ampul yansın, açıkken sönsün. Anahtara dokununca durumu değişir.'),
 eski('anahtar1',h='İki el de düğmede',b='Pres makinesi, işçinin **iki eli de** düğmedeyken çalışmalı ki eli altında kalmasın. Ampul yalnız **ikisi de kapalıyken** yansın.'),
 eski('anahtar2',h='Hangi düğme olursa',b='Otobüste **herhangi bir** düğmeye basınca “duracak” yazısı yanar. İki düğme: hangisi kapanırsa kapansın ampul yansın.'),
 A('Az önce mantık kurdun',
  T('Arka arkaya iki anahtar: “bu **VE** şu”. Yan yana iki anahtar: “bu **VEYA** şu”.',k1=kt(130,130,'arka arkaya\nVE',170,84,'#d5e6f2',z1=22),k2=kt(350,130,'yan yana\nVEYA',170,84,'#f2d9a8',z1=22)),
  T('Telefonunun işlemcisinde bu anahtarlardan **milyarlarcası** var. Parmakla değil, birbirlerinin elektriğiyle açılıp kapanırlar.',y=Y(240,230,'bilgisayar = milyarlarca anahtar',18))),
 A('Merdivendeki sihir',
  T('Merdiven lambasını aşağıdan yakıp yukarıdan söndürürsün. Sıradan anahtarla olmaz. Oradaki anahtarın adı **vavien** ve **üç** ucu var.',a=kt(110,190,'alt kat düğmesi',150,54),b=kt(370,110,'üst kat düğmesi',150,54),l=ob('daire',240,60,w=22,c='#ffd257')),
  T('Vavienin orta ucu, basınca **üsttekine ya da alttakine** bağlanır. Hiç kesmez, yol **değiştirir**; tren makası gibi.',yeni=1,o1=ok(130,145,300,85,c=TR,w=6),o2=ok(130,145,300,205,c='#c9bfae',w=4,dash=1),o=ob('daire',120,145,w=16,c='#33353d'),a=yazi(350,90,'yol 1',18),b=yazi(350,210,'yol 2',18))),
 dict(t='vavien',h='Merdiven lambasını bağla',b='Faz solda, lamba sağda. Kabloları öyle çek ki **hangi** anahtara basılırsa basılsın lamba **değişsin**: yanıyorsa sönsün, sönükse yansın.',ex='Binlerce apartmanda aynı dört kablo var. İki anahtar aynı yoldaysa lamba yanar, farklı yoldaysa söner.'),tag='Yap')

ev=D('ev','Evin elektriği',11,
 A('Prizin arkasında',
  G('Prizin iki deliği var: biri **faz**, elektriği getirir; öteki **nötr**, geri götürür. Hangisinin hangisi olduğu dışarıdan **belli olmaz**.','elk-priz',None,[0.215,0.51,'iki delik']),
  G('Üstteki ve alttaki metal dil **topraktır**: normalde akım taşımaz. Çamaşır makinesinin gövdesine elektrik kaçarsa, onu senin yerine **toprağa** götürür.','elk-priz',None,[0.285,0.27,'toprak'],[0.285,0.75,'toprak']),
  T('Kuş tele konunca neden ölmez? İki ayağı da **aynı** telde: halka kapanmıyor. Sen ise yere basıyorsun; faza dokunursan halka **senin içinden** kapanır.',k=ob('kus',240,130,t='tek tel: halka yok'),z=dict(k='zemin',x=240,y=250,z=-5))),
 A('Pano: iki ayrı bekçi',
  T('Her hattın bir **sigortası** var. **Amper (A)**, telden akan miktardır: 16 A yazanda akım bunu aşarsa **atar**. Koruduğu sen değilsin, **duvarın içindeki kablo**.',p=ob('pano',240,130,s=1.4,par=3)),
  T('Soldaki geniş olan **kaçak akım rölesi**. Giden akımla dönen akımı karşılaştırır. **30 miliamper** (amperin binde 30’u) eksik dönüyorsa biri çarpılıyor olabilir: göz açıp kapayana kadar keser.',p=dict(par=0)),
  T('Farka bak: sigorta **16.000** miliamperde atar. İnsanı ise **30–50** miliamper öldürebilir. Röle yoksa sigorta seni kurtarmaz.',yeni=1,a=ob('cubuk',170,230,h=170,w=80,c='#33353d',t='sigorta',d='16.000 mA'),b=ob('cubuk',320,230,h=3,w=80,c='#c8372d',t='tehlikeli akım',d='30 mA')),
  T('Rölenin üstünde **T** harfli bir düğme var: test. Basınca atması gerekir. Atmıyorsa seni **korumuyor** demektir.',yeni=1,p=ob('pano',240,120,s=1.4,par=0,at='0',t='test: attı, sağlam'))),
 dict(t='mutfak',h='Akşam yemeği, tek hat',b='Mutfaktaki prizlerin hepsi **16 amperlik tek hatta**. Fırın da buzdolabı da çalışmak zorunda. Yanına ne sığar? Sigortayı attırmadan en az **dört** cihaz çalıştır.',cih=[dict(n='Fırın',w=2000),dict(n='Buzdolabı',w=150),dict(n='Su ısıtıcısı',w=2200),dict(n='Tost makinesi',w=1500),dict(n='Mikrodalga',w=1000),dict(n='Mikser',w=300)],ac=['Fırın','Buzdolabı'],bas=['Buzdolabı'],min=4,sol=['Fırın','Buzdolabı','Mikrodalga','Mikser'],ex='Amper = watt ÷ 220. Isıtan cihazlar açgözlüdür: aynı anda **iki büyük ısıtıcı** çalıştırma.'),
 karar('Banyodan ses geldi',
  dict(z='Çarpılan biri',b='Kardeşin saç kurutma makinesini tutuyor, titriyor, **bırakamıyor**. Ne yaparsın?',a=dict(z=ZEMIN,k=kisi(300,235,yuz='saskin',an='titre'),s=kisi(130,235,c='#2f7d43')),
   o=[['Kolundan çekerim','Halkaya sen de girdin: ikiniz de çarpıldınız.'],['Panodan elektriği keserim','Eli gevşedi, yere oturdu. 112’yi aradınız.'],['Üstüne su dökerim','Su akımı yaydı, durum kötüleşti.']]),
  dict(z='Pano uzaktaysa',b='Diyelim pano iki kat aşağıda. Yerler kuru, ayağında ayakkabı var, fiş duvarda.',a=dict(s=dict(x=150)),
   o=[['Fişi çekerim ya da kuru sopayla ayırırım','Akım kesildi. (Yalnız ev elektriğinde: kopmuş bir hat telinden ise **uzak dur**.)','son','Hızlı ve kuru'],['Islak havluyla sararak çekerim','Islak bez akımı geçirir: sen de çarpıldın.','son','Islak olmaz']]),
  ex='Sıra hep aynı: **önce akımı kes**, sonra dokun, sonra 112. İyi görünse bile kalbi için hastaneye gitsin.'),
 S('Çamaşır makinesi çalışınca panodaki kaçak akım rölesi atıyor, sigorta değil. Kaldırıyorsun, makineyi açınca yine atıyor. En doğru yorum?',['Makineden gövdeye elektrik kaçıyor','Makine fazla güç çekiyor, sigorta küçük','Röle hassas; daha büyüğüyle değiştirilmeli','Prizde elektrik yok, makine sağlam'],'Fazla güç çekseydi **sigorta** atardı. Röle atıyorsa giden akım geri dönmüyor. Fişini çek, tamirci görmeden kullanma.'),tag='Yap')

fatura=D('fatura','Watt, saat ve fatura',8,
 A('Üç kelime',
  T('**Volt**: iten basınç; evde 220–230. **Amper**: akan miktar. İkisinin çarpımı **watt**: işin hızı.',k1=kt(85,130,'volt\nbasınç',120,80,'#d5e6f2',z1=20),a=yazi(165,140,'×',30),k2=kt(245,130,'amper\nakış',120,80,'#d9f0dd',z1=20),b=yazi(325,140,'=',30),k3=kt(400,130,'watt\ngüç',110,80,'#f2d9a8',z1=20)),
  T('Faturada **zaman** da var: 1.000 wattlık cihaz **1 saat** çalışırsa **1 kilovatsaat** (kWh) eder. Sayacın saydığı budur.',yeni=1,y=yazi(240,120,'1.000 W × 1 saat = 1 kWh',27,TR),z=yazi(240,185,'2.000 W × yarım saat = 1 kWh',20,GR))),
 A('Kim çok yiyor?',
  T('Su ısıtıcısı 2.200 watt ama günde **10 dakika** çalışır: ayda yaklaşık **11 kWh**.',a=ob('cubuk',70,225,h=9,w=64,c='#d9604a',t='su ısıtıcısı',d='11')),
  T('Buzdolabı küçücük görünür ama **hiç durmaz**: ayda 25–30 kWh. Televizyon günde 5 saat: 15 dolayı.',b=ob('cubuk',185,225,h=20,w=64,c='#7db4d6',t='buzdolabı',d='28'),c=ob('cubuk',300,225,h=11,w=64,c='#8a7ab0',t='televizyon',d='15')),
  T('Elektrikli ısıtıcı 2.000 watt, günde **5 saat**: ayda **300 kWh**. Tek başına hepsinden çok. **Isıtan** ve **uzun çalışan** cihaz faturayı yazar.',e=ob('cubuk',415,225,h=190,w=64,c='#b5483a',t='ısıtıcı',d='300'))),
 S('Faturan çok geldi. Tek şey değiştireceksin. Hangisi en çok düşürür?',['2.000 W ısıtıcıyı 5 saat yerine 3 saat yakmak','Kalan iki eski ampulü LED’e çevirmek','Telefon şarj aletini her gece prizden çekmek','Su ısıtıcısını günde bir kez az kullanmak'],'2.000 W × 2 saat × 30 gün = **120 kWh**. Boşta duran bir şarj aleti ise bütün ayda bir kilovatsaati bile zor bulur.'),
 S('Klimanın etiketinde 900 W yazıyor. Günde 8 saat, 30 gün. Kilovatsaati örneğin 4 lira olsa ayda kaç lira?',['Yaklaşık 860 lira','Yaklaşık 86 lira','Yaklaşık 3.600 lira','Yaklaşık 240 lira'],'0,9 kW × 8 × 30 = 216 kWh; × 4 = 864 lira. Kendi birim fiyatını faturanda bulursun. (Klima oda soğuyunca kısar; gerçekte daha az tutar.)'),
 S('Uzatma kablosunun üstünde “en çok 10 A” yazıyor. Elinde 2.000 wattlık ısıtıcı ve 1.200 wattlık ütü var. Ne yaparsın?',['Birini duvar prizine takarım: birlikte 14,5 A','İkisini takarım: ikisi de 10 A’in altında','İkisini takarım: nasılsa sigorta 16 A’de atar','Kabloyu sarılı bırakırım, ısı dağılır'],'3.200 ÷ 220 = 14,5 A. Sigorta 16’da atar, yani **hiç uyarı gelmeden** uzatma kablosu erir. Makaraya sarılı kablo daha da çok ısınır; açarak kullan.'),tag='Öğren')

led=D('led','LED: ilk elektronik işin',10,
 A('Tek yönlü lamba',
  T('**LED** sıradan ampul değil: akımı **tek yönde** geçirir. Uzun bacak artıya, kısa bacak eksiye. Ters takarsan yanmaz.',d=ob('daire',240,90,w=32,c='#ff5252'),a=ob('cizgi',228,118,x2=228,y2=235,c='#6b645c',w=5),b=ob('cizgi',252,118,x2=252,y2=205,c='#6b645c',w=5),t=yazi(160,232,'uzun: +',19),u=yazi(322,205,'kısa: −',19)),
  T('Bir huyu daha var: **kendini tutamaz**. Eşik voltajını geçince akım birden fırlar, LED yanar gider. Önüne onu sakinleştiren bir **direnç** koyarsın; ölçüsü ohm, sayı büyüdükçe akım azalır.',yeni=1,k1=kt(90,130,'pil',100,60),o=ok(143,130,178,130),k2=kt(240,130,'direnç',116,60,'#e6cfa4'),p=ok(301,130,336,130),k3=kt(392,130,'LED',100,60,'#ffc9c4'))),
 eski('led2',h='Kırmızı LED',b='Pil 6 V, elinde 220 ohmluk bir direnç var. LED’i **patlatmadan** yak. LED’e dokununca yönü değişir; üçgenin ucu akımın gittiği yönü gösterir.'),
 A('Kaç ohm?',
  T('Direncin ölçüsü **ohm**. Kural (**Ohm yasası**): akım = volt ÷ ohm. Direnç büyürse akım azalır.',y=yazi(240,150,'akım = volt ÷ ohm',30,TR)),
  T('9 voltluk pil, kırmızı LED. LED kendine **2 volt** ayırır; dirence **7 volt** kalır.',yeni=1,a=ob('cubuk',240,240,h=126,w=90,c='#e6cfa4'),b=ob('cubuk',240,114,h=36,w=90,c='#ff8a80'),t=yazi(355,185,'direnç: 7 V',18),u=yazi(355,102,'LED: 2 V',18)),
  T('LED 10–20 miliamper sever: 0,015 A diyelim. 7 ÷ 0,015 ≈ **470 ohm**. Rafta tam değeri yoksa **bir büyüğünü** al.',y=yazi(105,150,'7 ÷ 0,015\n≈ 470 Ω',20,TR))),
 dict(t='ledsec',h='Raftan direnç seç',b='Dirence kalan volt = pil − LED. LED’den **10–20 miliamper** geçsin: az gelirse sönük, çok gelirse patlar.',tur=[dict(v=5,led=2,renk='#ff5252',ad='kırmızı'),dict(v=12,led=2,renk='#ff5252',ad='kırmızı'),dict(v=5,led=3,renk='#4a8cff',ad='mavi')],ex='Aynı LED’e 5 voltta 220, 12 voltta 1.000 ohm yaraşır. Mavi ve beyaz LED yaklaşık **3 volt** ister.'),
 A('Şarj aletinin etiketi',
  T('Etikette “5 V – 2 A” yazar. **Volt uymak zorunda**: 5 voltluk alete 12 volt verirsen yanar.',k=ob('belge',240,125,w=200,h=120,t='ÇIKIŞ: 5 V – 2 A',z1=19),y=Y(240,235,'volt: aynı olmalı')),
  T('**Amper** ise adaptörün **verebileceği en çok** akımdır; cihaz ihtiyacı kadar çeker. 2 amper isteyen alete 3 amperlik adaptör takmak sorun değildir.',y=dict(t='amper: eşit ya da büyük',c=YS))),
 S('Modemin adaptörü bozuldu; etiketi “12 V – 1 A”. Çekmecede dört adaptör var, uçları da uyuyor. Hangisini takarsın?',['12 V – 2 A','9 V – 1 A','19 V – 1 A','12 V – 0,5 A'],'Volt aynı, amper yeterli. 0,5 A’lik olan ısınır ya da modem açılıp kapanır; 19 V’luk modemi **yakar**. Artı-eksi simgesinin de aynı olduğuna bak.'),tag='Yap')

fatura['steps'].insert(2,EK.fiyat)
yaz('elektrik',[('Bölüm 1: Halka','Akım nasıl dolaşır, nasıl ölçülür, nerede saklanır.',[halka,yol,EK.olcu,EK.pil]),('Bölüm 2: Karar veren devre','Anahtarlar, mantık, mıknatıs ve motor.',[anah,EK.miknatis]),('Bölüm 3: Prizin öbür ucu','Santral, yüksek gerilim ve şebekeyi dengede tutmak.',[EK.santral,EK.sebeke,EK.denge]),('Bölüm 4: Evin','Pano, kablo, avize, kaçak avı, fatura, kesinti.',[ev,EK.kablo,EK.degistir,EK.panoc,EK.tehlike,fatura,EK.kesinti]),('Bölüm 5: Kendin yap','LED, akıllı lamba, güneş paneli, elektrikli araba.',[led,EK.proje,EK.gunes,EK.araba,EK.sinav])],
 sub='Pilden şebekeye: devreyi kendin kur, ölçü aletiyle arızayı bul, merdiven lambasını bağla, bir ülkenin şebekesini bir gün dengede tut, avizeni tak, karanlıkta kendi yanan lambanı yap.',
 review=[dict(k='Arıza ararken',v='Siyah ucu eksiye sabitle, kırmızıyı gezdir: volt nerede kayboluyorsa arıza hemen öncesinde.'),dict(k='Bip ve ohm',v='Yalnız elektriği kesilmiş devrede.'),dict(k='Wh',v='Volt × amper-saat. 10.000 mAh’lik şarj aleti 37 Wh.'),dict(k='Neden yüksek gerilim?',v='Aynı güç az akımla gider; teldeki kayıp akımın karesiyle azalır.'),dict(k='50 hertz',v='Üretim ile tüketim eşitse sabit kalır; eksik üretimde düşer.'),dict(k='Tesisat işinde üç kelime',v='Kes, dene, dokun.'),dict(k='Röle atıyor',v='Hatları ikiye bölerek suçluyu ara; röleyi asla iptal etme.'),dict(k='Sigorta seçimi',v='Alete göre değil, duvardaki kabloya göre.'),dict(k='Jeneratör',v='Evden en az 6 metre uzakta; duvar prizine asla takılmaz.'),dict(k='Panel ve akü',v='Panel güneşli günün, akü bulutlu günün hesabı.'),dict(k='Kapalı devre',v='Akım bir uçtan çıkıp ötekine dönebiliyorsa akar. Bir yer kesilirse tamamı durur.'),dict(k='Kısa devre',v='İki uç yüksüz birleşir: akım çok büyür, tel ısınır.'),dict(k='Seri ve paralel',v='Seri: tek yol, biri kesilirse hepsi söner. Paralel: herkesin kendi yolu, akımlar toplanır.'),dict(k='VE / VEYA',v='Seri anahtarlar VE, paralel anahtarlar VEYA.'),dict(k='Vavien',v='Üç uçlu anahtar yol değiştirir; iki anahtar arasında iki kablo olur.'),dict(k='Sigorta',v='Kabloyu fazla akımdan korur, seni değil.'),dict(k='Kaçak akım rölesi',v='30 mA eksik dönerse keser: seni korur. T düğmesiyle dene.'),dict(k='Elektrik çarpan biri',v='Önce akımı kes, sonra dokun, sonra 112.'),dict(k='Amper hesabı',v='Watt ÷ 220. İki büyük ısıtıcı 16 A hattı aşar.'),dict(k='Kilovatsaat',v='Kilovat × saat. Faturayı ısıtan ve uzun çalışan cihaz yazar.'),dict(k='LED direnci',v='(Pil − LED voltu) ÷ 0,015. Bir büyüğünü seç.'),dict(k='Adaptör',v='Volt aynı, amper eşit ya da büyük.')])
