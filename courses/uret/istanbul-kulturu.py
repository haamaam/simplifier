import json,os
from kur import *
from istanbul_yerler import Y,SEMT,harita as hverisi
ID='istanbul-kulturu'
P=lambda lat,lon:(round((lon-28.5)*16792),round((41.35-lat)*22264))
KAY=json.load(open(f'{KOK}/gorsel/kaynak.json',encoding='utf-8'))
yaka={'a':'Avrupa yakası','k':'Anadolu yakası'}
SOL={'karakoy','eminonu','kabatas','besiktas','fener','rumelihisari','bebek'}
yerler={}
for k,(ad,ilce,y,la,lo,ne,d,u) in Y.items():
  a,b=P(la,lo);r=dict(a=ad,i=f'{ilce} ilçesi, {yaka[y]}',k='anadolu' if y=='k' else 'avrupa',x=a,y=b,n=ne,d=d)
  if u:r['u']=u
  g='ist-'+k.replace('i_','').lower()
  if g in KAY:r['g']=g
  yerler[k]=r
KISA=dict(taksim='Taksim',besiktas='Beşiktaş',sultanahmet='Sultanahmet',beyazit='Beyazıt',kurukahveci='Mehmet Efendi',havalimani='İst. Havalimanı',sabiha='Sabiha Gökçen',goztepepark='60. Yıl Parkı',saracoglu='Saracoğlu',arnavutkoy='Arnavutköy',capacity='Capacity',ulker='Ülker Salonu',rams='Galatasaray Std.',tupras='Beşiktaş Std.',galatakulesi='Galata Kulesi',yerebatan='Yerebatan',camlica='Çamlıca',akm='AKM',modern='İst. Modern',maviCami='Sultanahmet Camii')
for k,v in KISA.items(): yerler[k]['k2']=v
for k in list(yerler):
  if k.startswith('i_'): yerler[k]['k2']=yerler[k]['a'].replace(' ilçesi','')
def M(b,en,boy,km,t=None,i=None,g=None,**o):
  a=dict(k='istharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',yol='',hat='',cad='',alan='',yaz='',sur=0);a.update(o)
  r=dict(b=b,a=dict(m=a))
  if t:r['t']=t
  if i:r['i']=i
  if g:r['g']='ist-'+g
  return r
def F(b,g,t=None,i=None):
  r=dict(b=b,g=g)
  if t:r['t']=t
  if i:r['i']=i
  return r
def B(bicim,h,*b,**k): return dict(t='anlat',h=h,bicim=bicim,beats=list(b),**k)
def gez(h,b,en,boy,km,yer,av=None,**k):
  r=dict(t='isgez',h=h,b=b,en=en,boy=boy,km=km,yer=yer.split(),**k)
  if av:r['av']=[dict(b=q[0],yer=q[1],ex=q[2],**(dict(ip=q[3]) if len(q)>3 else {})) for q in av]
  return r
def koy(h,en,boy,km,tol,*t,**k): return dict(t='iskoy',h=h,en=en,boy=boy,km=km,tol=tol,tur=[dict(yer=q) if isinstance(q,str) else q for q in t],**k)
def soh(h,kisi,ne,*d): return dict(t='sohbet',h=h,kisi=kisi,ne=ne,d=[dict(m=q[0] if isinstance(q[0],list) else [q[0]],o=[list(o) for o in q[1:]]) for q in d])

# ═════════ 1. Haritayı kur
harita=D('harita','İki yaka, üç su',9,
 A('Bütün harita beş çizgi',
  M('İstanbul bir **boğazın** iki yanına kurulmuş. Boğaz, iki denizi bağlayan dar su yolu demek. Batısı **Avrupa**, doğusu **Anadolu** yakası.',41.09,29.0,62,yaz='AVRUPA@28.83,41.12|ANADOLU@29.2,41.09'),
  M('Kuzeyde **Karadeniz**, güneyde **Marmara Denizi**. Aradaki 30 kilometrelik suyun adı **İstanbul Boğazı**. Şehirde “Boğaz’a indik” denince burası anlaşılır.',41.14,29.0,72),
  M('Avrupa yakasına bir su daha girer: **Haliç**, 7 kilometrelik dar bir körfez. Yani Avrupa yakası da kendi içinde **ikiye** ayrılır.',41.033,28.975,13),
  M('Haliç’in güneyi **eski şehir**: üç yanı su, dördüncü yanı sur. Roma’nın, Bizans’ın ve Osmanlı’nın başkenti buydu. Adı Tarihi Yarımada.',41.018,28.958,11,alan='yarimada',sur=1),
  M('Haliç’in kuzeyi **Beyoğlu** tarafı: Karaköy, Galata, Taksim. Haliç’in üstünde **dört köprü** var. En ünlüsü denize en yakın olan **Galata Köprüsü**: güney ucu Eminönü, kuzey ucu Karaköy.',41.022,28.975,5.2,goster='eminonu karakoy galatakulesi taksim'),
  M('Karşıda Anadolu yakası: **Üsküdar** Boğaz’ın ağzında, **Kadıköy** onun güneyinde, Marmara’ya bakar. Bir İstanbullu “**karşı**” derse, o an bulunmadığı yakayı söyler.',41.01,29.0,14,goster='uskudar kadikoy besiktas eminonu')),
 gez('En çok duyacağın on yer','Haritayı parmağınla **kaydır**, iki parmakla yakınlaştır. Her noktaya dokun: nerede, nereye bağlı, nasıl gidilir?',41.02,29.02,30,
  'taksim eminonu karakoy besiktas kadikoy uskudar levent bakirkoy atasehir buyukada',
  [('Kadıköy’den vapura bindin. Köprünün ucunda, **Mısır Çarşısı’nın** önünde indin. Neredesin?','eminonu','Galata Köprüsü’nün eski şehir tarafındaki ucu.','Haliç’in güney kıyısına bak.'),
   ('Aynı köprünün **öbür ucuna** yürüdün.','karakoy','Artık Fatih’te değil, **Beyoğlu** ilçesindesin. Köprü, iki ilçenin de sınırıdır.','Köprünün kuzey ucu.'),
   ('Arkadaşın “Anadolu yakasının plazalarındayım, denizden uzağım” diyor.','atasehir','Ofis kulelerinin Anadolu’daki adresi. Avrupa’daki karşılığı Levent.','Kadıköy’ün doğusu.'),
   ('Boğaz’ın Avrupa kıyısındasın. Vapur iskelesinin önündeki meydandan herkes **Ortaköy’e, Levent’e ya da karşıya** gidiyor.','besiktas','Dört yolun ağzı. Tam karşısında Üsküdar var.','Dolmabahçe ile Ortaköy arası.')]),
 B('kartlar','Karşıya beş geçit',
  M('Şehirde çoğu kişi **1. köprü** ya da Boğaz Köprüsü der. Beşiktaş’ın kuzeyindeki Ortaköy ile Beylerbeyi arasında. Bugünkü resmî adı 15 Temmuz Şehitler Köprüsü. E-5 yolu buradan geçer; metrobüs de.',41.046,29.03,9,'1. köprü','1973 · E-5',g='x-kopru1',goster='ortakoy beylerbeyi besiktas uskudar',yol='e5'),
  M('**2. köprü**, Rumeli Hisarı’nın hemen kuzeyinde: Fatih Sultan Mehmet Köprüsü, kısaca **FSM**. Üstünden TEM otoyolu geçer. Kamyonlar 1. köprüye giremez.',41.088,29.05,14,'2. köprü','1988 · TEM',g='x-kopru2',goster='rumelihisari anadoluhisari levent',yol='tem'),
  M('**3. köprü**, Yavuz Sultan Selim: Boğaz’ın Karadeniz ağzında. Şehrin içinden geçmeyen uzun yolun, Kuzey Marmara Otoyolu’nun köprüsü. Merkezden yarım saat kuzeyde.',41.15,29.04,34,'3. köprü','2016 · kuzey',goster='sariyer anadolukavagi levent',yol='o7'),
  M('**Marmaray**: denizin altından geçen **tren**. Sirkeci’den biner, 4 dakikada Üsküdar’da inersin. Trafik onu etkilemez.',41.012,28.995,14,'Marmaray','2013 · tren',g='x-marmaray',goster='sirkeci uskudar kadikoy yenikapi',hat='MR'),
  M('**Avrasya Tüneli**: denizin altından geçen **otomobil** yolu, paralı. Avrupa’da Yenikapı–Kumkapı sahil yolundan girer, Anadolu’da Haydarpaşa’nın arkasından çıkıp E-5’e bağlanır.',41.0,29.0,17,'Avrasya Tüneli','2016 · otomobil',g='x-tunel',goster='yenikapi akasya kadikoy',yol='sahil'),b='İki yaka arasında üç köprü ve iki tünel var. Bir de vapur. Her karta dokun.'),
 koy('Boş haritaya koy',41.03,29.02,26,2.0,
  dict(yer='uskudar',ex='Boğaz’ın Marmara’ya açıldığı yerde, Beşiktaş’ın karşısı.'),dict(yer='taksim',ex='Haliç’in kuzeyi, denizden biraz içeride.'),dict(yer='kadikoy',ex='Üsküdar’ın güneyi. Buradan bakınca Boğaz’ı değil Marmara’yı görürsün.'),dict(yer='levent',ex='1. ve 2. köprünün arasında, sırtın üstünde. Denizi yok.'),dict(yer='karakoy',tol=1.0,b='Bu sefer yakınlaştır: **Karaköy** nerede?',ex='Haliç’in ağzında, kuzey kıyısı. Güney kıyısındaki Eminönü.')),
 S('Avrupa yakasındasın, arkadaşın telefonda “ben karşıdayım” dedi. Nerede?',['Anadolu yakasında bir yerde','Haliç’in öbür kıyısında','Galata Köprüsü’nün ucunda'],'“Karşı” Haliç için değil, **Boğaz** için söylenir. Anadolu’dan konuşan biri için de karşı, Avrupa’dır.'))

ilce=D('ilce','Nereye bağlı?',8,
 B('oku','Bir adres nasıl okunur?',
  M('“Beşiktaş’ta oturuyorum” diyen biri meydanı değil, Bebek’i kastediyor olabilir. “Fatih’teyim” diyen Kapalıçarşı’dadır. Çünkü İstanbul’da bir yerin hem **semt** adı, hem **ilçe** adı vardır.',41.04,29.0,20,goster='i_fatih i_beyoglu i_besiktas i_sisli i_uskudar i_kadikoy'),
  dict(t='İl, ilçe, mahalle',b='İstanbul bir **il**. İçinde **39 ilçe** var; her birinin ayrı belediyesi. İlçeler **mahallelere** bölünür. Adreste bunlar yazar: sokak, mahalle, ilçe, il. Çöpün, ruhsatın, pazar yerin ilçe belediyesine bağlıdır.'),
  M('**Semt** ise resmî değildir. Haritada sınırı çizilmez, adreste yazmak zorunda değildir; ama herkes onu söyler. Karaköy, Taksim, Levent, Caddebostan birer semttir. “Karaköy ilçesi” diye bir yer yok.',41.027,28.98,6,'Semt: dildeki harita',goster='karakoy galatakulesi cihangir taksim'),
  M('Bazı adlar ikisinde birden kullanılır. **Kadıköy** hem iskelenin olduğu semttir, hem Bostancı’ya kadar uzanan ilçe. Bağdat Caddesi’nde oturan “Kadıköylüyüm” der, haklıdır; iskeleye gidince de “Kadıköy’e indim” der.',40.978,29.055,11,'Aynı ad, iki büyüklük',goster='kadikoy moda caddebostan suadiye bostanci',alan='kadikoy'),
  dict(t='Kısa yol',b='Bir yeri sorarken üç soru yeter. **Hangi yaka?** Yanlışsa bir saatin gider. **Hangi ilçe?** Haritada bölgeyi verir. **Hangi durak ya da iskele?** Kapıya kadar götürür. Bu kurstaki her yer kartında üçü de yazıyor.')),
 gez('En çok adı geçen ilçeler','39 ilçenin 14’ü. Nokta, ilçenin ortası. Hepsini ezberleme; **hangi semtleri** topladığına bak.',41.03,28.98,62,'i_fatih i_beyoglu i_besiktas i_sisli i_sariyer i_bakirkoy i_basaksehir i_esenyurt i_kadikoy i_uskudar i_beykoz i_atasehir i_pendik i_adalar',
  [('Kargo adresinde “Eminönü” yazacaksın. İlçe kutusuna ne girersin?','i_fatih','Eminönü eskiden ayrı ilçeydi; 2009’da **Fatih’e** katıldı. Surların içi bütünüyle Fatih.','Eski şehir.'),
   ('Nişantaşı’nda bir doktora gideceksin. Hangi ilçe?','i_sisli','Beşiktaş’a yürüyerek inersin, ama Nişantaşı **Şişli** ilçesindedir.','Denize kıyısı olmayan bir ilçe.'),
   ('Maslak’taki iş görüşmesi hangi ilçede?','i_sariyer','Sarıyer denince akla balıkçı köyü gelir; gökdelenlerin yarısı da orada.','Boğaz’ın kuzeyi.'),
   ('Bağdat Caddesi’nde ev bakıyorsun. İlanlarda hangi ilçeyi seçersin?','i_kadikoy','Kızıltoprak’tan Bostancı’ya kadar bütün cadde **Kadıköy**.','Anadolu yakasının Marmara kıyısı.')],enaz=9),
 soh('Danışmada','Kargo görevlisi','Adresin eksik, seni aradı',
  (['Merhaba, paketinizde “Karaköy, İstanbul” yazıyor. İlçe boş kalmış.'],('Beyoğlu olacak.','Tamam, **Beyoğlu** dağıtımına veriyorum.','Karaköy bir semt; bağlı olduğu ilçe Beyoğlu.',1),('Fatih olacak.','Fatih’te Karaköy çıkmıyor efendim… Beyoğlu’nu deneyeyim mi?','Fatih, köprünün öbür ucu. Karaköy **Beyoğlu’na** bağlı.',0)),
  (['Bir de aynı kişiye ikinci paket var: “Acıbadem, Akasya AVM”.'],('Üsküdar ilçesi.','Doğru, buldum.','Kadıköy’e yürüme uzaklığında, ama ilçe sınırı aradan geçiyor.',1),('Kadıköy ilçesi.','Sistem **Üsküdar** diyor, düzeltiyorum.','Çok kişi yanılır: Acıbadem ikiye bölünmüştür. Akasya, Üsküdar tarafında kalır.',0)),
  (['Son paket: “Levent, Kanyon”. Beşiktaş mı?'],('Şişli yazın, caddenin batı yanı.','Evet, Şişli. Karşı kaldırım Beşiktaş’mış.','Büyükdere Caddesi iki ilçenin **sınırıdır**: doğusu Beşiktaş, batısı Şişli.',1),('Evet, Levent Beşiktaş’tır.','Bu bina Şişli görünüyor, karşısı Beşiktaş.','Levent semtinin çoğu Beşiktaş’ta, ama Kanyon caddenin **batı** yanında: Şişli.',0))),
 koy('İlçeyi yerine koy',41.03,28.98,60,5,dict(yer='i_kadikoy',b='**Kadıköy** ilçesi nerede?',ex='Anadolu yakasının Marmara kıyısı.'),dict(yer='i_sariyer',b='**Sarıyer** ilçesi nerede?',ex='Avrupa yakasının kuzeyi, Karadeniz’e kadar.'),dict(yer='i_bakirkoy',b='**Bakırköy** ilçesi nerede?',ex='Avrupa yakasının batısı, Marmara kıyısı.'),dict(yer='i_beykoz',b='**Beykoz** ilçesi nerede?',tol=7,ex='Anadolu yakasının kuzeyi: Boğaz ve orman.')),tag='Öğren')

ikiz=D('ikiz','Karıştırılan adlar',8,
 B('kartlar','Dokuz karışıklık',
  M('Bir köprünün iki ucu. **Eminönü** güneyde, eski şehirde, Fatih’e bağlı: Mısır Çarşısı, Kadıköy vapuru. **Karaköy** kuzeyde, Beyoğlu’na bağlı: Galata, Galataport, baklavacı. Arası yürüyerek 8 dakika.',41.0205,28.975,2.6,'Eminönü mü, Karaköy mü?','bir köprünün iki ucu',goster='eminonu karakoy galatakulesi misircarsisi'),
  M('Adları kulağa aynı gelir, arada deniz var. **Karaköy** Avrupa’da, **Kadıköy** Anadolu’da. İkisini vapur bağlar: 20 dakika.',41.007,29.0,9,'Karaköy mü, Kadıköy mü?','ayrı yakalar',goster='karakoy kadikoy'),
  M('**Fener** Haliç’te, eski Rum mahallesi. **Feneryolu** Anadolu’da, Bağdat Caddesi’nde bir tren durağı. **Fenerbahçe** onun denizdeki burnu. Kulübün stadı ise ikisinin biraz ötesinde.',41.0,28.995,15,'Fener, Feneryolu, Fenerbahçe','biri Haliç’te',goster='fener feneryolu fenerbahce saracoglu'),
  M('**Ataköy** batıda, Bakırköy sahilinde konut mahallesi. **Ataşehir** doğuda, Anadolu yakasının ofis bölgesi. Birinden ötekine trafikte bir buçuk saat gidebilir.',40.99,28.985,30,'Ataköy mü, Ataşehir mi?','şehrin iki ucu',goster='atakoy atasehir'),
  M('Boğaz’daki **Arnavutköy**, Beşiktaş’a bağlı küçük bir sahil semti. Havalimanının yanındaki **Arnavutköy** ise başlı başına bir ilçe. Taksiye binerken “Boğaz’daki” demeyi unutma.',41.13,28.89,46,'İki Arnavutköy','biri semt, biri ilçe',goster='arnavutkoy',yaz='Arnavutköy ilçesi@28.741,41.185'),
  M('**Beyoğlu** ilçe, Haliç’in kuzeyi. **Beylerbeyi** Anadolu’da saray. **Beykoz** Anadolu’nun kuzeyi. **Beyazıt** eski şehirde meydan. **Beylikdüzü** en batıda. Hepsi “Bey” ile başlar, hiçbiri ötekinin mahallesi değildir.',41.06,28.88,56,'Bey’le başlayanlar','beş ayrı yön',goster='beylerbeyi beyazit beylikduzu i_beyoglu i_beykoz'),
  M('**Levent** ve **4. Levent** aynı caddede iki ayrı metro durağı; aralarında bir kilometre var. 1., 2. ve 3. Levent, 4. Levent ile Zincirlikuyu arasındaki eski mahalle adlarıdır.',41.08,29.01,4.5,'Levent mi, 4. Levent mi?','iki durak',goster='levent kanyon',hat='M2',yaz='4. Levent durağı@29.0075,41.0865'),
  M('**Topkapı Sarayı** yarımadanın denizdeki ucunda. **Topkapı** adlı semt, tramvay ve metro durağı ise surların dibinde, 5 kilometre içeride. Saraya giden Sultanahmet’te iner.',41.014,28.955,8,'Saray mı, semt mi?','iki Topkapı',goster='topkapi sultanahmet',yaz='Topkapı semti@28.925,41.019',sur=1),
  M('Boğaz’ın en dar yerinde iki hisar. **Rumeli** Avrupa demektir: Rumeli Hisarı Avrupa’da, büyük olan. **Anadolu Hisarı** karşısında, küçük ve daha eski. Kavaklar için de aynı: Rumeli Kavağı, Anadolu Kavağı.',41.0835,29.0615,3.2,'Rumeli mi, Anadolu mu?','karşılıklı hisarlar',goster='rumelihisari anadoluhisari'),b='İstanbulluların da karıştırdığı adlar. Hepsini aç.'),
 soh('Köprünün yanlış ucu','Deniz','Arkadaşın, şehre yeni geldi',
  (['Eminönü’ndeyim, balık ekmek yedim. Baklava yiyelim demiştin, Güllüoğlu nerede?'],('Köprüyü yürü, karşıya geç, sağa sahile dön.','Haa, bu köprüyü mü? Balıkçıların olduğu? Geliyorum.','1949’da açılan ilk dükkân **Karaköy’de**. Eminönü çevresinde de Güllüoğlu tabelası var, ama başka bir firma.',1),('Hemen arkanda, Mısır Çarşısı’nda.','Dolandım, aynı ad var ama senin anlattığın yer değil.','Aradığı Karaköy Güllüoğlu, **köprünün öbür ucunda**.',0)),
  (['Geldim, çok iyiydi. Akşama Kadıköy’e geçeceğim. Metroya mı bineyim?'],('Karaköy iskelesinden vapura bin.','Yirmi dakika sürdü, martı besledim!','Karaköy’den Kadıköy’e doğrudan **vapur** var.',1),('Eminönü’ne dön, tramvaya bin.','Tramvay karşıya geçmiyormuş ki…','T1 tramvayı Boğaz’ı geçmez. Karaköy’den vapur 20 dakika.',0)),
  (['Son soru. Yarın “Fener’e gel” dediler. Fenerbahçe’nin oraya mı?'],('Hayır, Haliç’teki Fener. Eminönü’nden T5 tramvayı.','Stadın önünde bekleyecektim, sağ ol.','Fener Avrupa’da, Fenerbahçe Anadolu’da.',1),('Evet, stadın önüne git.','Kimse yok burada. Meğer Haliç’teymiş.','İkisi ayrı yakada. **Fener** Haliç kıyısında.',0))),
 koy('Yazısız harita',41.01,28.985,24,1.6,dict(yer='fener',ex='Haliç’in güney kıyısı, eski şehir.'),dict(yer='feneryolu',ex='Kadıköy’ün doğusu, Bağdat Caddesi’nin başı.'),dict(yer='eminonu',tol=0.9,ex='Haliç ağzının güney kıyısı.'),dict(yer='karakoy',tol=0.9,ex='Haliç ağzının kuzey kıyısı.'),dict(yer='atakoy',tol=2.5,ex='Batıda, Marmara kıyısı.')),
 S('Taksici “Topkapı’ya mı?” diye sordu. Sen sarayı göreceksin. Ne dersin?',['Topkapı Sarayı, Sultanahmet tarafı','Evet, Topkapı’ya gidelim','Surların oradaki Topkapı'],'Yalnız “Topkapı” dersen surların dibindeki semte gidersin; saraydan 5 kilometre uzağa.'),tag='Öğren')

yollar=D('yollar','E-5, TEM, Basın Ekspres',9,
 A('Şehri tutan iki yol',
  M('İstanbul doğudan batıya uzanan **ince uzun** bir şehir. Bir ucundan ötekine yaklaşık 100 kilometre. Bunu iki büyük yol taşır; ikisi yan yana gider.',41.02,28.97,74,yol='e5 tem'),
  M('Güneydeki **E-5**. Resmî adı bugün D-100. “E-5” Avrupa yollarına verilen eski numaraydı; numara değişti, ad **dilde kaldı**. Şehrin içinden geçer, kenarı dükkân ve durak doludur.',41.02,28.97,74,yol='e5',goster='beylikduzu bakirkoy mecidiyekoy kadikoy i_pendik'),
  M('Kuzeydeki **TEM**. İngilizce “Avrupa ötesi otoyol” sözünün kısaltması. Paralı bölümleri var, ışık yok, kenarında durulmaz. Edirne’den gelir, Ankara’ya gider.',41.03,28.97,74,yol='tem',goster='mall levent atasehir'),
  M('İkisi yalnız birkaç yerde birbirine bağlanır. En ünlü bağlantı **Basın Ekspres**: eski havalimanının yanından Mahmutbey’e, 8 kilometre. Doksanlarda büyük gazeteler buraya taşınınca adı böyle kaldı.',41.03,28.83,17,yol='e5 tem basin',vur='basin',goster='gunesli mall fuar bakirkoy')),
 dict(t='iskat',h='Beş büyük yol',b='Her yola dokun, haritada nereden geçtiğini izle.',en=41.06,boy=28.98,km=70,yer='taksim kadikoy havalimani sabiha bakirkoy levent atasehir'.split(),
  kat=[dict(k='e5',ad='E-5 (D-100)',b='Beylikdüzü, Avcılar, Bakırköy, Merter, Haliç, Mecidiyeköy, **1. köprü**, Göztepe, Bostancı, Kartal, Pendik. Metrobüs bunun ortasında, kendi şeridinde gider. En yakın ama en kalabalık yol.'),
   dict(k='tem',ad='TEM (O-2)',b='Mahmutbey, Gaziosmanpaşa, Seyrantepe, Levent’in arkası, **2. köprü (FSM)**, Ümraniye, Ataşehir, Kurtköy. Kamyon ve şehirler arası otobüs buradan geçer.'),
   dict(k='basin',ad='Basın Ekspres',b='E-5’i TEM’e bağlayan **dik çizgi**. Güneşli ve İkitelli’den geçer. Kenarında oteller, plazalar, ucunda Mall of İstanbul.'),
   dict(k='o7',ad='Kuzey Marmara',b='En kuzeydeki yeni otoyol, paralı. **3. köprüden** ve İstanbul Havalimanı’nın yanından geçer. Şehre hiç girmeden iki yakayı geçirir.'),
   dict(k='sahil',ad='Sahil yolu',b='Sirkeci’den Bakırköy’e, surların ve denizin arasından. Resmî adı Kennedy Caddesi. **Avrasya Tüneli** bu yoldan girer. Haritada tünelin öbür ucu da görünüyor.')],
  tur=[dict(b='Edirne’den gelen bir **kamyon** Ankara’ya gidecek. Şehir merkezine girmeden 2. köprüden geçecek.',kat='tem',ex='Kamyonlar 1. köprüye giremez. TEM’in ya da daha kuzeydeki 3. köprünün yolu onlarındır.',no=dict(e5='E-5, 1. köprüye çıkar; orası kamyona kapalı.',o7='O yol 3. köprüye gider. Bu şoför 2. köprüyü seçti.')),
   dict(b='**Bakırköy’den** arabayla çıktın, **Mall of İstanbul’a** gidiyorsun. E-5’ten ayrılıp hangi yola girersin?',kat='basin',ex='E-5’ten kuzeye, TEM’e çıkan bağlantı. AVM tam bu yolun ucunda.',no=dict(e5='E-5 doğu–batı gider. Kuzeye çıkman gerek.',tem='TEM oradan geçiyor, ama Bakırköy’den TEM’e nasıl çıkacaksın?')),
   dict(b='**Metrobüsle** Beylikdüzü’nden Zincirlikuyu’ya gidiyorsun. Pencereden hangi yolu görürsün?',kat='e5',ex='Metrobüsün şeridi E-5’in **ortasında**. Bu yüzden durakları üst geçitlerle çıkılır.'),
   dict(b='Sultanahmet’ten arabayla **Kadıköy tarafına** en kısa yoldan geçeceksin. Köprüye çıkmak istemiyorsun.',kat='sahil',ex='Sahil yolundan Avrasya Tüneli’ne girer, Kadıköy’ün arkasında çıkarsın. Geçiş paralı.')]),
 B('zaman','Şehir yolların peşinden büyüdü',
  M('Kırmızı lekeler o yıl **yapı ile dolu** olan yerler, kabaca. Bir milyon kişi: eski şehir, Beyoğlu, Üsküdar, Kadıköy. Levent’te tarla, Bakırköy’de sayfiye var.',41.02,28.97,60,'1950',yil=1950,sade=1),
  M('Üç milyon. Anadolu’dan göç başladı. Fabrikalar E-5’in kenarına dizildi, işçi yanına **izinsiz ev** yaptı: gecekondu. Zeytinburnu, Ümraniye, Kâğıthane böyle büyüdü.',41.02,28.97,60,'1970',yil=1970,yol='e5',sade=1),
  M('Yedi milyon. 1973’te 1. köprü, 1988’de 2. köprü açıldı. Karşıda oturup burada çalışmak mümkün oldu. Şehir kuzeye, **TEM’e doğru** tırmandı.',41.02,28.97,60,'1990',yil=1990,yol='e5 tem',sade=1),
  M('On buçuk milyondan fazla. 1999 depreminden sonra yeni ve sağlam ev arayanlar uçlara gitti: Beylikdüzü, Başakşehir, Ataşehir. **Siteler** ve AVM’ler oralara dizildi.',41.02,28.97,60,'2005',yil=2005,yol='e5 tem',sade=1),
  M('15,7 milyon. En kalabalık ilçe, 1950’de köy olan **Esenyurt**. Yeni havalimanı ve 3. köprü kuzeyde. Kuzeydeki yeşil ormanlar şehrin suyunu ve havasını tutuyor.',41.06,28.97,66,'Bugün',yil=2025,yol='e5 tem o7',sade=1)),
 S('Haritaya bakmadan söyle: bir yer “E-5 kenarında, metrobüs durağına yakın” diye anlatılıyor. Hangisi olabilir?',['Mecidiyeköy','Bebek','Kuzguncuk'],'Bebek ve Kuzguncuk Boğaz kıyısındadır; ikisine de E-5 değil **sahil yolu** gider.'),
 S('Cuma 18.00, Levent’ten Ataşehir’e arabayla döneceksin. Hangi yoldan gidersin?',['TEM’den 2. köprü','Sahil yolundan Avrasya Tüneli','Basın Ekspres’ten Mahmutbey'],'Levent’in arkasından TEM’e çıkılır, 2. köprüden sonra Ümraniye ve Ataşehir gelir. O saatte **yavaş** gider; metro bölümünde bunun çaresi var.'),tag='Öğren')

# yürüyüş haritaları: OpenStreetMap'ten $TEMP/geo/yurk/rota2.py ile çıkarıldı (metre, ilk durak sıfır noktası)
import json as _j,os as _o,math as _m
_YU={}
def _yu(ad):
  if ad not in _YU:_YU[ad]=_j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),f'yuruyus-{ad}.json'),encoding='utf-8'))
  return _YU[ad]
def yuru_xy(ad,la,lo):
  a,b=_yu(ad)['o'];return [round((lo-b)*111320*_m.cos(_m.radians(a))),round((a-la)*111320)]
def yuru_hr(ad,*yazi):
  h=_yu(ad);return {**{k:h[k] for k in('yol','su','yapi','bac')},'ad':[[t,*yuru_xy(ad,la,lo),*r] for t,la,lo,*r in yazi]}

# ═════════ 2. Eski merkez
yarimada=D('yarimada','Eski şehir',9,
 gez('Yarımadada bir gün','Üç büyük imparatorluğun başkenti, yürüyerek gezilecek kadar küçük. Önce **Sultanahmet** çevresini, sonra çarşıları aç.',41.0118,28.9700,4.2,'sultanahmet ayasofya yerebatan topkapi gulhane sirkeci eminonu misircarsisi kapalicarsi beyazit suleymaniye laleli',
  [('Yağmur başladı. Ayasofya’nın hemen karşısında, **yerin altında** bir yere sığındın; sütunlar suda yansıyor.','yerebatan','Kapısı küçük, içi dev. Yağmurda da sıcakta da sığınılır.','Ayasofya’ya en yakın nokta.'),
   ('Günlerden **pazar**. Kuyumcu bakacaktın, kapılar kapalı. Hangi çarşının önündesin?','kapalicarsi','Pazar günü kapalı. Mısır Çarşısı ise açıktır.','Beyazıt Meydanı’nın arkası.'),
   ('Üniversite öğrencisi arkadaşınla okulun **büyük kapısında** buluşacaksın.','beyazit','İstanbul Üniversitesi’nin kapısı meydana bakar.'),
   ('Taksim yönünden Marmaray’la geldin. Yukarıda, Paris’ten gelen ünlü trenin (**Orient Express**) son durağı olan eski gar var.','sirkeci','Marmaray’ın Avrupa kıyısındaki son durağı. Sonra denizin altına girer.')],enaz=9,sur=1),
 dict(t='isyuru',h='Kapalıçarşı’dan iskeleye',b='Beyazıt’tan denize kadar yürüyeceksin. Harita gerçek sokak haritası; **mavi nokta sensin**, numaralar durduğun yerler. Yol ayrımlarında yönü sen seçeceksin.',
  hr=yuru_hr('kapalicarsi',('Kapalıçarşı',41.0107,28.9682),('Mısır Çarşısı',41.01695,28.9710),('Haliç',41.0188,28.9705,'#2f6f93')),
  dur=[
   dict(t='Beyazıt Meydanı',g='ist-beyazit',bk=yuru_xy('kapalicarsi',41.0110,28.9643),b='Üniversitenin büyük kapısının önündesin. Kapı arkanda kalacak, meydanı güneydoğuya geçeceksin. Meydan yüksekte: buradan denize kadar yol hep **aşağı** iner.'),
   dict(t='Kapalıçarşı, Beyazıt Kapısı',g='ist-y-kapi',b='Kemerin üstünde çarşının adı yazar. Yirmiden fazla kapıdan biri bu. İçeri girince güneş kaybolur, tavan boyalı kemer olur ve sesler **yankılanır**.'),
   dict(t='Kalpakçılar Caddesi',g='ist-kapalicarsi',b='Çarşının en geniş sokağı; iki yanı kuyumcu. Çarşı aslında üstü örtülü altmış kadar sokaktır, sokakların adı eski esnaftan kalmadır: kalpakçı, fesçi, terlikçi.',
    sap=dict(s='Amacın deniz. Deniz **kuzeyde**; haritada K oku yukarıyı gösteriyor. Hangi yöne?',o=[['Sola, Mahmutpaşa Kapısı’na',37,'Kuzeye çıkan kapı bu. Ara sokaklardan yüz elli metre, sonra gün ışığı.'],['Dümdüz, Nuruosmaniye Kapısı’na',98,'Orası doğuya, Cağaloğlu ve Sultanahmet’e açılır. Denizden uzaklaşmazsın ama yolun uzar.'],['Geri, Beyazıt’a',278,'Oradan geldin.']])),
   dict(t='Mahmutpaşa Kapısı',b='Çarşıdan çıktın, hava birden açıldı. Az önce vitrin ve halı vardı; burada askıda **düğün, sünnet ve çeyiz**. Turist azalır, alışverişe gelen İstanbullu çoğalır.'),
   dict(t='Mahmutpaşa Yokuşu',g='ist-y-mahmut',b='Sokak araca kapalı, insana dar. Tenteler gökyüzünü örter. Gelinlik, perde, çocuk kıyafeti: düğünü olan hemen herkes bir kez **buradan** geçer. Fiyat AVM’den düşük, kalabalık ondan fazladır. Yokuş aşağı sürüklenirsin.'),
   dict(t='Sultanhamam',g='ist-y-sultan',b='Yokuş bitti, sokaklar yelpaze gibi açıldı. Top top kumaş ve giyim toptancısı. Hamallar yük taşır; “**yol ver**” sesini duyunca kenara çekil.',
    sap=dict(s='Kalabalık dümdüz Mısır Çarşısı’na akıyor. Sen önce toptancıların **Tahtakale’sini** göreceksin; o, haritada çarşının **batısında**, yani solda. Nereye?',o=[['Sola, batıya',297,'Vasıf Çınar’dan Sabuncuhanı Sokağı’na, oradan Tahtakale Caddesi’ne.'],['Sağa, doğuya',85,'O yol seni Sirkeci’ye ve garın önüne götürür.'],['Geri, yukarı',185,'Mahmutpaşa’yı yeniden tırmanırsın.']])),
   dict(t='Tahtakale',g='ist-y-tahta',b='Dükkânların arkasındaki taş duvarlar eski **hanlar**. Tartı, oyuncak, ip, kavanoz, parti süsü: mahalledeki dükkânın malı buradan gider. Çoğu toptancıdır ama tek tane de satar. Almadan önce “perakende var mı?” diye sor.'),
   dict(t='Rüstem Paşa Camii',g='ist-y-cini',bk=yuru_xy('kapalicarsi',41.0177,28.96845),b='Dükkânların arasında dar bir merdiven var, kaçırmak kolay. Çıkınca kendini dükkânların **üstündeki** bir avluda bulursun. İçerisi baştan aşağı mavi ve kırmızı çiniyle kaplı.',
    sap=dict(s='Burnuna kavrulmuş **kahve** kokusu geliyor. Kahveci, Mısır Çarşısı’nın köşesinde; çarşı haritada **güneydoğuda**. Hangi yöne?',o=[['Hasırcılar’dan güneydoğuya',128,'Hasırcılar Caddesi boyunca iki yüz metre. Sepetçi, baharatçı, bakırcı yan yana.'],['Caddenin öbür ucuna, kuzeybatıya',306,'Unkapanı yönü. Çarşıdan uzaklaşırsın.'],['Güneye, geldiğin sokağa',205,'Tahtakale’ye geri çıkarsın.']])),
   dict(t='Kurukahveci’nin köşesi',g='ist-y-kahve',b='Kokunun kaynağı: **Kurukahveci Mehmet Efendi**, 1871’den beri. Kuyruk uzun görünür ama hızlı yürür; paket hazırdır. Hemen yanındaki kapıdan Mısır Çarşısı’na girilir.'),
   dict(t='Mısır Çarşısı',g='ist-y-misir',b='Çarşı **L harfi** biçimindedir; tam köşesindesin. Baharat, lokum, kuruyemiş. Adı, 1660’larda Mısır’dan gelen vergiyle yapılmasından kalma. Tartmadan önce kilo fiyatını sor.'),
   dict(t='Yeni Cami önü',g='ist-y-guvercin',b='Kapıdan çıkınca meydan: güvercinler, yem satanlar, merdivende oturanlar. Adı “yeni” ama 1660’lardan kalma.',
    sap=dict(s='Denizin kokusu geliyor ama arada geniş bir cadde ve tramvay var. Rıhtıma nasıl?',o=[['Kuzeye, yaya geçişine',320,'Caddenin altından ya da ışıktan geçince rıhtım. Köprü sağında kalır.'],['Doğuya, Sirkeci’ye',110,'Gar ve Gülhane o yanda.'],['Geri, çarşıya',215,'Oradan yeni çıktın.']])),
   dict(t='Rıhtım',g='ist-y-tekne',b='Deniz. Sallanan teknelerde balık ızgarada, yanında kırmızı turşu suyu. Sağında **Galata Köprüsü**: üstünde oltacılar, altında lokantalar. Karşı kıyı Karaköy.')],
  son='Yukarıda üniversite, aşağıda deniz; arada kapalı çarşı, çeyizciler, toptancılar, kahve ve baharat. Haritada geriye bak: hep **aşağı ve kuzeye** yürüdün.'),
 soh('Kapalıçarşı’da pazarlık','Esnaf','Bir dükkânın önünde, elinde bakır cezve',
  (['Buyurun, el işi. 1.200 lira.'],('Çok güzelmiş. Son ne olur?','Size 1.000 yapayım.','Pazarlık ayıp değil, **beklenen** bir şeydir. Beğendiğini söyleyerek başlamak ortamı yumuşatır.',1),('Bu cezve bunu etmez.','Etmezse almayın efendim.','Malı kötüleyince konuşma biter. Fiyatı sor, malı **kırma**.',0)),
  (['Çay söyleyeyim, oturun.'],('Teşekkürler, bir çay içerim.','Nerelisiniz, İstanbul’da mı oturuyorsunuz?','Çay **ikramdır**; içtin diye almak zorunda değilsin.',1),('Yok, sağ olun, bakıp çıkacağım.','Estağfurullah, bakmak bedava.','Kibarca geri çevirmek de olur.',1)),
  (['900 yapayım, hayırlı olsun.'],('800 olursa iki tane alırım.','850’den iki tane, anlaştık. Paketliyorum.','**Miktar** önermek, sadece indirim istemekten daha iyi sonuç verir.',1),('500 veririm.','…Güle güle kullanın, başka yerden.','Yarının altı artık pazarlık değil, vakit kaybı sayılır. Aşağı yukarı beşte bir indirim olağandır.',0))),
 koy('Yarımadayı yerleştir',41.0120,28.966,5,0.45,dict(yer='ayasofya',ex='Yarımadanın doğu ucuna yakın; arkasında Topkapı Sarayı.'),dict(yer='kapalicarsi',ex='Ortada, Beyazıt’ın doğusu.'),dict(yer='misircarsisi',ex='Kuzeyde, köprünün ayağı.'),dict(yer='suleymaniye',ex='Haliç’e bakan tepenin üstü.')),tag='Yap')

karakoy=D('karakoy','Galataport neden yapıldı?',9,
 A('İki yüz yıl kapalı kalan sahil',
  M('Karaköy’den Fındıklı’ya uzanan 1,2 kilometrelik kıyı. Boğaz’ın tam ağzında, Topkapı Sarayı’nın karşısında; ama İstanbullu burada **denizi göremezdi**. Çünkü burası limandı.',41.0265,28.984,2.6,goster='karakoy galataport topkapi'),
  M('Limanda gemi yolcusu başka ülkeden gelir. Pasaport ve gümrük için alanın **çevrilmesi** gerekir. Bu yüzden depolar, duvarlar ve tel örgüler yaklaşık iki yüzyıl sahili kapattı.',41.0258,28.9828,1.5,goster='galataport modern gulluoglu'),
  T('Yük gemileri şehir dışındaki limanlara taşındı. Kalan sorun şuydu: dev **yolcu gemisi** yanaşacak, binlerce kişi inecek, ama sahil de halka açık olacak. İkisi aynı yerde nasıl olur?',yeni=1,su=dict(k='kutu',x=360,y=220,w=240,h=130,c='#8fc0d3',z=-3),ge=dict(k='kutu',x=375,y=130,w=190,h=60,c='#fdfaf2'),gy=yazi(375,137,'yolcu gemisi',16),ka=dict(k='kutu',x=120,y=205,w=240,h=20,c='#c9b48a'),ky=yazi(115,250,'sahil',17),kk1=kisi(70,192,s=0.5),kk2=kisi(130,192,s=0.5,c='#5a7a9a')),
  T('Çözüm **yerin altıydı**. Pasaport ve bavul salonu zeminin altına indi. Sahile de yerden kalkan **kapaklar** kondu. Gemi gelince kapaklar kalkıp duvar olur; gemi gidince kapanıp kaldırım olur.',ka=dict(y=165),kk1=None,kk2=None,al=dict(k='kutu',x=120,y=215,w=230,h=60,c='#5b6b8c'),ay=yazi(120,220,'pasaport salonu',16,'#fff'),kp=dict(k='kutu',x=232,y=130,w=8,h=56,c='#c8372d'),kpy=yazi(180,95,'kalkan kapak',16,'#c8372d'),ky=None),
  M('2021’de açıldı. Sahil yolu, dükkânlar, lokantalar, otel. İçinde iki müze: **İstanbul Modern** ve İstanbul Resim ve Heykel Müzesi. Eski **Paket Postanesi** ile Tophane’nin saat kulesi de onarıldı.',41.0265,28.984,1.9,goster='galataport modern karakoy')),
 gez('Köprünün iki ucu, tek tepsi','Eminönü ve Karaköy yan yana. İkisinin de **ünlü lezzetleri** var; kimin nerede olduğunu gör.',41.0195,28.9715,3.6,'gulluoglu balikekmek hafiz kurukahveci misircarsisi vefa galataport modern galatakulesi',
  [('Kutunun üstünde “1949, Karaköy” yazıyor. İçinde fıstıklı **baklava** var.','gulluoglu','Köprünün **kuzey** ucu, Beyoğlu ilçesi. Aynı soyadlı başka firmalar da baklava satar; ilki bu.','Galataport’a doğru, sahil tarafı.'),
   ('Kış akşamı, elinde bardak, içinde koyu bir içecek ve sıcak **leblebi**.','vefa','Eski şehrin içinde, Süleymaniye’ye yakın. Yazın da açık ama asıl mevsimi kış.','Vapur iskelesinden uzak, tepeye doğru.'),
   ('“Bana Eminönü’nden **taze çekilmiş kahve** getir” dediler.','kurukahveci','Mısır Çarşısı’nın yan kapısı. Kokuyu izle.'),
   ('Bir turist gemisi görüyorsun, ama arada tel örgü yok, insanlar sahilde yürüyor.','galataport','Yolcular ayağının **altındaki** salondan geçiyor.')],enaz=8),
 dict(t='tani',h='Kapaklar kalktı',tur=[
  dict(b='Galataport’ta yürüyorsun. Zeminden **metal duvarlar** yükselmiş, denize yaklaşılmıyor. Dün buradan geçmiştin.',a=dict(z=dict(k='kutu',x=240,y=250,w=480,h=80,c='#c9b48a',z=-4),d=dict(k='kutu',x=390,y=150,w=180,h=120,c='#8fc0d3',z=-5),g=dict(k='kutu',x=400,y=95,w=150,h=60,c='#fdfaf2'),gy=yazi(400,101,'gemi',17),p=dict(k='kutu',x=292,y=160,w=10,h=100,c='#c8372d'),k=kisi(120,212,t='sen')),o=['Rıhtımda yolcu gemisi var','Sahil kalıcı olarak kapandı','Fırtına uyarısı verildi'],ex='Gemi varken gemi alanı gümrük bölgesi sayılır ve ayrılır. Gemi gidince kapaklar yere iner, yol **açılır**.',no=['','Kapaklar kalkıp inmek için yapıldı.','Kapaklar hava için değil, gümrük sınırı için.']),
  dict(b='Amcan gemiyle geldi, karşılayacaksın. Sahilde bekliyorsun; gemi önünde, ama kimse **köprüden aşağı sahile** inmiyor.',a=dict(z=dict(k='kutu',x=170,y=190,w=340,h=20,c='#c9b48a',z=-4),d=dict(k='kutu',x=410,y=210,w=140,h=100,c='#8fc0d3',z=-5),g=dict(k='kutu',x=405,y=120,w=130,h=70,c='#fdfaf2'),gy=yazi(405,126,'gemi',17),al=dict(k='kutu',x=190,y=240,w=260,h=64,c='#5b6b8c'),ay=yazi(190,246,'salon',18,'#fff'),k=kisi(90,176,s=0.8,t='sen')),o=['Yer altı salonunun çıkışında','Geminin merdiveninin dibinde','İstanbul Modern’in kapısında'],ex='Yolcu önce **aşağı** iner, pasaport ve bavul işini bitirir, sonra caddeye çıkar. Karşılama çıkışta yapılır.',no=['','O alan gemi varken gümrük bölgesidir, giremezsin.','Müze limanın içinde ama yolcu çıkışı değil.'])]),
 S('Tophane’de sergi gezdin, Karaköy’de baklava yedin, Galata Köprüsü’nden yürüdün. Hangi iki ilçeyi gördün?',['Beyoğlu ve Fatih','Beşiktaş ve Beyoğlu','Şişli ve Fatih'],'Tophane, Galataport ve Karaköy **Beyoğlu**. Köprüyü geçince **Fatih**.'),tag='Öğren')

istiklal=D('istiklal','İstiklal’i yürü',9,
 dict(t='isyol',h='Taksim’den Karaköy’e',b='1,4 kilometre cadde, sonra yokuş aşağı deniz. Her durakta çevrene bak.',arac='yuru',km=1.6,ileri='Yürü',
  yol=[[28.9851,41.0370],[28.9845,41.0362],[28.9825,41.0356],[28.98,41.0346],[28.9782,41.0339],[28.9771,41.0334],[28.9764,41.0324],[28.9757,41.0308],[28.9751,41.0293],[28.9747,41.0287],[28.9744,41.0272],[28.9742,41.0256],[28.9738,41.0243],[28.9752,41.0236],[28.9772,41.0234]],
  dur=[dict(yer='taksim',b='Sırtını AKM’ye ver. Karşında **İstiklal Caddesi** başlıyor. 1990’dan beri araca kapalı; yalnız küçük kırmızı bir tramvay geçer. Günün her saati kalabalıktır.',sol='büfeler, ıslak hamburger',sag='Gezi Parkı'),
   dict(k=[28.98,41.0346],t='Pasajlar',g='ist-x-istiklal',b='Caddenin iki yanındaki kapılar **pasajlara** açılır: apartmanların içinden geçen üstü örtülü sokaklar. Atlas’ta sinema, Terkos’ta ihraç fazlası giysi, Halep’te sahne.'),
   dict(yer='cicek',yan=['nevizade'],b='Cam çatılı **Çiçek Pasajı**. Yan kapısından Balık Pazarı’na, oradan **Nevizade’ye** çıkılır: akşam meyhane sokağı.',sag='Balık Pazarı, kokoreç, midye'),
   dict(k=[28.9774,41.0335],t='Galatasaray',g='ist-x-lise',b='Caddenin **tam ortası**. Fotoğrafta tramvayın sağındaki sütunlu kapı **Galatasaray Lisesi**’nin; kökü 1481’e uzanan okul. Futbol kulübünü 1905’te bu okulun öğrencileri kurdu. “Galatasaray’da buluşalım” burası demek. Kırmızı tramvay Taksim ile Tünel arasında gider gelir.'),
   dict(yer='mandabatmaz',b='Buradan sonra cadde sakinleşir: kitapçılar, konsolosluklar, eski apartmanlar. Ara sokakta tabureli **Mandabatmaz**.'),
   dict(k=[28.9748,41.0288],t='Tünel',g='ist-x-beyoglutunel',b='Caddenin sonu. **Tünel**, 1875’te açılan yeraltı treni: Londra’dan sonra dünyanın **ikinci** metrosu. Tek durak: Karaköy. Yorulduysan 1,5 dakikada inersin. Fotoğraftaki bina istasyonun üstündedir.',sag='Asmalımescit lokantaları'),
   dict(k=[28.9744,41.0272],t='Galip Dede Caddesi',b='Yokuş başlar. Vitrinlerde gitar, davul, saz: **müzik aletçileri** sokağı. Müzisyenlerin buluşma yeri.'),
   dict(yer='galatakulesi',b='Sokaklar birden açılır, **kule** çıkar. Çevresi küçük bir meydan. Yukarıdan eski şehir, Boğaz ve Haliç bir arada görünür.'),
   dict(yer='karakoy',b='Merdivenlerden **Bankalar Caddesi’ne**, oradan Karaköy’e. Osmanlı’nın bankaları buradaydı. Artık deniz kıyısındasın: solda Galataport, sağda köprü ve Eminönü.')]),
 gez('Taksim’in çevresi','Caddenin iki yanına dağılan semtler. Her biri ayrı bir iş için aranır.',41.0385,28.9845,3.3,'taksim akm islak nevizade cihangir harbiye nisantasi galatakulesi',
  [('Yaz akşamı, açık havada **konser** var. Bilette yalnız “Açıkhava” yazıyor.','harbiye','İstanbul’da “Açıkhava” denince Harbiye’deki tiyatro anlaşılır.','Taksim’in kuzeyi.'),
   ('Opera bileti aldın: “**AKM**, büyük salon”.','akm','Taksim Meydanı’nın doğu yüzü. Metrodan çıkınca karşında.'),
   ('Gece bir buçuk. Konserden çıktınız, acıktınız, herkes ayakta **küçük kırmızı hamburger** yiyor.','islak','Taksim’in köşesindeki büfeler.'),
   ('Arkadaşın “sakin bir kahve, Boğaz görelim, **yürüyerek** gidelim” diyor.','cihangir','Taksim’den on dakika, yokuş aşağı.','Meydanın güneyi, denize doğru.')]),
 soh('Nerede buluşuyoruz?','Mina','Taksim’e metroyla geliyor',
  (['Metrodan çıkıyorum. “Anıtın önü” dedin, hangi anıt?'],('Meydanın ortasındaki, İstiklal’in başında.','Gördüm! Etrafında tramvay dönüyor.','Cumhuriyet Anıtı. Taksim’de “anıt” denince yalnız **o** anlaşılır.',1),('Kulenin önündeki.','Kule? Burada kule yok ki.','Kule, caddenin öbür ucunda, yarım saat ötede: Galata.',0)),
  (['Cem de gelecek ama “Galatasaray’dayım” yazmış. Maça mı gitti?'],('Yok, caddenin ortasındaki lisenin önünde.','Ha, on dakikaya oradayız.','İstiklal’de **Galatasaray** lisenin önüdür; stat Seyrantepe’de.',1),('Evet, stattadır, beklemeyelim.','Aradım, caddede bizi bekliyormuş.','Bu caddede konuşuluyorsa **lise** kastedilir.',0)),
  (['Yorgunum, dönüşte yokuş çıkmayalım. Karaköy’den Taksim’e nasıl döneriz?'],('Tünel’le yukarı, sonra caddeden yürürüz.','Bir buçuk dakikada çıktık!','Tünel seni **İstiklal’in ucuna** çıkarır. Ya da tramvayla Kabataş, oradan **füniküler**: kabloyla çekilen yokuş treni, 2,5 dakikada Taksim.',1),('Galata yokuşundan yürürüz.','Kulenin orada pes ettik, oturduk.','Taksim denizden yaklaşık 80 metre yüksekte; o yokuş **inilir**, çıkılmaz.',0))),
 koy('Beyoğlu, yazısız',41.0310,28.980,3.4,0.35,dict(yer='galatakulesi',ex='Haliç’e yakın, caddenin güney ucunun altı.'),dict(yer='cicek',b='**Çiçek Pasajı** nerede?',ex='İstiklal’in ortası, Galatasaray’ın yanı.'),dict(yer='galataport',ex='Sahil, Karaköy’ün doğusu.'),dict(yer='cihangir',ex='Taksim ile deniz arası.'),cad='istiklal'),tag='Yap')

halic=D('halic','Haliç kıyısı',7,
 dict(t='isyuru',h='Fener’den Balat’a',b='Eminönü’nden T5 tramvayına bindin, **Fener** durağında indin. Deniz arkanda, tepe önünde. İki eski mahalleyi yürüyerek geçeceksin.',
  hr=yuru_hr('fener-balat',('Fener',41.0293,28.9511),('Balat',41.0327,28.9471),('Haliç',41.0318,28.9512,'#2f6f93')),
  dur=[
   dict(t='Fener kıyısı',b='Kıyıda tramvay ve park, hemen arkasında taş evler. Bir sokak içeri girince trafiğin sesi kesilir. Burası yüzyıllarca **Rum mahallesiydi**.'),
   dict(t='Patrikhane',g='ist-y-patrik',bk=yuru_xy('fener-balat',41.02912,28.95180),b='Dışarıdan sade bir duvar ve kapı. İçeride **Ortodoks dünyasının** en saygın kilise merkezi ve altın yaldızlı Aya Yorgi Kilisesi var. Ziyarete açıktır; omuz ve diz kapalı olsun.'),
   dict(t='Yol ayrımı',b='Dümdüz gidersen Balat çarşısına varırsın. Ama başını kaldır: çatıların üstünde kırmızı bir kule var.',
    sap=dict(s='Kırmızı kuleye çıkacaksın. Kule **tepede**, deniz ise kuzeydoğuda. O zaman hangi sokak?',o=[['Yokuş yukarı, güneybatıya',219,'Denize sırtını dönünce tepeye çıkarsın. Bu şehirde kural budur.'],['Dümdüz, kuzeybatıya',325,'Vodina Caddesi: düz ve kolay, ama kuleye çıkmaz. Dönüşte oradan geleceksin.'],['Denize doğru',50,'Aşağı inersin.']])),
   dict(t='Kırmızı okul',g='ist-y-lise',b='Ziyaretçiler saray ya da kilise sanır; **okuldur**: Fener Rum Lisesi. Bugünkü yapı 1881’den. Yokuş o kadar dik ki binanın altını görerek yaklaşırsın.'),
   dict(t='Kiremit Caddesi',g='ist-y-evler',b='Fotoğraflarda gördüğün renkli sıra burası. Evler dar ve yüksek; üst katlar **cumbayla** sokağa taşar. İçlerinde insanlar oturuyor: kapı önünde uzun uzun poz verme, sesini alçalt.',
    sap=dict(s='Şimdi Balat’a ineceksin. Balat haritada **kuzeyde**, denize daha yakın. Hangi yöne?',o=[['Yokuş aşağı, kuzeye',0,'Aşağı iniş seni Çorbacı Çeşmesi Sokağı’na, oradan Balat’a götürür.'],['Yokuş yukarı, güneye',182,'Çarşamba’ya çıkarsın.']])),
   dict(t='Merdivenli Yokuş',g='ist-y-merdiven',b='Sokak o kadar dik ki yerine **merdiven** yapılmış. Yan yana duran bu evler onarıldı. Biraz tırman, sonra geri dön: aşağıda çatılar, arkasında Haliç.'),
   dict(t='Balat çarşısı',g='ist-y-vodina',bk=yuru_xy('fener-balat',41.0329,28.9457),b='Turşucu, eskici, yeni açılmış kahveler. Balat eskiden **Yahudi mahallesiydi**; iki sokak ötedeki Ahrida Sinagogu 15. yüzyıldan. Pazar ve cumartesi kalabalıktır, hafta içi sabah sakindir.'),
   dict(t='Balat durağı',b='Kıyıya indin, tramvay burada. Güneye bakarsan kıyıda **demirden** yapılmış beyaz bir kilise görürsün: parçaları Viyana’da döküldü, gemiyle geldi, burada vidalandı.')],
  son='Bir tepe, iki mahalle. Önce Rumların Fener’i, sonra Yahudilerin Balat’ı. 1950’lerden sonra buralara daha çok Anadolu’dan gelenler yerleşti.'),
 dict(t='isyol',h='Tramvayla Eyüp’e',b='Balat’tan yine T5’e bindin. **Haliç sağında**, surlar solunda. Haliç daraldıkça sessizleşir.',arac='metro',km=2.6,ileri='Sonraki durak',semt=11,yol=[[28.9465,41.0337],[28.9437,41.0372],[28.9418,41.0400],[28.9400,41.0428],[28.9385,41.0452],[28.9360,41.0476],[28.9345,41.0498],[28.9335,41.0535]],
  dur=[dict(yer='balat',b='Kapılar kapandı. Pencerenin sağ tarafına geç; deniz o yanda.',sag='Haliç'),
   dict(k=[28.9405,41.0420],t='Köprünün altı',yan=['koc','miniaturk'],b='Üstünden **E-5 ve metrobüs** geçiyor. Karşı kıyı uzun süre tersaneydi. Eski atölyelerden biri Rahmi Koç Müzesi oldu; daha ileride yapıların küçüklerinin dizildiği Miniatürk var.',sag='Hasköy, Rahmi Koç Müzesi'),
   dict(yer='eyup',b='Tramvay burada boşalır. Büyük cami ve türbe; çevresinde oyuncakçı, lokumcu, güvercin. Teleferiğe beş dakika yürürsün.'),
   dict(yer='pierreloti',b='**Teleferikle** üç dakikada tepedesin. Haliç ayağının altında kıvrılıp denize gidiyor. Bugün yürüdüğün iki mahalle sağ kıyıda, ileride.')]),
 gez('Haliç’in iki kıyısı','Güney kıyısı Fatih, kuzey kıyısı Beyoğlu, en dip Eyüpsultan.',41.042,28.947,6.4,'fener balat eyup pierreloti koc miniaturk',
  [('On yaşındaki yeğenin **denizaltının içine** girmek istiyor.','koc','Karşı kıyıda, Hasköy. Haliç vapuru iskelesine yanaşır.','Haliç’in kuzey kıyısı.'),
   ('Akşamüstü, Haliç’i **yukarıdan** görerek çay içeceksin.','pierreloti','Eyüp’ten teleferik; inişte mezarlığın içinden yürüyenler de olur.'),
   ('Bir dizi sahnesi: dik sokak, **renkli cumbalı** evler.','balat','T5 tramvayının Balat durağı, sonra içeri doğru iki sokak.')]),
 B('kartlar','Haliç’in dört köprüsü',
  M('**Eminönü ile Karaköy** arası; denize en yakın köprü. Üstünden araba, yaya ve **T1 tramvayı** geçer. Olta atanlar ve altındaki balıkçılar buradadır. Yürüyerek beş dakika.',41.0205,28.971,4.2,'Galata Köprüsü','tramvay, yaya, araba',kopru='galata',goster='eminonu karakoy'),
  M('**Süleymaniye’nin altı ile Azapkapı** arası; yalnız **M2 metrosu** ve yayalar geçer. Ortasında bir durak var, adı **Haliç**: suyun üstünde inersin. İki uzun direğinden ve kablolarından tanırsın.',41.0225,28.967,4.2,'Metro köprüsü','M2 ve yaya',kopru='metro',goster='suleymaniye karakoy'),
  M('**Unkapanı ile Azapkapı** arası. Asıl adı bu, ama herkes **Unkapanı Köprüsü** der. Arabayla Aksaray’dan Şişhane’ye, Taksim’e çıkanın yolu.',41.0235,28.963,4.8,'Atatürk Köprüsü','Unkapanı Köprüsü, araba',kopru='ataturk',goster='karakoy'),
  M('**Ayvansaray ile Halıcıoğlu** arası; dördünün en içeride, en geniş olanı. **E-5 ve metrobüs** buradan geçer. Tabelada Haliç Köprüsü yazınca bu köprü anlaşılır.',41.038,28.950,7,'Haliç Köprüsü','E-5 ve metrobüs',kopru='halic',yol='e5',goster='balat eyup'),b='Denizden içeriye doğru dört köprü. Her biri başka bir işe yarar.'),
 dict(t='tani',h='Hangi köprüdesin?',tur=[
  dict(b='Taksim’den metroya bindin. Tren tünelden çıktı, **suyun üstünde durdu**. Pencereden Süleymaniye görünüyor.',a=dict(M('',41.0225,28.967,4.6,semt=0,goster='taksim suleymaniye')['a']),o=['Metro köprüsü','Galata Köprüsü','Haliç Köprüsü'],ex='M2’nin **Haliç** durağı köprünün üstünde. İki kıyıya da yürüyerek inebilirsin.',no=['','Oradan metro değil, T1 tramvayı geçer.','Adı durakla aynı, ama oradan E-5 ve metrobüs geçer.']),
  dict(b='Zincirlikuyu’dan **metrobüse** bindin, Topkapı’ya gidiyorsun. Altından su geçti.',a=dict(M('',41.042,28.955,9,yol='e5',semt=0,goster='eyup')['a']),o=['Haliç Köprüsü','Atatürk Köprüsü','1. köprü'],ex='Metrobüs E-5’ten gider; E-5’in Haliç’i geçtiği yer **Haliç Köprüsü**. Boğaz’ı geçmedin, hâlâ Avrupa’dasın.',no=['','Oradan metrobüs geçmez; o, Unkapanı’nın köprüsü.','1. köprü Boğaz’ın üstünde. Zincirlikuyu’dan ters yönde kalır.']),
  dict(b='Taksiyle Aksaray’dan Taksim’e gidiyorsun. Şoför “**Unkapanı’ndan** geçelim” dedi.',a=dict(M('',41.024,28.965,6.6,semt=0,goster='taksim',yaz='Aksaray@28.9510,41.0100')['a']),o=['Atatürk Köprüsü','Galata Köprüsü','Haliç Köprüsü'],ex='Unkapanı Köprüsü, **Atatürk Köprüsü’nün** halk arasındaki adı.',no=['','Galata Köprüsü Eminönü’nde; yolu uzatır.','O, E-5’in köprüsü; çok daha içeride.'])]),
 B('zaman','Haliç’in dört hayatı',
  M('**Liman.** Rüzgârdan korunan derin su. Roma ve Bizans gemileri buraya sığınır; savaşta ağzına **zincir** gerilir, girişi kapanırdı.',41.03,28.965,7,'1453 öncesi',eski=2,yaz='zincir@28.98,41.0195'),
  M('**Tersane.** Osmanlı donanması kuzey kıyıda, Kasımpaşa’da yapıldı. Güney kıyıda Fener ve Balat’ın iskeleleri, depoları vardı.',41.035,28.958,6,'1500’ler',eski=2,goster='fener balat',yaz='Tersane@28.963,41.034'),
  M('**Fabrikalar.** Kıyıya mezbaha, boyahane, deri ve makine atölyeleri dizildi. Atık doğrudan suya aktı; Haliç yıllarca **kokusuyla** anıldı.',41.045,28.948,8,'1950’ler',eski=1,goster='eyup balat',yaz='fabrikalar@28.944,41.058'),
  M('**Park ve müze.** 1980’lerde kıyıdaki atölyeler kaldırıldı, sonra dip çamuru temizlendi. Kalan yapıların kimi müze oldu; suda kürekçiler var.',41.045,28.948,8,'Bugün',eski=0,goster='koc miniaturk pierreloti balat')),
 koy('Haliç, yazısız',41.035,28.96,9,0.8,dict(yer='balat',ex='Güney kıyısı, Fener’in batısı.'),dict(yer='eyup',ex='Haliç’in dibi.'),dict(yer='koc',b='**Rahmi Koç Müzesi** nerede?',ex='Kuzey kıyısı, Hasköy.')),tag='İzle')

# ═════════ 3. Boğaz ve yeni merkez
besiktas=D('besiktas','Beşiktaş ve Dolmabahçe',8,
 gez('Meydandan başla','**Beşiktaş Meydanı** ortada. Sahil boyunca güneye Dolmabahçe, kuzeye Ortaköy. Yokuş yukarı Akaretler.',41.0440,29.0095,3.5,'besiktas carsi akaretler dolmabahce tupras yildiz ciragan ortakoy kumpir',
  [('Vapurdan indin. Arkadaşın “**kartalın** altındayım” yazdı.','carsi','Beşiktaş kulübünün simgesi kartal; heykeli çarşının ortasında, meydandan üç dakika.','Meydanın hemen arkası.'),
   ('Maç günü. Sarayın karşısındaki **statta** kapılar açılıyor.','tupras','Dolmabahçe ile Taksim yokuşu arasında. Kabataş’tan yürünür.'),
   ('Köprü başının üstünde, küçük cami önünde, elinde **içi dolu patates**.','kumpir','Ortaköy büfeleri. Meydan ile büfeler arası bir dakika.','1. köprünün ayağı.'),
   ('Sabah koşusu için **ağaçlık, yokuşlu** bir yer istiyorsun, araba olmasın.','yildiz','Beşiktaş ile Ortaköy arasındaki koru.')]),
 A('Bir saray neden tam burada?',
  M('Dolmabahçe’nin yeri bir zamanlar **koydu**; gemiler sığınırdı. 1600’lerde dolduruldu, bahçe yapıldı. Adı da bu: dolma bahçe.',41.0395,28.999,2.4,sec='dolmabahce',goster='dolmabahce tupras besiktas'),
  M('1800’lerin ortasında Osmanlı, Avrupa başkentleri gibi bir saray istedi. Topkapı’nın alçak avluları yerine denize bakan **600 metrelik** tek cephe. 1856’da taşındılar.',41.028,28.994,6,sec='dolmabahce',goster='topkapi dolmabahce'),
  M('Saray taşınınca şehir de taşındı. Görevliler için **Akaretler**, sonra Nişantaşı konakları, Yıldız ve Çırağan sarayları. Beşiktaş böyle kalabalıklaştı.',41.046,29.005,4,goster='dolmabahce akaretler nisantasi yildiz ciragan'),
  M('Cumhuriyetle saray Meclis’e geçti. Atatürk İstanbul’a geldiğinde burada çalıştı; 10 Kasım 1938’de, **9.05’te** burada öldü. Bugün müze.',41.0395,28.999,1.8,sec='dolmabahce',goster='dolmabahce')),
 B('kartlar','Altı meydan, altı huy',
  M('**İskelenin** meydanı. İnsanlar buradan geçer, beklemez. Vapur, otobüs, minibüs. Buluşma yeri meydan değil, arkadaki kartal heykelidir.',41.0425,29.006,1.8,'Beşiktaş','geçiş yeri',g='besiktas',goster='besiktas carsi akaretler'),
  M('**Törenin ve gösterinin** meydanı. Ortasında 1928’de dikilen Cumhuriyet Anıtı; buluşma yeri de orası. Altında metro, yanında İstiklal, doğusunda AKM. Fotoğraf 1960’lardan: araçlar ortada dönüyordu; bugün yol yerin altında.',41.0368,28.9855,1.6,'Taksim','anıt ve metro',g='x-taksim60',goster='taksim akm islak'),
  M('**Vapurun** meydanı. İnen herkes ya çarşıya girer ya Boğa’ya yürür. Rıhtımda gün batımı bedava.',40.991,29.026,1.8,'Kadıköy','rıhtım',g='kadikoy',goster='kadikoy boga ciya'),
  M('**Tarihin** meydanı. Roma hipodromunun yerinde. Bir yanında Ayasofya, bir yanında Sultanahmet Camii. Ortadaki dikilitaş Mısır’dan getirildi, 390’da buraya dikildi; **3.500 yaşında**.',41.007,28.977,1.6,'Sultanahmet','eski hipodrom',g='sultanahmet',goster='sultanahmet ayasofya maviCami yerebatan'),
  M('**Aktarmanın** meydanı. Marmaray’dan çık, vapura bin, minibüse geç. Kıyıdan beş dakika yürüyünce Kız Kulesi açılır.',41.025,29.011,2.2,'Üsküdar','aktarma',g='uskudar',goster='uskudar kizkulesi'),
  M('**Alışverişin** meydanı. Güvercinler, simitçiler, Mısır Çarşısı’nın kapısı, bayram öncesi iğne atsan yere düşmez.',41.0172,28.9718,1.5,'Eminönü','pazar',g='eminonu',goster='eminonu misircarsisi balikekmek kurukahveci'),b='Aynı kelime, altı ayrı iş. Hangisinde ne yapılır?'),
 S('Beşiktaş’tan Ortaköy’e gideceksin. Cumartesi öğleden sonra, trafik durmuş. En akıllıca?',['Sahilden yürümek','Taksi çevirmek','Metroya binmek'],'İki kilometre, yaklaşık 25 dakika; yolda Çırağan ve Yıldız var. Beşiktaş–Ortaköy arasında **metro yok**, taksi de otobüsle aynı yolda bekler.'),
 koy('Beşiktaş, yazısız',41.0445,29.009,4.6,0.4,dict(yer='dolmabahce',ex='Meydanın güneyi, kıyı.'),dict(yer='ortakoy',ex='1. köprünün Avrupa ayağı.'),dict(yer='akaretler',ex='Meydandan yukarı, Nişantaşı’na doğru.')),tag='Yap')

bogaz=D('bogaz','Boğaz vapuru',9,
 dict(t='isyol',h='Eminönü’nden Kavak’a',b='Uzun Boğaz turu. Kuzeye gidiyorsun: **Avrupa solunda, Anadolu sağında**. Dönüşte tersi.',arac='vapur',km=6,ileri='Kuzeye devam',semt=9,
  yol=[[28.9745,41.0190],[28.982,41.0205],[28.993,41.0262],[29.001,41.0330],[29.0085,41.0400],[29.021,41.0425],[29.032,41.0435],[29.0395,41.0500],[29.0465,41.0605],[29.0500,41.0700],[29.0565,41.0785],[29.0610,41.0845],[29.0620,41.0920],[29.0600,41.0985],[29.0605,41.1060],[29.0660,41.1130],[29.0765,41.1205],[29.0760,41.1290],[29.0680,41.1400],[29.0640,41.1510],[29.0655,41.1600],[29.0735,41.1690],[29.0850,41.1745]],
  dur=[dict(yer='eminonu',b='Vapur Haliç’in ağzından çıkıyor. Çayını al, dışarı otur. Simidi **martılarla** paylaşacaksın.',sol='Karaköy ve Galata Kulesi',sag='Topkapı Sarayı'),
   dict(k=[29.0,41.0345],t='Kız Kulesi açığı',g='ist-kizkulesi',yan=['kizkulesi','dolmabahce','uskudar'],b='Boğaz’a girdin. Bir yanda padişahların son sarayı, öbür yanda denizin ortasında küçük kule.',sol='Dolmabahçe Sarayı’nın beyaz cephesi',sag='Üsküdar ve Kız Kulesi (biraz arkanda)'),
   dict(yer='ortakoy',yan=['beylerbeyi'],b='Tepende **1. köprü**. Altından geçerken başını kaldır: 64 metre yukarıda metrobüsler gidiyor.',sol='Ortaköy ve kıyıdaki küçük cami',sag='Beylerbeyi Sarayı, tam ayağın dibinde'),
   dict(yer='arnavutkoy',yan=['cengelkoy'],b='Kıyıda dizili ahşap evler: **yalı**, yani doğrudan su kıyısındaki konak. Bir zamanlar yazlıktı. Burada akıntı çok güçlüdür.',sol='Arnavutköy’ün ahşap cepheleri',sag='Çengelköy, çınar altı çay bahçesi'),
   dict(yer='bebek',b='Koyda demirli tekneler. Kıyıda yürüyenleri görürsün; hafta sonu burası **şehrin koşu parkuru**.',sol='Bebek Parkı',sag='Kandilli tepesi'),
   dict(yer='rumelihisari',yan=['anadoluhisari'],b='Boğaz’ın **en dar** yeri: 700 metre kadar. İki yakada iki kale; Karadeniz’den gelen gemiyi durdurmak için. Hemen ardında 2. köprü.',sol='Rumeli Hisarı, 1452',sag='Anadolu Hisarı, 1390’lar'),
   dict(yer='kanlicayogurt',t='Kanlıca',g='ist-x-yali',yan=['emirgan'],b='Vapur yanaşınca **yoğurt** satılır, üstüne pudra şekeri dökülür. Tepede Osmanlı’nın Mısır valisinin köşkü, Hıdiv Kasrı.',sol='Emirgan Korusu, nisanda lale',sag='Kanlıca iskelesi'),
   dict(k=[29.068,41.140],t='Tarabya açığı',yan=[],b='Kıyı genişledi. Buralar eskiden yabancı **elçiliklerin** yazlıklarıydı: serin rüzgâr, sıtmadan uzak hava.',sol='Yeniköy, Tarabya koyu',sag='Beykoz, arkası orman'),
   dict(yer='sariyer',b='Son büyük Avrupa durağı. Balıkçı tekneleri, börekçiler. Arkasındaki orman şehrin en büyük yeşili: **Belgrad Ormanı**.',sol='Sarıyer limanı',sag='Karşı kıyıda orman'),
   dict(yer='anadolukavagi',b='Son durak. Midye tava ye, **Yoros Kalesi’ne** çık: 3. köprü ve Karadeniz önünde. Vapurun dönüş saatini inmeden öğren; akşam tek sefer olabilir.')]),
 dict(t='tani',h='Kıyıyı tanı',tur=[
  dict(b='Vapurla kuzeye gidiyorsun. Sağ kıyıda, **köprünün ayağının dibinde** beyaz bir saray duruyor.',a=M('',41.0445,29.034,3.6,yol='e5')['a'],o=['Beylerbeyi Sarayı','Dolmabahçe Sarayı','Çırağan Sarayı'],ex='Kuzeye giderken sağ kıyı Anadolu’dur. Oradaki saray **Beylerbeyi**; diğer ikisi solda, Avrupa’da.',no=['','Dolmabahçe Avrupa kıyısında, köprüden önce.','Çırağan da Avrupa kıyısında.']),
  dict(b='Dönüş yolundasın, **güneye** gidiyorsun. Sağ tarafında hangi yaka var?',a=M('',41.09,29.055,12,sade=1)['a'],o=['Avrupa','Anadolu','İkisi de değil'],ex='Yön dönünce kıyılar da yer değiştirir. Boğaz’da “sağ kıyı” demek yerine **Avrupa kıyısı** demek bu yüzden daha güvenli.',no=['','Gidişte öyleydi. Şimdi yüzün güneye dönük.','Sağında mutlaka bir kıyı var.'])]),
 koy('Boğaz’ın incileri',41.075,29.05,16,1.2,dict(yer='bebek',ex='İki köprünün arası, Avrupa.'),dict(yer='cengelkoy',ex='1. köprünün kuzeyi, Anadolu.'),dict(yer='rumelihisari',ex='En dar yer, 2. köprünün hemen güneyi.'),dict(yer='kanlicayogurt',b='**Kanlıca** nerede?',ex='2. köprünün kuzeyi, Anadolu.'),dict(yer='emirgan',b='**Emirgan** nerede?',ex='Kanlıca’nın karşısı.'),sade=1),
 S('Misafirin Boğaz’ı görmek istiyor ama yalnız **iki saatiniz** var. Kavak turu bütün günü alır. Ne yaparsınız?',['Kısa Boğaz turuna bineriz','Uzun turun yarısında ineriz','Köprüye yürüyerek çıkarız'],'Kısa tur 2. köprünün oralardan **döner**, iki saat kadar sürer. Köprüler yayaya kapalıdır; uzun turda iskelede inersen sonraki vapuru saatlerce bekleyebilirsin.'),tag='İzle')

eksen=D('eksen','Yeşil hattın üstü',8,
 dict(t='isyol',h='M2 ile şehrin altından',b='**M2**, yeşil metro: eski şehirden gökdelenlere. 16 durağından en çok inilen 11’i; her birinde “yukarı çıksam ne var?” sorusunun cevabı.',arac='metro',km=5,ileri='Sonraki durak',semt=5,hy='M2',
  dur=[dict(yer='yenikapi',b='Marmaray’la Anadolu’dan gelen burada M2’ye geçer. Kazıda bulunan **8.500 yıllık** ayak izleri şehrin tarihini binlerce yıl geriye götürdü.'),
   dict(k=[28.9598,41.0125],t='Vezneciler',yan=['suleymaniye','beyazit'],b='Yukarı çıkınca üniversite. **Süleymaniye**, Vefa Bozacısı ve Kapalıçarşı yürüme uzaklığında.'),
   dict(k=[28.9665,41.0229],t='Haliç',b='Durak **köprünün üstünde**. Kapılar açılınca iki yanında deniz. Eski şehirden Beyoğlu’na geçtin.'),
   dict(k=[28.9728,41.0283],t='Şişhane',yan=['galatakulesi'],b='İstiklal’in **güney ucu** ve Galata Kulesi. İstiklal’i baştan sona yürümek istiyorsan burada ya da Taksim’de in.'),
   dict(yer='taksim',b='En kalabalık duraklardan. Sokağa çıkmadan, istasyonun içinden **F1 füniküler** tabelasını izle: kabloyla çekilen, yokuş için yapılmış kısa tren. 2,5 dakikada kıyıya, **Kabataş’a** iner; orada T1 tramvayı ve vapurlar var.'),
   dict(k=[28.9875,41.0525],t='Osmanbey',yan=['nisantasi','bomonti'],b='Doğu çıkışı **Nişantaşı**: vitrinler. Batı çıkışı Bomonti: konser ve kahve.'),
   dict(yer='mecidiyekoy',yan=['cevahir'],b='Adı Şişli-Mecidiyeköy. **Cevahir** doğrudan çıkışta. Metrobüse ve M7’ye aktarma; akşam altıda merdivende sıra olur.'),
   dict(k=[29.0085,41.0672],t='Gayrettepe',yan=['zorlu'],b='Tünelle **Zorlu Center’a** ve metrobüsün Zincirlikuyu durağına. İstanbul Havalimanı metrosu M11 de burada başlar.'),
   dict(yer='levent',yan=['kanyon'],b='**Kanyon** ve Metrocity doğrudan çıkışta. M6 buradan Etiler’e gider.'),
   dict(yer='maslak',b='Durağın adı İTÜ-Ayazağa: teknik üniversite ve **Maslak** kuleleri. İstinyePark’a da en yakın durak.'),
   dict(k=[29.0275,41.1405],t='Hacıosman',yan=['sariyer'],b='Son durak. Sarıyer ve Tarabya’ya inen **otobüsler** kapıda bekler.')]),
 gez('Üç iş merkezi, bir vitrin','Büyükdere Caddesi boyunca güneyden kuzeye.',41.083,29.005,9,'nisantasi bomonti mecidiyekoy levent etiler maslak',
  [('Vitrin bakacak, sonra bir pastanede oturacaksınız. Ofis kulesi **görmek istemiyorsun**.','nisantasi','Alçak apartmanlar, geniş kaldırım, mağaza. Kuleler kuzeyde kaldı.'),
   ('Mülakat adresi: “**İTÜ-Ayazağa** durağından yürüyün”.','maslak','Sarıyer ilçesi, kuzeydeki kuleler.'),
   ('Konser alanı **eski bira fabrikası**.','bomonti','Osmanbey’den batıya, yürüyerek.')]),
 A('Neden hepsi bu caddede?',
  M('Bir şirket iki şey ister: çalışanı kolay gelsin, müşterisi yakın olsun. Eskiden ikisi de **Karaköy’deydi**: banka, liman, borsa.',41.03,28.985,6,goster='karakoy taksim'),
  M('1973’te 1. köprü açıldı. Köprünün Avrupa ayağı bu sırta bağlanıyor. Artık iki yakanın ortası **Zincirlikuyu** idi. Bankalar kuzeye taşındı.',41.055,29.005,11,goster='karakoy mecidiyekoy levent',yol='e5'),
  M('1988’de TEM ve 2. köprü, 2000’de metro geldi. Cadde bu kez Maslak’a uzadı. Kuleler tek tek değil, **ulaşımın peşinden** dizildi.',41.08,29.01,13,goster='levent maslak',yol='e5 tem',hat='M2')),
 S('Aynı gün içinde Süleymaniye’yi, İstiklal’i ve Kanyon’u görmek istiyorsun. Arabasız nasıl?',['Hepsi M2’nin üstünde','Üç ayrı hat gerekir','Vapur ve tramvayla'],'Vezneciler, Taksim (ya da Şişhane), Levent: üçü de **aynı yeşil hatta**.'),tag='İzle')

avm=D('avm','AVM’ler nerede?',8,
 gez('On yedi AVM','AVM, alışveriş merkezi. Dikkat et: neredeyse hepsi **E-5, TEM** ya da bir metro durağının kıyısında.',41.035,28.985,46,'cevahir zorlu kanyon akmerkez istinyepark vadistanbul akasya emaar nautilus hilltown buyaka viaport mall forum marmaraforum galleria marmarapark',
  [('Kadıköy’desin, yağmur yağıyor. **Marmaray’dan çıkmadan**, durağın üstünde bir AVM istiyorsun.','nautilus','Ayrılık Çeşmesi durağına bitişik. Akasya da yakın ama bir kısa yolculuk ister.','Kadıköy’ün hemen kuzeydoğusu.'),
   ('Acıbadem’desin. Bağlı olduğu ilçe Üsküdar, ama herkes “Kadıköy’de” sanıyor.','akasya','E-5’in kıyısı, metronun Ünalan durağından on dakika.','Tepe Nautilus’un doğusu.'),
   ('Bir **müzikale** bilet aldın. Salon bir AVM’nin içinde, Zincirlikuyu metrobüs durağının dibinde.','zorlu','Zorlu PSM. Metro ve metrobüs tünelle bağlı.'),
   ('Lüks markaların **açık caddesi** olan, İstinye’nin üst tarafındaki AVM.','istinyepark','Adında İstinye var ama deniz kıyısında değil, Maslak’a yakın sırtta.','Levent’in kuzeyi.'),
   ('Uçağın Sabiha Gökçen’den, üç saatin var, **indirimli** mağaza arıyorsun.','viaport','Havalimanının yanı başı, Kurtköy.','Anadolu’nun doğu ucu.'),
   ('Basın Ekspres’ten kuzeye çıktın, TEM’i geçtin, önünde **lunaparklı** dev bir AVM.','mall','Başakşehir ilçesi. Adındaki “Mall” İngilizce AVM demek.')],yol='e5 tem',enaz=12),
 B('zaman','Galleria’dan bugüne',
  M('Türkiye’nin **ilk AVM’si** Ataköy’de, deniz kıyısında. Ortasında buz pisti. İnsanlar alışverişe değil, gezmeye geldi. O yıllarda ithal mal yeni serbest kalmıştı.',40.98,28.9,20,'1988',goster='galleria',yol='e5'),
  M('Akmerkez Etiler’de, Capitol Altunizade’de açıldı. AVM artık **varlıklı mahallenin** içindeydi. Yerini araba belirliyordu.',41.04,28.98,26,'1993',goster='galleria akmerkez',yaz='Capitol@29.0435,41.021',yol='e5'),
  M('Metro 2000’de gelmişti. Cevahir, Kanyon ve Metrocity durağın **üstüne** kuruldu. Arabasız gelen kazandı.',41.06,29.0,18,'2005',goster='cevahir kanyon akmerkez istinyepark',hat='M2',yol='e5'),
  M('Zorlu, Akasya, Mall of İstanbul. Artık yalnız mağaza değil; yanında **ev, ofis, sahne**. AVM bir mahalle gibi satılıyor.',41.03,28.96,40,'2013',goster='zorlu akasya mall forum marmaraforum',yol='e5 tem'),
  M('Yüzden fazla AVM var. Eskilerin bir bölümü boşaldı; ayakta kalanlar ya durağın üstünde ya da **içinde başka bir şey** olanlar: sahne, akvaryum, açık hava.',41.03,28.98,52,'Bugün',goster='zorlu akasya mall kanyon istinyepark vadistanbul emaar',yol='e5 tem',hat='M2 M4 MR')),
 dict(t='iskoy',h='AVM’yi yerine koy',en=41.03,boy=28.99,km=40,tol=3,yol='e5 tem',tur=[dict(yer='istinyepark',ex='2. köprünün batısı, TEM’in kuzeyi.'),dict(yer='akasya',ex='Kadıköy’ün doğusu, E-5’in tam kıvrımı.'),dict(yer='mall',ex='Batıda, TEM ile Basın Ekspres’in ucu.'),dict(yer='cevahir',ex='Taksim ile Levent arasında, E-5’in altı.')]),
 dict(t='isgit',h='AVM’ye arabasız',tur=[dict(saat='Cumartesi 16.00',b='Kadıköy’desin, **Zorlu Center’a** gideceksin. Otopark kuyruğu caddeye taşmış. Zorlu’nun durağı **Gayrettepe**.',bas='kadikoy',son='gayret',araba=60,ex='Metrobüs de olur, yeşil metro da. İkisi de seni **tünelle** AVM’nin içine bırakır.',ip='Metrobüsün Zincirlikuyu durağı da buraya bağlı.')]),tag='Öğren')

# ═════════ 4. Anadolu yakası ve uçlar
kadikoy=D('kadikoy','Kadıköy ve Moda',8,
 soh('Kadıköy’de buluşalım','Ece','Kadıköylü, seni gezdirecek',
  (['Vapurdan in, düz yürü. **Boğa’da** buluşuruz.'],('Boğa ne, lokanta mı?','Haha, heykel! Altıyol’da, tam kavşakta. Telefonuna “Boğa Heykeli” yaz, gelir.','Kadıköy’de bütün buluşmalar oradadır.',1),('Tamam, geliyorum.','Güzel. Kaybolursan “Altıyol” diye sor.','Altıyol, altı caddenin birleştiği kavşak.',1)),
  (['Geldin! Aç mısın? Çarşıya dalalım mı?'],('Dalalım. Ne yenir?','Midye, turşu suyu, sonra Güneydoğu yemekleri. Balıkçıların arasından geçeceğiz.','**Kadıköy Çarşısı** iskeleyle Boğa arasında.',1),('Önce deniz görsem?','O zaman Moda’ya yürürüz, çarşı dönüşte.','Moda, çarşının güneyindeki burun; 15 dakika.',1)),
  (['Moda’dayız. Bak, karşıda minareler görünüyor. Neresi orası?'],('Eski şehir, Sultanahmet.','Aynen. Güneş tam arkasında batacak, bekle.','Moda batıya bakar. Gün batımı bu yüzden **burada** izlenir.',1),('Üsküdar olmalı.','Yok, Üsküdar bizim yakada, arkamızda kalıyor. Orası **Sultanahmet**.','Denizin karşısı Avrupa yakası: yarımadanın ucu.',0)),
  (['Son vapuru kaçırırsan ne yaparsın?'],('Marmaray ya da metrobüsle dönerim.','İşte şimdi İstanbullu oldun.','Metrobüs **gece de** çalışır; Söğütlüçeşme’den kalkar.',1),('Köprüden yürürüm.','Köprü yayaya kapalı! Metrobüs var, gece de çalışır.','Köprülerden **yürüyerek geçilmez**.',0))),
 gez('Kadıköy’ün içi','İskeleden Moda burnuna yürüyerek 15–20 dakika. Hepsi **Kadıköy ilçesi**.',40.9895,29.0300,3.8,'kadikoy ciya boga bahariye moda dondurma yeldegirmeni haydarpasa gazhane saracoglu',
  [('**Duvar resimlerini** görmeye geldin.','yeldegirmeni','İskelenin kuzeyi. Resimler apartmanların yan duvarlarında.','İskele ile gar arası.'),
   ('Opera izleyeceksin, ama Avrupa yakasına **geçmek istemiyorsun**.','bahariye','Süreyya Operası Bahariye Caddesi’nde.','Boğa’dan güneye giden yaya caddesi.'),
   ('Eski filmlerdeki **merdivenli büyük gar**.','haydarpasa','İçeriden tren kalkmasa da yapısı duruyor; vapurdan da görünür.'),
   ('Fenerbahçe **maçına** bilet aldın. Fenerbahçe semtine mi gidersin?','saracoglu','Stat, Bağdat Caddesi’nin başında; Söğütlüçeşme durağından beş dakika.')]),
 S('“Kadıköy’e metroyla geldim” diyen biriyle “Marmaray’la geldim” diyen biri aynı yerde inmez. Neden?',['Marmaray iskeleden geçmez','Marmaray yalnız gece çalışır','Metro Üsküdar’da biter'],'M4 iskelenin dibinde biter. Marmaray’ın en yakın durakları **Ayrılık Çeşmesi** ve **Söğütlüçeşme**; ikisinden de iskeleye 15–20 dakika yürünür.'),
 koy('Kadıköy, yazısız',40.989,29.030,4.5,0.4,dict(yer='boga',ex='İskelenin doğusu, kavşak.'),dict(yer='moda',ex='Güneydeki burun.'),dict(yer='haydarpasa',b='**Haydarpaşa Garı** nerede?',ex='İskelenin kuzeyi, su kıyısı.'),dict(yer='saracoglu',b='**Şükrü Saracoğlu Stadyumu** nerede?',ex='Doğuda, Bağdat Caddesi’nin başı.')),tag='Yap')

bagdat=D('bagdat','Bağdat Caddesi',8,
 dict(t='isyol',h='Cadde boyunca',b='Kadıköylüler yalnız “**Cadde**” der. Altı kilometre; denize paralel. Kızıltoprak’tan Bostancı’ya gidiyorsun: **deniz hep sağında**.',arac='yuru',km=3.2,ileri='Yürü',
  yol=[[29.0374,40.9886],[29.0394,40.9846],[29.0428,40.9803],[29.048,40.9772],[29.0552,40.974],[29.0627,40.97],[29.069,40.9665],[29.0765,40.9624],[29.0833,40.9591],[29.0898,40.956],[29.0952,40.9534]],
  dur=[dict(yer='saracoglu',b='Cadde **stadın** önünde başlar. Buraya Kızıltoprak denir. Adı, Bağdat’a giden eski ordu ve kervan yolundan.'),
   dict(yer='feneryolu',yan=['fenerbahce'],b='Mahallenin adı, buradan denize inen yoldan: **fenerin yolu**. Sağa sapıp yirmi dakika yürürsen Fenerbahçe burnu, parkı ve marinası.',sag='Kalamış, Fenerbahçe'),
   dict(k=[29.0515,40.9755],t='Selamiçeşme',b='Ulu çınarlar ve **Özgürlük Parkı**. Caddenin konut bölümü; mağaza az, apartman bahçesi çok.',sol='Özgürlük Parkı'),
   dict(yer='goztepepark',b='Çiftehavuzlar’dan sonra sağda büyük park. **Göztepe** semti ise caddenin arkasında, içeride kalır.',sag='gül bahçesi, sonra deniz'),
   dict(yer='caddebostan',b='Burada **sahile in**. Bisiklet yolu, çim, plaj; yaz akşamı bütün mahalle çimlerdedir. Caddebostan Kültür Merkezi de bu durakta.',sag='sahil yolu, plaj'),
   dict(k=[29.0765,40.9624],t='Şaşkınbakkal',b='Adını, rivayete göre, ıssız yola dükkân açan ve “**şaşkın**” diye takılınan bir bakkaldan aldı. Bugün caddenin en kalabalık yeri.'),
   dict(yer='suadiye',b='Vitrinlerin en yoğun yeri. Bayramlarda ve şampiyonlukta araçlar buraya akar. Eskiden caddede arabayla **tur atmak** başlı başına eğlenceydi.'),
   dict(yer='bostanci',b='Kadıköy ilçesinin sonu. İskelesinden **Adalar’a** en kısa vapur; Marmaray ve M8 metrosu burada.')]),
 A('Bir caddenin üç şeridi',
  M('Bu kıyıda üç yol yan yana gider. En içte **E-5**, ortada minibüslerin geçtiği cadde, denize yakın olanı **Bağdat Caddesi**. En dışta sahil yolu.',40.967,29.065,8,yol='e5',cad='bagdat',goster='feneryolu caddebostan bostanci'),
  M('**Marmaray** da bu şeride paralel: Feneryolu, Göztepe, Erenköy, Suadiye, Bostancı. Hangi durakta inersen in, denize doğru 5–15 dakika yürüyünce caddeye çıkarsın.',40.967,29.065,8,hat='MR',cad='bagdat',goster='feneryolu suadiye bostanci'),
  M('Trafik caddede **tek yön**: Bostancı’dan Kızıltoprak’a. Karşı yöne giden sahil yolunu ya da minibüs caddesini kullanır. Taksici seni “ters” götürüyorsa sebebi bu.',40.967,29.065,8,cad='bagdat',goster='saracoglu bostanci')),
 koy('Cadde’de yerini bul',40.968,29.066,8,0.7,dict(yer='caddebostan',ex='Caddenin ortası, kıyı.'),dict(yer='fenerbahce',ex='Denize uzanan burun.'),dict(yer='suadiye',ex='Doğuya doğru, Bostancı’dan önce.'),dict(yer='feneryolu',ex='Caddenin başına yakın.')),
 S('Emlakçı “Feneryolu’nda, denize yakın” diyor. Feneryolu denize gerçekten bitişik mi?',['Hayır, arada Kalamış ve Fenerbahçe var','Evet, plajı da var','Evet, vapur iskelesi orada'],'Feneryolu caddenin iki yanında kalan bir mahalle. Denize inmek için **15–20 dakika** yürürsün.'),
 S('Avrupa yakasından Caddebostan sahiline geleceksin. En rahatı?',['Marmaray ile Göztepe ya da Erenköy','Vapurla Üsküdar, sonra yürüyüş','Metrobüsle Zincirlikuyu'],'Marmaray’dan sonra 15–20 dakika yürüyüş. M12 metrosunun **60. Yıl Parkı** durağı daha da yakın; ona Ataşehir ya da Yenisahra tarafından binilir.'),tag='İzle')

uskudar=D('uskudar','Üsküdar, Çamlıca, Ataşehir',8,
 gez('Üç kat Anadolu','Kıyıda eski semtler, sırtta tepe, arkada **plazalar**. Kıyıdan içeri doğru aç.',41.022,29.058,12,'uskudar kizkulesi kuzguncuk beylerbeyi cengelkoy camlica akasya emaar atasehir finans ulker',
  [('Şehre ilk kez gelen dayına iki yakayı **aynı anda** göstereceksin.','camlica','Şehrin en yüksek tepelerinden; açık havada Adalar’a kadar görünür.','Sırtın üstü.'),
   ('Bankacı arkadaşın geçen yıl Levent’ten **karşıya taşındı**: Merkez Bankası’nın yanındayım, diyor.','finans','Ümraniye ilçesinde, ama Ataşehir sınırında. M12’nin durağı var.','Ataşehir’in kuzeyi.'),
   ('Küçük bir cadde, renkli evler, ortada **mahallelinin ektiği bostan**.','kuzguncuk','Üsküdar’dan otobüsle beş dakika.','Üsküdar ile 1. köprü arası.')],enaz=8),
 B('oku','Bir semt neden sessiz kalır?',
  M('Üsküdar’dan beş dakika uzakta, 1. köprünün dibinde bir semt var: **Kuzguncuk**. Bir ana cadde, iki sıra ağaç, yanlarda renkli ahşap evler. İçinden geçen hiçbir büyük yol yok; insan ancak oraya gitmek isterse gider.',41.034,29.03,4,goster='uskudar kuzguncuk beylerbeyi'),
  dict(t='Ahşap sokaklar',g='ist-x-kuzev',b='Yüzyıl önce burada Yahudi, Rum, Ermeni ve Müslüman aileler yan yana yaşardı. Çoğu aile zamanla taşındı. **Bitişik ahşap evler** kaldı: iki üç katlı, çıkmalı, her biri ayrı renkte. Dar parselde ışık alabilmek için üst kat sokağa taşar.'),
  dict(t='Bostan',g='ist-kuzguncuk',b='Semtin ortasındaki yeşillik eskiden bir ailenin sebze bahçesiydi. Yıllar içinde buraya bina yapılması birkaç kez gündeme geldi. Mahalleli toplandı, ağaç dikti, başvurdu; sonunda bostan **bostan olarak** kaldı. Bugün parsel parsel ekiliyor.'),
  dict(t='Bugün',b='Dizilere sokak oldu, kahveler açıldı. Hafta sonu kalabalık, salı sabahı sessiz. Buraya gelirsen caddeyi yukarı yürü, bostanda dur, sonra kıyıya in: 1. köprü tam tepende.')),
 dict(t='tani',h='Neresi olduğunu çıkar',tur=[
  dict(b='Arkadaşın yazıyor: “Kıyıda, dev bir **çınarın** altındayım. Çay söyledim, börek yanımda. Tepemde köprü yok ama solda uzakta görünüyor.” Anadolu yakasında.',a=M('',41.045,29.045,6,sade=1,goster='uskudar beylerbeyi')['a'],o=['Çengelköy','Kadıköy','Çamlıca'],ex='Kıyı, çınar, dışarıdan getirilen börek: **Çengelköy** çınaraltı.',no=['','Kadıköy Boğaz’da değil; köprü görünmez.','Çamlıca kıyıda değil, tepede.']),
  dict(b='“Ofis kulelerinin arasındayım, öğle arası, deniz yok. Metro durağının adı **benim iş yerimin** adı gibi.” Anadolu yakasında.',a=M('',41.0,29.09,9,sade=1,goster='kadikoy')['a'],o=['Finans Merkezi','Levent','Üsküdar'],ex='M12 metrosunda **Finans Merkezi** diye bir durak var. Levent Avrupa yakasında.',no=['','Levent Avrupa’da.','Üsküdar’da deniz var, kule yok.'])]),
 koy('Anadolu, yazısız',41.02,29.06,15,1.3,dict(yer='camlica',b='**Çamlıca Tepesi** nerede?',ex='Üsküdar’ın doğusu, sırt.'),dict(yer='atasehir',ex='Kadıköy’ün doğusu, içeride.'),dict(yer='kuzguncuk',ex='Üsküdar ile 1. köprü arası.')),tag='Yap')

bati=D('bati','Batı: Bakırköy’den Beylikdüzü’ne',8,
 A('Havalimanı taşınınca',
  M('Şehrin batısı uzun süre **Atatürk Havalimanı’na** göre kuruldu. Otel, kargo, fuar, gazete: hepsi Yeşilköy ile Basın Ekspres çevresine dizildi.',41.0,28.83,17,goster='yesilkoy fuar gunesli bakirkoy',yol='e5 basin'),
  M('2019’da bir gecede taşındı. Yeni **İstanbul Havalimanı** kuzeyde, Karadeniz’e yakın. Eskisi tarifeli yolcu uçuşuna kapandı; alanın bir bölümü parka çevriliyor.',41.11,28.85,64,goster='havalimani yesilkoy taksim',yol='e5 tem'),
  M('Yani biri “havalimanındayım” derse sor: **hangisi?** Avrupa’da İstanbul Havalimanı (bilette IST), Anadolu’da Sabiha Gökçen (bilette SAW).',41.09,29.0,84,goster='havalimani sabiha',yol='e5 tem'),
  M('İki havalimanı da metroya bağlı. İstanbul Havalimanı: **M11**, Gayrettepe ya da Halkalı’dan. Sabiha Gökçen: **M4**, Kadıköy’den.',41.09,29.0,84,goster='havalimani sabiha kadikoy',hat='M11 M4')),
 gez('Sahilden sitelere','Marmara kıyısından batıya. Her adımda binalar **yenileşir**.',41.0,28.79,30,'zeytinburnu marmaraforum bakirkoy capacity galleria atakoy yesilkoy florya aqua gunesli mall fuar beylikduzu marmarapark tuyap',
  [('Yazlık bir öğleden sonra: **plaj, akvaryum**, Atatürk’ün denizin üstündeki köşkü.','florya','Marmaray’la gelinir. Aqua Florya da bu sahilde.','Eski havalimanının batısı.'),
   ('**Kitap fuarı** biletinde “TÜYAP” yazıyor.','tuyap','Şehrin batı ucu. Metrobüsün son durağı.','Beylikdüzü’nün ötesi.'),
   ('Balık yiyip ahşap evlerin arasında yürüyeceksin. Eski havalimanının **bitişiği**.','yesilkoy','Uçak sesi kesildiğinden beri daha da sakin.'),
   ('Adres: “**5. Kısım**, B blok”.','atakoy','Kısım kısım kurulan mahalle. Bakırköy ilçesi.')],enaz=10,yol='e5 basin'),
 S('Uçuşun 09.00’da, biletinde **SAW** yazıyor. Taksici soruyor: “Hangi havalimanı?”',['Sabiha Gökçen, Anadolu yakası','İstanbul Havalimanı, kuzey','Atatürk Havalimanı, Yeşilköy'],'SAW, Sabiha Gökçen’in kodu. **IST** ise kuzeydeki yeni havalimanı. Karıştırırsan 80 kilometre geri dönersin.'),
 S('Beylikdüzü’nde ev ucuz, işin Mecidiyeköy’de. Metrobüsle gideceksin. Neyi baştan hesaba katmalısın?',['Yolda her gün iki saatten fazlayı','Köprü geçiş ücretini','Vapurun iptal olmasını'],'Tek yön 70–80 dakika. Metrobüs köprüden **önce**, Avrupa yakasında kalır; vapurla ilgisi yok.'),
 koy('Batı, yazısız',41.01,28.80,34,2.5,dict(yer='bakirkoy',ex='Marmara kıyısı, yarımadanın batısı.'),dict(yer='beylikduzu',tol=4,ex='En batı.'),dict(yer='yesilkoy',ex='Bakırköy’ün batısı, kıyı.'),yol='e5 tem basin'),tag='Öğren')

adalar=D('adalar','Adalar',6,
 B('kartlar','Dört iskele, dört ada',
  M('**En yakını**, yüzmeye gelinir. Ağacı az, plajı bol, evleri sık. Yarım günün varsa burada in.',40.9089,29.0548,4,'Kınalıada','1. iskele',g='kinaliada',sec='kinaliada',goster='kinaliada'),
  M('**En sakini**. Öykücü Sait Faik’in evi müze. İskelede birkaç balık lokantası, tepede çamlar. Kalabalıktan kaçan burada iner.',40.8803,29.0695,4,'Burgazada','2. iskele',g='burgazada',sec='burgazada',goster='burgazada'),
  M('**En yeşili**. İskelede beyaz Deniz Lisesi binası. Bisikletle ada turu bir saat; arkadaki çam koylarında yüzülür.',40.8774,29.0993,5,'Heybeliada','3. iskele',g='heybeliada',sec='heybeliada',goster='heybeliada'),
  M('**En büyüğü** ve en kalabalığı. Ahşap köşkler, dondurma, iki tepe. Tepedeki Aya Yorgi’ye yokuş yürünür: 23 Nisan’da dilek için binlerce kişi çıkar.',40.8680,29.125,7,'Büyükada','4. iskele',g='buyukada',sec='buyukada',goster='buyukada'),b='Dokuz ada var; vapur bu **dördüne** uğrar, hep aynı sırayla. Ötekiler özel ya da boş.'),
 A('Ada kuralları',
  M('Adalar’da **özel araba yok**. Yürünür, bisiklet kiralanır ya da belediyenin elektrikli araçlarına binilir. Atlı faytonlar 2020’de kaldırıldı.',40.885,29.09,16,goster='kinaliada burgazada heybeliada buyukada bostanci'),
  M('Kabataş ya da Kadıköy’den Büyükada bir saati geçer. **Bostancı’dan** yarım saat kadar. Anadolu yakasındaysan Marmaray’la Bostancı’ya gitmek kazandırır.',40.92,29.06,26,goster='bostanci buyukada kadikoy',yaz='Kabataş@28.993,41.037'),
  M('Yaz pazarı iskelede uzun kuyruk olur. **Hafta içi** ya da mayıs ve eylül en rahatı. Lodosta, yani güneyden esen sert rüzgârda seferler iptal olabilir; dönüşü akşama bırakma.',40.885,29.09,16,goster='kinaliada burgazada heybeliada buyukada')),
 soh('İskelede plan','Kaan','Mayıs, cumartesi sabahı',
  (['Adaya gidiyoruz! Yalnız öğleden sonra dörtte dönmem gerek.'],('O zaman Kınalıada, ilk iskele.','Süper, denize de girerim.','En kısa yol; gidiş dönüş vakit yemez.',1),('Büyükada’ya gidelim, turlarız.','Vapurda geçti günün yarısı…','Büyükada tam gün ister. Kısa vakitte **ilk ada**.',0)),
  (['Haftaya annemler geliyor. Yokuş çıkamazlar, ama ada görsünler.'],('Heybeliada; iskele çevresi düz.','Kahvede oturup denize baktık, çok sevdiler.','Büyükada’da da iskele çevresi düzdür; asıl yokuş Aya Yorgi’ye çıkarken.',1),('Büyükada, Aya Yorgi’ye çıkarız.','Yarı yolda bıraktık, çok dikmiş.','O yokuş gençleri de yorar.',0)),
  (['Hava raporunda “lodos” yazıyor. Yine de gidelim mi?'],('Başka gün gidelim.','İyi ki gitmedik, öğleden sonra seferler durmuş.','Lodosta **dönememek** var.',1),('Gidelim, bir şey olmaz.','Adada mahsur kaldık, pansiyon arıyoruz.','Seferler iptal olunca kıyıya yol kalmaz.',0))),
 S('Bağdat Caddesi’nde oturuyorsun, Büyükada’ya gideceksin. Nereden binersin?',['Bostancı','Kabataş','Eminönü'],'Caddenin doğu ucu. Kabataş’a gitmek için önce **karşıya** geçmen, sonra aynı denizi geri dönmen gerekirdi.'),tag='Öğren')

# ═════════ 5. Şehirde yaşamak
ulasim=D('ulasim','Nasıl gidilir?',10,
 dict(t='iskat',h='Altı hat yeter',b='Yirmiden fazla hat var; altısı şehri tutar. Her birine dokun.',en=41.03,boy=28.95,km=62,yer='taksim kadikoy havalimani sabiha uskudar levent bakirkoy'.split(),
  kat=[dict(k='M2',ad='M2 (yeşil)',b='Yenikapı, Taksim, Mecidiyeköy, Levent, Maslak, Hacıosman. Avrupa’nın **kuzey–güney** hattı.'),
   dict(k='MR',ad='Marmaray',b='Halkalı’dan Gebze’ye **bütün şehir**, denizin altından. Bakırköy, Yenikapı, Sirkeci, Üsküdar, Söğütlüçeşme, Bostancı, Pendik.'),
   dict(k='MB',ad='Metrobüs',b='E-5’in ortasında, kendi şeridinde giden otobüs. Beylikdüzü’nden Kadıköy yakınındaki Söğütlüçeşme’ye, **1. köprüden**. Gece de çalışır.'),
   dict(k='M4',ad='M4 (pembe)',b='Kadıköy, Ünalan, Bostancı’nın üstü, Kartal, **Sabiha Gökçen**. Anadolu’nun E-5 hattı.'),
   dict(k='T1',ad='T1 tramvayı',b='Kabataş, Karaköy, Eminönü, **Sultanahmet**, Beyazıt, Aksaray, Topkapı, Bağcılar. Gezinin hattı.'),
   dict(k='M11',ad='M11',b='Gayrettepe’den **İstanbul Havalimanı’na**, oradan Halkalı’ya. Şehrin en hızlı metrosu; durak araları uzun.')],
  tur=[dict(b='**Karaköy’den Sultanahmet’e**, yokuş çıkmadan.',kat='T1',ex='Dört beş durak. Köprüyü de tramvayla geçersin.'),
   dict(b='**Bakırköy’den Bostancı’ya**, hiç aktarma yapmadan.',kat='MR',ex='Tek hat iki yakayı birden geçer. Arabayla iki köprüden birini beklerdin.',no=dict(MB='Metrobüs Söğütlüçeşme’de biter; Bostancı’ya gitmez.')),
   dict(b='Gece **üç buçuk**, Mecidiyeköy’desin, evin Avcılar’da.',kat='MB',ex='Metrobüs gece de çalışır. Metro hatlarının çoğu hafta içi gece yarısı kapanır; hafta sonu gece seferi olanlar vardır.',no=dict(M2='M2, Avcılar’a gitmez.')),
   dict(b='**Kadıköy’den** uçağa: biletinde SAW yazıyor.',kat='M4',ex='Kadıköy iskelesinden binersin, son durak havalimanı.')]),
 A('Kart, aktarma, bekleme',
  T('Metro, otobüs, vapur, tramvay, Marmaray: hepsinde aynı kart, **İstanbulkart**. Duraktaki makineden alınır, para yüklenir. Kısa süre içinde ikinci hatta binersen ikinci ücret düşer: buna **aktarma** denir.',z=ZEMIN,k=kisi(110,t='sen'),c=dict(k='kutu',x=330,y=130,w=170,h=100,c='#2457d6'),y=yazi(330,137,'İstanbulkart',20,'#fff')),
  T('Marmaray ve metrobüste ücret **gidilen yola** göredir. Binerken en uzun yolun parası çekilir. İnince **iade makinesine** kartını okut, fazlası geri gelir. Yeni gelenlerin çoğu bunu bilmez.',c=dict(c='#3f8a4a'),y=dict(t='iade makinesi'),o=ok(160,130,235,130)),
  T('Bir yolun süresi yalnız yol değildir. Her aktarmada yürür ve **beklersin**. Vapurda bekleme uzun, metroda kısa. O yüzden bazen dolanan tek hat, kısa görünen üç hattan iyidir.',yeni=1,a=dict(k='kutu',x=170,y=100,w=260,h=36,c='#009944'),ay=yazi(170,106,'tek hat · 30 dk',17,'#fff'),b1=dict(k='kutu',x=85,y=190,w=90,h=36,c='#e91e76'),b2=dict(k='kutu',x=205,y=190,w=90,h=36,c='#2457d6'),b3=dict(k='kutu',x=325,y=190,w=90,h=36,c='#004f7d'),w1=yazi(145,196,'+5',17),w2=yazi(265,196,'+10',17),yb=yazi(200,240,'üç hat · 10+10+10 dk ve beklemeler',16))),
 dict(t='isgit',h='Yolu sen kur',tur=[
  dict(saat='Cuma 18.30',b='**Taksim’den Kadıköy’e**. Köprü kırmızı, yani trafik durmuş. Hat hat bin; süreler beklemeyi de içeriyor.',bas='taksim',son='kadikoy',araba=80,ex='Vapurlu yol da yakındır ve manzaralıdır. İkisi de **köprüye uğramaz**.',ip='Köprüye çıkma: ya denizin altından ya üstünden geç.'),
  dict(saat='Pazar 11.00',b='Uçaktan indin: **İstanbul Havalimanı’ndan Sultanahmet’e**.',bas='havalimani',son='sultanahmet',araba=55,ex='Havalimanından tek çıkış hattı M11. Gayrettepe’de yeşil hatta geçer, eski şehre inersin.'),
  dict(saat='Salı 08.15',b='**Beşiktaş’tan Ataşehir’e** işe. Beşiktaş’ta metro yok; ne yaparsın?',bas='besiktas',son='atasehir',araba=75,ex='Beşiktaş’tan önce denizle karşıya geçmek, köprüye tırmanmaktan iyidir. “Önce nereye yakınım?” yerine “**hangi hat oradan geçiyor?**” diye sor.',ip='Beşiktaş’ın çıkışı deniz. Karşıda seni hangi metro bekliyor?'),
  dict(saat='Cumartesi 14.00',b='**Bakırköy’den Büyükada’ya**.',bas='bakirkoy',son='buyukada',ex='Marmaray seni aktarmasız Bostancı’ya bırakır; en kısa ada vapuru da oradan.')]),
 soh('Dolmuşta','Minibüs','En arka sırada oturuyorsun',
  (['(Öndeki biri sana dönüp para uzatıyor.) “Bir **Kadıköy**, uzatır mısınız?”'],('Alır, öndekine uzatırım.','Para elden ele şoföre gitti, üstü aynı yoldan döndü.','Kimse kaçırmaz, kimse saymaz. Dolmuş, dolunca kalkan **ortak taksidir**.',1),('Şoför ben değilim.','(Bir sessizlik.) “Uzatıverin zahmet olmazsa…”','Yanlış anlama: para **öne doğru** elden ele gider.',0)),
  (['Durağın yaklaşıyor, düğme yok.'],('“Müsait bir yerde inecek var!”','Şoför yirmi metre sonra durdu.','Tam cümle budur; **müsait yer**, duracak güvenli yer demek.',1),('Kapıya kadar giderim.','İki durak geçtin.','Söylemezsen durmaz. “Müsait bir yerde inecek var” de.',0)),
  (['Sonra metroya indin, yürüyen merdiven. Arkandaki “pardon” diyor.'],('Sağa çekilirim.','Teşekkür edip soldan geçti.','Merdivende **sağda durulur, soldan yürünür**.',1),('Yerimde kalırım.','“Sağa geçer misiniz?”','Kural yazılı değil ama herkes bilir: sağda dur.',0))),tag='Yap')

mac=D('mac','Maç, konser, fuar',7,
 gez('Bilette yazan yer','Bir etkinliğin **adı** değil, yeri vaktini belirler. On üç adres.',41.05,28.92,54,'tupras saracoglu rams olimpiyat ulker harbiye akm zorlu volkswagen bomonti tuyap fuar otogar',
  [('**Galatasaray** maçı. Arkadaşın “İstiklal’deki Galatasaray’da buluşalım, yürürüz” diyor.','rams','Olmaz: lise İstiklal’de, stat **Seyrantepe’de**. Aralarında 8 kilometre var.','TEM’in kıyısı.'),
   ('**Fenerbahçe’nin basketbol** maçı. Futbol stadına mı?','ulker','Salon Ataşehir’de; futbol stadından 6 kilometre.','Ataşehir.'),
   ('Beşiktaş maçından önce sahilde **yürüyüp** gitmek istiyorsun.','tupras','Üç büyük kulübün (Beşiktaş, Fenerbahçe, Galatasaray) statları içinde denize en yakını. Kabataş’tan 8 dakika.'),
   ('Şehirler arası **otobüsle** geldin. Şoför “Esenler’deyiz” dedi. İneceğin yer?','otogar','Adı Esenler diye bilinir, ilçesi **Bayrampaşa**. Altında metro var.','Surların batısı.')],enaz=10,yol='e5 tem'),
 S('Kışın bir konser: “Bomonti, 21.00”. Kadıköy’den, arabasız?',['Marmaray, Yenikapı’dan M2 ile Osmanbey','Vapurla Eminönü, sonra T1','Metrobüsle Beylikdüzü yönü, son durak'],'Bomonti, M2’nin **Osmanbey** durağına yürüme uzaklığında. Dönüşte hafta sonu gece metrosuna ya da metrobüse güvenebilirsin.'),
 S('Arkadaşın iki ayrı fuara bilet almış: sabah **TÜYAP**, öğleden sonra **İstanbul Fuar Merkezi**. Plan nasıl?',['Arada en az bir buçuk saat bırak','Yan yanalar, on dakika yeter','İkisi aynı yer, tek bilet geçer'],'Biri Büyükçekmece’de, öteki Yeşilköy’de. İkisine de “fuar” denir; aralarında **25 kilometre** var.'),
 koy('Statları yerine koy',41.05,28.95,44,3,dict(yer='saracoglu',b='**Fenerbahçe’nin** stadı',ex='Kadıköy.'),dict(yer='rams',b='**Galatasaray’ın** stadı',ex='Seyrantepe, TEM kıyısı.'),dict(yer='tupras',b='**Beşiktaş’ın** stadı',ex='Dolmabahçe’nin karşısı.'),dict(yer='olimpiyat',b='**Olimpiyat** Stadyumu',ex='Kuzeybatı, Başakşehir.'),yol='e5 tem'),tag='Öğren')

lezzet=D('lezzet','Ne, nerede yenir?',6,
 gez('Lezzet haritası','Her semtin adıyla anılan bir şeyi var. Fiyat yazmıyoruz; **neden orada** olduğunu yazıyoruz.',41.03,29.02,17,'balikekmek hafiz kurukahveci vefa gulluoglu islak nevizade mandabatmaz kumpir kanlicayogurt cengelkoy ciya dondurma sariyer',
  [('Boğaz’dan geçen vapurda herkes kâsede **şekerli yoğurt** yiyor.','kanlicayogurt','İskeleye yanaşınca içeri satılır.','2. köprünün kuzeyi, Anadolu.'),
   ('Akşam, çok kişilik masa, **meze** ve müzik.','nevizade','Beyoğlu, Balık Pazarı’nın yanı.'),
   ('Hatay, Antep, Kastamonu: **Anadolu yemeklerini** tek sokakta denemek istiyorsun, yakan Anadolu.','ciya','Kadıköy Çarşısı, iskeleden dört dakika.')],enaz=10),
 B('kartlar','Sokak yemeği sözlüğü',
  dict(t='Simit',g='ist-x-simit',i='her yerde, sabah',b='Susamlı halka ekmek. Pekmezli suya batırılıp susama bulanır, sonra pişer. Vapurda **martıya atılan** da budur. İstanbul’da çıtırı makbuldür; tepsiyle gezen satıcıdan ya da fırından.',a=M('',41.018,28.99,9,goster='eminonu karakoy uskudar kadikoy besiktas')['a']),
  dict(t='Balık ekmek',g='ist-eminonu',i='Eminönü',b='Izgara **uskumru**, yarım ekmek, soğan, limon. Vapur beklerken yenir. Yanında turşu suyu; kırmızı rengi pancardan.',a=M('',41.0178,28.9736,2,sec='balikekmek',goster='balikekmek karakoy')['a']),
  dict(t='Midye dolma',i='Beşiktaş, Kadıköy, İstiklal',b='Midyenin içinde baharatlı pilav. Tezgâhın başında ayakta: satıcı açar, limon sıkar, sen yersin. “**Dur**” diyene kadar uzatır; boş kabuklar sayılır, hesap öyle çıkar. Satışın hızlı olduğu tezgâhı seç.',a=M('',41.02,29.0,9,goster='besiktas kadikoy nevizade')['a']),
  dict(t='Islak hamburger',g='ist-islak',i='Taksim',b='Domates sosuna batırılmış ekmek, buharda bekler, yumuşar. Gece çıkışının yemeği. **İki tane** söylenir; biri yetmez.',a=M('',41.0362,28.9843,1.6,sec='islak',goster='islak taksim')['a']),
  dict(t='Kumpir',g='ist-kumpir',i='Ortaköy',b='Fırınlanmış büyük patates, içinde tereyağı ve kaşar ezilir. Sonra sosis, mısır, zeytin, salata: **parmağınla gösterirsin**, doldurur.',a=M('',41.0474,29.0268,2,sec='kumpir',goster='kumpir')['a']),
  dict(t='Boza',g='ist-x-boza',i='Vefa',b='Koyu, hafif ekşi, soğuk içilir. Üstüne **tarçın**, içine leblebi. Kış içeceğidir; eskiden satıcısı geceleri sokak sokak “bozaaa” diye bağırırdı.',a=M('',41.0153,28.9584,2.2,sec='vefa',goster='vefa suleymaniye')['a']),b='Sokakta en çok karşına çıkacak altısı.'),
 koy('Kokuyu izle',41.03,29.0,16,1.3,dict(yer='kumpir',b='**Kumpir** büfeleri nerede yan yana?',ex='Ortaköy, köprünün yanı.'),dict(yer='vefa',b='**Boza** içmeye nereye?',ex='Eski şehir, Süleymaniye’ye yakın.'),dict(yer='gulluoglu',b='1949’dan beri **baklava**: iğneyi koy.',ex='Karaköy, köprünün kuzey ucu.'),dict(yer='kanlicayogurt',tol=1.8,b='Yoğurdun **pudra şekeriyle** yendiği iskele?',ex='Kanlıca, Anadolu kıyısı.')),
 soh('Midye tezgâhında','Midyeci','Akşam, Beşiktaş çarşısı',
  (['Buyur, limonlu mu?'],('Bol limonlu, üç tane.','(Açtı, sıktı, uzattı. Dördüncüyü de açıyor.)','Sayı söylesen de uzatmaya **devam eder**; âdet böyle.',1),('Menü var mı?','Menü bu işte, midye.','Tek çeşit var: içi pilavlı midye. Söylenecek tek şey **limon**.',1)),
  (['(Yedinciyi uzatıyor.)'],('Yeter, eline sağlık.','Afiyet olsun. Yedi tane.','**Sen** durdurursun; sonra boş kabuklar sayılır.',1),('(Bir şey demeden alırım.)','(Sekizinciyi açtı bile.)','Alırsan sürer. Elini kaldırıp “yeter” demek kabalık değil.',0)),
  (['Yazın da gelirsin artık.'],('Sıcakta da taze mi oluyor?','Bizde akşama kalmaz, gün içinde biter.','Güzel soru. Sıcakta açıkta bekleyen midyeden **uzak dur**; satışı hızlı, buzda duran tezgâhı seç.',1),('Tabii, plaja da alırım.','Beklemesin ama, hemen ye.','Midye çabuk bozulur; **paket** yapılacak yemek değildir.',0))),tag='Öğren')

semtler=D('semtler','Hangi semt kimin?',7,
 B('oku','İstanbul’da “nerelisin?” iki soru birden',
  dict(t='Memleket ve semt',b='Bir İstanbullu bu soruya önce **memleketini** söyler: Sivas, Kastamonu, Giresun. Nüfusun büyük bölümü iki kuşak içinde başka şehirlerden geldi. İkinci cevap semttir, ve bazen daha çok şey anlatır.'),
  M('Çünkü semt; kaçta uyandığını, neye bindiğini, akşam nereye çıktığını belirler. Kadıköylü köprüyü geçmemekle övünür, Beşiktaşlı çarşısıyla, Üsküdarlı sahiliyle.',41.02,29.0,14,'Semt bir alışkanlıktır',goster='kadikoy besiktas uskudar'),
  dict(t='Kâğıtta güzel, sokakta zor',b='Ev arayan herkes aynı duvara çarpar: deniz, sessizlik, metro ve gece hayatı **aynı yerde bulunmaz**. Metro geldiği yere kalabalık getirir; sessiz olan genelde uzaktır. İstanbul’da semt seçmek, neden vazgeçeceğini seçmektir.')),
 dict(t='issuz',h='Kime hangi semt?',en=41.03,boy=28.99,km=42,istek=[['d','Deniz kıyısı'],['g','Gece canlı'],['s','Sakin'],['m','Raylı hat yakın'],['t','Eski evler'],['o','Ofisler'],['a','Alışveriş'],['y','Büyük park']],
  semt=[dict(yer='kadikoy',e='d g m a',b='Çarşı, sahne, vapur. Hafta sonu gece ikiye kadar ses var. Öğrencisi ve müzisyeni bol.'),dict(yer='moda',e='d t y',b='Kadıköy’e yürüme uzaklığında ama daha ağır başlı. Çay bahçesi, sahil parkı, eski apartmanlar.'),
   dict(yer='besiktas',e='d g a t',b='Öğrenci, taraftar, balık pazarı. Metro durağı **yok**; vapur ve otobüs var.'),dict(yer='cihangir',e='g t m',b='Merdiven, kedi, kahve. Araba park edecek yer bulamazsın; Taksim metrosu yakın.'),
   dict(yer='levent',e='o m a',b='Kuleler ve AVM’ler. Akşam yedide sokaklar boşalır.'),dict(yer='maslak',e='o m',b='Yalnız iş. Pazar günü açık bakkal ararsın.'),
   dict(yer='kuzguncuk',e='d s t',b='Bir cadde, bir bostan. Raylı hat yok; otobüsle Üsküdar.'),dict(yer='nisantasi',e='a m g',b='Vitrin, doktor, lokanta. Osmanbey metrosu yakın, deniz yok.'),
   dict(yer='balat',e='t d',b='Dik sokaklar, cumbalı evler. Hafta sonu gezgin, hafta içi mahalle.'),dict(yer='bakirkoy',e='d m a',b='Batının merkezi. Çarşı, Marmaray, sahil; çok kalabalık.'),
   dict(yer='yesilkoy',e='d s m t',b='Ahşap evler, sahil, balık. Marmaray’la merkeze yarım saat.'),dict(yer='florya',e='d s m y',b='Sahil ve koru. Akşam sakin; yaz günü plaj kalabalığı.'),
   dict(yer='atasehir',e='o m a',b='Yeni binalar, geniş yol, plaza. Deniz yok.'),dict(yer='caddebostan',e='d a y m',b='Sahil, plaj, Bağdat Caddesi. Metronun 60. Yıl Parkı durağı yakın.'),
   dict(yer='bostanci',e='d s m',b='Ada vapuru, Marmaray, sahil yolu. Aile semti.'),dict(yer='uskudar',e='d m t',b='Marmaray, M5, vapur. Akşam erken sakinleşir; eski çarşısı ve sahili var.'),
   dict(yer='emirgan',e='d s y',b='Koru ve Boğaz. Raylı hat yok, otobüs sahil trafiğine takılır.'),dict(yer='bomonti',e='g m',b='Konser, kahve, yeni kuleler. Osmanbey metrosu 12 dakika.')],
  tur=[dict(b='**Ela, 20.** Üniversiteli. Her akşam dışarıda, eve son metroyla dönüyor. Pencereden olmasa da **denize yürümek** istiyor.',ist=['g','m','d'],uy=['kadikoy'],ex='Deniz, gece ve metronun üçü bir arada yalnız burada. Beşiktaş’a **metro** gelmediği için elendi.'),
   dict(b='**Nadir Bey, 68.** Emekli. Sabah sahilde yürüyecek, gürültü istemiyor. Ayda iki kez şehir hastanesine **trenle** gidecek.',ist=['d','s','m'],uy=['yesilkoy','florya','bostanci'],ex='Sessiz, kıyıda ve raylı hatta. Üçü de **Marmaray** üstünde. Kuzguncuk ve Emirgan güzel ama tren geçmiyor.'),
   dict(b='**Derya, 34.** Banka çalışanı. İşe **yürüyerek** gitmek, öğle arası mağaza bakmak, akşam metroya inmek istiyor.',ist=['o','a','m'],uy=['levent','atasehir'],ex='Biri Avrupa’da, biri Anadolu’da: şehrin iki ofis merkezi. Maslak’ta çarşı eksik kalır.'),
   dict(b='**Selin ve Mert.** Eski bir ev, sessiz sokak, akşam **su kıyısı**. İkisi de evden çalışıyor; metro önemli değil.',ist=['t','s','d'],uy=['kuzguncuk','yesilkoy'],ex='Raylı hattı listeden çıkarınca **Kuzguncuk** açıldı. Vazgeçtiğin şey, seçeneğini belirler.')]),
 soh('Emlakçıyla','Emlakçı','Telefonda, sesi neşeli',
  (['Müthiş bir daire, **Taksim’e on dakika**!'],('Yürüyerek mi, arabayla mı? Hangi saatte?','Eee… pazar sabahı, arabayla.','İstanbul’da “on dakika” saatsiz söylenmez. Aynı yol cuma akşamı **bir saattir**.',1),('Harika, tutuyorum.','Taşındıktan sonra anladın: pazar sabahı on dakikaymış.','Süreyi hep **işe gidiş saatinde** sor.',0)),
  (['Deniz de görüyor.'],('Hangi odadan? Gelip bakayım.','Balkondan, biraz eğilince.','“Deniz görüyor” ile “denize bakıyor” ayrı şeylerdir.',1),('Fotoğrafını atar mısınız?','Attı: iki apartmanın arasında mavi bir çizgi.','Fotoğraf istemek iyi fikir; gidip bakmak daha iyi.',1)),
  (['Bina çok sağlam, merak etmeyin.'],('Yapım yılı kaç, deprem raporu var mı?','1994. Raporu ev sahibine sorayım.','1999 öncesi yapılarda **rapor** istemek yerinde bir sorudur; sonraki yönetmelikler daha sıkı.',1),('Güveniyorum size.','(Yılını söylemedi.)','Yılını ve raporunu **mutlaka** sor.',0))),
 S('Biri “metrobüse iki dakika” diye övünüyor. Hangi cümle büyük olasılıkla **da** doğrudur?',['Evi E-5’in kenarında','Evi Boğaz’ı görüyor','Evi eski bir ahşap konak'],'Metrobüs E-5’in ortasından gider. İki dakika uzakta olmak, **yolun gürültüsüne** de iki dakika uzakta olmaktır.'),tag='Yap')

gun=D('gun','Bir günün var',9,
 A('Turistin hatası',
  M('Listeyi yaptı: sabah Topkapı, öğlen Moda, ikindi Galata, akşam Üsküdar. Hepsi güzel. Ama günü **vapurda ve tramvayda** geçti.',41.01,29.0,10,goster='topkapi moda galatakulesi uskudar'),
  M('İstanbullu haritayı **parçalar**: bir gün yarımada ve Karaköy, bir gün Boğaz’ın bir kıyısı, bir gün Kadıköy. Yakaya bir kez geçer, bir kez döner.',41.01,29.0,10,goster='topkapi gulluoglu galataport',alan='yarimada beyoglu'),
  M('Saat de önemli: müzeler akşama kapanır, meyhane sokağı öğlen boştur, **gün batımı** batıya bakan yerde izlenir: Üsküdar ve Moda.',41.01,29.0,10,goster='uskudar moda nevizade')),
 dict(t='isgun',h='Günü kur',b='Misafirin var. Dört dilime dört yer koy: bir **gezilecek yer**, bir **yemek**, bir **deniz kenarı**, bir **akşam eğlencesi**. Yol toplamı 100 dakikayı geçmesin.',en=41.022,boy=29.005,km=13,sinir=100,
  yer=[dict(yer='topkapi',t='gez',s='012',no='Saray akşam kapalıdır.'),dict(yer='balat',t='gez',s='012',no='Akşam dükkânlar kapanır, sokaklar tenhalaşır.'),dict(yer='dolmabahce',t='gez',s='012',no='Saray akşam kapalıdır.'),dict(yer='camlica',t='gez',s='0123'),
   dict(yer='gulluoglu',t='ye',s='0123'),dict(yer='ciya',t='ye',s='123',no='Sabah lokantalar yeni açılıyor.'),dict(yer='kumpir',t='ye',s='123',no='Sabahın köründe kumpir yok.'),
   dict(yer='bebek',t='deniz',s='0123'),dict(yer='moda',t='deniz',s='0123'),dict(yer='kizkulesi',t='deniz',s='0123'),
   dict(yer='nevizade',t='aksam',s='3',no='Meyhane sokağı ancak akşam dolar.'),dict(yer='harbiye',t='aksam',s='3',no='Konser akşam başlar.'),dict(yer='bahariye',t='aksam',s='3',no='Operanın perdesi akşam açılır.')],
  cozum=['balat','gulluoglu','bebek','nevizade'],ex='Tek doğru plan yok. İşe yarayan kural: **komşu yerler arka arkaya**, karşıya en çok bir gidiş.'),
 koy('Büyük sınav: on yer',41.03,28.99,34,2,dict(yer='eminonu',tol=1.2,ex='Köprünün güney ucu, Fatih.'),dict(yer='karakoy',tol=1.2,ex='Köprünün kuzey ucu, Beyoğlu.'),dict(yer='dolmabahce',ex='Boğaz’ın girişi, Avrupa.'),dict(yer='galataport',ex='Karaköy’ün doğu sahili.'),dict(yer='akasya',ex='Acıbadem, E-5 kıyısı, Üsküdar ilçesi.'),dict(yer='istinyepark',ex='Maslak yakını, Sarıyer ilçesi.'),dict(yer='caddebostan',ex='Kadıköy ilçesi, Marmara kıyısı.'),dict(yer='gunesli',b='**Basın Ekspres** yolunun kenarındaki Güneşli nerede?',tol=3.5,ex='Batıda, E-5 ile TEM arasında.'),dict(yer='bebek',ex='İki köprünün arası, Avrupa.'),dict(yer='atasehir',tol=2.5,ex='Anadolu, içeride.')),
 B('oku','Artık sorarken ne diyeceğini biliyorsun',
  dict(b='Kursun başında İstanbul bir sis bulutuydu. Şimdi önünde beş çizgi var: **Boğaz, Haliç, E-5, TEM, Marmaray**. Yeni bir ad duyduğunda onu bu çizgilerden birine as. “E-5 kenarında”, “Boğaz’da, ikinci köprüden sonra”, “M2’nin üstünde”.'),
  M('Sonra üç soruyu sor: hangi yaka, hangi ilçe, hangi durak? Üçünü bilen kaybolmaz. Kaybolsa da sorun değil; bu şehirde en iyi sokaklar çoğu zaman **yanlış inilen durakta** bulunur.',41.03,28.99,34,'Üç soru',goster='taksim besiktas eminonu karakoy kadikoy uskudar levent atasehir bakirkoy akasya istinyepark caddebostan',yol='e5 tem',hat='MR'),
  dict(t='İlk gün için öneri',b='Sabah vapurla Eminönü’ne in. Mısır Çarşısı’nda dolaş, köprüyü **yürüyerek** geç, Karaköy’de baklava ye, Galataport’tan Tophane’ye sahilden yürü. İki ilçe, bir köprü, sıfır taksi. Bu kursun ilk haritası ayağının altında olacak.')),tag='Yap')

# ═════════ ulaşım ağı
DN=dict(hacios=('Hacıosman',41.1405,29.0275),maslak=('Maslak',41.1083,29.0203),levent=('Levent',41.0765,29.0140),gayret=('Gayrettepe',41.0672,29.0100),mecidi=('Mecidiyeköy',41.0650,28.9940),taksim=('Taksim',41.0370,28.9851),sishane=('Şişhane',41.0283,28.9728),vezne=('Vezneciler',41.0125,28.9598),yenikapi=('Yenikapı',41.0052,28.9510),
 kadikoy=('Kadıköy',40.9907,29.0222),ayrilik=('Ayrılık Çeşmesi',41.0002,29.0302),unalan=('Ünalan',40.9985,29.0615),yenisahra=('Yenisahra',40.9853,29.0915),kartal=('Kartal',40.9060,29.2110),sabiha=('Sabiha Gökçen',40.8986,29.3092),
 halkali=('Halkalı',41.0180,28.7665),bakirkoy=('Bakırköy',40.9800,28.8744),sirkeci=('Sirkeci',41.0151,28.9769),uskudar=('Üsküdar',41.0255,29.0145),sogutlu=('Söğütlüçeşme',40.9920,29.0378),goztepe=('Göztepe',40.9790,29.0640),bostanci=('Bostancı',40.9530,29.0945),
 havalimani=('İst. Havalimanı',41.2620,28.7424),altuni=('Altunizade',41.0220,29.0455),umraniye=('Ümraniye',41.0255,29.0960),atasehir=('Ataşehir',40.9927,29.1085),yil60=('Caddebostan',40.9690,29.0575),
 kabatas=('Kabataş',41.0355,28.9920),karakoy=('Karaköy',41.0230,28.9765),eminonu=('Eminönü',41.0175,28.9725),sultan=('Sultanahmet',41.0061,28.9758),beyazit=('Beyazıt',41.0100,28.9645),besiktas=('Beşiktaş',41.0410,29.0075),beylik=('Beylikdüzü',41.0065,28.6600),cevizli=('Cevizlibağ',41.0160,28.9090),buyukada=('Büyükada',40.8745,29.1255))
DN={k:[a,*P(la,lo)] for k,(a,la,lo) in DN.items()}
for a,b in (('sultanahmet','sultan'),): DN[a]=DN.pop(b)
AG=dict(dugum=DN,hat=dict(
 M2=['M2','#009944',4,[['yenikapi',0],['vezne',3],['sishane',7],['taksim',9],['mecidi',14],['gayret',16],['levent',19],['maslak',25],['hacios',32]]],
 MR=['Marmaray','#4a5568',6,[['halkali',0],['bakirkoy',18],['yenikapi',31],['sirkeci',34],['uskudar',38],['ayrilik',42],['sogutlu',44],['goztepe',49],['bostanci',56]]],
 M4=['M4','#e91e76',4,[['kadikoy',0],['ayrilik',2],['unalan',7],['yenisahra',11],['kartal',33],['sabiha',50]]],
 M5=['M5','#683064',4,[['uskudar',0],['altuni',6],['umraniye',13]]],
 M11=['M11','#ab548f',7,[['gayret',0],['havalimani',30],['halkali',60]]],
 M12=['M12','#8fa000',5,[['yil60',0],['yenisahra',7],['atasehir',9],['umraniye',15]]],
 T1=['T1','#004f7d',4,[['kabatas',0],['karakoy',6],['eminonu',8],['sirkeci',10],['sultanahmet',14],['beyazit',18],['cevizli',34]]],
 MB=['Metrobüs','#b8232a',3,[['beylik',0],['cevizli',52],['mecidi',72],['gayret',76],['altuni',85],['unalan',90],['sogutlu',95]]],
 F1=['Füniküler','#7c7358',4,[['taksim',0],['kabatas',3]]],F2=['Tünel','#7c7358',4,[['sishane',0],['karakoy',2]]],
 V1=['Vapur','#2457d6',10,[['eminonu',0],['kadikoy',22]]],V2=['Vapur','#2457d6',10,[['karakoy',0],['kadikoy',20]]],V3=['Vapur','#2457d6',10,[['besiktas',0],['kadikoy',25]]],V4=['Vapur','#2457d6',10,[['kabatas',0],['kadikoy',25]]],V5=['Vapur','#2457d6',6,[['besiktas',0],['uskudar',8]]],V6=['Vapur','#2457d6',8,[['eminonu',0],['uskudar',15]]],V7=['Ada vapuru','#2457d6',15,[['bostanci',0],['buyukada',35]]],V8=['Ada vapuru','#2457d6',15,[['kabatas',0],['kadikoy',25],['buyukada',95]]],
 Y1=['Yürü','#6b645c',0,[['vezne',0],['beyazit',6]]],Y2=['Yürü','#6b645c',0,[['besiktas',0],['kabatas',20]]],Y3=['Yürü','#6b645c',0,[['kadikoy',0],['sogutlu',20]]],Y4=['Yürü','#6b645c',0,[['sirkeci',0],['eminonu',6]]]))

UST=dict(id=ID,title='İstanbul kültürü',sub='Ne nerede, nereye bağlı, nasıl gidilir? Gerçek haritada 120’den çok yer: meydanlar, semtler, yollar, AVM’ler, vapurlar, lezzetler. Karışık şehri çizgi çizgi tanı.',cat='kultur',icon='🌉',theme='petrol',hero='istanbul',flag=True)
if not os.path.exists(f'{KOK}/{ID}.json'): json.dump(dict(UST,units=[]),open(f'{KOK}/{ID}.json','w',encoding='utf-8'),ensure_ascii=False)
HR,SM,SM2=hverisi(KOK)
yaz(ID,[('Bölüm 1: Haritayı kur','İki yaka, ilçeler, karışan adlar, büyük yollar.',[harita,ilce,ikiz,yollar]),
 ('Bölüm 2: Eski merkez','Yarımada, Karaköy, İstiklal, Haliç.',[yarimada,karakoy,istiklal,halic]),
 ('Bölüm 3: Boğaz ve yeni merkez','Beşiktaş, vapur, metro hattı, AVM’ler.',[besiktas,bogaz,eksen,avm]),
 ('Bölüm 4: Anadolu ve uçlar','Kadıköy, Cadde, Üsküdar, batı, Adalar.',[kadikoy,bagdat,uskudar,bati,adalar]),
 ('Bölüm 5: Şehirde yaşamak','Ulaşım, etkinlik, yemek, semt seçmek, bir gün.',[ulasim,mac,lezzet,semtler,gun])],
 **{k:v for k,v in UST.items() if k!='id'},harita=HR,semtler=SM,semt2=SM2,yerler=yerler,ag=AG,
 review=[dict(k='Eminönü nerede?',v='Galata Köprüsü’nün güney ucu. Avrupa yakası, Fatih ilçesi.'),dict(k='Karaköy nerede?',v='Köprünün kuzey ucu. Avrupa yakası, Beyoğlu ilçesi.'),dict(k='“Karşı” ne demek?',v='Boğaz’ın öbür yakası. Haliç için söylenmez.'),dict(k='E-5 ile TEM farkı',v='E-5 güneyde, şehrin içinde, 1. köprü. TEM kuzeyde, otoyol, 2. köprü.'),dict(k='Basın Ekspres',v='E-5’i TEM’e bağlayan yol; Güneşli, İkitelli, Mall of İstanbul.'),dict(k='Akasya AVM',v='Acıbadem, E-5 kıyısı. Anadolu yakası, Üsküdar ilçesi. M4 Ünalan.'),dict(k='İstinyePark',v='Maslak yakını, Sarıyer ilçesi. M2 İTÜ-Ayazağa, sonra kısa yol.'),dict(k='Feneryolu, Fener, Fenerbahçe',v='Feneryolu ve Fenerbahçe Kadıköy’de; Fener Haliç’te, Fatih’te.'),dict(k='Galataport neden özel?',v='Pasaport salonu yerin altında; sahil gemi yokken herkese açık.'),dict(k='IST ve SAW',v='IST kuzeydeki İstanbul Havalimanı (M11), SAW Anadolu’daki Sabiha Gökçen (M4).'),dict(k='Beşiktaş’a nasıl gidilir?',v='Vapur, otobüs ya da Kabataş’tan 20 dakika yürüyüş. Metro durağı yok.'),dict(k='M2 hangi yerlerden geçer?',v='Yenikapı, Vezneciler, Taksim, Osmanbey, Mecidiyeköy, Levent, Maslak.')])
