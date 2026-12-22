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
  T('Dipte küçük bir **hava taşı** kabarcık üretir. Akvaryum pompasıyla aynı şey. Suyun ısısı **18–22 derece** olsun: ılık su daha **az** oksijen tutar.',a=dict(hava=1),y=Y(420,60,'18–22 °C',20,MV))),
 eski('kok3',q='Kökler kararıyor',b='Pompa bir haftadır kapalı, su ılık. Kökleri 6 günde toparla: ayarları değiştir, sonra **3 gün ilerle**.'),
 S('İki komşu, iki düzen. Birinde kökler 20 litrelik tankta, ötekinde borunun içinden akan ince suda. Elektrik üç saat kesildi. Kim daha çok korksun?',['Borulu olan: su durunca kökler havada kurur','Tanklı olan: derin suda kök hemen boğulur','İkisi de rahat: bitki üç gün dayanır','İkisi de aynı: pompa ikisinde de var'],'Tankta kökler hâlâ sudadır, çözünmüş oksijen birkaç saat yeter. Boruda ise su çekilir, sıcak günde bir saat bile çoktur. Kolay düzen, **affeden** düzendir.'),tag='Yap')

coz=D('cozelti','Bitkinin çorbası',10,
 A('İki şişe: A ve B',
  T('Besin iki ayrı şişede satılır. Birinde **kalsiyum**, ötekinde **fosfat ve sülfat** var. Koyuyken karışırlarsa birleşip **çöker**: dipte beyaz çamur.',a=ob('beher',140,225,dol=0.7,c='#e8a85a',t='A'),b=ob('beher',340,225,dol=0.7,c='#7a9ad0',t='B')),
  T('O yüzden önce tankı suyla doldur, **A’yı** koy, karıştır, sonra **B’yi**. Seyrelince artık birbirlerine dokunmazlar.',yeni=1,k1=kt(85,130,'su',110,60,'#cfe6f5'),o1=ok(143,130,170,130),k2=kt(230,130,'A, karıştır',110,60,'#f2d0a0',z1=16),o2=ok(288,130,315,130),k3=kt(380,130,'B, karıştır',120,60,'#c9d6ee',z1=16))),
 A('İki alet, iki soru',
  T('**EC**: suda **ne kadar** besin var? Tuz elektriği iletir; alet bunu ölçer. Marul **1,0–1,6** ister. Az: aç kalır. Çok: kökten su **çekilir**, bitki susuz kalır.',a=ob('cubuk',110,230,h=50,w=70,c='#cfd8dc',t='musluk',d='0,3'),b=ob('cubuk',240,230,h=110,w=70,c='#7ab08a',t='marul',d='1,3'),c=ob('cubuk',370,230,h=180,w=70,c='#d98a5a',t='domates',d='2,3')),
  T('**pH**: bitki o besini **alabiliyor mu**? Hedef **5,5–6,5**. Dışına çıkınca besin suda durur ama kök alamaz. Dolu buzdolabı, kilitli kapı.',yeni=1,k=ob('kutu',240,110,w=380,h=40,t='',c='#e8c8b8'),m=ob('kutu',240,110,w=110,h=40,t='5,5–6,5',c='#9fd6a4',z1=18),t=yazi(100,160,'fazla ekşi',17,GR),u=yazi(385,160,'fazla bazik',17,GR)),
  T('Sıra önemli: **önce besin, sonra pH**. Çünkü besin pH’ı değiştirir. pH düşürücü çok güçlüdür: birkaç damla, karıştır, **ölç**.',yeni=1,k1=kt(110,130,'EC’yi kur',150,64,'#d9f0dd',z1=20),o=ok(190,130,250,130),k2=kt(340,130,'sonra pH',150,64,'#f2d9a8',z1=20))),
 eski('cozelti4',q='Marul tankını hazırla',b='20 litre musluk suyu. Hedef **EC 1,1–1,4**, **pH 5,6–6,2**, A ile B eşit.'),
 S('İnternette “marul için 800 ppm” yazıyor. Senin aletinin ekranında yalnız EC var: 1,2 gösteriyor. Aynı aletin başka modeli ppm modunda 600, bir başkası 840 gösteriyor. Hangisine güvenirsin?',['EC’ye: ppm, aletin çarpanına göre değişir','840’a: büyük olan daha hassastır','600’e: 800’den az, demek ki besin eksik','Hiçbirine: üçü de bozuk olmalı'],'ppm diye bir ölçüm yoktur; alet EC’yi ölçüp ya **500** ya **700** ile çarpar. 1,2 × 500 = 600, 1,2 × 700 = 840. Aynı su. Tarifte hep EC ara.'),
 eski('cozelti6',q='Domates tankı',b='Meyve veren bitkiler daha koyu çorba ister. 20 litre: **EC 2,0–2,5**, **pH 5,8–6,3**, A ile B eşit.'),tag='Yap')

tes=D('teshis','Yaprağı oku',11,
 A('Bitki nerede şikâyet ediyor?',
  T('Bitki konuşmaz ama **yeriyle** söyler. Önce sor: bozulan **yeni** yapraklar mı, **yaşlı** yapraklar mı?',a=hd(240,s=1.05),o1=ok(400,60,275,72,'yeni',c=TR,tx=30),o2=ok(90,110,190,120,'yaşlı',c=MV,tx=-20)),
  T('**Yeni** yaprak sararmış, damarları yeşil: demir alamıyor. Besin var ama **pH yüksek**, kapı kilitli.',yeni=1,a=yp(150,140,'saglam','sağlam'),b=yp(330,140,'damar','yeni yaprak')),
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

yaz(ID,[('Bölüm 1: Kök ve çorba','Hava, besin, pH',[kok,coz]),('Bölüm 2: Doktorluk','Yaprağı oku, ışığı ayarla',[tes,isik]),('Bölüm 3: Sofra','Bir sezon ve senin düzenin',[sez,duz])],
 sub='Mutfakta toprak olmadan marul: kök neden boğulur, besin nasıl hazırlanır, sararan yaprak ne söyler. Kendi tankını 35 gün büyüt ve hasat et.',
 review=[dict(k='Kökün üç isteği',v='Su, erimiş mineral, hava. Durgun ılık suda kök boğulur.'),dict(k='A ve B',v='Koyuyken karışırsa çöker. Önce su, sonra A, karıştır, sonra B.'),dict(k='EC',v='Ne kadar besin var? Marul 1,0–1,6; domates 2,0–2,5.'),dict(k='pH',v='Besin alınabiliyor mu? 5,5–6,5. Her gün biraz yükselir.'),dict(k='ppm tuzağı',v='Alet EC’yi 500 ya da 700 ile çarpar; EC’ye güven.'),dict(k='Yeni yaprak sarı, damar yeşil',v='Demir alınamıyor: pH yüksek.'),dict(k='Alt yapraklar soluk',v='Bitki aç: EC düşük.'),dict(k='Uçlar yanık',v='Çorba fazla koyu ya da uca kalsiyum yetişmiyor.'),dict(k='Yeşil su',v='Işık giriyor: yosun. Tankı ışık geçirmez yap.'),dict(k='Tazeleme',v='İki haftada bir: EC doğru görünse de karışım bozulur.'),dict(k='Kratky',v='Pompasız; su inince kök hava alır. Tepeye doldurma.')])
