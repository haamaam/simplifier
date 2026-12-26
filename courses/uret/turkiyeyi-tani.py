import json,os
from kur import *
from turkiye_yerler import Y,IL,BOLGE
ID='turkiyeyi-tani'
H=json.load(open(f'{KOK}/uret/veri/turkiye-harita.json',encoding='utf-8'))
P=lambda la,lo:(round((lo-H['b0'])*H['kx']),round((H['e0']-la)*H['ky']))
KAY=json.load(open(f'{KOK}/gorsel/kaynak.json',encoding='utf-8'))
Y.update({
'uzungol':('Uzungöl','Trabzon','kar',40.6190,40.2930,'dağ arasında göl','Bir heyelanın dereyi kapatmasıyla oluşan göl; çevresi orman ve pansiyon. Yazın çok kalabalık.','Trabzon’dan 1,5–2 saat.'),
'urgup':('Ürgüp','Nevşehir','ica',38.6310,34.9120,'şaraphaneler, konaklar','Kapadokya’nın büyük kasabası. Çevresinde bağlar ve **üç güzeller** denen peribacaları.','Göreme’den 10 dakika.'),
'avanos':('Avanos','Nevşehir','ica',38.7150,34.8470,'çömlek','**Kızılırmak** kıyısında. Irmağın kırmızı kilinden binlerce yıldır çömlek yapılır.','Göreme’den 15 dakika.'),
'uchisar':('Uçhisar Kalesi','Nevşehir','ica',38.6300,34.8060,'yörenin en yüksek yeri','Kale sanılan dev kaya. İçi **oyulmuş** odalarla dolu; tepesinden bütün vadiler görünür.','Göreme’den 10 dakika.'),
'derinkuyu':('Derinkuyu','Nevşehir','ica',38.3740,34.7350,'yeraltı şehri','Yerin **85 metre** kadar altına inen odalar, havalandırma bacaları, taş kapılar. Baskın olunca halk buraya saklanırdı.','Göreme’den 40 dakika.'),
'halfeti':('Halfeti','Şanlıurfa','gun',37.2470,37.8700,'yarısı suyun altında','Birecik Barajı’yla eski ilçenin bir bölümü sular altında kaldı. Tekneyle, sudan çıkan **minarenin** yanından geçilir.','Gaziantep’ten 1,5 saat.'),
'malazgirt':('Malazgirt','Muş','dog',39.1440,42.5440,'1071','Selçukluların Bizans ordusunu yendiği ova. Anadolu’nun kapısını Türklere açan savaş sayılır.','Muş’tan ya da Ahlat’tan 1–1,5 saat.'),
})
KISA=dict(kocaeli='İzmit',sakarya='Adapazarı',hatay='Antakya',kapadokya='Kapadokya',cesme='Çeşme',efes='Efes',fethiye='Ölüdeniz',kas='Kaş',demre='Kekova',olympos='Olympos',side='Side',ayder='Ayder',elazig='Elazığ',erzincan='Erzincan',afyon='Afyon',maras='K. Maraş',ishakpasa='İshak Paşa',gelibolu='Şehitlikler',sumela='Sümela',nemrut_krater='Nemrut Krateri',ihlara='Ihlara',akdamar='Akdamar',uchisar='Uçhisar')
SOLET=set('izmir bodrum canakkale cesme truva edirne ayvalik istanbul mersin artvin kars ani agri_dagi hakkari'.split())
yerler={}
for k,(ad,il,b,la,lo,ne,d,u) in Y.items():
  a,c=P(la,lo);r=dict(a=ad,i=(f'{il} ili, ' if il not in ad and ' ve ' not in il and ',' not in il else (il+', ' if il not in ad else ''))+BOLGE[b]['uzun']+' Bölgesi',k=b,x=a,y=c,n=ne,d=d,u=u)
  if k in KISA:r['k2']=KISA[k]
  if k in SOLET:r['et']='sol'
  if 'tr-'+k in KAY:r['g']='tr-'+k
  yerler[k]=r
def M(b,en=39.0,boy=35.0,km=1800,t=None,i=None,g=None,**o):
  a=dict(k='ghharita',x=240,y=145,en=en,boy=boy,km=km,goster='',sec='',yol='',hat='',bolge='',il='',irmak='',rota='',yaz='',iladi='',sinir=0,kabart=1);a.update(o)
  r=dict(b=b,a=dict(m=a))
  if t:r['t']=t
  if i:r['i']=i
  if g:r['g']='tr-'+g
  return r
def F(b,g,t=None,i=None):
  r=dict(b=b,g='tr-'+g)
  if t:r['t']=t
  if i:r['i']=i
  return r
def K(b,t=None,i=None,**q):  # climate cut
  r=dict(b=b,a=dict(c=dict(dict(k='ghkesit',x=240,y=145,yagmur=0,kaz=0),**q)))
  if t:r['t']=t
  if i:r['i']=i
  return r
def PB(b,t,**q): return dict(b=b,t=t,a=dict(p=dict(dict(k='ghperi',x=240,y=145,kul=0,lav=0,asin=0,kapi=0),**q)))
def B(bicim,h,*b,**k): return dict(t='anlat',h=h,bicim=bicim,beats=list(b),**k)
def gez(h,b,en,boy,km,yer,av=None,**k):
  r=dict(t='isgez',h=h,b=b,en=en,boy=boy,km=km,yer=yer.split(),**k)
  if av:r['av']=[dict(b=q[0],yer=q[1],ex=q[2],**(dict(ip=q[3]) if len(q)>3 else {})) for q in av]
  return r
def koy(h,en,boy,km,tol,*t,**k): return dict(t='iskoy',h=h,en=en,boy=boy,km=km,tol=tol,tur=[dict(yer=q) if isinstance(q,str) else q for q in t],**k)
def ilk(h,*t,en=39.0,boy=35.0,km=1800,**k): return dict(t='ghil',h=h,en=en,boy=boy,km=km,tur=[dict(zip(('il','ex','b'),q)) if isinstance(q,tuple) else q for q in t],**k)
def soh(h,kisi,ne,*d): return dict(t='sohbet',h=h,kisi=kisi,ne=ne,d=[dict(m=q[0] if isinstance(q[0],list) else [q[0]],o=[list(o) for o in q[1:]]) for q in d])

# ═════════ 1. Haritayı kur
cerceve=D('cerceve','Üç yanı deniz',9,
 A('Boş haritayı doldur',
  M('Türkiye enine uzun bir ülke. Batı ucundan doğu ucuna kuş uçuşu **1.600 kilometre** kadar; kuzeyden güneye 650. Neredeyse bir dikdörtgen.'),
  M('Üç yanı deniz. Kuzeyde **Karadeniz**, batıda **Ege**, güneyde **Akdeniz**. Dördüncüsü **Marmara**: tamamı ülkenin içinde kalan küçük bir iç deniz.'),
  M('Marmara’yı iki dar su kapatır. Kuzeydoğudaki **İstanbul Boğazı**, güneybatıdaki **Çanakkale Boğazı**. Karadeniz’den çıkan her gemi ikisinden de geçer.',40.7,28.0,430,goster='istanbul canakkale',yaz='İstanbul Boğazı@29.75,41.45|Çanakkale Boğazı@27.0,39.75'),
  M('Boğazların batısında kalan küçük parça **Trakya**: Avrupa’daki toprak, ülkenin otuzda biri kadar. Doğusunda kalan büyük parça **Anadolu**: Asya’daki toprak.',40.2,29.6,900,il='22 39 59',yaz='Trakya@27.1,41.35|Anadolu@31.5,39.4'),
  M('Başkent **Ankara**, haritanın ortasından biraz batıda. Başkent seçilince “neresi?” diye soran yabancıya en kolay tarif buydu: kıyıda değil, içeride.',goster='ankara istanbul izmir'),
  M('Doğu ucu ile batı ucu arasında güneş **76 dakika** oynar. Iğdır’da güneş doğarken Çanakkale hâlâ karanlıktır; ama saatler aynıdır.',il='76 17',iladi='76 17')),
 gez('Beş büyük şehir ve ötesi','Nüfusun yarısına yakını birkaç büyük şehirde. Her noktaya dokun: **ne, nerede, nasıl gidilir?** Haritayı parmağınla kaydırıp yakınlaştırabilirsin.',39.0,35.0,1800,'istanbul ankara izmir bursa antalya adana konya gaziantep trabzon erzurum van diyarbakir',
  [('Uçaktan indin. Şehir **denize kıyısı olmayan** başkent.','ankara','İstanbul büyük olduğu için çok kişi başkent sanır; başkent 1923’ten beri Ankara.','Haritanın orta batısı.'),
   ('Doğu Karadeniz’desin: dik yamaç, fındık, yağmur. **En büyük şehir** hangisi?','trabzon','Doğu Karadeniz’in limanı ve merkezi.','Kuzey kıyısının doğu yarısı.'),
   ('Ülkenin en büyük gölünün kıyısında, uzun bir **kahvaltı** sofrasındasın.','van','Göl de şehir de aynı adı taşır.','Doğu ucuna yakın, İran sınırına doğru.'),
   ('Ağustos, sıcak, denizin hemen arkasında yüksek dağlar. Havalimanı **tatilci** dolu.','antalya','Dağlar Toroslar, deniz Akdeniz.','Güney kıyısının batı yarısı.')]),
 B('kartlar','Sekiz komşu',
  M('Batı sınırını **Meriç** ırmağı çizer. Ege’deki birçok ada da Yunanistan’ındır; kimi kıyıdan yüzme uzaklığında görünür.',41.0,27.0,360,'Yunanistan','İpsala kapısı',yaz='İpsala@26.38,40.92',goster='edirne canakkale',irmak='meric'),
  M('Avrupa’ya karayoluyla gidenlerin çoğu buradan geçer. **Kapıkule**, ülkenin en yoğun sınır kapısıdır; yazın gurbetçi kuyruğu olur.',41.7,27.2,360,'Bulgaristan','Kapıkule kapısı',yaz='Kapıkule@26.36,41.72',goster='edirne kirklareli'),
  M('Kapı deniz kıyısında: **Sarp**. Karşısı Batum. Kimlik kartıyla geçilebilen az sayıda ülkeden biri.',41.3,42.0,360,'Gürcistan','Sarp kapısı',yaz='Sarp@41.55,41.52',goster='artvin rize kars'),
  M('Kara sınırı 1993’ten beri **kapalı**. Açılması için görüşmeler sürüyor; yola çıkmadan güncel duruma bak.',40.2,43.6,360,'Ermenistan','sınır kapalı',goster='kars ani agri_dagi'),
  M('Ana ülkeyle değil, onun ayrı parçası **Nahçıvan** ile sınırımız var: yalnız 18 kilometre kadar. En kısa sınır bu.',39.6,44.3,260,'Azerbaycan','Dilucu kapısı',yaz='Nahçıvan@45.0,39.45',goster='agri_dagi',il='76',iladi='76'),
  M('Aynı çizgi 1639’daki Kasr-ı Şirin Antlaşması’ndan beri **pek az değişti**. Ülkenin en eski sınırı sayılır.',38.6,43.9,460,'İran','Gürbulak kapısı',yaz='Gürbulak@44.1,39.15',goster='van agri_dagi hakkari'),
  M('Dağlık bir sınır. Irak’a giden kamyonların neredeyse hepsi **Habur’dan** geçer; petrol boru hattı da bu yönden gelir.',37.3,42.8,400,'Irak','Habur kapısı',yaz='Habur@42.4,36.85',goster='hakkari mardin'),
  M('**En uzun** kara sınırı: 900 kilometreyi aşar. Batı ucunda Hatay, doğu ucunda Şırnak. Büyük bölümü dümdüz, çünkü yirminci yüzyılda demiryolu hattı boyunca çizildi.',37.0,38.8,800,'Suriye','en uzun sınır',goster='hatay gaziantep urfa mardin'),b='Kara sınırı olan sekiz ülke. Hepsini aç; üçünü sonra soracağım.'),
 S('Tırla Bulgaristan üstünden Almanya’ya gideceksin. Hangi ilden çıkarsın?',['Edirne','Kırklareli','Çanakkale'],'**Kapıkule** Edirne’de. Kırklareli’nin de Bulgaristan’a küçük bir kapısı var, ama tırların yolu Kapıkule.'),
 koy('İğneyi batır',39.0,35.0,1800,110,dict(yer='ankara',ex='İç Anadolu’nun kuzeybatısı.'),dict(yer='izmir',ex='Batı kıyısının ortası.'),dict(yer='adana',ex='Akdeniz’in kuzeydoğu köşesine yakın, denizden biraz içeride.'),dict(yer='diyarbakir',ex='Güneydoğu’da, Dicle kıyısında.'),dict(yer='samsun',b='**Samsun** nerede? Karadeniz kıyısının orta yeri.',ex='Kıyının iki büyük çıkıntısından doğudakine yakın.')))

bolge=D('bolge','Yedi bölge',8,
 dict(t='iskat',h='Bölgeleri boya',b='Türkiye **yedi coğrafi bölgeye** ayrılır. Her birine dokun: sınırı nerede, huyu ne?',en=39.0,boy=35.0,km=1800,yer=[],
  kat=[dict(k='mar',ad='Marmara',b='İki boğazın çevresi. En kalabalık, en sanayileşmiş bölge; yüzölçümü küçük ama nüfusun **üçte birine** yakını burada. İstanbul, Bursa, Kocaeli.'),
   dict(k='ege',ad='Ege',b='Dağlar denize **dik** uzanır, aralarında ovalar var; deniz havası içeri girer. Zeytin, incir, üzüm. İzmir, Muğla, Denizli.'),
   dict(k='akd',ad='Akdeniz',b='**Toros Dağları** denize paralel, kıyı dar ve sıcak. Batısı turizm (Antalya), doğusu pamuk ve liman (Mersin, Adana, Hatay).'),
   dict(k='ica',ad='İç Anadolu',b='Bin metre yüksekte geniş düzlük. Yazı kurak, kışı soğuk. **Buğday**. Ankara, Konya, Kayseri, Eskişehir.'),
   dict(k='kar',ad='Karadeniz',b='Batıdan doğuya ince uzun bir şerit. Dağ denizin hemen arkasında; **her mevsim yağmur**. Fındık, çay. Samsun, Trabzon, Rize.'),
   dict(k='dog',ad='Doğu Anadolu',b='En **yüksek** ve yüzölçümü en büyük bölge; nüfusu az, kışı uzun. Hayvancılık. Erzurum, Van, Malatya.'),
   dict(k='gun',ad='Güneydoğu',b='Güneye açılan sıcak ovalar. Fırat ve Dicle buradan geçip ülkeden çıkar. Gaziantep, Şanlıurfa, Diyarbakır, Mardin.')],
  tur=[dict(b='Dağ denize paralel uzanıyor, kıyı şeridi **dar**, hava **her mevsim yağmurlu**.',kat='kar',ex='Bulutlar kuzeyden gelir, dağa çarpar, yağmuru kıyıya bırakır.',no=dict(akd='Akdeniz’de de dağ kıyıya paralel, ama yazın yağmur yağmaz.')),
   dict(b='Kışın **-25 derece** ölçüldü. Şehir deniz seviyesinden 1.900 metre yukarıda.',kat='dog',ex='Yükseldikçe hava soğur; burası ülkenin damı.',no=dict(ica='İç Anadolu da soğuk olur, ama 1.000 metre dolayındadır.')),
   dict(b='Dağların arasından deniz havası **içeri kadar** giriyor. Zeytinlik, incir bahçesi.',kat='ege',ex='Dağlar denize dik uzandığı için kıyının havası onlarca kilometre içeri işler.')]),
 B('soru','Bölge ne işe yarar?',
  M('Hayır. Bölgenin valisi, belediyesi, sınır tabelası **yoktur**. 1941’de coğrafyacılar bir kongrede, ülkeyi iklim, dağ ve tarıma göre yediye ayırdı. Kitaplarda, hava durumunda ve günlük dilde kullanılır.',t='Resmî bir sınır mı?',bolge='hepsi'),
  M('**İl** resmîdir: 81 tane. Başında vali vardır. İl **ilçelere**, ilçe mahalle ve köylere bölünür. Yolda gördüğün “Nevşehir” tabelası il sınırıdır.',t='Peki resmî olan ne?',sinir=1,kabart=0),
  M('İkiye bölünmüş iller var. Kitaplarda bölge sınırı dağdan geçer, il sınırına uymaz. Afyon’un batısı Ege, doğusu İç Anadolu sayılır. Bu kurstaki haritada her il, **merkezinin** ya da büyük parçasının bölgesine boyandı.',t='Bir il iki bölgede olabilir mi?',il='03 58 46',iladi='03 58 46',sinir=1),
  M('Adına bakınca Ege kıyısındaki **Ayvalık** Ege’de sanılır; ili Balıkesir, Marmara Bölgesi’nde sayılır. Isparta ve Burdur’un denizi yoktur, yine de Akdeniz Bölgesi’ndedir.',t='En çok yanılınan yerler?',goster='ayvalik isparta burdur',bolge='hepsi'),b='Soruya dokun, cevabı açılsın.'),
 ilk('Bu il hangi renkte?',('16','Uludağ’ın eteği, Marmara Bölgesi.'),('48','Bodrum, Marmaris ve Fethiye hep burada: Ege.'),('42','Yüzölçümü en büyük il: İç Anadolu.'),('53','Çayın ili: Karadeniz.'),('65','En büyük gölün kıyısı: Doğu Anadolu.'),('63','Göbeklitepe’nin ili: Güneydoğu.'),bolge='hepsi',b='.'),
 S('Hava durumunda “Güneydoğu’da 42 derece, Doğu Anadolu’da 26” dendi. İki komşu bölge arasında bu fark neden?',['Doğu Anadolu çok daha yüksekte','Güneydoğu denize daha yakın','Doğu Anadolu’da orman çok'],'Her 100 metre yükseldikçe hava yaklaşık yarım derece soğur. Urfa 500 metrede, Erzurum 1.900 metrede.'),tag='Öğren')

plaka=D('plaka','81 il, 81 plaka',8,
 B('adim','Plaka nasıl okunur?',
  dict(t='İlk iki rakam: il',b='**34** İstanbul, **06** Ankara, **35** İzmir. Arabanın nerede **kayıtlı** olduğunu söyler; sahibinin nereli olduğunu değil.',a=dict(p=dict(k='ghplaka',x=240,y=145,s=1.45,no='34',yaz='KR 418'))),
  dict(t='01–67: alfabe sırası',b='Eskiden 67 il vardı ve numaralar **alfabeye** göre verildi: 01 Adana, 02 Adıyaman… 67 Zonguldak. Baş harfi biliyorsan yaklaşık yerini de bilirsin.',a=dict(p=dict(k='ghplaka',x=240,y=145,s=1.45,no='01',yaz='AB 042'))),
  dict(t='68–81: sonradan il olanlar',b='1989’dan sonra 14 ilçe il yapıldı. Sırayla numara aldılar, alfabeye girmediler: 68 **Aksaray** ile başlar, 81 **Düzce** ile biter.',a=dict(p=dict(k='ghplaka',x=240,y=145,s=1.45,no='81',yaz='DZ 099'))),
  dict(t='Sıraya uymayan üç ad',b='Ad sonradan değişti, numara eski adın sırasında kaldı. **33** Mersin: eskiden İçel. **46** Kahramanmaraş: eskiden Maraş. **63** Şanlıurfa: eskiden Urfa.',a=dict(p=dict(k='ghplaka',x=240,y=145,s=1.45,no='33',yaz='MR 330'))),b='Trafikte önündeki arabanın nereden geldiğini okuyabilirsin.'),
 B('kartlar','Sonradan doğan iller',
  M('68 Aksaray, 69 Bayburt, 70 Karaman, 71 Kırıkkale. Hepsi **1989’da** il oldu.',t='1989: dört il',i='68–71',il='68 69 70 71',iladi='68 69 70 71',sinir=1,kabart=0),
  M('72 Batman ve 73 Şırnak, **1990**. İkisi de Güneydoğu’da, Siirt ve Mardin’den ayrıldı.',37.6,41.4,500,t='1990: iki il',i='72–73',il='72 73',iladi='72 73 56 47',sinir=1,kabart=0),
  M('74 Bartın 1991’de; 75 Ardahan ve 76 Iğdır **1992’de**. Ardahan ve Iğdır, Kars’tan ayrıldı.',t='1991–92: üç il',i='74–76',il='74 75 76',iladi='74 75 76',sinir=1,kabart=0),
  M('77 Yalova, 78 Karabük, 79 Kilis, **1995**. Yalova o güne kadar İstanbul’un ilçesiydi.',t='1995: üç il',i='77–79',il='77 78 79',iladi='77 78 79',sinir=1,kabart=0),
  M('80 Osmaniye 1996’da Adana’dan, 81 Düzce **1999’da** Bolu’dan ayrıldı. Düzce, o yılın kasım depreminden bir ay sonra il oldu.',t='1996–99: iki il',i='80–81',il='80 81',iladi='80 81',sinir=1,kabart=0),b='On dört il, on yıl içinde. Haritada nerede olduklarına bak.'),
 ilk('Bu araba nereli?',*[dict(il=a,plaka=p,b=b,ex=e) for a,p,b,e in [
  ('06','ANK 06','Önündeki araba başkentten.','06, **Ankara**. Baş harfi A, numarası küçük.'),
  ('35','İZ 352','Ege’den bir plaka.','35, **İzmir**.'),
  ('01','AD 710','Listenin birincisi. Hangi il?','01, **Adana**: alfabenin başı.'),
  ('61','TS 061','Taraftarının gururla söylediği numara. Karadeniz’de.','61, **Trabzon**.'),
  ('07','ANT 07','Yazın her otoparkta görürsün. A ile başlar, güneyde.','07, **Antalya**.'),
  ('27','GZ 27','Baklavanın şehri. G harfi.','27, **Gaziantep**.'),
  ('42','KN 442','Yüzölçümü en büyük il. K harfinin sonları.','42, **Konya**.'),
  ('55','SM 519','19 Mayıs’ın şehri. S harfi.','55, **Samsun**.'),
  ('81','DZ 811','Listenin sonuncusu; İstanbul–Ankara arasında.','81, **Düzce**, 1999.'),
  ('65','VN 650','V harfi, en doğuda.','65, **Van**.')]]),
 S('Park yerinde 67 plakalı bir araba var. Alfabe kuralını bilen biri ne der?',['Zonguldak; Z harfi, ilk listenin sonu','Batman; yeni illerden','Iğdır; listenin ortasından'],'67, eski listenin sonuydu: **Zonguldak**. 68’den sonrakiler yeni illerdir.'),tag='Yap')

iklim=D('iklim','Yağmur nerede kalıyor?',9,
 A('Kuzeyden güneye bir kesit',
  K('Ülkeyi bıçakla kuzeyden güneye kesip yandan bakıyorsun. Sağda **Karadeniz**, solda **Akdeniz**. Ortada, bin metre yüksekte düz bir tabak: **İç Anadolu**.'),
  K('Tabağın iki kenarı dağ. Kuzeyde **Kuzey Anadolu Dağları**, güneyde **Toroslar**. İkisi de kıyıya paralel uzanır, denizin hemen arkasından yükselir.'),
  K('Denizden gelen ıslak hava dağa çarpar, yükselir, soğur, **yağmurunu kıyıya bırakır**. Rize’ye yılda 2.200 milimetre su düşer: her metrekareye iki tondan fazla.',yagmur=1),
  K('Dağın arkasına kuru hava geçer. Konya’ya yılda 300 milimetre kadar düşer, Rize’nin **yedide biri**. Bozkır bu yüzden bozkırdır.',yagmur=1,kaz=1),
  M('Haritada aynı şey: koyu kahverengi yüksek yer, açık yeşil alçak ova. Kıyıda ince bir şerit yeşil, hemen arkası dağ. **Ege’de** ise dağlar denize dik uzanır; deniz havası vadilerden içeri girer.',38.6,30.5,900,goster='rize konya izmir'),
  M('Doğuya gittikçe zemin yükselir. En tepede **Ağrı Dağı**, 5.137 metre. Kars’ta nisanda kar yağarken Antalya’da denize girilebilir.',39.2,40.0,900,goster='agri_dagi erzurum kars van')),
 dict(t='tani',h='Aynı gün, üç şehir',tur=[
  dict(b='Temmuz. Bir şehirde günlerdir **ince yağmur** var, yamaçlar yemyeşil, güneş yok.',a=K('',yagmur=1)['a'],o=['Rize','Konya','Antalya'],ex='Doğu Karadeniz yazın da yağmurludur. Çay bunun için orada yetişir.',no=['','Konya’da temmuzda günlerce yağmur olmaz.','Antalya’nın yağmuru **kışın** yağar, yazı kurudur.']),
  dict(b='Aynı gün başka bir şehir: gündüz 34 derece, **gece 14**. Hava kuru, ufuk dümdüz.',a=K('',kaz=1)['a'],o=['Konya','Rize','Mersin'],ex='Kuru hava ısıyı tutmaz; bozkırda gece ile gündüz arası açılır.',no=['','Rize nemlidir, gece de ılık kalır.','Mersin’de deniz ve nem geceyi sıcak tutar.']),
  dict(b='Otobüs sıcak kıyıdan kalktı, iki saat **dağ tırmandı**, tünellerden geçti, birden bozkıra çıktı.',a=M('',37.4,34.0,560,rota='34.64,36.81 34.90,37.00 34.87,37.42 34.62,37.75 34.68,37.97',goster='mersin nigde')['a'],o=['Mersin’den Niğde’ye','Trabzon’dan Rize’ye','İzmir’den Manisa’ya'],ex='Toroslar’ı aşan eski geçit **Gülek Boğazı**. Bugün O-21 otoyolu yanından geçer.',no=['','İkisi de kıyıda; dağ aşılmaz.','Arada küçük bir dağ var, ama öbür yanı da Ege ovası.'])]),
 B('kartlar','Beş büyük su',
  M('Kaynağı da ağzı da Türkiye’de olan **en uzun** ırmak: 1.355 kilometre. Sivas’tan çıkar, büyük bir yay çizip Samsun yakınında Karadeniz’e dökülür.',39.9,35.2,800,'Kızılırmak','en uzun',irmak='kizilirmak',goster='sivas ankara samsun'),
  M('Erzurum ve Ağrı’dan inen iki kol birleşir, Suriye’ye geçer. Üstünde **Keban, Karakaya, Atatürk** barajları: elektriğin ve sulamanın kaynağı.',38.4,39.3,800,'Fırat','barajlar ırmağı',irmak='firat murat',goster='elazig urfa'),
  M('Diyarbakır’ın surlarının altından geçer, Irak’a iner. Fırat ile arasındaki topraklara **Mezopotamya**, yani “iki ırmak arası” denir.',37.7,41.0,560,'Dicle','Mezopotamya’nın doğusu',irmak='dicle firat',goster='diyarbakir hasankeyf mardin'),
  M('Eskişehir ve Ankara’nın arasından kıvrılıp Karadeniz’e çıkar. Kurtuluş Savaşı’nda ordu 1921’de **bunun gerisinde** direndi.',40.2,31.0,560,'Sakarya','savaşın hattı',irmak='sakarya',goster='ankara eskisehir sakarya'),
  M('En büyük göl, 3.700 kilometrekare. Suyu **sodalı**: ayran gibi köpürür, sabunsuz çamaşır yıkanır. Dışarı akan ırmağı yok, çünkü bir yanardağın lavı önünü kapattı.',38.6,42.9,330,'Van Gölü','çıkışı olmayan göl',goster='van akdamar nemrut_krater'),b='Adını haberlerde ve coğrafya sorularında en çok duyacağın beş su.'),
 B('soru','Neden bu kadar deprem oluyor?',
  M('Türkiye küçük bir levhanın, **Anadolu levhasının** üstünde. Güneyden Arap levhası iter, kuzeyde Avrasya durur. Anadolu ikisinin arasından yılda 2–2,5 santim **batıya** kayar.',t='Yer neden hareket ediyor?'),
  M('Kayma iki uzun kırık boyunca olur. **Kuzey Anadolu Fayı** Bingöl’den Marmara’ya uzanır; 1939 Erzincan ve 17 Ağustos 1999 İzmit depremleri onun üstünde.',40.2,34.0,1400,t='En ünlü kırık hangisi?',hat='kaf',goster='erzincan kocaeli bolu',kabart=1),
  M('**Doğu Anadolu Fayı**, Bingöl’den Hatay’a iner. 6 Şubat 2023’te aynı gün 7,7 ve 7,6 büyüklüğünde iki deprem oldu; 11 il yıkım gördü, 50 binden çok insan öldü.',38.0,37.8,900,t='2023’te ne oldu?',hat='daf',goster='maras hatay malatya gaziantep'),
  M('Büyük fayların uzağında kalan yerler daha sakin: Konya’nın güneyi, Karaman, Mersin’in batısı, Karadeniz’in orta kıyısı. Ama hiçbir ilde “deprem olmaz” denmez; asıl fark **binanın sağlamlığıdır**.',t='Güvenli yer var mı?',hat='kaf daf',goster='konya mersin sinop')),
 S('Haberde “Kuzey Anadolu Fayı üzerinde 5,1” dendi. Aşağıdakilerden hangisi olabilir?',['Bolu','Antalya','Şanlıurfa'],'Fay Bingöl, Erzincan, Tokat’ın kuzeyi, **Bolu**, Düzce ve İzmit çizgisinden Marmara Denizi’ne girer.'),tag='Öğren')

# ═════════ 2. Batı
marmara=D('marmara','Marmara: boğazların çevresi',10,
 gez('Boğazdan boğaza','On bir il, bir iç deniz. Kuzeyi Trakya, güneyi Uludağ. **Noktalara dokun.**',40.6,28.4,560,'istanbul edirne kirklareli tekirdag canakkale gelibolu truva bozcaada bursa uludag iznik yalova kocaeli sakarya balikesir ayvalik bilecik',
  [('Mimar Sinan “ustalık eserim” dediği camiyi hangi şehirde yaptı? Osmanlı’nın **İstanbul’dan önceki** başkenti.','edirne','Selimiye Camii, 1575. Başkentler sırayla Bursa, Edirne, İstanbul.','Bulgaristan sınırında.'),
   ('Yemeği **İskender**, fabrikası otomobil, dağı kayak merkezi.','bursa','Döneri tereyağıyla buluşturan usta burada yaşadı. Fabrikalar 1970’lerden beri burada.','Uludağ’ın eteği.'),
   ('Osmanlı camilerindeki **mavi çiniler** hangi kasabadan çıktı?','iznik','Bugün küçük bir göl ilçesi. Selçuklu’ya, bir süre Bizans’a da başkent oldu.','Bursa’nın doğusunda bir göl.'),
   ('Yunan destanındaki **tahta atın** şehri.','truva','Çanakkale’nin güneyinde. Şehrin rıhtımındaki at, 2004 tarihli filmden kalma.','Çanakkale Boğazı’nın güney ağzı.')],enaz=11),
 B('oku','Çanakkale’de bir gün',
  M('İstanbul’dan sabah çıktın, Tekirdağ’ı geçtin. Boğaza varınca karşına kırmızı kuleli bir köprü çıkar. **1915 Çanakkale Köprüsü**, 2022’de açıldı; iki kulesi arasındaki 2.023 metre, açıldığında dünya rekoruydu. Ondan önce herkes feribot beklerdi.',40.3,26.6,120,goster='canakkale gelibolu',g='canakkale'),
  dict(t='Yarımada',b='Köprünün batısı **Gelibolu Yarımadası**. 1915’te İngiltere ve Fransa, İstanbul’a ulaşmak için önce gemilerle boğazı zorladı, geçemedi. Sonra karaya asker çıkardı. Sekiz buçuk ay sonra çekildiler. İki taraftan yüz binden çok insan burada öldü.',g='tr-gelibolu'),
  dict(t='Sessiz yer',b='Conkbayırı’ndan bakınca Anzak Koyu ayağının altındadır. **Anzak**, Avustralya ve Yeni Zelanda askerlerinin adı. Torunları her 25 Nisan’da şafakta aynı koya gelir. Yarımada millî park; mezarlıklar ve siperler yan yana.'),
  M('Öğleden sonra feribotla karşıya, Çanakkale merkezine geçersin. Yarım saat güneyde **Truva**. Üst üste dokuz şehir; hangisinin destandaki olduğu hâlâ tartışılır. Akşam için Geyikli’den Bozcaada’ya.',39.98,26.25,90,'Üç bin yıl önce',goster='truva bozcaada canakkale',g='truva')),
 soh('Yol tarifi','Selin','İstanbul’dan hafta sonu kaçmak istiyor',
  (['Cumartesi sabah çıkıp akşam döneceğim. Göl, orman, temiz hava. Neresi?'],('Sapanca ya da İznik: ikisi de 2 saat civarı.','İznik’i seçtim, göl kıyısında balık yedim. Surlar da varmış.','Günübirlik için **iki saatlik çember** idealdir.',1),('Kaş’a git, denizi harika.','10 saat yol gösteriyor!','Kaş, Antalya’nın batısında; günübirlik olmaz.',0)),
  (['Kışın bir de kayak denemek istiyorum. En yakını?'],('Uludağ. Bursa’dan teleferikle çıkarsın.','Dizim ağrıyor ama çok eğlendim.','İstanbul’a en yakın büyük kayak merkezi.',1),('Palandöken.','Erzurum mu? Uçak bileti baktım, vazgeçtim.','Karı çok iyi ama 1.200 kilometre doğuda.',0)),
  (['Bir de “Yalova’da kaplıca” dediler. Arabam yok, nasıl giderim?'],('Yenikapı ya da Pendik’ten feribota bin.','Bir saatte karşıdaydım!','İzmit Körfezi’ni dolanmak yerine **denizden** geçmek kısa.',1),('Otobüsle Edirne üstünden.','Edirne ters yönde değil mi?','Edirne batıda, Yalova güneydoğuda kalır.',0))),
 koy('Marmara, yazısız',40.6,28.4,560,45,dict(yer='edirne',ex='Kuzeybatı köşesi, üç ülkenin buluştuğu yer.'),dict(yer='bursa',ex='Marmara’nın güneyi, dağın kuzey eteği.'),dict(yer='canakkale',ex='Güneybatıdaki boğazın kıyısı.'),dict(yer='kocaeli',b='**İzmit** nerede?',ex='Marmara’nın doğuya uzanan ince körfezinin ucu.')),tag='Yap')

ege=D('ege','Ege: ovalar ve antik kentler',10,
 A('Neden bu kadar çok antik kent?',
  M('Ege’de dağlar denize **dik** uzanır. Aralarındaki uzun ovalardan ırmaklar akar: su, verimli toprak ve denize açılan düz bir yol.',38.3,28.3,520,irmak='menderes',yaz='Büyük Menderes@28.6,37.55',goster='izmir aydin denizli'),
  M('Her ovanın ağzında bir liman kenti doğdu: Bergama, Smyrna yani bugünkü İzmir, **Efes**, Milet. İpek ve baharat doğudan karayla gelir, buradan gemiye binerdi.',38.3,27.6,330,goster='bergama izmir efes kusadasi',yaz='Milet@27.28,37.53'),
  M('**Efes** Roma’nın Asya eyaletinin başkenti oldu. Kütüphanesinin yüzü bugün de ayakta; ama şehir terk edilmiş.',37.95,27.36,60,g='efes',goster='efes kusadasi'),
  M('Çünkü ırmak denize durmadan **toprak taşıdı**. Liman doldu, bataklık oldu, sıtma yayıldı, ticaret kesildi. Bugün deniz Efes’ten 5–6 kilometre uzakta.',37.95,27.30,40,goster='efes',yaz='eski liman@27.325,37.95|bugünkü kıyı@27.22,37.965'),
  M('İzmir’in körfezi de doluyordu. 1886’da **Gediz ırmağının yatağı** değiştirildi, ağzı kuzeye alındı. İzmir bu yüzden hâlâ liman, Efes ise müze.',38.5,27.0,120,goster='izmir manisa',yaz='Gediz’in yeni ağzı@26.85,38.72')),
 gez('Kıyı ve arkası','Sekiz il. Kıyıda tatil kasabaları, arkada üzüm, incir ve dokuma.',38.3,28.6,560,'izmir cesme efes bergama manisa sardes kusadasi aydin denizli pamukkale usak kutahya afyon',
  [('Kağıdın bulunmadığı yerde derinin üstüne yazılır: **parşömen**. Adını hangi şehirden aldı?','bergama','Pergamon’un kütüphanesi İskenderiye’ninkiyle yarışırdı.','İzmir’in kuzeyi.'),
   ('Sıcak su yamaçtan akıyor, geçtiği yeri **bembeyaz** kireç kaplıyor.','pamukkale','Kireçli su havayla buluşunca karbondioksitini bırakır, kireç çöker.','Denizli’nin hemen kuzeyi.'),
   ('Rüzgâr sörfü tahtanı aldın, İzmir’den **yarımadanın ucuna** gidiyorsun.','cesme','Alaçatı’nın koyu sığ, rüzgârı düzenlidir.','En batıdaki nokta.'),
   ('Cebindeki bozuk paranın atası **2.600 yıl** önce nerede basıldı?','sardes','Lidyalılar altın ve gümüş karışımından küçük parçalara damga vurdu.','İzmir ile Uşak arasında.')],enaz=9),
 B('kartlar','İzmir’de bir gün',
  F('Konak Meydanı’ndaki **Saat Kulesi** 1901’de dikildi; şehrin simgesi. Arkasında **Kemeraltı**: Kapalıçarşı’nın üstü açık hâli.','izmir','Konak','buluşma yeri'),
  M('Denize paralel uzun yürüyüş yolu. Akşam herkes çimene oturur, gün batımını bekler. **Alsancak** semtinin önü.',38.43,27.13,30,'Kordon','akşam',g='x-kordon'),
  M('Fırından sabah çıkan yağlı, kat kat hamur: **boyoz**. İspanya’dan göçen Yahudilerin getirdiği anlatılır. Yanında haşlanmış yumurta. **Kumru** ise nohut mayalı ekmekle yapılan sıcak sandviç.',38.42,27.1,60,'Boyoz ve kumru','kahvaltı',goster='izmir cesme',g='x-boyoz'),
  M('Vapurla on beş dakikada karşı kıyıya. **Karşıyaka** ayrı bir çarşı, ayrı bir takım, tatlı bir çekişme. İzmir’de gerçek İzmirli tartışması buradan çıkar.',38.44,27.12,26,'Karşıyaka','körfezin öbür yanı',g='x-karsiyaka'),b='İzmir merkezinden kopmadan dört durak.'),
 koy('Ege, yazısız',38.3,28.4,560,45,dict(yer='izmir',ex='Körfezin dibi.'),dict(yer='pamukkale',ex='Kıyıdan 200 kilometre içeride, Denizli’de.'),dict(yer='bergama',ex='İzmir’in kuzeyi.'),dict(yer='afyon',ex='Ege’nin iç ucu, yolların kavşağı.')),
 S('Aydın’dan bir tüccar yurt dışına konteynerle kuru meyve yolluyor. Büyük olasılıkla ne?',['Kuru incir','Kuru kayısı','Fındık'],'İncir Büyük Menderes Ovası’ndan. **Kayısı** Malatya’dan, **fındık** Ordu ve Giresun’dan. Üçünde de Türkiye dünyada ilk sırada.'),tag='Yap')

mavi=D('mavi','Mavi yol: Bodrum’dan Alanya’ya',10,
 dict(t='isyol',h='Kıyı boyunca',b='Tekneyle Bodrum’dan yola çıkıyorsun, yüzün **doğuya** dönük. Solunda kara, sağında deniz. Yaklaşık 600 kilometre kıyı, on bir durak.',arac='vapur',km=230,ileri='Doğuya devam',
  yol=[[27.43,37.02],[27.30,36.95],[27.36,36.66],[27.70,36.62],[28.05,36.62],[28.28,36.80],[28.45,36.72],[28.62,36.76],[28.80,36.62],[29.02,36.60],[29.08,36.53],[29.02,36.33],[29.25,36.20],[29.62,36.16],[29.98,36.18],[30.15,36.22],[30.42,36.18],[30.52,36.38],[30.62,36.65],[30.70,36.86],[31.00,36.82],[31.38,36.74],[31.70,36.62],[31.98,36.52]],
  dur=[dict(yer='bodrum',b='Beyaz evler, bougainvillea, kale. Kalede sergilenen **Uluburun** batığı 3.300 yaşında: içinden bakır, cam ve bir de altın mühür çıktı.',sol='Bodrum Kalesi',sag='Yunan adası Kos, 20 dakika uzakta'),
   dict(yer='datca',b='Yarımadanın ucu **Knidos**. Fotoğraftaki dar kara parçasının bir yanı Ege, öbür yanı Akdeniz: haritadaki ad burada değişir.',sol='Knidos’un iki limanı'),
   dict(yer='marmaris',b='Çam ormanı suya kadar iner. Dünyadaki **çam balının** çoğu bu bölgeden çıkar; arı, çamdaki küçük bir böceğin salgısını toplar.',sol='Marmaris koyu'),
   dict(yer='dalyan',b='Tekne kanala giriyor. Kayada, 2.400 yıl önce oyulmuş **Kaunos** kral mezarları. Kanalın ağzında İztuzu kumsalı: geceleri kapalıdır, çünkü kaplumbağa yumurtlar.',sol='Kaya mezarları'),
   dict(yer='fethiye',b='**Ölüdeniz**: ağzı kumla kapanmış lagün, dalga girmez. Tepedeki Babadağ’dan atlayan paraşütler buraya iner. 500 kilometreyi aşan Likya Yolu yürüyüşü de burada başlar.',sol='Babadağ, 1.969 metre'),
   dict(yer='kas',b='Kıyı dikleşti; otel yapacak düz yer yok, o yüzden küçük kaldı. Karşıdaki **Meis** Yunan adası, iki kilometre açıkta.',sol='Kaş, arkasında 1.500 metrelik duvar',sag='Meis adası'),
   dict(yer='demre',b='Suyun altında merdivenler, duvarlar: depremle **batan** Likya evleri. Burada yüzmek yasak, tekneden bakılır.',sol='Kaleköy: yalnız denizden gidilen köy',sag='Kekova Adası'),
   dict(yer='olympos',b='Gece yukarı bak: yamaçta küçük alevler. Kayadan sızan gaz **binlerce yıldır** yanıyor. Denizciler bunu fener gibi kullanırdı.',sol='Yanartaş'),
   dict(yer='antalya',b='Uçurumun üstünde bir şehir. Aşağıda Roma’dan beri kullanılan küçük liman, yukarıda **Kaleiçi’nin** dar sokakları.',sol='Kaleiçi',sag='Körfez'),
   dict(yer='side',b='Dağlar geri çekildi, uzun **kumsal** başladı. Büyük tatil köyleri bu yüzden burada. Yakındaki Aspendos’un tiyatrosunda yazın opera sahnelenir.',sol='Apollon Tapınağı'),
   dict(yer='alanya',b='Kale tepesi denize burun gibi uzanır. Altındaki **Kızılkule** ve tersane Selçuklulardan. Bahçelerde muz: Türkiye’nin en sıcak kışı bu kıyıda.',sol='Kızılkule')]),
 dict(t='tani',h='Hangi koydasın?',tur=[
  dict(b='Tepeden baktın: **turkuaz bir cep**, ağzında kumdan bir dil.',g='tr-fethiye',o=['Ölüdeniz','Kekova','Bodrum'],ex='Kum dili dalgayı keser; adı bu yüzden **ölü** deniz.',no=['','Kekova’da kumsal yok, batık duvar var.','Bodrum’un simgesi kalesidir.']),
  dict(b='Sabahın beşi. Görevli “fenerini kapat, **iz** üstüne basma” diyor.',a=M('',36.6,29.7,420,goster='dalyan antalya kas')['a'],o=['İztuzu, Dalyan','Konyaaltı, Antalya','Kaputaş, Kaş'],ex='Yavru kaplumbağa denizi, suda parlayan **ışıktan** bulur. El feneri onu karaya çeker.',no=['','Şehir kumsalı; kaplumbağa yuvası için sakin değil.','Küçük bir çakıl koyu.'])]),
 koy('Mavi yol, yazısız',36.7,29.6,520,45,dict(yer='bodrum',ex='Yolun batı ucu.'),dict(yer='kas',ex='Kıyının güneye en çok sarktığı yer.'),dict(yer='antalya',ex='Körfezin en iç noktası.'),dict(yer='marmaris',ex='Datça yarımadasının kökü.'),dict(yer='alanya',ex='Antalya’nın doğusundaki burun.')),
 S('Temmuz ortası. Araban yok, Kaş’a gideceksin, İstanbul’dan uçacaksın. Hangi iki havalimanından biri işini görür?',['Dalaman ya da Antalya','Milas–Bodrum ya da İzmir','Gazipaşa ya da Çukurova'],'Kaş ikisinin **ortasında**: Dalaman 2,5, Antalya 3 saat. Kıyı yolu virajlı; kilometreye değil saate bak.'),tag='İzle')

akdeniz=D('akdeniz','Toroslar’ın iki yüzü',9,
 gez('Doğu Akdeniz ve göller','Antalya’dan sonra kıyı değişir: tatil köyü azalır, **liman, sera ve pamuk** başlar. Dağın arkasında ise göller var.',37.1,33.8,680,'antalya alanya isparta burdur mersin kizkalesi adana osmaniye iskenderun hatay maras',
  [('Mayıs sabahı, güneş doğmadan tarlada çiçek toplanıyor. Kazanlarda **gül yağı**.','isparta','Güneş yükselince yağ uçar; o yüzden şafakta toplanır.','Göller yöresi, denizden içeride.'),
   ('Lavaş içinde ince doğranmış et: **tantuni**. Limanda dev vinçler.','mersin','Tantuni sac tavada su sıçratılarak pişer.','Adana’nın batısındaki liman.'),
   ('Dondurmayı **çatal bıçakla** kesiyorsun.','maras','Salep ve uzun dövme, erimeyi geciktirir.','Doğu ucu, dağların eteği.'),
   ('Bembeyaz kıyılı, **turkuaz** bir göl. İçindeki mineral Mars’taki bir kraterle karşılaştırıldı.','burdur','Salda. NASA, Jezero kraterindeki kayaları anlamak için burayı inceledi.','Isparta’nın batısı.')],enaz=8),
 B('soru','Yayla nedir, neden çıkılır?',
  M('Çukurova yazın 40 derece ve nemlidir. Dağa bir saat tırmanınca hava **15 derece** serinler. Bu yüzden Adanalı da Mersinli de yazın yukarı, dağdaki serin düzlüğe, yani **yaylaya** taşınır.',37.2,34.9,300,'Neden yukarı?',goster='adana mersin nigde'),
  M('Eskiden hayvanla çıkılırdı. **Yörükler** kışı kıyıda, yazı dağda geçirir, keçi kılından kara çadırda yaşardı. Bugün bunu sürdüren az aile kaldı; ama yazlık evin yaylada olması aynı alışkanlık.',36.9,32.5,500,'Kimler giderdi?',goster='antalya alanya mersin'),
  M('Karadeniz’de de yayla var, ama sebep başka: kıyıda düz otlak **yoktur**. Hayvan yazın dağın üstündeki çayıra çıkar. Yağmurlu, sisli, yeşil; Toros yaylası ise kuru ve sedirli.',40.7,40.3,420,'Karadeniz yaylasıyla farkı?',goster='trabzon rize ayder')),
 soh('Adana’da ilk akşam','Garson','Kebapçıda, menü önünde',
  (['Hoş geldiniz. Adana mı, Urfa mı?'],('Acı severim, Adana olsun.','Zırhta çekilmiş, közde biber yanında.','İkisi de şişe sarılmış kıyma. **Adana acılı**, Urfa acısız ya da az acılıdır.',1),('Fark etmez, ikisi aynı.','Aman abi, burada öyle deme!','Biri acılı, biri acısız. Adanalıya söylenmeyecek cümle.',0)),
  (['Yanına ne içersiniz? Şalgamımız var, acılı acısız.'],('Acısız şalgam alayım.','İlk kez içiyorsanız iyi seçim.','**Şalgam**: mor havucun mayalanmış suyu. Ekşi ve tuzlu; tatlı bir içecek bekleme.',1),('Kola yok mu?','Var da… bir yudum tattırayım, beğenmezseniz kola getiririm.','Kola da olur; ama yerel eşlikçi şalgamdır.',1)),
  (['Masaya gelen salata, ezme, soğan ikram. Ekmek de.'],('Teşekkürler, hepsinden alayım.','Afiyet olsun, bitince tazeleriz.','Kebapçıda küçük tabaklar çoğu yerde **fiyata dahildir**. Emin değilsen baştan sor; ayıp değil.',1),('Ben bunları istemedim.','İkramımız efendim, ücreti yok.','Güneyde sofra böyle kurulur.',0))),
 koy('Güney kıyısı',37.0,33.5,760,55,dict(yer='mersin',ex='Çukurova’nın batı kapısı.'),dict(yer='hatay',b='**Antakya** nerede?',ex='Güneye sarkan parmağın ucu, Suriye sınırı.'),dict(yer='isparta',ex='Antalya’nın kuzeyi, göllerin arası.'),dict(yer='maras',ex='Toroslar’ın doğu ucu.')),tag='Yap')

# ═════════ 3. Orta ve kuzey
ic=D('ic','İç Anadolu: bozkırın şehirleri',9,
 B('oku','Boş sanılan orta',
  M('Uçaktan bakınca sarı bir düzlük, arada bir köy. Kıyıdan gelen “burada ne var?” der. Oysa Hititler, Frigler, Selçuklular ve Cumhuriyet, dördü de **merkezini** buraya kurdu.',39.1,33.6,680,goster='ankara konya gordion hattusa kayseri sivas'),
  dict(t='Neden orta?',b='Orta demek yolların kesiştiği yer demek. Doğudan gelen kervan da, batıdan gelen ordu da buradan geçerdi. Düzlükte tahıl yetişir, atlı ordu rahat hareket eder, denizden gelen donanma ulaşamaz. **1920’de** Ankara’nın seçilme nedenlerinden biri de buydu.'),
  M('Kasaba büyüklüğündeki Ankara, yüz yılda beş milyonu geçen bir şehir oldu. Eski çekirdeği **Kale ve Ulus**, yeni merkezi **Kızılay**, simgesi Anıtkabir. Anadolu Medeniyetleri Müzesi, bu kurstaki bütün eski halkları tek çatı altında gösterir.',39.92,32.85,50,'Ankara',goster='ankara',g='ankara'),
  dict(t='Konya',b='Selçukluların başkentiydi. **Mevlana** burada yaşadı; yeşil çinili kubbesi şehrin simgesi. 17 Aralık haftasında sema törenleri olur. Yemeği: bir metre boyunda, incecik **etli ekmek**.',g='tr-konya'),
  dict(t='Eskişehir',b='Porsuk Çayı temizlendi, üstüne köprüler, kıyısına kahveler geldi. Şehrin yaş ortalamasını öğrenciler düşürür. Sokakta satılan **çibörek**, Kırım’dan göçen Tatarların getirdiği kıymalı, ince hamurlu börektir.',g='tr-eskisehir')),
 gez('Bozkırda gez','Aralarında uzun, düz yollar var. Dağ olarak **Erciyes** ve Hasan Dağı yükselir; ikisi de sönmüş yanardağ.',38.9,34.2,700,'ankara eskisehir konya catalhoyuk tuzgolu kayseri kapadokya ihlara gordion sivas nigde hattusa',
  [('Bir düğüm vardı; çözen Asya’ya hükmedecekti. İskender **kılıçla** kesti.','gordion','Friglerin başkenti, Ankara’nın batısında.','Sakarya ırmağının yanı.'),
   ('Evlerin arasında sokak yok. İçeri **damdan**, merdivenle iniyorsun.','catalhoyuk','9 bin yıl önce binlerce kişi böyle yaşıyordu.','Konya’nın güneydoğusu.'),
   ('Ağustosta ayakkabını çıkarıp **beyaz** bir gölün üstünde yürüyorsun.','tuzgolu','Yazın su buharlaşır, tuz kabuğu ortaya çıkar.','Ankara ile Aksaray arası.'),
   ('Aslanlı Kapı’dan giriyorsun. Buranın kralı, **Mısır firavunuyla** barış antlaşması yaptı.','hattusa','Antlaşmanın Hattuşa’da bulunan kil tableti İstanbul’daki Arkeoloji Müzeleri’nde.','Ankara’nın doğusu, Çorum ili.')],enaz=8),
 koy('Bozkır, yazısız',38.9,34.2,700,60,dict(yer='konya',ex='Tuz Gölü’nün güneybatısı.'),dict(yer='kayseri',ex='Erciyes’in kuzey eteği.'),dict(yer='sivas',ex='İç Anadolu’nun doğu ucu.'),dict(yer='eskisehir',ex='Ankara’nın batısı, İstanbul yolu üstü.')),
 S('Ankara’dan Kapadokya’ya arabayla gidiyorsun. Yol üstünde, hiç sapmadan görebileceğin yer hangisi?',['Tuz Gölü','Çatalhöyük','Eskişehir'],'Ankara–Aksaray yolu gölün **kıyısından** geçer. Çatalhöyük daha güneyde, Eskişehir ise ters yönde.'),tag='Öğren')

kapadokya=D('kapadokya','Kapadokya nasıl oluştu?',9,
 B('adim','Peribacasının yapılışı',
  PB('Milyonlarca yıl önce Erciyes, Hasan Dağı ve çevredeki yanardağlar patladı. Her patlama ovaya **kül** yağdırdı.','Yanardağ',kul=0.25),
  PB('Kül kat kat birikti, sıkıştı, yumuşak bir kayaya döndü: **tüf**. Tırnakla çizilir, bıçakla oyulur. Kalınlığı yer yer yüz metreyi geçer.','Kül kayası',kul=1),
  PB('Son patlamalarda üstüne sert **lav** aktı. Şimdi yumuşak pastanın üstünde sert bir kapak var.','Sert kapak',kul=1,lav=1),
  PB('Yağmur ve seller kapaktaki çatlaklardan girdi, alttaki yumuşak tüfü yıkadı. Kapağın koruduğu yer **ayakta kaldı**, gerisi vadi oldu.','Su işe başladı',kul=1,lav=1,asin=0.6),
  PB('Sonuç: başında şapka gibi sert taş duran kuleler. Şapka düşünce kule de birkaç yüzyılda erir. İnsanlar yumuşak kayaya **ev, güvercinlik ve kilise** oydu.','Peribacası',kul=1,lav=1,asin=1,kapi=1),b='Yanardağ, kül, lav, su. Dört malzeme, milyonlarca yıl.'),
 S('Rehber iki kule gösteriyor: birinin tepesinde koyu renk sert taş var, ötekinin yok. Hangisi daha çabuk aşınır?',['Tepesinde sert taş olmayan','Tepesinde sert taş olan','İkisi aynı hızda'],'Sert taş yağmuru keser. Şapkası düşen kule korumasız kalır, sivrilip **kaybolur**.'),
 gez('Yörenin içi','Kapadokya bir ilin ya da ilçenin adı değil. Gezilecek yerlerin çoğu **30 kilometrelik** bir çemberin içinde.',38.55,34.75,110,'kapadokya urgup avanos uchisar derinkuyu ihlara',
  [('Baskın haberi geldi. Köy halkı erzakıyla **yerin altına** iniyor, taş tekerleği yuvarlayıp kapıyı kapatıyor.','derinkuyu','Buna benzer onlarca yeraltı yerleşimi bulundu; bazıları tünelle birbirine bağlı.','Güneyde.'),
   ('Çömlekçi ayağıyla tornayı çeviriyor. Kil, arkadaki **kırmızı ırmaktan**.','avanos','Kızılırmak’ın rengi de adı da bu kilden.','Kuzeyde, ırmağın kıyısı.'),
   ('Vadinin dibinde dere, iki yanında 100 metre duvar. Duvarda **kaya kiliseleri**.','ihlara','Kapadokya’nın güneybatı ucu; Aksaray iline bağlı.','Haritanın güneybatısı.')]),
 B('kartlar','Balona binecek misin?',
  F('Balon güneş doğarken, rüzgâr **en azken** kalkar. Pilot yönü seçemez; yalnız yükselip alçalarak farklı esen rüzgârı arar. İniş yerine kamyonet gelir.','kapadokya','Nasıl uçar?','şafakta'),
  M('Uçuş kararını pilot değil, sivil havacılık görevlileri verir. Rüzgâr biraz artarsa **iptal** olur ve para geri verilir. Kışın iptal çoktur; en az iki sabahın olsun.',38.55,34.9,160,'İptal olursa?','iki gece kal',goster='kapadokya kayseri ihlara'),
  M('Binmesen de olur. Saat beş buçukta bir tepeye çık: **yüzden çok balon** yanından geçer. Göreme çevresindeki gün doğumu tepesi bedava sayılır.',38.64,34.84,20,'Yerden izlemek','bedava',g='x-balon'),b='Yörenin en pahalı işi. Karar vermeden önce üç şey bil.'),tag='Öğren')

batikar=D('batikar','Batı Karadeniz: orman ve konaklar',8,
 gez('Bolu’dan Samsun’a','Dağlar kıyıya paralel sıralanır; aralarında orman ve küçük şehirler. İstanbul ve Ankara’dan **hafta sonu** gidilen yer.',41.2,33.8,520,'bolu zonguldak safranbolu amasra kastamonu sinop samsun amasya',
  [('Madenci bareti, çelik fabrikası. Şehir **kömürün** üstünde büyüdü.','zonguldak','Kömür 1800’lerde bulundu, ocaklar 1848’de işletilmeye başladı.','Kıyının batı ucu.'),
   ('Nehrin kıyısında ahşap konaklar, tepelerinde kayaya oyulmuş **krallar**.','amasya','Pontus krallarının mezarları. Şehir, Osmanlı şehzadelerinin de okuluydu.','Samsun’un güneyi, içeride.'),
   ('Adını, bir gramı için **150 çiçek** toplanan baharattan alan kasaba.','safranbolu','Safran, çiğdeme benzeyen çiçeğin üç kırmızı telidir.','Karabük’ün yanı.'),
   ('Türkiye’nin **en kuzey** ucu bu ilde.','sinop','İnceburun. Merkez ise dar bir boynun üstünde: iki yanı deniz.','Kıyının kuzeye en çok çıktığı yer.')]),
 B('kartlar','Üç kasaba, üç gün',
  F('18. ve 19. yüzyıldan bin beş yüzden çok konak. Alt kat taş, üst kat sokağa **çıkma** yapar. Kışın çarşıya, yazın yukarıdaki bağ evine taşınılırdı.','safranbolu','Safranbolu','1. gün'),
  F('Bir yarımadanın iki yanında iki koy. Köprüyle bağlı küçük adada balıkçılar. Salatası yirmi çeşit yeşillikle, **balık** yanında gelir.','amasra','Amasra','2. gün'),
  F('Göl kıyısında yürüyüş, sonbaharda kayınlar kızarır. Yazın piknikçi, kışın kar. **Yedigöller** ormanın daha derininde, yolu daha zor.','bolu','Abant','3. gün'),b='Ankara’dan ya da İstanbul’dan çıkıp dönmek için sık yapılan tur.'),
 soh('Samsun’dan kahvaltı','Emre','Arkadaşın, Samsun’da ilk günü',
  (['Pide yiyeceğim. Bafra, Çarşamba, Samsun diye çeşit var. Hangisi?'],('Kapalı olanı iste, Bafra pidesi.','İçi kıymalı, uzun, çıtır çıtır!','Samsun’un ilçeleri pideyi **kapalı** yapar; Trabzon’da açık ve yumurtalı olanı yaygındır.',1),('Fark etmez, hepsi lahmacun.','Usta duymasın!','Lahmacun Güneydoğu’nun ince hamuru. Pide kalın kenarlıdır.',0)),
  (['Kıyıda kocaman eski bir gemi gördüm. Gerçek mi?'],('Eşi. Atatürk’ün geldiği gemi hurdaya ayrıldı, bunu sonra yaptılar.','İçini gezdim, kamaralar çok küçükmüş.','Bandırma vapuru 1925’te söküldü. Samsun’daki müze **aynı ölçülerde** yeniden yapıldı.',1),('Evet, 1919’daki geminin kendisi.','Müzede “yeniden yapım” yazıyor ama?','Asıl gemi 1925’te söküldü.',0))),
 koy('Batı Karadeniz, yazısız',41.2,33.8,520,45,dict(yer='samsun',ex='Kızılırmak ile Yeşilırmak’ın ağızları arasında.'),dict(yer='sinop',ex='En kuzeydeki çıkıntı.'),dict(yer='safranbolu',ex='Kıyıdan içeride, Karabük’ün yanı.'),dict(yer='bolu',ex='İstanbul–Ankara yolunun ortası.')),tag='Yap')

dogukar=D('dogukar','Doğu Karadeniz sahil yolu',10,
 dict(t='isyol',h='Samsun’dan Sarp’a',b='Kıyı boyunca 550 kilometrelik bölünmüş yol. **Solunda deniz, sağında dağ**; ikisinin arasında bazen yalnız bu yol var.',arac='araba',km=150,ileri='Doğuya sür',
  yol=[[36.33,41.27],[36.70,41.20],[36.97,41.13],[37.28,41.12],[37.50,41.03],[37.88,40.98],[38.10,40.96],[38.39,40.91],[38.70,40.95],[38.82,41.02],[39.10,41.05],[39.35,41.03],[39.72,41.00],[40.00,40.95],[40.27,40.94],[40.52,41.02],[40.90,41.18],[41.10,41.24],[41.42,41.39],[41.55,41.52]],
  dur=[dict(yer='samsun',b='Yol iki büyük ırmağın getirdiği düz ovadan başlıyor: tütün, çeltik, sebze. **Ovanın tadını çıkar**; birazdan bitecek.',sag='Çarşamba Ovası'),
   dict(yer='ordu',b='Dağ yaklaştı, **fındık** bahçeleri başladı. Ağustosta her evin önünde fındık serili kurur. Teleferik deniz kıyısından 500 metreye çıkar.',sol='Denize kurulu havalimanı, biraz ileride',sag='Boztepe'),
   dict(yer='giresun',b='Romalı komutan Lucullus’un **kirazı** buradan Roma’ya götürdüğü yazılır. Şehrin antik adı Kerasus; kirazın Latince ve Fransızca adı ona benzer.',sol='Giresun Adası'),
   dict(yer='trabzon',b='Bin yıl boyunca İran’dan gelen kervan burada denize indi. **Ayasofya**, Rumlardan kalma bir kilise; bugün cami. İçeri sapınca Sümela.',sag='Zigana geçidi, Gümüşhane yolu'),
   dict(yer='uzungol',b='Yoldan saptın, dere boyunca bir saat yukarı. Bir heyelan dereyi kapatmış, **göl** olmuş. Ağustosta çok kalabalık; sabah erken git.',sag='Orman ve yaylalar'),
   dict(yer='rize',b='Yamaçlar artık **çay**. Fındık geride kaldı, çünkü çay daha çok yağmur ister. Çay tarımı burada 1920’lerin sonunda denendi, 1940’larda yayıldı.',sag='Çay bahçeleri'),
   dict(yer='ayder',b='Fırtına Deresi boyunca yukarı. Dere üstünde **kemer köprüler**, tepede kaplıca ve yayla evleri. Arkası Kaçkar: 3.937 metre.',sag='Kaçkar Dağları'),
   dict(k=[41.55,41.52],t='Sarp sınır kapısı',yan=['artvin'],b='Yol bitti; karşısı **Gürcistan**, 20 dakika sonra Batum. Köy ikiye bölünmüş: 1988’e kadar iki yaka birbirine yalnız uzaktan bakabiliyordu.',sol='Karadeniz',sag='Dağın arkası Artvin')]),
 S('Bir üretici “bahçem Giresun’da, yağmur çay için az, ne dikeyim?” diyor. Yöre ne diker?',['Fındık','Pamuk','Zeytin'],'Fındık yağmuru sever ama çay kadar istemez. Ordu, Giresun ve Trabzon’un batısı **fındık**; Rize ve doğusu **çay**.'),
 B('kartlar','Karadeniz sofrası',
  M('Mısır unu, tereyağı ve uzayan peynir, bakır tavada. Rize’de **muhlama**, Trabzon’da **kuymak** denir. Karıştırılır, ekmek banılır.',41.0,40.1,240,'Muhlama','kuymak da denir',goster='trabzon rize',g='x-kuymak'),
  M('Kasımdan şubata herkes onu konuşur. Buğulaması, tavası, pilavı, hatta **ekmeği** yapılır. Mevsimi eylülde açılır, nisanda kapanır.',41.05,38.6,520,'Hamsi','kış balığı',goster='samsun ordu trabzon rize',g='x-hamsi'),
  M('Kara lahana yaprağı; çorbası, sarması, kavurması. Soğuğa dayanır, kışın tarlada kalır.',41.0,39.7,360,'Kara lahana','yeşil ama kara',goster='giresun trabzon rize',g='x-lahana'),
  M('Adı börek, kendisi **tatlı**: yufkaların arasında muhallebi. Rize ve Artvin yanı.',41.15,41.0,240,'Laz böreği','tuzlu değil',goster='rize artvin'),b='Dört ad, hepsi menüde karşına çıkar.'),
 koy('Doğu Karadeniz, yazısız',40.95,39.6,460,35,dict(yer='trabzon',ex='Kıyının dışa doğru kavis yaptığı yer.'),dict(yer='rize',ex='Trabzon’un doğusu.'),dict(yer='ordu',ex='Samsun ile Giresun arası.'),dict(yer='sumela',b='**Sümela** nerede?',ex='Trabzon’un güneyi, dağın içi.')),tag='İzle')

# ═════════ 4. Doğu
ekspres=D('ekspres','Doğu Ekspresi’nde bir gece',9,
 dict(t='isyol',h='Ankara’dan Kars’a',b='**1.360 kilometre**, bir günden uzun. Uçak iki saatte gider; bu tren yolun kendisi için binilir. Pencere kenarındasın.',arac='tren',km=420,ileri='Rayda devam',
  yol=[[32.845,39.935],[33.15,39.86],[33.51,39.84],[34.05,39.66],[34.47,39.64],[34.75,39.50],[35.15,39.05],[35.48,38.74],[35.88,39.02],[36.41,39.35],[37.01,39.74],[37.40,39.45],[37.62,39.25],[38.12,39.37],[38.56,39.45],[39.04,39.60],[39.49,39.74],[39.95,39.72],[40.39,39.78],[40.69,39.92],[41.27,39.92],[41.75,39.98],[42.17,40.04],[42.57,40.33],[43.09,40.60]],
  dur=[dict(yer='ankara',b='Öğleden sonra **Ankara Garı**. Gar, Cumhuriyet’in ilk büyük yapılarından. Kompartımanına peynir, zeytin, termos koy; yemekli vagon her seferde olmaz.'),
   dict(yer='kayseri',b='Hava karardı. **Erciyes’in** karı ay ışığında seçilir. Kapadokya’nın kuzeyinden geçtin ama raydan görünmez.'),
   dict(yer='sivas',b='Gece yarısından sonra. İç Anadolu bitti. Hızlı tren Ankara’dan buraya **2,5–3 saatte** gelir; sen yarım gündür yoldasın. Bundan sonra yalnız eski hat var.'),
   dict(k=[38.12,39.37],t='Divriği',g='tr-x-divrigi',yan=['sivas'],b='Sabah. 1229 tarihli **Ulu Cami**, kapılarındaki taş oymayla dünya mirası. Tren burada demir madeninin yanından geçer.',ner='Sivas’ın güneydoğusunda bir ilçe.'),
   dict(k=[39.04,39.60],t='Karasu Vadisi',yan=['erzincan'],b='Yolun en güzel saatleri. Ray, Fırat’ın kolu **Karasu** boyunca kayaya sokulur; tünel, köprü, tünel. Fotoğraf için kapı aralarında sıra olur.',ner='İliç ile Erzincan arası.'),
   dict(yer='erzincan',b='Dört yanı dağ olan ova. 1939 depremi eski şehri yıktı; yenisi **kuzeyine** kuruldu. Turistik trenler burada mola verir.'),
   dict(yer='erzurum',b='1.900 metre. Kompartıman camı buz tuttu. Mola uzunsa Çifte Minareli Medrese’ye yürü, **cağ kebabı** ye: et yatay şişte döner, ince şişlere alınır.'),
   dict(k=[42.57,40.33],t='Sarıkamış',yan=['kars'],b='Sarıçam ormanı ve kayak merkezi. Aralık 1914’te Osmanlı ordusu bu dağlarda, kışlık giysisi olmadan taarruza geçti; **on binlerce asker** çoğunlukla soğuktan ve hastalıktan öldü.',ner='Kars’ın 50 kilometre güneybatısı.'),
   dict(yer='kars',b='**Son durak.** 1878’den 1918’e kadar Rusya yönetti; düzgün ızgara sokaklar ve taş binalar o günlerden. Ertesi gün Ani, sonra donmuş Çıldır Gölü.')]),
 B('soru','Trenden önce bil',
  M('İki tren var. **Doğu Ekspresi** her gün gider, tarifeli trendir, ucuzdur. **Turistik Doğu Ekspresi** yalnız kışın, haftanın birkaç günü kalkar; duraklarda saatlerce bekler, tamamı yataklıdır ve pahalıdır.',t='Hangisine bineyim?',hat='dogu',goster='ankara sivas erzurum kars'),
  M('Biletler satışa çıktığı gün, bazen dakikalar içinde **tükenir**. Satış günü duyurulur. Bulamazsan: tersten, Kars’tan Ankara’ya binmeyi dene ya da uçakla gidip trenle dön.',t='Bilet neden bulunmuyor?',hat='dogu',goster='ankara kars'),
  M('Kar için ocak ve şubat. Ama yol asıl **gündüz** güzel; doğuya giden tren Karasu Vadisi’ni sabah geçer. Kışın gün kısa olduğu için manzara saatine bak.',39.6,38.8,360,'Ne zaman gidilir?',hat='dogu',goster='sivas erzincan')),
 S('Kars’a pazar akşamı varman şart, pazartesi sabahı işin var. Trenler de kar yüzünden sık rötar yapıyor. Ne yaparsın?',['Giderken uçak, dönerken tren','Giderken tren, dönerken uçak','İkisinde de tren'],'Zamana bağlı olan yolda **uçak**, bol vaktin olan yolda tren. Rötar, dönüşte yalnız keyfini uzatır.'),
 koy('Hattın durakları',39.6,38.0,1100,70,dict(yer='kars',ex='Hattın kuzeydoğu ucu.'),dict(yer='sivas',ex='Yolun ortasına yakın.'),dict(yer='erzurum',ex='Erzincan ile Kars arası.')),tag='İzle')

dogu=D('dogu','Doğu Anadolu: yüksek ülke',9,
 gez('Göl, yanardağ, saray','Haritanın en dağlık yeri. Şehirlerin arası uzun; yolculuk burada saatle ölçülür.',39.1,41.3,760,'erzurum kars ani agri_dagi ishakpasa van akdamar nemrut_krater malazgirt malatya elazig erzincan tunceli hakkari',
  [('Kervan sınırı geçti. Paşa, dağın yamacındaki **sarayında** misafir kabul ediyor.','ishakpasa','İran yolu tam altından geçiyordu; yapımı 99 yıl sürdü.','Ağrı Dağı’nın güneyi.'),
   ('Manavda “dünyanın kurusu bizden” diyor. Kasasında turuncu, güneşte kurutulmuş **meyve**.','malatya','Kayısı. Kükürtsüz kurutulmuşu koyu kahverengidir.','Fırat’ın batısı.'),
   ('Bir yaz günü, yanardağın tepesindesin. **Çukurun içinde** göl var.','nemrut_krater','Çukurun çapı 7 kilometre kadar; dağın kendi içine çökmesiyle oluştu.','Van Gölü’nün batı kıyısı.'),
   ('1071. İki ordu **bu ovada** karşılaştı.','malazgirt','Selçuklu sultanı Alp Arslan, Bizans imparatorunu yendi ve esir aldı.','Van Gölü’nün kuzeyi.')],enaz=9),
 A('İki Nemrut',
  M('Türkiye’de iki ünlü **Nemrut Dağı** var ve sürekli karışır. Aralarında 300 kilometre bulunur.',38.4,40.6,560,goster='nemrut nemrut_krater'),
  M('Batıdaki **Adıyaman’da**. Üstünde bir kralın mezarı ve dev heykeller. Kral, Yunan ve Pers tanrılarının arasına kendi heykelini de dikti. Başlar zamanla yere düştü.',38.0,38.8,160,g='nemrut',goster='nemrut malatya'),
  M('Doğudaki **Bitlis’te**, Van Gölü kıyısında. Heykel yok; bir yanardağ. Lavı vadiyi tıkadı, arkasında su birikti: Van Gölü.',38.6,42.6,200,g='nemrut_krater',goster='nemrut_krater van'),
  M('Bilet alırken: heykel için **Adıyaman ya da Malatya**, krater için Van ya da Muş.',38.4,40.6,560,goster='nemrut nemrut_krater malatya van')),
 B('kartlar','Van’da bir gün',
  F('Otlu peynir, bal kaymak, cacık, **murtuğa** (un, yağ, yumurta), kavut. Kahvaltı bir öğün değil, sabahın kendisi; iki saat ayır.','van','Kahvaltı','sabah'),
  F('Gevaş’tan motora bin. 921’de biten **Ermeni kilisesinin** dış duvarında Âdem ile Havva, Yunus ve balina, üzüm toplayanlar. Taşa oyulmuş bir resimli kitap.','akdamar','Akdamar','öğle'),
  M('Kaya üstünde, uzun ve ince. **Urartular** 2.800 yıl önce yaptı; çivi yazısı kayada duruyor. Eteğindeki eski Van şehri Birinci Dünya Savaşı yıllarında yıkıldı, yenisi doğuya kuruldu.',38.5,43.35,40,'Van Kalesi','ikindi',g='x-vankale'),
  M('İlkbaharda **inci kefali** gölden çıkar, yumurtlamak için derelere tersine yüzer, küçük çağlayanlardan sıçrar. Sodalı gölde yaşayan tek büyük balık. O aylarda avı yasak.',38.65,43.1,230,'İnci kefali','mayıs, haziran',goster='van akdamar'),b='Gölün doğu kıyısı. Dört durak.'),
 koy('Doğu, yazısız',39.1,41.3,760,65,dict(yer='van',ex='Gölün doğu kıyısı.'),dict(yer='erzurum',ex='Bölgenin kuzeyi, yüksek ova.'),dict(yer='malatya',ex='Bölgenin batı ucu.'),dict(yer='agri_dagi',b='**Ağrı Dağı** nerede?',ex='Üç ülkenin sınırının birleştiği köşe.')),tag='Yap')

guney=D('guney','Güneydoğu: iki ırmağın arası',10,
 gez('Taş şehirler','Fırat’tan Dicle’ye. Yaz çok sıcak; **nisan, mayıs ve ekim** en iyi aylar.',37.5,39.9,620,'gaziantep halfeti urfa gobeklitepe harran nemrut diyarbakir mardin midyat hasankeyf batman',
  [('Tarım daha başlamamış. Birileri **T biçimli**, 5 metrelik taşlar dikiyor.','gobeklitepe','MÖ 9500 dolayları. Mısır piramitlerinden 7 bin yıl önce.','Urfa’nın hemen kuzeydoğusu.'),
   ('Sur kapkara, taşı **bazalt**. Altındaki bahçeler binlerce yıldır ekiliyor.','diyarbakir','Bazalt, yakındaki Karacadağ yanardağının taşı.','Dicle kıyısı.'),
   ('Teras kahvesindesin. Önünde **sonu görünmeyen** bir ova, arkanda sarı taş evler.','mardin','Gece ovadaki köylerin ışığı denizdeki gemilere benzer.','Suriye sınırına yakın yamaç.'),
   ('Gümüş teli saç gibi inceltip **telkâri** işliyor.','midyat','Bu işin eski ustaları Süryanilerdi, yani bu yörenin eski Hristiyan halkı.','Mardin’in doğusu.')],enaz=8),
 B('oku','Sular ve ovalar',
  M('“Mezopotamya” Yunanca **iki ırmak arası** demek. İlk buğday, ilk mercimek, ilk koyun sürüleri bu ovanın kuzey kenarında evcilleşti. Göbeklitepe’yi dikenler son avcılardan; torunları ilk çiftçilerdendi.',37.3,39.8,560,irmak='firat dicle',goster='gobeklitepe diyarbakir'),
  M('Ova verimli, güneş bol, eksik olan **suydu**. 1980’lerden sonra Fırat ve Dicle üstüne yirmiden çok baraj planlandı: Güneydoğu Anadolu Projesi, kısaca **GAP**. En büyüğü Atatürk Barajı. Tünellerle Harran Ovası’na su indi; kuru tarla pamuk tarlası oldu.',37.4,38.6,300,'GAP',goster='urfa harran gaziantep',irmak='firat',yaz='Atatürk Barajı@38.32,37.62'),
  dict(t='Suyun altında kalan',b='Barajın bedeli de oldu. **Halfeti’nin** eski mahalleleri, Zeugma’nın bir bölümü ve Dicle kıyısındaki **Hasankeyf** sular altında kaldı. Fotoğraf, su yükselmeden önceki Hasankeyf. Bazı yapılar tekerlekli platformlarla yukarı taşındı.',g='tr-hasankeyf'),
  dict(t='Çok dilli sokak',b='Bu şehirlerde Türkçe, Kürtçe, Arapça ve Süryanice yan yana duyulur. **Süryaniler**, İsa’nın konuştuğu dile yakın bir dili ibadette kullanan eski bir Hristiyan topluluğu. Mardin’de bir sokakta cami, manastır ve kilise görmek olağandır.',g='tr-mardin')),
 soh('Urfa’da sıra gecesi','Ev sahibi','Odada herkes duvar dibinde oturuyor, saz çalınıyor',
  (['Hoş geldin, baş köşeye buyur.'],('Estağfurullah, siz oturun. Ben şuraya geçeyim.','Olmaz, misafirsin. Baş köşe senin!','Önce **çekinmek**, ısrar edilince oturmak beklenen inceliktir.',1),('Tamam, sağ olun.','Rahat ol, evin say.','Bu da ayıp değil; ama bir kez çekinmek hoş karşılanır.',1)),
  (['Çiğ köfteyi yoğurdu arkadaş, tadına bak. İsotlu, bizde acı olur.'],('Marula sarayım, yanına ayran alayım.','Bak işi biliyorsun!','**İsot** Urfa’nın koyu, isli biberi. Etli çiğ köfte ev ve sıra gecelerinde yapılır; dükkânda satılan ise etsizdir.',1),('Et çiğ mi? Yemem ben.','Zorlamam, sana etsizinden yapalım.','Reddetmek sorun değil; çiğ et gerçekten riskli olabilir. Etsizini istemek yeter.',1)),
  (['Mırra geldi. Küçük fincan, iki yudum.'],('İçip fincanı görevliye geri vereyim.','Doğrusu bu.','**Mırra** çok koyu, acı kahve. Tek fincan elden ele dolaşır; yere koymak ayıp sayılır, geri verilir.',1),('İçip fincanı yere koyayım.','Eyvah, fincanı yere koyan bekâr dağıtanı evlendirirdi!','Eski âdete göre fincan yere konmaz, dağıtana **geri verilir**.',0))),
 koy('Güneydoğu, yazısız',37.5,39.9,620,45,dict(yer='gaziantep',ex='Bölgenin batı kapısı.'),dict(yer='mardin',ex='Suriye sınırına bakan yamaç.'),dict(yer='diyarbakir',ex='Dicle’nin batı kıyısı.'),dict(yer='urfa',ex='Fırat’ın doğusu.')),tag='Yap')

# ═════════ 5. Memlekette yaşamak
yol=D('yol','Nasıl gidilir?',10,
 dict(t='iskat',h='Ana damarlar',b='Şehirleri birbirine bağlayan yedi hat. Her birine dokun; **nereden nereye** gittiğine bak.',en=39.0,boy=34.0,km=1500,yer='istanbul ankara izmir antalya adana konya sivas urfa edirne'.split(),
  kat=[dict(k='o3',ad='O-3',b='**İstanbul–Edirne.** Avrupa’ya giden yol. Kapıkule’de biter.'),
   dict(k='o4',ad='O-4',b='**İstanbul–Ankara**, 450 kilometre. İstanbul’daki TEM’in devamı. Bolu Dağı Tüneli’nden geçer.'),
   dict(k='o5',ad='O-5',b='**Gebze–İzmir.** Körfezi Osmangazi Köprüsü’yle aşar, Bursa ve Balıkesir’den geçer. 8–9 saatlik yolu 3,5–4 saate indirdi. Geçişi pahalıdır.'),
   dict(k='o21',ad='O-21',b='**Ankara–Niğde–Tarsus.** Tuz Gölü’nün yanından, sonra Toroslar’ı aşıp Akdeniz’e iner.'),
   dict(k='o52',ad='O-52',b='**Adana–Gaziantep–Şanlıurfa.** Güneyin doğu–batı ekseni.'),
   dict(k='yht',ad='Hızlı tren',b='**Ankara merkezli yıldız:** batıda Eskişehir ve İstanbul, güneyde Konya ve Karaman, doğuda Sivas. İzmir hattı 2026 sonunda hâlâ yapımdaydı.'),
   dict(k='dogu',ad='Doğu hattı',b='Ankara–Kars arasındaki **eski** demiryolu. Yavaş, tek hat; manzarası için binilir.')],
  tur=[dict(b='İstanbul’dan **Konya’ya** gideceksin, araba kullanmak istemiyorsun, uçak saatleri uymuyor.',kat='yht',ex='İstanbul–Konya arasında doğrudan hızlı tren var, 5 saate yakın.',no=dict(o4='Otoyol; araba kullanmak istemiyordun.')),
   dict(b='Bursa’da durup **İzmir’e** devam edeceksin, arabanla.',kat='o5',ex='O-5 ikisinin de yanından geçer.',no=dict(o4='O-4 doğuya, Ankara’ya gider.')),
   dict(b='Ankara’dan yola çıktın, akşama **Mersin’de** denize gireceksin.',kat='o21',ex='Yaklaşık 5 saat. Yolda bozkırı bırakıp dağ aşar, portakal bahçelerine inersin.')]),
 B('soru','Uçak mı, otobüs mü, tren mi?',
  M('Yaklaşık **500 kilometreye** kadar tren ya da araba kazanır. Uçakta havalimanına gidiş, güvenlik ve bekleme en az iki saat ekler. İstanbul–Ankara kapıdan kapıya neredeyse berabere biter.',40.2,31.0,560,'Yakına nasıl?',hat='yht',goster='istanbul ankara eskisehir'),
  M('**Uçak.** İstanbul–Van arabayla 18 saat, uçakla 2. Doğu’daki büyük şehirlerin hemen hepsinde havalimanı var; çoğuna doğrudan İstanbul ya da Ankara’dan uçulur.',t='Uzağa nasıl?',rota='28.95,41.01 43.38,38.49',goster='istanbul van ankara'),
  M('**Otobüs** her yere gider: uçağın, trenin olmadığı ilçeye bile. Şehirler arası otobüsler **otogardan** kalkar; merkeze ücretsiz servis veren firmalar vardır. Gece yolculuğu otel parasını da kurtarır.',t='Küçük yere nasıl?',goster='istanbul bolu amasra kastamonu kas artvin'),
  M('Dalaman, Çukurova, Rize–Artvin, Ordu–Giresun gibi havalimanları adını şehir merkezinden almaz; çoğu birkaç ile birden hizmet eder. Bileti alırken **hangi şehre kaç saat** olduğuna bak.',t='Havalimanı adları neden garip?',goster='dalyan mersin rize ordu')),
 dict(t='isgit',h='Yolu kur',tur=[
  dict(b='**İstanbul’dan Konya’ya.** Valizin hafif, araban yok.',saat='Cuma sabahı',bas='ist',son='kon',ex='Doğrudan **hızlı tren**. Ankara’da aktarma yapmak da olur ama uzatır.',ip='İki şehri doğrudan bağlayan bir hat var.'),
  dict(b='**İstanbul’dan Göreme’ye**, Kapadokya’ya. Orada havalimanı yok.',saat='Cumartesi',bas='ist',son='gor',ex='Kayseri’ye **uçak**, sonra servis ya da otobüs. Nevşehir havalimanına da uçuş var, ama daha az sefer.',ip='En yakın büyük havalimanı Kayseri’de.'),
  dict(b='**Ankara’dan Antalya’ya.**',saat='Temmuz',bas='ank',son='ant',ex='Otobüs 7 saat, uçakla kapıdan kapıya yarısı. Fiyata bakınca karar değişebilir; süre bu.',ip='Arada hızlı tren yok.'),
  dict(b='**İzmir’den Van’a.** Doğrudan uçuş olmayan bir gün.',saat='Pazar',bas='izm',son='van',ex='Ankara ya da İstanbul’da **aktarma**. Karayoluyla 1.700 kilometre, bir gün bir gece sürerdi.',ip='Ankara’da aktarma yap.')]),
 S('Ankara’dan Eskişehir’e, günübirlik gidip döneceksin. En akıllıca?',['Hızlı tren','Uçak','Doğu Ekspresi'],'Bir buçuk saat, merkezden merkeze. Uçak **yok**; Doğu Ekspresi ters yöne gider.'),tag='Yap')

sofra=D('sofra','Ne, nerede yenir?',10,
 B('kartlar','Adını şehrinden alanlar',
  F('Zırhla, yani kavisli büyük bıçakla kıyılmış et, **acı biberli**, geniş şişte. Urfa kebabı aynı işin acısızı.','x-adana','Adana kebabı','Adana'),
  F('Dönerin altında pide, üstünde domates sosu ve **kızgın tereyağı**, yanında yoğurt. Bir soyadıdır: Bursalı İskender Efendi’nin ailesi.','x-iskender','İskender','Bursa'),
  F('Tırnak kadar hamur: iyisinden **bir kaşığa 40 tane** sığarmış. Üstü yoğurt, nane, sumak.','x-manti','Mantı','Kayseri'),
  F('Kadayıfın arasında tuzsuz, uzayan peynir; sıcakken yenir. Soğursa **lastik gibi** olur.','x-kunefe','Künefe','Hatay'),
  F('Kuzu eti, **yatay** şişte odun ateşinin önünde döner. Garson “dur” diyene kadar şiş getirir.','x-cag','Cağ kebabı','Erzurum'),
  F('Eti önce haşlanır, sonra geniş sac tavada, üstüne su sıçratılarak kavrulur. Lavaşa sarılır, **limon** şart.','x-tantuni','Tantuni','Mersin'),
  F('Kırk kat yufka, Antep fıstığı, sadeyağ. İyi baklava ağza alınınca **hışırdar**, sonra dağılır.','gaziantep','Baklava','Gaziantep'),
  F('Salep, onu çiğnenecek kadar **koyu** yapar. Tatlıların yanında dilimlenir.','x-dondurma','Maraş dondurması','Kahramanmaraş'),b='Sekiz tabak. Kartı aç, sonra haritada soracağım.'),
 ilk('Tabağın ili',('16','İskender: **Bursa**.','Pide, döner, kızgın tereyağı. Bu sofra hangi ilde doğdu?'),('38','**Kayseri** mantısı küçüklüğüyle övünür.','Kaşıkta kırk mantı.'),('31','Künefe **Hatay’ın**; içindeki tuzsuz peynir de oradan.','Sıcak, uzayan peynirli tatlı.'),('25','**Erzurum**. Et burada bol, çünkü hayvancılık bölgesi.','Döner ama yatay.'),('27','Fıstık **Gaziantep** ve Şanlıurfa’da yetişir.','Fıstığı kendi bahçesinden, kırk kat yufka.'),('33','**Mersin**: et sac tavada, limon bahçeden.','Lavaşta ince doğranmış et, bol limon.'),('42','**Konya’nın** etli ekmeği; pideden ince, bir metre uzunlukta.','Bir metre boyunda, incecik hamurun üstünde kıyma.')),
 B('soru','Neden orada?',
  M('Bitki nerede yetişiyorsa mutfak onu kullanır. Ege’de **zeytinyağı** ve ot, Güneydoğu’da biber ve fıstık, Karadeniz’de mısır ve hamsi, Doğu’da et ve peynir.',t='Yemek neden bölgeye göre değişir?',bolge='hepsi'),
  M('Haritada kuzeydoğuya bak: orada buğday tarlası için düz ve kuru yer yok. **Mısır** yağmuru sever; ekmek de kuymak da ondan yapılır.',41.0,39.8,420,'Karadeniz neden mısır yer?',goster='ordu trabzon rize'),
  M('Üç yol burada birleşir: Halep’ten baharat, Anadolu’dan et, Fırat’tan sebze. Gaziantep, UNESCO’nun **yaratıcı gastronomi şehirleri** listesine 2015’te girdi; Hatay 2017’de, Afyon 2019’da.',37.0,36.9,360,'Antep mutfağı neden bu kadar zengin?',goster='gaziantep hatay adana urfa'),
  M('Kışı uzun, yolu kapalı yerlerde et saklanmak zorundaydı. **Pastırma** tuzlanıp çemenlenir, sucuk baharatla kurutulur, ikisi de aylarca dayanır.',38.8,35.4,420,'Pastırma neden Kayseri’de?',goster='kayseri sivas')),
 soh('Menüde','Aslı','Yurt dışından gelen arkadaşın, hep sana soruyor',
  (['Acı yiyemiyorum. Adana mı Urfa mı?'],('Urfa. Aynı et, acısız.','Çok iyiydi, teşekkürler!','Adana **acılı**, Urfa acısız.',1),('Adana, hafiftir.','Ağzım yanıyor!!','Adana biberlidir.',0)),
  (['Trabzon’dayım. Menüde kuymak ve muhlama var, fiyatı aynı. Fark ne?'],('Aynı şey; yöreye göre adı değişir.','Garson da güldü, “fark etmez” dedi.','Trabzon tarafı **kuymak**, Rize tarafı **muhlama** der.',1),('Biri tatlı, biri tuzlu.','İkisi de peynirliymiş.','İkisi de mısır unu, tereyağı, peynir.',0)),
  (['Laz böreği söyledim, ana yemek diye…'],('O tatlı! İçi muhallebi.','Önce tatlı yedim, pişman değilim.','Adı yanıltır; pudra şekeriyle gelir.',1),('İyi seçim, kıymalıdır.','İçinden muhallebi çıktı?!','Laz böreği bir **tatlıdır**.',0))),tag='Öğren')

urun=D('urun','Ne nereden geliyor?',8,
 B('kartlar','Market rafından haritaya',
  F('Dünya fındığının yarıdan fazlası Türkiye’den. Kıyıdan 750 metreye kadar yamaç, bol yağmur. Çikolata fabrikaları fiyatı **buradaki ağustosa** göre konuşur.','x-findik','Fındık','Ordu, Giresun'),
  F('Kıyının en yağışlı köşesi. Yılda üç, dört kez toplanır; kesilen yaprak **aynı gün** fabrikaya girmelidir.','rize','Çay','Rize'),
  M('Kışı ılık, yazı kuru olan kıyı. Yüz yıllık ağaç hâlâ ürün verir. **Ayvalık ve Edremit** yağ, Gemlik siyah sofralık zeytin.',39.5,27.6,460,'Zeytin','Ege ve Marmara kıyısı',goster='ayvalik bursa izmir aydin'),
  M('Kuru kayısı, **Malatya**. Kuru incir, **Aydın**. Çekirdeksiz kuru üzüm, **Manisa**. Üçü de güneşte kurur; yaz sonu yağmur yağarsa ürün bozulur.',38.4,32.8,1250,'Kuru meyve','üç şehir',goster='malatya aydin manisa'),
  M('Sıcak, düz, sulanan ova ister. Eskiden Çukurova’ydı; GAP’la birlikte en çoğu **Şanlıurfa’ya** geçti. Denizli’nin havlusu, Bursa’nın kumaşı buradan başlar.',37.4,36.0,1000,'Pamuk','Şanlıurfa, Adana, Aydın',goster='urfa adana aydin denizli'),
  M('Kışın da don olmaz. Seralar uzaydan **beyaz leke** gibi görünür; kışın yediğin domatesin çoğu buradan.',36.8,32.5,620,'Sera sebzesi, narenciye','Antalya, Mersin',goster='antalya alanya mersin adana'),
  M('Otomobil fabrikaları **Bursa, Kocaeli, Sakarya**. Çevresinde binlerce parça üreticisi. Limana ve İstanbul’a yakınlar; ihracatın büyük kalemlerinden.',40.6,29.6,330,'Otomobil','Marmara’nın güneydoğusu',goster='bursa kocaeli sakarya istanbul'),
  M('Beyaz taş ocakları. Dünyada satılan **mermerin** önemli bölümü Türkiye’den; Marmara Adası’na bu adı mermer verdi.',38.9,30.0,560,'Mermer','Afyon, Muğla, Balıkesir',goster='afyon mugla balikesir'),b='Elindeki paketin arkasında aslında bir iklim yazıyor.'),
 ilk('Kamyon nereden kalktı?',('53','Çay fabrikası **Rize’de**; yaprak bekletilemez.','Yaş yaprak dolu; şoför “akşama fabrikaya yetişmeli” diyor.'),('44','Kuru kayısı: **Malatya**.','Kasalarda turuncu, kuru meyve. Kalkış yeri Fırat’ın batısı.'),('52','**Ordu** ya da Giresun: ikisi de fındık.','Çuval çuval kabuklu fındık. Alıcısı bir çikolata fabrikası.',),('45','Çekirdeksiz kuru üzüm: **Manisa**.','Gediz Ovası’ndan kuru üzüm.'),('32','Gül yağı ve gül suyu: **Isparta**.','Küçük şişelerde, çok pahalı bir **çiçek yağı**.'),('67','Taş kömürü: **Zonguldak**.','Yük simsiyah: taş kömürü.')),
 S('Şubatta markette domates ucuzladı. Haberde hangi ilin adı geçer?',['Antalya','Konya','Erzurum'],'Kışın domates **serada** yetişir, sera da don olmayan kıyıda. Konya ve Erzurum’da şubatta toprak donuktur.'),
 S('Bir çikolata şirketi ağustos başında Türkiye’deki hava raporunu izliyor. Neyi merak ediyor?',['Fındık hasadını','Kakao hasadını','Pamuk hasadını'],'Fındık ağustosta toplanır ve kurutulur. Yağmur ya da ilkbahar donu fiyatı **dünyada** oynatır. Kakao Türkiye’de yetişmez.'),tag='Yap')
urun['steps'][1]['tur'][2]['il']=['52','28']

ikiz=D('ikiz','Karıştırılan adlar',8,
 B('kartlar','Aynı ya da benzer',
  M('**Nevşehir** Kapadokya. **Kırşehir** onun kuzeyi. **Eskişehir** İstanbul yolunda, öğrenci şehri. **Akşehir** Konya’nın ilçesi, Nasreddin Hoca’nın memleketi.',39.0,32.6,620,'“-şehir” ile bitenler','dört ayrı yer',goster='eskisehir kapadokya',il='50 40 26',iladi='50 40 26',yaz='Akşehir@31.42,38.36',sinir=1),
  M('**Kırklareli** Trakya’da. **Kırıkkale** Ankara’nın doğusunda, sanayi şehri. **Kırşehir** onun güneyinde. Üçü de Kırk ya da Kır ile başlar.',40.0,31.0,1000,'Kırklareli, Kırıkkale, Kırşehir','Trakya ile bozkır',il='39 71 40',iladi='39 71 40',sinir=1,kabart=0),
  M('**Antalya** turizm kıyısı. **Antakya** Hatay ilinin merkezi, Suriye sınırında. Aralarında 700 kilometreye yakın yol var. Uçak bileti alırken harfine bak.',36.8,33.4,760,'Antalya, Antakya','bir harf, 700 km',goster='antalya hatay'),
  M('**Karadeniz Ereğli**: Zonguldak’ta, çelik fabrikası. **Konya Ereğlisi**: bozkırda, meyve bahçeleri. Marmara Ereğlisi de Tekirdağ’da. Otobüs bileti alırken ilini söyle.',39.6,31.6,900,'Üç Ereğli','hangisi?',goster='zonguldak konya',yaz='K. Ereğli@31.42,41.05|Ereğli@34.05,37.35|M. Ereğlisi@28.2,40.72'),
  M('Kurtuluş Savaşı’ndan kalan unvanlar: **Gazi**antep, **Şanlı**urfa, **Kahraman**maraş. Unvanları, 1920’deki direniş için sonradan verildi. Günlük dilde hâlâ **Antep, Urfa, Maraş** denir.',37.3,37.8,420,'Unvanlı üç şehir','Antep, Urfa, Maraş',goster='gaziantep urfa maras'),
  M('Tabelada **Kocaeli** yazar, insanlar “İzmit’teyim” der: il ile merkezi farklı adlı. Aynısı Sakarya–**Adapazarı** ve Hatay–**Antakya** için de geçerli.',39.2,32.6,1100,'İl başka, merkez başka','üç il',goster='kocaeli sakarya hatay',il='41 54 31',sinir=1),
  M('**İzmit** körfezin ucunda sanayi şehri, **İznik** göl kıyısında çini kasabası, **İzmir** Ege’de. İlk ikisi yan yana, üçüncüsü 400 kilometre uzakta.',39.8,28.6,520,'İzmit, İznik, İzmir','üç İz’li',goster='kocaeli iznik izmir'),
  M('**Afyon**: tamamı Afyonkarahisar. **Şebinkarahisar** ise Giresun’un ilçesi. Karahisar “kara kale” demek; Anadolu’da kara kayanın üstünde kale çok.',39.6,34.4,1000,'İki Karahisar','kara kale',goster='afyon giresun',yaz='Şebinkarahisar@38.42,40.0'),b='Türkiye’de yaşayanların da karıştırdığı adlar.'),
 soh('Bilet gişesi','Gişe görevlisi','Otogarda sıra sende',
  (['Buyurun, nereye?'],('Ereğli’ye, Konya’nınkine.','Tamam, 23.30’da var.','İlini söylemek seni **600 kilometre** yanlış gitmekten kurtarır.',1),('Ereğli’ye bir kişi.','Karadeniz’e mi, Konya’ya mı abi?','Üç Ereğli var; ilini söyle.',0)),
  (['Bir kişi de telefonda, “İzmit’e geleceğim ama listede yok” diyor.'],('Kocaeli diye baksın.','Buldu, sağ olun.','Sistemde **il adı** yazar; İzmit merkezidir.',1),('İzmir’i seçsin, aynıdır.','Aman, altı saat fazla gider!','İzmit ile İzmir ayrı şehirler.',0)),
  (['Son soru: “Antakya” biletini Antalya diye kesmişler. Değiştireyim mi?'],('Evet, hemen. Aralarında 700 kilometreye yakın var.','İyi ki sordunuz.','**Antakya**, Hatay’ın merkezi.',1),('Boş ver, yakındır.','Yakın mı? Bir gece yol!','Biri batıda, biri Suriye sınırında.',0))),
 ilk('Adı benzeyenler',('40','Kapadokya’nın kuzeyi.','**Kırşehir** nerede?'),('39','Trakya’nın kuzeydoğusu.','**Kırklareli** nerede?'),('41','Merkezi **İzmit**.','Arkadaşın “İzmit’teyim” yazdı. Hangi il?'),('31','Merkezi **Antakya**.','“Antakya’da künefe yiyorum.” Hangi il?'),('26','İstanbul–Ankara yolu üstü.','**Eskişehir** nerede?'),('71','Ankara’nın hemen doğusu.','**Kırıkkale** nerede?')),tag='Öğren')

zaman=D('zaman','Buradan kimler geçti?',9,
 B('zaman','On iki bin yıl, on durak',
  M('Avcı toplayıcılar Urfa yakınında dev taşlar diktiler. Şehir yok, çömlek yok, tarım **daha yeni** denenecek.',37.2,38.9,420,'MÖ 9500 · Göbeklitepe',goster='gobeklitepe',g='gobeklitepe'),
  M('Çiftçiler bitişik evlerde, binlerce kişi birlikte yaşadı. Duvarlarına **boğa başları** astılar.',37.8,33.0,420,'MÖ 7000 · Çatalhöyük',goster='catalhoyuk konya',g='catalhoyuk'),
  M('Anadolu’nun **ilk büyük devleti**. Kuzeyde Karadeniz dağlarından Suriye’ye uzandı, Mısır’la savaştı ve barıştı. MÖ 1200’de çöktü.',38.8,35.0,1100,'MÖ 1600 · Hititler',goster='hattusa',yaz='Hititler@35.6,39.0'),
  M('Çöküşten sonra dört komşu: ortada **Frigler**, batıda parayı bulan **Lidyalılar**, doğuda kaleci **Urartular**, güneybatı kıyıda **Likyalılar**.',38.8,35.0,1750,'MÖ 800 · Dört krallık',goster='gordion sardes van kas',yaz='Frigler@31.6,39.15|Lidya@28.7,38.95|Urartu@42.2,39.1|Likya@30.4,36.75'),
  M('Persler bütün Anadolu’yu aldı. İki yüz yıl sonra Makedonyalı **İskender** geldi, onları yendi. Yunanca, kıyıdan içlere yayıldı.',39.0,34.0,1500,'MÖ 546 – 334 · Pers ve İskender',rota='26.4,40.1 28.0,38.5 30.7,36.9 32.0,39.65 34.9,36.9 36.2,36.6',goster='sardes gordion'),
  M('**Roma.** Yol, köprü, su kemeri, tiyatro. Efes ve Antakya dünyanın en büyük şehirleri arasındaydı. Gördüğün antik tiyatroların çoğu bu dönemden.',38.2,31.5,1200,'MÖ 133 · Roma',goster='efes hatay ankara side pamukkale',g='efes'),
  M('Başkent İstanbul’a taşındı; tarihçiler bu devlete **Bizans** der. Kapadokya’nın kaya kiliseleri ve Sümela Manastırı bu yüzyıllarda doğdu.',39.4,34.0,1600,'330 – 1071 · Bizans',goster='istanbul kapadokya sumela'),
  M('Malazgirt’ten sonra Türkler Anadolu’ya yerleşti. Selçuklu başkenti **Konya**; kervansaraylar, taş kapılı medreseler, Alanya tersanesi.',38.8,36.5,1300,'1071 · Selçuklular',goster='malazgirt konya sivas erzurum alanya'),
  M('Söğüt’te küçük bir beylik; sonra Bursa, Edirne ve 1453’te **İstanbul**. Altı yüz yıl süren bir imparatorluk.',40.6,29.0,620,'1299 · Osmanlı',goster='bilecik bursa edirne istanbul',rota='29.98,40.14 29.07,40.18 26.56,41.68 28.95,41.01'),
  M('Savaşın ardından **29 Ekim 1923’te** Cumhuriyet ilan edildi. Başkent bozkırın ortası: Ankara.',t='1923 · Cumhuriyet',goster='ankara samsun sivas izmir')),
 dict(t='tani',h='Bu taş kimden?',tur=[
  dict(b='Bir şehir kapısının bekçisi: tek blok taştan, tıknaz bir **aslan**. Hattuşa’daki aslanların torunu sayılır.',g='tr-malatya',o=['Geç Hititler','Romalılar','Selçuklular'],ex='Malatya’daki Arslantepe. Hitit devleti çöktükten sonra güneydeki küçük Hitit krallıkları **kapıya aslan koyma** geleneğini sürdürdü.',no=['','Romalılar kapıya sütun ve kemer koyardı.','Selçuklu kapısı ince geometrik oymalıdır.']),
  dict(b='Limanda, tersaneyi koruyan **sekizgen**, kırmızı tuğla kule. Yapılışı 1226.',g='tr-alanya',o=['Selçuklular','Osmanlılar','Hititler'],ex='Alanya’nın Kızılkulesi. 1226’da kıyı **Selçukluların** kışlık limanıydı; Osmanlı Beyliği henüz kurulmamıştı.',no=['','Osmanlı Beyliği 1299 dolaylarında kuruldu.','Hititler bundan 2.400 yıl önce çöktü.']),
  dict(b='Deniz kıyısında ince uzun sütunlar. Başlıklarına **yaprak** oyulmuş, üstlerinde işlemeli taş kiriş.',g='tr-side',o=['Roma dönemi','Selçuklu dönemi','Frig dönemi'],ex='Side’deki Apollon Tapınağı, 2. yüzyıl. **Yapraklı sütun başlığı** Roma çağında çok sevilirdi.',no=['','Selçuklu yapısında kemer ve kubbe ararsın.','Friglerden daha çok kaya anıtı ve mezar kaldı.'])]),
 koy('Başkentler haritası',39.4,33.5,1500,85,dict(yer='hattusa',b='**Hititlerin** başkenti nerede?',ex='Çorum, bozkırın kuzeyi.'),dict(yer='sardes',b='**Lidya’nın** başkenti nerede?',ex='Manisa, Salihli yakını.'),dict(yer='konya',b='**Selçukluların** başkenti nerede?',ex='Konya.'),dict(yer='van',b='**Urartuların** başkenti nerede?',ex='Van, göl kıyısındaki kaya.'),dict(yer='ankara',b='**Cumhuriyet’in** başkenti nerede?',ex='Ankara, 1923.')),
 S('Aynı şehirde Roma hamamı, Selçuklu kapısı ve Osmanlı çarşısı yan yana. Bunun en basit açıklaması ne?',['Su, yol ve ova hep oradaydı','Her devlet öncekini taklit etti','Hepsi aynı ustaların işi'],'Şehirler çoğu zaman eskisinin **üstüne** kurulur. Truva’da dokuz kat bu yüzden var.'),tag='Öğren')

SUZ=[('antalya','deniz antik','Sıcak deniz, çevresinde Perge, Aspendos, Side. Temmuzda çok sıcak; mayıs ve ekim daha rahat.'),('efes','deniz antik','Efes’i sabah gez, öğleden sonra Kuşadası ya da Pamucak’ta yüz.'),('bodrum','deniz','Deniz, tekne, gece hayatı. Ağustosta en kalabalık yer.'),('fethiye','deniz doga','Deniz ile çam ormanı yan yana; Likya Yolu’nun başı.'),
 ('ayder','serin doga','Yazın 20 derece; sis, orman, kaplıca.'),('trabzon','serin doga yemek','Yayla, göl, orman; akşama kuymak ve Akçaabat köftesi.'),('bolu','serin doga','Göl kıyısı ve kayın ormanı. İstanbul’a ve Ankara’ya yakın.'),('uludag','kar doga serin','Kışın kayak, yazın yürüyüş.'),
 ('erzurum','kar yemek serin','Uzun, uzun süre kar tutan pistler; akşam cağ kebabı.'),('kayseri','kar yemek','Erciyes’te kayak, aşağıda mantı ve pastırma.'),('urfa','antik yemek','Göbeklitepe, Harran, çarşı, isotlu sofra. Baharda ya da güzde.'),('gaziantep','antik yemek','Zeugma mozaikleri ve ülkenin en ünlü mutfağı. Baharda ya da güzde.'),('van','serin yemek','Göl, kale, uzun kahvaltı. Yazı ılık.')]
ISTEK=[['deniz','Sıcak deniz'],['serin','Ağustosta serin'],['doga','Orman, yayla'],['kar','Kayak'],['antik','Antik kent'],['yemek','Ünlü mutfak']]
def suz(b,ist,ex): return dict(b=b,ist=ist.split(),uy=[k for k,e,_ in SUZ if set(ist.split())<=set(e.split())],ex=ex)
nereye=D('nereye','Hangi ay, nereye?',8,
 B('zaman','Bir yılın takvimi',
  M('Kar mevsimi. Uludağ, Kartalkaya, Erciyes, **Palandöken**, Sarıkamış. Antalya’da ise 15 derece ve yağmur.',t='Aralık – mart',goster='uludag bolu kayseri erzurum kars antalya'),
  M('En güzel iki ay. **Güneydoğu** ne sıcak ne soğuk; Kapadokya’da kayısı çiçeği, Ege’de papatya. Antik kentleri gezme zamanı: gölge yok, güneş daha yakmıyor.',38.0,34.0,1300,'Nisan – mayıs',goster='urfa mardin kapadokya efes'),
  M('Isparta’da **gül**, Van’da inci kefali göçü, Doğu Karadeniz’de yaylaya çıkış. Deniz kıyısı henüz kalabalık değil.',t='Haziran',goster='isparta van ayder antalya'),
  M('Kıyılar dolu ve pahalı, iç bölgeler kavrulur. Kaçış yönü **kuzey ve yükseklik**: Karadeniz yaylaları, Bolu, Kars, Van.',t='Temmuz – ağustos',goster='ayder bolu kars van bodrum antalya'),
  M('Deniz hâlâ sıcak, kalabalık gitti. Birçok kişiye göre **kıyının en iyi ayı**. Karadeniz’de hamsi mevsimi açılır.',t='Eylül – ekim',goster='kas bodrum antalya trabzon'),
  M('Sonbahar ormanı: Yedigöller, Abant, Kastamonu. Güneydoğu yeniden **rahat gezilir**. Zeytin hasadı başlar.',t='Kasım',goster='bolu kastamonu ayvalik gaziantep')),
 dict(t='issuz',h='İsteğe göre süz',b='.',en=39.0,boy=35.0,km=1800,istek=ISTEK,semt=[dict(yer=k,e=e,b=b) for k,e,b in SUZ],tur=[
  suz('**Ağustos.** Sıcaktan bunalmış bir aile: serin olsun, orman olsun, akşam **iyi yemek** yensin.','serin doga yemek','Trabzon üçünü de karşılıyor.'),
  suz('**Şubat.** İki arkadaş kayacak, akşam da **ünlü bir sofraya** oturacak.','kar yemek','Erzurum ya da Kayseri. İkisinde de pist şehre yakın.'),
  suz('**Nisan.** Antik kent görmek ve **iyi yemek** isteyen, denizi umursamayan bir çift.','antik yemek','Şanlıurfa ya da Gaziantep; aralarında iki saat var, birlikte gezilir.'),
  suz('**Eylül.** Sabah antik kent, öğleden sonra **sıcak deniz**.','deniz antik','Antalya ya da Efes çevresi.')]),
 S('Ağustosta Mardin’e gitmek isteyen arkadaşına ne dersin?',['Nisan ya da ekime ertele','Hemen git, en serin zamanı','Kar tatili için kışı bekle'],'Güneydoğu yazın Türkiye’nin **en sıcak** yeri; 40 derece olağandır. Taş sokaklarda öğlen yürünmez.'),
 S('Kaş’ta deniz istiyorsun ama kalabalıktan kaçıyorsun. Hangi ay?',['Ekim başı','Ağustos ortası','Şubat'],'Deniz yavaş soğur; ekim başında su **hâlâ sıcak**, okullar açılmış, fiyat düşmüştür.'),tag='Yap')

sinav=D('sinav','Boş harita',9,
 ilk('On beş il',*[(k,e) for k,e in [('34','İki kıtanın şehri.'),('06','Başkent.'),('48','Kıyısı en uzun il.'),('07','Turizm kıyısı.'),('42','Yüzölçümü en büyük.'),('38','Erciyes’in ili.'),('57','En kuzey uç.'),('61','Doğu Karadeniz’in limanı.'),('36','Ekspresin son durağı.'),('65','Göl kıyısı.'),('63','Göbeklitepe.'),('27','Baklava.'),('31','Güneydeki parmak.'),('17','İkinci boğaz.'),('58','Hızlı trenin doğu ucu.')]]),
 koy('On yer, isimsiz harita',39.0,35.0,1800,70,dict(yer='efes',b='**Efes** nerede?',ex='İzmir’in güneyi, denize yakın.'),dict(yer='kapadokya',b='**Kapadokya** nerede?',ex='Ülkenin ortası, Kayseri’nin batısı.'),dict(yer='truva',ex='Çanakkale Boğazı’nın güney ağzı.'),dict(yer='sumela',b='**Sümela** nerede?',ex='Trabzon’un güneyi.'),dict(yer='pamukkale',ex='Denizli.'),dict(yer='nemrut',b='**Heykelli Nemrut** nerede?',ex='Adıyaman.'),dict(yer='ani',ex='Kars’ın doğusu, sınırda.'),dict(yer='safranbolu',ex='Batı Karadeniz, içeride.'),dict(yer='kas',b='**Kaş** nerede?',ex='Güneybatı kıyısı, Dalaman ile Antalya’nın ortası.'),dict(yer='mardin',ex='Güneydoğu, Suriye sınırı.')),
 soh('Turist soruyor','Maya','Yanındaki koltukta, elinde harita',
  (['On günüm var, İstanbul’u gördüm. İlk kez geliyorum. Doğuya mı, batıya mı?'],('Batı ve orta: Kapadokya, Konya, Antalya, Efes.','Bir halka çiziyor, harika.','İlk gelene **halka rota**: her gün 3–4 saatten az yol, aynı yoldan dönmeden.',1),('Edirne, Kars, Bodrum, Van.','On günün sekizi yolda geçer!','Haritanın dört köşesi; yol gezmeyi yer.',0)),
  (['Kapadokya’dan Antalya’ya giderken yol üstünde ne var?'],('Konya. Mevlana Müzesi ve etli ekmek.','İkisini de not aldım.','Göreme–Konya 3 saat, Konya–Antalya 4–5 saat; tam **ortada** mola.',1),('Trabzon’a uğra.','O kuzeyde değil mi?','Trabzon ters yönde, 700 kilometre kuzeydoğuda.',0)),
  (['Son soru: bir daha gelirsem?'],('Doğuya: Mardin, Urfa, Van, Kars.','O zaman mayısta gelirim.','İki ayrı ülke gezmiş gibi olur. **Mayıs** iki bölge için de iyi.',1),('Aynısını tekrar et.','Olur da… başka yer yok mu?','Haritanın yarısını daha görmedin.',0))),
 B('oku','Haritayı kapatırken',
  M('Artık bir şehir adı duyunca aklına bir **yer** geliyor: hangi kıyıda, hangi dağın arkasında, neyle geçiniyor. Haberde “Bingöl’de deprem” dendiğinde fayların birleştiği yeri, “Rize’de sel” dendiğinde dağa çarpan bulutu görüyorsun.',goster='istanbul ankara izmir antalya trabzon van gaziantep kayseri kars'),
  dict(t='Unutmamak için',b='Trafikte öndeki **plakayı** oku. Markette paketin arkasındaki şehri haritada bul. Yeni tanıştığın birine “nerelisin?” deyip bir tek şey daha sor: “Orada ne yenir?”'),
  dict(t='Sıradaki kurslar',b='İstanbul’un içi için **İstanbul kültürü**. 1919–1923 için **Kurtuluş Savaşı ve Cumhuriyet**. Aynı harita bu kez cephelerle dolu.')),tag='Yap')

HAT=dict(yht=['28.77,41.02 29.43,40.80 29.94,40.77 30.36,40.71 29.98,40.14 30.52,39.78 32.14,39.58 32.845,39.935','32.0,39.55 32.48,37.87 33.21,37.19','32.845,39.935 33.51,39.84 34.47,39.64 34.8,39.82 36.0,39.75 37.01,39.74'],
 dogu=['32.845,39.935 33.51,39.84 34.47,39.64 34.75,39.50 35.48,38.74 36.41,39.35 37.01,39.74 37.62,39.25 38.12,39.37 39.04,39.60 39.49,39.74 40.39,39.78 41.27,39.92 42.17,40.04 42.57,40.33 43.09,40.60'],
 kaf=['26.6,40.55 27.6,40.75 28.8,40.83 29.5,40.72 30.4,40.70 31.2,40.78 32.2,40.82 33.6,41.0 34.9,40.92 36.0,40.70 37.0,40.45 38.2,40.12 39.4,39.78 40.3,39.48 41.0,39.28'],
 daf=['41.0,39.28 40.4,38.85 39.4,38.45 38.6,38.12 37.9,37.85 37.1,37.45 36.7,37.05 36.35,36.45 36.15,36.15'])
def hatla(s):
  o=[];X=Y0=0
  for q in s.split(' '):
    lo,la=map(float,q.split(','));a,b=P(la,lo);o.append(f'{a-X},{b-Y0}');X,Y0=a,b
  return ' '.join(o)
H['hat']={k:[hatla(s) for s in v] for k,v in HAT.items()}
H['renk']=dict(yht='#c8372d',dogu='#7a4a2a',kaf='#c8372d',daf='#8a2be2',o3='#2457d6',o4='#23805a',o5='#d9731e',o21='#8a4fb0',o52='#0f8a9a')
H['bolge']=BOLGE
MER={'34':(41.15,28.7),'17':(40.0,26.9),'48':(37.15,28.5),'33':(36.75,33.7),'31':(36.35,36.25),'07':(36.95,31.0),'42':(37.9,32.7)}
import shapely
def orta(L):
  X=Y0=0;p=[]
  for q in L[0].split(' '):
    a,b=q.split(',');X+=int(a);Y0+=int(b);p.append((X,Y0))
  c=shapely.Polygon(p).buffer(0).representative_point();return round(c.x/H['kx']+H['b0'],2),round(H['e0']-c.y/H['ky'],2)
H['ilad']={k:[IL[k],*((MER[k][1],MER[k][0]) if k in MER else orta(v))] for k,v in H['il'].items()}
H['yazi']=[['KARADENİZ',37.6,41.95,250,2000,0,13,'su'],['KARADENİZ',31.3,41.75,250,1300,0,13,'su'],['AKDENİZ',31.3,36.0,250,2000,0,13,'su'],['AKDENİZ',34.6,36.2,250,900,0,12,'su'],['EGE',25.55,38.75,250,2000,0,12,'su'],['Marmara\nDenizi',28.1,40.72,150,900,0,11.4,'su'],['Van Gölü',42.85,38.68,150,900,0,11.4,'su'],['Tuz Gölü',33.4,38.72,150,700,0,11.4,'su'],
 ['BULGARİSTAN',26.6,42.35,300,2000,0,11.4,'ulke'],['YUNANİSTAN',25.75,41.15,300,900,0,11.4,'ulke'],['GÜRCİSTAN',43.3,41.85,300,2000,0,11.4,'ulke'],['ERMENİSTAN',44.65,40.5,200,900,0,11.4,'ulke'],['İRAN',45.0,38.2,250,2000,0,11.4,'ulke'],['IRAK',43.6,36.4,250,2000,0,11.4,'ulke'],['SURİYE',38.8,35.95,250,2000,0,11.4,'ulke'],['Midilli',26.3,39.2,120,420,0,11.4,'ulke'],['Rodos',28.0,36.25,120,520,0,11.4,'ulke']]
H['kay']='Natural Earth · © OpenStreetMap · SRTM'
ND=dict(ist=('İstanbul','istanbul'),esk=('Eskişehir','eskisehir'),ank=('Ankara','ankara'),kon=('Konya','konya'),siv=('Sivas','sivas'),izm=('İzmir','izmir'),brs=('Bursa','bursa'),ant=('Antalya','antalya'),kay=('Kayseri','kayseri'),gor=('Göreme','kapadokya'),van=('Van','van'),trb=('Trabzon','trabzon'),erz=('Erzurum','erzurum'))
ag=dict(dugum={k:[a,yerler[y]['x'],yerler[y]['y']] for k,(a,y) in ND.items()},hat=dict(
 y1=['Hızlı tren','#c8372d',25,[['ist',0],['esk',180],['ank',270]]],y2=['Hızlı tren','#c8372d',25,[['ist',0],['esk',180],['kon',290]]],y3=['Hızlı tren','#c8372d',25,[['ank',0],['kon',105]]],y4=['Hızlı tren','#c8372d',25,[['ank',0],['siv',160]]],
 u1=['Uçak','#2457d6',130,[['ist',0],['kay',90]]],u2=['Uçak','#2457d6',130,[['ist',0],['van',120]]],u3=['Uçak','#2457d6',130,[['ist',0],['ant',75]]],u4=['Uçak','#2457d6',130,[['ist',0],['izm',65]]],u5=['Uçak','#2457d6',130,[['ank',0],['ant',65]]],u6=['Uçak','#2457d6',130,[['ank',0],['izm',75]]],u7=['Uçak','#2457d6',130,[['ank',0],['van',100]]],u8=['Uçak','#2457d6',130,[['ist',0],['trb',105]]],
 b1=['Otobüs','#23805a',30,[['ist',0],['brs',165],['izm',480]]],b2=['Otobüs','#23805a',30,[['ank',0],['gor',270],['kay',340]]],b3=['Otobüs','#23805a',30,[['ank',0],['ant',420]]],b4=['Otobüs','#23805a',30,[['kon',0],['gor',190]]],b5=['Otobüs','#23805a',30,[['kon',0],['ant',300]]],b6=['Otobüs','#23805a',30,[['ist',0],['ank',360]]],b7=['Otobüs','#23805a',30,[['siv',0],['erz',390],['van',780]]],b8=['Otobüs','#23805a',30,[['kay',0],['siv',180]]]))
UNITS=[('Bölüm 1: Haritayı kur','Denizler, komşular, bölgeler, plakalar, iklim ve faylar.',[cerceve,bolge,plaka,iklim]),
 ('Bölüm 2: Batı ve güney','Marmara, Ege, mavi yol, Toroslar.',[marmara,ege,mavi,akdeniz]),
 ('Bölüm 3: Orta ve kuzey','Bozkır, Kapadokya, Karadeniz’in iki yarısı.',[ic,kapadokya,batikar,dogukar]),
 ('Bölüm 4: Doğu','Doğu Ekspresi, Van, Güneydoğu.',[ekspres,dogu,guney]),
 ('Bölüm 5: Memlekette yaşamak','Yol, sofra, ürün, karışan adlar, tarih, mevsimler.',[yol,sofra,urun,ikiz,zaman,nereye,sinav])]
for u in UNITS:
  for l in u[2]:
    for s in l['steps']:
      if s.get('b')=='.': del s['b']
f=f'{KOK}/{ID}.json'
if not os.path.exists(f): json.dump(dict(id=ID,title='',sub='',cat='kultur',icon='🗺️',theme='petrol',hero='turkiye',flag=True,units=[]),open(f,'w',encoding='utf-8'),ensure_ascii=False)
yaz(ID,UNITS,title='Türkiye’yi tanı',sub='Hangi şehir nerede, neyiyle bilinir, nasıl gidilir? Kabartmalı gerçek haritada 81 il ve 100’den çok yer: kıyılar, bozkır, Doğu Ekspresi, sofralar, plakalar, faylar.',harita=H,yerler=yerler,ag=ag,
 review=[dict(k='Türkiye’nin denizleri',v='Karadeniz kuzeyde, Ege batıda, Akdeniz güneyde, Marmara içeride.'),dict(k='Sekiz kara komşusu',v='Yunanistan, Bulgaristan, Gürcistan, Ermenistan, Azerbaycan (Nahçıvan), İran, Irak, Suriye.'),dict(k='Yedi bölge',v='Marmara, Ege, Akdeniz, İç Anadolu, Karadeniz, Doğu Anadolu, Güneydoğu Anadolu.'),dict(k='68’den büyük plakalar',v='1989’dan sonra il olanlar: 68 Aksaray’dan 81 Düzce’ye.'),dict(k='Rize neden yağmurlu, Konya neden kuru?',v='Deniz havası dağa çarpıp yağmurunu kıyıya bırakır; arkasına kuru hava geçer.'),dict(k='İki büyük fay',v='Kuzey Anadolu Fayı (Bingöl–Marmara), Doğu Anadolu Fayı (Bingöl–Hatay).'),dict(k='İki Nemrut',v='Heykelli olan Adıyaman’da, yanardağ olan Bitlis’te.'),dict(k='İl ve merkez adı ayrı olanlar',v='Kocaeli–İzmit, Sakarya–Adapazarı, Hatay–Antakya.'),dict(k='Peribacası nasıl oluşur?',v='Yumuşak tüfün üstündeki sert taş altını yağmurdan korur, çevresi aşınır.'),dict(k='Fındık, çay, kayısı, incir',v='Ordu–Giresun, Rize, Malatya, Aydın.'),dict(k='Adana ile Urfa kebabı',v='Aynı kıyma; Adana acılı, Urfa acısız.'),dict(k='Güneydoğu ne zaman gezilir?',v='Nisan, mayıs, ekim. Yazın 40 dereceyi bulur.')])
