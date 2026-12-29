"""Amerika, birinci yarı: harita, yerler, 1492 öncesinden Yeniden Kuruluş'a. amerika.py kullanır.
Eski sınırlar bugünkü eyaletlere yuvarlandı (ame_veri.py). İç Savaş ölüleri 698 bin: 2024 nüfus sayımı çalışması; eski kitaplarda 620 bin."""
from ortak import *
from osmanli_ortak import M,gez,ilk
F=FF('')
def S_(b,g,**k): return F(b,'ame-'+g,**k)
H=json.load(open(f'{KOK}/uret/veri/ame-harita.json',encoding='utf-8'))
def bl(ad,renk,il,x,y,lej=None): return dict(ad=ad,lej=lej or ad.replace('\n',' '),renk=renk,il=il,x=x,y=y)
MV1='#7d9fd0';KR='#d9956f';YS='#9dbf8a';SR='#dcbf6a';MR='#b7a0cc';TZ='#d8a3a3'
ON13='NH MA ME RI CT NY NJ PA DE MD VA WV NC SC GA VT';B83='OH IN IL MI WI KY TN AL MS MN';LOU='LA AR MO IA KS NE OK SD ND MN2 CO2 WY2 MT2';MXC='CA NV UT AZ NM CO WY';ORE='OR WA ID MT'
KONF='SC MS FL AL GA LA TX VA AR TN NC';SINIR='MO KY MD DE WV';BIR='ME NH VT MA RI CT NY NJ PA OH IN IL MI WI IA MN MN2 KS CA OR'
HEP=' '.join(k for k in H['il'] if k not in('CAN','MEX','CUB','_DIG'))
H['bolge']=dict(
 ing=bl('İngiliz\nkolonileri',KR,ON13,-78,38.6,'İngiltere, 1750 dolayı'),fra=bl('Fransa',MV1,'CAN OH IN IL MI WI MN MN2 IA MO AR LA KY TN MS AL',-90,41,'Fransa'),isp=bl('İspanya',SR,'FL TX NM MEX CUB AZ AZ2 CA',-103,31,'İspanya'),
 on13=bl('On üç\nkoloni',KR,ON13,-78,38.6,'On üç koloni, 1775'),
 a83=bl('1783',YS,B83,-87,38,'1783 barışıyla eklenen'),lou=bl('Louisiana\n1803',SR,LOU,-98,42.5,'Louisiana, 1803'),flo=bl('Florida\n1819',TZ,'FL',-81.8,28.6,'Florida, 1819'),tex=bl('Teksas\n1845',MR,'TX',-99,31.5,'Teksas, 1845'),ore=bl('Oregon\n1846',YS,ORE,-118,44.8,'Oregon, 1846'),mxc=bl('Meksika’dan\n1848',MV1,MXC,-112.5,37.8,'Meksika savaşı, 1848'),gad=bl('1853','#c08f6a','AZ2',-111.2,32,'Son alım, 1853'),
 kon=bl('Konfederasyon',KR,KONF,-88,32.8,'Ayrılan 11 eyalet'),sin=bl('Sınır',SR,SINIR,-91,38.4,'Köleliğin sürdüğü ama ayrılmayan'),bir=bl('Birlik',MV1,BIR,-90,42.8,'Birlik eyaletleri'),
 toz=bl('Toz\nçanağı','#c9a05a','OK KS CO2 CO NM TX',-101,36.8,'En ağır etkilenen eyaletler'),abd=bl('ABD',YS,HEP,-98,39,'Bugünkü 48 eyalet'))
H['yazi']=[['Atlas\nOkyanusu',-70.5,33,1500,6000,0,13,'su'],['Büyük\nOkyanus',-125.6,36,1500,6000,0,13,'su'],['Meksika\nKörfezi',-91,26,900,6000,0,12.5,'su'],['Büyük\nGöller',-86.8,44.6,300,1800,0,11,'su'],['Kanada',-105,50.2,1500,6000,0,13],['Meksika',-104,26,1200,6000,0,13]]
P=lambda la,lo:(round((lo-H['b0'])*H['kx']),round((H['e0']-la)*H['ky']))
YER={
'cah':('Cahokia','St. Louis yakını',38.66,-90.06,'1100 dolayı','On beş–yirmi bin kişilik, toprak piramitli yerli şehri.','ame-cahokia'),
'jam':('Jamestown','Virginia',37.21,-76.78,'1607','Kalıcı olan ilk İngiliz yerleşimi.'),
'ply':('Plymouth','Massachusetts',41.96,-70.67,'1620','Mayflower yolcularının indiği kıyı.'),
'bos':('Boston','Massachusetts',42.36,-71.06,'1773','Çayın limana döküldüğü şehir.','ame-cay'),
'phi':('Philadelphia','Pennsylvania',39.95,-75.17,'1776 ve 1787','Bildirgenin ve anayasanın yazıldığı şehir.','ame-bildirge'),
'ny':('New York','Hudson ağzı',40.71,-74.0,'göç kapısı','Eski New Amsterdam; Ellis Adası karşısındadır.','ame-kirisi'),
'sar':('Saratoga','New York',43.0,-73.64,'1777','Fransa’yı savaşa çeken zafer.'),
'yor':('Yorktown','Virginia',37.24,-76.51,'1781','Son büyük İngiliz ordusunun teslim olduğu yer.'),
'was':('Washington','Potomac kıyısı',38.9,-77.04,'başkent','Kuzeyle Güney anlaşsın diye ortada kurulan başkent.'),
'nor':('New Orleans','Mississippi ağzı',29.95,-90.07,'1803','Ülkenin içinden gelen her malın geçtiği liman. Cazın doğum yeri.'),
'stl':('St. Louis','Missouri',38.63,-90.2,'1804','Batıya giden keşif kolunun ve vagonların başlangıcı.','ame-lewis'),
'oreg':('Oregon City','Oregon',45.36,-122.6,'yolun sonu','Oregon Yolu burada biter.'),
'sf':('San Francisco','Kaliforniya',37.77,-122.42,'1849','İki yılda bin kişiden yirmi beş bine çıkan altın limanı.','ame-altin'),
'get':('Gettysburg','Pennsylvania',39.83,-77.23,'Temmuz 1863','İç Savaş’ın en kanlı üç günü.'),
'vic':('Vicksburg','Mississippi',32.35,-90.88,'4 Temmuz 1863','Düşünce Mississippi bütünüyle Kuzey’in oldu.'),
'pro':('Promontory','Utah',41.62,-112.55,'10 Mayıs 1869','İki ray hattının buluştuğu tepe.','ame-promontory'),
'lbh':('Little Bighorn','Montana',45.57,-107.43,'1876','Lakota ve Cheyenne’lerin Custer’ı yendiği yer.'),
'det':('Detroit','Michigan',42.33,-83.05,'1913','Yürüyen bandın şehri.','ame-fordbant'),
'chi':('Chicago','Illinois',41.88,-87.63,'ray düğümü','Batının eti ve buğdayı buradan doğuya giderdi.'),
'mon':('Montgomery','Alabama',32.37,-86.3,'1955','Otobüs boykotunun şehri.','ame-parks'),
'hou':('Houston','Teksas',29.76,-95.37,'1969','Ay uçuşlarının yönetildiği merkez.'),
'sil':('Silikon Vadisi','Kaliforniya',37.39,-122.0,'1956’dan sonra','Transistör, garaj ve üniversite.','ame-garaj')}
SOL=set('oreg jam yor phi ply bos was cah chi vic'.split());Y={}
for k,q in YER.items():
  a,c=P(q[2],q[3]);r=dict(a=q[0],i=q[1],k='s',x=a,y=c,n=q[4],d=q[5])
  if k in SOL:r['et']='sol'
  if len(q)>6:r['g']=q[6]
  Y[k]=r
KIY=dict(zf=ob('fon',240,145,z=-9,c='#d6e6ec'),zz=ob('zemin',240,240,z=-8,c='#c9b98a'))
OVA=dict(zf=ob('fon',240,145,z=-9,c='#ecdcb4'),zz=ob('zemin',240,240,z=-8,c='#c2ab6a'))
ODA=dict(zf=ob('fon',240,145,z=-9,c='#e6dcc6'),zz=ob('zemin',240,240,z=-8,c='#a88f66'))
SEH=dict(zf=ob('fon',240,145,z=-9,c='#dbe2e8'),zz=ob('zemin',240,240,z=-8,c='#9a9a94'))
KGT=dict(zf=ob('fon',240,145,z=-9,c='#f1efe6'))
DNZ=dict(zf=ob('fon',240,145,z=-9,c='#cfe0ea'),zz=ob('deniz',240,225,ruz=0))
def hrt(en,boy,km,**o):
  a=dict(k='ghharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',bolge='',boya='',il='',irmak='',yaz='',cizgi='',oklar='',lej='',lejek='',lejyer='sol',boladi=1);a.update(o);return dict(m=a)
def krt(b,l,x=240,y=145,/,**k): return ob('ekskart',x,y,b=b,l=l,**dict(dict(s=round(min(1.4,440/k.get('w',300)),2) if x==240 else 1.12),**k))
def ks(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(c='#4a5a72'),**k)))
def es(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(c='#5a4636',sapka='fotr',sc='#2e2a26'),**k)))
def kd(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(c='#7a4a5a',kad=1),**k)))
UL=(38.5,-96.5,4900)

# ───────── 1
once=D('once','Boş olmayan kıta',9,
 A('Dört yüz yıla sığan yükseliş',
  M('Bugünkü ABD’de dünya nüfusunun yüzde **dördü** yaşar, dünya ekonomisinin yaklaşık **dörtte biri** döner. Dört yüz yıl önce ise burada, bir bataklık kıyısında yüz dört İngiliz vardı.',*UL,bolge='abd',goster='jam ny sf was'),
  T('Bu kurs o yükselişi anlatır; bedelini ödeyenlerle birlikte. Eski sınırları bugünkü **eyaletlerle** gösteriyoruz: yaklaşıktır. **Eyalet**, kendi meclisi ve yasaları olan, ama birliğe bağlı parça demek.',yeni=1,**KGT,a=krt('Yolumuz','?1607: bir kale\n?1776: bir bildirge\n?1865: biten bir iç savaş\n?1945: bir süper güç',w=270))),
 B('zaman','Kısa özet: 1607’ye kadar',
  S_('Mississippi kıyısındaki **Cahokia**, en kalabalık çağında on beş–yirmi bin kişiydi. Toprak tepelerin en büyüğü 30 metreydi. Kıtanın kuzeyinde birkaç milyon yerli, yüzlerce dil konuşuyordu.','cahokia',t='1100 dolayı',i='yerli şehri'),
  ZZ('1492','Kolomb, İspanya adına Karayipler’e varır. Avrupalıların getirdiği **çiçek ve kızamık**, onlardan hızlı ilerler: bağışıklığı olmayan köylerin çoğu, tek bir Avrupalı görmeden boşalır.',i='hastalık',**DNZ,a=ob('gemi',130,226,s=1.2,an='salla'),b=ob('gemi',300,226,s=1.0,an='salla'),c=ob('gemi',410,226,s=.8,an='salla')),
  M('İspanyollar güneyden gelir: Florida’da 1565, Santa Fe’de 1610. Aradıkları **altın** ve Hristiyan yapılacak insan.',30,-95,3900,t='1500’ler',i='İspanya',bolge='isp',lej='isp'),
  M('Fransızlar ırmaklardan girer: 1608’de Québec. Az kişidirler; yerlilerle **kürk** ticareti yaparlar.',42,-85,3600,t='1600’ler',i='Fransa',bolge='isp fra',lej='isp fra',irmak='mississippi lawrence'),
  ZZ('Neden İngilizler?','İngiltere geç kaldı. Ama ülkede toprağından sürülmüş çok köylü ve parasını denize yatıracak **şirketler** vardı. Ötekiler asker ve tüccar yolladı, İngilizler aile.',i='İngiltere',**KIY,a=es(110),b=kd(200),c=ks(270,s=.65),d=ob('gemi',390,230,yelken=1,s=.9))),
 tani('Kıtaya bakış',
  q3('1620’de kıyıya çıkanlar, **sürülmüş ama boş** mısır tarlaları buldu. Neden?',dict(**KIY,a=es(140),b=yazi(330,190,'🌽',90)),['Salgın köyü boşaltmıştı','Yerliler tarlaları yeni gelenlere hediye bırakmıştı','Tarım bilinmiyordu'],'Plymouth, birkaç yıl önce hastalıktan boşalan **Patuxet** köyünün üstüne kuruldu.',['','Kimse onları beklemiyordu.','Tarla varsa tarım da var.']),
  q3('Üç ülkeden hangisi kıyıda **en kalabalık** olur?',hrt(38,-90,4300,bolge='isp fra ing',lej='isp fra ing'),['İngiltere: aileler geliyor','Fransa: haritada en geniş yer onun','İspanya: ilk o geldi'],'1750’de bir milyonu aşkın İngiliz kolonisi halkı, bütün Yeni Fransa’da ise yetmiş bin dolayında kişi vardı. Haritada renk büyük, **insan** azdı.',['','Boyalı alan kalabalık demek değil.','Kuzeyde az kişi bıraktı.'])))

# ───────── 2
jam=D('jam','Jamestown: açlık ve tütün',9,
 A('Yanlış yer, yanlış insanlar',
  M('Mayıs 1607: Virginia Şirketi’nin 104 adamı, ırmak içinde bir yarımadaya yerleşir. Savunması kolay, suyu tuzlu, sivrisineği bol. Adı kralın adından: **Jamestown**.',37.2,-76.6,520,goster='jam'),
  T('Çoğu altın arıyordu; ekin ekmeyi bilen azdı. Çevre, otuz kadar yerli topluluğunu birleştiren **Powhatan**’ın ülkesiydi. İlk kışları onun mısırıyla geçirdiler.',yeni=1,**KIY,a=es(130),b=es(220,c='#6a5a3a',t='altın arayanlar'),c=ob('amrcadir',380,238))),
 kk('Şirketin adamısın','Virginia, 1609',
  dict(z='Ağustos 1609',b='Yeni gelen gemiler **aç** yolcu getirdi. Mısırını iki yıldır zorla aldığınız Powhatan kapıyı kapattı. Kış yaklaşıyor.',a=dict(**KIY,a=es(150,t='sen'),b=es(300,c='#6a5a3a',t='yolcular')),
   o=[['Balık ağı onartır, kıyı köylerine dağılırım','Doğru yöndü, ama kale dışı güvensizdi; çoğu geri döndü.'],['Kaleye kapanır, bahar gemisini beklerim','Kuşatma başladı. Önce at, sonra köpek, sonra **kemer derisi** yendi.']]),
  dict(z='Mayıs 1610',b='214 kişiden **60’ı** yaşıyor. Gemi geldi; herkes eve dönmek istiyor.',a=dict(),
   o=[['Dönelim','Irmak ağzında karşınıza dolu bir gemi çıktı: yeni vali **geri çevirdi**.','son','Bir günle kurtulan koloni'],['Kalalım','Yeni vali ertesi gün erzakla geldi. Koloni **sürdü**.','son','Bir günle kurtulan koloni']]),
  ex='Tarihe “açlık zamanı” diye geçti. İki yol da aynı yere çıkar: gerçekte dönüyorlardı, ırmakta geri çevrildiler.'),
 B('adim','Koloniyi yaşatan yaprak',
  T('Altın yoktu. Şirket batmak üzereydi.',**KIY,a=es(240,yuz='uzgun')),
  ZZ('Tütün, 1612','John Rolfe, Karayip tohumunu dener. Londra bu yaprağa **çılgınca** para verir; sokaklara bile tütün ekilir.',**OVA,a=es(130,t='John Rolfe'),b=yazi(310,190,'🌿',100)),
  ZZ('Toprak','Tütün toprağı birkaç yılda yorar. Hep **yeni** tarla gerekir: yerli toprağına doğru genişleme ve savaş.',**OVA,a=yazi(120,190,'🌿',60),b=ob('ok',200,170,x2=280,y2=170,w=6),c=yazi(360,190,'🌲',80)),
  ZZ('İşçi','Önce yol parasını yıllarca çalışarak ödeyen İngiliz yoksulları. Ağustos 1619’da bir gemi, kaçırılmış **yirmiyi aşkın Afrikalıyı** sattı.',**DNZ,a=ob('gemi',240,226,s=1.5,an='salla')),
  ZZ('Meclis','Aynı yaz, kolonide seçilmiş ilk **meclis** toplandı. Temsil ile kölelik bu ülkeye aynı yıl, aynı ırmaktan girdi.',**ODA,a=es(110),b=es(200,c='#6a5a3a'),c=es(290,c='#4a5a72'),d=ob('belge',400,150,w=90,h=110,t='1619',z1=20)),giris=1),
 A('Kuzeyde başka bir gemi',S_('1620’de **Mayflower** ile gelenler başkaydı: kendi kiliselerini kurmak isteyen aileler. 102 yolcunun yarısı ilk kışı çıkaramadı; kalanlara mısır ekmeyi Tisquantum adlı bir Patuxetli öğretti.','mayflower')),
 tani('İki başlangıç',
  q3('Güneyde tek tek büyük **çiftlikler**, kuzeyde küçük **kasabalar** oluştu. En çok hangi fark yüzünden?',hrt(39.5,-75,1700,goster='jam ply'),['Tütün geniş toprak ister','Kuzeydekiler Güney’e gitmekten korktu','Güneyde ırmak yoktu'],'Kuzeyin taşlı toprağı ve kısa yazı aile çiftliğine uygundu. **Toprak ve ürün**, iki ayrı toplum kurdu. İç Savaş’ın kökü burada.',['','Zaten başka yere gelmişlerdi.','Tersine, ırmaklar tütünü taşıyordu.']),
  q3('Virginia’da kölelik 1619’dan sonra yavaş, **1670’lerden** sonra hızla yayıldı. Hangisi bunu açıklar?',dict(**OVA,a=es(150,t='çiftlik sahibi'),b=yazi(330,190,'🌿',80)),['İngiltere’den gelen işçi azaldı','Tütünün fiyatı düşünce çiftlikler kapandı','Kral emretti'],'İngiltere’de ücretler artınca yoksullar gelmez oldu. Meclisler, köleliği **anneden çocuğa** geçen kalıcı bir hukuk yaptı.',['','Kapanmadı, büyüdü.','Yasaları koloni meclisleri yazdı.'])))

# ───────── 3
cay=D('cay','On üç koloni ve bir çay',10,
 A('1750’de kolonyalı olmak',
  M('Kıyıda dizili on üç koloni. Kuzeyde gemi, balık, kereste; ortada buğday; güneyde tütün ve pirinç. 1775’te iki buçuk milyon insan; beşte biri **köle**.',38.5,-77,2300,bolge='on13',lej='on13',goster='bos ny phi'),
  T('Her koloninin seçilmiş meclisi vardı ve **vergiyi o** koyardı. Londra üç bin mil uzaktaydı, pek karışmıyordu. Yüz elli yıl böyle geçti; insanlar buna alıştı.',yeni=1,**ODA,a=es(110),b=es(200,c='#6a5a3a'),c=es(290,c='#4a5a72'),d=krt('Koloni meclisi','+Vergiyi biz koyarız',395,110,w=170,s=.9))),
 B('adim','Fatura geliyor',
  M('1754–63: İngiltere, Fransa’yı kıtadan çıkarır. Zafer pahalıdır: borç neredeyse **iki katına** çıkar.',41,-84,3300,t='1763: Zafer ve borç',bolge='ing fra',lej='ing fra'),
  ZZ('1765: Pul vergisi','Gazete, sözleşme, iskambil: her kâğıda **pul**. Para küçük, ilke büyük: “Parlamentoda vekilimiz yok, vergimizi nasıl koyar?” Boykotla bir yılda kalktı.',**ODA,a=ob('belge',150,150,w=110,h=140,t='pul',z1=22),b=es(330,yuz='saskin')),
  ZZ('1770: Boston','Askerler, kartopu ve taş atan kalabalığa ateş açar: **beş** ölü. Olayın resmi gazete gazete dolaşır.',**SEH,a=ks(100,c='#a8281e',sapka='silindir'),b=ks(170,c='#a8281e',sapka='silindir'),c=es(330),d=es(400,c='#6a5a3a')),
  S_('16 Aralık 1773: Doğu Hindistan Şirketi’nin çayı **ucuzdur** ama vergisi içindedir. Mohawk kılığına giren kolonicilerin denize attığı sandık sayısı 342.','cay',t='Çay partisi'),
  ZZ('1774: Ceza','Londra Boston limanını kapatır, meclisi askıya alır. Öteki koloniler “**sıra bize gelir**” der; on ikisi Philadelphia’da toplanır.',**SEH,a=ob('gemi',130,226,yelken=0),b=kt(330,120,'LİMAN KAPALI',190,60,'#f0cfc4'))),
 tani('Çay hesabı',
  q3('Yeni yasayla çay **ucuzladı**. Koloniler neden kızdı?',dict(**SEH,a=es(150,yuz='uzgun'),b=yazi(330,190,'🫖',90)),['Ucuz çayı içen vergiyi kabul ederdi','Çayın tadı eskisi kadar güzel değildi','Kahve üreticileri baskı yaptı'],'Mesele kuruş değil **yetki**. Bir de çay kaçakçılığıyla geçinen tüccarların çıkarı vardı; ilke ile çıkar aynı gemideydi.',['','Şikâyet bu değildi.','Kolonilerde kahve yetişmez.']),
  q3('Londra yalnız **Boston’u** cezalandırdı. Beklenmedik sonuç?',hrt(39.5,-75.5,1900,bolge='on13',goster='bos phi'),['Ötekiler Boston’la birleşti','Boston özür diledi, vergiyi hemen ödedi','Koloniler Fransa’ya katıldı'],'Tütüncü Virginia ile tüccar Boston’un ortak yanı azdı. Ortak **korku** onları aynı masaya oturttu.',['','Çay hiç ödenmedi.','Fransa az önce yenilmişti.'])))

# ───────── 4
bag=D('bag','1776: bir bildirge, sekiz yıl savaş',9,
 B('zaman','Tüfekten barışa',
  ZZ('19 Nisan 1775','Askerler Boston yakınında silah aramaya çıkar; köylüler yolu keser. **Lexington**’da kimin ateş ettiği bugün de bilinmez.',i='ilk kurşun',**OVA,a=ks(100,c='#a8281e',sapka='silindir'),b=ks(170,c='#a8281e',sapka='silindir'),c=es(330),d=es(400,c='#6a5a3a')),
  S_('Thomas Jefferson’ın kaleminden: “Bütün insanlar **eşit yaratılmıştır**.” Yazan elin altında yüzlerce köle vardı. Bu cümle, sonraki iki yüz yılın her kavgasında geri gelecek.','bildirge',t='4 Temmuz 1776',i='Bağımsızlık Bildirgesi'),
  S_('Ordu eriyor, askerlerin süresi yılbaşında bitiyor. Washington, Noel gecesi buzlu Delaware’i geçip Trenton’ı basar: 900 dolayında esir. (Resim 75 yıl sonra yapıldı.)','delaware',t='25 Aralık 1776',i='Trenton'),
  M('Kanada’dan inen İngiliz ordusu Saratoga’da teslim olur. Bunu gören **Fransa** 1778’de savaşa girer: para, barut, donanma.',42.3,-74.5,1100,t='Ekim 1777',i='Saratoga',goster='sar bos ny',oklar='-73.4,45.3 -73.4,44.2 -73.6,43.1:#a8281e:5'),
  M('İngiliz ordusu Virginia kıyısında sıkışır: karada Washington ve Fransızlar, denizde Fransız filosu. 1783 barışı sınırı **Mississippi’ye** taşır.',37.6,-77,900,t='Ekim 1781',i='Yorktown',goster='yor',oklar='-75.5,39.5 -76.6,38.2 -76.6,37.4:#2f4a8a:5|-73.6,36.2 -75.4,36.9:#2f4a8a:5')),
 fms('Kim ne istiyordu?','Savaşta herkes aynı tarafta değildi. Beklentiyi tarafla eşle.',[('b','Bağımsızlıkçı'),('i','İngiltere’den yana')],
  ('⚓','Kaçak çay ve şeker getiren Boston tüccarı','b','Londra’nın gümrüğü işini **bitiriyordu**.','Gümrük kimin?'),
  ('⛓️','Virginia’da, İngiliz valinin özgürlük sözü verdiği köle','i','1775’te vali, saflarına katılan kölelere özgürlük vaat etti; binlercesi kaçtı.','Ona kim söz verdi?'),
  ('🌲','Kral’ın batıya yerleşimi yasakladığı toprağın yerlisi','i','Mohawk’ların çoğu **sınırı tutan** kraldan yanaydı.','Yerleşimciyi kim durduruyordu?'),
  ('🏞️','Batıda arazi almış spekülatör','b','Kralın 1763 yasağı toprağını **değersiz** kılıyordu.','Yasak kime zarar?')),
 tani('Nasıl kazandılar?',
  q3('Washington, savaşlarının çoğunu **kaybetti**. Sonunda nasıl kazandı?',dict(**OVA,a=ks(240,c='#2f4a7a',sapka='fotr',t='Washington')),['Orduyu dağıtmadan zaman kazandı','Londra’yı kuşatıp kralı teslim aldı','Sayıca hep daha kalabalıktı'],'İngiltere’nin bütün bir kıtayı tutması gerekiyordu; onun ise **yok olmaması**. Zaman, uzaktan savaşanın aleyhine işler.',['','Okyanusu hiç geçmedi.','Çoğu zaman azdı.']),
  q3('Fransa kralı, **krala karşı** ayaklananlara neden yardım etti?',dict(**ODA,a=ks(150,c='#3a5a9a',sapka='tac',t='Fransa kralı'),b=es(330,t='elçi')),['İngiltere’den öç almak için','Kralsız yönetimleri desteklediği için','Louisiana’yı satmak için'],'Harcadığı para hazinesini çökertti. Altı yıl sonra **kendi** devrimiyle karşılaştı.',['','Kendi ülkesinde tersini yapıyordu.','Satış yirmi yıl sonra ve başkasından.'])))

# ───────── 5
anayasa=D('anayasa','Birbirini durduran üç güç',10,
 A('Birlik ama iplikle bağlı',
  T('Savaştan sonra on üç eyalet, on üç küçük ülke gibiydi. Ortak meclis **vergi** toplayamıyor, borcunu ödeyemiyordu. New York, komşusunun odununa gümrük koydu.',**KGT,a=krt('Ortak meclis, 1786','-Vergi koyamaz\n-Asker toplayamaz\n-Karar için 9 oy gerek',w=290)),
  S_('1787 yazı, Philadelphia: 55 temsilci kapalı pencerelerin ardında dört ay tartışır. Dertleri çift: yeterince **güçlü** bir devlet, ama yeni bir **kral** değil.','anayasa')),
 B('kartlar','Üç kol',
  ZZ('Kongre','Yasayı yapar, parayı verir. İki meclis: **Temsilciler** nüfusa göre, **Senato** her eyaletten iki kişi. Büyük ile küçük eyaletin uzlaşması.',i='yasama',**ODA,a=krt('Kongre','+Yasa ve bütçe\n?Temsilciler: 435\n?Senato: 100')),
  ZZ('Başkan','Yasayı uygular, orduyu yönetir. Beğenmediği yasayı geri çevirir (**veto**); Kongre üçte iki oyla vetoyu aşabilir.',i='yürütme',**ODA,a=krt('Başkan','+Uygular\n+Veto eder\n-Bütçeyi yapamaz')),
  ZZ('Yüksek Mahkeme','Yasanın anayasaya **uygun** olup olmadığına bakar. Üyeyi başkan seçer, Senato onaylar; görev ömür boyudur.',i='yargı',**ODA,a=krt('Mahkeme','+Yasayı iptal edebilir\n-Kendi ordusu yok'))),
 fms('Kim durdurur?','Üçü de birinin elinde olan bir gücü sınırlar. Doğru kola gönder.',[('k','Kongre'),('b','Başkan'),('m','Mahkeme')],
  ('💰','Başkan bir savaş için para istiyor; ama halk savaşa karşı','k','Kesenin ağzı Kongre’de: para yoksa sefer de yok.','Parayı kim verir?'),
  ('📜','Kongre, gazeteleri kapatan bir yasa çıkardı; başkan da imzaladı','m','Yasa anayasanın basın özgürlüğüne aykırıysa mahkeme iptal eder.','İki kol anlaştı; geriye kim kaldı?'),
  ('✋','Kongre az farkla, başkanın yanlış bulduğu bir yasa geçirdi','b','Veto. Üçte iki bulunamazsa yasa düşer.','Yasa imza için kime gider?'),
  ('🚪','Başkanın suç işlediği ortaya çıktı','k','Temsilciler suçlar, Senato yargılar; üçte iki ile görevden alır.','Onu görevden kim alabilir?')),
 A('Kâğıdın karanlık maddesi',
  T('Güney, temsilci sayısı için kölelerini **saydırmak**, ama oy vermemek istedi. Uzlaşma: her köle “beşte üç kişi” sayılacak. Güney onlarca yıl fazladan sandalye aldı.',**KGT,a=krt('1787 uzlaşması','?5 köle = 3 kişi sayılır\n-Oy hakkı yok\n-“Köle” sözcüğü yazılmadı',w=300)),
  T('1791’de on ek madde geldi: söz, basın, din özgürlüğü, adil yargılanma, silah taşıma… Adı **Haklar Bildirgesi**. Anayasa o günden bugüne ancak yirmi yedi kez değişti.',yeni=1,**ODA,a=ob('belge',240,140,w=150,h=180,t='10 ek madde',z1=22))),
 tani('Kilitler',
  q3('Üç kolun birbirini durdurabilmesinin **bedeli** nedir?',dict(**KGT,a=krt('Üç kilit','?Kongre\n?Başkan\n?Mahkeme')),['İşler yavaşlar, bazen kilitlenir','Başkan istediği her yasayı çıkarabilir','Eyaletler yok olur'],'Yazanlar bunu **bile bile** seçti: hızlı bir tirandan, yavaş bir hükümeti yeğlediler. Bütçe kavgasıyla kapanan daireler bu yüzdendir.',['','Tam tersi için kuruldu.','Eyaletler yerinde.']),
  q3('Küçük eyaletler, nüfusa göre meclise razı değildi. Neyle **razı** edildiler?',dict(**KGT,a=krt('Delaware','?Nüfus az\n+Senato: 2 üye\n?Virginia: 2 üye')),['Senato’da eşit iki sandalye','Başkanın hep küçük eyaletten seçilmesi','Vergi muafiyeti'],'Bugün 39 milyonluk Kaliforniya da, 600 binlik Wyoming de Senato’ya **iki** kişi yollar.',['','Böyle bir kural yok.','Verilmedi.'])))

# ───────── 6
secmen=D('secmen','Az oyla başkan olunur mu?',9,
 A('Oy başkana değil, delegeye',
  T('Amerikalı, başkanı doğrudan seçmez. Her eyaletin nüfusuna göre **delegesi** (seçici kurul üyesi) vardır; toplam 538. Çoğunluğu, yani **270’i** toplayan başkan olur.',**KGT,a=cb(110,120,'Kaliforniya','54',c='#5f7fae'),b=cb(210,90,'Teksas','40',c='#5f7fae'),c=cb(310,42,'Pennsylvania','19',c='#5f7fae'),d=cb(410,12,'Wyoming','3',c='#5f7fae')),
  T('48 eyalette kural: o eyalette bir oy fazla alan, delegelerin **hepsini** alır. Yüzde 51 ile yüzde 90 aynı şeydir. Fazladan oylar bir işe yaramaz.',yeni=1,**KGT,a=krt('Bir eyalet','+%51 oy: 20 delege\n+%90 oy: 20 delege\n-%49 oy: 0 delege'))),
 dict(t='amrsecim',h='Yedi ziyaretin var',b='Uydurma bir ülke, altı eyalet. Her ziyaret oyunu bir puan artırır. **35 delege** topla.',eya=[['Büyükova',20,80,38],['Liman',15,60,47],['Göller',12,45,48],['Sahil',10,38,46],['Dağlık',6,18,60],['Çayır',5,14,62]],gez=7,ex='Kazandın, ama ülke genelinde oyların yarısından **azını** aldın. Adayların neden hep aynı birkaç “salıncak” eyalete gittiğini de gördün.'),
 B('soru','Gerçekte oldu mu?',
  ZZ('Az oyla kazanan başkan var mı?','Var: 1876, 1888, 2000 ve 2016’da kazanan, ülke genelinde rakibinden **az** oy aldı. 2000’de seçim, Florida’daki 537 oyla belirlendi.',**KGT,a=krt('Florida, 2000','?Kullanılan: 6 milyon\n+Fark: 537 oy')),
  ZZ('Neden böyle bir kural var?','1787’de küçük eyaletler, köle sayısını da hesaba katmak isteyen Güney ve halkın adayları tanımayacağını düşünenler bu yolda **uzlaştı**.',**ODA,a=es(110),b=es(200,c='#6a5a3a'),c=es(290,c='#4a5a72'),d=es(380,c='#3a4a3a')),
  ZZ('Neden değişmiyor?','Anayasa değişikliği üçte iki Kongre ve eyaletlerin **dörtte üçünü** ister. Savunanlar “küçük eyaletleri korur” der; karşı çıkanlar “her oy eşit değil” der.',**KGT,a=krt('Değişmesi için','?Kongre: 2/3\n?Eyaletler: 38/50'))),
 tani('Kampanya masası',
  q3('Bir eyalette yüzde **64** ile öndesin. Son hafta oraya gider misin?',dict(**KGT,a=cb(150,130,'sen','%64',c='#d97a2b'),b=cb(330,72,'rakip','%36',c='#3f8f82')),['Gitmem, delege zaten benim','Giderim, oyumu yüzde 80’e çıkarırım','Giderim, delege artar'],'Orada bir oy daha **hiç** delege getirmez. Kaliforniyalı ve Teksaslı seçmenin adayları az görmesi bundan.',['','Yüzde 80 de aynı delege.','Sayı oyla artmaz.']),
  q3('Üçüncü bir parti ülkenin **her yerinde** yüzde 15 aldı. Kaç delege?',dict(**KGT,a=cb(110,100,'A','%44',c='#5f7fae'),b=cb(240,93,'B','%41',c='#c8573a'),c=cb(370,34,'C','%15',c='#6a9a6a')),['Büyük olasılıkla sıfır','Yüzde on beşi, yani seksen bir delege','Elli eyaletten birer tane'],'Hiçbir eyalette **birinci** değil. 1992’de Ross Perot yüzde 19 aldı, delegesi sıfırdı. İki partili düzenin bir nedeni bu.',['','Oran değil birincilik sayılır.','İkincilik ödülü yok.'])),tag='Yap')

# ───────── 7
lou=D('lou','1803: bir imzayla iki kat',8,
 A('New Orleans için gittiler',
  M('Dağların batısındaki çiftçi malını **Mississippi**’den indirir. Irmağın ağzı New Orleans, 1800’de Napolyon’un eline geçti. Başkan Jefferson iki elçi yolladı: “Şehri satın alın.”',36,-88,2600,goster='nor',irmak='mississippi ohio',bolge='on13 a83',lej='on13 a83'),
  M('Napolyon Haiti’deki köle ayaklanmasına ordusunu kaptırmıştı, savaş için para gerekiyordu: “**Hepsini** alın.” 15 milyon dolara iki milyon km²; ülke iki katına çıktı.',*UL,yeni=1,bolge='on13 a83 lou',lej='on13 a83 lou',goster='nor'),
  T('Elçilerin yetkisi yalnız **on milyon** ve bir şehirdi. Jefferson da anayasada toprak alma maddesi bulamadı, yine de imzaladı. Orada yaşayan yerlilere kimse sormadı.',yeni=1,**ODA,a=es(130,t='elçi'),b=ks(330,c='#2f3a5a',sapka='fotr',t='Napolyon'))),
 B('zaman','Yürüyerek okyanusa',
  S_('Yüzbaşı **Lewis** ile **Clark**, kırk kadar adamla St. Louis’den ırmağa çıkar. Görev: harita, bitki, halklar ve okyanusa bir su yolu.','lewis',t='Mayıs 1804',i='St. Louis'),
  ZZ('Kış 1804','Mandan köylerinde kışlarlar. Yanlarına Şoşon bir genç kadın katılır: **Sacagawea**, sırtında iki aylık bebeğiyle. Bebekli bir kafile, köylere “savaşa gelmedik” demektir.',i='Mandan köyleri',**OVA,a=es(110),b=es(190,c='#6a5a3a'),c=kd(300,c='#9a6a3a',t='Sacagawea')),
  M('Su yolu yoktur; önlerine **Kayalık Dağlar** çıkar. Şoşonlardan at alırlar. Sacagawea, kabilenin reisinde yıllardır görmediği **kardeşini** tanır.',45.5,-108,2700,t='Ağustos 1805',i='dağlar',goster='stl',irmak='missouri columbia snake',cizgi='-90.2,38.6 -94.6,39.1 -96,41.3 -99.5,44.4 -101.4,47.3 -106.5,48 -111.2,47.5 -113.5,45 -116.3,46.4 -121,45.6 -123.9,46.2:#b5302a:4:1'),
  ZZ('Kasım 1805','“Okyanus göründü! Ne sevinç!” On üç bin km’lik gidiş dönüşte bir kişi öldü, o da **apandisitten**. Harita artık boş değildi; arkasından tüccar ve yerleşimci gelecekti.',i='Büyük Okyanus',**KIY,a=es(140,el=1),b=es(230,c='#6a5a3a',el=1),c=yazi(375,195,'🌊',100))),
 ilk('Alımlar haritası',38.5,-96.5,4900,('LA','Alışverişin asıl hedefi olan **liman** hangi eyalette? Haritada dokun.','Louisiana. Irmağın ağzını tutan, içerideki bütün çiftçileri tutar.'),('FL','1819’da İspanya’dan alınan **yarımada**?','Florida.'),('MO','Keşif kolunun yola çıktığı eyalet?','Missouri: St. Louis, batının kapısı.'),('OR','Vardıkları okyanus kıyısı?','Columbia Irmağı’nın ağzı, bugünkü Oregon.')),
 tani('Pazarlık',
  q3('Bir **şehir** için on milyona yetkin var. Karşı taraf üç aydır suskunken “bütün ülkeyi 15 milyona al” diyor; Washington’a sormak aylar sürer.',dict(**ODA,a=es(130,t='sen'),b=ks(330,c='#2f3a5a',sapka='fotr',t='Fransız bakan')),['Aynı masada kabul ederim','Yetkim yok, Washington’a mektup yazarım','Yalnız şehri isterim'],'Elçiler de öyle yaptı. İki ay sonra Napolyon **vazgeçmiş** olabilirdi. Mektubun gidip gelmesi üç ay sürerdi.',['','Teklif bekler mi?','Şehri tek başına satmıyordu.']),
  q3('Haiti’de köleliğe karşı ayaklanma olmasaydı bu satış **olur muydu**?',dict(**DNZ,a=ob('gemi',240,226,s=1.4,an='salla')),['Büyük olasılıkla olmazdı','Yine olurdu, çünkü iki ülkenin ilgisi yok','Daha ucuza olurdu'],'Napolyon Louisiana’yı Haiti’nin şekerini **besleyecek** ambar olarak düşünüyordu. Haiti gidince ambarın anlamı kalmadı.',['','İlgisi vardı: şeker ve buğday.','Neden satsındı ki?'])))

# ───────── 8
yol=D('yol','Beş ay, bir vagon',10,
 A('Önce, yolun önündekiler',
  T('Güneydoğuda Cherokee’lerin kendi alfabesi, gazetesi, anayasası vardı. Topraklarında altın bulundu. 1830’da Kongre, **beş oy** farkla “yerlileri batıya taşıma” yasasını geçirdi.',**KGT,a=krt('Cherokee, 1828','+Kendi alfabesi\n+Gazete\n+Anayasa\n-Topraklarında altın')),
  S_('1838’de asker evleri bastı, on altı bin Cherokee yürütüldü. Dört bin dolayında ölü tahmin edilir. Onlar buna **Gözyaşı Yolu** dedi.','gozyasi'),
  M('Ama yerleşimciler oraya da sığmadı. 1840’larda yeni bir söz çıktı: “**Açık kader**”, yani kıtanın okyanusa kadar bizim olması alın yazısı. Yol, Missouri’den Oregon’a 3.200 km.',42,-106,3300,yeni=1,goster='oreg stl',cizgi='-94.4,39.1 -98.5,40.7 -104.5,42.2 -108.9,42.4 -112.4,43 -117,44.4 -119.5,45.6 -122.6,45.4:#7a3a20:5:1')),
 dict(t='amrvagon',h='Vagonunu hazırla',b='Dört kişilik ailesiniz, günde **4 kilo** yiyecek. Ot nisan sonunda çıkar, dağlar ekim ortasında kapanır.',ex='Gerçekte vagonlar da nisan sonu–mayıs başı çıkardı. 400 bin kişi bu yollardan geçti; yirmi beşte biri öldü. En büyük katil saldırı değil **kolera**ydı.'),
 B('kartlar','Filmlerin göstermediği',
  ZZ('Yürüyerek','Vagon eşya taşırdı; insan **yanında yürürdü**. Üç bin kilometre, bir yetişkine iki üç çift ayakkabı.',i='ayak',**OVA,a=kd(130),b=ks(210,s=.65),c=es(290),d=ks(360,s=.55,c='#8a6a3a')),
  ZZ('At değil öküz','Öküz yavaş, ama güçlü, ucuz, kuru ot yer ve **çalınmaz**.',i='motor',**OVA,a=yazi(150,195,'🐂',100),b=yazi(320,195,'🐂',100)),
  ZZ('Tezek','Ağaçsız ovada ateş, kuru **bizon tezeğiyle** yakılırdı. Çocukların akşam işi: çuvalla toplamak.',i='ateş',**OVA,a=ks(150,s=.7),b=ks(230,s=.65,c='#7a5a3a'),c=yazi(360,195,'🔥',80)),
  ZZ('Yerlilerle','Yolculukların çoğunda ilişki **ticaretti**: at, balık, kılavuzluk. Çatışma, yol kalabalıklaşıp ot ve av bitince arttı.',i='karşılaşma',**OVA,a=es(90),b=yazi(240,150,'🐟 ⇄ 👕',40),c=ks(390,c='#9a6a3a'))),
 tani('Yolda',
  q3('Kampta su, önceki yüz vagonun kullandığı **aynı** dereden. Ne yaparsın? (Mikrop henüz bilinmiyor.)',dict(**OVA,a=kd(150,t='sen'),b=yazi(330,195,'🫖',90)),['Çay kaynatır, yalnız onu içeriz','Bulanık değilse içeriz, tadına bakarız','Tuz atarız'],'Bilmeden doğruyu yapanlar oldu: çay ve kahve içen çocuklar daha az öldü. **Kaynatmak** kolera mikrobunu öldürür.',['','Kolera suyu berrak olabilir.','Tuz bu mikrobu öldürmez.']),
  q3('Yol kenarında dolaplar, sobalar, bir **piyano** duruyor. Neden?',dict(**OVA,a=yazi(150,195,'🎹',90),b=yazi(330,195,'🪑',80)),['Öküzler yorulunca atıldı','Yerlilere armağan olarak bırakıldı','Hırsızlar düşürdü'],'Dağa gelince herkes aynı hesabı yaptı: **un mu, piyano mu?** Vagonu baştan hafif yükleyen kazandı.',['','Kimse piyano istemedi.','Kimse piyano çalmazdı.'])),tag='Yap')

# ───────── 9
altin=D('altin','Denizden denize',9,
 B('zaman','On iki yılda Büyük Okyanus’a',
  M('Meksika’nın kuzey eyaleti **Teksas**’a on binlerce Amerikalı yerleşmişti. Meksika köleliği yasaklayınca ve yönetimi sıkılaştırınca ayrıldılar; 1836’da bağımsız cumhuriyet oldular.',30.5,-99,2300,t='1836',i='Teksas',bolge='tex',lej='tex'),
  M('ABD Teksas’ı alır. Sınır nerede? İki ülke iki ayrı **ırmak** gösterir. Başkan Polk askeri ikisinin arasına yollar; çatışma çıkar, savaş ilan edilir.',30,-99,2300,t='1845–46',i='savaş',bolge='tex lou',irmak='riogrande',lej='tex'),
  M('Amerikan ordusu Meksiko’ya girer. Meksika, topraklarının **yarısından fazlasını** 15 milyon dolara bırakır. Oregon da İngiltere’yle paylaşılmıştır.',*UL,t='1848',i='barış',bolge='on13 a83 lou flo tex ore mxc gad',lej='lou tex ore mxc'),
  S_('Barış imzalanmadan dokuz gün önce, Kaliforniya’da bir değirmen arkında **altın** parladı. Bunu masadaki hiç kimse bilmiyordu.','altin',t='24 Ocak 1848',i='altın')),
 B('kartlar','1849’cular',
  ZZ('Kim zengin oldu?','İlk gelen birkaç bin kişi. Sonrakiler günde birkaç dolar kazandı, bir yumurtaya **bir dolar** ödedi.',i='madenci',**OVA,a=es(150,yuz='uzgun',t='madenci'),b=yazi(320,195,'🥚',80)),
  ZZ('Kürek satan','Sam Brannan altını bağıra bağıra duyurdu; ama önce çevredeki bütün **kürekleri** satın almıştı. Kaliforniya’nın ilk milyoneri oldu.',i='tüccar',**SEH,a=es(150,t='Brannan',el=1),b=yazi(320,195,'⛏️',90)),
  ZZ('Bir şehir','San Francisco: 1848’de bin kişi, 1850’de **yirmi beş bin**. Limanda tayfası altına kaçmış yüzlerce gemi; bazıları otel, bazıları dolgu oldu.',i='liman',**DNZ,a=ob('gemi',110,226,yelken=0),b=ob('gemi',240,226,yelken=0),c=ob('gemi',370,226,yelken=0)),
  ZZ('Bedeli','Kaliforniya yerlileri 1848’de yaklaşık yüz elli bindi, 1870’te **otuz bin**. Hastalık, açlık ve eyaletin parasını ödediği silahlı çeteler.',i='yerliler',**KGT,a=cb(150,135,'1848','150 bin',c='#c8a05a'),b=cb(330,27,'1870','30 bin',c='#c8573a'))),
 tani('Altın mantığı',
  q3('1849’da limana indin, cebinde 200 dolar. **En güvenli** kazanç?',dict(**SEH,a=es(150,t='sen'),b=ob('gemi',360,228,yelken=0)),['Madencilere yemek ve bot satmak','Herkes gibi en yakın dereye koşmak','Bulunan altını beklemek'],'Levi Strauss da kumaş satarak kaldı; sağlam iş pantolonu sonra geldi. **Kalabalık** bir yere koşuyorsa, yolda satılacak bir şey vardır.',['','Dere senden önce gelenle dolu.','Beklemek para yer.']),
  q3('Kaliforniya 1850’de **köleliksiz** eyalet olarak katılmak istedi. Neden Washington karıştı?',hrt(*UL,bolge='on13 a83 lou tex mxc ore flo',boladi=1),['Senato’daki denge bozuluyordu','Kaliforniya başkentten çok uzaktı','Altının vergisi ödenmemişti'],'Köleci 15, köleliksiz 15 eyalet vardı. Her yeni eyalet **iki** senatör demek. Kazanılan toprak, evdeki kavgayı büyüttü.',['','Uzaklık sorun edilmedi.','Kavga vergi değildi.'])))

# ───────── 10
pamuk=D('pamuk','Pamuk ve zincir',9,
 A('Bir makine, dört milyon insan',
  T('1790’larda kölelik azalıyor sanılıyordu. 1793’te Eli Whitney’in **çırçırı** pamuğun çekirdeğini elli kat hızlı ayıkladı. Darboğaz artık toplamaktı: tarla ve insan.',**KGT,a=cb(90,18,'1790','700 bin',c='#c8a05a'),b=cb(190,40,'1810','1,2 mn',c='#c8854a'),c=cb(290,80,'1830','2 mn',c='#c8653a'),d=cb(390,150,'1860','4 mn',c='#a8402a'),e=yazi(130,60,'köle sayısı',17)),
  T('1860’ta ülkenin dışarı sattığı malın yarısından çoğu **pamuktu**. Manchester’da dokunur, New York’ta sigortalanırdı. Kuzey köle çalıştırmıyordu, ama parası bu zincirin içindeydi.',yeni=1,**KGT,a=kt(90,130,'Güney:\ntarla',120,70,'#ecd9bf'),b=kt(240,130,'New York:\nbanka',120,70,'#dbe4f0'),c=kt(390,130,'Manchester:\nfabrika',130,70,'#e4dccb'))),
 B('soru','Nasıl bir hayattı?',
  ZZ('Gün nasıl geçerdi?','Pamuk zamanı gün doğumundan karanlığa. Akşam **tartı**: eksik çıkan kırbaçlanırdı. Kota kişiye göreydi; bir gün çok toplayan, ertesi gün onu tutturmak zorundaydı.',**OVA,a=ks(110,c='#8a7a5a'),b=kd(210,c='#8a7a5a'),c=ks(310,c='#7a6a4a'),d=yazi(420,190,'⚖️',60)),
  ZZ('En çok neden korkulurdu?','**Satılmaktan.** Kıyıdan yeni pamuk ovalarına bir milyon dolayında insan götürüldü. Evliliğin hukuki değeri yoktu; anne bir yana, çocuk bir yana.',**KGT,a=krt('Açık artırma ilanı','-Anne: 700 $\n-Çocuk, 8 yaş: 350 $\n?Ayrı ayrı satılır',w=290)),
  S_('Çok oldu. Çoğu yavaşlatma, saklanma, gece okuma öğrenme. **Frederick Douglass** ekmek karşılığı sokak çocuklarından harf öğrendi, 1838’de kaçtı, ülkenin en ünlü konuşmacısı oldu.','douglass',t='Direniş oldu mu?'),
  S_('Harriet **Tubman** kaçtıktan sonra 13 kez geri dönüp yetmiş kadar insanı çıkardı. Gece yürünür, Kutup Yıldızı izlenir, güvenli evlerde uyunurdu: “Yeraltı Demiryolu”.','tubman',t='Nasıl kaçılırdı?')),
 kk('Ohio’da bir çiftçisin','Kuzey kıyısı, 1851',
  dict(z='Kasım gecesi',b='Kapıda ıslak bir kadın ve çocuk: ırmağı geçmişler. Yeni yasaya göre **yardım eden** altı ay hapis ve bin dolar ceza alır.',a=dict(**dict(zf=ob('fon',240,145,z=-9,c='#1f2a44'),zz=ob('zemin',240,240,z=-8,c='#3a4a44')),a=ob('ev',110,238),b=kd(260,yuz='uzgun'),c=ks(330,s=.6)),
   o=[['Ambara alırım, sabah kuzeye götürürüm','Beşinci güvenli evdiniz. On gün sonra **Kanada’daydılar**.'],['Kapıyı açmam','Köpek sesleri ırmak boyunca uzaklaştı. Ne olduğunu **hiç** öğrenmedin.']]),
  dict(z='Sabah',b='Silahlı iki avcı, yanlarında federal memur: “Arama **iznimiz** var.” Yasa seni de yardıma zorluyor.',a=dict(),
   o=[['“Bir şey görmedim” derim','Komşular da aynı şeyi söyledi. Yasa, Kuzey’i tarafsız kalmaktan **çıkarmıştı**.','son','Kasabanın suskunluğu'],['Yolu gösteririm','Yasaya uydun. Kasabada kimse bir daha seninle **konuşmadı**.','son','Yasal ve yalnız']]),
  ex='1850’nin Kaçak Köle Yasası, “orada olup biten” köleliği Kuzeylinin **kapısına** getirdi.'),
 tani('Zincirin halkaları',
  q3('Çırçır, insan emeğini **azaltan** bir makineydi. Kölelik neden arttı?',dict(**OVA,a=yazi(240,190,'⚙️',110)),['Pamuk kârlı oldu, tarla büyüdü','Makineyi çalıştırmak için kalabalık gerekiyordu','Whitney köle ticareti yapıyordu'],'Bir halka hızlanınca yük **sonraki** halkaya biner. Ayıklama ucuzladı, toplama kıymete bindi.',['','Birkaç kişi yeterdi.','Öğretmen ve mucitti.']),
  q3('Güney’de beyaz ailelerin yaklaşık **dörtte biri** köle sahibiydi. Ötekiler düzeni neden savundu?',dict(**OVA,a=es(150,t='küçük çiftçi'),b=ob('ev',330,238)),['Bir gün sahip olma umudu ve ırk üstünlüğü','Hepsi büyük çiftliklerde kâhya olduğundan','Oy hakları yoktu'],'Düzen, en yoksul beyaza bile “sen **altta** değilsin” diyordu. Bu duygu, köleliğin bitişinden sonra da sürdü.',['','Çoğu kendi tarlasındaydı.','Beyaz erkeklerin vardı.'])))

# ───────── 11
ayrilik=D('ayrilik','Kırk yıllık çatlak',8,
 B('zaman','Her yeni eyalet bir kavga',
  M('Missouri köleci katılır, karşılığında Maine köleliksiz. Haritaya bir **çizgi** çekilir: kuzeyinde kölelik yok.',38.5,-88,3400,t='1820',i='Missouri uzlaşması',il='MO ME',cizgi='-94.6,36.5 -103,36.5:#b5302a:5:1'),
  M('Kongre çizgiyi siler: “Orada yaşayanlar **oylasın**.” İki taraf da Kansas’a silahlı göçmen yollar. Kasabalar yakılır.',39,-97,1700,t='1854',i='Kanlı Kansas',il='KS NE'),
  ZZ('1857','Köleliksiz bölgede yaşamış Dred Scott özgürlüğü için dava açar. Yüksek Mahkeme: siyahlar **yurttaş olamaz**, Kongre de köleliği hiçbir bölgede yasaklayamaz.',i='Dred Scott',**ODA,a=ks(150,c='#5a4a3a',yuz='uzgun',t='Dred Scott'),b=ks(330,c='#1d1d22',t='yargıç')),
  S_('Yeni Cumhuriyetçi Parti’nin adayı, sınır kulübesinde doğmuş avukat **Abraham Lincoln**: “Köleliğe dokunmam, ama **yayılmasına** izin vermem.” Oyların yüzde kırkıyla, Güney’de sandıkta adı bile yokken seçilir.','lincoln',t='Kasım 1860',i='Lincoln'),
  M('Güney Carolina altı hafta sonra ayrılır; on eyalet izler. 12 Nisan 1861’de Charleston limanındaki **Sumter** kalesine top atılır.',36,-86,3100,t='1861',i='ayrılış',bolge='kon sin bir',lej='kon sin bir')),
 A('Neden savaştılar?',
  T('Ayrılan eyaletler nedenlerini **yazdı**. Mississippi: “Durumumuz bütünüyle kölelik kurumuyla özdeştir.” Lincoln’ün ilk hedefi ise köleliği bitirmek değil, **birliği** korumaktı.',**KGT,a=krt('Mississippi, Ocak 1861','?“Durumumuz, kölelik\n?kurumuyla bütünüyle\n?özdeştir.”',w=270)),
  T('Sonradan “eyalet hakları içindi” diyenler çok oldu. Soru şudur: **hangi** hakkı? Belgelerde en sık geçen, köle sahibi olma hakkıdır.',yeni=1,**ODA,a=ob('belge',150,140,w=110,h=150,t='eyalet hakkı',z1=17),b=yazi(330,170,'?',90))),
 tani('Lincoln’ün masası',
  q3('Dört köleci **sınır** eyaleti (Kentucky, Missouri, Maryland, Delaware) ayrılmadı. İlk yıl köleliği kaldırdığını duyurur musun?',hrt(38,-87,2600,bolge='kon sin bir',lej='kon sin bir'),['Şimdi değil; onları kaybederim','Hemen duyururum, doğru olan budur','Köleliği savunurum'],'Maryland giderse başkent **kuşatılmış** olur. “Tanrı benimle olsun isterim, ama Kentucky **benimle olmalı**” dediği anlatılır.',['','Doğru, ama savaşı kaybettirebilir.','Buna da inanmıyordu.']),
  q3('Lincoln Güney’de köleliğe dokunmayacağını söyledi. Güney neden **yine de** ayrıldı?',dict(**KGT,a=cb(150,75,'köleci','15 eyalet',c='#d9956f'),b=cb(330,90,'köleliksiz','18 eyalet',c='#7d9fd0')),['Yayılmazsa azınlıkta kalacaktı','Lincoln’ün boyu onları ürküttü','Pamuk para etmiyordu'],'Yeni eyaletler köleliksiz oldukça Senato, mahkeme, sonunda **anayasa** değişebilirdi. Korkuları bugüne değil, yarına dairdi.',['','Uzundu ama hayır.','En pahalı günleriydi.'])))

# ───────── 12
icsavas=D('icsavas','İç Savaş, 1861–65',10,
 A('Kâğıt üstünde kolay',
  T('Kuzey: 22 milyon insan, fabrikaların yüzde doksanı, rayların üçte ikisi. Güney: 9 milyon; üç buçuk milyonu **köle**. Ama Güney’in kazanması gerekmiyordu; **yenilmemesi** yeterdi.',**KGT,a=cb(110,140,'Kuzey','22 mn kişi',c='#7d9fd0'),b=cb(200,57,'Güney','9 mn',c='#d9956f'),c=cb(320,140,'Kuzey','rayın %70’i',c='#7d9fd0'),d=cb(410,60,'Güney','%30',c='#d9956f')),
  M('Kuzey’in planı bir **yılan**: kıyıyı ablukaya al, Mississippi’yi kes, sık. Gazeteler “fazla yavaş” diye alay etti. Dört yıl sonra savaş tam böyle bitti.',34,-86,2700,bolge='kon sin bir',goster='vic get was',oklar='-74.5,37.5 -76.5,33.5 -79.8,31 -79,26.5 -82.5,24.3 -86.5,28.6 -89,28.8:#2f4a8a:5|-89.3,37 -90,35 -91.2,32.5 -90.5,30.2:#2f4a8a:5',yeni=1)),
 B('zaman','Dönüm noktaları',
  ZZ('Eylül 1862','**Antietam**: Amerikan tarihinin en kanlı tek günü, 23 bin ölü, yaralı, kayıp. Lincoln beklediği yarım zaferi bulur.',i='Maryland',**OVA,a=ks(110,c='#2f4a7a',sapka='kasket',sc='#2f4a7a'),b=ob('amrtop',210,238),c=ob('amrtop',330,238,ters=1),d=ks(420,c='#8a8a84',sapka='kasket',sc='#8a8a84')),
  ZZ('1 Ocak 1863','**Özgürlük Bildirisi**: ayaklanan eyaletlerdeki köleler özgürdür. Sınır eyaletlerini kapsamaz; ama ordu ilerledikçe köle kaçar, ve 180 bin siyah asker Kuzey ordusuna yazılır.',i='bildiri',**ODA,a=ks(130,c='#1d1d22',sapka='silindir',sakal=1,t='Lincoln'),b=ob('belge',330,140,w=120,h=150,t='özgürdür',z1=19)),
  S_('Güney’in generali Lee, savaşı Kuzey toprağına taşır. Üç gün, elli bin kayıp. Lee geri çekilir. Ertesi gün Vicksburg düşer: **ırmak Kuzey’in**.','gettys',t='1–3 Temmuz 1863',i='Gettysburg'),
  M('General Sherman Atlanta’dan denize yürür: ray söker, ambar yakar. Amaç orduyu değil, savaşı **besleyeni** bitirmek.',32.8,-83,900,t='Güz 1864',i='denize yürüyüş',oklar='-84.4,33.7 -83,32.9 -81.2,32.1:#2f4a8a:6',yaz='Atlanta@-85.2,34.3|Savannah@-80.4,31.6'),
  ZZ('Nisan 1865','9 Nisan: Lee teslim olur. 14 Nisan: Lincoln **tiyatroda** vurulur. Aralıkta anayasanın 13. ek maddesi köleliği bütün ülkede kaldırır.',i='son',**ODA,a=ks(150,c='#8a8a84',sakal=1,t='Lee'),b=ks(330,c='#2f4a7a',sakal=1,t='Grant'))),
 A('698 bin mezar',
  T('Yeni nüfus çalışması 698 bin asker ölüsü hesaplıyor; eski kitaplarda 620 bin yazar. Üçte ikisi kurşundan değil **hastalıktan**: kirli su, tifo, kızamık. ABD’nin en ölümcül savaşı hâlâ budur.',**KGT,a=cb(110,140,'İç Savaş','698 bin',c='#a8402a'),b=cb(240,81,'2. Dünya S.','405 bin',c='#8a9aba'),c=cb(370,12,'Vietnam','58 bin',c='#8a9aba'))),
 tani('Generalin haritası',
  q3('Mississippi’yi tutan **Vicksburg** neden Richmond kadar önemli?',hrt(34,-89,1900,bolge='kon sin bir',goster='vic nor',irmak='mississippi'),['Güney’i ikiye böler','Güney’in başkenti orasıdır','Kuzey’in erzakı oradaydı'],'Teksas’ın sığırı, Arkansas’ın askeri karşıya **geçemez** olur; Kuzey’in buğdayı da denize iner.',['','Başkent Richmond’du.','Orası Güney’indi.']),
  q3('İngiltere’nin fabrikaları Güney **pamuğuna** muhtaçtı. Bildiriden sonra Güney’in yanında savaşa girmesi neden zorlaştı?',dict(**ODA,a=ks(150,c='#3a3a5a',sapka='silindir',t='İngiliz bakan'),b=yazi(330,185,'🏭',90)),['Köleliği savunmuş olacaktı','İngiltere’nin savaşacak gemisi kalmamıştı','Pamuk tarladan kalkmıştı'],'Kendi köleliğini 1833’te kaldırmış bir halka bunu anlatamazdı. Bildiri, cephe kadar **diplomaside** de kazandırdı.',['','Dünyanın en büyük filosu.','Mısır ve Hindistan’dan geldi ama tarla duruyordu.'])))

# ───────── 13
sonra=D('sonra','Özgür, ama eşit değil',9,
 A('On iki yıllık bahar',
  T('Dört milyon insan özgür, ama topraksız. Yine de olanlara bak: okullar doldu, iki bin dolayında siyah **görevli** seçildi, Kongre’ye on altı siyah üye girdi. Buna **Yeniden Kuruluş** denir.',**ODA,a=ks(110,c='#3a4a6a'),b=kd(200,c='#6a4a5a'),c=ks(280,c='#5a5a3a',s=.7),d=krt('Okul','+Gündüz çocuk\n+Gece anne baba',400,120,w=160,s=.9)),
  T('Üç ek madde: 13. kölelik **bitti**, 14. burada doğan herkes **yurttaş** ve yasa önünde eşit, 15. ırk nedeniyle **oy** engellenemez. Kâğıt tamdı.',yeni=1,**KGT,a=krt('Ek maddeler','+13: kölelik yok\n+14: yurttaşlık, eşitlik\n+15: oy hakkı'))),
 B('adim','Kâğıt nasıl delindi?',
  T('1877’de siyasi pazarlıkla son federal askerler Güney’den çekildi. Haklar **geri** alınmadı; kullanılamaz yapıldı.',**OVA,a=ks(150,c='#2f4a7a',sapka='kasket',sc='#2f4a7a'),b=ob('ok',230,190,x2=400,y2=190,w=6)),
  ZZ('Borçla bağla','**Ortakçılık**: toprak sahibinin tarlasında, onun tohumuyla. Hasat payı borcu karşılamaz; borçlu gidemez.',**KGT,a=krt('Yıl sonu hesabı','+Pamuk payın: 120 $\n-Tohum, erzak borcu: 145 $\n-Kalan borç: 25 $',w=310)),
  ZZ('Sandığa sokma','“Irk” demeden: **oy vergisi**, okuma sınavı, “deden oy vermiş mi?” kuralı. Louisiana’da 130 bin siyah seçmenden sekiz yılda bin üç yüz kaldı.',**KGT,a=cb(150,140,'1896','130 bin',c='#6a9a6a'),b=cb(330,8,'1904','1.300',c='#c8573a')),
  ZZ('Korkut','Ku Klux Klan ve **linç**: yargısız öldürme. 1877–1950 arası dört binden çok siyah kurban belgelendi.',**dict(zf=ob('fon',240,145,z=-9,c='#1f2436'),zz=ob('zemin',240,240,z=-8,c='#2c3440')),a=ob('ev',240,238)),
  ZZ('Ayır','Vagon, okul, çeşme ayrı. 1896’da Yüksek Mahkeme onayladı: “**ayrı ama eşit**”. Ayrıydı; eşit hiç olmadı.',**SEH,a=ob('dukkan',120,238,s=.7,ad='BEYAZ'),b=ob('dukkan',350,238,s=.5,ad='SİYAH')),giris=1),
 fms('Hangi yöntem?','Oy hakkı kâğıtta duruyor. Her engel nereden vuruyor?',[('p','Para'),('b','Bilgi'),('k','Korku')],
  ('💵','Sandığa girmek için birikmiş yıllık vergiyi öde','p','Ortakçının nakit parası yoktu. Yoksul beyazı da eledi.','Cebinde ne yok?'),
  ('📖','“Anayasanın şu maddesini memura açıkla”','b','Yeterli mi, memur karar verir. Beyaza kolay madde sorulurdu.','Kim not veriyor?'),
  ('🔥','Oy verenlerin adı gazetede çıkar, gece kapı çalınır','k','Yasa değil, **komşu** engelliyor.','Ceza nereden?'),
  ('🏠','“Oy verirsen tarladan çıkarsın”','p','İşi ve evi veren aynı kişi olunca oy da onun elindedir.','Neyini kaybedersin?')),
 tani('1896’dan bakınca',
  q3('Anayasa eşitlik diyor, mahkeme ayrımı onaylıyor. Bu **ne zaman** döner?',dict(**ODA,a=ob('belge',150,140,w=110,h=150,t='1896',z1=24),b=yazi(330,170,'→ ?',60)),['Mahkeme kararını değiştirince','Hiçbir zaman, karar ölümsüzdür','Başkan isterse ertesi gün'],'**58 yıl** sonra, 1954’te. Aynı cümleyi, aynı maddeyi okuyup tersini söyledi. O derse geleceğiz.',['','Mahkeme kendi kararını bozabilir.','Başkanın böyle bir yetkisi yok.']),
  q3('Güney’den Kuzey’e göç 1910’da **patladı**. En güçlü iki neden?',hrt(38,-86,2700,bolge='kon',goster='chi det ny',oklar='-90.3,33 -89,37 -87.8,41.2:#5a3a8a:6|-81,33.5 -77,37.5 -74.4,40.3:#5a3a8a:6|-86,33.5 -84.5,38.5 -83.3,41.8:#5a3a8a:6'),['Linç ve kuzeydeki fabrika işi','Kuzeyin havası ve daha ucuz evleri','Mahkeme kararı ve bedava tren'],'Altmış yılda **altı milyon** kişi. Chicago’nun blues’u, Harlem’in cazı, Detroit’in fabrikaları bu yolculukla dolacak.',['','Kiralar yüksek, kış sertti.','Bileti kendileri ödedi.'])))
