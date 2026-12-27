"""Soğuk Savaş: dünya haritası, yerler ve yeni dersler, birinci yarı (soguk-savas-tarihi.py kullanır)."""
from kur import *
import random
H=json.load(open(f'{KOK}/uret/veri/dunya2-harita.json',encoding='utf-8'));H.pop('alan',0)
AB='#5f86bd';SB='#c4574b';SSCB='RUS UKR BLR EST LVA LTU MDA GEO ARM AZE KAZ KAB UZB TKM KGZ TJK'
H['bolge']=dict(
 nato=dict(ad='NATO',renk=AB,il='USA CAN GBR FRA BEL NLD LUX NOR DNK ISL ITA PRT GRC TUR DEW GRL',x=-98,y=40),
 sovyet=dict(ad='Sovyetler\nBirliği',lej='Sovyetler Birliği',renk='#b23a30',il=SSCB,x=60,y=57),
 varsova=dict(ad='Varşova Paktı',renk='#dd8a7a',il='POL DEE CZE SVK HUN ROU BGR ALB',x=21,y=48.5),
 kuzeykore=dict(ad='Kuzey Kore',renk=SB,il='PRK',x=127,y=40.2),guneykore=dict(ad='Güney Kore',renk=AB,il='KOR',x=127.9,y=36.4),
 kuzeyviet=dict(ad='Kuzey\nVietnam',renk=SB,il='VNN',x=105.2,y=20.9),guneyviet=dict(ad='Güney\nVietnam',renk=AB,il='VNS',x=108,y=13.4))
H['yazi']=[['Atlas\nOkyanusu',-35,32,3500,40000,0,13,'su'],['Büyük\nOkyanus',-140,12,9000,40000,0,13,'su'],['Hint\nOkyanusu',78,-18,6000,40000,0,13,'su'],['Akdeniz',18.5,34.2,1500,7000,0,12,'su'],['Karadeniz',34.2,43.3,600,5000,0,12,'su'],['Kuzey\nDenizi',3.5,56.2,900,4000,0,12,'su'],['Japon\nDenizi',133.5,40,700,4000,0,12,'su'],['Sarı\nDeniz',123.4,36,500,3000,0,12,'su']]
H['kay']='Natural Earth · kabartma: Terrain Tiles';H['kabart']='dunya-kabartma'
P=lambda la,lo:(round((lo-H['b0'])*H['kx']),round((H['e0']-la)*H['ky']))
YER={
'berlin':('Berlin','Almanya',52.517,13.40,'ikiye bölünen şehir','Savaştan sonra dört ülke bölüştü; 1961’de ortasına duvar çekildi.'),
'moskova':('Moskova','Sovyetler Birliği',55.752,37.617,'Sovyet başkenti','Kremlin burada.'),
'washington':('Washington','ABD',38.90,-77.04,'ABD’nin başkenti','Beyaz Saray burada.'),
'havana':('Havana','Küba',23.13,-82.38,'on üç günün adası','1962’de Sovyet füzeleri adaya yerleştirildi.'),
'incirlik':('İncirlik','Adana, Türkiye',37.00,35.43,'hava üssü','1955’te açılan ortak üs. U-2 casus uçaklarının bir bölümü buradan kalkıyordu. Bugün de kullanılıyor.'),
'izmir':('Çiğli','İzmir, Türkiye',38.51,27.01,'Jüpiter füzelerinin merkezi','1961–1963 arasında çevresindeki beş alanda **15 Jüpiter** füzesi durdu. Küba krizinin gizli pazarlığında bunlar kaldırıldı.'),
'sinop':('Sinop','Karadeniz kıyısı, Türkiye',42.02,35.12,'dinleme istasyonu','Karadeniz’in tam ortasına uzanan bir burun. Tepedeki Amerikan antenleri Sovyet füze denemelerini ve telsizlerini **dinliyordu**.'),
'pirinclik':('Pirinçlik','Diyarbakır, Türkiye',37.90,40.00,'füze radarı','1955’te kurulan dev radar, Sovyet deneme alanından kalkan füzeleri **1.000 kilometreyi** aşan uzaklıktan izliyordu.'),
'karamursel':('Karamürsel','Kocaeli, Türkiye',40.69,29.62,'fil kafesi anten','Halka biçimli dev bir anten: telsizin **hangi yönden** geldiğini buluyordu. 1979’da kapandı.'),
'seul':('Seul','Güney Kore',37.566,126.99,'Güney’in başkenti','Bir yılda dört kez el değiştirdi.'),
'pyongyang':('Pyongyang','Kuzey Kore',39.02,125.75,'Kuzey’in başkenti','Savaşta neredeyse tümüyle yıkıldı.'),
'pusan':('Pusan','Güney Kore',35.18,129.07,'son liman','Eylül 1950’de Güney’in elinde kalan tek büyük şehir.'),
'kunuri':('Kunuri','Kuzey Kore',39.71,125.88,'Türk Tugayı’nın savaşı','Kasım 1950.'),
'hanoi':('Hanoi','Kuzey Vietnam',21.03,105.85,'Kuzey’in başkenti','Bugün bütün Vietnam’ın başkenti.'),
'saygon':('Saygon','Güney Vietnam',10.77,106.70,'Güney’in başkenti','Bugünkü adı Ho Şi Minh şehri.'),
'dien':('Dien Bien Phu','Vietnam',21.39,103.02,'Fransızların yenildiği vadi','1954.'),
'kabil':('Kabil','Afganistan',34.53,69.17,'Afgan başkenti','Sovyet ordusu 1979’da girdi.'),
'termez':('Termez','Sovyet sınırı',37.22,67.28,'köprünün başı','Son konvoy buradan döndü.'),
'tahran':('Tahran','İran, 1953',35.70,51.42,'başbakan devrildi','Başbakan **Musaddık**, İngilizlerin işlettiği petrolü millîleştirdi. Ağustos 1953’te bir darbeyle devrildi. CIA, darbedeki payını altmış yıl sonra kendi belgesiyle kabul etti.','sog-musaddik'),
'guatemala':('Guatemala','Orta Amerika, 1954',14.63,-90.51,'muz şirketi ve darbe','Başkan Arbenz boş duran büyük arazileri köylüye dağıtıyordu; çoğu bir Amerikan **muz şirketinindi**. CIA’in kurduğu silahlı güç girdi, Arbenz görevi bıraktı.'),
'budapeste':('Budapeşte','Macaristan, 1956',47.50,19.04,'on iki günlük ayaklanma','Halk ayaklandı, yeni hükümet Varşova Paktı’ndan **çıkacağını** duyurdu. 4 Kasım’da Sovyet tankları girdi. İki binden fazla Macar öldü, iki yüz bini ülkeden kaçtı.'),
'kinsasa':('Kinşasa','Kongo, 1960–61',-4.32,15.31,'öldürülen başbakan','Yeni bağımsız ülkenin başbakanı **Lumumba**, iç savaşta Sovyetler’den yardım isteyince Batı onu tehlike saydı. Tutuklandı ve öldürüldü. Belçika 2002’de ahlaki sorumluluğunu kabul etti.'),
'prag':('Prag','Çekoslovakya, 1968',50.08,14.43,'yarıda kalan bahar','Hükümet sansürü kaldırdı, buna “insan yüzlü sosyalizm” dedi. 20 Ağustos gecesi Varşova Paktı’nın yüz binlerce askeri **girdi**; yenilikler geri alındı.','sog-prag'),
'santiago':('Santiago','Şili, 1973',-33.45,-70.66,'saraya bomba','Seçimle gelen sosyalist başkan **Allende**, ordunun darbesiyle devrildi. ABD onu zayıflatmak için gizlice para harcamıştı; darbeye doğrudan katıldığına dair kanıt bulunmadı.','sog-sili'),
'luanda':('Luanda','Angola, 1975',-8.84,13.23,'bağımsızlık ve iç savaş','Portekiz çekilince üç örgüt savaşa tutuştu. Bir yanda Sovyet silahı ve **Küba askeri**, öte yanda ABD ve Güney Afrika. Savaş 2002’ye kadar sürdü.'),
'managua':('Managua','Nikaragua, 1980’ler',12.13,-86.25,'gizli para','Solcu hükümete karşı savaşan gruba ABD para verdi. Kongre bunu yasaklayınca yönetim **İran’a gizlice silah satıp** gelirini oraya aktardı.'),
'bandung':('Bandung','Endonezya',-6.91,107.61,'üçüncü yolun toplantısı','1955.'),
'kahire':('Kahire','Mısır',30.04,31.24,'Süveyş krizi','1956.'),
'belgrad':('Belgrad','Yugoslavya',44.80,20.46,'Tito’nun başkenti','1961’de Bağlantısızlar burada toplandı.'),
'gdansk':('Gdansk','Polonya',54.37,18.65,'tersane grevi','1980.'),
'leipzig':('Leipzig','Doğu Almanya',51.34,12.37,'pazartesi yürüyüşleri','1989.'),
'bukres':('Bükreş','Romanya',44.43,26.10,'1989’un son devrimi','Aralık 1989.'),
'sofya':('Sofya','Bulgaristan',42.70,23.32,'Bulgar başkenti','Kasım 1989.'),
'reykjavik':('Reykjavik','İzlanda',64.15,-21.94,'satranç ve füze pazarlığı','1972 ve 1986.'),
}
SOLET=set('gdansk seul kunuri pyongyang karamursel budapeste kinsasa santiago leipzig belgrad'.split())
yerler={}
for k,q in YER.items():
  a,i,la,lo,n,d=q[:6];X,Y=P(la,lo);r=dict(a=a,i=i,k='s',x=X,y=Y,n=n,d=d)
  if k in SOLET:r['et']='sol'
  if len(q)>6:r['g']=q[6]
  yerler[k]=r
def M(b,en=50,boy=20,km=4200,t=None,i=None,yeni=0,**o):
  a=dict(k='ghharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',bolge='',boya='',il='',yaz='',cizgi='',oklar='',lej='',lejek='',boladi=1);a.update(o);r=dict(b=b,a=dict(m=a))
  if t:r['t']=t
  if i:r['i']=i
  if yeni:r['yeni']=1
  return r
def F(b,g,t=None,i=None,z=None):
  r=dict(b=b,g='sog-'+g)
  if t:r['t']=t
  if i:r['i']=i
  if z:r['z']=z
  return r
def ZZ(ad,metin,/,i=None,**a):   # card or date with drawn actors
  r=T(metin,yeni=1,**a);r['t']=ad
  if i:r['i']=i
  return r
def B(bicim,h,*b,**k): return dict(t='anlat',h=h,bicim=bicim,beats=list(b),**k)
def soh(h,kisi_,ne,*d): return dict(t='sohbet',h=h,kisi=kisi_,ne=ne,d=[dict(m=q[0] if isinstance(q[0],list) else [q[0]],o=[list(o) for o in q[1:]]) for q in d])
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
ODA=dict(zf=ob('fon',240,145,z=-9,c='#dfe3df'),zz=ob('zemin',240,246,z=-8,c='#a89f8a'))
GECE=dict(zf=ob('fon',240,145,z=-9,c='#1a2238'),zz=ob('zemin',240,246,z=-8,c='#30384e'))
K='#b5302a';Yy='#2f7d43';OR='#b85a00';MV='#2f5a8a';G1='#4a463e'
def abd(x,y=238,/,**k): return dict(kisi(x,y,c='#2f4a7a',ceket=1),**k)
def sov(x,y=238,/,**k): return dict(kisi(x,y,c='#6b4a4a',ceket=1),**k)
BLOK=dict(bolge='nato sovyet varsova',lej='nato sovyet varsova')
def derin(ust): return dict(zf=ob('fon',240,145,z=-9,c='#1f4a6b'),zz=ob('kutu',240,ust/2-6,z=-8,w=500,h=ust+12,t='',c='#cfe4f0',cc='#9cc4dc'))
def altin(ust): return dict(zf=ob('fon',240,145,z=-9,c='#8a7452'),zz=ob('kutu',240,ust/2-6,z=-8,w=500,h=ust+12,t='',c='#cfd6dc',cc='#6f9a55'))

# ───────── Berlin
def dv(t,b,n): return dict(b=b,t=t,a=dict(d=dict(k='ssduvar',x=240,y=145,n=n,vur=n)))
IKI=f'DEW:{AB} DEE:{SB}'
berlin=D('berlin','Duvarın iki yüzü',14,
 A('Şehrin kendisi de bölündü',
  M('1945’te yenilen Almanya’yı dört ülke bölüştü. Batısı **ABD, İngiltere ve Fransa’nın**, doğusu **Sovyetler’in** bölgesi oldu.',51.3,10.5,1150,boya=IKI,yaz='ABD, İngiltere,\nFransa@8.9,51.3|Sovyetler@13.0,51.4'),
  M('Başkent **Berlin** Sovyet bölgesinin içinde, sınırdan 160 kilometre içerideydi. Ama başkent olduğu için o da bölündü: batı yarısı üç Batılı ülkenin, doğu yarısı Sovyetler’in.',52.2,12.2,620,boya=IKI,goster='berlin',cizgi='10.9,52.2 12.9,52.5:#1d1d22:3:1',yaz='160 km@11.7,52.75'),
  M('Yani Batı Berlin, Doğu’nun ortasında bir **ada** gibiydi. İki milyondan fazla insanın ekmeği, sütü, kömürü birkaç yol ve demiryolundan geliyordu. O yollar da Sovyet bölgesinden geçiyordu.',52.2,12.2,620,boya=IKI,goster='berlin',oklar='10.6,52.2 12.0,52.25 13.0,52.45:#1d1d22:4|10.4,53.5 11.8,53.2 13.1,52.65:#1d1d22:4|11.4,50.5 12.1,51.4 13.1,52.35:#1d1d22:4'),
  M('Haziran 1948. Batı bölgelerinde yeni bir para, **mark** çıktı; bölünme kalıcı oluyordu. Stalin karşılık verdi: Batı Berlin’e giden bütün yolları **kesti**. Şehirde 36 günlük yiyecek vardı.',52.2,12.2,620,boya=IKI,goster='berlin',yaz='kapalı@11.6,52.5|kapalı@11.9,53.4|kapalı@12.0,51.3')),
 dict(t='sskopru',h='Şehri havadan besle',tur=[
  dict(b='Yollar kapalı ama gökyüzü açık: 1945’te uçaklar için üç hava koridoru yazıyla güvenceye alınmıştı. İlk hedef yalnız **yiyecek**: günde **1.500 ton**. Uçakları nasıl uçurursun?',hedef=1500,ex='İlk haftalarda eski C-47’ler günde birkaç yüz ton taşıyabildi. Dünyanın dört yanından büyük **C-54’ler** toplanınca iş değişti.'),
  dict(b='Kış geliyor. Yiyeceğe **kömür** de eklenince gereken en az **4.500 ton**. Uçak sayın sabit; pist sayısı da uçağın yerde geçirdiği zaman da önemli.',hedef=4500,ex='General Tunner kuralı koydu: mürettebat uçağın yanından ayrılmaz, kahveyi cip getirir. Berlinliler de üç ayda, çoğunu kadınlar çalışarak, **yeni bir havaalanı** yaptı.')]),
 A('Mendilden paraşüt',
  F('Uçaklar birkaç dakikada bir iniyordu. Tel örgünün arkasında onları izleyen çocuklar vardı. Pilot **Gail Halvorsen** cebindeki iki sakızı onlara verdi. Kavga etmeden böldüler; sakız düşmeyenler kâğıdını kokladı.','havakopru'),
  T('Halvorsen ertesi gün uçaktan mendile bağlı **çikolata** atacağını söyledi. “Hangi uçak sensin?” dediler. “Kanat sallayan.” Haber yayıldı; Amerika’daki okullar mendil dikti, tonlarca şeker atıldı.',yeni=1,zf=ob('fon',240,145,z=-9,c='#cfe0ec'),zz=ob('zemin',240,246,z=-8,c='#9fae7c'),u=ob('ucak',240,50,s=1.5,an='salla'),p1=ob('ssparasut',130,130),p2=ob('ssparasut',250,150),p3=ob('ssparasut',350,120),c1=kisi(90,240,boy='cocuk',yuz='mutlu',c='#8a5a4a'),c2=kisi(200,240,boy='cocuk',yuz='mutlu',c='#4a6a8a'),c3=kisi(320,240,boy='cocuk',yuz='mutlu',c='#5a7a4a')),
  T('Mayıs 1949’da Sovyetler yolları yeniden açtı. Toplam **278 bin uçuş**, 2,3 milyon ton yük. Kazalarda yüze yakın kişi öldü. Üç yıl önce Berlin’i bombalayan uçaklar bu kez onu yaşatmıştı.',yeni=1,a=ob('cubuk',140,215,h=60,w=90,c='#8a9ab0',t='Temmuz 1948',d='günde ≈2.200 ton'),b=ob('cubuk',340,215,h=160,w=90,c=MV,t='Nisan 1949',d='günde ≈7.800 ton'))),
 A('Bir gecede',
  M('Aynı yıl iki ayrı devlet kuruldu: **Batı Almanya** ve **Doğu Almanya**. Aradaki sınır zamanla tel örgüyle kapandı. Ama Berlin’in içinde metroya binip karşıya geçmek hâlâ mümkündü.',52.2,12.0,760,boya=IKI,goster='berlin',yaz='Batı Almanya@9.3,51.9|Doğu Almanya@13.0,51.5'),
  T('1961’e kadar yaklaşık **üç milyon** Doğu Alman Batı’ya geçti, çoğu o kapıdan. Gidenlerin çoğu gençti: hekim, mühendis, usta. Doğu Almanya’nın nüfusu 17 milyondu; ülke elinden akıyordu.',yeni=1,**ODA,a=kisi(120,238,c='#4a6a8a',canta=1),b=kisi(210,238,c='#8a5a4a',canta=1),c=kisi(300,238,c='#5a7a4a',canta=1),o=ok(340,120,450,120,'Batı',c=MV,w=6,ty=-14)),
  T('13 Ağustos 1961, pazar, gece bir. Askerler sokakları **dikenli telle** kapattı. Sabah uyanan Berlinliler işine, nişanlısına, annesine gidemedi. Birkaç gün sonra telin yerine duvar örülmeye başlandı.',yeni=1,**GECE,d=ob('duvar',240,236,w=240,h=70),a=kisi(70,238,yuz='uzgun',c='#8a5a4a'),b=kisi(410,238,yuz='uzgun',c='#4a6a8a'))),
 B('adim','Duvar tek duvar değildi',
  F('1986, Batı tarafından bir bakış. Resimlerle dolu olan **ön duvar**. Arkasındaki boş alan Doğu’ya ait. Şimdi Doğu’dan Batı’ya kaçmak isteyen birinin önüne çıkanları sırayla gör.','bertduvar'),
  dv('Arka duvar','Doğu’da oturanların gördüğü duvar budur. Yanına yaklaşmak bile izne bağlıydı.',1),
  dv('Sinyal teli','Dokununca kuleye **sessiz alarm** gider. Kaçan bunu duymaz.',2),
  dv('Köpek hattı','Uzun bir tele bağlı köpekler ileri geri koşar.',3),
  dv('Gözetleme kulesi','Bütün hat boyunca **300 kadar** kule vardı. Nöbetçiler ikişerdi ve eşleri sık sık değiştirilirdi: birbirlerine güvenip birlikte kaçmasınlar diye.',4),
  dv('Işıklı devriye yolu','Gece boyu aydınlıktı. Araçlar buradan hızla olay yerine giderdi.',5),
  dv('Kum şeridi','Her gün taranırdı; **ayak izi** hemen belli olsun diye. Buraya ölüm şeridi denirdi.',6),
  dv('Hendek','Arabayla duvara yüklenmek isteyeni durdurur.',7),
  dv('Ön duvar','3,6 metre beton. Tepesindeki **boru** yuvarlak olduğu için el tutunamaz. Batılıların gördüğü ve resim yaptığı yüz bu.',8),giris=1),
 B('kartlar','Yine de geçtiler',
  F('Üniversiteli gençler Batı’daki boş bir fırının bodrumundan Doğu’daki bir avluya **145 metre** tünel kazdı. Ekim 1964’te iki gecede 57 kişi sürünerek geçti. Yerdeki levhalar bugün tünelin yolunu gösteriyor.','tunel','57 numaralı tünel','1964'),
  ZZ('Balon','İki aile gizlice yüzlerce metre kumaş alıp **sıcak hava balonu** dikti. İlk deneme sınıra varmadan indi, polis aramaya başladı. Eylül 1979’da sekiz kişi, dördü çocuk, 28 dakikada sınırı aştı.',i='1979',**GECE,b=ob('ssbalon',240,170)),
  ZZ('Son tren','Makinist Harry Deterling, hattın henüz sökülmediğini öğrendi. Aralık 1961’de treni son istasyonda durdurmadı, **tam hızla** Batı’ya sürdü. Trende ailesi ve arkadaşları vardı. Ertesi gün raylar kesildi.',i='1961',**GECE,t=ob('tren',200,238,s=1.6),o=ok(300,110,440,110,'Batı',c='#ffd257',w=6,ty=-14,tc='#ffd257')),
  ZZ('Geçemeyenler','Duvarda en az **140 kişi** öldü: vurulanlar, düşenler, boğulanlar. Son vurulan Chris Gueffroy yirmi yaşındaydı; Şubat 1989’da, duvarın açılmasından dokuz ay önce.',i='1961–1989',m=yazi(240,150,'en az 140',44,'#5a3a3a'))),
 kk('ABD Başkanı Kennedy','On altı saat namlu namluya',
  dict(z='27 Ekim 1961, akşam',b='Doğu Alman polisi, geçiş kapısı **Checkpoint Charlie’de** bir Amerikan diplomatından kimlik istedi; anlaşmaya göre isteyemezdi. ABD oraya tank yolladı, Sovyetler de. Şimdi iki taraftan onar tank, **yüz metre** arayla, motorları çalışır hâlde duruyor.',g='sog-checkpoint',
   o=[['Moskova’ya gizli haber: siz çekilin, biz de çekiliriz','Gerçekte bu oldu. Kennedy, kardeşinin görüştüğü bir Sovyet görevlisi üzerinden haber yolladı.'],['Tanklarla duvarı yıkın','Berlin’deki Amerikan generali bunun için tanklara kepçe taktırmıştı. Ama karşıda da dolu namlular vardı.']]),
  dict(z='28 Ekim, sabah',b='Sovyetler de çekilmek istiyor. Ama iki taraf da **ilk çekilen** olarak görünmek istemiyor.',a=dict(zf=ob('fon',240,145,z=-9,c='#cfd6dc'),zz=ob('zemin',240,246,z=-8,c='#8f8f8c'),t1=ob('sstank',110,232),t2=ob('sstank',370,232,ters=1,c='#5a6a4a'),l=ob('cizgi',240,120,x2=240,y2=246,dash=1,c='#ffffff',w=5)),
   o=[['Karış karış: biri beş metre, sonra öteki','Önce bir Sovyet tankı beş metre geri gitti. Sonra bir Amerikan tankı. Sonra yine bir Sovyet tankı. Sokak yavaş yavaş **boşaldı**.','son','Kimse önce çekilmedi'],['Bekle, onlar çekilene kadar kıpırdama','On altı saat zaten beklenmişti; bir nöbetçinin parmağı kayabilirdi. Birlikte ve küçük adımlarla çekilmek iki tarafın da **yüzünü** kurtardı.','son','Gerçekte adım adım çekildiler']]),
  ex='Kennedy duvar için şöyle demişti: “Hoş bir çözüm değil, ama duvar **savaştan** iyidir.”'))

# ───────── Türkiye
turkiye=D('turkiye','Sınırdaki ülke',11,
 B('zaman','Türkiye’nin Soğuk Savaşı',
  M('Moskova, Türkiye’nin büyükelçisine iki istek bildirdi: Boğazlar’da **üs** ve doğu sınırında, Kars ve Ardahan’da değişiklik. Türkiye reddetti ve kendine dayanak aramaya başladı.',40.5,35,2300,t='1945',boya='TUR:#e8c65a',il=SSCB,ilk='#b23a30',yaz='Boğazlar@28.4,41.9|Kars, Ardahan@42.6,41.6'),
  F('Washington’daki Türk büyükelçisi Münir Ertegün ölmüştü. ABD onun naaşını İstanbul’a dev savaş gemisi **Missouri** ile yolladı. Bir cenaze için bu kadar büyük gemi gerekmezdi; mesaj Moskova’yaydı.','missouri','1946'),
  ZZ('1947','Başkan **Truman**, Yunanistan ve Türkiye’ye 400 milyon dolar yardım istedi; Türkiye’nin payı 100 milyondu. “Truman Doktrini” budur: baskı altındaki ülkelere para ve silah.',a=ob('cubuk',150,215,h=150,w=100,c='#8a9ab0',t='Yunanistan',d='300 milyon $'),b=ob('cubuk',330,215,h=50,w=100,c=MV,t='Türkiye',d='100 milyon $')),
  F('Türkiye, Kore’ye 5 bin kişilik bir **tugay** yolladı. Nedenlerinden biri NATO’ya girebilmekti: daha önceki başvuruları geri çevrilmişti.','kunuri','1950'),
  M('Şubat 1952’de Türkiye ve Yunanistan **NATO’ya** alındı. Sovyetler’le kara sınırı olan yalnız iki NATO ülkesi vardı: kuzey ucunda Norveç, güneyde Türkiye. Harita 1955’i gösteriyor.',50,25,6200,t='1952',**BLOK),
  ZZ('1964','Türkiye Kıbrıs’a çıkarma hazırlığındayken ABD Başkanı **Johnson’dan** bir mektup geldi: Sovyetler karışırsa NATO Türkiye’yi korumayabilir, verdiğimiz silahlar da orada kullanılamaz. Ankara’da büyük kırgınlık oldu.',**ODA,b=ob('belge',240,140,w=150,h=170,t='Sayın\nBaşbakan',z1=18)),
  M('Kırgınlık, komşuyla ilişkiyi yumuşattı. 1967’deki anlaşmayla Sovyetler Türkiye’de fabrikalar kurdu: **İskenderun** demir-çelik, **Seydişehir** alüminyum, **Aliağa** rafinerisi. Karşılığının bir bölümü fındık, tütün ve narenciyeyle ödendi.',38.8,34.5,1500,t='1967',boya='TUR:#e8c65a',yaz='İskenderun@36.1,36.3|Seydişehir@31.9,37.3|Aliağa@27.6,38.7'),
  ZZ('1975','1974’teki Kıbrıs harekâtından sonra ABD Kongresi Türkiye’ye silah satışını **durdurdu**. Türkiye de ülkedeki Amerikan dinleme üslerinin çalışmasını durdurdu. Ambargo 1978’de kalktı, üsler yeniden açıldı.',a=kt(130,120,'silah satışı\ndurdu',190,90,'#dfe6f2'),b=kt(350,120,'üsler\nkapandı',190,90,'#fff1cc'),o=ok(226,120,254,120,iki=1,c=K,w=4))),
 dict(t='isgez',h='Türkiye’deki kulaklar ve füzeler',b='Türkiye, Sovyetler’i dinlemek için dünyanın en iyi yerlerinden biriydi. Beş yere dokun: **ne yapılıyordu?**',en=39.3,boy=34.5,km=1700,yer='incirlik izmir sinop pirinclik karamursel'.split(),
  av=[dict(b='Sovyetler gizlice yeni bir füze deniyor. Füzenin **uçuşunu radarda** izleyen ekip nerede?',yer='pirinclik',ex='Radarın baktığı Kapustin Yar deneme alanı, Hazar’ın kuzeybatısındaydı.',ip='Güneydoğuda, Diyarbakır yakınında.'),
      dict(b='1962’de Moskova’nın “bunları kaldırın” dediği **füzeler** hangi şehrin çevresinde?',yer='izmir',ex='Küba dersinde bu füzelerin gizli pazarlığını göreceksin.',ip='Ege kıyısında.'),
      dict(b='Karadeniz’e uzanan bir burundan Sovyet donanmasının telsizlerini **dinliyorsun**. Neresi?',yer='sinop',ex='Tepedeki üs 1990’ların başında kapandı.',ip='Kuzey kıyısının tam ortasında.')]),
 A('Uçak gemisi mi, değil mi?',
  T('Karadeniz’den çıkan her Sovyet gemisi **İstanbul’un içinden** geçer. Kuralı 1936’daki **Montrö Sözleşmesi** koyar: Karadeniz ülkeleri büyük savaş gemilerini haber vererek geçirebilir, uçak gemilerini geçiremez.',zf=ob('fon',240,145,z=-9,c='#cfe4f0'),zz=ob('zemin',240,200,z=-8,c='#5f9ec4'),a=ob('gemi',240,216,yelken=0,s=1.6)),
  F('1976’da Sovyetler bu gemiyi Boğaz’dan geçirdi: **Kiev**. Güvertesinde uçak ve helikopter var. Moskova ona “uçak gemisi” değil, “uçak da taşıyan denizaltı savar **kruvazör**” diyordu.','kiev'),
  T('Batı’da itiraz edenler oldu. Türkiye bu adı kabul etti ve gemi geçti. Sert davranmak Moskova’yı Montrö’yü tartışmaya açmaya itebilirdi; sözleşme ise Boğazlar’ın denetimini **Türkiye’ye** veriyordu.',yeni=1,a=ob('belge',240,140,w=170,h=170,t='Montrö\n1936',z1=22,muhur=1))),
 dict(t='tani',h='Ankara’dan bakınca',tur=[
  dict(b='1945’te Türkiye savaşa girmemiş, ama yanında güçlü bir müttefiki yok. Sovyetler üs istiyor. NATO’ya girmek ona **ne kazandırdı**?',a=dict(a=kt(240,130,'NATO: birine saldırı\nhepsine sayılır',300,100,'#dfe6f2')),o=['Saldırıda tek başına kalmama güvencesi','Boğazlar’ı yönetme hakkı','Sovyetler’le ticaret anlaşması'],ex='Boğazlar’ın yönetimi zaten Montrö ile Türkiye’deydi. Eksik olan, bir saldırıda **yanında kimin duracağıydı**.',no=['','Onu 1936’da Montrö sağlamıştı.','Ticaret 1960’larda, başka yoldan geldi.']),
  dict(b='Peki bu üyeliğin **bedeli** neydi?',a=dict(a=ob('ssfuze',240,226,s=1.7)),o=['Toprağı da hedef listesine girdi','Ordusunu dağıtmak zorunda kaldı','Sovyetler’le bütün bağını kesti'],ex='Üs ve füze olan yer, savaş çıkarsa **ilk vurulacak** yerlerdendir. 1962’de bunun ne demek olduğunu göreceksin.',no=['','Tersine, ordu büyüdü.','1967’de birlikte fabrika kurdular.'])]),tag='Öğren')

# ───────── Casusun çantası
def takip(seed,duraklar,ayak,degisir,yer):
  """five people at each stop; only the follower's shoes are at every stop"""
  r=random.Random(seed);out=[];ilk=None;n=len(duraklar)
  for d,ad in enumerate(duraklar):
    L=[];kul=set()
    ben=(r.randrange(6),ayak,[1,2,0,3][d%4],[1,0,2,0][d%4],1)
    if d==0: ilk=ben
    if not degisir: ben=ilk
    while len(L)<4:
      q=(r.randrange(7),r.choice([x for x in range(5) if x!=ayak and x!=d%5]),r.choice([0,0,1,2,3]),r.choice([0,0,1,2]),r.randrange(4))
      if q[0]!=ben[0] and q[0] not in kul: kul.add(q[0]);L.append(q)
    p=yer if d==n-1 else r.randrange(5);L.insert(p,ben);out.append([ad,[' '.join(map(str,x)) for x in L]])
  return out
def ins(x,kod,s=1.25): return ob('sokisi',x,250,s=s,kod=kod)
ajan=D('ajan','Casusun çantası',12,
 B('kartlar','Altı eski numara',
  ZZ('Ölü posta kutusu','Casus ile ona bilgi veren kişi **hiç görüşmez**. Biri paketi duvardaki bir oyuğa ya da park bankının altına bırakır; öteki saatler sonra alır. Paketin hazır olduğunu elektrik direğine çekilen bir tebeşir çizgisi haber verir.',i='görüşmeden teslim',**ODA,b=ob('duvar',240,238,w=300,h=120),p=ob('kutu',240,190,w=44,h=26,t='',c='#2b2b31'),o=ok(400,70,266,182,'paket',c=K,ty=-30,tx=40)),
  F('1953’te Brooklyn’de gazete dağıtan bir çocuğun düşürdüğü bozuk para **ikiye ayrıldı**; içinden rakam dolu minik bir film çıktı. FBI dört yıl çözemedi. Şifreyi sonunda taraf değiştiren bir Sovyet ajanı açıkladı.','nikel','İçi boş para','1953'),
  F('1945’te Sovyet öğrenciler Amerikan elçisine tahtadan bir arma hediye etti. Elçi onu çalışma odasına astı. İçinde **pili olmayan** bir mikrofon vardı; dışarıdan radyo dalgası yollanınca çalışıyordu. Yedi yıl sonra bulundu. Fotoğraf bir müzedeki kopyası.','thing','Dinleyen arma','1945–1952'),
  ZZ('Telefon tüneli','Amerikalılar ve İngilizler Batı Berlin’den Doğu’nun altına **450 metre** tünel kazıp Sovyet ordusunun telefon hatlarına bağlandı. On bir ay dinlediler. Sovyetler tüneli baştan beri biliyordu: planı yapan masada kendi casusları **George Blake** oturuyordu.',i='1955–1956',**altin(110),t=ob('kutu',240,190,w=400,h=46,t='tünel',c='#3a3230',tc='#ffffff'),o=ok(60,140,420,140,'Doğu Berlin',c='#ffd257',tc='#ffffff',ty=-12)),
  ZZ('Rakam okuyan radyo','Kısa dalga radyoda bir kadın sesi dakikalarca **rakam okur**: “7, 21, 3, 18…” Herkes duyar, yalnız elinde defteri olan anlar. Alıcının evinde sıradan bir radyodan başka kanıt yoktur.',i='herkese açık, kimseye anlaşılmaz',**GECE,r=kt(240,140,'7  21  3  18\n12  5  9  30',260,120,'#fffdf6',z1=28)),
  ZZ('Poşet','Moskova’daki ajan **Gordiyevski** açığa çıkınca kaçış işareti verdi: belli saatte, belli köşede, elinde bir İngiliz marketinin **poşeti**. Çikolata yiyen bir adam yanından geçti: “Gördük.” Günler sonra bir araba bagajında sınırı geçti.',i='1985',**ODA,k=kisi(150,238,c='#4a4f59'),p=ob('cuval',240,240,c='#5fa06a'),k2=kisi(350,238,c='#6a5a4a',t='çikolata yiyen'))),
 A('Arkanda biri var mı?',
  T('Bir ajan buluşmaya **doğruca** gitmez. Saatlerce dolaşır: tramvay, kitapçı, park, köprü. Aynı insanı iki yerde görmek rastlantı olabilir. **Her durakta** görmek olamaz.',a=ins(80,'0 1 1 1 1',1.0),b=ins(190,'3 0 0 2 0',1.0),c=ins(300,'0 1 1 1 1',1.0),d=ins(410,'0 1 1 1 1',1.0),t1=yazi(80,60,'tramvay',16,G1),t2=yazi(190,60,'kitapçı',16,G1),t3=yazi(300,60,'park',16,G1),t4=yazi(410,60,'köprü',16,G1)),
  T('Peşindeki bunu bilir. Yolda ceketini ters giyer, şapkasını çantasına koyar, çantasını arkadaşına verir. On saniyede **başka biri** olur.',yeni=1,a=ins(130,'0 4 1 1 1'),o=ok(195,150,285,150,'10 saniye',c=K,ty=-14),b=ins(350,'3 4 3 0 1')),
  T('Ama **ayakkabısını** kolay kolay değiştiremez. Yanında ikinci bir çift taşımak zordur, sokakta ayakkabı giymek de dikkat çeker. Yeni ajanlara bu yüzden şu öğretilirdi: yüze değil, **ayağa bak**.',yeni=1,a=ins(130,'0 4 1 1 1'),b=ins(350,'3 4 3 0 1'),h=ob('halka',130,242,w=34,c=K),h2=ob('halka',350,242,w=34,c=K))),
 dict(t='sstakip',h='Takip ediliyor musun?',tur=[
  dict(b='Dört durak dolaşacaksın. Her durakta beş kişi var. Bu takipçi **acemi**: kılık değiştirmiyor.',yer=takip(11,['Tramvay','Kitapçı','Park','Köprü'],1,False,3),a=3,ip='Duraklara dönüp aynı ceket, şapka ve çantayı ara.',ex='Dört durakta da aynı kişi. Acemi olduğu için kolay oldu.'),
  dict(b='Bu kez **usta** biri. Her durakta ceketi, şapkası, çantası değişiyor. Neyin değişmediğini biliyorsun.',yer=takip(29,['Metro','Pazar yeri','Müze','İskele'],4,True,1),a=1,ip='Ceketlere bakma. Hangi **ayakkabı** dört durakta da var?',ex='Sarı ayakkabı dört durakta da oradaydı. Gerçek bir ajan bu noktada buluşmaya **gitmez**, alışverişini yapıp evine döner. İptal edilen buluşma, yakalanan arkadaştan iyidir.')]),
 B('oku','İçerideki adam',
  F('İngiliz gizli servisinin parlak ismi. 1944’te servisin **Sovyetler’e karşı** bölümünün başına getirildi. Yalnız bir sorun vardı: üniversiteden beri Sovyetler için çalışıyordu. Meslektaşları, planladıkları gizli işlerin neden hep başarısız olduğunu yıllarca anlamadı. 1963’te Beyrut’tan kayboldu, Moskova’da ortaya çıktı.','philby','Kim Philby'),
  ZZ('Oleg Penkovski','Sovyet askerî istihbaratında albaydı. Ülkesinin savaşa sürüklendiğini düşünüyordu ve Batı’ya binlerce sayfa belge fotoğrafladı. Ekim 1962’de Küba’daki rampaların resmine bakan uzmanlar, onun yolladığı füze kılavuzlarından füzelerin **ne kadar zamanda** hazır olacağını hesapladı. Kriz sürerken tutuklandı, 1963’te kurşuna dizildi.',b=ob('belge',160,140,w=130,h=160,t='füze\nkılavuzu',z1=18),f=ob('ssfuze',350,226,s=1.7)),
  ZZ('Aldrich Ames','CIA’de Sovyet casuslarından sorumluydu. 1985’te borca battı, Sovyet elçiliğine gidip bildiklerini sattı. İki milyon doların üstünde para aldı; onun verdiği adlar yüzünden en az **on kişi** idam edildi. Maaşı belliyken peşin parayla ev ve Jaguar almıştı. Yakalanması yine de **dokuz yıl** sürdü.',**ODA,p=ob('cuval',150,238,c='#8a9a5a',s=1.8,t='$'),k=kisi(320,238,c='#2f6a5a'))),
 dict(t='fmsort',q='Neden yaptı?',b='Bir insanın neden casus olduğu üç sepete ayrılır. Her öyküyü sepetine koy.',bins=[dict(k='p',n='Para'),dict(k='i',n='İnanç'),dict(k='b',n='Baskı')],items=[
  dict(i='🚗',t='Maaşının yetmeyeceği bir arabayı peşin aldı.',a='p',ex='Ames’in arabası gibi. **Açıklanamayan zenginlik** en eski ipucudur.',no='Bu parayı nereden buldu?'),
  dict(i='📷',t='Gizli ilişkisinin fotoğraflarını gösterip “ya bize çalışırsın ya eşin görür” dediler.',a='b',ex='Baskıyla çalışan ajan en **güvenilmezidir**: ilk fırsatta kaçar ya da konuşur.',no='Kendi isteğiyle mi başladı?'),
  dict(i='🎓',t='Üniversitede bir düşünceye bağlandı, otuz yıl neredeyse hiç para almadı.',a='i',ex='Philby ve arkadaşları böyleydi. Yakalanması en zor olan budur: hesabında **iz yoktur**.',no='Karşılığında ne aldı?'),
  dict(i='👵',t='Annesi öteki tarafta yaşıyordu. “Ona iyi bakılmasını istersin” dediler.',a='b',ex='Bölünmüş Almanya’da ailesi karşıda kalanlar bu yüzden **kolay hedefti**.',no='Söylenen cümle nazik mi, tehdit mi?'),
  dict(i='📚',t='Ülkesinin dünyayı yakacağına inandı, savaşı önlemek için belge yolladı.',a='i',ex='Penkovski’nin kendisi için söylediği neden buydu.',no='Neyi önlemeye çalışıyordu?')]),tag='Yap')

# ───────── Ay
def ap(t,b,f): return dict(b=b,t=t,a=dict(p=dict(k='ssapollo',x=240,y=145,faz=f)))
aya=D('aya','Ay’a inen teneke',12,
 B('adim','Sekiz günde gidip dönmek',
  dict(b='Ay’a koca bir roketle inip aynı roketle kalkmak için taşınamayacak kadar çok yakıt gerekiyordu. Mühendis John Houbolt başka bir yolu savundu: Ay’a **yalnız küçük bir parça** insin. Temmuz 1969’da Apollo 11 böyle gitti.',a=dict(p=dict(k='ssapollo',x=240,y=145,faz=0))),
  ap('Kalkış','110 metrelik Saturn V’in neredeyse tamamı **yakıt**. İnsanlar tepedeki konide.',0),
  ap('Dünya yörüngesi','Bir buçuk tur atıp her şeyin çalıştığını gördüler. Sonra motor yeniden yandı ve yörüngeden **çıktılar**.',1),
  ap('Yolculuk','Üç gün süren sessiz yol. Burunda **iniş aracı**, arkasında üç kişinin oturduğu **komuta aracı**.',2),
  ap('Ay yörüngesi','Araçlar ayrıldı. Michael **Collins** komuta aracında kaldı. Ay’ın arkasına her geçişinde Dünya’yla bağlantısı kesiliyordu.',3),
  ap('İniş','Armstrong ve Aldrin inişe geçti. Birazdan bu kısmı **sen** yapacaksın.',4),
  ap('Geri buluşma','Aracın yalnız **üst yarısı** havalandı ve Collins’le buluştu. Bunu Ay’ın çevresinde yapmak planın en riskli kısmı sayılıyordu.',5),
  ap('Dönüş','İniş aracını da bıraktılar. Geriye komuta aracı kaldı.',6),
  ap('Suya iniş','110 metrelik roketten Dünya’ya dönen parça **üç buçuk metre** boyunda bir koniydi. Büyük Okyanus’a indi.',7),giris=1),
 A('Son beş dakika',
  F('İniş aracı. Duvarları yer yer birkaç kat mutfak folyosu kadar inceydi; Ay’da hava olmadığı için sivri olması da **gerekmiyordu**. Fotoğraf Apollo 16’dan.','lm'),
  T('Kartal inerken bilgisayar alarm verdi: **1202**. Yüklenmişti, ama önemli işleri bırakmıyordu. Yerdeki genç mühendis Jack Garman, bu kodu birkaç hafta önce hazırladığı listeden tanıdı: “Devam.”',yeni=1,**GECE,k=kt(240,130,'1202',220,90,'#1d1d22',tc='#ffd257',z1=44)),
  T('Armstrong pencereden bilgisayarın onları **kayalık bir kratere** götürdüğünü gördü. Kumandayı eline aldı, ileri kaydı ve düz bir yer aradı. İndiğinde yakıt için konan süre sınırına **yarım dakikadan az** kalmıştı.',yeni=1,zf=ob('fon',240,145,z=-9,c='#0d1018'),zz=ob('zemin',240,236,z=-8,c='#8f8f8c'),a=ob('daire',110,240,w=36,c='#6f6f6c'),b=ob('daire',165,236,w=22,c='#7a7a77'),o=ok(90,90,360,200,'düz yer',c='#ffd257',w=5,ty=-22,tc='#ffd257'))),
 dict(t='ssinis',h='Kartal’ı indir',b='150 metredesin ve düşüyorsun. Ay seni Dünya’dan **altı kat zayıf** çeker ama hava yok, seni yalnız motor yavaşlatır. Yakıtın 30 saniyelik. Saniyede **3 metreden** yavaş in.',vmax=3,yakit=30,ex='Motoru hep yakarsan yakıt biter, hiç yakmazsan çarparsın. Önce biraz düşüp sonra **fren** yapmak en az yakıtı ister. Armstrong bunu Dünya’da uçan bir iskelete binip çalışmıştı; bir keresinde düşmeden hemen önce fırlayıp kurtulmuştu.'),
 B('kartlar','Öteki takım',
  ZZ('Adı gizli adam','Sputnik’i ve Gagarin’i uçuran kişinin adı **devlet sırrıydı**; gazeteler “Baş Tasarımcı” yazardı. Sergey **Korolyov** Ocak 1966’da ameliyat masasında öldü; dünya adını cenazesinde öğrendi.',i='Sergey Korolyov',**ODA,k=kisi(240,238,c='#5a5f66',ceket=1),s=yazi(240,50,'Baş Tasarımcı',24,G1)),
  F('Sovyetlerin Ay roketi. İlk katında **30 motor** birden yanıyordu; hepsini uyumlu çalıştırmak çok zordu. 1969–1972 arasında dört kez denendi, dördü de başarısız oldu. Program sessizce kapatıldı; Moskova yıllarca “biz yarışmadık” dedi.','n1','N1 roketi','dört deneme, dördü de başarısız'),
  F('Yeni aracında sorun üstüne sorun çıktı. Dönüşte **paraşütü** açılmadı. Nisan 1967’de uzay uçuşunda ölen ilk insan oldu. Üç ay önce de Apollo 1’in üç astronotu yerde, deneme sırasında çıkan yangında ölmüştü.','komarov','Vladimir Komarov','1967'),
  F('İnsan gönderemeyen Sovyetler Ay’a **robot** gönderdi. Lunohod 1, 1970’te Dünya’dan uzaktan kumandayla yaklaşık on ay çalıştı: başka bir gök cisminde gezen ilk araç. Fotoğraf bir modeli.','lunohod','Lunohod','1970')),
 A('Yörüngede el sıkışmak',
  F('Temmuz 1975. Apollo ile Soyuz uzayda **birbirine kenetlendi**. Fotoğraf uçuştan önce çekildi; önlerindeki maket, iki aracın birleşmiş hâli.','elsikis'),
  T('Kenetlenmede bir sorun vardı: her zaman bir parça “girer”, öteki “kabul eder”. Hangisi hangi ülke olacaktı? Mühendisler **iki yanı da aynı** olan bir halka tasarladı.',yeni=1,a=ob('halka',170,140,w=60,c=MV),b=ob('halka',310,140,w=60,c=K),t=yazi(240,240,'iki eş halka',20,G1)),
  T('Dili de öyle çözdüler: herkes **karşısındakinin** dilinde konuştu. Sovyet komutan Leonov, Amerikalı Stafford’ın Rusçasına güldü: “Üç dil konuşuyoruz: Rusça, İngilizce ve Oklahomaca.”',yeni=1,**GECE,a=abd(130,t='Stafford',tc='#ffffff'),b=sov(350,t='Leonov',tc='#ffffff'),o=ok(190,150,290,150,iki=1,c='#ffd257',w=5))),tag='Yap')

# ───────── Bomba
bomba=D('bomba','Düğmenin arkası',11,
 A('Bin kat güç, on kat daire',
  T('Bombanın gücü, aynı patlamayı yapacak **TNT’nin ağırlığıyla** söylenir. TNT, bilinen bir patlayıcı. 1 **kiloton** bin ton, 1 **megaton** bir milyon ton TNT demek. Hiroşima’ya atılan bomba 15 kilotondu.',a=kt(125,130,'1 kiloton\n1.000 ton',180,90,'#fff1cc'),b=kt(350,130,'1 megaton\n1.000.000 ton',200,90,'#f6d0c4')),
  T('Güç bin katına çıkınca yıkım dairesi bin kat büyümez. Patlama **her yöne**, havaya da yayılır. Yarıçapı 10 katına çıkarmak için 10×10×10, yani **bin kat** enerji gerekir.',yeni=1,a=ob('kutu',90,180,w=26,h=26,t='',c='#ffd257'),b=ob('kutu',300,140,w=230,h=220,t='kenarı 10 kat\niçi 1.000 kat',c='#f6d0c4',z1=20),t1=yazi(90,225,'küp',16,G1))),
 dict(t='sscap',h='Daireyi büyüt',tur=[
  dict(b='Hiroşima bombası 15 kiloton; binaların çoğunu yıktığı daire **1,7 km** yarıçaplı. Bu yarıçapı **iki katına**, 3,4 kilometreye çıkar.',r=[3.2,3.62],hd=3.4,ex='İki kat uzağa erişmek için **sekiz kat** güç gerekti: 2×2×2.'),
  dict(b='Kesik çizgi büyük bir şehrin kenarı: merkezden **11 kilometre**. Bütün şehri kaplayacak kadar büyüt.',r=[10.7,12.2],hd=11,ex='Yaklaşık 4–5 megaton: Hiroşima’nın üç yüz katı. 1950’lerin sonunda iki tarafın elinde de böyle bombalar **vardı**.'),
  dict(b='1 Mart 1954, Bikini Adası: ABD’nin **Bravo** denemesi. 5–6 megaton bekleniyordu, **15** çıktı. Bravo’yu ayarla: yarıçap yaklaşık 17 kilometre.',r=[16.3,18],hd=17.2,ex='Bilim insanları bir yan tepkimeyi hesaba katmamıştı. Asıl zarar da daireden değil, rüzgârın taşıdığı **külden** geldi.')]),
 B('zaman','Deneme yılları',
  ZZ('1949','Sovyetler ilk atom bombasını patlattı. ABD bunu daha geç bekliyordu. Casusların payı vardı, yetişmiş **fizikçilerinin** de.',**GECE,m=ob('ssmantar',240,240)),
  ZZ('1954','Bravo’nun külü 130 kilometre ötedeki bir Japon balıkçı teknesine **kar gibi** yağdı. 23 balıkçı hastalandı, biri öldü. Komşu adaların halkı evlerinden çıkarıldı; Bikini’nin halkı bir daha kalıcı olarak dönemedi.',zf=ob('fon',240,145,z=-9,c='#b9b2a4'),zz=ob('zemin',240,200,z=-8,c='#5f9ec4'),g=ob('gemi',240,226,yelken=0,s=1.1),**{f'k{i}':ob('daire',40+i*42,30+(i*37)%130,w=4,c='#ffffff') for i in range(10)}),
  F('Sovyetlerin **Çar bombası**: 50 megaton, insanlığın patlattığı en büyük bomba. Asıl tasarım 100’dü, yarıya indirildi. Yüzlerce kilometre uzakta camlar kırıldı. Askerî bir işe yaramayacak kadar büyüktü; amacı **görülmekti**. Fotoğraf müzedeki bir gövde.','car','1961'),
  ZZ('1963','Amerikalı hekimler yüz binlerce **süt dişi** topladı. Denemelerden yağan radyoaktif madde çayıra, sütle de çocukların dişine geçmişti. Aynı yıl ABD, Sovyetler ve İngiltere **havada denemeyi** yasakladı; denemeler yerin altına indi.',**ODA,a=ob('ssdis',120,160),b=ob('ssdis',240,140),c=ob('ssdis',360,165))),
 B('kartlar','Üç ayaklı tehdit',
  F('Toprağa gömülü beton kuyuda bekler, dakikalar içinde kalkar. Zayıf yanı: yeri **bellidir**. İlk saldırıda vurulabilir. O yüzden “ya hemen kullan ya kaybet” baskısı yaratır.','silo','Silodaki füze','hızlı ama yeri belli'),
  ZZ('Denizaltı','Aylarca derinde saklanır; **nerede olduğunu** kendi ülkesinde bile pek az kişi bilir. Ülke tümüyle vurulsa bile denizaltısı karşılık verir. Buna **ikinci vuruş** denir.',i='bulunamaz',**derin(70),d=ob('ssdeniz',240,180,an='salla',s=1.4)),
  ZZ('Uçak','Yavaştır ama havalandıktan sonra **geri çağrılabilir**. Füze çağrılamaz. 1960’larda ABD’nin bir bölüm uçağı gece gündüz havada, bomba yüklü bekliyordu.',i='geri dönebilir',zf=ob('fon',240,145,z=-9,c='#cfe0ec'),u=ob('ucak',240,140,s=2.4,c='#5b6270'))),
 dict(t='tani',h='Tersine mantık',tur=[
  dict(b='İki tarafın da bulunamayan **denizaltıları** var. Bu, saldırı isteğini neden azaltır?',a=dict(zf=ob('fon',240,145,z=-9,c='#1f4a6b'),d=ob('ssdeniz',240,150,s=1.5)),o=['İlk vuran da karşılık yiyeceğini bilir','Denizaltılar gelen füzeleri düşürür','Denizaltılar şehirleri korur'],ex='Kimse “önce vurursam kurtulurum” diyemez. Korkunç ama **sakinleştirici** bir denge.',no=['','Denizaltı füze atar, füze durduramaz.','Korumaz; yalnız karşılık verir.']),
  dict(b='Bir taraf, gelen füzelerin çoğunu durduran bir **kalkan** yapmaya başladı. Öteki taraf neden paniğe kapılır?',a=dict(a=kt(125,130,'kalkanı olan',190,80,'#dfe6f2'),b=kt(355,130,'kalkanı olmayan',190,80,'#f6e0d6')),o=['Kalkanı olan artık ilk vuran olabilir','Kalkan yapmak çok pahalıdır','Kalkan radyo yayınlarını bozar'],ex='Savunma, dengeyi **bozabilir**: karşılıktan korkmayan taraf saldırabilir. Bu yüzden 1972’de iki ülke kalkanlarını sınırlamak için anlaştı.',no=['','Pahalı olması karşı tarafı korkutmaz.','Böyle bir etkisi yok.'])]),
 B('zaman','Sayıları indirmek',
  ZZ('1968','Beş ülkede bomba vardı. Anlaşma: silahı olmayan **yapmayacak**, olan azaltmaya çalışacak. Bugün 190 kadar ülke taraf. Hindistan, Pakistan ve İsrail imzalamadı; Kuzey Kore çekildiğini açıkladı.',a=kt(240,130,'Yayılmayı\nönleme anlaşması',290,110,'#d9f0dd',z1=22)),
  ZZ('1987','Reagan ve Gorbaçov **orta menzilli** füzelerin tümünü kaldırdı. İlk kez bir tür silah yok edildi ve denetçiler başında durdu. Bu anlaşma 2019’da sona erdi.',a=ob('ssfuze',150,226,s=1.5),x=ob('carpi',150,150,w=30),b=ob('ssfuze',330,226,s=1.5,uc='#2f5a8a'),x2=ob('carpi',330,150,w=30)),
  ZZ('Bugün','Dünyadaki başlık sayısı 1986’da 60 bini aşmıştı. Bugün **12 bin** kadar. Büyük bölümü ABD ile Rusya’da.',a=ob('cubuk',150,220,h=165,w=100,c='#b5302a',d='60 bini aşkın',t='1986'),b=ob('cubuk',330,220,h=34,w=100,c='#d98a5a',d='≈ 12 bin',t='2026')),
  ZZ('Şubat 2026','ABD ile Rusya’nın başlık sayısını sınırlayan **son anlaşma** Şubat 2026’da sona erdi. Aralık 2026 itibarıyla yerine yenisi imzalanmış değil.',a=ob('belge',240,140,w=170,h=170,t='Yeni START\n2011–2026',z1=20))),tag='Yap')
