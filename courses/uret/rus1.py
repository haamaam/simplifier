"""Rusya, birinci yarı: harita, yerler, 862'den 1916'ya. rusya.py kullanır.
Sınırlar yaklaşık (rus_veri.py: bugünkü il parçalarından). Tartışmalı sayılar metinde öyle söylenir."""
from ortak import *
from osmanli_ortak import M,gez
F=FF('rus-')
H=json.load(open(f'{KOK}/uret/veri/rus-harita.json',encoding='utf-8'))
def bl(ad,renk,il,x,y,lej=None): return dict(ad=ad,lej=lej or ad.replace('\n',' '),renk=renk,il=il,x=x,y=y)
RU='#7f9fc4';KZ='#c9826a';YS='#a9c08a';SR='#d9b45a';MR='#a894c4'
BUG='MOS NOV TVE YAR RYA PSK SMO LEN KAZN AST PER BOZ URA KAF KAFD KAL SIBB SIBD TUV AMU SAH'
P1533='MOS NOV TVE YAR RYA PSK SMO';P1584=P1533+' KAZN AST PER URA';P1689=P1584+' BOZ SIBB SIBD UKS'
P1725=P1689+' EST LVA LEN';P1796=P1725+' UKK KIR UKG BLR LTU KAF'
P1914=P1796+' FIN POLR MDA GEO ARM AZE KAFD KAZ UZB TKM KGZ TJK AMU SAH'
P1945=' '.join(k for k in P1914.split() if k not in ('FIN','POLR'))+' KAL UKB TUV'
H['bolge']=dict(
 kiev=bl('Kiev Rus’u',SR,'NOV PSK LEN TVE MOS YAR RYA SMO UKS UKG BLR UKB',31,54,'Kiev Rus’u, 1050 dolayı'),
 orda=bl('Altın Orda',KZ,'BOZ AST KAZN KAF UKK KIR KAZ URA',52,48.5,'Altın Orda, 1300 dolayı'),bagli=bl('haraç ödeyen\nknezlikler',YS,'NOV TVE MOS YAR RYA PSK SMO',38,57.5,'Haraç ödeyen Rus knezlikleri'),
 m1462=bl('Moskova',RU,'MOS',38,55.8,'Moskova Knezliği, 1462'),m1533=bl('Moskova\nDevleti',RU,P1533,38,58.5,'Moskova Devleti, 1533'),m1584=bl('Rus Çarlığı',RU,P1584,46,57,'Rus Çarlığı, 1584'),
 m1689=bl('Rus Çarlığı',RU,P1689,90,62,'Rus Çarlığı, 1689'),m1725=bl('Rusya\nİmparatorluğu',RU,P1725,90,62,'Rusya İmparatorluğu, 1725'),m1796=bl('Rusya\nİmparatorluğu',RU,P1796,90,62,'Rusya İmparatorluğu, 1796'),
 m1914=bl('Rusya\nİmparatorluğu',RU,P1914,90,62,'Rusya İmparatorluğu, 1914'),kirh=bl('Kırım\nHanlığı',KZ,'KIR UKK',33.5,46.8,'Kırım Hanlığı (Osmanlı’ya bağlı)'),leh=bl('Lehistan-\nLitvanya',MR,'POLR POLB LTU BLR UKG UKB',24,52.5,'Lehistan-Litvanya'),isv=bl('İsveç',SR,'SWE FIN EST LVA LEN',16,62,'İsveç ve elindeki kıyılar'),
 ss=bl('Sovyetler\nBirliği',KZ,P1945,90,62,'Sovyetler Birliği (1945 sonrası sınırıyla)'),peyk=bl('Varşova\nPaktı',SR,'POLR POLB CZE HUN ROU BGR',21,49,'Moskova’ya bağlı Doğu Avrupa ülkeleri (Doğu Almanya ile)'),
 bug=bl('Rusya',RU,BUG,90,62,'Rusya Federasyonu'),kirim=bl('Kırım',YS,'KIR',34.3,45.2,'Kırım (kime ait olduğu tartışmalı)'),
 ukr=bl('Ukrayna',SR,'UKS UKG UKB UKK',31,49.3,'Ukrayna'),bal=bl('Baltık\nülkeleri',MR,'EST LVA LTU',25,57,'Baltık ülkeleri'),ort=bl('Orta Asya',YS,'KAZ UZB TKM KGZ TJK',66,46,'Orta Asya cumhuriyetleri'),kfk=bl('Güney\nKafkasya','#8fb8b0','GEO ARM AZE',45,41.3,'Güney Kafkasya'),bel=bl('Belarus','#c9a07a','BLR',28,53.5,'Belarus'),mol=bl('Moldova','#b0b85a','MDA',28.5,47,'Moldova'))
H['yazi']=[['Karadeniz',34.5,43.3,500,5000,0,12.5,'su'],['Baltık\nDenizi',19.6,57.4,500,4500,0,12,'su'],['Hazar\nDenizi',50.5,42.2,500,5000,0,12,'su'],['Kuzey Buz\nDenizi',75,75.5,3000,12000,0,12.5,'su'],['Ohotsk\nDenizi',149,55,1500,8000,0,12,'su'],['Ladoga\nGölü',31.4,60.9,200,900,0,11.5,'su'],['Baykal\nGölü',110.4,54.2,500,3000,0,11.5,'su']]
P=lambda la,lo:(round((lo-H['b0'])*H['kx']),round((H['e0']-la)*H['ky']))
YER={
'mos':('Moskova','Moskova Irmağı kıyısı',55.75,37.62,'1147’de ilk kez anıldı','Küçük bir ahşap kaleden bugünkü başkente.','rus-kizil'),
'len':('Leningrad','Neva ağzı',59.94,30.31,'8 Eylül 1941 – 27 Ocak 1944','Petersburg’un Sovyet dönemindeki adı. 872 gün kuşatıldı.'),
'pet':('Petrograd','Neva ağzı',59.94,30.31,'1914–1924','Petersburg’un 1914’te Almanca duyulmasın diye değiştirilen adı.'),
'kiev':('Kiev','Dinyeper kıyısı',50.45,30.52,'9.–13. yüzyıl','Kiev Rus’unun merkezi, bugünkü Ukrayna’nın başkenti.'),
'nov':('Novgorod','kuzeyde ticaret kenti',58.52,31.27,'862 dolayı','Kürk ve balmumu satan, kendi meclisi olan zengin şehir.'),
'spb':('Petersburg','Neva ağzı',59.94,30.31,'1703','Bataklığa kurulan başkent. Adı Petrograd, Leningrad, sonra yine Petersburg oldu.','rus-spb'),
'kaz':('Kazan','Volga kıyısı',55.79,49.11,'1552','Kazan Hanlığı’nın başkentiydi. Bugün Tataristan’ın merkezi.','rus-kazan'),
'ast':('Astrahan','Volga ağzı',46.35,48.04,'1556','Volga’nın Hazar’a döküldüğü liman.'),
'saray':('Saray','aşağı Volga',47.2,47.3,'1240’lar','Altın Orda’nın çadırdan şehre dönen başkenti.'),
'nij':('Nijniy Novgorod','Volga kıyısı',56.33,44.0,'1612','Bir kasabın halktan para toplayıp ordu kurduğu şehir.'),
'tob':('Tobolsk','Batı Sibirya',58.2,68.25,'1587','Sibirya’nın ilk Rus merkezi.'),
'yen':('Yeniseysk','Yenisey kıyısı',58.45,92.17,'1619','Kürk avcılarının ortadaki durağı.'),
'yak':('Yakutsk','Lena kıyısı',62.03,129.73,'1632','Donmuş toprağın üstünde bir şehir.'),
'oho':('Ohotsk','Büyük Okyanus kıyısı',59.36,143.2,'1640’lar','Pasifik kıyısındaki ilk Rus limanı.'),
'arh':('Arhangelsk','Beyaz Deniz',64.54,40.54,'1584','Petro’dan önceki tek deniz kapısı; yılın yarısı buz.'),
'azak':('Azak','Don ağzı',47.1,39.4,'1696','Osmanlı kalesi. Petro ilk seferde alamadı, ikincisinde aldı.'),
'narva':('Narva','Baltık kıyısı',59.38,28.19,'1700','Petro’nun ağır yenilgisi.'),
'pol':('Poltava','Ukrayna bozkırı',49.59,34.55,'1709','İsveç kralı XII. Karl’ın yenildiği yer.'),
'prut':('Prut','bugünkü Moldova sınırı',46.9,28.2,'1711','Petro’nun Osmanlı ordusunca sarıldığı ırmak boyu.'),
'siv':('Sivastopol','Kırım',44.6,33.52,'1783','Kırım’a kurulan donanma limanı. 1854–55’te on bir ay kuşatıldı.'),
'oren':('Orenburg','Ural Irmağı',51.77,55.1,'1773–74','Pugaçov’un altı ay kuşattığı sınır kalesi.'),
'vil':('Vilna','bugünkü Litvanya',54.69,25.28,'Haziran 1812','Napolyon’un sınırı geçince girdiği ilk büyük şehir.'),
'smol':('Smolensk','Dinyeper kıyısı',54.78,32.05,'Ağustos 1812','Yanmış sokaklarında kısa bir savaş.'),
'boro':('Borodino','Moskova’nın batısı',55.52,35.82,'7 Eylül 1812','Bir günde yaklaşık yetmiş bin ölü ve yaralı.'),
'bere':('Berezina','bugünkü Belarus',54.32,28.35,'Kasım 1812','Dönüşte buzlu ırmağa kurulan iki köprü.'),
'cel':('Çelyabinsk','Ural eteği',55.16,61.4,'1892','Sibirya hattının batı ucu.'),
'novos':('Novosibirsk','Ob kıyısı',55.03,82.92,'1893','Bir demiryolu köprüsünün yanında doğan şehir.'),
'irk':('İrkutsk','Baykal yakını',52.29,104.28,'1898','Sibirya’nın “Paris’i”: sürgün aydınların kenti.'),
'cita':('Çita','Baykal’ın doğusu',52.03,113.5,'1900','Dekabrist sürgünlerin yaşadığı kasaba.'),
'hab':('Habarovsk','Amur kıyısı',48.48,135.08,'1916','Amur köprüsü bitince hat tamamlandı.'),
'vla':('Vladivostok','Japon Denizi',43.12,131.89,'1860','Adı “Doğu’ya hükmet”. Hattın son durağı.'),
'yek':('Yekaterinburg','Ural Dağları',56.84,60.6,'17 Temmuz 1918','Son çarın ve ailesinin öldürüldüğü şehir.'),
'mag':('Magnitogorsk','Ural Dağları',53.41,58.98,'1929','Bozkırda, çadırlarla başlayan çelik şehri.'),
'kol':('Magadan','Kolıma yolu',59.56,150.8,'1930’lar','Altın madenlerine giden mahkûmların limanı.'),
'vor':('Vorkuta','Kuzey Kutup Dairesi',67.5,64.03,'1930’lar','Kömür madeni ve kamp şehri.'),
'sta':('Stalingrad','bugün Volgograd',48.71,44.51,'1942–43','Volga kıyısında, ev ev süren savaş.'),
'kob':('Kabona','Ladoga’nın doğu kıyısı',60.02,31.45,'Kasım 1941','Un yüklü kamyonların buza indiği yer.'),
'bay':('Baykonur','bugünkü Kazakistan',45.96,63.3,'1957','İlk uydunun ve ilk insanın fırlatıldığı üs.'),
'cer':('Çernobil','Ukrayna',51.39,30.1,'26 Nisan 1986','Patlayan nükleer santral.'),
'gro':('Grozni','Çeçenistan',43.32,45.69,'1994–2000','İki savaşta yıkılan, sonra yeniden kurulan şehir.'),
'oym':('Oymyakon','Yakutistan',63.46,142.79,'−67,7 °C, 1933','İnsanların yaşadığı en soğuk yerlerden biri.','rus-oymyakon'),
'soc':('Soçi','Karadeniz kıyısı',43.6,39.73,'2014','Palmiyeli tatil kenti; kış olimpiyatı burada yapıldı.'),
'mah':('Mahaçkale','Dağıstan',42.98,47.5,'Hazar kıyısı','Otuzdan çok dilin konuşulduğu cumhuriyetin merkezi.'),
'kln':('Kaliningrad','Polonya ile Litvanya arasında',54.71,20.5,'1945','Ana ülkeye karadan bağı olmayan parça. Eski adı Königsberg.')}
SOL=set('len pet kiev nov smol vil bere narva kln spb azak prut'.split());Y={}
for k,q in YER.items():
  a,c=P(q[2],q[3]);r=dict(a=q[0],i=q[1],k='s',x=a,y=c,n=q[4],d=q[5])
  if k in SOL:r['et']='sol'
  if len(q)>6:r['g']=q[6]
  Y[k]=r
KAR=dict(zf=ob('fon',240,145,z=-9,c='#d7e4ec'),zz=ob('zemin',240,240,z=-8,c='#f3f6f8'))
YAZ=dict(zf=ob('fon',240,145,z=-9,c='#dcebf0'),zz=ob('zemin',240,240,z=-8,c='#9aae72'))
SAR=dict(zf=ob('fon',240,145,z=-9,c='#f0e2cc'),zz=ob('zemin',240,240,z=-8,c='#d9a083'))
EV=dict(zf=ob('fon',240,145,z=-9,c='#e8d8bd'),zz=ob('zemin',240,240,z=-8,c='#8a6242'))
GEC=dict(zf=ob('fon',240,145,z=-9,c='#1c2440'),zz=ob('zemin',240,240,z=-8,c='#cfd8e2'))
KGD=dict(zf=ob('fon',240,145,z=-9,c='#efe9dc'),zz=None)
AC='#1d1d22'
def ky(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(c='#8a6a4a',sakal=1,sapka='kalpak',sc='#5a4632'),**k)))   # köylü
def kd(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(kad=1,sapka='esarp',sc='#b5432f',c='#4f6a8a'),**k)))
def cr(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='tac',c='#7a2f3a',sakal=1),**k)))
def by(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='kalpak',sc='#3a2a20',c='#3f5f4a',sakal=1),**k)))     # boyar
def sb(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='bere',sc='#1d1d22',c='#2f4a7a',biyik=1),**k)))      # subay
def asr(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='kasket',sc='#6a6a4a',c='#7a7a55'),**k)))
_n=[0]
def bos(z,**a):   # karar sahnesi: her sahnenin kişileri kendi adıyla; önceki sahneninkiler silinir (yoksa etiket ve sakal da kalır)
  _n[0]+=1;n=_n[0]
  return dict(z,**{f'{k}{n-1}':None for k in 'abcd'},**{f'{k}{n}':v for k,v in a.items()})
def KP(don,once,simdi,metin):
  """dersin ilk kartı: kim başta, önceki dersten ne kaldı, şimdi ne geliyor"""
  return T(metin,yeni=1,**KGD,ust=ob('kutu',240,44,w=430,h=46,t=don,c='#3a4a6a',tc='#fffaf0',z1=18),a=kt(118,165,once,190,110,'#e2dcc6',z1=20),o=ok(220,165,258,165,c=G1),b=kt(362,165,simdi,190,110,'#d8e4f0',z1=20))

# ───────── 1
once=D('once','Çarlardan önceki altı yüz yıl',10,
 A('Bu kurs neyi anlatıyor?',
  M('Dünyanın en geniş ülkesi: on bir saat dilimi. Kaliningrad’da akşam yemeği yenirken Kamçatka’da **ertesi sabah** olur. Bu kurs, bu büyüklüğün nasıl oluştuğunu ve bedelini anlatıyor.',61,92,11800,bolge='bug',lej='bug',goster='kln mos vla'),
  T('Baştan bir soru, sona kadar aklında dursun: bu kadar geniş bir ülkeyi **tek merkezden** yönetmek ne kazandırır, neye mal olur?',yeni=1,**KAR,a=ob('rukale',240,238,s=.95,yeni=1))),
 B('zaman','Altı yüz yılı beş dakikada geç',
  M('Kuzeyden gelen İskandinav savaşçı-tüccarlar (**Varegler**) ırmaklardan Karadeniz’e iniyordu. Bir beyleri, Rurik, anlatıya göre Novgorod’a yerleşti. Torunları Kiev’i merkez yaptı.',54,31,2600,t='862 – 882',i='Varegler',goster='nov kiev',irmak='dinyeper',oklar='18,59.5 27,59.8 31.2,58.6 31.5,55 30.6,50.8 32.5,46.8:#2f5a8a:5'),
  M('Ortaya çıkan ülkenin adı **Kiev Rus’u**. 988’de knez (bey) Vladimir, Bizans’tan **Ortodoks** Hıristiyanlığı aldı. Rusya da Ukrayna da Belarus da tarihini buradan başlatır.',54,32,2600,t='988',i='vaftiz',bolge='kiev',lej='kiev',goster='kiev nov'),
  M('Cengiz’in torunu **Batu** geldi. Şehirler tek tek yakıldı; Kiev 1240’ta düştü. Aşağı Volga’da kurulan **Altın Orda** iki yüz yıldan uzun süre haraç aldı.',52,44,3600,t='1237 – 1240',i='Moğollar',bolge='orda bagli',lej='orda bagli',goster='saray mos kiev'),
  ZZ('1320’ler','Haraç toplama işini bir knez üstlendi: Moskovalı **İvan Kalita**, yani “para kesesi”. Hana götürdüğünün bir kısmı kesede kaldı. Ormandaki küçük kale onunla toprak satın aldı.',i='para kesesi',**KAR,a=by(120,t='İvan Kalita'),b=ob('rucuval',245,238,s=.8,t='haraç'),c=dict(kisi(370,238,sapka='kalpak',sc='#8a6a3a',c='#a8703f',biyik=1,t='hanın elçisi'))),
  M('1453’te İstanbul düştü. **III. İvan** son Bizans imparatorunun yeğeniyle evlendi, çift başlı kartalı aldı. 1480’de Ugra Irmağı’nda iki ordu haftalarca bakıştı; Orda çekildi. **Haraç bitti**.',56,40,2600,t='1480',i='haraç biter',bolge='m1533',lej='m1533',goster='mos nov')),
 A('Bu kursta sık geçecek dört kelime',
  T('**Knez**: bey. **Boyar**: büyük toprak sahibi soylu. **Çar**: “Sezar”dan gelir, kralların üstünde hükümdar. **Serf**: toprağa bağlı köylü; toprağı satılırsa onunla birlikte el değiştirir.',yeni=1,**SAR,a=by(75,t='knez',c='#4a5a7a'),b=by(185,t='boyar'),c=cr(295,t='çar'),d=ky(405,t='serf'))),
 tani('1480’de Moskova',
  q3('Tver ve Novgorod daha zengindi. Yine de öne geçen **Moskova** oldu. Neden?',dict(**KGD,a=kt(120,130,'Novgorod\nTver',170,80,'#e2dcc6',z1=20),b=kt(355,130,'Moskova',170,80,'#d8e4f0',z1=22)),['Haracı o topluyordu','Orduların en kalabalığı ondaydı','Denize en yakın şehir oydu'],'Toplayan, hem pay aldı hem hanın **desteğini**. Rakipler isyan ettiğinde Orda, onları Moskova’nın yardımıyla ezdi.',['','Ordusu ancak zenginleşince büyüdü.','En yakın deniz yüzlerce kilometre uzakta.']),
  q3('Bizans yıkıldı. Artık bağımsız **tek büyük** Ortodoks hükümdar Moskova’da. Bu, III. İvan’a ne sağlar?',dict(**SAR,a=cr(240,t='III. İvan')),['Kutsal bir görev ve üstünlük iddiası','Yıkılan imparatorluğun hazinesi ve donanması','Roma’daki papanın askerî desteği'],'“Birinci Roma düştü, ikincisi düştü, **üçüncüsü** Moskova’dır.” Bir keşişin bu sözü, sonraki çarların unvanını besledi.',['','Hazine de donanma da kalmamıştı.','Katolik ve Ortodoks kiliseleri ayrıydı.'])))

# ───────── 2
ivan=D('ivan','İlk çar: Korkunç İvan',10,
 A('Üç yaşında hükümdar',
  KP('1533–1584 · IV. İvan','haraç bitti,\nMoskova büyük','ilk kez\n“çar”','Büyükbabası haracı bitirmişti. **IV. İvan** üç yaşında tahta kaldı, sekizinde annesini yitirdi. Boyarlar sarayda birbirini öldürürken çocuğu aç bıraktıklarını kendisi yazar.'),
  F('1547’de, on altı yaşında, kendine knez değil **çar** dedirtti: Roma imparatorlarının dengi. “Korkunç” diye çevrilen lakabı *grozni* aslında “dehşet saçan, ürkütücü” demektir.'.replace('*grozni*','“grozni”'),'ivan')),
 B('adim','Volga açılıyor',
  M('Doğuda Altın Orda’dan kalan hanlıklar vardı. 1552’de çar **Kazan’ı** kuşattı, surun altına barut dolu tünel kazdırdı. 1556’da Astrahan da alındı.',53,44,2600,t='Kazan ve Astrahan',goster='mos kaz ast',bolge='m1584 kirh',lej='m1584 kirh',irmak='volga',oklar='38,55.6 43,56 48.6,55.9:#2f5a8a:7|49,55.2 46,51.5 45.2,48.8 47.6,46.8:#2f5a8a:5'),
  F('Zaferin anıtı, Kızıl Meydan’daki **Aziz Vasil Katedrali**. Aslında bir temel üstünde dokuz ayrı kilise. “Mimarın gözleri oyuldu” sözü bir efsane; mimarın sonraki işleri kayıtlı.','basil',t='Zafer anıtı'),
  M('Sonuç büyüktü: **Volga** baştan sona Rus ırmağı oldu. İlk kez çok sayıda Müslüman Tatar çarın halkıydı. Güneyde ise Osmanlı’ya bağlı Kırım Hanlığı vardı; 1571’de Moskova’yı yaktı.',51,42,2700,t='Volga baştan sona',goster='mos kaz ast',bolge='m1584 kirh',lej='m1584 kirh',oklar='34.5,46.3 36,51 37.4,55.2:#a3231b:6')),
 A('Aklı kararan çar',
  T('1560’ta karısı Anastasya öldü. İvan onu boyarların **zehirlediğine** inandı. 1565’te ülkeyi ikiye böldü: bir yarısı yalnız kendisinindi. Oraya siyah giysili bir muhafız birliği kurdu.',yeni=1,**GEC,a=cr(110,t='IV. İvan',tc=AC,yuz='kizgin'),b=ob('at',270,238),c=dict(kisi(400,238,c='#1d1d22',sapka='kalpak',sc='#111',t='opriçnik',tc=AC))),
  T('Bu birliğe **opriçnina** denir. Eyerlerinde köpek başı ve süpürge taşırlardı: haini koklar, süpürürüz. Kimseye hesap vermediler; mal da can da onlarındı.',yeni=1,**GEC,a=dict(kisi(110,238,c='#1d1d22',sapka='kalpak',sc='#111')),b=dict(kisi(200,238,c='#1d1d22',sapka='kalpak',sc='#111')),c=by(380,yuz='uzgun',t='boyar',tc=AC))),
 kk('Bir boyar','Opriçnina yılları',
  dict(z='1565',b='Çar topraklarını kendi payına kattı; karşılığında uzakta, ormanda bir yer verdi. Komşun **Litvanya’ya** kaçmayı öneriyor.',a=bos(SAR,a=by(140,t='sen'),b=by(320,c='#5a4a6a',t='komşun')),
   o=[['Taşınırım, sesimi çıkarmam','Konağın muhafızlara gitti. Hayattasın ve gözden uzaksın. Şimdilik en **güvenli** yer orman.'],['Bu gece Litvanya’ya kaçarım','Prens Kurbski tam da bunu yaptı, sınırın ötesinden çara ünlü mektuplar yazdı. Karısı, oğlu ve hizmetkârları **kaldı**; öldürüldüler.','son','Sınırın ötesinde']]),
  dict(z='1570, Novgorod yolu',b='Çar, Novgorod’un **ihanet** edeceğini duydu; mektup büyük olasılıkla sahte. Ordusuyla geçerken seni çağırdı: “Sen ne dersin?”',a=bos(KAR,a=by(120,t='sen'),b=cr(340,yuz='kizgin',t='çar')),
   o=[['“Önce mektubun doğruluğunu araştıralım”','Araştıralım demek, şüphelenmemek demekti. Listeye **senin adın** da yazıldı.','son','Listedeki ad'],['“Siz bilirsiniz”','Şehir beş hafta yağmalandı; ölü sayısı için tahminler üç binle on beş bin arası. Sen **sustun** ve yaşadın.','son','Susan tanık']]),
  ex='1572’de çar birliği dağıttı: Kırım akınında Moskova’yı koruyamamışlardı. Korkuyla yöneten, kötü haberi **duyamaz** olur.'),
 A('Sonu',
  T('1581’de bir öfke anında asasıyla büyük oğluna vurdu; oğul birkaç gün sonra öldü. Geriye tahta uygun olmayan **Fyodor** kaldı. İvan 1584’te satranç başında öldü.',yeni=1,**SAR,a=cr(140,yuz='uzgun',t='IV. İvan'),b=dict(kisi(330,238,c='#7a8a9a',sakal=0,t='Fyodor')))),
 tani('İki yüzü olan bir saltanat',
  q3('Kazan’ın alınması Rusya’yı en çok hangi açıdan **değiştirdi**?',dict(m=dict(k='ghharita',x=240,y=145,en=54,boy=48,km=2600,bolge='m1584',boladi=1,goster='mos kaz ast',irmak='volga')),['Artık çok halklı bir ülke','Artık Karadeniz’de limanı var','Artık Avrupa’nın en zengin ülkesi'],'Tatarlar, Çuvaşlar, Başkurtlar, Mariler çarın halkı oldu. Üstelik doğuya giden yol açıldı: Urallar, arkasında **Sibirya**.',['','Karadeniz kıyısı daha iki yüz yıl Kırım’ın.','Savaşlar ve opriçnina ülkeyi yoksullaştırdı.']),
  q3('İvan boyarların gücünü kırdı ve bir muhafız birliğine **sınırsız yetki** verdi. En büyük zararı kim gördü?',dict(**KGD,a=kt(105,130,'boyarlar',130,70,'#d7e2cf',z1=20),b=kt(240,130,'köylüler',130,70,'#e2dcc6',z1=20),c=kt(375,130,'Kırım hanı',130,70,'#f0cfc4',z1=20)),['Köylüler','Boyarlar','Kırım hanı'],'Muhafızlar geçtikleri köyleri soydu, köylü **kaçtı**. Kimi bölgede tarlaların çoğu boş kaldı. Devlet de kaçışı yasaklamaya başladı: serfliğe giden yol.',['','Çoğu öldü ya da sürüldü, ama aileler geri geldi.','Tersine, 1571’de Moskova’yı yakabildi.'])))

# ───────── 3
kargasa=D('kargasa','Kargaşa: sahte oğullar çağı',9,
 A('Hanedan bitince',
  KP('1598 · çar Fyodor çocuksuz öldü','öfkeli bir baba,\nzayıf bir oğul','yedi yüz yıllık\nsoy bitti','Rurik’in soyu **bitti**. Fyodor’un küçük kardeşi Dimitri, 1591’de dokuz yaşında boğazı kesilmiş bulunmuştu. Kaza mı, cinayet mi? Bu soru on beş yıllık bir felaket doğurdu.'),
  T('Meclis, Fyodor’un kayınbiraderi **Boris Godunov’u** çar seçti. Becerikliydi, ama soyu yoktu. 1601’de yazın ortasında don vurdu; üç yıl ürün alınamadı.',yeni=1,**KAR,a=cr(120,t='Godunov',c='#5a4a7a'),b=ky(260,yuz='uzgun'),c=kd(340,yuz='uzgun'),d=ky(420,yuz='uzgun',c='#6a6a5a')),
  T('Neden don? 1600’de **Peru’da** bir yanardağ patlamış, külü güneşi perdelemişti. Rus köylüsü bunu bilemezdi. Aklına gelen açıklama: “Tanrı, katil çarı cezalandırıyor.”',yeni=1,**KGD,a=kt(110,140,'Peru’da\nyanardağ',150,80,'#f0cfc4',z1=19),o=ok(190,140,222,140,c=G1),b=kt(290,140,'yazın\ndon',110,80,'#d8e4f0',z1=19),o2=ok(350,140,372,140,c=G1),c=kt(420,140,'kıtlık',88,80,'#e2dcc6',z1=19))),
 B('zaman','On beş yıl, dört çar',
  ZZ('1605','Lehistan’dan genç biri çıktı: “Ben Dimitri’yim, **ölmedim**.” Büyük olasılıkla kaçak bir keşişti. Godunov tam o sırada öldü; genç adam alkışla çar oldu.',i='sahte Dimitri',**SAR,a=dict(cr(150,sakal=0,t='“Dimitri”')),b=ky(320),c=kd(400)),
  ZZ('1606','Bir yıl sonra boyarlar onu öldürdü. Anlatılır ki cesedi yakıldı, külü bir topa konup geldiği yöne, batıya **atıldı**. Ardından ikinci bir sahte Dimitri çıktı.',i='külü topa',**KAR,a=by(110,yuz='kizgin'),b=ob('ftop',300,236,s=.9)),
  M('1610’da bir grup boyar, çarlığı **Lehistan** kralının oğluna önerdi. Leh askerleri iki yıl Kremlin’de oturdu. Kuzeyde İsveç, Novgorod’u aldı. Ülke dağılıyordu.',55.5,32,2300,t='1610',i='Lehler Kremlin’de',bolge='m1533 leh isv',lejyer='sag',lej='m1533 leh isv',goster='mos nov smol',oklar='24,53.5 31,54.6 36.8,55.6:#7a5fa8:7|24,60 30.8,58.8:#b58a1f:5')),
 kk('Kuzma Minin, et tüccarı','Bir kasabanın ordusu',
  dict(z='Sonbahar 1611, Nijniy Novgorod',b='Sen et satan bir esnafsın, belediyede kasaya bakıyorsun. Başkent işgal altında, çar yok, ordu yok. Meydanda halk toplanmış; **ne diyorsun**?',a=bos(YAZ,a=ky(120,t='sen',tc='#1d1d22',sapka=None),b=ky(290),c=kd(360),d=ky(430,c='#6a7a4a')),
   o=[['“Boyarlar bir çözüm bulur, bekleyelim”','Boyarların yarısı Lehlerle anlaşmış durumda. Kış geldi, **kimse** bir şey bulmadı. Ertesi hafta yine meydana çıktın.'],['“Herkes malının beşte birini versin”','Önce **kendin** verdin, karının takılarını da. Vermeyenden zorla alındı. Kasada bir ordunun parası toplandı.']]),
  dict(z='Kış 1611–12',b='Paran var, komutanın yok. Boyarlar unvan ister; yaralı bir prens, **Pojarski**, köyünde iyileşiyor.',a=bos(KAR,a=ky(120,t='sen',tc='#1d1d22',sapka=None),b=by(340,c='#a8452f',t='Pojarski')),
   o=[['En yüksek unvanlı boyarı seçerim','O boyar iki kez **taraf** değiştirmişti. Asker ona güvenmedi, dağılmaya başladı. Pojarski’ye gitmek zorunda kaldın.','son','Geç kalan ordu'],['Pojarski’ye giderim','O şartını söyledi: “Parayı yalnız **Minin** tutacak.” Kasım 1612’de Kremlin’deki açlıktan bitkin garnizon teslim oldu.','son','Kremlin’in kapısı']]),
  ex='1613’te toplanan büyük meclis 16 yaşındaki **Mihail Romanov’u** çar seçti. Ailesi 304 yıl tahtta kalacak. 4 Kasım bugün Rusya’da bayram: Halkın Birliği Günü.'),
 A('Meydandaki iki adam',
  F('Kızıl Meydan’daki ilk heykel (1818): ayakta et tüccarı **Minin**, oturan yaralı prens **Pojarski**. Kaidede çar yok. “Yurttaş Minin’e ve Prens Pojarski’ye, minnettar Rusya” yazar.','minin')),
 tani('Kargaşadan alınan ders',
  q3('Sahte olduğu bu kadar kolay anlaşılabilecek birine neden bu kadar çok insan **inandı**?',dict(**SAR,a=dict(cr(150,sakal=0,t='“Dimitri”')),b=ky(320,yuz='mutlu'),c=kd(400,yuz='mutlu')),['Aç halk “gerçek çar”ı istiyordu','Yüzü ölen çocuğa tıpatıp benziyordu','Elinde kilisenin verdiği belge vardı'],'Felaket “yanlış çar” yüzünden sanılıyorsa, çözüm “doğru çar”dır. Rusya’da sonraki yüz elli yılda **onlarca** sahte çar çıktı.',['','On dört yıldır kimse çocuğu görmemişti.','Böyle bir belge yoktu.']),
  q3('Yeni çar 16 yaşında, hasta ve deneyimsiz. Boyarlar neden onu **seçti**?',dict(**SAR,a=dict(cr(120,sakal=0,t='Mihail')),b=by(290),c=by(370,c='#5a4a6a')),['Kimseyi ürkütmüyordu','Savaşta en başarılı komutandı','Sahte Dimitri’nin kardeşiydi'],'Güçlü bir aday, öteki aileleri korkuturdu. Eski hanedana evlilikten **akrabalığı** da vardı. Her taraf “bununla yaşarız” dedi.',['','Hiç savaşmamıştı.','Kimsenin kardeşi değildi.'])))

# ───────── 4
kurk=D('kurk','Kürkün peşinde Pasifik’e',9,
 A('Altmış yılda bir kıta',
  KP('1582–1689 · ilk Romanovlar','kargaşa bitti,\nhazine boş','doğuda\nyumuşak altın','Hazineyi ne doldurdu? **Samur** kürkü. Avrupa’da ve Çin’de altın değerindeydi. Kazan alınınca Urallar’ın yolu açılmıştı; arkasında uçsuz bucaksız orman vardı.'),
  T('İlk giden, tuz tüccarı Stroganov ailesinin kiraladığı **Yermak** ve birkaç yüz Kazak’tı (1582). **Kazak** burada bir halk değil: bozkıra kaçmış, silahlı yaşayan özgür köylüler. Orta Asya’daki Kazaklarla karıştırma.',yeni=1,**KAR,a=dict(kisi(110,238,sapka='kalpak',sc='#a3231b',c='#3a4a6a',biyik=1,t='Yermak')),b=dict(kisi(210,238,sapka='kalpak',sc='#3a2a20',c='#6a4a3a',biyik=1)),c=ob('rukayik',360,240)),
  M('Karşılarında **Sibir Hanlığı** vardı: Tatar hanı Küçüm. Yermak başkentini aldı ama üç yıl sonra bir gece baskınında öldü. Arkasından gelenler ırmaktan ırmağa ilerledi.',60,75,3800,yeni=1,goster='tob kaz mos',oklar='56.5,58.5 60,58.3 64,57.8 68,58.2:#2f5a8a:6')),
 gez('Irmaktan ırmağa','Kazaklar kışın kale kurdu, yazın kayıkla ilerledi. Irmakların **kollarını** izle, sırayla kalelere dokun ve oku.',60,103,7000,'tob yen yak oho',[
  ('Sibirya’nın **ilk** Rus merkezine dokun: Ural’ı geçince ilk büyük ırmağın üstünde.','tob','1587. Yermak’ın savaştığı yerin hemen yanında. Sibirya’ya giden herkes, sürgünler de, buradan geçti.'),
  ('Yarım yüzyıl sonra vardıkları **öbür okyanusun** kıyısını bul.','oho','1639’da ilk Kazaklar bu kıyıya çıktı. Tobolsk’tan beri yaklaşık elli yıl geçmişti; Amerika’da aynı genişlikteki yol iki yüz yıl aldı.'),
  ('Kürk vergisini toplayan bu kale bugün **−40 derecede** okula giden çocuklarıyla ünlü.','yak','Yakutsk 1632’de kuruldu. Altındaki toprak yüzlerce metre donuktur; bugünkü binalar bu yüzden kazıkların üstünde durur.')]),
 B('kartlar','Bu yürüyüşün üç tarafı',
  ZZ('Yerli halklar','Yakut, Evenk, Buryat, Çukçi. Her erkek yılda belli sayıda samur vermek zorundaydı: **yasak** vergisi. Vermezse reisi rehin alınırdı. Direnenler oldu; Çukçiler yüz elli yıl boyun eğmedi.',i='yasak',**KAR,a=dict(kisi(130,238,sapka='kalpak',sc='#c9a06a',c='#a8703f',t='avcı')),b=dict(kisi(350,238,sapka='kalpak',sc='#a3231b',c='#3a4a6a',biyik=1,t='Kazak')),c=ob('geyik',240,238,s=.8)),
  ZZ('Hastalık','Çiçek hastalığı daha önce bu ormanlara gelmemişti. Bazı topluluklarda insanların **yarısından çoğu** öldü. Amerika’daki gibi: hastalık askerden hızlıydı.',i='çiçek',**KAR,a=dict(kisi(180,238,sapka='kalpak',sc='#c9a06a',c='#a8703f',yuz='uzgun')),b=dict(kisi(300,238,kad=1,sapka='esarp',sc='#7a8a5a',c='#8a5a4a',yuz='uzgun'))),
  M('Güneyde **Çin** ile karşılaştılar. 1689 Nerçinsk Antlaşması, Çin’in bir Avrupa devletiyle yaptığı ilk antlaşma sayılır. Rusya Amur boyunu bıraktı, ticaret iznini aldı.',57,112,5200,t='Çin ile sınır',i='1689',bolge='m1689',lej='m1689',yaz='Nerçinsk@116.5,51.9|Çin@112,44|Sibirya@100,63')),
 tani('Kürkün matematiği',
  q3('Bir ormanda samur on yılda tükenince Kazaklar ne yaptı? Bu, ülkenin büyüme **hızını** nasıl etkiledi?',dict(**KGD,a=kt(120,130,'samur biter',150,70,'#e2dcc6',z1=20),o=ok(202,130,268,130,c=G1),b=kt(355,130,'?',130,70,'#d8e4f0',z1=30)),['Öteki ormana geçtiler','Avı yasaklayıp yıllarca beklediler','Geri dönüp çiftçi oldular'],'Av bittikçe sınır **doğuya** kaydı. Genişlemeyi bir plan değil, tükenen hayvan sürükledi.',['','Yasak ancak çok sonra geldi.','Donmuş toprakta tarım zordu.']),
  q3('Kazak aslında kaçak köylü. Çar neden onu yakalatmak yerine **maaş** bağladı?',dict(**KAR,a=cr(130,t='çar'),b=dict(kisi(330,238,sapka='kalpak',sc='#a3231b',c='#3a4a6a',biyik=1,t='Kazak'))),['Sınırı ucuza tutuyordu','Kiliseye çok bağlı biriydi','Ona borcu vardı'],'Devletin askeri oraya aylarca varamazdı. Kazak **oradaydı**. Ama aynı özgürlük bir gün çara karşı da dönecek: Pugaçov’u bekle.',['','Onu tutan şey din değildi.','Borcu yoktu; ihtiyacı vardı.'])))

# ───────── 5
petro=D('petro','Petro: batıya açılan pencere',11,
 A('İki metrelik çar',
  KP('1682–1725 · I. Petro','ülke çok geniş','ama kullanışlı\ndenizi yok','Sibirya alındı, hazine doldu. Fakat denize tek kapı kuzeydeki **Arhangelsk’ti**, o da yılın yarısı buz. Baltık İsveç’in, Karadeniz Osmanlı’nın elindeydi.'),
  F('**I. Petro** iki metreyi aşan boyu, bitmeyen merakıyla. Çocukken Moskova’nın yabancılar mahallesinde gemiciler ve dülgerlerle büyüdü. Marangozluk, diş çekmek, top dökmek: hepsini **kendi eliyle** yaptı.','petro'),
  T('1697’de 250 kişilik bir heyetle Avrupa’ya gitti, takma adla: “Çavuş Pyotr Mihaylov”. Hollanda’da **tersanede** çalıştı. Boyuyla herkes tanıdı, ama kimse belli etmedi.',yeni=1,**dict(YAZ),a=dict(kisi(130,238,s=1.15,c='#a8452f',biyik=1,t='“Çavuş Pyotr”')),b=ob('engemi',340,236,s=.95))),
 A('Önce sakal',
  T('Dönüşünde ilk iş: makasla boyarların **sakalını** kesti. Ortodoks için sakal Tanrı’nın verdiği yüzdü; tıraş günah sayılırdı. Köylüye ve papaza dokunmadı.',yeni=1,**SAR,a=dict(kisi(130,238,s=1.15,c='#2f4a7a',biyik=1,t='Petro')),b=by(310,yuz='kizgin'),c=by(400,yuz='uzgun',c='#5a4a6a')),
  F('Sakalını kesmek istemeyen **vergi** ödedi, karşılığında bu bakır jetonu aldı ve yanında taşıdı. Üstünde “para alındı” yazar, altında bir burun, bıyık ve sakal.','sakal')),
 B('adim','Denize ulaşmanın bedeli',
  M('1700’de **Narva**: sekiz bin İsveçli, kar fırtınasında kendisinden üç dört kat kalabalık Rus ordusunu dağıttı. Petro kaçtı. “Yenile yenile yenmeyi öğreneceğiz.”',58.5,28,1500,t='İlk ders: Narva',bolge='isv m1689 leh',lejyer='sag',lej='isv m1689 leh',goster='narva mos nov',oklar='22,59.3 27.2,59.3:#b58a1f:6'),
  F('Kilise çanlarını eritip top döktürdü. 1703’te Neva’nın ağzındaki bataklıkta bir kaleyle **Petersburg’u** başlattı. On binlerce köylü zorla çalıştı; binlercesi hastalıktan, soğuktan öldü.','spb',t='Bataklıkta şehir'),
  M('İsveç kralı XII. Karl Moskova’ya yürüdü ama kışa yakalandı, güneye saptı. 1709’da **Poltava’da** ordusu bitti. Kral Osmanlı’ya sığındı ve orada beş yıl kaldı.',54,32,2200,t='Poltava',bolge='isv m1689 leh kirh',lejyer='sag',lej='isv m1689',goster='mos pol spb',oklar='21,57 26,54.5 31.5,53.5 34.2,50.2:#b58a1f:7|37,54.8 35.2,50.5:#2f5a8a:6'),
  M('1711’de Petro bu kez Osmanlı’ya yürüdü, **Prut** kıyısında Baltacı Mehmed Paşa’nın ordusunca sarıldı. Azak’ı geri verip kurtuldu. Baltacı neden bıraktı? Yeniçeri de yorgundu; rüşvet sözü kanıtlanmadı.',48,33,1500,t='Prut’ta sıkışmak',goster='prut azak pol',bolge='kirh',lej='kirh')),
 tani('Petro’nun aklı',
  q3('Neden zengin Moskova dururken, batak ve sel basan bir yere **başkent** kurdu?',dict(m=dict(k='ghharita',x=240,y=145,en=58.5,boy=30,km=1700,bolge='m1725',boladi=1,goster='spb mos arh')),['Deniz ve Avrupa orada başlıyordu','Moskova’dan daha sıcak bir yerdi','Köylüler oraya taşınmak istemişti'],'Moskova boyarların, kilisenin, eski düzenin şehriydi. Yeni şehirde **kuralı** o koydu: taş cephe, balo, tıraşlı yüz.',['','Kışı uzun, havası nemli.','Zorla götürüldüler.']),
  q3('Petro yeni bir **rütbe çizelgesi** çıkardı: 14 basamak. Alt basamaktan giren çalışkan biri soylu olabiliyor. Kim kaybetti?',dict(**KGD,a=kt(130,200,'14. basamak:\nkâtip',160,64,'#e2dcc6',z1=18),b=kt(240,130,'8.: soyluluk',160,54,'#d8e4f0',z1=18),c=kt(350,66,'1.: başbakan',160,54,'#d9b45a',z1=18)),['Soyuna güvenen boyar','Memurun çalışkan oğlu','Köylü'],'Artık doğum değil **görev** sayılıyordu. Köylü ise merdivenin dibine bile giremedi; vergisi arttı, serfliği ağırlaştı.',['','Tersine, kazanan oydu.','Merdivende hiç yeri yoktu ki kaybetsin.']),
  q3('Petro’nun yenilikleri şehirleri ve soyluları Avrupalı yaptı. **Köy** ise eskisi gibi kaldı. Yüz yıl sonra ortaya ne çıkar?',dict(**YAZ,a=dict(kisi(120,238,sapka='silindir',c='#2f4a7a',t='soylu: Fransızca')),b=ky(350,t='köylü: Rusça')),['Birbirini anlamayan iki ülke','Hızla zenginleşen, büyüyen köyler','Eski modaya dönen soylular'],'Soylular aralarında Fransızca konuşur oldu. 1917’ye kadar sürecek **uçurumun** temeli bu.',['','Vergi ve asker yükü arttı.','Tersine, Paris’e benzediler.'])))

# ───────── 6
katerina=D('katerina','Katerina ve Pugaçov',10,
 A('Alman prensesinden çariçe',
  KP('1762–1796 · II. Katerina','Petro ordu ve\ndonanma kurdu','sınırlar güneye\nve batıya','Petro’dan sonra 37 yılda altı hükümdar değişti, çoğu **saray darbesiyle**. Sonuncusunu karısı devirdi: 14 yaşında Almanya’dan gelin gelen, Rusçayı geceleri ezberleyen **Katerina**.'),
  F('**II. Katerina** 34 yıl hüküm sürdü. Voltaire ile mektuplaştı, işkenceyi kınadı, hastane ve kız okulu açtı, kendi kolunda **çiçek aşısını** denetti ki halk korkmasın.','katerina'),
  T('Aynı Katerina gözdelerine yüz binlerce köylüyü **armağan etti**. Gazetelerde ilan çıkardı: “Satılık: 16 yaşında kız, dikiş bilir. Aynı evde: az kullanılmış araba.”',yeni=1,**KGD,a=ob('belge',130,145,w=170,h=180,t='SATILIK',z1=24),b=kd(330,yuz='uzgun',t='serf'),c=ky(420,yuz='uzgun',t='serf'))),
 A('“Çar benim”',
  F('1773’te Ural’da bir Don Kazağı ortaya çıktı: “Ben Katerina’nın öldürttüğü **Çar III. Pyotr’um**.” Asıl adı **Yemelyan Pugaçov**. Söz verdiği: toprak, sakal ve özgürlük.','pugacov'),
  M('Kazaklar, Başkurtlar, Tatarlar, kaçak serfler, maden işçileri katıldı. Orenburg altı ay kuşatıldı, **Kazan yakıldı**. Köylüler yüzlerce soylu aileyi öldürdü. 1775’te Moskova’da idam edildi.',53.5,50,2100,goster='oren kaz mos',oklar='54,51.6 56.5,54 52,56 49.5,55.9:#a3231b:6|48.6,55.4 46,53 45.5,50:#a3231b:5')),
 kk('Katerina’nın danışmanı','İsyandan sonra',
  dict(z='Petersburg, 1775',b='Pugaçov asıldı. Çariçe soruyor: “Köylünün **durumunu** iyileştireyim mi, yoksa soyluların elini mi güçlendireyim?” Tahtını soylu subaylar verdi.',a=bos(SAR,a=dict(kisi(120,238,sapka='silindir',c='#2f4a7a',t='sen')),b=dict(kisi(340,238,kad=1,sapka='tac',c='#7a5a9a',t='Katerina'))),
   o=[['“Serfliği hafifletin”','Çariçe dinledi, içini çekti: “Beni **soylular** çariçe yaptı, istemezlerse yine onlar indirir.” Tasarı çekmecede kaldı.'],['“Soyluya daha çok yetki verin”','1785’te soylulara vergi, askerlik ve dayak **muafiyeti** yazılı güvenceye bağlandı. Köylünün efendisini şikâyet etmesi ise zaten yasaktı.']]),
  dict(z='Aynı yıl',b='Yaik Irmağı isyanın doğduğu yerdi. Çariçe bir daha **adını duymak** istemiyor.',a=bos(SAR,a=dict(kisi(120,238,sapka='silindir',c='#2f4a7a',t='sen')),b=dict(kisi(340,238,kad=1,sapka='tac',c='#7a5a9a',yuz='kizgin',t='Katerina'))),
   o=[['Adını değiştirelim','Irmağın adı o gün **Ural** oldu. Bugün haritada okuduğun ad bir unutturma emridir.','son','Yeni bir harita'],['Oraya bir anıt dikelim','İsyanı hatırlatmak mı? Kaşlar çatıldı. Irmağın adı **Ural** yapıldı, sen de taşraya atandın.','son','Taşrada bir masa']]),
  ex='Katerina sorunu gördü ve geri çekildi. Serflik 86 yıl daha sürecek. Rus tarihinde çok yinelenecek bir an: **reform korkusu**.'),
 B('adim','Güneye ve batıya',
  M('1774 **Küçük Kaynarca**: Osmanlı yenildi, Kırım “bağımsız” oldu, Rus gemileri Karadeniz’e çıktı. 1783’te Katerina Kırım’ı topraklarına kattı; on binlerce Tatar Anadolu’ya göçtü.',47,35,1600,t='Karadeniz’e çıkış',bolge='m1796',lej='m1796',goster='siv azak'),
  M('Lehistan-Litvanya’yı Rusya, Prusya ve Avusturya üç seferde (1772, 1793, 1795) **paylaştı**. Ülke haritadan silindi. Milyonlarca Leh, Ukraynalı, Belaruslu ve Yahudi çarın halkı oldu.',54,32,2400,t='Paylaşılan Lehistan',bolge='m1796',lej='m1796',yaz='Lehistan topraklarının doğusu@25.5,53.6'),
  ZZ('Boş cepheler mi?','“Potemkin köyü” sözü de bu yıllardan: çariçe geçerken nehir kıyısına **boş cepheler** dikildiği söylenir. Tarihçiler çoğunu abartma sayar: evler süslenmişti, ama köyler gerçekti.',**YAZ,a=ob('ruizba',120,238,s=.8,kar=0),b=ob('ruizba',330,238,s=.8,kar=0))),
 tani('Katerina’yı tart',
  q3('Pugaçov okuma yazma bilmiyordu, Rusçayı bile Kazak ağzıyla konuşuyordu. Neden “ben **çarım**” dedi de “çarlık bitsin” demedi?',dict(**KAR,a=dict(kisi(150,238,sapka='kalpak',sc='#a3231b',c='#3a4a6a',sakal=1,t='Pugaçov')),b=ky(320),c=kd(400)),['Halk iyi çara inanıyordu','Gerçekten çar olduğunu sanıyordu','Katerina ile evlenmek istiyordu'],'Köylüye göre kötü olan çar değil, onu **kandıran** boyarlardı. Bu inanç 1905’teki bir pazar günü kırılacak.',['','Kendi adını biliyordu; karısı da tanıdı.','Onu manastıra kapatacağını söylüyordu.']),
  q3('Karadeniz kıyısı alındı. Bozkır artık akın yolu değil. Bir yüzyıl içinde orada ne **değişir**?',dict(m=dict(k='ghharita',x=240,y=145,en=47.5,boy=35,km=1500,bolge='m1796',boladi=1,goster='siv azak')),['Buğday tarlaları ve limanlar kurulur','Göçebeler geri döner, çadırlar kurulur','Yerler boş kalır, orman büyür'],'Odessa 1794’te kuruldu; yüzyıl sonra Avrupa’nın ekmeği buradan gidiyordu. Bedeli: Tatarların ve **Nogayların** boşalan köyleri.',['','Tersine, göçe zorlandılar.','Dünyanın en verimli toprağıdır.'])))

# ───────── 7
n1812=D('n1812','1812: Napolyon’u ne yendi?',11,
 A('Niemen’i geçen ordu',
  KP('1801–1825 · I. Aleksandr','Rusya artık\nbüyük bir devlet','Avrupa’nın hâkimi\nkapıda','Katerina’nın torunu **Aleksandr**, Napolyon’la önce savaştı, sonra anlaştı. Napolyon’un şartı İngiltere’yle ticareti kesmekti. Rusya kesmedi. Haziran 1812’de sınırda dev bir ordu belirdi.'),
  M('Ordu 420 bini aşkın. Yarısı Fransız değil: Leh, Alman, İtalyan. Rusların batıdaki kuvveti bunun yarısından az. Hedef **Moskova**, bin kilometre içeride.',54.8,31,1500,yeni=1,goster='vil smol boro mos',oklar='23.8,54.8 25.3,54.8 30,55.1 32,54.9 35.8,55.4 37.2,55.7:#b5702f:8'),
  T('Ordu yanında **üç haftalık** ekmek taşıyordu; gerisini yoldan bulacaktı. Avrupa’da işe yarardı: köyler sık, ambarlar dolu. Burada köyler seyrek, yollar toz ya da balçık.',yeni=1,**YAZ,a=sb(90,c='#2f4a7a'),b=ob('at',200,238),c=ob('ruizba',370,238,s=.8,kar=0)),
  T('Rus komutanı **Barclay de Tolly** geri çekildi. Haklıydı, ama asker “kaçıyoruz” diye homurdandı. Yerine altmış yedi yaşındaki **Kutuzov** getirildi. Şimdi yerlerinde sen varsın.',yeni=1,**YAZ,a=sb(140,sakal=0,t='Barclay'),b=sb(330,c='#3f5f4a',sakal=1,t='Kutuzov'))),
 dict(t='ru1812',h='Rus ordusunun komutanı sensin',b='Altı durakta ikişer karar: **çekil** ya da **savaş**; ambarları **yak** ya da bırak. Ordunu koru, sabrı tüketme, sınırı geçen Napolyon’u 45 binin altına indir.',ex='Gerçekte Kutuzov çoğunlukla çekildi, **Borodino’da** bir kez savaştı, Moskova’yı bıraktı ve dönüşte aç orduyu izledi. Sayılar yuvarlanmış bir modelin sayılarıdır.'),
 A('Minard’ın çizgisi',
  F('Bir Fransız mühendisin 1869’da çizdiği ünlü grafik. Kahverengi şerit **gidiş**, siyah şerit dönüş; kalınlık asker sayısı. Sınırda 422 bin, Moskova’da 100 bin, dönüşte 10 bin.','minard'),
  T('Şeridin inceldiği yere iyi bak: ordunun yaklaşık yarısı **ilk iki ayda**, yazın eridi. Sıcak, kirli su, tifüs, açlık, firar. “General Kış” ancak dönüşte sahneye çıktı.',yeni=1,**KGD,a=cb(90,176,'Haziran','422 bin',c='#d9a77a',w=80),b=cb(200,73,'Ağustos','175 bin',c='#d9a77a',w=80),c=cb(310,42,'Moskova','100 bin',c='#d9a77a',w=80),d=cb(420,8,'Aralık','10 bin',c='#4a4038',w=80)),
  T('Moskova’ya giren Napolyon, anahtarı getirecek bir heyet bekledi. **Kimse gelmedi**. O gece yangın başladı; şehrin dörtte üçü yandı. Beş hafta barış mektubu bekledi. O da gelmedi.',yeni=1,**GEC,a=sb(120,c='#4a5a7a',sakal=0,t='Napolyon',tc=AC),b=ob('rukale',340,238,s=.7))),
 tani('Neyin yendiğini söyle',
  q3('Okul kitapları “Napolyon’u **kış** yendi” der. Minard’ın çizgisine bakarak nasıl düzeltirsin?',dict(**KGD,a=cb(130,176,'Haziran','422 bin',c='#d9a77a'),b=cb(240,42,'Eylül','100 bin',c='#d9a77a'),c=cb(350,8,'Aralık','10 bin',c='#4a4038')),['Kış, zaten erimiş orduyu bitirdi','Kış hiç etkili olmadı, hava ılıktı','Kış yalnız Rus ordusunu vurdu'],'Dört askerden üçü **kar düşmeden** kaybedilmişti. Mesafe ve açlık işi yaptı, soğuk noktayı koydu.',['','Kasımda −20, −30 dereceler yazılır.','Ruslar da çok kayıp verdi, ama kendi ülkelerindeydi.']),
  q3('Napolyon Moskova’da beş hafta **bekledi**. Neden hatasıydı?',dict(**GEC,a=sb(150,c='#4a5a7a',sakal=0,t='Napolyon',tc=AC)),['Dönüş soğuklara kaldı','Moskova’da yiyecek çoktu','Ordusu dinlenip güçlendi'],'Başkent düşünce barış yapılır sanıyordu. Aleksandr ise **susmayı** seçti. 19 Ekim’de çıktıklarında dönüş için en kötü zamandı.',['','Ambarların çoğu yanmıştı.','Atlar açlıktan öldü; at gidince top da yük de kaldı.']),
  q3('Rus subaylar 1814’te Paris’e kadar gitti. Orada **serfsiz** bir ülke gördüler. Dönünce ne olabilir?',dict(**YAZ,a=sb(140,t='genç subay'),b=ky(340,t='köylüsü')),['Düzeni değiştirmek isterler','Köylülerini daha sıkı bağlarlar','Ordudan toplu hâlde ayrılırlar'],'Savaşı köylüyle omuz omuza kazanmışlardı. On bir yıl sonra o subayların bir kısmı **ayaklanacak**.',['','Kimi öyle yaptı, ama yeni olan ötekiler.','Tersine, güçleri ordudaydı.'])),tag='Yap')

# ───────── 8
reform=D('reform','Zincir çözülüyor: 1825–1881',10,
 A('Meydanda donan alaylar',
  KP('1825–1881 · I. Nikolay, II. Aleksandr','Paris’i gören\nsubaylar döndü','serflik\ntartışılıyor','Aralık 1825’te Aleksandr öldü. Kardeşleri arasında kimin çar olacağı iki hafta belirsiz kaldı. Paris’i görmüş genç subaylar bu **boşluğu** kullandı.'),
  F('Petersburg’da üç bin asker meydana dizildi, anayasa istedi. Ne yapacaklarına karar veremeden saatlerce **donup beklediler**. Akşam I. Nikolay topa emir verdi. Beş önder asıldı, yüzden çoğu Sibirya’ya sürüldü.','dekab'),
  T('Adları **Dekabristler**: “aralıkçılar”. On bir kadın, unvanını ve çocuklarını bırakıp kocasının ardından Sibirya’ya gitti. Yenildiler, ama yüz yıl boyunca her devrimci onları andı.',yeni=1,**KAR,a=dict(kisi(150,238,kad=1,c='#6a3f5a',t='Prenses Volkonskaya')),b=ob('at',340,238))),
 B('zaman','Yenilgi reform getirir',
  M('Osmanlı, İngiltere ve Fransa Rusya’ya karşı birleşti: **Kırım Savaşı**. İngiliz askeri gemiyle üç haftada geldi; Rus askeri Moskova’dan **yürüyerek** üç ayda. Güneye demiryolu yoktu.',49.2,34.5,2500,t='1853 – 1856',i='Kırım Savaşı',goster='siv mos',oklar='28.5,42.5 32.5,44.2:#b5432f:7|37.5,55 36.5,50 34.3,45.6:#2f5a8a:5',lejek='#b5432f=Müttefikler|#2f5a8a=Rus ordusu'),
  F('II. Aleksandr: “Serfliği **yukarıdan** kaldırmak, aşağıdan kalkmasını beklemekten iyidir.” 1861 bildirisi köyde okunuyor. Yirmi milyondan çok insan özgür oldu: ABD’den iki yıl önce.','serf',t='1861',i='özgürlük'),
  ZZ('Küçük harfler','Toprak bedava değildi. Köylü, devletin soyluya ödediği parayı **49 yıl** taksitle geri verecekti. Borç bitene kadar köyünden ayrılması da köy meclisinin iznine bağlıydı.',i='49 yıl taksit',**YAZ,a=ky(120,yuz='uzgun',t='özgür köylü'),b=ob('belge',300,140,w=160,h=170,t='49 taksit',z1=22)),
  F('“Halkın İradesi” örgütü çarı sekiz kez öldürmeyi denedi. 13 Mart 1881’de ikinci bomba buldu. O sabah sınırlı bir **meclis** taslağını onaylamıştı. Öldüğü yerde bu kilise yükseldi.','kan',t='1881',i='bomba')),
 A('Geri dönen el',
  T('Oğlu III. Aleksandr taslağı yırttı. Sansür, gizli polis **Ohrana**, okullarda Ruslaştırma. Suikastten sonra Yahudi mahallelerine saldırılar yayıldı: **pogrom**. İki milyon Yahudi ülkeden göçtü.',yeni=1,**SAR,a=cr(130,c='#3a4a3a',t='III. Aleksandr'),b=ob('belge',250,130,w=100,h=130,t='meclis',z1=18),x=ob('carpi',250,140,w=34),c=dict(kisi(390,238,sapka='silindir',c='#1d1d22',biyik=1,t='Ohrana')))),
 tani('Yarım kalan özgürlük',
  q3('1861’den sonra köylü artık satılamıyor. Yine de çoğu **öfkeli**. Neden?',dict(**YAZ,a=ky(150,yuz='kizgin'),b=ob('belge',330,140,w=150,h=160,t='49 taksit',z1=22)),['Ektiği toprağa borçlandı','Efendisinin evini özledi','Şehre gitmeye zorlandı'],'Köylüye göre toprak zaten **ekenindi**. Üstelik en iyi parçalar soyluda kaldı. “Gerçek ferman saklanıyor” söylentisi yayıldı.',['','Kimi hizmetkâr açıkta kaldı, ama öfkenin nedeni bu değil.','Tersine, köyden ayrılması zordu.']),
  q3('Çarı öldürenler halkın ayaklanacağını **umuyordu**. Ne oldu?',dict(**KAR,a=ky(150,yuz='uzgun'),b=kd(240,yuz='uzgun'),c=ky(330,yuz='uzgun',c='#6a6a5a')),['Halk yas tuttu, düzen sertleşti','Halk sarayı bastı, meclis kuruldu','Ordu ikiye bölündü, savaş çıktı'],'Köylü için çar hâlâ “kurtarıcı”ydı. Bomba, onun imzaladığı **ilk adımı** da yok etti.',['','Meclis için 25 yıl daha gerekecek.','Ordu bağlı kaldı.']),
  q3('1887’de III. Aleksandr’a suikast hazırlayan bir öğrenci asıldı. On yedi yaşındaki kardeşi ise büyüyünce **“biz başka yoldan gideceğiz”** diyecek. Kim?',dict(**KGD,a=yazi(240,120,'Ulyanov kardeşler',30,G1),b=yazi(240,170,'Aleksandr (21) · Vladimir (17)',20,G1)),['Lenin','Stalin','Tolstoy'],'Vladimir Ulyanov, takma adıyla **Lenin**. Sözün kendisi büyük olasılıkla sonradan yakıştırıldı, ama yolu gerçekten değişti: bomba değil, örgüt.',['','O bir Gürcü kunduracının oğluydu.','O sırada altmışına yakın, ünlü bir yazardı.'])))

# ───────── 9
kultur=D('kultur','Kalem, soba ve semaver',9,
 A('Sansürün altında büyüyen edebiyat',
  KP('1820–1910 · şehirde konak, köyde soba','meclis yok,\ngazete sansürlü','tartışma\nromana taşındı','Siyaset konuşmak yasaktı. İnsanlar serfliği, Tanrı’yı, Batı’yı **romanların** içinde tartıştı. Bu yüzden Rusya’da yazar, yalnız yazar değildir.')),
 B('oku','Üç hayat, üç kitap',
  F('**Puşkin** (1799–1837). Rusçayı, salonların Fransızcasının yanında ayağa kaldıran şair. Büyük dedesi, Petro’ya İstanbul’dan getirilen Afrikalı bir çocuktu. Karısının onuru için girdiği **düelloda** öldü.','puskin'),
  F('**Dostoyevski** (1821–1881). Yasak kitap okuduğu için idama götürüldü; kurşun beklerken af okundu: hepsi bir **gösteriydi**. Dört yıl kürek mahkûmluğundan sonra “Suç ve Ceza”yı yazdı.','dosto'),
  F('**Tolstoy** (1828–1910). Kırım Savaşı’nda subay, sonra “Savaş ve Barış”. Kont olmaktan utandı, çarık giydi, köylü okulu açtı. 82 yaşında gece evden **kaçtı**; bir tren istasyonunda öldü.','tolstoy')),
 A('Köydeki ev',
  F('Köyün evi: **izba**. Çivi az kullanılır, kütükler köşede birbirine geçer. Pencere küçüktür, çerçevesi oymalı: kötülüğü dışarıda tutsun diye.','izba'),
  T('İçeride her şey **sobanın** çevresinde döner. Odanın dörtte birini kaplar: ekmek orada pişer, çamaşır orada kurur, yaşlılar ve çocuklar **üstünde** uyur. Karşı köşede ikona asılıdır.',yeni=1,**EV,s=kt(110,170,'soba',160,136,'#f3efe6',z1=22),y=yazi(110,88,'üstünde uyunur',15),b=kd(260),c=ob('rusem',350,238,s=.62),d=kt(430,70,'ikona',70,54,'#e0b33a',z1=16)),
  F('**Semaver**: ortasında kömür borusu olan su kazanı. Üstteki demlikte koyu çay, altta kaynar su. Bizim semaverin de adı buradan gelir: *samo-var*, “kendi kaynayan”.'.replace('*samo-var*','“samo-var”'),'semaver')),
 soh('Tula’dan Moskova’ya, üçüncü sınıf vagon, 1895','Agafya','pazara giden köylü',
  (['Buyur, çay iç. **Şekeri** ısır, çayı üstünden içersin. Tabağa dök, soğusun.'],['Kışın köyde ne yapıyorsunuz?','Altı ay kar. Erkekler şehre inşaata gider, biz dokuruz. Cumartesi **banya**: buhar, huş dalı, sonra kara atla. Hasta olmazsın.'],['Nereye gidiyorsunuz?','Oğlum Moskova’da **fabrikada**. On iki saat çalışıyor, on kişi bir odada yatıyorlar. Bahara tarlaya döner. Artık dönmek istemiyor.']),
  (['Bizim köyde efendi kalmadı. Vişne bahçesini bir **tüccar** aldı, dedesi o evin serfiydi.'],['Efendiye ne oldu?','Paris’te diyorlar. Kiler boş, piyano dolu. **Borçla** yaşadı, borçla gitti.'],['Tüccar iyi biri mi?','Kesti ağaçları, yazlık evler yapıyor. Şehirli kiralıyor: **daça** derler. Bunun tiyatrosunu da yazacaklarmış.'])),
 tani('Kültürün izi',
  q3('Meclis ve özgür gazete yokken bir romancının **hapse** atılması neyi gösterir?',dict(**KGD,a=ob('belge',240,145,w=130,h=170,t='roman',z1=24)),['Sözünün devleti korkuttuğunu','Kitabının kötü yazıldığını','Halkın hiç kitap okumadığını'],'Eleştirinin başka yolu yoksa **roman** siyaset olur. Bu gelenek Sovyet yıllarında da sürecek: Pasternak, Soljenitsin.',['','En iyileri de sürüldü.','Az kişi okurdu, ama yüksek sesle, birçok kişiye.']),
  q3('Agafya’nın oğlu kışın fabrikada, yazın tarlada. **1905’e** on yıl var. Köye bahar için dönünce yanında ne getirir?',dict(**YAZ,a=asr(140,t='oğul'),b=kd(320,t='Agafya'),c=ky(400)),['Şehirde duyduğu fikirleri','Köyü zengin edecek parayı','Fransızca konuşmayı'],'Grev, sendika, broşür. Rus işçisi hâlâ yarı **köylüydü**; şehirdeki öfke her bahar köye de taşındı.',['','Ücret ancak karnını doyuruyordu.','O, konaktakilerin diliydi.'])))

# ───────── 10
YOLT=[[37.6,55.8],[44,56.3],[49.1,55.8],[56,58],[60.6,56.8],[65.5,57.1],[73.4,55],[82.9,55],[92.9,56],[98,55.9],[104.3,52.3],[107.6,51.8],[113.5,52],[122,53.9],[128.5,51],[132.9,48.8],[135.1,48.5],[133.5,45.5],[131.9,43.1]]
tren=D('tren','Sibirya’ya döşenen ray',11,
 A('Dokuz bin kilometre',
  KP('1891–1916 · bakan Witte, çar II. Nikolay','Kırım’da demiryolu\neksikti','ülkeyi baştan\nbaşa ray','Kırım’daki yenilgi unutulmadı. Maliye bakanı **Sergey Witte**, Fransız borcu ve votka tekeliyle dünyanın en uzun hattına para buldu. 1891’de Vladivostok’ta ilk taşı genç Nikolay koydu.'),
  M('Moskova’dan Vladivostok’a dokuz bin küsur kilometre. İki uçtan ve ortadan aynı anda başlandı. Asker, mahkûm ve köylü çalıştı. Kazma kürek; toprak yılın yarısı **taş gibi donuk**.',57,85,8200,goster='mos yek novos irk vla',cizgi=' '.join(f'{a},{b}' for a,b in YOLT)+':#a3231b:5'),
  T('Para azdı, bu yüzden hat **tek raylı** yapıldı: iki yönden gelen tren aynı rayı kullanır. Karşılaşınca biri beklemeli. Bekleme yerine **makas** denir: yan yana iki kısa ray.',yeni=1,**KAR,a=ob('ruray',240,236,s=.95))),
 dict(t='rutren',h='Makasları sen yerleştir',b='Bir aralıkta aynı anda tek tren olabilir. **En uzun aralık** bütün hattın hızını belirler. Durak numaralarına dokun, makas kur.',ex='Hat ilk yıllarında günde ancak birkaç çift tren geçirebildi. 1904’te Japonya saldırdığında asker Mançurya’ya **haftalar** içinde damladı. Sonra ikinci ray döşendi.',tur=[
  dict(b='Düz bozkır: sekiz aralık, her biri **bir saat**. Üç makas hakkın var. Günde beş çift tren geçir.',sure=[1]*8,hak=3,hedef=5,ex='Eşit bölmek en iyisi. Bir aralığı bir saat, ötekini üç saat yapsan **yavaş olan** kazanırdı.'),
  dict(b='İki yerde ırmak var, köprülerden **ağır** geçiliyor: neredeyse üç saat. Orayı bölemezsin. Dört makasla üç çift.',sure=[1,1,3,1,1,1,2.8,1,1],hak=4,hedef=3,ex='Köprünün **iki yanına** makas koydun. Yavaş yer değiştirilemiyorsa, trenler hemen önünde ve ardında buluşmalı.'),
  dict(b='Dağ hattı: aralıkların hepsi farklı. Beş makasla üç çift tren geçir.',sure=[1.2,1,.8,2.6,1,1.4,1,3,1,1,.9],hak=5,hedef=3,ex='Darboğazı bulan, gerisini **daha az** makasla çözer. Baykal kıyısında 14 çiftten 48 çifte çıkmak için ikinci ray gerekti.')]),
 dict(t='isyol',h='Yedi gün, bir pencere',b='1913. Moskova’dan Vladivostok’a bilet aldın. Dışarıda kayın ormanı; bir gün, iki gün, **üç gün** aynı orman.',arac='buhar',km=2600,ileri='Sonraki durak',yol=YOLT,bolge='m1914',boladi=0,dur=[
  dict(yer='mos',t='Moskova',b='Birinci sınıfta kütüphane, banyo ve piyano. Üçüncü sınıfta tahta ranza, çaydanlık ve on kişinin sohbeti. Her vagonda bir **kaynar su kazanı** var; bugün de öyle.'),
  dict(yer='yek',t='Yekaterinburg',b='Ural’ı geçtin; dağ sanırsın, tepe çıkar. Yol kenarında bir taş direk: bir yüzü **Avrupa**, öteki Asya. Eski sürgün kafileleri burada durur, toprağı öperdi.'),
  dict(yer='novos',t='Novosibirsk',b='Yirmi yıl önce burada bir köy vardı. **Ob köprüsü** yapılırken işçiler kaldı, şehir oldu. Bugün Rusya’nın üçüncü büyük şehri.'),
  dict(yer='irk',t='İrkutsk ve Baykal',b='Dünyanın en derin gölü: 1.642 metre. Hat bitmeden trenler **buz kıran bir gemiyle** karşıya geçti. 1904 kışında buzun üstüne ray döşenip vagonları atlar çekti.',g='rus-gol',sag='Kıyı boyunca otuzdan çok tünel.'),
  dict(yer='cita',t='Çita',b='Ovada yeni köyler: her yıl yüz binlerce köylü toprak için göçüyor. Göçmen vagonunda ailenin yanında **ineği** de yolculuk ediyor.'),
  dict(yer='hab',t='Habarovsk',b='Amur köprüsü 1916’da bitince hat ilk kez baştan sona **Rus toprağından** geçti. Ondan önce kestirme yol Mançurya’dan, yani Çin’den gidiyordu.'),
  dict(yer='vla',t='Vladivostok',b='Peronda 9.288 yazan bir taş. Saat farkı yedi saat; istasyon saati uzun yıllar **Moskova’yı** gösterdi. Karşında Japon Denizi.')]),
 tani('Rayın gösterdiği',
  q3('Hat, Vladivostok’taki donanmayı besleyecekti. Japonya neden **bitmesini beklemeden** saldırdı?',dict(m=dict(k='ghharita',x=240,y=145,en=46.5,boy=121,km=3700,goster='vla cita irk',cizgi='104.3,52.3 107.6,51.8 113.5,52 117.5,49.6 126.6,45.8 131.9,43.1:#a3231b:5',yaz='Japonya@136,37.5|Mançurya@124,46.5')),['Hat bitince Rusya daha hızlı asker yığardı','Hattın Japon şirketine satılmasını istiyordu','Rus ordusu o yıl tatil yapıyordu'],'1904’te Baykal çevresi hâlâ kopuktu. Japonya kapanan bir **pencereyi** kullandı ve kazandı. Sonucu sonraki derste.',['','Satılık değildi.','Ordu vardı, ama yedi bin kilometre uzakta.']),
  q3('Witte rayı, fabrikayı, borcu getirdi; köylünün buğdayını satıp ödedi: “**Aç kalırız ama ihraç ederiz**.” Bundan kim kazandı, kim ödedi?',dict(**KGD,a=kt(125,140,'buğday\nsatılır',150,80,'#e2dcc6',z1=20),o=ok(208,140,270,140,c=G1),b=kt(355,140,'ray, fabrika,\nfaiz',150,80,'#d8e4f0',z1=20)),['Sanayi kazandı, köylü ödedi','Köylü kazandı, sanayi ödedi','Fransızlar ödedi, kimse kazanmadı'],'1891’deki kıtlıkta yüz binlerce insan öldü; ihracat ancak geç durduruldu. Aynı denklemi otuz yıl sonra **Stalin** çok daha sert kuracak.',['','Vergisi arttı, ekmeği azaldı.','Faizini aldılar, ta 1917’ye kadar.'])),tag='Yap')
