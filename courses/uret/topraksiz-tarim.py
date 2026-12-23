from kur import *
ID='topraksiz-tarim'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t']=='hydro'},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
KR='#b5483a';YS='#2f7d43';TR='#b85a00';GR='#6b645c';MV='#2f76a8'
def eski(k,**q): return dict(E[k],**q)
def hd(x=240,y=235,**k): return ob('hidro',x,y,**k)
def yp(x,y,tur,t='',**k): return ob('yaprak',x,y,tur=tur,t=t,**k)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)

kok=D('kok','Toprak ne işe yarar?',9,
 A('Topraksız ada',
  T('1938, Pasifik’in ortasında **Wake Adası**. Toprak yok, gemi ayda bir geliyor. Ama uçak yolcuları **taze marul** yiyordu. Suda yetişmişti.',a=ob('ucak',330,60,an='salla'),d=ob('kutu',240,205,w=230,h=34,t='mercan ve kum',c='#efe0b8',z1=17),h=hd(240,186,s=0.75,b=0.8)),
  T('Çünkü bitki toprağı **yemez**. Kök topraktan üç şey alır: **su**, suda erimiş **mineral** ve **hava**. Üçünü verirsen toprağa gerek kalmaz.',yeni=1,k1=kt(90,130,'su',130,64,'#cfe6f5',z1=22),k2=kt(240,130,'mineral',130,64,'#f2d9a8',z1=22),k3=kt(390,130,'hava',130,64,'#e8eef2',z1=22)),
  T('En çok unutulan **havadır**. Kök de nefes alır. Durgun suda oksijen biter; kök **boğulur**, kahverengileşir, kayganlaşır.',yeni=1,a=hd(130,s=0.85,kc='#8a5a2b',yc='#a9b86a',b=0.8,t='havasız'),b=hd(350,s=0.85,hava=1,t='havalı'))),
 A('Tankın içi',
  T('En kolay düzen: ışık geçirmeyen bir **tank**, üstünde delikli **kapak**, içinde besinli su. Bitki kapakta durur, kökü suya sarkar.',a=hd(240,s=1.15)),
  T('Dipte küçük bir **hava taşı** kabarcık üretir. Akvaryum pompasıyla aynı şey. Suyun ısısı **18–22 derece** olsun: ılık su daha **az** oksijen tutar.',a=dict(hava=1),y=Y(420,60,'18–22 °C',20,MV)),
  G('Aynı fikrin büyüğü: bir serada havuzun üstünde yüzen levhalar. Her delikte bir marul, altında ortak besinli su. Hasatta levha uçtan çekilip alınır.','top-yuzen')),
 eski('kok3',q='Kökler kararıyor',b='Pompa bir haftadır kapalı, su ılık. Kökleri 6 günde toparla: ayarları değiştir, sonra **3 gün ilerle**.'),
 S('İki komşu, iki düzen. Birinde kökler 20 litrelik tankta, ötekinde borunun içinden akan ince suda. Elektrik üç saat kesildi. Kim daha çok korksun?',['Borulu olan: su durunca kökler havada kurur','Tanklı olan: derin suda kök hemen boğulur','İkisi de rahat: bitki üç gün dayanır','İkisi de aynı: pompa ikisinde de var'],'Tankta kökler hâlâ sudadır, çözünmüş oksijen birkaç saat yeter. Boruda ise su çekilir, sıcak günde bir saat bile çoktur. Kolay düzen, **affeden** düzendir.'),tag='Yap')

coz=D('cozelti','Bitkinin çorbası',10,
 A('İki şişe: A ve B',
  T('Besin iki ayrı şişede satılır. Birinde **kalsiyum**, ötekinde **fosfat ve sülfat** var. Koyuyken karışırlarsa birleşip **çöker**: dipte beyaz çamur.',a=ob('beher',140,225,dol=0.7,c='#e8a85a',t='A'),b=ob('beher',340,225,dol=0.7,c='#7a9ad0',t='B')),
  T('O yüzden önce tankı suyla doldur, **A’yı** koy, karıştır, sonra **B’yi**. Seyrelince artık birbirlerine dokunmazlar.',yeni=1,k1=kt(85,130,'su',110,60,'#cfe6f5'),o1=ok(143,130,170,130),k2=kt(230,130,'A, karıştır',110,60,'#f2d0a0',z1=16),o2=ok(288,130,315,130),k3=kt(380,130,'B, karıştır',120,60,'#c9d6ee',z1=16))),
 A('İki alet, iki soru',
  T('**EC**: suda **ne kadar** besin var? Tuz elektriği iletir; alet bunu ölçer. Marul **1,0–1,6** ister. Az: aç kalır. Çok: kökten su **çekilir**, bitki susuz kalır.',a=ob('cubuk',110,230,h=50,w=70,c='#cfd8dc',t='musluk',d='0,3'),b=ob('cubuk',240,230,h=110,w=70,c='#7ab08a',t='marul',d='1,3'),c=ob('cubuk',370,230,h=180,w=70,c='#d98a5a',t='domates',d='2,3')),
  G('EC aleti böyle bir kalem. Ucunu suya batırırsın, birkaç saniyede sayı sabitlenir. Alırken **sıcaklık telafili** ve ayarlanabilir olanı seç.','top-ec'),
  T('**pH**: bitki o besini **alabiliyor mu**? Hedef **5,5–6,5**. Dışına çıkınca besin suda durur ama kök alamaz. Dolu buzdolabı, kilitli kapı.',yeni=1,k=ob('kutu',240,110,w=380,h=40,t='',c='#e8c8b8'),m=ob('kutu',240,110,w=110,h=40,t='5,5–6,5',c='#9fd6a4',z1=18),t=yazi(100,160,'fazla ekşi',17,GR),u=yazi(385,160,'fazla bazik',17,GR)),
  T('Sıra önemli: **önce besin, sonra pH**. Çünkü besin pH’ı değiştirir. pH düşürücü çok güçlüdür: birkaç damla, karıştır, **ölç**.',yeni=1,k1=kt(110,130,'EC’yi kur',150,64,'#d9f0dd',z1=20),o=ok(190,130,250,130),k2=kt(340,130,'sonra pH',150,64,'#f2d9a8',z1=20))),
 eski('cozelti4',q='Marul tankını hazırla',b='20 litre musluk suyu. Hedef **EC 1,1–1,4**, **pH 5,6–6,2**, A ile B eşit.'),
 S('İnternette “marul için 800 ppm” yazıyor. Senin aletinin ekranında yalnız EC var: 1,2 gösteriyor. Aynı aletin başka modeli ppm modunda 600, bir başkası 840 gösteriyor. Hangisine güvenirsin?',['EC’ye: ppm, aletin çarpanına göre değişir','840’a: büyük olan daha hassastır','600’e: 800’den az, demek ki besin eksik','Hiçbirine: üçü de bozuk olmalı'],'ppm diye bir ölçüm yoktur; alet EC’yi ölçüp ya **500** ya **700** ile çarpar. 1,2 × 500 = 600, 1,2 × 700 = 840. Aynı su. Tarifte hep EC ara.'),
 eski('cozelti6',q='Domates tankı',b='Meyve veren bitkiler daha koyu çorba ister. 20 litre: **EC 2,0–2,5**, **pH 5,8–6,3**, A ile B eşit.'),tag='Yap')

tes=D('teshis','Yaprağı oku',11,
 A('Bitki nerede şikâyet ediyor?',
  T('Bitki konuşmaz ama **yeriyle** söyler. Önce sor: bozulan **yeni** yapraklar mı, **yaşlı** yapraklar mı?',a=hd(240,s=1.05),o1=ok(400,60,275,72,'yeni',c=TR,tx=30),o2=ok(90,110,190,120,'yaşlı',c=MV,tx=-20)),
  T('**Yeni** yaprak sararmış, damarları yeşil: demir alamıyor. Besin var ama **pH yüksek**, kapı kilitli.',yeni=1,a=yp(150,140,'saglam','sağlam'),b=yp(330,140,'damar','yeni yaprak')),
  G('Gerçek bir yaprakta böyle görünür: damarlar yeşil kalmış, araları sarı. Bu bir böğürtlen yaprağı; belirti bütün bitkilerde aynıdır.','top-kloroz'),
  T('**Yaşlı** alt yapraklardan başlayan genel soluklaşma: bitki **aç**. Azotu eskilerden çekip yenilere taşıyor. Yani **EC düşük**.',b=dict(tur='soluk',t='alt yaprak')),
  T('**Uçları** yanık ve kuru: ya çorba **fazla koyu**, ya da hızlı büyüyen yaprağın ucuna **kalsiyum yetişmiyor**. Durgun, sıcak hava bunu artırır; küçük bir vantilatör iyi gelir.',b=dict(tur='uc',t='yanık uç')),
  T('Yaprağa bakıp **tahmin** et, sonra **ölç**. Ölçmeden besin eklemek en sık yapılan hatadır: kilitli kapının önüne daha çok yemek yığmak gibi.',yeni=1,y=yazi(240,150,'bak → tahmin et → ölç → düzelt',22,TR))),
 eski('ph1',q='Birinci hasta',b='Göstergeler kapalı. Bitkiye bak, tahminini yap, sonra dokunup **ölç**. 6 günde yeni yapraklar yeşermeli.'),
 eski('ph3',q='Fazla ilaç',b='Biri bir şeyi çok kaçırmış. Bul ve 6 günde toparla. Küçük adımlarla, ölçe ölçe.'),
 eski('ec1',q='Tatil dönüşü',b='İki hafta yoktun, kimse bakmadı. 6 günde yanığı durdur. İpucu: bitki **suyu**, tuzdan daha hızlı içer.'),
 eski('ec2',q='Komşunun tankı',b='“Her gün su ekliyorum” diyor. 6 günde toparla.'),
 S('Marulun damarları yeşil, araları sarı; yalnız üstteki yeni yapraklar. EC 1,3, pH 7,1. Arkadaşın “demir gübresi alalım” diyor. Sen?',['pH’ı 6’ya indiririm: demir zaten suda','Alalım: yaprak demir istiyor','EC’yi 2’ye çıkarırım, demir de artar','Üst yaprakları keserim, yenisi gelir'],'Demir eksik değil, **çözünmez** halde. pH inince açılır; yeni çıkan yapraklar yeşil gelir. Sararmış olanlar tam düzelmez, onlara bakıp panikleme.'),tag='Yap')

isik=D('isik','Işık ve serinlik',9,
 A('Işığın iki ayarı',
  T('Bitki ışığı gün boyu **biriktirir**. Kovayı düşün: musluğun gücü **ışığın şiddeti**, açık kaldığı süre **saat**. Önemli olan kovanın dolması.',a=ob('beher',330,235,dol=0.7,c='#ffe08a',s=1.2,t='günlük ışık'),k1=kt(120,90,'ışığın gücü',160,54,'#fff1cc'),x=yazi(120,145,'×',28),k2=kt(120,195,'saat',160,54,'#fff1cc')),
  T('Pencere içi göze aydınlık gelir ama kışın bitki için **loştur**. 8 saat pencere, 16 saat iyi bir LED’in **onda biri** kadar ışık biriktirebilir.',yeni=1,a=ob('cubuk',150,230,h=18,w=90,c='#ffe08a',t='kış penceresi'),b=ob('cubuk',330,230,h=175,w=90,c='#ffc93c',t='LED, 16 saat')),
  T('Işık azsa bitki ona **uzanır**: ince, uzun, seyrek. LED’i yaklaştır (çoğu ev lambasında **20–30 santim**), yaprak ucu yanıyorsa uzaklaştır.',yeni=1,a=hd(130,s=0.8,uzun=1,yc='#8fbf6a',b=0.8,t='uzuyor'),b=hd(350,s=0.8,hava=1,t='tombul'))),
 eski('isik2',q='İnce uzun fideler',b='Pencere kenarında duruyorlar. 12 günde bitkileri **75 grama** çıkar.'),
 A('Tankı gölgede tut',
  T('Suya ışık girerse içinde **yosun** büyür: besinini yer, oksijenini tüketir, kokar. O yüzden tank **ışık geçirmez** olmalı.',a=hd(240,s=1.1,yc='#8fbf6a',suc='#8fc07a'),y=Y(420,120,'yeşil su\n= yosun',19,YS)),
  T('Yazın bir de **ısı** var. Dışı beyaz ya da folyo kaplı tank serin kalır. Çok sıcak günde içine **donmuş su şişesi** bırak; eriyen su tanka karışmaz.',a=dict(suc='#9fd0ea',yc='#3f9e3a'),b=ob('kutu',205,190,w=24,h=54,t='',c='#eaf6ff'),y=dict(t='donmuş şişe',c=MV))),
 eski('isik4',q='Sıcak hafta',b='Hava dalgası: su 28 derece. 9 gün boyunca kökleri koru.'),
 S('Tankın kenarları ve hava hortumu yeşermiş, su hafif kokuyor. Marullar şimdilik iyi. Ne yaparsın?',['Boşaltıp fırçalar, tankı ışık geçirmez yaparım','Çamaşır suyu ekler, bitkiyi içinde bırakırım','Besini artırırım: yosun payını alsın','Bırakırım: yeşil, sağlıklı demektir'],'Yosunun tek ihtiyacı **ışık**. Işığı kes, temizle, çözeltiyi tazele. Şeffaf kutu kullanıyorsan dışını folyo ya da koyu bantla kapla.'),tag='Yap')

sez=D('sezon','Tohumdan sofraya',10,
 A('Otuz beş günlük plan',
  T('Tohumu nemli **süngere** koy. Birkaç günde çatlar. İlk gerçek yapraklar çıkıp kök süngerin altından sarkınca **tanka** geçer.',a=ob('kutu',120,200,w=70,h=46,t='sünger',c='#e8d9a8',z1=14),o=ok(190,190,250,190),b=hd(360,235,s=0.75,b=0.35,hava=1,t='2. hafta')),
  T('Sonra rutin: **üç günde bir** ölç. Su eksildiyse ekle; EC yükseldiyse **düz su**, düştüyse besin. pH her gün biraz **yukarı** kayar, geri çek.',yeni=1,k1=kt(110,130,'ölç',120,60,'#cfe6f5',z1=22),o1=ok(173,130,205,130),k2=kt(270,130,'tamamla',120,60,'#d9f0dd',z1=22),o2=ok(333,130,362,130),k3=kt(420,130,'pH',90,60,'#f2d9a8',z1=22)),
  T('Bir şey daha: iki haftada bir **suyu baştan** hazırla. Bitki mineralleri eşit hızda tüketmez; EC doğru görünür ama içindeki **karışım** bozulmuştur.',yeni=1,a=ob('beher',140,225,dol=0.7,c='#bfe0b0',t='1. gün: dengeli'),b=ob('beher',340,225,dol=0.7,c='#d8cfa0',t='20. gün: potasyum bitti'),y=Y(240,50,'ikisi de EC 1,3',20,KR))),
 eski('sezon2',q='Bir sezon senin',b='Fideler yeni dikildi. 35 gün boyunca ölç, düzelt, ilerle. Bir ara hava **değişecek**; hazır ol.'),
 S('32. gün, hava ısındı. Marul ortadan uzun bir sap çıkarmaya başladı, yaprağı acılaştı. Ne yaparsın?',['Hemen hasat ederim: tohuma kaçıyor','Besini artırırım ki yaprak yapsın','Sapı kesip iki hafta daha beklerim','Işığı 20 saate çıkarırım'],'Sıcak ve uzun gün marula “ömrün bitiyor, tohum yap” der. Geri dönüşü yok, acılık her gün artar. Bir dahakine **dış yaprakları** daha erken topla ya da yaza dayanıklı çeşit seç.'),tag='Yap')

duz=D('duzen','Sana hangi düzen uyar?',8,
 A('Elektriksiz kavanoz',
  T('**Kratky** yöntemi: pompa yok. Kavanozu doldur, bitkiyi kapağa oturt, bırak. Bitki içtikçe su **iner**.',a=hd(240,s=1.1,su=0.95,b=0.5)),
  T('Boşalan yerde kökler **havada** kalır ve oradan nefes alır; alttakiler su içer. Bir marul için kendi kendine yeten bir düzen.',a=dict(su=0.45,b=1.1),y=Y(420,140,'hava kökü',18,MV)),
  T('Tek kuralı var: su azaldı diye kavanozu **tepeye kadar doldurma**. Havaya alışmış kökler boğulur. Gerekirse üçte birine kadar ekle.',a=dict(su=0.95,kc='#8a5a2b',yc='#a9b86a'),y=dict(t='boğuldu',c=KR))),
 A('Büyüyünce',
  T('**Tank**: hava pompalı, affedici, 4–6 marul. **Boru**: su ince ince akar, çok bitki sığar ama elektrik kesilince saatler sayılır.',k1=kt(130,110,'tank\naffeder',170,84,'#cfe6f5',z1=22),k2=kt(350,110,'boru\nçok bitki, az pay',190,84,'#f2d9a8',z1=20)),
  T('**Damlamalı kova**: domates, biber, salatalık gibi iri ve uzun ömürlü bitkiler. Türkiye’deki topraksız seraların çoğu böyle, hindistan cevizi lifi ya da perlit içinde.',yeni=1,k=ob('kutu',240,190,w=120,h=90,t='kova',c='#c9a07a',z1=20),a=ob('agac',240,150,s=0.9),d=ob('daire',300,110,w=7,c='#5aa8e0',an='zipla')),
  T('Hepsinin ortak kazancı **su**: çözelti dönüp durur, toprağa sızmaz. Aynı marula tarlanın kabaca **onda biri** kadar su yeter. Karşılığında **elektrik** ödersin.',yeni=1,a=ob('cubuk',160,230,h=170,w=90,c='#7db4d6',t='tarla: su'),b=ob('cubuk',320,230,h=17,w=90,c='#7db4d6',t='topraksız: su'))),
 S('Yazlıkta elektrik sık kesiliyor, iki haftada bir gidiyorsun. Yazın marul ve fesleğen istiyorsun. Ne kurarsın?',['Büyük kavanozlarla Kratky, gölgede','Borulu akan sistem, zamanlayıcılı','Hava pompalı tank, akülü yedekle','Damlamalı domates kovası'],'Pompası olmayan düzen elektrik kesintisini fark etmez. Kavanozu **büyük** seç ki iki hafta yetsin; ışık geçirmesin, serin dursun.'),
 karar('İlk alışveriş',
  dict(z='Bütçe kısıtlı',b='Kratky ile marul deneyeceksin. Para bir tek ölçü aletine yetiyor.',a=dict(a=hd(240,s=1,su=0.6)),
   o=[['pH damlası ya da kiti alırım','Besini şişedeki ölçüyle koydun, pH’ı düzelttin. İlk marul 40 günde sofradaydı.'],['EC metre alırım','Besin tamdı ama su bazikti. Yapraklar sarardı, nedenini ölçemedin.']]),
  dict(z='Tohum',b='Pakette 300 tohum var, dört kavanozun.',a=dict(a=dict(b=0.5)),
   o=[['Dördünü birden ekerim','Aynı hafta dört marul oldu; ikisi buzdolabında soldu.','son','Bolluk derdi'],['Her hafta bir tane ekerim','Her hafta bir taze marul. Buna **kademeli ekim** denir.','son','Hiç bitmeyen salata']]),
  ex='Az aletle başlanır. Sırayla: ışık geçirmez kap, A+B besin, **pH kiti**; EC metre ikinci partide.'),tag='Öğren')

# ───────────────────────── 2026-12-23: üç yollu uzun kurs ─────────────────────────
GOK='#cfe4f0'
def zem(c='#a89a72',y=240): return ob('zemin',240,y,z=-6,c=c)
def gok(c=GOK): return ob('fon',240,145,z=-9,c=c)
def dom(x,y=240,**k): return ob('domates',x,y,**k)
def tor(**k): return dict(dict(k='torba',x=235,y=226),**k)
def bor(**k): return dict(dict(k='boru',x=240,y=170),**k)
def ser(x=240,y=240,**k): return ob('sera',x,y,**k)
def boc(x,y,tip,t='',**k): return ob('bocek',x,y,tip=tip,t=t,**k)
CIFT=dict(c='#6a7a4a',sapka='kasket',sc='#8a7a4a')

kok['steps'].insert(0,A('Üç yol, bir kök',
  T('Bu kurs üç kişi için yazıldı. **Balkonunda** marul ve domates isteyen, **küçük bir arazide** tünel kurmak isteyen, işi **profesyonel** yapmak isteyen.',a=ob('balkon',90,250,s=0.42,t='ev'),b=ser(245,240,tip='tunel',s=0.55,t='küçük arazi'),c=ser(395,240,s=0.45,vent=0.5,t='işletme')),
  T('Birinci bölüm herkesin. Kökün ne istediğini bilmeden ne kavanoz tutar ne sera. Sonra kendi bölümüne geç; dersler **kilitli değil**.',yeni=1,k1=kt(240,60,'1. Temel',300,48,'#d9f0dd'),k2=kt(95,150,'2. Ev ve\nbalkon',140,70,'#cfe6f5'),k3=kt(240,150,'3. Küçük\narazi',130,70,'#f2d9a8'),k4=kt(385,150,'4. Profes-\nyonel',140,70,'#e8dcf2'),o1=ok(170,88,110,112),o2=ok(240,88,240,112),o3=ok(310,88,370,112))))
kok['mins']=11

fide=D('fide','Fide: işin yarısı burada',10,
 A('Tohum neyi bekler?',
  T('Tohum besin istemez; yemeğini içinde taşır. Beklediği üç şey **su**, **hava** ve doğru **sıcaklık**.',k1=kt(90,130,'su',120,60,'#cfe6f5'),k2=kt(240,130,'hava',120,60,'#e8eef2'),k3=kt(390,130,'sıcaklık',130,60,'#f6d9c4')),
  T('Marul tohumu **serin** sever: 18–22 derecede iki üç günde çıkar. 27 derecenin üstünde uykuya dalar. Yazın tohumu serin odada çimlendir.',yeni=1,a=ob('cubuk',150,230,h=110,w=80,c='#5f9f68',d='20 °C',t='çıkar'),b=ob('cubuk',330,230,h=165,w=80,c='#c8372d',d='30 °C',t='uyur')),
  T('Domates ile biber **sıcak** ister: 24–26 derece. Aynı tepside marulla birlikte çimlendirme.',a=dict(h=138,d='25 °C',t='domates'),b=dict(h=110,d='20 °C',t='marul',c='#5f9f68'))),
 A('Sünger mi, taş yünü mü?',
  T('Kök çıplak suya hemen konmaz; önce bir **yuva** ister. Evde ıslak fide süngeri yeter.',a=ob('kutu',240,170,w=120,h=70,t='sünger',c='#e8d9a8',z1=20),y=yazi(240,100,'🌱',34)),
  T('Seralarda **taş yünü** küp kullanılır: su tutar ama içinde hava bırakır. Çıktığında baziktir; kullanmadan önce pH’ı **5,5** olan suda bekletilir.',yeni=1,a=ob('kutu',240,170,w=120,h=70,t='taş yünü',c='#c9c4a8',z1=20),y=yazi(240,70,'önce pH 5,5 suda',18,MV)),
  T('Küpü sıkma ve **boğma**. Damlayacak kadar değil, nemli olsun. Sürekli suda duran küpte kök havasız kalır, dibi yosunlanır.',a=dict(c='#8aa06a',t='boğulmuş'),y=dict(t='su içinde bekletme',c=KR)),
  G('Bir hidroponik çiftlikte taş yünü küpler: her küpte bir marul fidesi. Üstlerindeki yeşillik **yosun**; ışık ve sürekli ıslaklık onu davet eder.','top-tasyunu')),
 A('İlk on gün',
  T('Yaprak görünür görünmez **ışık** aç. İki gün karanlıkta kalan fide ip gibi uzar ve bir daha toparlanmaz.',a=hd(130,s=0.7,b=0.45,uzun=1,yc='#a9c96a',t='geç açılan ışık'),b=hd(350,s=0.7,b=0.45,t='hemen ışık')),
  T('İlk günler düz su yeter. İlk **gerçek yaprak** çıkınca marulun yarı kuvvetinde besin ver: EC **0,6–0,8**.',yeni=1,k1=kt(120,130,'çimlenme\nsu',150,76,'#cfe6f5'),o=ok(200,130,260,130),k2=kt(350,130,'gerçek yaprak\nEC 0,6–0,8',180,76,'#d9f0dd')),
  T('Cornell’in serasında bol ışıkta marul fidesi **11 günde** dikime gelir. Işık yarıya inince süre iki katına, 22 güne çıkar.',yeni=1,a=ob('cubuk',150,230,h=80,w=90,c='#5f9f68',d='11 gün',t='bol ışık'),b=ob('cubuk',330,230,h=160,w=90,c='#d9a62c',d='22 gün',t='yarı ışık')),
  T('Kök küpün **altından sarkınca** ve üç dört gerçek yaprak olunca yeni yerine geçir. Kök hemen suya ya da nemli yatağa değsin.',yeni=1,a=ob('kutu',240,150,w=100,h=60,t='',c='#c9c4a8'),y=yazi(240,108,'🌿',40),r1=ob('cizgi',220,180,x2=214,y2=230,c='#f6f2e2',w=5),r2=ob('cizgi',240,180,x2=242,y2=240,c='#f6f2e2',w=5),r3=ob('cizgi',260,180,x2=268,y2=228,c='#f6f2e2',w=5),f=ob('fon',240,145,z=-9,c='#8fb8cf'))),
 dict(t='tani',h='Fideyi oku',tur=[
  dict(z='Tepsi 1',b='Fideler dün dimdikti. Bu sabah birkaçı **toprak hizasından** incelip yana devrilmiş. Küpler sırılsıklam.',a=dict(a=ob('kutu',240,200,w=300,h=50,t='ıslak küpler',c='#a9a58a'),y=yazi(150,165,'🌱',34),y2=yazi(330,178,'🌱',34,r=80)),o=['Çökerten mantarı','Işık fazla gelmiş','Besin çok koyu'],ex='**Çökerten**, sürekli ıslak ve havasız yatakta gelişen mantarların işidir. Devrileni at, tepsiyi kurut, hava dolaştır. Eski tepsiyi yıkamadan kullanma.',no=['','Fazla ışık yaprağı yakar, sapı dipten inceltmez.','Koyu besin yaprak ucunu kurutur.']),
  dict(z='Tepsi 2',b='Sap **uzun ve beyazımsı**, iki küçük yaprak tepede. Işık günde 14 saat açık ama lamba tepsiden 80 santim yukarıda.',a=dict(a=hd(240,s=0.95,b=0.45,uzun=1,yc='#b5cf7a')),o=['Lamba çok uzakta','Işık süresi çok uzun','Sıcaklık çok düşük'],ex='Süre doğru ama **şiddet** yetmiyor. Lambayı 20–30 santime indir. Uzamış domatesi derin dikebilirsin; marulu yeniden ekmek daha hızlıdır.',no=['','14 saat fide için uygundur.','Soğukta fide uzamaz, yerinde sayar.']),
  dict(z='Tepsi 3',b='İki haftalık marul fidesinin alt yaprakları **soluk**. Yalnız musluk suyu verilmiş.',a=dict(a=yp(150,140,'saglam','olması gereken'),b=yp(330,140,'soluk','senin fiden')),o=['Tohumun yemeği bitmiş','Su çok sertmiş','Küp mantarlanmış'],ex='Tohumdaki yedek ilk gerçek yaprağa kadar yeter. O günden sonra **hafif besin** şart.',no=['','Sert su pH’ı oynatır; alt yaprak solması açlıktır.','Mantar sapı devirirdi.'])]),
 S('Haftada **4 marul** yiyorsunuz. Fide 2 hafta, büyüme 4 hafta sürüyor. Hiç bitmeyen bir düzen için aynı anda sistemde kaç bitki olur?'.replace('**',''),['8 fide, 16 büyüyen','4 fide, 4 büyüyen','4 fide, 16 büyüyen'],'Her hafta 4 yeni tohum: fide yerinde 2 haftalık (8), büyütme yerinde 4 haftalık (16) bitki bulunur. Yerini **haftalık tüketimden** hesapla.'),tag='Yap')

balkon=D('balkon','Balkonunu tanı',10,
 A('Güneşi say, tahmin etme',
  T('Güneşli bir günde balkonuna **üç kez** bak: sabah 9, öğlen 13, akşam 17. Güneş doğrudan kaç saat vuruyor, yaz.',a=ob('balkon',240,250,s=1.1,gun=1)),
  T('**Güney** cephe 6 saat ve üstü: domates, biber, çilek. **Doğu ya da batı** 3–5 saat: marul, fesleğen, maydanoz. **Kuzey**: nane, roka ve lamba.',yeni=1,a=ob('cubuk',100,230,h=170,w=90,c='#f2b632',d='6+ saat',t='güney'),b=ob('cubuk',240,230,h=100,w=90,c='#f2cf7a',d='3–5',t='doğu, batı'),c=ob('cubuk',380,230,h=30,w=90,c='#b8c4cc',d='0–2',t='kuzey')),
  T('Kışın gün kısalır, güneş alçalır. Yazın dolup taşan balkon ocakta **üçte bire** düşebilir. Kışın yapraklı bitki, yazın meyve düşün.',yeni=1,a=ob('cubuk',150,230,h=170,w=100,c='#f2b632',t='temmuz'),b=ob('cubuk',330,230,h=52,w=100,c='#f2cf7a',t='ocak'))),
 A('Işığın birimi: mol',
  T('Bitkinin bir günde aldığı ışığa **günlük ışık toplamı** denir, birimi moldür. Marul **12–17**, domates **20–30** ister.',a=ob('cubuk',120,230,h=80,w=80,c='#7ab08a',d='12–17',t='marul'),b=ob('cubuk',250,230,h=100,w=80,c='#c98a8a',d='17–20',t='çilek'),c=ob('cubuk',380,230,h=150,w=80,c='#d98a5a',d='20–30',t='domates')),
  T('Lambanın kutusunda **PPFD** yazıyorsa hesabı kolaydır: PPFD × saat × 0,0036. 200 PPFD, 14 saat: yaklaşık **10 mol**. Lümen yazan kutu bitki için bir şey söylemez.',yeni=1,k=kt(240,130,'200 × 14 × 0,0036 ≈ 10 mol',360,64,'#fff1cc',z1=20))),
 dict(t='ttisik',h='Kış marulu için lamba ayarla',b='Ocak, doğuya bakan camın önü: güneşten günde **4 mol** geliyor. Yarım metrekarelik rafta marul için toplamı **12–17 mol** yap. Ayda en çok **16 kWh**, en az 6 saat karanlık.',gunes=4,dli=[12,17],bitki='marul',kwh=16,kar=6,ex='Güç ile süre birbirinin yerini tutar. Uzun ve yumuşak ışık yaprağı daha az yorar; ama bitkiye gece de lazımdır.'),
 A('Ağırlık, rüzgâr, komşu',
  T('Bir litre su **bir kilo**. 60 litrelik tank, kovalar ve sen: balkonun aynı köşesinde 200 kilo birikebilir. Ağırlığı **duvar dibine** ve boydan boya yay.',a=ob('balkon',240,250,s=1.1),y=yazi(240,30,'60 L su = 60 kg',20,KR)),
  T('Eski ya da çatlağı olan balkonda büyük tank kurma. Emin değilsen bir **inşaat mühendisine** sor; bu soru bir maruldan önemlidir.',y=dict(t='şüphe varsa önce sor')),
  T('Üst katlarda asıl düşman **rüzgâr**: yaprağı kurutur, uzun domatesi devirir. Korkuluğa file ger, saksıyı **bağla**; aşağıdan insan geçiyor.',a=dict(ruz=1),y=dict(t='rüzgâr kurutur ve devirir')),
  T('Priz dışarıdaysa kapaklı ve **kaçak akım rölesine** bağlı olsun. Taşan su komşunun balkonuna iner: altına tepsi koy.',a=dict(ruz=0),y=dict(t='su ve elektrik ayrı dursun'))),
 dict(t='tani',h='Hangi balkona ne?',tur=[
  dict(z='7. kat, güney',b='Günde 7 saat güneş, sert rüzgâr. Ev sahibi **domates** hayal ediyor.',a=dict(a=ob('balkon',240,250,gun=1,ruz=1)),o=['Bodur domates, file ve bağ','Boylu sırık domates, iplerle','Yalnız marul, rüzgâr az vurur'],ex='Işık domatese yeter. Rüzgâr yüzünden **bodur** çeşit, ağır saksı ve file gerekir. İki metrelik sırık domates yelken gibi çalışır.',no=['','İki metrelik bitki rüzgârda devrilir.','Marul yaz güneşinde burada tohuma kaçar.']),
  dict(z='2. kat, kuzey',b='Doğrudan güneş yok. Lamba istemiyorlar.',a=dict(a=ob('balkon',240,250)),o=['Nane ve roka, sabırla','Çilek ve biber','Hiçbir şey yetişmez'],ex='Gölgede yavaş büyüyen **yapraklılar** yaşar. Meyve ise ışıkla yapılır; kuzeyde çiçek açsa da tutmaz.',no=['','Meyve için ışık çok az.','Nane gölgeye dayanır.']),
  dict(z='Zemin, güneybatı',b='Temmuz. Koyu renk 5 litrelik kavanozlar öğleden sonra güneşin altında. Marullar **öğlen pörsüyor**.',a=dict(a=ob('balkon',240,250,gun=1)),o=['Kökler ısınıyor','Besin çok zayıf','Işık yetersiz'],ex='Küçük ve koyu kap güneşte **35 dereceyi** geçer; sıcak suda oksijen kalmaz. Kabı beyaza sar, gölgeye al, daha **büyük** kap kullan.',no=['','Açlık öğlen gelip akşam geçmez.','Tam tersine çok güneş var.'])]),tag='Yap')

boru=D('boru','Boru sistemi kur',11,
 A('İnce bir su perdesi',
  T('Hafif eğik bir oluğun dibinden **film gibi ince** su akar. Kökün altı suda, üstü havada kalır. Adı NFT, yani besin filmi.',a=bor(ad=1,eg=0.6)),
  T('Eğim yüz santimde **1–4 santim**. Daha azı göl yapar, daha çoğunda su kökü yalayıp geçer.',a=dict(eg=0.15,gol=60,t='eğim az: göl')),
  T('Oluk en çok **7–9 metre** olsun. Baştaki bitki besini ve oksijeni alır, sondakine yorgun su kalır.',a=dict(eg=0.6,gol=0,t='')),
  T('Oluk başına dakikada **1–2 litre** su yeter. Yuvarlak boruda su ortada derinleşir, kökler dipte yumak olur; **düz tabanlı** oluk daha iyidir.',a=dict(t='düz tabanlı oluk')),
  G('Gerçeği: bir işçi oluklardaki deliklere fide yerleştiriyor. Oluklar alçak olduğu için çömelerek çalışıyor; seninki **bel hizasında** olsun.','top-nft')),
 dict(t='isle',h='Dört metrelik oluğu kur',b='Parçalar yerde: oluk, depo, dalgıç pompa, hortum, fideler. **Doğru sırayla** kur.',a=dict(a=bor(n=0,ak=0,eg=0)),**{'is':[
  dict(t='Oluğu dört metrede 8 cm eğimle sabitle',ok='Yüz santimde 2 santim: göl yapmadan akar.',a=dict(a=dict(eg=0.6,t='eğim tamam'))),
  dict(t='Depoyu alçak uca koy, kapağını kapat',ok='Su kendi ağırlığıyla depoya döner. Kapak ışığı keser.',er='Oluğun alçak ucu belli olmadan depo yerini bulamaz.',a=dict(a=dict(t='depo alçak uçta'))),
  dict(t='Pompayı ve hortumu bağla',ok='Pompa suyu yüksek uca basar.',er='Pompanın duracağı depo henüz yerinde değil.',a=dict(a=dict(t='hortum bağlandı'))),
  dict(t='Yalnız suyla bir gün çalıştır',ok='Kaçak ve göl şimdi görünür; fide varken onarmak zordur.',er='Suyu yürütecek düzen daha tamam değil.',a=dict(a=dict(ak=1,t='sızıntı denemesi'))),
  dict(t='Besini ve pH’ı ayarla',ok='EC 1,2, pH 5,8. Depo küçükse her gün ölç; az su çabuk değişir.',er='Önce kaçak denemesi. Yoksa besinli su yere akar.',a=dict(a=dict(t='EC 1,2 · pH 5,8'))),
  dict(t='Köklü fideleri yerleştir',ok='Kök filme değiyor. İlk günler akış kesintisiz olsun.',er='Düzen denenmeden bitki konmaz.',a=dict(a=dict(n=5,t='hazır')))]},ex='Kuruluş bir öğleden sonra sürer. En çok unutulan adım susuz değil, **bitkisiz** denemedir.'),
 dict(t='tani',h='Olukta arıza',tur=[
  dict(z='Sabah',b='Yalnız **ortadaki** iki marul sararıyor, kökleri kahverengi. Oluk oraya doğru hafif bel vermiş.',a=dict(a=bor(eg=0.3,gol=-10)),o=['Çukurda su birikiyor','Besin baştakilere gidiyor','Pompa fazla güçlü'],ex='Durgun su **oksijensizdir**. Oluğun altına bir destek daha koy; her metrede bir ayak bel vermeyi önler.',no=['','Öyle olsa en sondakiler sararırdı.','Güçlü akış göl yapmaz.']),
  dict(z='Öğlen',b='Bütün marullar **aynı anda** pörsüdü. Oluk kupkuru, pompadan ses geliyor.',a=dict(a=bor(ak=0,sol=1,eg=0.6)),o=['Hortum ya da süzgeç tıkanmış','Elektrik kesilmiş','Besin çok koyu'],ex='Pompa dönüyor ama su gelmiyor: girişte **yosun ya da kök**. Süzgeci haftada bir yıka. Sıcak günde olukta kökler bir saatte kurur.',no=['','Pompanın sesi geliyor; elektrik var.','Koyu besin oluğu kurutmaz.']),
  dict(z='Üçüncü hafta',b='Sondaki bitkiler baştakilerden **küçük**. Oluk 14 metre.',a=dict(a=bor(eg=0.6,n=5)),o=['Oluk çok uzun','Eğim çok fazla','Lamba başa yakın'],ex='Suyun oksijeni ve azotu yolda tükenir. 14 metreyi **iki** 7 metreye böl, ikisini de ayrı besle.',no=['','Fazla eğim hepsini birden etkiler.','Soruda ışık farkı yok; tek fark uzaklık.'])]),
 S('Sıcak bir yaz günü, apartmanda elektrik kesildi. Oluktaki 20 marulu kurtaracak en ucuz hazırlık hangisi?',['Şarjlı akvaryum pompası ve kısa hortum','Depoya fazladan besin koymak','Oluğun eğimini artırmak'],'Kökler havada; tek ihtiyaç **suyun yürümesi**. Pompan yoksa bir bardakla saatte iki kez üstten su dökmek de iş görür.'),tag='Yap')

kova=D('kova','Balkonda domates, biber, çilek',11,
 A('Meyve başka bir iş',
  T('Marul 6 haftada biter. Domates aylarca yaşar, ağırdır ve çok su içer. Ona **su tankı** değil, içi dolu bir **kova** yakışır.',a=ob('kutu',150,215,w=110,h=80,t='kova',c='#c9a07a',z1=20),d=dom(150,176,boy=0.8,sal=3,ren=0.7)),
  T('Kovanın içi: yarı **perlit**, yarı **kokopit**. Perlit beyaz, hafif bir taştır; **hava** tutar. Kokopit hindistan cevizi lifidir; **su** tutar.',p=kt(360,90,'perlit: hava',170,54,'#f5f5f0'),k=kt(360,160,'kokopit: su',170,54,'#c9a07a')),
  T('Bitki başına **15 litre** kova. Altına delik, deliğin altına tepsi. Kokopit bazen tuzludur; ilk doldurmadan önce bol suyla yıka.',p=None,k=None,y=yazi(360,130,'bitki başına\n15 litre',22,MV))),
 A('Suyu nasıl veririm?',
  T('Besinli suyu üstten ver. Verdiğinin **beşte biri** alttan aksın. O akan su, birikmiş tuzu da götürür. Adı **drenaj**.',a=tor(n=2,dam=1,dr=0.4),y=yazi(420,150,'%20',20,MV)),
  T('Tepsideki suyu geri dökme: tuzu yüksektir. Çiçeklere ver ya da dök. Tepside su **bekletme**; kök boğulur, sinek ürer.',y=dict(t='geri dökme',c=KR)),
  T('Yazın iki üç kez, serin günde bir kez. Emin değilsen kovayı **kaldır**: hafifse susamıştır.',yeni=1,k=ob('kutu',240,190,w=110,h=80,t='kova',c='#c9a07a',z1=20),o=ok(240,140,240,70,'hafif mi?',w=6,tx=70))),
 A('Arı yoksa sen varsın',
  T('Domates çiçeğinin erkeği de dişisi de içindedir; polenin düşmesi için **titremesi** gerekir. Tarlada bunu rüzgâr ve yaban arısı yapar.',a=boc(150,120,'ari','yaban arısı',an='salla'),d=dom(340,240,sal=2,ren=0.1)),
  T('Kapalı balkonda öğlen, çiçek sapına **elektrikli diş fırçasını** iki saniye değdir. Haftada üç kez yeter. Biberde hafifçe silkelemek de olur.',a=yazi(150,140,'🪥',54),),
  T('Gövdeyle yaprak arasından çıkan sürgüne **koltuk** denir. Sırık domateste koparılır, yoksa bitki ormana döner. **Bodur** çeşitte bırakılır; meyvesi oradadır.',yeni=1,d=dom(240,250,sal=2,ren=0.4,boy=1.1),o=ok(380,120,262,150,'koltuk',c=KR,tx=78,ty=-12)),
  T('Çileği dikerken ortadaki **taç** açıkta kalsın. Gömülürse çürür. İlk çiçekleri kopar ki bitki önce kök yapsın.',yeni=1,k=ob('kutu',240,200,w=160,h=70,t='',c='#c9a07a'),y=yazi(240,150,'🍓',46),o=ok(370,110,270,158,'taç dışarıda',c=YS,tx=70,ty=-24))),
 dict(t='tani',h='Kovadaki domates neden böyle?',tur=[
  dict(z='Meyve',b='Domateslerin **altı siyah ve çökük**. Yapraklar sağlam. Hafta sonu yoktun, sonra bolca suladın.',g='top-burun',o=['Sulama düzensiz','Mantar bulaşmış','Demir eksik'],ex='Adı **çiçek burnu çürüklüğü**. Mikrop değil; meyvenin ucuna kalsiyum yetişmemiş. Kalsiyum suyla taşınır, su kesilince yolda kalır. Düzenli sula, bozuk meyveyi kopar.',no=['','Mantar rastgele leke yapar, hep dipten başlamaz.','Demir yeni yaprağı sarartır, meyveyi değil.']),
  dict(z='Çiçek',b='Bitki gür, çiçek çok ama **meyve bağlamıyor**. Balkon camla kapalı, öğlen 36 derece.',a=dict(d=dom(240,250,sal=0,boy=1.2)),o=['Sıcakta polen işlemiyor','Azot çok az','Kova çok büyük'],ex='32 derecenin üstünde polen kısırlaşır; kapalı balkonda titreten de yoktur. Camı aç, gölgele, sabah serinliğinde çiçeği titret.',no=['','Bitki gür; azot az olsa cılız kalırdı.','Büyük kova meyveyi engellemez.']),
  dict(z='Yaprak',b='Yaprak kenarları kuru, drenaj suyu EC **5,8**. Verdiğin su 2,2.',a=dict(a=tor(n=2,dr=0.15,yc='#8fa05a')),o=['Kovada tuz birikmiş','Besin yetersiz','pH çok düşük'],ex='Az drenajla sulayınca bitki suyu içer, tuz kalır. Bir kez **bol düz suya yakın** (EC 1) çözeltiyle yıka, sonra drenajı %20–30’da tut.',no=['','Çıkan su girenin iki katından koyu; besin fazla.','Kenar kuruması ve EC tuzu gösteriyor.'])]),
 S('Dört kişilik aile, güney balkon, 6 kova. Yazın salata için ne ekersin?',['4 bodur domates, 2 biber','6 sırık domates','3 kabak, 3 karpuz'],'Bodur domates balkona sığar, ipe ve sürekli budamaya ihtiyaç duymaz. Kabak ve karpuzun **bir** bitkisi balkonu kaplar.'),tag='Yap')

evbakim=D('evbakim','Haftada yarım saat',9,
 A('Küçük bir takvim',
  T('**Her gün**, on saniye: su var mı, pompa çalışıyor mu, yaprak dik mi?',k1=kt(90,120,'her gün\nbak',130,76,'#d9f0dd')),
  T('**Üç günde bir**: EC ile pH. **Haftada bir**: süzgeci yıka, yaprakların **altına** bak.',k2=kt(240,120,'3 günde bir\nölç',140,76,'#cfe6f5'),k3=kt(390,120,'haftada bir\ntemizle',130,76,'#f2d9a8')),
  T('pH aletinin ucu bir **camdır** ve kurursa bozulur. Kapağında saklama sıvısı olsun, ayda bir pH 7 ve pH 4 sıvısıyla **ayarla**. Yanlış ölçen alet, aletsizlikten kötüdür.',yeni=1,a=ob('beher',150,225,dol=0.7,c='#a9d8a0',t='pH 7'),b=ob('beher',330,225,dol=0.7,c='#f0a8a0',t='pH 4'))),
 dict(t='tani',h='Yaprağın altındaki kim?',tur=[
  dict(z='Fesleğen',b='Genç uçlarda kümelenmiş **yeşil, yavaş** böcekler, yaprak yapış yapış. İkisini kumaşın üstüne alıp yakından baktın.',g='top-biti',o=['Yaprak biti','Beyaz sinek','Kırmızı örümcek'],ex='Önce suyla yıka. Kalanına yarım litre suya bir çay kaşığı **sıvı arap sabunu**; akşam sık, sabah durula. Üç dört günde bir tekrar et.',no=['','Beyaz sinek dokununca uçuşur.','O böcek gözle zor görünür ve ağ örer.']),
  dict(z='Domates',b='Bitkiye dokununca **beyaz bir bulut** kalkıp yeniden konuyor.',g='top-sinek',o=['Beyaz sinek','Yaprak biti','Küf sporu'],ex='**Sarı yapışkan tuzak** hem yakalar hem sayar. Yumurtalar yaprak altındadır; sabunlu su oraya değmeli.',no=['','Yaprak bitinin çoğu kanatsızdır, uçuşmaz.','Küf konup kalkmaz.']),
  dict(z='Çilek',b='Yaprakta iğne ucu gibi **sarı noktalar**, uçlarda ince ağ. Balkon sıcak ve kuru.',a=dict(a=boc(240,140,'akar',s=1.6)),o=['Kırmızı örümcek','Trips','Demir eksikliği'],ex='Kuru sıcağı sever. Yaprak altını **ıslat**, havayı nemlendir, çok tutulmuş yaprağı kopar. Böcek değil akardır; böcek ilacı çoğu kez etkilemez.',no=['','Trips gümüşi çizik ve siyah nokta bırakır, ağ örmez.','Eksiklik ağ örmez.'])]),
 A('Sofraya giden yol',
  T('Toprak yok diye **mikrop yok** demek değildir. Tanka elini, tabağına yaprağı sokuyorsun. Elini yıka, evcil hayvanı uzak tut, yaprağı yine yıka.',a=yazi(130,150,'🧼',50),b=yazi(240,150,'🥬',50),c=yazi(350,150,'🍽️',50)),
  T('Her sezon sonunda düzeni boşalt, ovala, sulandırılmış **çamaşır suyuyla** sil, durula ve kurut. Çamaşır suyunu asit ya da pH düşürücüyle **asla** karıştırma: zehirli gaz çıkar.',yeni=1,k1=kt(130,120,'çamaşır suyu',170,60,'#eaf1fb'),k2=kt(350,120,'pH düşürücü',170,60,'#f8ded8'),x=yazi(240,132,'✕',34,KR),y=yazi(240,215,'karışırsa klor gazı',20,KR)),
  T('Besin ve asit şişelerini çocuğun ulaşamayacağı yerde, **etiketli** sakla. Asidi suya ekle, suyu aside değil.',yeni=1,a=ob('beher',330,235,dol=0.7,c='#cfe6f5',s=1.2,t='su'),o=ok(190,80,300,130,'asit',c=KR,tx=-72,ty=-22),y=yazi(130,220,'asit → suya',20,YS))),
 karar('Üç haftalık tatil',
  dict(z='Gitmeden bir hafta önce',b='Balkonda 6 marul, 2 domates var. Dönüş 21 gün sonra. Marullar neredeyse hazır.',a=dict(a=ob('balkon',240,250,gun=1)),
   o=[['Marulu topla, yalnız domatesi bırak','Az bitki, az risk. Marul zaten beklese acılaşacaktı.'],['Hepsini bırak, tankı ağzına kadar doldur','Marullar üç haftada tohuma kaçtı, suyu da domateslerden önce içti.']]),
  dict(z='Domatesler',b='İki domates sıcak günde 4 litreye yakın su içiyor. Komşun yardım edebilir ama anlamıyor.',a=dict(a=dict(kap=0),d=dom(240,240,sal=3,ren=0.7,boy=0.9)),
   o=[['Şişelere günlük su hazırla, numarala','“Her sabah bir şişe.” Komşu hiçbir şey ölçmedi, domatesler yaşadı.','son','Sade tarif kazandı'],['EC ve pH ölçmeyi öğret','İkinci gün aleti yanlış okudu, dört ölçü asit koydu.','son','Fazla bilgi']]),
  ex='Başkasına bırakılacak düzen **tek cümleyle** anlatılmalı.'),tag='Yap')

arazi=D('arazi','Araziye çıkmadan: su, yer, izin',11,
 A('Önce suyu tahlil ettir',
  T('Evde musluk suyuyla başladın. Arazide **kuyu** var ve içinde ne olduğunu kimse bilmiyor. Sera kurmadan önce suyu laboratuvara yolla.',gg=gok(),z=zem(),k=kisi(110,240,t='sen',**CIFT),w=ob('beher',330,238,dol=0.7,c='#bfe0ea',t='kuyu suyu')),
  T('Dört sayı iste: **EC**, **pH**, **bikarbonat**, **sodyum**. EC 0,5’in altı çok iyi. 1’in üstünde besine az yer kalır.',yeni=1,a=ob('cubuk',110,230,h=40,w=70,c='#5f9f68',d='0,3',t='yağmur'),b=ob('cubuk',240,230,h=70,w=70,c='#d9a62c',d='0,8',t='orta kuyu'),c=ob('cubuk',370,230,h=160,w=70,c='#c8372d',d='1,9',t='tuzlu kuyu')),
  T('**Bikarbonat** suyun inadıdır: pH’ı sürekli yukarı iter. Asitle kırılır. **Sodyum** ise hiçbir şeyle kırılmaz; ya az olmalı ya arıtılmalı.',yeni=1,k1=kt(130,120,'bikarbonat\nasitle azalır',190,80,'#d9f0dd'),k2=kt(350,120,'sodyum\nkalır',190,80,'#f8ded8'))),
 dict(t='tani',h='Üç kuyu, üç karar',sabit=1,tur=[
  dict(z='Kuyu A',b='EC **0,5** · pH 7,6 · bikarbonat orta · sodyum düşük.',a=dict(a=ob('beher',240,235,dol=0.7,c='#bfe0ea',s=1.3)),o=['Asitle kullanırım','Yağmur suyuyla karıştırırım','Bu suyla başlamam'],d=0,ex='İyi su. Asit bikarbonatı kırar, pH iner.'),
  dict(z='Kuyu B',b='EC **1,1** · pH 7,4 · sodyum sınırda (3 mmol/L).',a=dict(a=ob('beher',240,235,dol=0.7,c='#cfdca8',s=1.3)),o=['Asitle kullanırım','Yağmur suyuyla karıştırırım','Bu suyla başlamam'],d=1,ex='Çatıdan toplanan **yağmur suyu** neredeyse saftır. Yarı yarıya karışım sodyumu yarıya indirir. 500 m² çatıya düşen 100 mm yağmur **50 ton** su demektir.'),
  dict(z='Kuyu C',b='EC **2,8** · sodyum ve klor çok yüksek. Denize 400 metre.',a=dict(a=ob('beher',240,235,dol=0.7,c='#d8c08a',s=1.3)),o=['Asitle kullanırım','Yağmur suyuyla karıştırırım','Bu suyla başlamam'],d=2,ex='Besin koymadan marul sınırını aşıyor. **Ters ozmoz** cihazı arıtır, ama ilk masraf ve atık suyu hesaba katmadan başlanmaz.')]),
 A('Tuzlu suyu arıtmak',
  G('Ters ozmoz cihazı suyu çok ince bir zardan **basınçla** geçirir; tuz geride kalır. Karşılığında suyun bir bölümü tuzlu atık olur, pompa da elektrik yakar.','top-ozmoz'),
  T('Küçük arazide önce ucuzunu dene: **oluk ve yağmur deposu**. Arıtma, başka çare kalmayınca alınır.',gg=gok(),z=zem(),s=ser(180,240,tip='tunel'),o=ok(300,120,392,170,'yağmur',c=MV,tx=20,ty=-14),d=ob('kutu',420,206,w=80,h=66,t='depo',c='#5b656c',tc='#ffffff',z1=18))),
 A('Yerin beş sorusu',
  T('**Güneş**: kışın öğlen gölge düşüyor mu? **Rüzgâr**: hâkim yön nereden? Tepe değil, rüzgârı kırılmış düzlük.',gg=gok(),z=zem(),s=ser(240,240,tip='tunel'),g=ob('daire',420,50,w=22,c='#ffc93c')),
  T('**Su**: sıcak yaz gününde domates metrekareye **5–7 litre** içer. 500 m² için günde 3 tonu aşkın. Kuyun kesilirse diye en az **iki üç günlük** depo.',d=ob('kutu',420,200,w=80,h=70,t='depo',c='#5b656c',tc='#ffffff',z1=18)),
  T('**Elektrik**: pompa durursa torbadaki bitki yarım gün, oluktaki marul bir saat dayanır. **Yol**: ürünü taşıyan araç kışın kapına gelebiliyor mu?',y=yazi(240,40,'elektrik ve yol',20,TR)),
  T('**Drenaj suyu**: damladan artan tuzlu suyu dereye verme. Meyve ağacına, çime ya da yeniden kullanmaya ayır.',y=dict(t='artan su nereye?'))),
 A('Kâğıt işi',
  T('2024’te çıkan yönetmeliğe göre toplam **100 m² ve üstü** kapalı üretim alanı olanlar ilçe tarım müdürlüğüne kayıt yaptırıyor. Çiftçi belgesi ve üretici kayıt defteri isteniyor.',gg=gok('#dfe3df'),z=zem('#b9b4a6'),b=ob('belge',140,140,w=120,h=140,t='KAYIT',z1=18,muhur=1),k=kisi(330,240,t='sen',**CIFT)),
  T('Yapının izin durumu yere ve yapıya göre değişir. **Malzemeyi almadan önce** ilçe tarım müdürlüğüne ve belediyeye ya da il özel idaresine sor, cevabı yazılı al.',b=dict(t='İZİN')),
  T('Tarsim sera sigortası, faiz destekli kredi ve hibe çağrıları da oradan öğrenilir. Koşullar her yıl değişir; geçen yılın bilgisiyle **bütçe yapma**.',b=dict(t='DESTEK'))),
 S('600 m² tünelde yazın domates. Metrekareye günde 6 litre su, %25’i drenaj olarak akıyor ve bunu ayrı topluyorsun. Üç günlük depo en az kaç ton olmalı?',['11 ton','4 ton','2 ton'],'600 × 6 = 3.600 litre, yani 3,6 ton. Üç gün **10,8 ton**. Drenaj verilen suyun içindedir; ayrıca eklenmez.'),tag='Yap')

tunel=D('tunel','Tünel mi, sera mı?',11,
 A('Örtünün altında ne değişir?',
  T('Örtü güneşi içeri alır, ısıyı tutar, yağmuru ve rüzgârı keser. Mevsimin başına ve sonuna **haftalar** ekler.',gg=gok(),z=zem(),s=ser(240,240,tip='tunel',s=1.2)),
  T('**Yüksek tünel**: ucuz, kendin kurabilirsin, ama kapıları açık tutmak dışında havası değişmez. **Sera**: yan duvarı yüksek, çatısı açılır, askı ve otomasyon taşır.',yeni=1,gg=gok(),z=zem(),a=ser(120,240,tip='tunel',s=0.75,t='tünel'),b=ser(355,240,s=0.75,vent=0.7,t='sera')),
  G('Bir yüksek tünelin içi. Burada çilek toprağa dikilmiş; aynı yapının altına topraksız torba da dizilir.','top-tunel'),
  T('Wageningen’in ölçüsü: hava açıklığı **taban alanının en az %30’u** olmalı. 9 × 45 metrelik bir tünelin yalnız iki ucunu açmak ancak **%10** sağlar.',yeni=1,a=ob('cubuk',150,230,h=55,w=90,c='#c8372d',d='%10',t='iki uç açık'),b=ob('cubuk',330,230,h=165,w=90,c='#5f9f68',d='%30',t='gereken')),
  T('Çözüm: tünelin iki yanı boyunca plastiği yukarı **sarmak** ve tepeye açıklık vermek. Dışarısı 30 derece olduğunda kapalı tünel fırın olur.',yeni=1,gg=gok(),z=zem(),s=ser(240,240,tip='tunel',vent=1,s=1.2))),
 dict(t='ttiklim',h='Temmuz, öğleden sonra',b='Dışarısı **32 derece**, güneş tepede. İçeriyi **30 derecenin altında**, nem açığını 0,6–1,8 arasında tut.',dis=dict(T=32,RH=35,rad=850),sic=[22,30],acik=[0.6,1.8],isit=0,sol=[35,0,90,1],ex='**Nem açığı**, havanın bitkiden ne kadar su çektiğidir. Yalnız pencere açmak dışarıdan serin yapmaz. Önce gölge güneşi kesti, sonra hava ısıyı taşıdı, sis de buharlaşırken serinletti.'),
 A('Kurarken paranın gittiği yerler',
  T('**Temel ve rüzgâr**: tüneli kar değil çoğu kez rüzgâr söker. Ayaklar betona ya da derin çakılan kazığa, plastik iki yandan toprağa gömülür.',gg=gok(),z=zem(),s=ser(240,240,tip='tunel'),o=ok(30,120,100,160,'rüzgâr',w=6,c=MV,ty=-28)),
  T('**Kar**: ısıtmasız tünelde kar birikirse direk büker. Gece yağarsa kalk, içeriden süpürgeyle vurup düşür.',o=None,k=yazi(240,60,'❄ ❄ ❄',34,'#3f6f94')),
  T('**Örtü**: sera plastiği güneşte eskir, ışık geçirgenliği düşer; genelde **üç yılda bir** değişir. Her yıl yıka: kirli örtü ışığın üçte birine yakınını çalabilir.',k=None,y=yazi(240,60,'%1 fazla ışık ≈ %1 fazla ürün',19,YS)),
  T('**Böcek filesi**: pencereye takılır, beyaz sineği dışarıda tutar ama **havayı da keser**. File taktıysan açıklığı büyüt.',y=dict(t='file = daha geniş pencere',c=TR))),
 dict(t='tani',h='Teklifleri oku',tur=[
  dict(z='Teklif 1',b='“Tepesi 2,2 metre, daha ucuz.” **Sırık domates** yetiştireceksin.',a=dict(gg=gok(),z=zem(),s=ser(240,240,tip='tunel',s=0.8)),o=['Reddederim, alçak','Kabul, ısıtması kolay','Kabul, rüzgâr az tutar'],ex='Domates askıya çıkar. Ayrıca alçak seranın havası **çabuk ısınır**; yükseklik ısıya tampon olur. Domates için oluk altı en az 3–4 metre istenir.',no=['','Az hacim yazın hızla ısınır.','Rüzgâr için ayak sağlamlaştırılır, tavan alçaltılmaz.']),
  dict(z='Teklif 2',b='“Çatı penceresi pahalı; yerine iki büyük **vantilatör** koyalım.” Köyde yazın elektrik sık kesiliyor.',a=dict(gg=gok(),z=zem(),s=ser(240,240,s=0.95)),o=['Pencere isterim','Vantilatör yeter','İkisi de gereksiz'],ex='Pencere elektriksiz de çalışır. Yalnız vantilatöre güvenen kapalı serada kesinti **yirmi dakikada** bitkiyi haşlayabilir.',no=['','Kesintide sera nefessiz kalır.','Yazın havalandırmasız sera olmaz.']),
  dict(z='Teklif 3',b='“Aynı paraya **iki kat** alan, ama ısıtma yok.” Plan: yaz domatesi, kış marulu. İlin Antalya.',a=dict(gg=gok(),z=zem(),a=ser(120,240,tip='tunel',s=0.7),b=ser(350,240,tip='tunel',s=0.7)),o=['Uygun, plan buna göre','Hayır, kışın domates şart','Hayır, alan hep küçük olmalı'],ex='Marul **serin** ister, donmadıkça yaşar. Isıtmasız sera, ürün mevsime uydurulursa kazanır.',no=['','Kış domatesi ısıtma ister; planda yok.','Alan işçiliğe ve pazara göre seçilir.'])]),tag='Yap')

sulama=D('sulama','Torba, damla, drenaj',11,
 A('Toprağın yerine ne koyarız?',
  T('Kökü tutan, besin vermeyen maddeye **substrat** denir. En yaygını **kokopit** torbası: hafif, su tutar, ucuzdur.',a=tor(n=3,dam=1)),
  T('**Taş yünü** daha düzenlidir, her torbası aynıdır; ama hata affetmez ve atığı sorundur. **Perlit** yerlidir, çok hava tutar, sık sulama ister.',yeni=1,k1=kt(90,130,'kokopit\naffeder',140,80,'#c9a07a'),k2=kt(240,130,'taş yünü\ndüzgün',140,80,'#c9c4a8'),k3=kt(390,130,'perlit\nhavalı',140,80,'#f5f5f0')),
  G('**Perlit** yakından: ısıyla patlatılmış volkan camı, mısır patlağı gibi. Tanelerin arası hava, yüzeyi su tutar.','top-perlit'),
  T('Torbalar **%0,5 eğimli** oluğa dizilir ki artan su bir uçta toplansın. Üstü beyaz olur: ışığı geri verir, serin kalır, yosun tutmaz.',yeni=1,a=tor(n=3,dam=1,dr=0.5),o=ok(400,150,418,238,'drenaj',c=MV,tx=30,ty=-20)),
  G('Yeni dikilmiş bir sera: beyaz örtülü torbalar, her fidenin dibinde ince damla borusu, arada çalışma yolu.','top-sira')),
 A('Drenaj bir israf değil, bir gösterge',
  T('Metrekarede 2,5 domates, her birine bir **damlatıcı**: saatte 2 litre. Az ve sık verilir; yazın günde ondan çok kez.',a=tor(n=3,dam=1)),
  T('Verdiğinin **%15–30’u** alttan akmalı. Daha azsa torbada **tuz** birikir. Daha çoksa su ve gübre boşa gider.',a=dict(dr=0.45),y=yazi(420,150,'%15–30',19,YS)),
  T('Bitkiyi içiren ışıktır. Güneşin gün boyu bıraktığı enerji ölçülür; her birimi için metrekareye **2–3 mililitre** su verilir. Bulut gelirse sulama kendiliğinden azalır.',yeni=1,g=ob('daire',110,90,w=34,c='#ffc93c'),o=ok(160,110,260,150,'ışık',c=TR,ty=-16),k=kt(360,170,'su = ışık × 2–3 ml',210,60,'#cfe6f5'))),
 dict(t='ttsula',h='Beş gün, tek ayar',b='Hava her gün değişecek, sen değiştiremeyeceksin. Beş günün **hepsinde** drenajı %15–35 arasında tutan tek ayarı bul.',ex='Saat ayarı güneşlide aç, bulutluda boğulmuş bitki demek. Küçük bir **ışık ölçer** kendini bir sezonda çıkarır. Yoksa sabah havaya bakıp turu elle değiştirirsin.'),
 dict(t='tani',h='Sabah turu',tur=[
  dict(z='07.00',b='Güneş yeni doğdu. Torbalar gece boyunca hafiflemiş ama yaprakta hareket yok. İlk sulama **ne zaman**?',a=dict(a=tor(n=3)),o=['Güneşten bir iki saat sonra','Gece yarısı, hazır olsun','Öğlen, iyice kuruyunca'],ex='Bitki ışıkla içmeye başlar. Gece verilen su kökü **havasız** bırakır; geç verilen su sabah büyümesini kaçırır. Son sulama da gün batımından epey önce biter.',no=['','Gece bitki içmez, su torbada bekler.','Öğlene kadar bitki susuz çalışır.']),
  dict(z='Aynı sıra',b='Bir torbanın bitkisi pörsük, komşuları iyi. O torbadan **hiç drenaj yok**.',a=dict(a=tor(n=3,yc='#a9b86a',dr=0)),o=['Damlatıcısı tıkalı','EC çok düşük','Işık az geliyor'],ex='Tek bitki hastaysa önce **tek bitkinin** borusuna bak. Damlatıcıyı çıkar, bardağa akıt, komşusuyla karşılaştır. Hat başına süzgeç tıkanmanın çoğunu önler.',no=['','EC herkeste aynı; hepsi etkilenirdi.','Komşular aynı ışıkta.']),
  dict(z='Drenaj kabı',b='Verilen EC **2,4**, çıkan EC **4,9**. Drenaj payı %8.',a=dict(a=tor(n=3,dam=1,dr=0.12)),o=['Su az, tuz birikiyor','Besin çok zayıf','Her şey yolunda'],ex='Çıkan ile giren arasındaki fark **1–1,5’i** aşınca uyarıdır. Önce suyu artır, besini değil.',no=['','Çıkan su zaten çok koyu.','Drenaj %15’in altında, EC iki kat.'])]),
 S('Bugün drenaj %28, EC farkı 0,8. Yarın için hava raporu: sabahtan akşama kapalı. Işık ölçerin yok, turlar saatle dönüyor. Ne yaparsın?',['Tur sayısını düşürürüm','Aynen bırakırım','EC’yi düşürürüm'],'Bulutlu günde domates güneşlidekinin **üçte biri** kadar içer. Tur aynı kalırsa torba bataklığa döner, kök havasız kalır.'),tag='Yap')

iklim=D('iklim','Havayı okumak',11,
 A('Nem değil, nem açığı',
  T('Sıcak hava daha çok su taşır. O yüzden “nem %70” tek başına bir şey söylemez. Bitki için önemli olan, havanın **daha ne kadar su çekebileceği**: nem açığı.',a=ob('beher',140,230,dol=0.7,c='#9fd0ea',t='15 °C, %70'),b=ob('beher',340,230,dol=0.7,c='#9fd0ea',s=1.5,t='30 °C, %70'),y=yazi(240,40,'ikisi de %70, boş yerleri farklı',18,MV)),
  T('Birimi **kPa**. Çoğu sebze için **0,5–1,2** iyidir. Çok düşükse yaprak terleyemez, kalsiyum taşınmaz, mantar uyanır.',yeni=1,k=ob('kutu',240,110,w=400,h=44,t='',c='#ece7da'),m=ob('kutu',215,110,w=150,h=44,t='0,5–1,2',c='#9fd6a4',z1=20),a=yazi(85,170,'ıslak: mantar',17,MV),b=yazi(395,170,'kuru: susar',17,KR)),
  T('Çok yüksekse bitki kendini korumak için yapraktaki **gözenekleri** kapatır. Gözenek kapanınca karbondioksit de giremez; bitki büyümeyi durdurur.',yeni=1,a=yp(140,140,'saglam','açık gözenek'),b=yp(340,140,'soluk','kapandı'))),
 dict(t='ttiklim',h='Nisan, öğlen',b='Dışarısı 20 derece, güneşli. İçeriyi **20–26 derece**, nem açığını **0,5–1,2** yap.',dis=dict(T=20,RH=55,rad=650),sic=[20,26],acik=[0.5,1.2],isit=0,sol=[45,0,35,0],ex='Dışarısı serin ama kapalı sera yine de fırınlaşır. Baharda en sık hata, sabah kapalı unutulan penceredir.'),
 A('Sabahın tehlikeli saati',
  T('Gece yaprak soğur. Güneş doğunca hava hızla ısınır ve nemlenir, **meyve ile yaprak soğuk kalır**. Üstlerinde çiy oluşur.',gg=gok('#dfe4e6'),z=zem(),s=ser(240,240,buhar=1)),
  T('Su damlası, **kurşuni küfün** çimlenmesi için yeterlidir. Onu ilaçtan önce hava durdurur.',m=ob('daire',240,60,w=26,c='#8a8f86',t='küf',z1=15)),
  T('Yöntem ters gelir: soğuk sabahta aynı anda **biraz ısıt, biraz hava aç**. Isınan hava nemi alır, pencereden çıkar.',m=None,s=dict(buhar=0,isi=1,vent=0.4))),
 dict(t='ttiklim',h='Kasım sabahı, 07.30',b='Dışarısı 9 derece ve nemli. Yapraklar ıslanmak üzere. **16–21 derece**, nem açığı **0,4–1,1**.',dis=dict(T=9,RH=88,rad=60),sic=[16,21],acik=[0.4,1.1],sis=0,golge=0,sol=[5,40,0,0],ex='Isıtma nemi yok etmez; havanın **kapasitesini** büyütür. Hava da onu dışarı taşır. Isıtma pahalı olduğundan pencere yalnız parmak kadar açılır.'),
 dict(t='tani',h='Kayıt defterini oku',tur=[
  dict(z='Gece kaydı',b='22.00: 17 °C, %88 · 02.00: 13 °C, **%100** · 06.00: 12 °C, %100. Sabah alt yapraklar ıslak.',a=dict(gg=gok('#2c3448'),z=zem('#4a4a42'),s=ser(240,240,buhar=1)),o=['Gece ısı ve hava eksik','Gündüz ışık eksik','Sulama eksik'],ex='Hava soğudukça taşıyabileceği su azalır; dört saatte %88’den %100’e çıkar. Gece **14–16 derecenin** altına düşürmemek ve hafif hava bırakmak gerekir.',no=['','Kayıt geceye ait.','Yaprak zaten ıslak.']),
  dict(z='Öğlen kaydı',b='13.00: 29 °C, %35, nem açığı **2,6**. Domatesler öğlen pörsüyor, torbalar ıslak.',a=dict(gg=gok(),z=zem(),s=ser(240,240,yc='#a9b86a',vent=1)),o=['Hava fazla kuru','Torbalar susuz','Besin fazla zayıf'],ex='Su var ama yaprak kökün yetiştiğinden **hızlı** kaybediyor. Sis, gölge ya da yola su dökmek açığı düşürür. Daha çok sulamak kökü boğar.',no=['','Torbalar ıslak.','Açlık öğlen pörsütmez.'])]),tag='Yap')

domates=D('domates','Domatesi yönetmek',12,
 A('Askıdaki bitki',
  T('Serada domates **ipe** sarılarak yukarı çıkar. Tepeye varınca ip gevşetilir, gövde yana yatırılır; bir sezonda sekiz on metre uzar.',a=dom(140,250,boy=1.2,sal=4,ren=0.7),b=dom(330,250,boy=1.2,sal=4,ren=0.7)),
  T('Metrekareye **2,5 bitki**. Daha sık dikersen yaprak yaprağı gölgeler, hava dolaşmaz; ürün artmaz, hastalık artar.',y=yazi(240,30,'2,5 bitki / m²',20,TR)),
  T('Haftalık iş hep aynıdır: **koltuk** al, tepeyi ipe sar, kızarmaya başlayan salkımın altındaki **yaşlı yaprakları** topla.',y=dict(t='her hafta aynı sıra')),
  G('Aylar sonra: taş yününde, askıda domates. Alt yapraklar toplanmış, salkımlar açıkta, yerdeki beyaz örtü ışığı geri veriyor.','top-aski'),
  T('Salkımda çok meyve varsa **seyrelt**: dört beş iyi domates, sekiz cılızdan çok kazandırır.',yeni=1,a=dom(150,250,sal=2,ren=0.8,t='seyreltilmiş'),b=dom(330,250,sal=5,ren=0.2,t='hepsi kalmış'))),
 A('Bombus kovanı',
  T('Seraya küçük bir kovan **bombus arısı** konur. Çiçeği göğsüyle titretir, polen düşer. Bakanlık raporu dekara **1,5 kovan** hesaplıyor ve her ay yeniliyor.',a=boc(140,120,'ari','bombus',an='salla',s=1.3),d=dom(340,250,sal=2,ren=0.1)),
  G('Yakından bir bombus kraliçesi. Tüylü göğsü polen toplar. Bu tür Amerika’da, Avrupa ve Türkiye seralarında ise **Bombus terrestris** kullanılır.','top-ari'),
  T('Arı uğramış çiçeğin borusunda **kahverengi ısırık izi** kalır. Yürürken yirmi çiçeğe bak; izli olan yarının altındaysa kovan zayıftır.',y=yazi(240,30,'ısırık izi = tozlaştı',19,YS)),
  T('Arılar 30 derecenin üstünde çalışmaz. İlaç sıkılacaksa kovan akşamdan **kapatılıp dışarı** alınır; her ilacın arıya zararı etikette yazar.',y=dict(t='30 °C üstünde dinlenir',c=KR))),
 dict(t='isle',h='Pazartesi turu',b='Sabah 8, tek başına 200 m² domates. İşleri **doğru sırayla** yap.',a=dict(d=dom(150,250,boy=1.1,sal=3,ren=0.7,alt='#a9a85a'),k=kisi(330,250,t='sen',**CIFT)),**{'is':[
  dict(t='Temiz önlük giy, bıçağı dezenfekte et',ok='Domates virüsleri elle ve bıçakla taşınır. Her seradan önce.',a=dict(y=yazi(330,70,'🧼',40))),
  dict(t='Sağlam sıralardan başla, hastayı sona bırak',ok='Hastalığı sen taşımayacaksın.',er='Önce kendini ve bıçağını temizle.',a=dict(y=dict(t='1 → 2 → 3'))),
  dict(t='Koltukları kuru havada, küçükken kopar',ok='Küçük yara öğlene kadar kapanır.',er='Önce hangi sıradan başlayacağını belirle.',a=dict(y=dict(t='✂'))),
  dict(t='Alttaki yaşlı yaprakları topla',ok='Hava dolaşır, ışık meyveye iner. Haftada en çok iki üç yaprak.',er='Koltuk işi bitmeden yaprağa geçersen aynı bitkiyi iki kez dolaşırsın.',a=dict(d=dict(alt=''),y=dict(t='yaprak azaldı'))),
  dict(t='Artıkları torbayla dışarı çıkar',ok='Yerde kalan yaprak küfün ve sineğin yuvasıdır.',er='Daha artık oluşmadı.',a=dict(y=dict(t='🗑️')))]},ex='İyi seranın kokusu ve zemini temizdir. Turu haftanın **aynı günü** yap; bir hafta atlanan koltuk, dal olur.'),
 dict(t='tani',h='Bitki dengesini oku',tur=[
  dict(z='1. sıra',b='Gövde **çok kalın**, yapraklar içe kıvrık, tepe koyu yeşil. Çiçek az.',a=dict(d=dom(240,250,boy=1.2,sal=1,ren=0.1,yc='#1f6a2a')),o=['Fazla yaprağa çalışıyor','Meyveye çok yüklenmiş','Işığı yetmiyor'],ex='Bitki rahat: su ve azot bol. Biraz **zorla**: sulama aralığını aç, EC’yi hafif yükselt, gece gündüz farkını artır. Meyveye döner.',no=['','Meyve yükü gövdeyi inceltirdi.','Az ışıkta gövde ince kalır.']),
  dict(z='2. sıra',b='Tepe **ip gibi ince**, çiçekler küçük. Altta altı dolu salkım var.',a=dict(d=dom(240,250,boy=1.2,sal=5,ren=0.6,yc='#8fbf6a')),o=['Meyve yükü ağır','Azotu fazla','Suyu fazla'],ex='Bütün enerji meyveye gidiyor. Olgunları **hemen topla**, yeni salkımları üçe dörde seyrelt.',no=['','Fazla azot kalın gövde yapar.','Fazla su tepeyi ip gibi yapmaz.']),
  dict(z='3. sıra',b='Domatesler **çatlıyor**. Üç kapalı günün ardından güneş açtı, sulama aynı kaldı.',a=dict(d=dom(240,250,sal=3,ren=1)),o=['Meyve birden su almış','Kalsiyum eksik','Arı yetersiz'],ex='Kapalı günde torba doldu, güneşle basınç arttı; kabuk yetişemedi. Kapalı günde sulamayı kıs, olgunu bekletme.',no=['','Kalsiyum eksikliği meyvenin altını karartır.','Arı eksikliği meyveyi şekilsiz yapar.'])]),
 S('500 m² sera, haftada yalnız 20 saatin var. Metrekareye domates haftada 3 dakika, marul 1 dakika istiyor. Hangisi sığar?',['Yalnız marul sığar','İkisi de sığar','İkisi de sığmaz'],'Domates 500 × 3 = 1.500 dakika, yani **25 saat**. Marul 8 saat 20 dakika. Küçük işletmede ürünü çoğu kez toprak değil, **işçilik saati** seçer.'),tag='Yap')

hastalik=D('hastalik','İlaçtan önce',11,
 A('Dört duvar',
  T('Zararlıyı ilaçla kovalamak son çaredir. Önünde dört duvar var. Birincisi **temizlik**: kapıda ayak paspası, serada ot yok.',k1=kt(85,150,'temizlik',120,120,'#d9f0dd',z1=17)),
  T('İkincisi **engel**: pencerede böcek filesi, çift kapı. Üçüncüsü **tuzak**: sarı ve mavi yapışkan levhalar. Haftada bir say, yaz.',k2=kt(205,150,'engel',110,120,'#cfe6f5',z1=17),k3=kt(320,150,'tuzak',110,120,'#ffe89a',z1=17)),
  T('Dördüncüsü **dostlar**: zararlıyı yiyen böcekler satın alınıp salınır. İlaç, bunların yetmediği yerde ve **etikete uygun** kullanılır.',k4=kt(430,150,'dost',90,120,'#f2d9a8',z1=17))),
 A('Kim kimi yer?',
  T('**Kırmızı örümceği** yiyen bir akar var: Phytoseiulus. Armut biçimli, parlak turuncu ve avından **hızlı**. Av bitince kendisi de biter.',a=boc(140,130,'akar','zararlı'),o=ok(300,130,210,130),b=boc(360,130,'akar','avcı',c='#e0502a')),
  G('Gerçek av: Phytoseiulus bir kırmızı örümceği yakalamış. İkisi de **yarım milimetre** kadar; büyüteç taşımak bu yüzden işin parçası.','top-avci',[0.52,0.5,1.8]),
  T('**Beyaz sineğin** yavrusuna yumurtasını bırakan minik bir yaban arısı var: Encarsia. Kararan yavru, işin yürüdüğünü gösterir.',a=dict(tip='sinek',t='beyaz sinek'),b=dict(tip='ari',t='Encarsia (1 mm)',s=0.7)),
  T('**Yaprak bitini** uğur böceği ve yavruları yer. Dostu zararlı **azken** sal. Serayı kapladıysa yetişemezler.',a=dict(tip='biti',t='yaprak biti'),b=dict(tip='ugur',t='uğur böceği',s=1))),
 dict(t='tani',h='Teşhis turu',tur=[
  dict(z='Yaprak',b='Üst yüzde **un serpilmiş** gibi beyaz lekeler. Silince çıkıyor. Havalar ılık, gece nemli.',a=dict(a=yp(240,140,'saglam'),l1=ob('daire',222,120,w=12,c='#f4f4ee'),l2=ob('daire',262,150,w=14,c='#f4f4ee'),l3=ob('daire',236,170,w=9,c='#f4f4ee')),o=['Külleme','Kurşuni küf','Kireç lekesi'],ex='**Külleme** sık dikimi ve durgun havayı sever, yaprağın ıslak olmasını istemez. Hava dolaştır, tutulan yaprağı al; ruhsatlı **kükürt** eski ama etkili bir ilaçtır.',no=['','Kurşuni küf gri ve tüylüdür, çürütür.','Kireç silinince iz bırakır ve yayılmaz.']),
  dict(z='Sap',b='Budama yarasında **gri, tüylü** küf. Dokununca toz kalkıyor.',a=dict(d=dom(240,250,sal=2,ren=0.6),h=ob('daire',240,170,w=13,c='#8a8f86')),o=['Kurşuni küf','Külleme','Çökerten'],ex='**Botrytis** yaradan ve çiyden girer. Tutulan yeri sağlam dokuya kadar kes, poşete koy; tozunu serada savurma. Sabah nemini düşür.',no=['','Külleme beyaz ve kurudur.','Çökerten fideyi dipten devirir.']),
  dict(z='Domates yaprağı',b='İki zar arasında **geniş, saydam galeriler**; içinde küçük tırtıl ve siyah pislik.',a=dict(a=yp(240,140,'saglam'),l=ob('kutu',255,120,w=46,h=26,c='#e9e4c8',cc='#cfc79a')),o=['Domates güvesi','Trips','Beyaz sinek'],ex='**Tuta absoluta** birkaç haftada ürünün çoğunu bitirebilir. Dişi kokulu **feromon tuzağı** ilk kelebeği haber verir. File, tuzak, temizlik ve ruhsatlı biyolojik ilaç birlikte yürür.',no=['','Trips yüzeyi gümüşi çizer, galeri açmaz.','Beyaz sinek yaprak içine girmez.']),
  dict(z='Kök',b='Öğlen bitki pörsüyor, su bol. Kök **kahverengi**, dış kabuğu parmakta sıyrılıp içinden ip kalıyor.',a=dict(a=hd(240,s=1.1,kc='#7a4a22',yc='#a9b86a')),o=['Pythium kök çürüklüğü','Besin fazlalığı','Kalsiyum eksikliği'],ex='**Pythium** suyla yayılır ve havasız, ılık kökü sever. Hastayı çıkar, suyu serinlet ve havalandır, dönen suyu dezenfekte et.',no=['','Fazla besin kökü sıyrılır yapmaz.','Kalsiyum eksikliği meyve ve yaprak ucunda görünür.'])]),
 karar('Tuzakta yirmi sinek',
  dict(z='Pazartesi',b='Geçen hafta sarı tuzakta 3 beyaz sinek vardı, bugün **20**. Hasada 5 gün var, bombus kovanı içeride.',a=dict(gg=gok(),z=zem(),k=kisi(110,250,t='sen',**CIFT),t=ob('kutu',240,130,w=80,h=110,t='20',c='#ffe24a',z1=30),b=boc(380,120,'sinek')),
   o=[['Hangi sırada yoğun, ona bakarım','İki sıra kapıya yakın: file yırtılmış. Sorun bütün serada değilmiş.'],['Bütün serayı hemen ilaçlarım','Arılar öldü, salınan dost böcekler de. İki hafta sonra sinek daha çoktu.']]),
  dict(z='Kapı tarafı',b='Yaprak altları yumurta dolu. Bir ilaç seçmen gerekiyor. Etikette “hasattan önce son ilaçlama: **7 gün**” yazıyor.',a=dict(t=dict(t='7 gün')),
   o=[['Önce toplarım, sonra o iki sırayı ilaçlarım','Olgunlar temiz toplandı. Kovan akşam dışarı alındı, etikette yazan süre sonunda geri kondu.'],['Beş gün yeter, yağmurla akar','Hal girişinde **kalıntı** çıktı. Ürün imha edildi, isminiz listeye girdi.']]),
  dict(z='Ertesi hafta',b='Sinek azaldı. Defteri açtın.',a=dict(t=dict(t='6')),
   o=[['İlacı, dozu, tarihi, sırayı yazarım','Üretici kayıt defteri hem yasal zorunluluk hem seneye hatırlayacağın tek şey.','son','Kontrol sende'],['Aklımda, yazmaya gerek yok','Üç hafta sonra aynı etken maddeyi üst üste kullandın; sinek bağışıklık kazandı.','son','Aklın yetmedi']]),
  ex='Say, yerini bul, dar alanda ve etikete göre müdahale et, **yaz**. İlaç seçimini reçete yazan bir ziraat mühendisiyle yap.'),tag='Yap')

recete=D('recete','Kendi reçeteni yaz',14,
 A('Hazır şişeden çuvala',
  T('Evde A ve B şişesi aldın. Bin litrede fark küçüktü. Günde **on ton** su veren bir serada hazır şişe parayı bitirir; gübreyi **çuvalla** alıp kendin karıştırırsın.',a=ob('beher',110,235,dol=0.7,c='#e8a85a',t='şişe'),b=ob('cuval',330,235,s=1.4),bt=yazi(330,262,'çuval',16)),
  T('Reçete litrede kaç **miligram** besin olacağını söyler; buna ppm de denir. Cornell’in marul reçetesi: azot 150, fosfor 31, potasyum 210, kalsiyum 90, magnezyum 24.',yeni=1,a=ob('cubuk',70,230,h=105,w=60,c='#7ab08a',d='150',t='N'),b=ob('cubuk',155,230,h=22,w=60,c='#d9a62c',d='31',t='P'),c=ob('cubuk',240,230,h=147,w=60,c='#b07ab0',d='210',t='K'),e=ob('cubuk',325,230,h=63,w=60,c='#7a9ad0',d='90',t='Ca'),f=ob('cubuk',410,230,h=17,w=60,c='#c98a5a',d='24',t='Mg')),
  T('Domates daha çoğunu ister. Wageningen’in açık sistem reçetesi yaklaşık: azot **224**, fosfor **39**, potasyum **264**, kalsiyum **240**, magnezyum **36**.',a=dict(h=157,d='224'),b=dict(h=27,d='39'),c=dict(h=185,d='264'),e=dict(h=168,d='240'),f=dict(h=25,d='36'))),
 A('Beş çuval, beş görev',
  T('**Kalsiyum nitrat** kalsiyumun tek kaynağı; azotun da çoğunu getirir. Hesaba **ondan** başlanır.',a=ob('cuval',90,200,s=1.3),at=yazi(90,236,'kalsiyum nitrat',16)),
  T('**Monopotasyum fosfat** fosforun, **magnezyum sülfat** magnezyumun tek kaynağı. İkisi de reçeteyi başka yönde az bozar.',b=ob('cuval',240,200,s=1.3),bt=yazi(240,236,'MKP',16),c=ob('cuval',390,200,s=1.3),ct=yazi(390,236,'mag. sülfat',16)),
  T('Eksik kalan azotu **potasyum nitrat**, en son eksik kalan potasyumu **potasyum sülfat** kapatır. Sıra: Ca, P, Mg, N, K.',yeni=1,k1=kt(60,130,'Ca',74,54,'#cfe6f5'),k2=kt(150,130,'P',74,54,'#ffe89a'),k3=kt(240,130,'Mg',74,54,'#f2d9a8'),k4=kt(330,130,'N',74,54,'#d9f0dd'),k5=kt(420,130,'K',74,54,'#e8dcf2'),y=yazi(240,200,'tek kaynaklıdan çok kaynaklıya',18,GR))),
 dict(t='ttrecete',h='Domates, arıtılmış suyla',b='Suyun neredeyse saf. 1000 litre için beş gübreyi ayarla; beş çubuk da **yeşil bölgeye** girsin. Tek kaynaklı besinden başla.',hedef=dict(N=224,P=39,K=264,Ca=240,Mg=36),su={},sol=[1260,220,170,370,290],ex='Demir, mangan, bor, çinko, bakır ve molibden de gerekir ama **gramla** ölçülür; onlar hazır mikro karışım olarak eklenir. Kendin karıştırmaya kalkma.'),
 dict(t='ttrecete',h='Aynı domates, kuyu suyuyla',b='Kuyu litrede **80 mg kalsiyum**, **30 mg magnezyum** getiriyor; bikarbonatı kıran nitrik asit de **40 mg azot** ekledi (mavi kısım). Reçeteyi yeniden kur.',hedef=dict(N=224,P=39,K=264,Ca=240,Mg=36),su=dict(Ca=80,Mg=30,N=40),sol=[840,420,170,60,120],ex='Aynı bitki, bambaşka çuval listesi. İnternetten alınan reçete bu yüzden tutmaz: o reçete **başkasının suyuna** göre yazılmıştır.'),
 A('Yüz kat koyu iki tank',
  T('Her gün gübre tartılmaz. **100 kat koyu** iki stok hazırlanır; makine her litreye onardan 10 mililitre karıştırır.',a=ob('beher',130,235,dol=0.8,c='#e8a85a',s=1.2,t='A tankı'),b=ob('beher',350,235,dol=0.8,c='#7a9ad0',s=1.2,t='B tankı')),
  T('Kalsiyum **A’ya**. Fosfat ve sülfat **B’ye**. Bir araya gelirlerse alçı ve kalsiyum fosfat çöker, damlatıcılar tıkanır. Demir şelatı A’da daha rahattır.',a=dict(t='A: Ca, demir'),b=dict(t='B: P, S, Mg')),
  T('Asit üçüncü bir tankta, **C’de** durur. Koyu asit gözlük, eldiven ve önlük ister; her zaman **suya asit** eklenir.',a=dict(x=90),b=dict(x=240),c=ob('beher',390,235,dol=0.6,c='#f0b0a0',s=1.2,t='C: asit'))),
 dict(t='fmsort',q='Hangi tanka?',b='100 kat koyu stok hazırlıyorsun.',bins=[dict(k='a',n='A tankı'),dict(k='b',n='B tankı'),dict(k='c',n='C tankı')],items=[
  dict(i='🧂',t='Kalsiyum nitrat',a='a',ex='Kalsiyum, fosfat ve sülfattan uzak durmalı.',no='Kalsiyumun düşmanları hangi tanktaydı?'),
  dict(i='🧂',t='Magnezyum sülfat',a='b',ex='Sülfat kalsiyumla alçı yapar.',no='Adının sonuna bak: sülfat.'),
  dict(i='🧂',t='Monopotasyum fosfat',a='b',ex='Fosfat kalsiyumla çöker.',no='Fosfat, kalsiyumla buluşmamalı.'),
  dict(i='🔩',t='Demir şelatı',a='a',ex='Şelat, demiri çözünür tutan kılıftır; B’deki asit ve fosfat onu bozabilir.',no='Demiri fosfattan uzak tut.'),
  dict(i='🧪',t='Nitrik asit',a='c',ex='Asit ayrı tankta ve ayrı pompada. Böylece pH, besinden bağımsız ayarlanır.',no='pH’ı besinden ayrı yönetmek istersin.')]),
 S('Reçetede 1000 litre için 1.260 gram kalsiyum nitrat var. 100 kat koyu, 500 litrelik A tankına kaç kilo koyarsın?',['63 kg','126 kg','6,3 kg'],'500 litre stok, 50.000 litre sulama suyu demek: 50 × 1,26 = **63 kg**. Virgülü kaydıran sera, bütün gübreyi bir günde verir.'),tag='Yap')

drenaj=D('drenaj','Drenajı konuşturmak',12,
 A('Her sabah iki bardak',
  T('Bir bardak **damlatıcıdan**, bir bardak **drenajdan**. İkisinin EC’sini, pH’ını ve miktarını yan yana yaz. Profesyonel seranın nabzı budur.',a=tor(n=3,dam=1,dr=0.5),y=yazi(110,40,'giren',18,YS),y2=yazi(420,150,'çıkan',18,MV)),
  T('Domateste kök bölgesinde hedef: EC yaklaşık **2,7**, pH **6,2**. Çıkan su girenin 1–1,5 üstünde olabilir. Daha çoğu bir **hikâye** anlatır.',yeni=1,k1=kt(130,130,'giren\nEC 2,1',160,80,'#d9f0dd'),o=ok(215,130,262,130),k2=kt(350,130,'çıkan\nEC 2,7–3,5',170,80,'#cfe6f5')),
  T('Sayıya değil **gidişe** bak. Üç gün üst üste yükselen EC, bir kez yüksek çıkandan önemlidir.',yeni=1,a=ob('cubuk',120,230,h=80,w=60,c='#d9a62c',d='3,0',t='pzt'),b=ob('cubuk',220,230,h=105,w=60,c='#d98a2c',d='3,6',t='sal'),c=ob('cubuk',320,230,h=135,w=60,c='#c8372d',d='4,3',t='çar'))),
 dict(t='tani',h='Sabah raporları',tur=[
  dict(z='Rapor 1',b='Giren EC 2,2, çıkan **4,6**. Drenaj %9. Hava üç gündür güneşli.',a=dict(a=tor(n=3,dam=1,dr=0.12)),o=['Sulamayı artır','Reçeteyi koyulaştır','Asidi artır'],ex='Az su, çok ışık. Önce **miktar**: drenaj %25’e çıkınca tuz yıkanır, EC kendiliğinden iner.',no=['','Çıkan zaten iki kat koyu.','pH’tan söz yok.']),
  dict(z='Rapor 2',b='Giren EC 2,2, çıkan **1,7**. Drenaj %25. Bitkiler meyve dolu.',a=dict(a=tor(n=3,dam=1,dr=0.45,sal=4,ren=0.6)),o=['Besini koyulaştır','Sulamayı artır','Sulamayı kes'],ex='Çıkan su girenden **zayıf**: bitki sudan çok besin çekiyor. Meyve yükü arttı, reçeteyi yükselt.',no=['','Daha çok aynı su, aynı açlık.','Susuz bırakmak çözmez.']),
  dict(z='Rapor 3',b='Çıkan pH iki haftada 6,1’den **7,2’ye** çıktı. Yeni yapraklar sararıyor. Azotun hepsi nitrat.',a=dict(a=yp(240,140,'damar','yeni yaprak')),o=['Azotun küçük payını amonyuma çevir','Demiri iki katına çıkar','Drenajı azalt'],ex='Kök nitrat alırken pH’ı **yükseltir**, amonyum alırken **düşürür**. Azotun %5–10’u amonyum olunca denge gelir. Fazlası domateste zehirlidir.',no=['','Demir var, pH yüzünden alınamıyor.','pH’ı düzeltmez, tuzu artırır.']),
  dict(z='Rapor 4',b='Çıkan pH **4,8**, kök uçları kahverengi. Geçen hafta amonyum payı artırılmıştı.',a=dict(a=hd(240,s=1.05,kc='#8a5a2b')),o=['Amonyumu hemen azalt','Asidi artır','Besini kes'],ex='İlaç fazla geldi. pH 5’in altında kök zarar görür. Amonyumu **sıfırla**, birkaç gün pH 6 ile yıka, sonra küçük payla dön.',no=['','pH zaten çok düşük.','Bitki aç değil, kökü yanıyor.'])]),
 A('Bitkiyi yönlendirmek',
  T('Domates iki işten birine ağırlık verir: **yaprak** ya da **meyve**. Üretici dengeyi suyla ve iklimle iter.',a=dom(140,250,sal=1,yc='#1f6a2a',t='yaprağa çalışıyor'),b=dom(340,250,sal=5,ren=0.8,t='meyveye çalışıyor')),
  T('**Meyveye itmek** için: seyrek ama uzun sulama, biraz yüksek EC, gece gündüz sıcaklık farkı. Bitki “işler zorlaşıyor, tohum yap” der.',yeni=1,k1=kt(240,70,'meyveye it',220,50,'#f8ded8',z1=20),k2=kt(240,150,'seyrek su · EC ↑ · gece serin',380,54,'#fffdf6')),
  T('**Yaprağa itmek** için tersi: sık ve kısa sulama, düşük EC, ılık gece. Kararı her hafta aynı on bitkide **gövde kalınlığı ve boy** ölçerek ver.',k1=dict(t='yaprağa it',c='#d9f0dd'),k2=dict(t='sık su · EC ↓ · gece ılık'))),
 dict(t='tani',h='Ölçüm günü',tur=[
  dict(z='Kasım',b='Haftalık uzama 28 cm, gövde **ince**. Işık az, gece 18 derece.',a=dict(d=dom(240,250,boy=1.3,sal=2,ren=0.2,yc='#9cc46a')),o=['Geceyi serinlet','Geceyi ısıt','Suyu sıklaştır'],ex='Az ışıkta ılık gece, bitkiye kazanmadığını **harcatır**. Isıyı düşürmek hem bitkiyi güçlendirir hem yakıtı azaltır.',no=['','Daha çok uzar ve incelir.','Bu da yaprağa ve uzamaya iter.']),
  dict(z='Mayıs',b='Gövde çok kalın, tepe kıvrık, çiçek geç açıyor. Işık bol, sulama günde **30 kısa tur**.',a=dict(d=dom(240,250,sal=1,yc='#1f6a2a',boy=1.2)),o=['Turları azalt, uzat','Turları daha da sıklaştır','Geceyi ısıt'],ex='Bitki fazla rahat. Seyrek ve uzun sulama torbayı araya **kurutur**, çiçeği öne çeker.',no=['','Rahatlığı artırır.','Ilık gece yaprağa iter.'])]),
 S('Laboratuvardan drenaj tahlili geldi: EC tam hedefte ama potasyum yarıya inmiş, kalsiyum ve sülfat iki kat. EC neden uyarmadı?',['EC toplamı ölçer, içindekileri ayırmaz','EC aleti ayarsız kalmış','Potasyum iletken değildir'],'Kilodan insanın ne yediğini bilemezsin. Dönen suda her **iki haftada bir** laboratuvar tahlili bu yüzden zorunludur.'),tag='Yap')

kapali=D('kapali','Suyu geri kazanmak',12,
 A('Akan para',
  T('Açık sistemde verilen suyun dörtte biri, içindeki gübreyle birlikte **dışarı** akar. Bir dekarda yılda yüzlerce ton su demek.',a=tor(n=3,dam=1,dr=0.8),y=yazi(420,150,'gübreli su',16,KR)),
  T('**Kapalı sistem** drenajı toplar, süzer, mikrobunu öldürür, eksiğini tamamlayıp geri verir.',yeni=1,k1=kt(85,90,'drenaj',120,54,'#cfe6f5'),o1=ok(148,90,172,90),k2=kt(235,90,'süz',110,54,'#f5f5f0'),o2=ok(293,90,317,90),k3=kt(390,90,'dezenfekte',140,54,'#e8dcf2'),o3=ok(390,120,390,160),k4=kt(390,190,'tamamla',130,54,'#d9f0dd'),o4=ok(322,190,160,190),k5=kt(90,190,'bitki',120,54,'#fff1cc')),
  T('Karşılığında iki düşman kazanırsın: birikmeyi seven **sodyum** ve bir bitkiden hepsine yayılabilen **hastalık**.',yeni=1,a=ob('daire',150,130,w=52,c='#c8a24a',t='sodyum',z1=20),b=ob('daire',330,130,w=52,c='#7a8f5a',t='hastalık',z1=20))),
 dict(t='ttsodyum',h='Sodyumu sınırda tut',b='Kuyuda litrede **3 mmol** sodyum var. On dört hafta sonunda kökte **8 mmol’ü** geçmesin. En çok **%20** boşaltabilirsin; yağmur deposu suyun yarısına yetiyor.',na=3,yag=50,en=20,sol=[50,20],ex='Boşaltarak da olur, ama su ve gübre gider. **Kaynağı** temizlemek ucuza gelir. Ekim ayında çatı oluğunu temizlemek, bir yıllık sodyum hesabıdır.'),
 A('Mikrobu durdur',
  T('Dönen suda Pythium, bakteri ve virüs dolaşabilir. Üç yaygın yol: **UV lamba**, **ısıtma**, **yavaş kum filtresi**.',k1=kt(90,130,'UV',130,70,'#e8dcf2',z1=22),k2=kt(240,130,'95 °C, 30 sn',150,70,'#f8ded8'),k3=kt(395,130,'kum filtresi',150,70,'#f2d9a8')),
  T('UV yalnız **berrak** suda işe yarar: bulanıklık ışığı keser. Önünde ince bir süzgeç olmalı, lamba yılda bir yenilenmeli.',yeni=1,a=ob('beher',140,235,dol=0.8,c='#cfe9f5',s=1.2,t='berrak: UV geçer'),b=ob('beher',340,235,dol=0.8,c='#a89a6a',s=1.2,t='bulanık: geçmez')),
  T('Domatesin **kahverengi meyve kırışıklık virüsü** (ToBRFV) suyla değil çoğunlukla **elle**, bıçakla ve kasayla taşınır; ilacı yoktur. Kapıda eldiven, önlük, dezenfektan. Ziyaretçiyi sıralara sokma.',yeni=1,gg=gok('#dfe3df'),z=zem('#b9b4a6'),k=kisi(150,240,c='#ffffff',t='önlük, bone'),c=ob('carpi',420,150,w=20),v=kisi(340,240,c='#8a5a4a',t='ziyaretçi'))),
 dict(t='tani',h='Depoda ne oldu?',tur=[
  dict(z='Hafta 6',b='Serada **bir köşede** başlayan pörsüme iki haftada bütün sıralara yayıldı. UV lamba yanıyor, su çay rengi.',a=dict(a=ob('beher',240,235,dol=0.8,c='#b8935a',s=1.3)),o=['UV bulanık suda işlemiyor','Lamba bitkiyi yakacak kadar güçlü','Dönen suda sodyum birikmiş'],ex='Kokopit suyu boyar. Çay rengi suda UV birkaç santimde söner. Süzgeç, ön yıkama ve lambadan geçen ışığın **ölçülmesi** gerekir.',no=['','Fazlası bitkiye değmez.','Sodyum bir köşeden yayılmaz.']),
  dict(z='Hafta 10',b='EC 2,6’da sabit, büyüme yavaş. Tahlil: sodyum **11**, potasyum düşük.',a=dict(a=tor(n=3,dam=1,dr=0.4,yc='#8fa05a')),o=['EC’nin yerini tuz doldurmuş','Bitkiye ışık fazla gelmiş','Pompa zamanla zayıflamış'],ex='Makine EC’yi sabit tuttukça sodyum yer kaplar, besin **azalır**. Çözüm: suyun bir kısmını boşalt, temiz suyla yenile.',no=['','Işık tahlili bozmaz.','Zayıf pompa sodyumu artırmaz.'])]),
 S('Kapalı sisteme geçersen yılda su ve gübreden 60 bin TL kurtarıyorsun. Süzgeç, UV ve depo 240 bin TL, yıllık bakım ve tahlil 20 bin TL. Kaç yılda döner?',['6 yıl','4 yıl','12 yıl'],'Yılda net 60 − 20 = 40 bin; 240 / 40 = **6 yıl**. Bakımı unutan hesap 4 der. Suyun kıt olduğu yerde karar yalnız para değildir.'),tag='Yap')

otomasyon=D('otomasyon','Gece üçte çalan alarm',11,
 A('Makinenin gözleri',
  T('Bilgisayar seranı **görmez**, sensörü okur. Sensör yanlışsa makine kusursuz bir hata yapar.',k1=kt(100,130,'sensör',130,64,'#cfe6f5',z1=20),o1=ok(168,130,196,130),k2=kt(255,130,'karar',110,64,'#fff1cc',z1=20),o2=ok(313,130,340,130),k3=kt(405,130,'pompa,\npencere',120,64,'#d9f0dd')),
  T('Sıcaklık ve nem sensörü **bitki hizasında**, gölgeli ve havası akan bir kutuda durur. Güneş vuran sensör beş derece yüksek okur, pencereyi boşuna açar.',yeni=1,gg=gok(),z=zem(),s=ser(200,240,s=0.95),d=ob('kutu',200,190,w=44,h=30,t='28°',c='#fffdf6',z1=15),o=ok(400,60,226,178,'güneş vuruyor',c=KR,tx=76,ty=-66)),
  T('pH ve EC sensörü zamanla **kayar**. Haftada bir elde taşıdığın aletle karşılaştır. Makineye kritik yerde **iki sensör** koy; anlaşamazlarsa seni arasın.',yeni=1,k1=kt(150,120,'sensör 1: 5,9',180,60,'#d9f0dd'),k2=kt(340,120,'sensör 2: 7,1',180,60,'#f8ded8'),y=yazi(240,210,'fark var → seni ara',20,KR))),
 karar('Cumartesi, 03.10',
  dict(z='03.10',b='Telefon: “Depo pH **3,1**. Sulama 06.30’da başlayacak.” Seraya 40 dakikan var.',a=dict(gg=gok('#2c3448'),z=zem('#4a4a42'),k=kisi(130,240,yuz='saskin',t='sen',tc='#ffffff',**CIFT),t=ob('kutu',330,120,w=170,h=80,t='ALARM\npH 3,1',c='#c8372d',cc='#8a2018',tc='#ffffff',z1=24)),
   o=[['Uzaktan sulamayı durdururum','İlk iş zararı **durdurmak**. Bitki sabaha kadar susuz dayanır, asitli suya dayanamaz.'],['Sabah bakarım, sensör hatasıdır','Sensör doğruydu. 06.30’da bin iki yüz bitki asitli su içti.']]),
  dict(z='04.00',b='Depodasın. Ekranda 3,1. Elinde ayrı bir pH aleti var.',a=dict(t=dict(t='pH 3,1?')),
   o=[['Elimdeki aletle ölçerim','3,2. Alarm gerçek: asit pompası **açık kalmış**.'],['Hemen baz ekleyip düzeltirim','Nedenini bulmadan ekledin; pompa asit basmayı sürdürdü.']]),
  dict(z='04.20',b='Asit pompasını kapattın. Depoda 5 ton asitli besin var.',a=dict(t=dict(t='5 ton')),
   o=[['Güvenle boşaltıp yeniden hazırlarım','Beş ton gübre gitti, bitkiler kaldı. Atık suyu nötrleştirip boşalttın.','son','Doğru takas'],['Üstüne su koyup kullanırım','On katı su gerekirdi. EC düştü, pH yine 4’te kaldı.','son','Yarım çözüm']]),
  ex='Sıra hep aynı: **durdur, doğrula, nedenini bul, düzelt.** Sonra asit pompasına “en çok şu kadar çalış” sınırı koy.'),
 A('Ya hepsi birden durursa?',
  T('Kendine sor: elektrik, su, internet ve **sen**. Biri olmazsa sera kaç saat dayanır?',k1=kt(85,120,'elektrik',120,60,'#ffe89a'),k2=kt(210,120,'su',90,60,'#cfe6f5'),k3=kt(320,120,'internet',120,60,'#e8dcf2'),k4=kt(430,120,'sen',80,60,'#f2d9a8')),
  T('**Jeneratör** aldıysan ayda bir gerçekten çalıştır. Kesinti günü çalışmayan jeneratörlerin çoğu hiç denenmemiştir. Yakıtı da dolu olsun.',yeni=1,k=kt(240,120,'ayda bir dene',240,70,'#d9f0dd',z1=22)),
  T('Yedek pompa **rafta** dursun, tamirde değil. Kritik üç parça: pompa, süzgeç, pH probu. Vanaların adını yaz ki sen yokken başkası bulsun.',k=dict(t='yedek pompa\nsüzgeç · pH probu',h=90))),
 dict(t='isle',h='Fırtınadan önce',b='Akşama 90 km/sa rüzgâr ve kesinti bekleniyor. Dört saatin var. **Önem sırasıyla** yap.',a=dict(gg=gok('#9fb0bd'),z=zem(),s=ser(240,240,vent=0.8)),**{'is':[
  dict(t='Jeneratörü çalıştırıp dene',ok='İlk marşta aldı, yakıt dolu. Çalışmasaydı servis bulacak dört saatin vardı.',a=dict(y=yazi(240,40,'jeneratör ✓',20,YS))),
  dict(t='Bitkileri bugün erken ve bol sula',ok='Dolu torba kesintide yarım gün kazandırır.',er='Önce jeneratör: çalışmıyorsa bulman saatler alır.',a=dict(y=dict(t='torbalar dolu ✓'))),
  dict(t='Yırtık plastiği bantla, ipleri ger',ok='Fırtına serayı küçük bir yırtıktan söker.',er='Sulama uzun sürer; önce onu başlat, akarken dışarı çık.',a=dict(y=dict(t='örtü sağlam ✓'))),
  dict(t='Pencereleri kapat, rüzgâr kilidini aç',ok='Açık pencere yelken olur; kapanınca sera tek parça durur.',er='Hava hâlâ sakin ve içerisi sıcak. Pencereyi en sona bırak.',a=dict(s=dict(vent=0),y=dict(t='kapalı ✓')))]},ex='Uzun süreni önce **başlat**, geri dönüşü olmayanı önce **dene**. Fırtına sırasında çatıya çıkma.'),tag='Yap')

para=D('para','Rakamlar tutuyor mu?',13,
 A('Gerçek bir hesap',
  T('Tarım Bakanlığı 5 dekarlık, jeotermalle ısınan topraksız domates serası için bir fizibilite raporu yayımladı. Rakamlar **2023 fiyatları**; bugün hepsi değişti ama **oranlar** çok şey söylüyor.',gg=gok('#dfe3df'),z=zem('#b9b4a6'),b=ob('belge',150,140,w=130,h=150,t='5 DEKAR',z1=18),s=ser(350,240,s=0.6)),
  T('Kurulum **10,2 milyon TL**. Bunun yüzde 85’i sera ile donanım, kalanı montaj, tesviye ve nakliye.',yeni=1,a=ob('cubuk',150,230,h=170,w=100,c='#7a9ad0',d='%85',t='sera, donanım'),b=ob('cubuk',330,230,h=30,w=100,c='#c9ced6',d='%15',t='montaj, zemin')),
  T('Yıllık gider **3,4 milyon**: yarısından fazlası **işçilik**, üçte biri **ısıtma**. Gübre, arı, ilaç ve tuzak birlikte yüzde 5’i bulmuyor.',yeni=1,a=ob('cubuk',90,230,h=168,w=80,c='#5b7fb5',d='%52',t='işçilik'),b=ob('cubuk',200,230,h=103,w=80,c='#d9763a',d='%32',t='ısıtma'),c=ob('cubuk',310,230,h=16,w=80,c='#5f9f68',d='%5',t='gübre, ilaç'),e=ob('cubuk',415,230,h=35,w=80,c='#c9ced6',d='%11',t='diğer')),
  T('Gelir: dekardan **40 ton**, kilosu 30 TL, toplam 6 milyon. Kâğıt üstünde yatırım **dört yılda** dönüyor. Şimdi rakamları oynatalım.',yeni=1,k1=kt(130,130,'gelir\n6,0 milyon',180,80,'#d9f0dd',z1=20),k2=kt(350,130,'gider\n3,4 milyon',180,80,'#f8ded8',z1=20))),
 dict(t='ttplan',h='Sınırı bul',tur=[
  dict(b='2023 rakamlarıyla dekardan 40 ton domates. Yalnız **yıllık gideri** çıkaran en düşük fiyat kaç?',coz='fiyat',bas=30,ar=[5,60,1],pay=1.01,t='Yaklaşık 18 TL',ex='Buna **başabaş fiyatı** denir. Bunun altında her satılan kilo zarar yazar. Ama yatırım hâlâ geri dönmüyor.'),
  dict(b='Yatırımın **5 yılda** dönmesini istiyorsun. En düşük fiyat?',coz='fiyat',yil=5,bas=18,ar=[5,60,1],pay=1.01,t='Yaklaşık 28 TL',ex='Başabaş ile “işe değer” fiyat arasında on lira var. Çoğu plan ilk rakamla yapılıp ikinci yıl batar.'),
  dict(b='Jeotermal yok, kömür ya da doğal gazla ısıtma gideri **iki katı**. Yatırım yine 5 yılda dönsün. Fiyat?',coz='fiyat',yil=5,ayar=dict(isi=441100),bas=28,ar=[5,60,1],pay=1.01,t='Yaklaşık 33 TL',ex='Sera yerini belirleyen şey bu yüzden çoğu zaman toprak değil **ısı kaynağıdır**.'),
  dict(b='Fiyat 25 TL’ye düştü. Yalnız gideri çıkarmak için dekardan metrekare başına en az kaç **kilo** toplamalısın?',coz='verim',ayar=dict(fiyat=25),bas=40,ar=[10,60,1],pay=1.01,t='Yaklaşık 28 kg',ex='Acemi sera ilk yıl 40 kiloyu göremez. Plana **ilk yıl için yarıya yakın** verim yaz.')],ex='Fiyatın, verimin ve ısıtmanın **üçü birden** kötü giderse ne olur? Kredi imzalamadan önce o satırı da yaz.'),
 A('Satmadan ekme',
  T('Domates her gün olur, bekletilemez. Tohumu atmadan önce kime, **kaç kilo**, hangi gün vereceğini bil.',gg=gok('#dfe3df'),z=zem('#b9b4a6'),k=kisi(120,240,t='sen',**CIFT),b=ob('balon',140,84,t='Haftada kaç kilo?'),m=kisi(340,240,c='#5b6b8c',ceket=1,t='alıcı')),
  T('**Hal**: hepsini alır, fiyatı gün belirler. **Market zinciri**: düzenli alır, kalite belgesi ve kesintisiz ürün ister. **Restoran ve komşu**: az alır, iyi öder, her hafta emek ister.',yeni=1,k1=kt(90,130,'hal\nkolay, oynak',140,90,'#f2d9a8'),k2=kt(240,130,'market\ndüzenli, sıkı',140,90,'#cfe6f5'),k3=kt(390,130,'restoran\naz, iyi fiyat',140,90,'#d9f0dd')),
  T('Büyük alıcı **iyi tarım** ya da GLOBALG.A.P. belgesi ister: kayıt, kalıntı tahlili, çalışan güvenliği. Defteri ilk günden tutan için belge almak kolaydır.',yeni=1,b=ob('belge',240,140,w=150,h=160,t='SERTİFİKA',z1=18,muhur=1))),
 A('Peki dikey çiftlik?',
  G('Kat kat raf, güneş yok, bütün ışık **LED’den**. Az yer, az su, her mevsim aynı marul. Haberlerde en çok bunu görürsün.','top-dikey'),
  T('Hesabı lamba belirler. Bir metrekare marula 35 gün boyunca günde 15 mol ışık vermek yaklaşık **58 kWh** ister. O metrekareden 3–4 kilo marul çıkar.',a=ob('cubuk',140,230,h=165,w=100,c='#a05ad0',d='58 kWh',t='1 m², 35 gün'),b=ob('cubuk',330,230,h=40,w=100,c='#5f9f68',d='3–4 kg',t='marul')),
  T('Yani kilo başına yalnız lambadan kabaca **15 kWh**. Yerin çok pahalı, marulun çok değerli olduğu yerde tutabilir. Güneşi bol bir ülkede sera çoğu zaman kazanır.',yeni=1,k1=kt(130,130,'dikey\nışık satın alınır',190,84,'#e8dcf2'),k2=kt(350,130,'sera\nışık bedava',190,84,'#ffe9a8'))),
 dict(t='tthesap',h='Kendi seranı hesapla',b='Kutulara **kendi bölgenin** bugünkü fiyatlarını yaz. İçindeki sayılar yalnız örnek. Bir de kötü yıl dene: fiyatı ve verimi dörtte bir düşür.'),
 karar('Ortaklık teklifi',
  dict(z='Kahvede',b='Bir tanıdık: “10 dekar kuralım, krediyi ben bulurum. Dekardan 60 ton alırız.” Sen iki yıldır 300 m² tünelde yetiştiriyorsun.',a=dict(gg=gok('#dfe3df'),z=zem('#b9b4a6'),k=kisi(120,240,t='sen',**CIFT),o=kisi(330,240,c='#33415c',ceket=1,t='tanıdık'),b=ob('balon',330,84,t='60 ton alırız!')),
   o=[['60 ton hangi yıl, kimden? Belgesini isterim','Örnek yok. Bakanlık raporu bile **40** yazıyordu.'],['Heyecanlıyım, imzalayalım','İlk yıl 26 ton çıktı. Kredi taksiti 26 tona göre değildi.']]),
  dict(z='Hesap',b='40 tonla ve bugünkü fiyatla plan ancak dönüyor. Kötü yılı denemediniz.',a=dict(b=dict(t='Kötü yıl olmaz.')),
   o=[['Fiyat ve verim %25 düşerse diye yeniden hesaplarım','Kasa on ayda boşalıyor. Demek ki ya **alan küçülmeli** ya öz para artmalı.'],['Pozitif olmak lazım','Mart soğuğu ile hal fiyatı aynı ay düştü.']]),
  dict(z='Karar',b='Üç yol var.',a=dict(b=dict(t='Ne diyorsun?')),
   o=[['1 dekarla başlar, tutarsa büyürüz','İki sezonda ekip, pazar ve hata birikti. Üçüncü yıl 3 dekar oldular.','son','Yavaş büyüme'],['Ya on dekar ya hiç','Bazen “hiç” de iyi bir karardır. Tünelin kazandırmaya devam etti.','son','Vazgeçmek de karar']]),
  ex='Seracılıkta batanların çoğu yetiştirmeyi değil, **nakdi** bilemediği için batar.'),tag='Yap')

H=lambda z,b,a,*o: dict(z=z,b=b,a=a,o=list(o))
sezonpro=D('sezonpro','Bir sezon senin seran',14,
 A('Anahtar sende',
  T('Bir dekarlık domates serası, on hafta. Her hafta bir olay, bir karar. **Sağlık** ürünü belirler, ürün geliri, kararların da masrafı var.',gg=gok(),z=zem(),s=ser(240,240,vent=0.5,s=1.2)),
  T('Doğru karar her zaman en pahalı ya da en ucuz olan değildir. Şimdiye kadar öğrendiklerini **birlikte** kullan. Sonuç kötüyse baştan başlayabilirsin.',k=kisi(420,250,s=0.8,t='sen',**CIFT))),
 dict(t='ttsera',h='On hafta',bas=82,taban=1.6,fiyat=30,gider=17,hedef=235,hafta=[
  H('1. hafta','Dikim yeni bitti. Çalışan soruyor: “Geceleri de sulayalım mı, kökler alışsın?”',dict(a=tor(n=3,boy=0.5,sal=0,dam=1)),['Güneş varken az ve sık',dict(s=4),'Kök havayı ve suyu birlikte buldu, torbaya yayıldı.'],['Gece gündüz bol su',dict(s=-10),'Torbalar bataklık oldu. Kökler üst üç santimde kaldı.'],['Üç gün su verme, kök arasın',dict(s=-7),'Torbada kök su aramaz; fide küstü.']),
  H('2. hafta','Drenaj raporu: giren EC 2,2, çıkan **4,1**, drenaj %10. Hava güneşli.',dict(a=tor(n=3,dam=1,dr=0.15,sal=1)),['Tur sayısını artır',dict(s=5,p=-1),'Drenaj %25’e çıktı, tuz yıkandı.'],['EC’yi yükselt',dict(s=-10,p=-2),'Tuzlu torbaya daha çok tuz. Uçlar yandı.'],['Bir hafta daha izle',dict(s=-5),'EC 5,2 oldu. İzlemek de bir karardı.']),
  H('3. hafta','İlk çiçekler açtı. Kovan gelmedi, firma “haftaya” diyor.',dict(d=dom(240,250,sal=1,ren=0,boy=1.1)),['Titreştiriciyle elle tozlaştır',dict(s=1,k=0.6,p=-4),'İki işçi, günde bir saat. İlk salkım tuttu.'],['Bir hafta bekle',dict(k=-1.2),'İlk salkım boş kaldı; en iyi fiyatlı meyve oydu.'],['Yaprak gübresi at',dict(s=-1,p=-3),'Çiçeğin istediği besin değil, titreşimdi.']),
  H('4. hafta','Sarı tuzakta beyaz sinek 4’ten **18’e** çıktı. Çoğu kapı tarafında.',dict(a=boc(170,130,'sinek'),b=ob('kutu',340,130,w=80,h=110,t='18',c='#ffe24a',z1=30)),['Fileyi onar, o sıralara dost böcek sal',dict(s=3,p=-6),'İki haftada tuzak 5’e indi.'],['Bütün serayı ilaçla',dict(s=-3,k=-0.8,p=-7),'Sinek azaldı, bombuslar öldü; çiçekler tutmadı.'],['Tuzak zaten yakalıyor',dict(s=-10),'Tuzak sayar, bitirmez. Yapraklar yapış yapış oldu.']),
  H('5. hafta','Üç gündür kapalı ve soğuk. Sabah yapraklar **ıslak**. Yakıt pahalı.',dict(gg=gok('#dfe4e6'),z=zem(),s=ser(240,240,buhar=1)),['Sabah kısa ısıt, parmak kadar hava aç',dict(s=3,p=-7),'Çiy kurudu, küf fırsat bulamadı.'],['Her yeri kapat, ısı kaçmasın',dict(s=-13),'Yakıt kısıldı, gövdelerde gri küf çıktı.'],['Pencereleri tam aç, nem çıksın',dict(s=-6,p=-2),'Nem çıktı, ısı da. Bitki 9 derecede dondu kaldı.']),
  H('6. hafta','Yeni yapraklar sarı, damarları yeşil. Çıkan pH **7,1**.',dict(a=yp(240,140,'damar','yeni yaprak')),['Asidi ayarla, amonyum payı ekle',dict(s=5,p=-1),'On gün sonra yeni yapraklar yeşil geldi.'],['Demir gübresini ikiye katla',dict(s=-4,p=-5),'Pahalı demir, yüksek pH’ta çöktü.'],['Sarı yaprakları kopar',dict(s=-7),'Belirti gitti, neden kaldı.']),
  H('7. hafta','Sıcak dalga: dışarısı 36 derece. İçeride 34, nem açığı **2,8**.',dict(gg=gok(),z=zem(),s=ser(240,240,vent=1,yc='#a9b86a'),g=ob('daire',420,50,w=24,c='#ffc93c')),['Gölge perdesi ve sis',dict(s=2,p=-4),'İçerisi 29’a indi, yapraklar dik.'],['Sulamayı ikiye katla',dict(s=-7),'Kök boğuldu; sorun suyun azlığı değil havanın kurusuydu.'],['Pencereleri kapat, sıcak girmesin',dict(s=-16),'Kapalı sera 50 dereceyi gördü.']),
  H('8. hafta','Salkımlar dolu, tepe ip gibi **inceldi**.',dict(d=dom(240,250,sal=5,ren=0.8,boy=1.2,yc='#8fbf6a')),['Olgunu topla, yeni salkımı seyrelt',dict(s=4,k=0.5),'Kalan meyve irileşti, tepe toparlandı.'],['Bitkiye karışma, meyve çok olsun',dict(s=-9),'Bir hafta bolluk, sonra üç hafta boşluk.'],['Yaprakların yarısını al',dict(s=-10),'Mutfağı söktün; şekeri yaprak yapar.']),
  H('9. hafta','Bir alıcı bütün ürünü istiyor: kilosu 26 TL, peşin. Hal bugün 33 ama **oynak**.',dict(gg=gok('#dfe3df'),z=zem('#b9b4a6'),k=kisi(120,240,t='sen',**CIFT),m=kisi(340,240,c='#33415c',ceket=1,t='alıcı'),b=ob('balon',340,84,t='Hepsini alırım.')),['Yarısını ver, yarısını hale yolla',dict(p=6),'Taban garantili, yükseliş de sende. Riski böldün.'],['Hepsini sabit fiyata ver',dict(p=-8),'Hal iki hafta yüksek kaldı.'],['Hepsini tut, fiyat daha çıkar',dict(k=-1.5),'Domates beklemedi; üçte biri yumuşadı.']),
  H('10. hafta','Son hasat. Yeni fideler iki hafta sonra geliyor. Bitkiler **yorgun**, birkaçında virüs kuşkusu var.',dict(d=dom(240,250,sal=3,ren=1,yc='#b5b86a',boy=1.2)),['Hepsini çıkar, serayı boşken dezenfekte et',dict(s=0,p=-5),'Yeni sezon temiz başladı.'],['İki hafta daha topla, fideyi aralarına dik',dict(k=0.4,p=-14),'Virüs yeni fidelere geçti. Kazandığın yarım kilo, gelecek sezona mal oldu.'],['Kökleri bırak, yalnız tepeyi kes',dict(p=-9),'Hastalık torbada bekledi.'])],
  ex='Sezonu kurtaran tek bir büyük karar değildi; on küçük kararın çoğunu **bir hafta erken** vermekti.'),
 A('Buradan nereye?',
  T('**Evdeysen**: bir kavanozla başla, ikinci partide EC metre al, üçüncüde boruya ya da kovaya geç.',k1=kt(240,70,'ev: 1 kavanoz → 4 → oluk',340,56,'#cfe6f5')),
  T('**Araziyse**: 100–300 m² tünelle iki sezon geçirmeden büyütme. İlk masrafın su tahlili olsun.',k2=kt(240,145,'arazi: tahlil → tünel → 2 sezon',340,56,'#f2d9a8')),
  T('**Profesyonelsen**: çalışan bir serada en az bir sezon geçir, kendi suyuna göre reçete yazdır, bir ziraat mühendisiyle çalış, kötü yılın hesabını **önce** yap.',k3=kt(240,220,'işletme: çıraklık → hesap → kredi',340,56,'#e8dcf2'))),
 S('Üç kişi aynı gün 500 bin TL ile başlıyor. Hangisinin iki yıl sonra hâlâ üretiyor olması en olası?',['Tünelini 200 m² kuran, yarısını kenarda tutan','Bütün parayla 400 m² sera kuran','Kredi ekleyip 2 dekar kuran'],'İlk iki yılın ürünü domates değil **deneyimdir**. Kenarda duran para, pompanın bozulduğu haftanın ve düşük fiyatın sigortasıdır.'),tag='Yap')

yaz(ID,[('Bölüm 1: Temel','Kök, besin, yaprak, ışık, fide. Herkes için.',[kok,coz,tes,isik,fide]),
 ('Bölüm 2: Ev ve balkon','Kavanozdan boruya, marul ile domatese.',[balkon,duz,sez,boru,kova,evbakim]),
 ('Bölüm 3: Küçük arazi','100–1000 m²: su, tünel, damla, iklim, domates.',[arazi,tunel,sulama,iklim,domates,hastalik]),
 ('Bölüm 4: Profesyonel','Kendi reçeten, drenaj, kapalı sistem, para ve bir sezon.',[recete,drenaj,kapali,otomasyon,para,sezonpro])],
 title='Topraksız tarım: balkondan seraya',
 sub='Balkonda marul, arazide tünel, profesyonel sera: üçü de bu kursta. Kök neden boğulur, besin nasıl hazırlanır, iklim nasıl yönetilir, rakamlar tutuyor mu? Kendi reçeteni yaz, seranı bir sezon yönet.',
 review=[dict(k='Kökün üç isteği',v='Su, erimiş mineral, hava. Durgun ılık suda kök boğulur.'),dict(k='A ve B',v='Koyuyken karışırsa çöker. Önce su, sonra A, karıştır, sonra B.'),dict(k='EC',v='Ne kadar besin var? Marul 1,0–1,6; domates 2,0–2,5.'),dict(k='pH',v='Besin alınabiliyor mu? 5,5–6,5. Her gün biraz yükselir.'),dict(k='ppm tuzağı',v='Alet EC’yi 500 ya da 700 ile çarpar; EC’ye güven.'),dict(k='Yeni yaprak sarı, damar yeşil',v='Demir alınamıyor: pH yüksek.'),dict(k='Alt yapraklar soluk',v='Bitki aç: EC düşük.'),dict(k='Uçlar yanık',v='Çorba fazla koyu ya da uca kalsiyum yetişmiyor.'),dict(k='Yeşil su',v='Işık giriyor: yosun. Tankı ışık geçirmez yap.'),dict(k='Tazeleme',v='İki haftada bir: EC doğru görünse de karışım bozulur.'),dict(k='Kratky',v='Pompasız; su inince kök hava alır. Tepeye doldurma.'),
  dict(k='Günlük ışık toplamı',v='Marul 12–17 mol, domates 20–30. LED: PPFD × saat × 0,0036.'),dict(k='Oluk (NFT) ölçüleri',v='Eğim %1–4, en çok 7–9 metre, oluk başına dakikada 1–2 litre.'),dict(k='Domatesin altı siyah',v='Çiçek burnu çürüklüğü: düzensiz sulama, uca kalsiyum yetişmemiş.'),dict(k='Drenaj payı',v='Verilenin %15–30’u. Azsa tuz birikir, çoksa su ve gübre boşa gider.'),dict(k='Sulama neye göre?',v='Işık toplamına göre. Saatle sulanan torba bulutta boğulur.'),dict(k='Nem açığı',v='0,5–1,2 kPa. Düşükse mantar, yüksekse bitki gözeneğini kapatır.'),dict(k='Islak kış sabahı',v='Aynı anda biraz ısıt, biraz hava aç.'),dict(k='Tünel havalandırması',v='Açıklık taban alanının en az %30’u.'),dict(k='Reçete hesap sırası',v='Ca, P, Mg, N, K: tek kaynaklıdan çok kaynaklıya. Önce suyun getirdiğini düş.'),dict(k='Çıkan EC girenden düşük',v='Bitki besini sudan hızlı çekiyor: reçeteyi yükselt.'),dict(k='Sodyum',v='Bitki içmez, kapalı sistemde birikir. Yağmur suyu karıştır, gerekirse boşalt.'),dict(k='Alarm çaldı',v='Durdur, doğrula, nedenini bul, düzelt.'),dict(k='Başabaş fiyatı',v='Yıllık gider bölü satılan kilo. Yatırımın dönmesi için daha yükseği gerekir.')])
