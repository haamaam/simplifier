from kur import *
"""Turkish draughts. The sacrifice puzzles come from games the engine played against itself (only one winning first move,
forced reply, still winning two plies later); the solutions are checked by scripts/validate.mjs."""
ID='dama-turk'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t']=='dama'},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
TR='#b85a00';KR='#b5483a';YS='#2f7d43';GR='#6b645c'
def eski(k,**q): return dict(E[k],**q)
BOS='.'*64;BAS='........bbbbbbbbbbbbbbbb................wwwwwwwwwwwwwwww........'
def P(**k):
  """P(w='e4 d3', b='e6', W='a1') → 64-char position"""
  b=['.']*64
  for p,s in k.items():
    for q in s.split(): b[(8-int(q[1]))*8+ord(q[0])-97]=p
  return ''.join(b)
def tt(n,**k): return ob('dmtahta',240,145,n=n,**k)
def Y(x,y,t,z=18,c=TR,**k): return yazi(x,y,t,z,c,**k)
def feda(h,b,pos,sol,n,ex,**k): return dict(t='dama',q=h,b=b,pos=pos,goal=f'net:{n}',sol=sol,ex=ex,**k)

kural=D('kural','Taşlar nasıl gider?',9,
 A('Kahvenin öbür tahtası',
  T('Tavla şakırdarken yandaki masada **sessiz** bir oyun döner: dama. Şans yok, zar yok. Türk daması dünyada az bulunur bir türdür: taşlar **düz** gider.',t=tt(BAS)),
  T('Herkesin **16 taşı** var; iki sıraya dizilir, en arkadaki sıra **boş** kalır. Beyaz başlar. Rakibin bütün taşlarını yiyen ya da onu **hamlesiz** bırakan kazanır.',t=dict(hl='a1 b1 c1 d1 e1 f1 g1 h1 a8 b8 c8 d8 e8 f8 g8 h8')),
  T('Sen **beyazsın**, yukarı oynarsın. Taş bir kare **ileri**, **sola** ya da **sağa** gider. Çapraz yok, **geri yok**.',t=dict(hl='',n=P(w='e4'),ok='e4e5 e4d4 e4f4')),
  T('Yanında ya da önünde rakip taş, onun da **arkası boşsa** üstünden atlar, yersin. Yenen taş hemen kalkar.',t=dict(n=P(w='e4',b='e5'),ok='e4e6',kot='e5')),
  T('**Yana** da yenir; çapraz oyunlardan gelenin en çok unuttuğu budur. Ama **geriye** yenmez.',t=dict(n=P(w='e4',b='f4 e3'),ok='e4g4',kot='f4'))),
 eski('zorunlu1',q='Üç taş birden',b='Yedikten sonra yine yiyebiliyorsan aynı hamlede **devam** edersin. e3’teki taşla üç taş ye; konduğun karelere sırayla dokun.'),
 A('Seçme hakkın yok',
  T('Damayı dama yapan kural: yiyebiliyorsan **yemek zorundasın**. İki yol varsa **en çok** taş yiyeni seçmek zorundasın.',t=tt(P(w='c3 g3',b='c4 g4 g6'),ok='g3g5 g5g7',kot='g4 g6')),
  T('Bu kural senin **silahın**: rakibe bir taş uzatır, onu **istediğin kareye** çekersin. Bütün kurs bunun üstüne kurulu.',t=dict(ok='',kot='')),),
 dict(t='dama',mode='ask',q='Hangi hamle zorunlu?',b='Sıra beyazda. Kurala göre ne oynamak zorundasın?',pos=P(w='c3 g3 e2',b='c4 g4 g6 a7 e8'),o=['g3 ile iki taş yemek','c3 ile bir taş yemek','İkisinden dilediğimi','e2’yi ileri sürmek'],a=0,sh=1,ex='c3 bir taş, g3 **iki** taş yiyor. Çoğunluk kuralı seçim bırakmaz.'),tag='Yap')

dama=D('dama','Dama olmak',9,
 A('Son sıra',
  T('Taşın en üst sıraya varırsa **dama** olur. Artık düz çizgide **istediği kadar** gider, dört yöne de.',t=tt(P(w='c7'),ok='c7c8')),
  T('Damanın yemesi de uzaktandır: yolunda **tek** bir taş, arkasında boş kare varsa atlar ve boş karelerden **istediğine** iner.',t=dict(n=P(W='a1',b='a4'),ok='a1a7',kot='a4',hl='a5 a6 a7 a8')),
  T('Nereye indiğin çok önemli: oradan **yeni** bir taş görebilirsin. Tek yasak: aynı çizgide **geri** dönmek.',t=dict(n=P(W='a7',b='d7'),ok='a7e7',kot='d7',hl=''))),
 eski('dama1',b='a1’deki daman ile **en çok** taşı ye. İneceğin kareyi seçerken bir sonraki taşa bak.'),
 A('Arkanı boş bırakma',
  T('Rakip de dama olmak istiyor. Taşın geri dönemez; o yüzden onu ancak **geride bıraktığın** taşlar durdurur. Hepsini öne sürersen en arkadaki sıra ona açık kalır.',t=tt(P(w='a3 b3 c3 d3 e3 f3 g3 h3',b='d5'),hl='a1 b1 c1 d1 e1 f1 g1 h1')),
  T('Ustalar oyunun sonuna kadar geride **iki üç** bekçi bırakır. Damanın değeri kabaca **üç taş**; bedavaya verme.',t=dict(n=P(w='a3 c3 d3 e3 g3 h3 b2 f2',b='d5'),hl='b2 f2'))),
 eski('dama2',b='İki taşın son sıraya bir adım uzakta. Biri tuzak kurar, öteki boşa gider. **Hangisi**?'),
 dict(t='dmgame',h='Damayla av',b='Bir daman var, rakibin tek taşı. Kaçamadan yakala. **Uzaktan** yaklaş: yanına gidersen seni yiyebilir.',pos=P(W='a1',b='e5'),sev=3,hedef=8,ip='Taşın önüne değil, geçeceği karenin **çizgisine** gir. Yanına değil bir kare öteye dur.',ex='Dama tek başına bir taşı yakalar. İki dama ise tek damayı zor yakalar: oyunların çoğu orada berabere biter.'),tag='Yap')

feda1=D('feda','Feda: ver ve al',11,
 A('Bir taşa iki taş',
  T('Bak: beyaz **d4**’ü bir ileri sürüyor. Bedava gibi duruyor…',t=tt('.........bb.bbbbbbbbb.bb.........www.b.w.......w..w.www.........',hl='d4',ok='d4d5')),
  T('…siyah **yemek zorunda**. d6’dan atlar, d4’e iner.',t=dict(n='.........bb.bbbbbbbbb.bb...w.....ww..b.w.......w..w.www.........',hl='',ok='d6d4',kot='d5')),
  T('Ve tam istediğin yere geldi: c4’teki taş **yana** atlar, iki taş birden alır. Bir verdin, iki aldın.',t=dict(n='.........bb.bbbbbbb.b.bb.........wwb.b.w.......w..w.www.........',ok='c4e4 e4g4',kot='d4 f4')),
  T('Fedayı bulmanın yolu **tersten** düşünmek: “Rakip taş şurada olsa çok yerdim. Onu oraya nasıl **çekerim**?”',t=dict(ok='',kot=''),y=Y(425,60,'nereye\nçekeyim?',17))),
 feda('Sıra sende','Bir taş ver; rakip yesin, sen iki al. İlk hamleyi yaptıktan sonra rakip kendiliğinden oynar.','.........bb.b.bbbbb..bbb.........ww.b.ww.......w....www.........',[[38,30],[39,37,35]],1,'g4 ileri, siyah g6’dan yedi, h4 yana atlayıp iki taş aldı.',hint='Kenardaki h4 yana atlamak istiyor. Yanına bir siyah taş çek.'),
 feda('Bu kez yandan','Feda her zaman ileri olmaz. **Yana** da verilir.','..............b.bbb..bbbb...b...ww.b..w.ww....w..w..ww.w........',[[33,34],[41,25,9]],1,'b4 yana kaydı; d4 onu yiyince b sütunu açıldı ve b3 yukarı iki taş aldı.',hint='b sütunundaki siyahların arkası boş. Yolunu kapatan kim?'),
 feda('Üç taş için iki','Rakip iki taş yiyecek; korkma, sonra **üç** alacaksın.','.........bb.bbbbbbbbbbbb.b.b.....ww.ww..ww.w..www.wwwwww........',[[34,26],[40,24,26,28]],1,'c4’ü verdin, siyah a4’e kadar geldi. a3 onu yedi, sonra iki kez yana.',hint='Siyah taşı **a4**’e çekersen a3 zincire başlar.'),
 S('Rakibin bir taşı sana “bedava” uzattı: yanındaki kareye sürdü. Kurala göre ne yaparsın, aklında ne olmalı?',['Yemek zorundayım; tuzağı bir hamle önce görmeliydim','Yemem: tuzak olduğu belli','İstersem yerim, istersem başka oynarım','Yer, sonra taşımı geri çekerim'],'Yemek seçim değildir. Dolayısıyla tuzaktan ancak **önceki** hamlende kaçınabilirsin: “Bundan sonra bana taş verip beni nereye çekebilir?”'),tag='Yap')

feda2=D('kombin','Büyük avlar',11,
 feda('Üç taşlık zincir','Kazanç bu kez **iki taş**. Rakibi nereye çekeceğini düşün, sonra zinciri say.','W..........b..bb..bbbb.b....b.b....www..w..ww........w.w........',[[37,29],[36,38,22,6]],2,'f4’ü verdin; f6 f4’e indi. e4 yana, sonra iki kez yukarı.',hint='g sütunu yukarı doğru delik deşik.'),
 feda('Damanla bitir','Bir **daman** var. Onun çizgisine rakip taş sok.','................bb.b..b..bbb...ww...w...w.w.........wW.w........',[[36,28],[53,21,18,34]],2,'e4’ü verdin, d5 yana atlayıp f5’e geldi; daman f sütunundan içeri girdi.',hint='Daman f2’de. f sütununda bir av olsa…'),
 feda('Dörtlü','Bir taşa **dört** taş. Rakibin taşını b sütununa kadar taşıt.','..........b.b..b.bbbb...b......b..ww.....ww..w.w.w.wwwww........',[[35,27],[41,25,9,11,13]],2,'d4’ü ve c4’ü yedirdin, b4’teki siyah b3’ün önüne geldi: iki yukarı, iki yana.',hint='Siyah iki taş yiyip **b4**’e inecek.'),
 feda('Usta işi','Kursun en uzun zinciri. Acele etme.','.............b.b......bb..w.bb..b...b.ww..w.w.......ww.w........',[[26,27],[44,28,30,14,12]],3,'c5 yana verildi, e5 c5’e geçti; e3 dört taşın arasından dolanarak geçti.',hint='e3’teki taşın önünü kim kapatıyor? Onu **yana** çek.'),
 A('Bir kuralın sonucu',
  T('Türk damasında yenen taş **hemen** kalkar. O yüzden bir dama aynı kareden **iki kez** geçebilir; zincirler uzar gider.',t=tt(P(W='a1',b='a4 c7 e5 c2'),ok='a1a7')),
  T('Avrupa damasında ise yenen taşlar hamle bitene kadar **durur** ve engel olur. Oradaki o ünlü numaranın adı, tuhaf biçimde, “**Türk vuruşu**”.',y=Y(425,60,'iki kural,\niki oyun',17))),tag='Yap')

oyun=D('oyun','Masaya otur',12,
 A('Dağılma',
  T('Yan yana duran iki taş birbirinin **arkasını** kapatır: üstünden atlanamaz. Tek başına öne çıkan taş ise yemdir.',t=tt(P(w='d4 e4 b5',b='d6 e6 b7'),hl='d4 e4',kot='b5')),
  T('Ortayı tut: ortadaki taşın üç yolu vardır, **kenardakinin** iki. Ama kenardaki taş da yandan **yenemez**: sığınaktır.',t=dict(n=P(w='d4 e4 a4 h4'),hl='a4 h4',kot='',ok='d4d5 d4c4 e4e5 e4f4')),
  T('Taşlar azalınca **hamlesizlik** belirir: oynayacak hamlesi kalmayan **kaybeder**. Bazen beklemek, yemekten güçlüdür.',t=dict(n=P(w='a5 b4',b='a6 a7'),hl='',ok='',kot='a6'))),
 dict(t='dmgame',h='Çırakla ilk oyun',b='Rakip acemi. Her hamleden önce tek soru: **bana taş verip beni nereye çeker?** Tuzağa girersen koç durdurur.',sev=1,seed=5),
 dict(t='dama',mode='ask',q='Hangi taş yem?',b='Sıra siyahta olsaydı, beyazın hangi taşını **karşılıksız** yerdi?',pos=P(w='d4 e4 b5 g3 h3',b='b7 b6 d7 e7 g6 h6'),o=['b5: önünde siyah var, arkası boş','d4: ortada duruyor','h3: kenarda kalmış','g3: önü açık'],a=0,sh=1,ex='b6 aşağı atlar: b5’in arkası (b4) boş. d4 ile e4 omuz omuza, h3 ise kenarda.') ,
 dict(t='dmgame',h='Ustayla son oyun',b='Bu rakip fedaları **görür**. Geride iki üç bekçi bırak, taşlarını yan yana yürüt.',sev=3,seed=8,ex='Yenildiysen başa sar: hangi hamlenden sonra yemek **zorunda** kaldın? Damada kaybeden hamle, hep ondan bir önceki hamledir.'),tag='Yap')

yaz(ID,[('Bölüm 1: Kurallar','Yürümek, yemek, dama olmak',[kural,dama]),('Bölüm 2: Feda','Ver ve al',[feda1,feda2]),('Bölüm 3: Oyun','Çıraktan ustaya',[oyun])],
 sub='Zar yok, şans yok. Yemek zorunluluğunu silaha çevir: bir taş ver, rakibi istediğin kareye çek, üç taş al. Gerçek oyunlardan çıkmış fedalar ve koçlu maçlar.',
 review=[dict(k='Taşın yürüyüşü',v='İleri ve yana bir kare. Geri ve çapraz yok; yana da yer.'),dict(k='Zorunlu yeme',v='Yiyebiliyorsan yersin; iki yol varsa en çok yiyeni.'),dict(k='Dama',v='Düz çizgide istediği kadar gider, uzaktan yer. Değeri kabaca üç taş.'),dict(k='Feda',v='Bir taş ver, rakibi istediğin kareye çek, çok al. Tersten düşün.'),dict(k='Tuzaktan kaçmak',v='Bir hamle önce: “Bana taş verip beni nereye çeker?”'),dict(k='Arka sıra',v='Sonuna kadar iki üç bekçi bırak.'),dict(k='Yan yana taşlar',v='Birbirinin arkasını kapatır; tek çıkan yemdir.'),dict(k='Hamlesizlik',v='Oynayacak hamlesi kalmayan kaybeder.')])
