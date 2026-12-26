from kur import *
ID='satranc'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t'] in('chess','chessq')},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
KR='#b5483a';YS='#2f7d43';TR='#b85a00';GR='#6b645c'
def eski(k,**q):
  r=dict(E[k],**q)
  if r.get('kicker'): r['kicker']=''
  return r
def tt(fen,x=240,**k): return ob('tahta',x,145,n=fen+(' w - - 0 1' if ' ' not in fen else ''),**k)
def Y(x,y,t,z=18,c=TR,**k): return yazi(x,y,t,z,c,**k)
def cq(fen,q,o,ex,a=0,**k): return dict(t='chessq',q=q,fen=fen,o=o,a=a,sh=1,ex=ex,**k)
def ch(h,b,fen,goal,sol,ex,**k): return dict(t='chess',h=h,b=b,fen=fen,goal=goal,sol=sol,ex=ex,**k)
BAS='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR'

tas=D('kale-fil','Taşlar yürüyor',10,
 A('Altmış dört kare',
  T('Tahta 8 × 8 kare. Sütunların harfi, sıraların sayısı var. Sarı kare **e4**: e sütunu, 4. sıra. Bütün dünya hamleleri böyle söyler.',t=tt('8/8/8/8/8/8/8/8',hl='e4')),
  T('Amaç rakibin **şahını** köşeye sıkıştırmak. Şahı kendin almazsın; kaçacak yeri kalmayınca oyun biter. Buna **mat** denir.',t=dict(n=BAS+' w - - 0 1',hl=''))),
 A('Uzağa gidenler',
  T('**Kale** düz gider: ileri, geri, sağa, sola. Önü kapanana kadar istediği kadar. Rakip taş varsa **onun karesine** girer ve alır.',t=tt('8/8/8/8/3R4/8/8/8',ok='d4d8 d4d1 d4a4 d4h4')),
  T('**Fil** çapraz gider. Hep **aynı renkte** kalır; o yüzden iki filin olur, biri beyaz karelere, biri siyahlara bakar.',t=dict(n='8/8/8/8/3B4/8/8/8 w - - 0 1',ok='d4h8 d4a1 d4a7 d4g1')),
  T('**Vezir** ikisinin toplamıdır: hem kale, hem fil. Tahtanın en güçlü taşı.',t=dict(n='8/8/8/8/3Q4/8/8/8 w - - 0 1',ok='d4d8 d4d1 d4a4 d4h4 d4h8 d4a1 d4a7 d4g1')),
  T('**Şah** her yöne gider ama yalnız **bir** kare. Rakibin vurduğu kareye **giremez**.',t=dict(n='8/8/8/8/3K4/8/8/8 w - - 0 1',ok='d4d5 d4e5 d4e4 d4e3 d4d3 d4c3 d4c4 d4c5'))),
 eski('kale-fil1',b='Kaleni **h8**’e götür. Siyah fil yerinden oynamaz ama gördüğü karelere basarsan kaleni alır.'),
 eski('kale-fil4'),
 A('L çizen at',
  T('**At** iki kare düz, bir kare yana gider: **L**. Yolunda taş olsa da **üstünden atlar**; bunu yapan tek taştır.',t=tt('8/8/8/8/3N4/8/8/8',hl='c6 e6 b5 f5 b3 f3 c2 e2')),
  T('Tuhaf yanı: en yakın kare ona **uzaktır**. Yanındaki kareye varması üç hamle ister. Bunu bilen oyuncu attan **bir çapraz** öteye kaçar.',t=dict(n='8/8/8/8/3N4/8/8/8 w - - 0 1',hl='',kot='e5'))),
 eski('at3',b='Atı **g8**’e götür. Piyonlar çaprazlarına vurur; o karelere basma.'),
 eski('at4'),tag='Yap')

piy=D('piyon','Piyonların gizli gücü',10,
 A('Küçük ama inatçı',
  T('**Piyon** yalnız ileri gider: bir kare, ilk hamlesinde istersen iki. Geri dönüşü yoktur; her piyon hamlesi **kalıcıdır**.',t=tt('8/8/8/8/8/8/4P3/8',ok='e2e4')),
  T('Ama **çapraz** alır. Önündeki taşı alamaz, ona **takılır**.',t=dict(n='8/8/8/3p1p2/4P3/8/8/8 w - - 0 1',ok='e4d5 e4f5')),
  T('Karşıya varan piyon istediğin taşa dönüşür; neredeyse her zaman **vezire**. Buna **terfi** denir. Tahtada iki vezirin olabilir.',t=dict(n='8/4P3/8/8/8/8/8/8 w - - 0 1',ok='e7e8')),
  T('Az bilinen kural: rakip piyon iki kare atlayıp yanına gelirse, onu **bir kare atlamış gibi** alabilirsin. Yalnız **hemen** o hamlede. Adı **geçerken alma**.',t=dict(n='8/8/8/3pP3/8/8/8/8 w - - 0 1',ok='d7d5 e5d6',hl='d6'))),
 dict(t='anlat',h='Tahta nasıl dizilir?',bicim='adim',beats=[dict(t='Tahtayı çevir',b='Sağ alt köşen **beyaz** kare olsun. Kahvedeki yanlış dizilmiş tahtaların çoğu buradan belli olur.',a=dict(t=tt('8/8/8/8/8/8/8/8',hl='h1'))),
  dict(t='Köşeden içeri',b='Köşelere **kaleler**, yanlarına **atlar**, onların yanına **filler**.',a=dict(t=dict(n='8/8/8/8/8/8/8/RNB2BNR w - - 0 1',hl=''))),
  dict(t='Vezir ve şah',b='Vezir **kendi renginde** durur: beyaz vezir beyaz karede, siyah vezir siyah karede. Kalan kare şahın.',a=dict(t=dict(n='8/8/8/8/8/8/8/RNBQKBNR w - - 0 1',hl='d1'))),
  dict(t='Piyonlar ve ilk hamle',b='Piyonlar bir ön sıraya. Rakip aynısını karşıda kurar. İlk hamle hep **beyazındır**, sonra sırayla oynanır.',a=dict(t=dict(n=BAS+' w - - 0 1',hl=''))),
  dict(t='Hamle nasıl yazılır?',b='Taşın harfi, sonra gittiği kare: Ş şah, V vezir, K kale, F fil, A at. **Af3**: at f3’e gitti. Piyonun harfi yoktur; yalnız **e4** yazılır.',a=dict(t=dict(n='rnbqkbnr/pppppppp/8/8/8/5N2/PPPPPPPP/RNBQKB1R b - - 0 1',ok='g1f3',hl='f3')))]),
 dict(t='chgame',h='Piyon savaşı',b='Yalnız piyonlar ve şahlar. Önce **vezir çıkan** kazanır. Yan yana duran piyonlar birbirini korur; tek kalan düşer.',fen='4k3/pppppppp/8/8/8/8/PPPPPPPP/4K3 w - - 0 1',hedef='terfi',sev=1,seed=4,ex='Önünde ve yan sütunlarında rakip piyon kalmayan piyona **geçer piyon** denir. Büyük oyunlarda da işi o bitirir.'),
 A('Şahını sakla: rok',
  T('Bir kez, iki taşı birden oynatabilirsin. Şah kaleye doğru **iki kare** gider, kale üstünden atlar. Şah güvene, kale oyuna.',t=tt('8/8/8/8/8/8/5PPP/4K2R',ok='e1g1 h1f1')),
  T('Şartı var: ikisi de **hiç oynamamış**, araları boş; şah o an tehdit altında değil ve vurulan bir kareden **geçmiyor**.',t=dict(n='8/8/8/8/8/8/5PPP/5RK1 w - - 0 1',ok=''))),
 eski('vezir-sah-piyon5'),tag='Yap')

bed=D('deger','Bedava taş görmek',10,
 A('Taşların fiyatı',
  T('Piyon **1**, at ve fil **3**, kale **5**, vezir **9**. Takas yaparken cebinde bir terazi: 3 verip 5 almak kârdır.',t=tt('8/8/8/8/1P1N1R2/3B3Q/8/8')),
  T('Acemi oyunları büyük planla değil, **bedava taşla** biter. Bir taş vuruluyor ve kimse onu **korumuyorsa** bedavadır.',t=dict(n='6k1/5ppp/8/3n4/8/8/5PPP/3R2K1 w - - 0 1',ok='d1d5',kot='d5')),
  T('Aynı at, bu kez bir piyon arkasında duruyor. Alırsan **geri alınırsın**: 5 verip 3 almış olursun.',t=dict(n='6k1/5ppp/4p3/3n4/8/8/5PPP/3R2K1 w - - 0 1',ok='d1d5 e6d5',kot=''))),
 dict(t='chtara',h='Göz taraması',b='Siyahın **korumasız ve vurulan** taşlarına dokun. Vurulan ama korunan tuzaklara aldanma.',kim='b',tur=['rnbqkb1r/pppp1ppp/5n2/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3','r2q1rk1/pbp2ppp/1pnp4/2b1p3/2B1P1n1/2NP1N1P/PPP2PP1/R1BQ1RK1 w - - 0 9','r4rk1/1pp1qppp/p1n5/3b4/3P4/2N1B3/PP2QPPP/R4RK1 w - - 0 14']),
 eski('deger1'),
 eski('deger3',q='Siyah oynuyor ve bir piyon avlamak istiyor. Her şeyden önce neye bakmalı?',o=['d5’teki kendi vezirine','e6’daki kendi filine','g2’deki beyaz piyona','Rok atıp atamayacağına'],a=0,sh=1,arrows=[],ex='c3’teki at vezire saldırıyor. Avlanmaya çıkmadan önce **evine** bak: rakibin son hamlesi neyi tehdit ediyor?'),
 dict(t='chgame',h='İlk gerçek oyunun',b='Rakip acemi. Kazanmaya değil, **taş bağışlamamaya** oyna. İki piyondan fazlasını kaybedeceğin hamlede koç seni durdurur.',sev=1,seed=9,kisa=1,ex='Bitirmek zorunda değilsin; öndeyken “Oyunu bitir” diyebilirsin.'),tag='Yap')

sah=D('sah','Şah ve mat',10,
 A('Şah çekildi!',
  T('Bir taş şahı vuruyorsa **şah çekilmiştir**; o hamlede kurtulmak zorundasın. Üç yol var: **kaç**…',t=tt('4k3/8/8/8/8/8/8/K3R3',ok='e1e8 e8d7')),
  T('…**araya** bir taş koy…',t=dict(n='4k3/8/8/1b6/8/8/8/K3R3 w - - 0 1',ok='e1e8 b5e2')),
  T('…ya da şah çeken taşı **al**. Üçü de olmuyorsa: **mat**.',t=dict(n='4k3/8/8/8/1b6/8/8/K3R3 w - - 0 1',ok='b4e1'))),
 eski('sah1',b='Siyah at şah çekti ve aynı anda vezirine bakıyor. Üç yoldan yalnız biri **hiçbir şey kaybettirmez**.'),
 eski('sah2',h='Kendi evinde hapis'),eski('sah5'),eski('sah4'),eski('sah6'),
 A('Pat: kazanırken berabere',
  T('Sıra siyahta. Şah vurulmuyor ama gidecek **hiçbir** karesi yok. Bu mat değil **pattır**: oyun **berabere** biter.',t=tt('k7/8/1Q6/8/8/8/8/K7',kot='a7 b8 b7')),
  T('Çok öndeyken en büyük tehlike budur. Rakibin tek şahı kaldıysa her hamlende sor: **gidecek bir karesi** kaldı mı?',t=dict(ok='',hl='a8')),
  T('Beraberliğin başka yolları da var: iki oyuncu **anlaşır**, aynı konum **üç kez** oluşur, elli hamle boyunca ne taş alınır ne piyon oynar ya da mat edecek kadar taş kalmaz (yalnız iki şah gibi).',t=dict(n='8/8/3k4/8/8/4K3/8/8 w - - 0 1',ok='',kot='',hl=''))),
 eski('vezir-mat2',fen='k7/8/1K6/8/8/8/7Q/8 w - - 0 1',sol=['h2h8'],b='Şah köşede. **Tek hamlede** mat et; yanlış yere koyarsan pat olur.'),tag='Yap')

bitir=D('merdiven','Oyunu bitirmek',11,
 A('Merdiven',
  T('İki kalen varsa şahı basamak basamak **kenara** sürersin. Biri bir sırayı kapatır, öteki bir sonrakinden şah çeker.',t=tt('8/8/4k3/7R/8/8/8/K5R1',ok='h5h6',hl='a5 b5 c5 d5 e5 f5 g5')),
  T('Şah kaleye yaklaşırsa kaleyi tahtanın **öbür ucuna** at. Düz çizgide uzaklık kaleye hiçbir şey kaybettirmez.',t=dict(n='8/8/5k1R/6R1/8/8/8/K7 w - - 0 1',ok='h6a6',hl=''))),
 eski('merdiven1'),eski('merdiven3'),
 A('Vezirle kutu',
  T('Vezirini rakip şaha **bir at hamlesi** uzağa koy. Şah küçük bir kutuya girer. O nereye giderse vezirin **aynı şekilde** onu izlesin.',t=tt('8/8/8/4k3/8/3Q4/8/4K3',hl='d3',ok='')),
  T('Kutu daralıp şah kenara gelince **dur** (yoksa pat!) ve kendi şahını yanına getir. Vezir tek başına mat edemez.',t=dict(n='7k/5Q2/8/8/8/8/8/4K3 w - - 0 1',ok='e1f2 f2g3 g3h4',hl='f7'))),
 eski('vezir-mat3'),
 A('Piyon yarışı',
  T('Piyonun koşuyor, şahın uzakta. Rakip şah yetişir mi? Kafanda bir **kare** çiz: piyondan son sıraya kadar, aynı genişlikte.',t=tt('8/8/8/8/1P4k1/8/8/K7',hl='b4 c4 d4 e4 f4 b5 f5 b6 f6 b7 f7 b8 c8 d8 e8 f8')),
  T('Sıra ondayken şahı kareye **girebiliyorsa** yetişir, giremiyorsa yetişemez. Saymaya gerek kalmaz.',t=dict(ok='g4f5'))),
 cq('8/8/8/8/1P4k1/8/8/K7 w - - 0 1','Sıra beyazda. Piyon hemen koşarsa siyah şah yakalar mı?',['Yakalayamaz: kare küçüldü, şah dışarıda kaldı','Yakalar: şah piyondan hızlıdır','Yakalar: beyaz şah çok uzakta','Yakalayamaz ama ancak beyaz şah yardım ederse'],'Piyon b5’e gidince kare b5–e8 olur; g4’teki şah içine giremez. Sıra **siyahta** olsaydı f5’e girer ve yakalardı. Tek hamle, bütün oyun.',hl=['b5','e5','b8','e8']),
 ch('Şahınla yol aç','Beyaz oynar. Piyonunu vezir yap. **Şah önden** gider, piyon arkadan.','4k3/8/4K3/4P3/8/8/8/8 w - - 0 1','line',['e6d6','e8d8','e5e6','d8e8','e6e7','e8f7','d6d7'],'Artık hiçbir şey e8’i durduramaz. Kural: oyun sonunda şah saklanmaz, **savaşır**.',alt={'0':['e6f6']},hint='Piyonu değil şahı oynat: rakip şahın karşısına geç.'),tag='Yap')

tak=D('catal','Taktik: iki kuş',11,
 A('Çatal',
  T('Rakip her hamlede **bir** şeyi kurtarabilir. Sen aynı anda **iki** şeye vurursan biri düşer. Buna **çatal** denir.',t=tt('2q3k1/4Nppp/8/8/8/8/5PPP/6K1',ok='e7g8 e7c8')),
  T('En sinsi çatalcı **attır**: vurduğu taşların hiçbiri ona aynı yoldan karşılık veremez. Rakip şah ve vezir aynı **renk** karedeyse gözün açılsın.',t=dict(ok='',hl='g8 c8'))),
 ch('At çatalı','Beyaz oynar. Şahı ve kaleyi aynı anda vuran kareyi bul.','r3k3/ppp2ppp/8/1N6/8/8/5PPP/6K1 w - - 0 1','line',['b5c7','e8d7','c7a8'],'At c7’den hem şaha hem kaleye baktı. Şah kaçmak zorundaydı.',hint='Şahın bir hamle yanına, bir at sıçrayışıyla.'),
 eski('catal2'),eski('catal3',b='Siyahın korumasız bir kalesi var. Şah çekerek onu kazan.'),
 A('Çivi ve şiş',
  T('**Açmaz**: arkasında daha değerli bir taş olduğu için kıpırdayamayan taş. Bu at oynarsa **şah** açıkta kalır; kural izin vermez.',t=tt('4k3/8/2n5/1B6/8/8/8/4K3',ok='b5e8',kot='c6')),
  T('**Şiş** tersidir: öndeki **değerli** taş kaçmak zorunda kalır, arkadaki düşer.',t=dict(n='8/8/R1k3q1/8/8/8/7K/8 w - - 0 1',ok='a6g6',kot='c6')),
  T('**Açılan saldırı**: öndeki taşın çekilince arkadaki vurmaya başlar. Bir hamlede iki iş; öndeki nereye giderse gitsin bedavadır.',t=dict(n='4k3/1q6/8/8/4B3/8/8/4R1K1 w - - 0 1',ok='e1e8 e4b7',kot=''))),
 eski('acmaz1',b='Siyah vezir ile şah aynı sütunda. Veziri şahına **çivile**; kurtulmak için ancak kaleni alabilir.'),
 eski('acmaz3'),eski('acmaz4',ex='Şah çekildiği için siyahın fili almaya bile vakti olmadı.'),
 eski('taktik-sinav1',h='Bu kez siyahsın',b='İki beyaz taş yan yana, önlerinde bir piyonun var.'),tag='Yap')

acil=D('acilis','İlk on hamle',10,
 A('Ezber değil, üç iş',
  T('**Bir: ortayı tut.** Ortadaki taş her yere yetişir. İlk hamle çoğunlukla e4 ya da d4.',t=tt('rnbqkbnr/pppp1ppp/8/4p3/4P3/8/PPPP1PPP/RNBQKBNR',hl='d4 e4 d5 e5')),
  T('**İki: taş çıkar.** Önce atlar, sonra filler. Aynı taşı iki kez oynatma, veziri erken çıkarma: **kovalanır**, sen vakit kaybedersin.',t=dict(n='r1bqk1nr/pppp1ppp/2n5/2b1p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 0 1',hl='',ok='g1f3 f1c4')),
  T('**Üç: rok at.** On hamle içinde şahın köşede, kalelerin birbirini görüyor olsun. Sonra saldırmayı düşün.',t=dict(n='r1bq1rk1/ppp2ppp/2np1n2/2b1p3/2B1P3/2NP1N2/PPP2PPP/R1BQ1RK1 w - - 0 1',ok=''))),
 eski('acilis2',b='Sen siyahsın. Beyaz vezir ile fil **f7**’ye bakıyor: bir hamle sonra mat var. Durdur.'),
 dict(t='anlat',h='Adını duyacağın açılışlar',bicim='kartlar',b='Ezberlemen gerekmez; ama biri “Sicilya oynadım” dediğinde neyi kastettiğini bil.',beats=[
  dict(t='İtalyan',i='fil f7’ye bakar',b='Atlar çıkar, beyaz fil **c4**’e gelir. Hızlı rok, açık oyun: başlangıç için en iyisi.',yeni=1,a=dict(t=tt('r1bqkbnr/pppp1ppp/2n5/4p3/2B1P3/5N2/PPPP1PPP/RNBQK2R',hl='c4',ok='f1c4'))),
  dict(t='İspanyol',i='fil ata bakar',b='Aynı başlar ama fil bir kare daha gider, **b5**’ten atı sıkıştırır. Beş yüz yıldır oynanıyor.',yeni=1,a=dict(t=tt('r1bqkbnr/pppp1ppp/2n5/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R',hl='b5',ok='f1b5'))),
  dict(t='Sicilya',i='siyahın kavgası',b='Beyazın e4’üne siyah **c5** ile cevap verir. Tahta simetrik olmaz; iki taraf da saldırır.',yeni=1,a=dict(t=tt('rnbqkbnr/pp1ppppp/8/2p5/4P3/8/PPPP1PPP/RNBQKBNR',hl='c5',ok='c7c5'))),
  dict(t='Vezir gambiti',i='piyon teklifi',b='Beyaz d4 oynar, sonra **c4** piyonunu uzatır. Siyah alırsa ortayı beyaza bırakır. **Gambit**, karşılık için taş teklif etmektir.',yeni=1,a=dict(t=tt('rnbqkbnr/ppp1pppp/8/3p4/2PP4/8/PP2PPPP/RNBQKBNR',hl='c4',ok='c2c4')))]),
 A('Vezirin hikâyesi',
  T('Oyun Hindistan’da doğdu, İran’dan geçti. “Şah mat” Farsçadan: şah **çaresiz**. O zaman vezir yalnız bir çapraz kare giden **zayıf** bir danışmandı.',t=tt('8/8/8/8/3Q4/8/8/8',ok='d4e5 d4c5 d4e3 d4c3')),
  T('1475 dolaylarında İspanya ve İtalya’da kural değişti: vezir bir anda bugünkü gücüne kavuştu. Avrupalılar yeni oyuna “**çılgın vezir**” dedi. Aylar süren oyunlar saatlere indi.',t=dict(ok='d4d8 d4d1 d4a4 d4h4 d4h8 d4a1 d4a7 d4g1'))),
 ch('Operada bir gece','Paris, 1858. **Paul Morphy** locada opera izlerken bir dükle bir konta karşı oynuyor. Beyaz oynar, **iki hamlede mat**. İlk hamle çılgınca görünür.','4kb1r/p2n1ppp/4q3/4p1B1/4P3/1Q6/PPP2PPP/2KR4 w k - 1 16','mate',['b3b8','d7b8','d1d8'],'Vezirini verdi, kalan **iki** taşıyla mat etti. Satrancın en ünlü oyunlarından biri; bütün taşları oyundaydı, rakibinkiler evde uyuyordu.',n=2,hint='Şahı koruyan at bir yere **çekilmek** zorunda kalsın.'),
 dict(t='chgame',h='Baştan sona',b='Rakip biraz daha güçlü. Orta, taşlar, rok; sonra bedava taş ara. Koç yanında.',sev=2,seed=21,ex='Bir oyunu kaybettiğinde yalnız **bir** hamleyi hatırla: her şeyin değiştiği anı. En hızlı gelişme yolu budur.'),tag='Yap')

from satranc_ek import dersler
N=dersler(globals())
yaz(ID,[('Bölüm 1: Taşlar','Yürüyüş, piyonlar, rok, hamle yazısı',[tas,piy,N['yazi']]),('Bölüm 2: Görmek','Bedava taş, rakibin tehdidi, ilk oyunlar',[bed,N['evin']]),('Bölüm 3: Bitirmek','Mat, sekiz desen, merdiven, oyun sonu',[sah,N['desen'],bitir,N['sonu']]),('Bölüm 4: Taktik','Çatal, açmaz, aşırı yük, feda',[tak,N['tak2'],N['feda']]),('Bölüm 5: Plan','Açılışlar, tuzaklar, piyon yapısı, plan yapmak',[acil,N['tuzak'],N['yapi'],N['plan']]),('Bölüm 6: Masada','Saat ve kurallar, ünlü oyuncular, büyük maç',[N['masa'],N['insan'],N['usta']])],title='Satranç: taşlardan büyük maça',
 sub='Taşların yürüyüşünden gerçek oyuna: korumasız taşı gör, çatal at, şahı köşeye sür. Sonra desenler, feda, açılışlar, piyon yapısı ve oyun sonu. Bilgisayara karşı oyna; taş bağışlayacağın an koç seni durdursun.',
 review=[dict(k='Taşların değeri',v='Piyon 1, at ve fil 3, kale 5, vezir 9.'),dict(k='Bedava taş',v='Vuruluyor ve korunmuyor. Her hamleden önce hem onunkine hem kendine bak.'),dict(k='Şaha üç cevap',v='Kaç, araya koy, al. Üçü de yoksa mat.'),dict(k='Pat',v='Şah vurulmuyor ama hamlesi yok: berabere.'),dict(k='Merdiven',v='Bir kale sırayı kapatır, öteki şah çeker. Yaklaşırsa kaleyi uzağa at.'),dict(k='Vezirle kutu',v='Vezir şaha at hamlesi uzağında; sonra şahını getir.'),dict(k='Kare kuralı',v='Şah, piyonun karesine girebiliyorsa yetişir.'),dict(k='Çatal, açmaz, şiş',v='İki taşa birden vur; arkasındakine çivile; öndeki kaçınca arkadakini al.'),dict(k='Açılış',v='Ortayı tut, taş çıkar, rok at. Veziri erken çıkarma.'),dict(k='Geçerken alma',v='İki kare atlayan piyonu, bir atlamış gibi, hemen o hamlede.'),dict(k='Üç soru',v='O taş nereye vuruyor? Arkasında ne açıldı? Bir hamle daha yapsa ne alır?'),dict(k='Aşırı yük',v='İki işe bakan savunucu; birini zorla, öteki düşer.'),dict(k='Opozisyon',v='Şahlar yüz yüze: sırası gelen yol verir.'),dict(k='Kale ve geçer piyon',v='Kaleni piyonun arkasına koy.'),dict(k='Öndeyken takas',v='Taş değiş, piyon değiştirme.'),dict(k='Yunan armağanı',v='Fil h7’yi alır, at g5, vezir h5. Şart: f6’da at yok.')])
