from kur import *
ID='nefes'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t'] in('pace','rate','reso')},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
KR='#b5483a';YS='#2f7d43';TR='#b85a00';GR='#6b645c';MV='#2f76a8'
def eski(k,**q): return dict(E[k],**q)
def cg(x=240,y=166,**k): return ob('ciger',x,y,**k)
def nb(y=130,**k): return ob('nabizcizgi',240,y,**k)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)

tani=D('sayi','Nefesinle tanış',8,
 A('Hem kendi kendine, hem senin elinde',
  T('Kalbine “yavaşla” diyemezsin. Midene, tansiyonuna da. Ama **nefes** başka: kendi kendine çalışır, istersen **direksiyona geçersin**.',c=cg(sn=4,kr=0)),
  T('Üstelik ötekiler ona **uyar**. Nefesi yavaşlatınca kalp de, gerginlik de peşinden gelir. Bu kurs o kapıyı kullanmayı öğretiyor.',c=dict(sn=9,kr=1)),
  T('Önce bugünkü halini ölç. Dinlenirken çoğu yetişkin dakikada **12–20** nefes alır. Kursta seni bir süreliğine **6’ya** indireceğiz.',yeni=1,a=ob('cubuk',170,225,h=150,w=90,c='#d98a5a',t='dinlenirken',d='12–20'),b=ob('cubuk',330,225,h=55,w=90,c='#7ab08a',t='hedef ritim',d='6'))),
 eski('sayi1',h='Bir dakika say',b='Rahat otur, nefesini **değiştirmeye çalışma**. Her verişte düğmeye dokun.',ex='Nefesini saymak bile onu biraz yavaşlatır, fark etmişsindir. Sonda bir kez daha ölçeceğiz.'),
 A('Bebek gibi',
  T('Gergin insan **omuzlarıyla** nefes alır: göğüs kalkar, boyun sertleşir, hava ciğerin üst köşesinde kalır.',c=cg(sn=2.4,kr=0,gog=1,t='göğüsten: hızlı, sığ')),
  T('Ciğerin altında kubbe gibi bir kas var: **diyafram**. Aşağı inince hava dibe kadar dolar, **karın** öne çıkar. Uyuyan bebeğin karnı bu yüzden inip kalkar.',c=dict(sn=7,kr=1,gog=0,t='karından: yavaş, derin')),
  T('Burundan mı, ağızdan mı? Alırken **burundan**: burun havayı süzer, ısıtır, nemlendirir. Verirken ikisi de olur; ağzı büzüp vermek verişi **uzatır**.',c=dict(t='burundan al'))),
 dict(t='karar',h='Elin karnında',k='Dene',d=[dict(b='Bir elini göğsüne, bir elini karnına koy. Üç kez normal nefes al. Hangi elin **daha çok** kalktı?',o=[['Göğsümdeki','Gergin ya da dik oturuyorsan çok olağan. Omuzlarını bırak, karnını sıkma; nefesi **kemerine kadar** indir.'],['Karnımdaki','Güzel: diyaframın çalışıyor. Şimdi göğsündeki eli hiç kıpırdatmadan dene.'],['İkisi eşit','Omuzlarını düşür. Nefes önce karna, en son göğse gelsin.']]),dict(b='Bir kez daha, **sırtüstü yatar gibi** gevşeyerek. Karnındaki el kalkarken göğüstekini durdurabiliyor musun?',o=[['Evet','İşte aradığımız nefes. Bundan sonraki her alıştırma bununla.','son','Oldu'],['Henüz değil','Akşam yatağa uzanınca karnına bir kitap koy; kitabı kaldır, indir. Yatarken kendiliğinden gelir.','son','Olur, acele yok']])],ex='Dar kemer ve “karnını içeri çek” alışkanlığı bu nefesin iki düşmanıdır.'),
 eski('diyafram2',h='İlk yavaş nefesler',b='Daire büyürken **burundan** al, küçülürken yavaşça ver. Karnındaki el kalksın.'),tag='Yap')

uzun=D('uzun','Uzun ver, kalp yavaşlasın',8,
 A('Verişin gizli freni',
  T('Nabzın sandığın gibi düzgün atmaz. **Alırken** biraz hızlanır, **verirken** yavaşlar. Kırmızı çizgideki atışların arasına bak: mavi inerken **açılıyorlar**.',n=nb(sn=8,gen=0.9)),
  T('Nedeni **vagus siniri**: beyinden kalbe inen fren teli. Verirken frene basılır. O halde verişi **uzatırsan** frende daha çok kalırsın.',y=Y(240,30,'veriş = fren',22,MV))),
 eski('uzun1',h='4 al, 6 ver',b='Daire büyürken **basılı tut** (al), küçülürken bırak (ver). Verişi mum üfler gibi, yavaşça.'),
 A('Yanlış öğüt: “derin nefes al”',
  T('Telaşlıyken arka arkaya **derin ve hızlı** nefes almak işi kötüleştirir: baş döner, parmaklar karıncalanır. Doğru öğüt: “**yavaş ver**”.',k1=kt(130,130,'“derin al!”',180,70,'#ffd9cf',z1=24),k2=kt(350,130,'“yavaş ver”',180,70,'#d9f0dd',z1=24))),
 S('Sınav salonundasın, kalbin küt küt. Kâğıtlar dağıtılıyor, bir dakikan var. Hangisi?',['Beş altı kez 4 alıp 7 veririm, kimse fark etmez','On kez olabildiğince derin ve hızlı alırım','Nefesimi tutup kalbimin durulmasını beklerim','Kalbimi düşünür, yavaşlamasını isterim'],'Bir dakika, altı uzun veriş eder. Gözün açık, sessiz, yerinde. Kalbi doğrudan yavaşlatamazsın ama **verişle** frene basabilirsin.'),tag='Yap')

cift=D('cift','Acil fren: iç çekiş',7,
 A('Bedenin kendi numarası',
  T('Ağlayan çocuk sonunda **iki kez içini çeker**, durulur. Sen de farkında olmadan saatte birkaç kez iç çekersin.',k=kisi(240,235,s=1.3,yuz='uzgun',an='nabiz')),
  T('Ciğerinde yüz milyonlarca küçük **balon** var. Sığ nefeste bazıları söner, yapışır. Üst üste iki alış onları yeniden **açar**.',yeni=1,**{f'b{i}':ob('daire',110+(i%5)*65,95+(i//5)*70,w=[24,10,24,24,9,24,24,11,24,24][i],c='#f3b9bb') for i in range(10)},t=Y(240,240,'sönmüş balonlar',18,KR)),
  T('Sonra uzun bir veriş, birikmiş karbondioksiti atar. Bir iki tekrar, saniyeler içinde **omuzlarını düşürür**.',**{f'b{i}':dict(w=26) for i in (1,4,7)},t=dict(t='açıldı',c=YS))),
 eski('cift2',h='Al, bir yudum daha, uzun ver',b='Burundan al; dolunca **üstüne** kısa bir yudum daha çek; sonra ağzından uzun uzun ver. Alırken basılı tut.'),
 karar('Bir gün, üç an',
  dict(z='08.40, trafik',b='Biri önüne kırdı. Ellerin titriyor, kornadasın.',a=dict(yol=ob('fon',240,145,z=-9,c='#8b8f98'),k=ob('oto',130,170,s=1.3),k2=ob('oto',310,140,s=1.3,r=24,c='#c0392b',f=dict(x=230,y=40))),
   o=[['İki kez iç çekiş, gözüm yolda','On saniye sürdü. Öfke geçmedi ama direksiyon yeniden sende.'],['Gözümü kapatıp on uzun nefes','Araba kullanırken göz kapanmaz.']]),
  dict(z='14.00, toplantı',b='On dakika sonra zor bir konuşma var. Uyanık ama sakin olman gerek.',a=dict(yol=None,k=None,k2=None,m=kisi(240,235,ceket=1,c='#33415c')),
   o=[['Beş dakika 4 al, 6 ver','Sesin titremeden başladın.'],['Uyku nefesi yaparım','Toplantıya esneyerek girdin.']]),
  dict(z='23.30, yatak',b='Yatıyorsun ama kafan hâlâ toplantıda.',a=dict(m=None,g=ob('fon',240,145,z=-9,c='#1d2440'),t=yazi(240,150,'zZ',44,'#8fa0d8')),
   o=[['Yavaş, uzun verişler; saymayı bırakırım','Kaçıncıda uyuduğunu hatırlamıyorsun.','son','İyi geceler'],['Telefonda bir nefes videosu açarım','Üç video sonra saat birdi.','son','Ekran kazandı']]),
  ex='Kısa ve acil: **iç çekiş**. Birkaç dakikan varsa: **uzun veriş**. Araç hep yanında, ücretsiz.'),tag='Yap')

kutu=D('kutu','Kutu ve ritim',8,
 A('Dört kenar',
  T('**Kutu nefesi**: 4 al, 4 bekle, 4 ver, 4 bekle. Askerler ve cerrahlar gergin işten önce kullanır. Saymak zihni **meşgul** eder, kaygıya yer kalmaz.',a=ob('cizgi',160,60,x2=320,y2=60,c=MV,w=8,t='al 4'),b=ob('cizgi',320,60,x2=320,y2=210,c='#b9ad96',w=8),c=ob('cizgi',320,210,x2=160,y2=210,c=YS,w=8,t='ver 4'),d=ob('cizgi',160,210,x2=160,y2=60,c='#b9ad96',w=8),t=yazi(375,140,'bekle 4',16,GR),u=yazi(105,140,'bekle 4',16,GR)),
  T('Beklerken boğazını **kilitleme**; yalnız dur. Başın dönerse bırak, normal nefese dön. Zor geliyorsa kenarları **3** yap.',y=yazi(240,145,'sıkma,\nyalnız dur',20,TR)),
  T('Kalp ya da akciğer hastalığın, yüksek tansiyonun varsa veya hamileysen **nefes tutmalı** kalıpları atla. 4 al 6 ver aynı işi beklemeden görür.',y=dict(t='tutmak\nşart değil'))),
 eski('kutu2',h='Üç tur kutu',b='Alırken basılı tut. Beklerken ve verirken **bırak**. Omuzların kıpırdamasın.'),
 A('Neden altı?',
  T('Nefesi dakikada **6’ya** indirince ilginç bir şey olur: nabzın dalgası **büyür**. Salıncağı tam zamanında itmek gibi; kalp ile nefes aynı ritme girer.',n=nb(sn=10,gen=1)),
  T('Bunu eskiler deneyerek bulmuş olabilir. İtalya’da bir ekip ölçtü: Latince **tespih duası** da, “om” mantrası da nefesi kendiliğinden dakikada **6’ya** indiriyordu.',y=Y(240,30,'dua, ilahi, ninni: hep yavaş',18,MV))),
 eski('rezonans1',h='Dalganın büyüdüğü yer',b='Bu **örnek** bir kalp, seninki değil. Nefes hızını değiştir; nabız dalgası nerede en büyük oluyor, bul.'),
 eski('rezonans3',h='Bir dakika, altı nefes',b='5 al, 5 ver. Alırken basılı tut. Bu ritmi günde beş dakika yapanlarda gerginlik haftalar içinde azalıyor.'),tag='Yap')

panik=D('panik','Nefes kötüye giderken',9,
 A('Çok nefes, az hava hissi',
  T('Panikte insan “nefes alamıyorum” der ama aslında **fazla** alıyordur. Hızlı nefes kandaki **karbondioksiti** düşürür.',c=cg(sn=1.3,kr=0,gog=1)),
  T('Karbondioksit düşünce damarlar daralır: baş döner, parmak ve dudak **karıncalanır**, göğüs sıkışır. Bunlar korkuyu artırır, korku nefesi hızlandırır.',yeni=1,k1=kt(100,90,'korku',120,56,'#ffd9cf',z1=20),o1=ok(165,90,300,90),k2=kt(370,90,'hızlı nefes',130,56,'#ffe2c4',z1=18),o2=ok(370,122,300,195),k3=kt(240,215,'karıncalanma',150,56,'#fff1cc',z1=18),o3=ok(165,200,105,125)),
  T('Halkayı kırmanın yeri **veriş**. Panik atak birkaç dakikada tepeye çıkar, çoğu **yarım saat** içinde söner. Öldürmez, ama öyle hissettirir.',y=Y(240,150,'burada kır: yavaş ver',18,YS)),
  T('Eskiden **kâğıt torba** önerilirdi. Artık önerilmiyor: oksijeni de düşürür ve sorun astım ya da kalp ise **tehlikelidir**.',yeni=1,k=kt(240,130,'kâğıt torba',200,80,'#e8d9b8',z1=26),x=ob('carpi',240,130,w=44))),
 karar('Metroda biri',
  dict(z='Yanındaki',b='Yanında oturan genç bir kadın hızlı hızlı soluyor, ellerini ovuşturuyor: “Ölüyorum galiba.” Göğüs ağrısı yok, daha önce de olmuş.',a=dict(z=ZEMIN,k=kisi(280,235,kad=1,c='#8a5a7a',yuz='saskin',an='titre'),s=kisi(170,235)),
   o=[['“Buradayım. Birlikte yavaşça verelim.”','Sana baktı. İlk iki nefeste uymadı, üçüncüde uydu.'],['“Sakin ol, bir şeyin yok!”','“Var!” dedi, daha hızlı solumaya başladı.'],['“Derin derin nefes al!”','Aldı, aldı… parmakları iyice uyuştu.']]),
  dict(z='Ne kadar?',b='Birlikte nefes veriyorsunuz. Nasıl bir ritim **göstereceksin**?',a=dict(k=dict(an='')),
   o=[['Kısa al, uzun ver; sayıyı elimle göstererek','Omuzları indi. Beş dakika sonra konuşabiliyordu.','son','Ritmi sen verdin'],['7 tutmalı bir teknik','Zaten havasız hissediyordu; tutunca korkusu geri geldi.','son','Şimdi tutma zamanı değil']]),
  ex='Göğüs ağrısı kola ya da çeneye **yayılıyorsa**, dudak morarıyorsa, ilk kez oluyorsa ya da yarım saatte geçmiyorsa: **112**. Panik mi kalp mi, sen ayırmak zorunda değilsin.'),
 eski('panik3',h='Ona ritmi göster',b='Sen yapıyorsun, o seni izliyor: 3 al, 6 ver. **Düzgün** ol ki uyabilsin.'),
 A('Öldüren numara',
  T('Dalmadan önce hızlı hızlı nefes alıp “daha uzun kalırım” diyenler var. Oysa oksijen **artmaz**; yalnız “nefes al!” diye bağıran karbondioksit **azalır**.',a=ob('fon',240,220,z=-8,c='#5aa8d0'),k=ob('kisi',240,250,s=1,c='#c8372d')),
  T('Alarm sustuğu için yüzücü hiçbir şey hissetmeden suyun altında **bayılır**. İyi yüzücüler, sığ havuzlarda, her yaz. **Suya girmeden hızlı soluma. Suda nefes tutma yarışı yapma.**',y=Y(240,50,'alarmı susturma',24,KR))),
 S('Havuzda iki genç yarışacak: “Önce yirmi kere hızlı hızlı alalım, dipten boydan boya geçeriz.” Ne dersin?',['Yapmayın: uyarı gelmeden bayılırsınız','İyi fikir: ciğere daha çok oksijen dolar','Yirmi çok, on kere yeter','Sığ yerde yapın, orada tehlikesi yok'],'“Shallow water blackout”: sığ suda bayılma. Kurbanların çoğu iyi yüzücüdür. Suyun içinde ilk refleks nefes **almaktır**.'),tag='Yap')

uyku=D('uyku','Yatak ve her gün',8,
 A('Uykuya kapı',
  T('Uyku çağrılınca gelmez, kapı açılınca girer. Uzun veriş o kapıyı aralar. En bilinen kalıp **4-7-8**: 4 al, 7 bekle, 8 ver.',g=ob('fon',240,145,z=-9,c='#1d2440'),a=yazi(100,155,'4',60,'#8fc0ff'),b=yazi(240,155,'7',60,'#c9d3ee'),c=yazi(380,155,'8',60,'#8fe0b0')),
  T('Önemli olan sayılar değil, **oran**: veriş alışın iki katı. 7 saniye bekleyemiyorsan 2-3-4 yap ya da hiç bekleme.',y=yazi(240,235,'2 – 3 – 4 de olur',20,'#ffd98a')),
  T('Yirmi dakikada uyuyamadıysan **kalk**, loş ışıkta sıkıcı bir şey yap, uykun gelince dön. Yatak, beklenen değil uyunan yer olarak kalsın.',y=dict(t='yatak = uyku'))),
 eski('uyku1',h='Bir kez öğren, sonra telefonsuz',b='Dört tur izle, ritmi **ezberle**. Bu gece yatakta telefonsuz, içinden sayarak yap.'),
 A('Karbondioksite alışmak',
  T('“Nefes al” isteğini oksijen değil, biriken **karbondioksit** verir. Ona duyarlı beden çabuk telaşlanır, sık nefes alır. Bunu evde ölçebilirsin.',c=cg(sn=0,dolu=0.1,t='normal ver, sonra bekle')),
  T('Koşarken olan da budur: kasların **karbondioksiti** ciğerinin atabildiğinden hızlı üretir. Soluk soluğa kalmak ciğerinin küçüklüğünü değil, kaslarının fazla çalıştığını söyler.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='kas üretir',c='#f8ded8',z1=20),k2=ob('kutu',355,120,w=205,h=88,t='ciğer atar',c='#cfe6f5',z1=20))),
 dict(t='tut',h='İlk istek ne zaman geliyor?',b='Normal bir nefes al, normal **ver**. Burnunu kapat ve bekle. **İlk** nefes isteğinde dur; dayanma yarışı değil.',ex='Yavaş nefes çalıştıkça bu süre uzar. Haftada bir, sabah, aynı koşulda bak.'),
 S('Koşuya yeni başladın, üç dakikada soluk soluğasın. Hangi değişiklik en çok işe yarar?',['Konuşabilecek kadar yavaşlarım, ritim adımlara oturur','Daha hızlı koşar, çabuk bitiririm','Ağzımdan kısa kısa alırım','Arada nefesimi tutar, ciğerimi alıştırırım'],'Çok başlangıçta sorun nefes değil **tempodur**. Yanındakiyle cümle kurabildiğin hız doğru hızdır. Çoğu koşucu üç adım al, iki adım ver ritmine kendiliğinden oturur.'),
 eski('gunluk0',h='Aynı dakika, yeniden',b='Başta yaptığın ölçüm. Her verişte dokun.'),
 A('Çantanda ne var?',
  T('**Ani öfke, irkilme**: iki kez iç çekiş. **Birkaç dakikan var**: 4 al, 6 ver. **Odaklanacaksın**: kutu. **Yatak**: uzun ve sayısız veriş.',k1=kt(125,75,'iç çekiş\n10 saniye',190,80,'#ffe2c4',z1=19),k2=kt(355,75,'4 al, 6 ver\n5 dakika',190,80,'#cfe6f5',z1=19),k3=kt(125,195,'kutu\nişten önce',190,80,'#fff1cc',z1=19),k4=kt(355,195,'uzun veriş\nyatakta',190,80,'#ddd9f0',z1=19)),
  T('Nefes bir **araçtır**, tedavi değil. Haftalardır uyuyamıyor, sık panik yaşıyor ya da günün çoğunu kaygıyla geçiriyorsan bir uzmanla konuşmak en kısa yoldur.')),tag='Yap')

yaz(ID,[('Bölüm 1: Tanış','Ölç ve karnına indir',[tani]),('Bölüm 2: Fren','Uzun veriş, iç çekiş, kutu',[uzun,cift,kutu]),('Bölüm 3: Zor anlar','Panik, su, uyku',[panik,uyku])],
 sub='Kalbine yavaşla diyemezsin ama nefesine diyebilirsin. Ölç, karnına indir, verişi uzat; panikte birine ritim göster, suda öldüren hatayı öğren, bu gece telefonsuz uyu.',
 review=[dict(k='Karın nefesi',v='Diyafram iner, karın çıkar, omuz kıpırdamaz.'),dict(k='Veriş = fren',v='Verirken kalp yavaşlar. 4 al, 6 ver.'),dict(k='İç çekiş',v='Al, bir yudum daha, uzun ver. Ani gerginlikte bir iki kez.'),dict(k='Kutu',v='4 al, 4 bekle, 4 ver, 4 bekle. İşten önce.'),dict(k='Dakikada altı',v='Kalp ile nefes aynı ritme girer; dalga en büyük.'),dict(k='Panikte',v='Fazla nefes alınıyor. Yavaş ver; torba kullanma.'),dict(k='Yanındaki panikteyse',v='“Buradayım.” Kısa al, uzun ver; ritmi sen göster.'),dict(k='112',v='Yayılan göğüs ağrısı, morarma, ilk kez olması, geçmemesi.'),dict(k='Suya girmeden',v='Hızlı soluma: alarm susar, su altında bayılırsın.'),dict(k='Uyku',v='Veriş alışın iki katı. 20 dakikada olmadıysa kalk.')])
