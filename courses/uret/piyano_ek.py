"""Piyano ve kulak: derinleştirme dersleri (piyano.py kullanır)."""
from ortak import *
F=FF('pyn-')
def KL(y=90,x=240,**k): return ob('klavye',x,y,**k)
def P(s,bpm=100,ad=None,**k):
  r=dict(s=s,bpm=bpm,**k)
  if ad:r['ad']=ad
  return r
def akis(h,b,nota,**k): return dict(t='pyakis',h=h,b=b,nota=nota,**k)
def sec(h,*t): return dict(t='mzsec',h=h,tur=list(t))
def dn(q,ses,o,ex): return dict(q=q,o=o,ex=ex,**(dict(iki=ses) if isinstance(ses,list) else dict(ses=ses)))
Cc='C3+E3+G3';Gg='B2+D3+G3';Ff='C3+F3+A3';Am='C3+E3+A3'
TWI='C5:1 C5:1 G5:1 G5:1 A5:1 A5:1 G5:2 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1 C5:2'

# ───────── dokunuş ve pedal
dokunus=D('dokunus','Dokunuş ve pedal',10,
 A('Aynı nota, yirmi ses',
  T('Piyanonun adı “hafif ve güçlü” demekti. Ses gürlüğü tuşa **ne kadar bastırdığından** değil, tuşun **ne hızla** indiğinden gelir. Çekiç tele fırlatılır; sonra bıraksan da bastırsan da ses aynıdır.',k=ob('cekic',240,130,canli=1,ad=1)),
  T('Kâğıtta harflerle yazılır: **p** hafif (piano), **f** gür (forte), **mf** orta. Açılan çatal gittikçe gürleş, kapanan çatal gittikçe hafifle demektir.',yeni=1,**{f'k{i}':kt(75+i*110,90,t,90,70,c,z1=34) for i,(t,c) in enumerate([('pp','#dfe6f2'),('p','#dfe6f2'),('mf','#fff1cc'),('f','#f2ddd8')])},a=ob('cizgi',100,200,x2=230,y2=180,w=4,c=G1),b=ob('cizgi',100,200,x2=230,y2=220,w=4,c=G1),c=ob('cizgi',260,180,x2=390,y2=200,w=4,c=G1),d=ob('cizgi',260,220,x2=390,y2=200,w=4,c=G1)),
  T('Aynı ezgiyi iki kez dinle. Notalar da hız da aynı. Birinde bir **makine**, ötekinde nefes alan biri çalıyor gibi. Fark yalnız gürlükte.',yeni=1,a=ob('kutu',130,140,w=170,h=12,t='',c='#8a9aba'),b=ob('cizgi',270,180,x2=350,y2=90,w=8,c='#c8553d'),c=ob('cizgi',350,90,x2=430,y2=180,w=8,c='#c8553d'),d=yazi(130,190,'düz',18),e=yazi(350,220,'dalga',18))),
 dict(t='pydokun',h='Tuşun üstü fısıltı, altı gök gürültüsü',tur=[
  dict(tip='dag',n='C4 D4 E4 F4 G4 F4 E4 D4',b='Her dokunuş sıradaki notayı çalar. Hafif başla, **beşinci** notaya kadar gürleş, sonra yavaş yavaş in: bir tepe.',ex='Çoğu cümle böyledir: **tepeye** çıkar, iner. Bir şarkı söylerken de sesin kendiliğinden bunu yapar.'),
  dict(tip='yanki',n='G4 E4 F4 D4 G4 E4 F4 D4',b='Dört nota söyle, sonra aynı dört notayı **uzaktan** yankı gibi ver.',ex='Beethoven bunu severdi: birden **hafif**. Salon öne eğilir.'),
  dict(tip='vals',n='C4 E4 G4 B3 D4 G4 C4 E4 G4',b='Vals: **BİR** iki üç, **BİR** iki üç. Her üçlünün ilk notası öne çıksın.',ex='Dans ettiren hız değil, **bir**’in ağırlığı.')]),
 A('Sağ ayak',
  T('Tuşu bırakınca bir keçe tele iner, ses kesilir. **Sağ pedal** bütün keçeleri kaldırır: elini çeksen de ses **sürer**, öteki teller de hafifçe katılır.',a=ob('kutu',240,120,w=300,h=10,t='',c='#8a8f96'),b=ob('kutu',240,90,w=80,h=26,t='keçe',c='#b5685e',tc='#fff',z1=17),c=ok(330,90,330,50,c=OR,w=5),d=ob('kutu',240,220,w=110,h=20,t='pedal',c='#c9a24a',z1=16)),
  T('Ama sürüp giden ses, bir sonraki akora da **bulaşır**. Çözüm: yeni akora bastığın an ayağını **kaldır**, hemen yeniden **bas**. El iner, ayak kalkar. Tahterevalli.',yeni=1,a=kt(130,110,'el iner',160,70,'#dfe6f2',z1=24),b=kt(350,110,'ayak kalkar',160,70,'#f2ddd8',z1=24),c=ok(222,110,258,110,iki=1),d=yazi(240,200,'…ve hemen geri basar',20),ses=[P('C4+E4+G4:2 F4+A4+C5:2 G4+B4+D5:2 C4+E4+G4:3',80,'temiz'),P('C4+E4+G4:2 C4+E4+G4+F4+A4+C5:2 C4+E4+G4+F4+A4+C5+B4+D5:2 C4+E4+G4+F4+B4+D5:3',80,'bulaşmış')])),
 dict(t='pypedal',h='Ayağını duy',b='Akorları ben çalıyorum, pedal **sende**. Basılı tut; her yeni akor kırmızı çizgiye geldiğinde **kaldır ve hemen bas**.',ak=['C3+G3+E4','A2+E3+C4','F2+C3+A3','G2+D3+B3','C3+G3+E4','A2+E3+C4','F2+C3+A3','C3+G3+E4'],ad=['Do','Lam','Fa','Sol','Do','Lam','Fa','Do'],ex='Piyanistler pedalı ayağıyla değil **kulağıyla** değiştirir. Bulanıklık duyduğun an ayağın zaten kalkmış olacak.'),
 tani('Kulağın karar versin',
  q3('Hızlı, zıplayan bir marş çalıyorsun. Pedal?',dict(a=yazi(240,140,'♪  ♪  ♪  ♪',46)),['Hiç basmam ya da çok az','Baştan sona basılı tutarım','Yalnız sol pedalı basarım'],'Kısa ve ayrık notalara **staccato** denir; pedal onları birbirine yapıştırır.',['','Marş çorbaya döner.','Sol pedal yalnız sesi kısar.']),
  q3('Ezgin zeminin altında **kayboluyor**. Aynı parmaklarla ne yaparsın?',dict(k=KL(80,lo='C3',hi='C5',w=440,h=120,yak='G4',yak2='C3 E3 G3')),['Sol eli hafifletirim','Sağ elle daha hızlı çalarım','Ezgiyi atlarım'],'Gürlüğü artırmak yerine **ötekini** kıs. İyi sol el, duyulmadan duyulan eldir.',['','Tempo dağılır.','Şarkı gider.'])),tag='Yap')

# ───────── ezgiye zemin
zemin=D('zemin','Şarkıya akor bul',9,
 A('Ezgi sana ne istediğini söyler',
  T('Bir ezgin var, akorları yok. Her ölçüye bak: **uzun** kalan ve **vuruşun başındaki** notalar hangi akorun içinde? O akoru koy.',a=ob('porte',240,110,n='E4:1 E4:1 E4:2',w=300,ad=1),b=yazi(240,230,'Mi, Mi, Mi → Do akoru (Do Mi Sol)',20,Yy),ses=P('E4:1 E4:1 E4:2',110,bas=f'{Cc}:4')),
  T('Akorun dışındaki kısa notalar **geçiş** notasıdır; takma kafana. Bir de son: şarkı neredeyse her zaman **ev** akorunda biter, ondan önce çoğu kez **Sol** gelir.',yeni=1,a=kt(100,130,'…',90,70),b=kt(240,130,'Sol',130,70,'#fff1cc',z1=26),c=kt(380,130,'Do: ev',130,70,'#dcefdf',z1=24),d=ok(150,130,172,130),e=ok(308,130,312,130))),
 dict(t='pyzemin',h='Kış şarkısı',b='1857’den bir kızak şarkısı. Sekiz ölçü, üç akor. Önce ezgiyi dinle, sonra her ölçünün **altına** bir akor koy.',bpm=138,ak=dict(Do=Cc,Fa=Ff,Sol=Gg),ol=[
  dict(n='E4:1 E4:1 E4:2',uy=['Do']),dict(n='E4:1 E4:1 E4:2',uy=['Do']),dict(n='E4:1 G4:1 C4:1.5 D4:0.5',uy=['Do']),dict(n='E4:4',uy=['Do']),
  dict(n='F4:1 F4:1 F4:1.5 F4:0.5',uy=['Fa']),dict(n='F4:1 E4:1 E4:1 E4:1',uy=['Do']),dict(n='E4:1 D4:1 D4:1 E4:1',uy=['Sol']),dict(n='D4:2 G4:2',uy=['Sol'])],
  ex='“Jingle Bells”. Şarkı Sol’de **askıda** kaldı: ikinci yarısı eve dönecek. Radyoda duyduğun şarkıların akorunu çıkarmak tam olarak bu iş.'),
 sec('Zemin kıpırdayınca',
  dn('Aynı ezgi, **iki ayrı** zemin. İkisi de “doğru”. Hangisi daha hüzünlü?',[P('E5:2 D5:1 C5:1 B4:4',90,'birinci',bas=f'{Cc}:4 {Gg}:4'),P('E5:2 D5:1 C5:1 B4:4',90,'ikinci',bas=f'{Am}:4 B2+E3+G3:4')],['İkinci','Birinci'],'Ezgi hiç değişmedi. Altına **La minör, Mi minör** girdi; aynı cümle iç çekti.'),
  dn('Bu ezginin son ölçüsü. Hangi zemin **bitirdi**?',[P('D4:1 E4:1 D4:1 B3:1 C4:4',110,'birinci',bas=f'{Gg}:4 {Am}:4'),P('D4:1 E4:1 D4:1 B3:1 C4:4',110,'ikinci',bas=f'{Gg}:4 {Cc}:4')],['İkinci','Birinci'],'Birincisi kapıyı aralık bıraktı: La minörde kalan cümle **bitmemiş** gibi. Buna yanıltıcı kadans denir.')),
 dict(t='pyzemin',h='Karanlık oda',b='Bu ezginin evi **La**: minör bir oda. Dört akordan seç.',bpm=96,ak={'Lam':Am,'Rem':'D3+F3+A3','Mim':'B2+E3+G3','Sol':Gg},ol=[
  dict(n='A4:1 C5:1 E5:2',uy=['Lam']),dict(n='D5:1 F5:1 D5:2',uy=['Rem']),dict(n='E5:1 D5:1 B4:2',uy=['Mim','Sol']),dict(n='C5:1 B4:1 A4:2',uy=['Lam'])],
  ex='Üçüncü ölçüde **iki** doğru vardı: Mi minör ve Sol. İki müzisyen aynı şarkıyı farklı çalar, ikisi de haklı olabilir.'),
 tani('Yolda',
  q3('Bir şarkının sözleri ve akorları internette. Çaldın, bir yer **ekşi**. İlk ne denersin?',dict(a=kt(240,140,'Do   Sol   Fa ?   Do',340,80,'#fff1cc',z1=26)),['Uzun notasına bakarım','Bütün şarkıyı kaydırırım','Aynısını daha yavaş çalarım'],'İnternetteki akorlar yanılır. Uzun nota akorun içinde değilse **kulağın haklıdır**.',['','Bir yer yanlış, hepsi değil.','Ekşi, yavaş da ekşidir.']),
  q3('Arkadaşın ince sesli; şarkı Do’dan ona **pes** geliyor. Ne yaparsın?',dict(a=kt(130,140,'Do Fa Sol',180,80,'#dfe6f2',z1=24),b=ok(225,140,262,140),c=kt(360,140,'Fa La# Do',180,80,'#dcefdf',z1=24)),['Bütün akorları aynı kadar kaydırırım','Yalnız ezgiyi inceltip akorları bırakırım','Başka bir şarkı seçerim'],'Do Fa Sol → Fa Si bemol Do: aralar **aynı**, oda başka. Üç şarkıda bir böyle gerekir; en çok kullanacağın beceri.',['','Zemin ile ezgi kopar.','Şarkının suçu yok.'])),tag='Yap')

# ───────── sol el dokuma
ALB=lambda a,b,c,n:' '.join([f'{a}:0.5 {c}:0.5 {b}:0.5 {c}:0.5']*n)
dokuma=D('dokuma','Sol elin kumaşları',9,
 B('kartlar','Aynı akor, dört kumaş',
  ZZ('Blok','Üç nota **birden**. Sağlam, düz, ilahi gibi. Başlangıç için en kolay; çok uzarsa ağırlaşır.',i='üst üste',k=KL(80,lo='C3',hi='C4',w=400,h=120,yak='C3 E3 G3',ad=1),ses=P(f'{Cc}:2 {Cc}:2 {Ff}:2 {Cc}:2',96)),
  ZZ('Alberti','Pes, tiz, orta, tiz: akor **çözülür**, su gibi akar. Mozart’ın sonatlarının yarısının altında bu var. Domenico Alberti’nin adını taşır.',i='1 – 5 – 3 – 5',k=KL(80,lo='C3',hi='C4',w=400,h=120,parmak='C3=5 E3=3 G3=1',ad=1),ses=P(ALB('C3','E3','G3',4),84)),
  ZZ('Vals','Bir: tek **pes** nota. İki, üç: hafif akor. **Bum** çak çak. Elin her ölçüde aşağı inip kalkar.',i='bum çak çak',k=KL(80,lo='C3',hi='C4',w=400,h=120,yak='C3',yak2='E3 G3 C4',ad=1),ses=P('C3:1 E3+G3+C4:1 E3+G3+C4:1 G2:1 F3+G3+B3:1 F3+G3+B3:1 C3:1 E3+G3+C4:1 E3+G3+C4:1',130)),
  ZZ('Arpej','Akor **açılır** ve bütün klavyeye yayılır; pedal hepsini birbirine bağlar. Film müziğinin yağmuru.',i='kırık akor',k=KL(80,lo='C3',hi='E5',w=450,h=110,yak='C3 G3 C4 E4 G4 C5'),ses=P('C3:0.5 G3:0.5 C4:0.5 E4:0.5 G4:0.5 E4:0.5 C4:0.5 G3:0.5 A2:0.5 E3:0.5 A3:0.5 C4:0.5 E4:0.5 C4:0.5 A3:0.5 E3:0.5',92)),b='Akor aynı akor. Nasıl **dokuduğun** şarkının giysisini değiştirir.'),
 sec('Kumaşı tanı',
  dn('Sol elde ne var?',P(TWI,104,bas=f'{Cc}:4 {Ff}:2 {Cc}:2 {Ff}:2 {Cc}:2 {Gg}:2 {Cc}:2'),['Blok akor','Alberti','Vals'],'Üç nota hep **birlikte** indi.'),
  dn('Aynı şarkı.',P(TWI,104,bas=ALB('C3','E3','G3',2)+' '+ALB('C3','F3','A3',1)+' '+ALB('C3','E3','G3',1)+' '+ALB('C3','F3','A3',1)+' '+ALB('C3','E3','G3',1)+' '+ALB('B2','D3','G3',1)+' '+ALB('C3','E3','G3',1)),['Alberti','Blok akor','Arpej, uzun pedalla'],'Kıpır kıpır, eşit: pes, tiz, orta, tiz. Şarkı birden **klasik** oldu.'),
  dn('Üçe sayılıyor.',P('G4:3 E4:2 C4:1 D4:3 E4:3',150,bas='C3:1 E3+G3+C4:1 E3+G3+C4:1 C3:1 E3+G3+C4:1 E3+G3+C4:1 G2:1 F3+G3+B3:1 F3+G3+B3:1 C3:1 E3+G3+C4:1 E3+G3+C4:1'),['Vals','Alberti','Blok akor'],'**Bum** çak çak.')),
 akis('Alberti dokuması','Bu kez **sol el** sensin: yavaş ve hafif. Ezgiyi ben çalıyorum. Kalıp hep aynı: pes, tiz, orta, tiz.',ALB('C3','E3','G3',2)+' '+ALB('C3','F3','A3',1)+' '+ALB('C3','E3','G3',1)+' '+ALB('C3','F3','A3',1)+' '+ALB('C3','E3','G3',1)+' '+ALB('B2','D3','G3',1)+' '+ALB('C3','E3','G3',1),ust=TWI,bpm=58,alan=['B2','A3'],need=0.6,sik=1.6,ex='Parmakların kendi kendine dönmeye başladıysa, aklın ezgiye **bakabilir**. Sol elin işi unutulmak.'),
 dict(t='pyakis',h='Çak çak',b='Vals: **bir**’i ben çalıyorum, **iki** ve **üç** sende. “Bir” gelince elini kaldır.',pad=[['Do','E3+G3+C4'],['Fa','F3+A3+C4'],['Sol','F3+G3+B3']],nota='-:1 '+' '.join(f'-:1 {c}:1 {c}:1' for c in '1121113'),es='-:1 C3:3 C3:3 F2:3 C3:3 C3:3 C3:3 G2:3',ust='G4:1 C5:2 E5:0.5 C5:0.5 E5:2 D5:1 C5:2 A4:1 G4:2 G4:1 C5:2 E5:0.5 C5:0.5 E5:2 D5:1 G5:3',bpm=96,say=3,giris=1,sik=2.2,need=0.65,ex='1779’dan bir ilahi: **Amazing Grace**. Üçe sayınca her şey sallanır.'),
 tani('Hangi giysi?',
  q3('Bebek uyutacaksın; ezgi yavaş ve kısa. Sol elde?',dict(a=yazi(240,140,'ninni',44,MV)),['Hafif, yavaş arpej','Blok, gür akorlar','Hızlı Alberti'],'Açılan akor **beşik** gibi gider gelir. Pedal, hafif dokunuş.',['','Bebek uyanır.','Kıpır kıpır, uyutmaz.'])
  ,q3('Aynı şarkının ikinci kıtası geldi. Dinleyen sıkılmasın istiyorsun, akorlar **aynı** kalacak.',dict(a=kt(130,140,'1. kıta\nblok',160,90,'#dfe6f2',z1=22),b=kt(350,140,'2. kıta\n?',160,90,'#fff1cc',z1=24)),['Sol elin kumaşını değiştiririm','Tempoyu iki katına çıkarırım','Akorları rastgele değiştiririm'],'Aynı söz, yeni **giysi**. Pop şarkılarının ikinci kıtasında hep bir çalgı eklenir; sen tek kişisin, kumaşı değiştir.',['','Şarkı başka şarkı olur.','Ezgi zeminini kaybeder.'])),tag='Yap')

# ───────── blues ve yedili
BL=' '.join(['C5:1 D#5:0.5 E5:0.5 G5:1 A5:1']*4+['F5:1 G#5:0.5 A5:0.5 C6:1 D6:1']*2+['C5:1 D#5:0.5 E5:0.5 G5:1 A5:1']*2+['G5:1 A#5:0.5 B5:0.5 D6:1 F6:1','F5:1 G#5:0.5 A5:0.5 C6:1 D6:1','C5:1 D#5:0.5 E5:0.5 G5:1 E5:1','G5:1 F5:1 D5:1 B4:1'])
blues=D('blues','Dördüncü nota ve blues',10,
 A('Akora bir kat daha',
  T('Bir bas, bir atla… bir kez **daha** atla: dört nota. Do Mi Sol **Si**: yumuşak, akşamüstü. Do Mi Sol **Si bemol**: gergin, bir yere gitmek istiyor. Adları **yedili** akor.',k=KL(80,lo='C4',hi='C5',w=420,h=130,yak='C4 E4 G4 B4'),ses=[P('C4+E4+G4:3',80,'üçlü'),P('C4+E4+G4+B4:3',80,'Si ile'),P('C4+E4+G4+A#4:3',80,'Si bemol ile')]),
  T('Cazın en çok kurduğu cümle üç akorluktur: Re minör 7, Sol 7, Do. “Uzaktayım, yoldayım, **evdeyim**.” Yüzlerce şarkı bu üçünü zincir gibi dizer.',yeni=1,a=kt(90,130,'Re m7\nuzak',130,90,'#dfe6f2',z1=22),b=kt(240,130,'Sol 7\nyol',130,90,'#fff1cc',z1=22),c=kt(390,130,'Do\nev',130,90,'#dcefdf',z1=22),ses=P('D4+F4+A4+C5:2 D4+F4+G4+B4:2 C4+E4+G4+B4:4',84))),
 sec('Yedilinin rengi',
  dn('Bu akor nerede? Evde mi, **yolda** mı?',P('G3+B3+D4+F4:4',80),['Yolda: çözülmek istiyor','Evde: dinleniyor'],'Sol 7. İçindeki **Si ile Fa** birbirini iter; biri Do’ya, öteki Mi’ye kaçmak ister.'),
  dn('Bu?',P('C4+E4+G4+B4:4',80),['Evde, ama dalgın','Yolda: çözülmek istiyor'],'Do majör yedili. Kafe müziğinin **bütün** akşamı bu akorda geçer.'),
  dn('Üç akor. Son akor **eve** vardı mı?',P('D4+F4+A4+C5:2 D4+F4+G4+B4:2 D4+F4+G4+B4:3',84),['Hayır, yolda kaldı','Evet'],'Sol 7’de **durdu**. Omzunda bir el gibi: “eee?”')),
 dict(t='pyakis',h='Uzak, yol, ev',b='Üç yedili akor. Elin neredeyse **hiç** kıpırdamıyor: her geçişte bir iki parmak yarım adım iner.',pad=[['Rem7','D3+F3+C4'],['Sol7','D3+F3+B3'],['Do','C3+E3+B3']],nota=' '.join(['1:4 2:4 3:8']*2),ust=' '.join(['F5:1 E5:0.5 D5:0.5 A4:2 B4:1 D5:0.5 F5:0.5 A5:2 G5:3 E5:1 D5:1 C5:3']*2),bpm=96,sik=3,ex='Bu üçlüyü on iki tondan çalabilen biri, caz kitabının **yarısını** çalar.'),
 A('On iki ölçülük ev',
  F('1912: **W. C. Handy**, Mississippi’de bir istasyonda duyduğu ezgiyi kâğıda geçirdi ve bastı. Pamuk tarlasının, demiryolunun şarkısı artık bir **kalıptı**: blues.','blues'),
  T('Kalıp hep aynı on iki ölçü: dört **Do**, iki **Fa**, iki Do, bir **Sol**, bir Fa, bir Do ve başa atan bir Sol. Hepsi yedili. Rock and roll’un, cazın, bir sürü pop şarkısının iskeleti.',yeni=1,**{f'k{i}':kt(75+(i%4)*110,70+(i//4)*75,t,98,60,c,z1=22) for i,(t,c) in enumerate([('Do','#dcefdf')]*4+[('Fa','#fff1cc')]*2+[('Do','#dcefdf')]*2+[('Sol','#f2ddd8'),('Fa','#fff1cc'),('Do','#dcefdf'),('Sol','#f2ddd8')])}),
  T('Üstündeki ezgi **mavi notalardan** kurulur: Mi bemol, Sol bemol, Si bemol. Majör zemine sürten minör notalar. O sürtünme ağlamakla gülmek arası bir yerdir.',yeni=1,k=KL(80,lo='C5',hi='C6',w=420,h=130,yak='C5 F5 G5 C6',yak2='D#5 F#5 A#5'),ses=P('C5:0.5 D#5:0.5 F5:0.5 F#5:0.5 G5:1 A#5:1 G5:0.5 F5:0.5 D#5:0.5 C5:2',120))),
 dict(t='pyakis',h='On iki ölçü',b='Akor değişimlerini sen tut. Ne zaman Fa’ya, ne zaman Sol’e gidileceğini **duymaya** başla.',pad=[['Do7','C3+E3+A#3'],['Fa7','C3+D#3+A3'],['Sol7','B2+F3+G3']],nota='1:4 1:4 1:4 1:4 2:4 2:4 1:4 1:4 3:4 2:4 1:4 3:4',ust=BL,bpm=116,sik=3,ex='Bu on iki ölçüyü bilen, dünyanın herhangi bir yerinde tanımadığı insanlarla **hemen** çalabilir. “Do’dan blues” demek yeter.'),
 dict(t='pydoga',h='Mavi notalarla konuş',b='Yalnız sarı tuşlar. Üç notalık bir cümle söyle, **tekrar et**, sonra cevap ver. Mavi blues böyle konuşur.',es='C3+E3+A#3:4 F2+A2+D#3:4 C3+E3+A#3:4 G2+B2+F3:4',v=dict(kk='x...x...',sn='..x...x.',hh='x.xxx.xx'),sub=2,bpm=100,yak='C5 D#5 F5 F#5 G5 A#5 C6',lo='C5',hi='C6',tekrar=3,enaz=12,ex='Yanlış nota yoktu; yalnız **acele** vardı. Bir dahaki sefere yarısı kadar çal.'),tag='Yap')

# ───────── fa anahtarı
fa=D('fa','Sol elin kâğıdı',8,
 A('İkinci porte',
  T('Piyano notası iki katlıdır. Üst kat **sol anahtarı**, sağ el. Alt kat **fa anahtarı**, sol el. İkisinin tam arasında, ek çizgide, **orta Do** oturur: iki kat ona bir merdivenle bağlanır.',a=ob('porte',240,80,n='C4 E4 G4',w=360,gap=12),b=kt(240,215,'fa anahtarı: sol el',300,60,'#dfe6f2',z1=22),c=yazi(240,160,'orta Do',18,OR)),
  T('Fa anahtarının iki **noktası** bir çizgiyi arasına alır: orası **Fa**. Sol anahtarı “burası Sol” diyordu; bu “burası Fa” der. Gerisi yine çizgi, ara, çizgi.',yeni=1,k=KL(80,lo='F2',hi='C4',w=450,h=120,yak='F3',ad=1)),
  T('Çapaların üç tane: alttan ikinci **aradaki** Do (kalın), noktaların arasındaki **Fa**, üstteki ek çizgide **orta Do**. Bilmediğin notayı en yakın çapadan say.',yeni=1,k=KL(80,lo='F2',hi='C4',w=450,h=120,yak='C3 F3 C4',ad=1))),
 dict(t='pyfa',h='Çapadan say',b='Tuş adları açık. Önce **Fa**’yı bul, sonra say.',pool='C3 D3 E3 F3 G3 A3 B3 C4',alan=['C3','C4'],n=8,need=6,ad=1,ex='Sol anahtarında gördüğün yerler burada **iki nota** kaymış gibidir. Karıştırırsan noktalara bak.'),
 dict(t='pyfa',h='Adlar kapalı',b='Aralık genişledi, adlar kapandı. Acele yok.',pool='G2 A2 B2 C3 D3 E3 F3 G3 A3 B3 C4',alan=['F2','C4'],n=10,need=7,ex='Günde on nota, iki hafta. Sonra okumazsın, **görürsün**.'),
 tani('Kâğıda bakınca',
  q3('İki elin de notası var. İlk kez açtığın bir parçada **ilk** ne yaparsın?',dict(a=ob('porte',240,100,n='E4:1 G4:1 C5:2 B4:1 G4:1 E4:2',w=420)),['Baştan sona göz gezdiririm','Hemen iki elle çalarım','Yalnız başını ezberlerim'],'Nerede tekrar var, nerede en **zor** yer, nerede el atlıyor? Bir dakikalık bakış bir saat kazandırır.',['','İlk zor yerde takılırsın.','Ortası sürpriz olur.']),
  q3('Yaşlı bir piyanist nota okurken **çaldığı** yere bakmıyor. Nereye bakıyor?',dict(a=ob('porte',240,100,n='C4 D4 E4 F4 G4 A4 B4 C5',w=420,hl='4')),['Bir iki ölçü ileriye','Ellerine','Sayfanın sonuna'],'Göz hep **önden** gider; el gözün bir an önce gördüğünü çalar. Araba kullanmak gibi: kaputa değil yola bakarsın.',['','Eller yolu bilir.','Oraya daha var.'])),tag='Yap')

# ───────── bach
MEN='D5:1 G4:0.5 A4:0.5 B4:0.5 C5:0.5 D5:1 G4:1 G4:1 E5:1 C5:0.5 D5:0.5 E5:0.5 F#5:0.5 G5:1 G4:1 G4:1 C5:1 D5:0.5 C5:0.5 B4:0.5 A4:0.5 B4:1 C5:0.5 B4:0.5 A4:0.5 G4:0.5 F#4:1 G4:0.5 A4:0.5 B4:0.5 G4:0.5 A4:3'
MENB='G3+B3:2 A3:1 B3:3 C4:3 B3:3 A3:3 G3:3 D4:1 B3:1 G3:1 D3:2 D3:1'
bach=D('bach','Anna Magdalena’nın defteri',9,
 A('Evdeki okul',
  F('1725, Leipzig. **Bach** eşi Anna Magdalena’ya boş bir defter hediye etti. Aile yıllarca içine sevdiği parçaları yazdı: danslar, şarkılar, alıştırmalar. Bugün bütün piyano öğrencileri o defterden çalar.','defter'),
  F('En ünlüsü bir **menuet**, üçe sayılan ağırbaşlı bir dans. Yüzyıllarca Bach’ın sanıldı. 1970’lerde anlaşıldı ki Dresdenli orgcu **Christian Petzold** yazmış. Defterde adı yoktu; kimse sormamıştı.','bach'),
  T('Bu müzikte sol el **zemin değil**, ikinci bir şarkıcı. Sağ el söylerken sol el de kendi cümlesini kurar. İki kişinin sohbeti; adı **kontrpuan**.',yeni=1,a=kt(130,100,'sağ el:\nezgi',160,80,'#dfe6f2',z1=22),b=kt(350,190,'sol el:\nbaşka ezgi',160,80,'#fff1cc',z1=22),c=ok(200,140,290,160,iki=1),ses=[P(MEN,116,'sağ el'),P('G3:3 B3:3 C4:3 B3:3 A3:3 G3:3 D4:1 B3:1 G3:1 D3:3',116,'sol el'),P(MEN,116,'ikisi',bas=MENB)])),
 akis('Menuet, ilk cümle','Sekiz ölçü, üçe say. **İkili** notalar “ta-ka”: eşit ve hafif. Önce **Beklesin**, sonra **Yavaş**.',MEN,es=MENB,bpm=92,alan=['F4','G5'],say=3,sik=1.8,need=0.62,ex='Sol Majör Menuet. Üç yüz yıl önce bir mutfakta çocukların çaldığı parçayı çaldın.'),
 sec('İki ses',
  dn('Sağ ve sol el aynı anda ne yapıyor?',P('C4:1 D4:1 E4:1 F4:1 G4:2',100,bas='G3:1 F3:1 E3:1 D3:1 C3:2'),['Zıt yönlere gidiyor','Aynı yöne gidiyor'],'Biri çıkarken öteki **iniyor**: kapı gibi açılıyor. Kontrpuanın en sevdiği hareket.'),
  dn('Bu?',P('C4:1 D4:1 E4:1 F4:1 G4:2',100,bas='A2:1 B2:1 C3:1 D3:1 E3:2'),['Aynı yöne gidiyor','Zıt yönlere gidiyor'],'**Kol kola** yürüyorlar. Güzel, ama tek kişi gibi duyulur.'),
  dn('İkinci ses birincinin söylediğini **geriden** tekrar ediyor.',P('C4:1 D4:1 E4:1 C4:1 E4:1 F4:1 G4:2 E4:1 F4:1 G4:2',116,bas='-:4 C3:1 D3:1 E3:1 C3:1 E3:1 F3:1 G3:2'),['Kanon','Zıt hareket','Alberti'],'“Yakup Usta”yı sınıfta böyle söylemiştin: **kanon**. İkinci grup dört vuruş sonra girer.')),
 tani('Bach’la çalışmak',
  q3('Bach’ın kâğıtlarında çoğu yerde “gür, hafif, hızlı” **yazmaz**. Neden?',dict(a=dict(k='resim',x=240,y=145,n='pyn-bach',w=170,cer=1)),['Çalanın bildiği varsayılırdı','Kâğıt pahalıydı','Müzik düz çalınırdı'],'Dans adını görünce tempoyu, cümleyi görünce nefesi **bilirlerdi**. Bugün iki piyanist aynı kâğıttan iki ayrı dünya çıkarır.',['','Pahalıydı ama sebep bu değil.','Tersine, bol süslenirdi.'])
  ,q3('İki eli birlikte çalamıyorsun; ayrı ayrı kusursuz. Sıradaki adım?',dict(k=KL(80,lo='C3',hi='C5',w=440,h=120,yak='D5 B4',yak2='G3 B3')),['Tek ölçü, yarı hızda, iki el','Baştan sona, tam hızda','Bir hafta daha ayrı ayrı'],'Beyin iki işi **küçük lokmada** birleştirir. Bir ölçü oturunca ikinciyi ekle, sonra ikisini bağla.',['','Hata ezberlenir.','Ayrı ayrı iyi olmak, birlikte olmayı öğretmez.'])),tag='Yap')

# ───────── ragtime
ENT='D4:0.5 D#4:0.5 E4:0.5 C5:1 E4:0.5 C5:1 E4:0.5 C5:3 C5:0.5 D5:0.5 D#5:0.5 E5:0.5 C5:0.5 D5:0.5 E5:1 B4:0.5 D5:1 C5:2'
H_='E3+G3+C4';ENTB=f'-:1 C3:1 {H_}:1 G2:1 {H_}:1 C3:1 {H_}:1 G2:1 {H_}:1 C3:1 {H_}:1 G2:1 F3+G3+B3:1 C3:2'
rag=D('rag','Kayan vurgu: ragtime',9,
 A('Yırtık zaman',
  F('**Scott Joplin**, 1902. Sol el marş gibi dümdüz yürür: bas, akor, bas, akor. Sağ el ise vuruşun **üstüne basmaz**, yanına basar. Zaman “yırtılmış” gibi olur: *ragged time*.'.replace('*ragged time*','“ragged time”'),'joplin'),
  T('Vurgunun beklenen yerden kaymasına **senkop** denir. Kulağın “şimdi!” dediği yerde boşluk, hemen ardından nota. Ayağın sol elle yürür, omzun sağ elle oynar.',yeni=1,ses=[P('E4:1 G4:1 E4:1 G4:1 E4:1 G4:1 C5:2',116,'düz',bas=f'C3:1 {H_}:1 C3:1 {H_}:1 C3:1 {H_}:1 C3:2'),P('E4:0.5 G4:1 E4:0.5 G4:1 E4:0.5 G4:1 E4:0.5 G4:1 C5:2',116,'senkoplu',bas=f'C3:1 {H_}:1 C3:1 {H_}:1 C3:1 {H_}:1 C3:2')],a=yazi(240,100,'bir   iki   bir   iki',26),b=yazi(240,170,'·  ●   ·  ●   ·  ●   ·  ●',28,K))),
 sec('Kaydı mı?',
  dn('Ayağınla vur. Ezgi vuruşun **üstünde** mi, arasında mı?',P('C4:1 E4:1 G4:1 E4:1 C5:2',110,bas=f'C3:1 {H_}:1 C3:1 {H_}:1 C3:2'),['Üstünde: düz','Arasında: senkop'],'Marş: her nota bir **adım**.'),
  dn('Bu?',P('C4:0.5 E4:1 G4:1 E4:1 C5:2.5',110,bas=f'C3:1 {H_}:1 C3:1 {H_}:1 C3:2'),['Arasında: senkop','Üstünde: düz'],'İlk nota yarım kısa; ondan sonra her şey yarım adım **kaydı**.'),
  dn('Hangisi seni **oynattı**?',[P('G4:1 G4:1 A4:1 G4:1 E4:2 G4:2',110,'birinci',bas=f'C3:1 {H_}:1 C3:1 {H_}:1 C3:1 {H_}:1 C3:1 {H_}:1'),P('G4:0.5 G4:1 A4:1 G4:0.5 E4:1.5 G4:3.5',110,'ikinci',bas=f'C3:1 {H_}:1 C3:1 {H_}:1 C3:1 {H_}:1 C3:1 {H_}:1')],['İkinci','Birinci'],'Aynı notalar. Oynatan nota değil, **yeri**.')),
 akis('The Entertainer','İki kısa nota ile girilir. **Do**’lar vuruşun arasına düşüyor; sayma, sol eli dinle ve ona **yaslan**.',ENT,es=ENTB,bpm=84,alan=['C4','E5'],giris=1,say=4,sik=1.6,need=0.6,ex='1902’de basıldı; 1973’te bir filmle geri döndü ve dünyayı yeniden sardı. Joplin’in notu hep aynıydı: “Ragtime’ı **hızlı çalmayın**.”'),
 A('Sallanmak',
  T('Joplin’in torunları ikili notaları eşit çalmadı: birincisi **uzun**, ikincisi kısa. “Daa-ba daa-ba.” Adı **swing**. Kâğıtta aynı yazılır, elde başka çıkar.',ses=[P('C4:0.5 E4:0.5 G4:0.5 E4:0.5 C4:0.5 E4:0.5 G4:1',108,'düz'),P('C4:0.67 E4:0.33 G4:0.67 E4:0.33 C4:0.67 E4:0.33 G4:1',108,'swing')],a=kt(130,140,'ta-ta ta-ta',180,80,'#dfe6f2',z1=24),b=kt(350,140,'daa-ba daa-ba',190,80,'#fff1cc',z1=24)),
  T('Hepsi aynı sorudan doğdu: **beklenen yere basmazsam ne olur?** Reggaeton’un trampeti, caz davulu, oryantal ritmin aradaki teki… cevapların hepsi dans ettirir.',yeni=1,a=yazi(240,140,'beklenen yer  →  yanı',30,OR))),tag='Yap')

# ───────── satie
SAT='-:7 F#5:1 A5:1 G5:1 F#5:1 C#5:1 B4:1 C#5:1 D5:1 A4:3';SATB=' '.join(['G2:1 B3+D4+F#4:2 D2:1 A3+C#4+F#4:2']*3)
satie=D('satie','Az nota, çok oda',8,
 A('Paris, 1888',
  F('**Erik Satie** yirmi iki yaşında, kafelerde piyano çalıyor. Virtüözlerin parmak yarışı yaptığı bir çağda üç küçük parça yazdı: **Gymnopédie**. Neredeyse hiçbir şey olmuyor; kimse kıpırdamak istemiyor.','satie'),
  T('Sol el iki akor arasında ağır ağır sallanıyor: Sol, Re, Sol, Re. İkisinde de **yedinci** nota var; hiçbiri tam eve varmıyor. Ezgi geç geliyor ve acele etmiyor.',yeni=1,k=KL(80,lo='G2',hi='F4',w=450,h=110,yak='G2 B3 D4',yak2='D3 A3'),ses=P(SATB,66,'yalnız sol el')),
  T('Zor olan notalar değil: **boşluğu** doldurmamak. Sayarken içinden konuş, elini kucağına indir, bekle. Sessizlik de senin çaldığın bir şey.',yeni=1,a=yazi(240,140,'·          ·          ·',40,G1))),
 akis('Gymnopédie No. 1','İki ölçü **bekle**; sol el odayı kursun. Üçe say. Tuşlara yumuşak dokun, sanki uyuyan biri var.',SAT,es=SATB,bpm=66,alan=['A4','A5'],say=3,sik=1.5,need=0.65,ex='Dokuz nota çaldın ve oda değişti. Satie buna “**mobilya müziği**” fikriyle devam etti: dinlemek için değil, içinde yaşamak için.'),
 sec('Oda hangisi?',
  dn('Hangisi daha çok **yer** bırakıyor?',[P('E5:0.5 D5:0.5 C5:0.5 D5:0.5 E5:0.5 G5:0.5 E5:0.5 C5:0.5 A4:0.5 C5:0.5 D5:0.5 E5:0.5 C5:2',92,'birinci',bas='A2+E3:4 F2+C3:4'),P('E5:2 -:1 C5:1 A4:4',92,'ikinci',bas='A2+E3:4 F2+C3:4')],['İkinci','Birinci'],'Aynı zemin. Birinci anlatıyor, ikinci **düşünüyor**. İkisi de gerekir.'),
  dn('Aynı akor, iki açılış. Hangisi **geniş** bir salonda gibi?',[P('C4+E4+G4+B4:4',70,'birinci'),P('C2+G2+E4+B4:4',70,'ikinci')],['İkinci','Birinci'],'Notalar **uzaklaşınca** oda büyür. Sol eli aşağı, sağ eli yukarı al; araya hava girsin.')),
 dict(t='pydoga',h='Sessizlikle doğaçla',b='Satie’nin iki akoru dönüyor. Kural: çaldığın kadar **sus**. On beş notadan azı yeter.',es='G2+D3+B3:3 D2+A2+F#3:3',v=dict(kk='......',hh='......'),sub=2,bpm=66,yak='A4 B4 C#5 D5 F#5 A5',lo='A4',hi='A5',tekrar=2,enaz=6,ex='Uzun bir günün sonunda ışığı kapat, bunu gerçek bir piyanoda yap. Kimseye çalma.') ,tag='Yap')

# ───────── kutunun içi
ic=D('ic','Kutunun içi',8,
 A('On iki bin parça',
  F('**Cristofori’nin** piyanolarından üçü hâlâ duruyor. 1700’de yaptığı şey teli çekmek değil **vurmaktı**; ve vurduktan sonra çekici geri kaçıran bir kilit. O kilit olmasa çekiç tele yapışır, ses ölürdü.','cristofori'),
  F('Dedesi **klavsen**: tuşa basınca bir kuş tüyü teli çeker. Ne kadar hızlı bassan ses aynı. Barok müziğin pırıltısı ondan; gürleşme yerine nota **çoğaltırlardı**.','klavsen'),
  T('Bugünkü piyanoda yaklaşık 230 tel var. Her biri bir insan ağırlığıyla çekilir; toplamı **yirmi ton**: üç fil. O yüzden içinde dökme demir bir çerçeve durur ve piyano taşıyan **beş kişi** olur.',yeni=1,a=yazi(240,120,'20 ton',56,K),b=yazi(240,180,'230 tel, bir demir çerçeve',22))),
 fms('Kim ne iş yapar?','Tuşa bastın. Zincirdeki parçalar sırayla çalışıyor. Hangisi ne için?',[('v','Sesi başlatır'),('b','Sesi büyütür'),('k','Sesi keser ya da uzatır')],
  ('🔨','Keçe kaplı çekiç','v','Tele vurup **geri kaçar**. Yıllarla sertleşir; akortçu iğneleyip yumuşatır.','Klavsende tüy vardı, burada?'),
  ('🌲','Ladin göğüs tahtası','b','Telin sesi tek başına cılızdır; altındaki **bir santimlik** ladin tahta onu odaya yayar.','Gitarın kapağı ne yapar?'),
  ('🧣','Damper: teldeki keçe','k','Tuş kalkınca iner, ses **susar**. En tiz on beş yirmi notada yoktur.','Pedal neyi kaldırıyordu?'),
  ('🦶','Sağ pedal','k','Bütün keçeleri **birden** kaldırır.','Ayağını kaldırınca ne oluyordu?'),
  ('🪵','Köprü','b','Telin titreşimini tahtaya **geçirir**; iki metrelik telin bütün enerjisi o küçük çıtadan akar.','Tel ile tahta nerede buluşur?')),
 B('kartlar','Hangisini almalı?',
  F('**Konsol (dik) piyano**: teller ayakta. Eve sığar. Ses arkadan çıkar; duvara yapıştırma. Yılda bir **akort** ister; resimde akortçu iş başında.','dik','Dik','akustik'),
  F('**Kuyruklu**: teller yatık, çekiç yerçekimiyle döner; hızlı tekrar bundan. Üç metrelik olanı bir **araba** fiyatına.','steinway','Kuyruklu','sahne'),
  ZZ('Dijital','Kulaklıkla gece yarısı çalarsın, akort istemez. Şart: **88 tuş** ve “ağırlıklı” (çekiç mekanizmalı) klavye. Yaylı, hafif tuşlu org parmağını piyanoya hazırlamaz.',i='başlangıç',k=KL(80,lo='C3',hi='B4',w=440,h=120)),
  ZZ('İkinci el','Ucuz piyano pahalı olabilir: çatlak göğüs tahtası, dönen akort burgusu. Almadan önce bir **akortçuya** baktır; bir saatlik ücreti seni yıllardan kurtarır.',i='dikkat',a=kt(240,130,'önce akortçu, sonra nakliye',360,80,'#fff1cc',z1=22))),
 A('Kendi kendine çalan',
  F('1900’lerde salonların gözdesi **pianola**: delikli kâğıt rulo döner, delikten geçen hava tuşu indirir. Rulolar sayesinde yüz yıl önceki ustaların **dokunuşu** bugün yeniden çalınabiliyor.','pianola')),
 tani('Evdeki piyano',
  q3('Kışın kaloriferin yanındaki piyano **düşüyor**: akort bozuluyor. Suçlu ne?',dict(a=ob('kutu',150,170,w=120,h=110,t='piyano',c='#3a2a1c',tc='#fff'),b=ob('kutu',330,180,w=90,h=80,t='kalorifer',c='#e9e6e0',z1=16)),['Kuruyan hava','Çok çalınması','Işık'],'Ahşap nem alıp verdikçe şişer, büzülür; teller gevşer. İç duvara koy, odayı **%45 nem** dolayında tut.',['','Çalmak iyi gelir.','Güneş cilayı soldurur, asıl dert kuru hava.'])
  ,q3('Ucuz, küçük bir org ile kiralık bir dijital piyano arasında kaldın. Altı ay deneyeceksin.',dict(k=KL(80,lo='C4',hi='C5',w=300,h=110)),['Kiralık, ağırlıklı tuşlu olan','Küçük org, taşınır','İkisini de beklerim'],'Parmak **ağırlığı** öğrenir. Altı ay yaylı tuşta çalan, piyanoya oturunca sesi çıkmıyor sanır.',['','Şarkıyı öğrenirsin, dokunuşu değil.','Beklemek de alışkanlık olur.'])),tag='Öğren')

# ───────── çalışmak
calis=D('calis','Nasıl çalışılır?',8,
 kk('Defne, altı aylık piyano öğrencisi','Bir haftan var',
  dict(z='Pazartesi',b='Pazar günü arkadaşlarına **Für Elise**’in girişini çalacaksın. Yirmi dakikan var. Nasıl kullanırsın?',a=dict(**ODA,a=dict(k='kisi',x=120,y=242,s=1.2,c='#7a5a7a',kad=1,uzun=1,t='sen'),k=KL(150,330,lo='C4',hi='C5',w=240,h=80)),
   o=[['Takıldığım iki ölçüyü yavaşça tekrarlarım','On dakikada o iki ölçü **çözüldü**. Gerisi zaten akıyordu.'],['Baştan sona beş kez çalarım','Beş kez aynı yerde takıldın. Parmakların **takılmayı** ezberledi.']]),
  dict(z='Çarşamba',b='Zor yer yavaşta tamam. Hızda dağılıyor.',a=dict(),
   o=[['Metronomu her gün azıcık artırırım','60, 63, 66… Fark ettirmeden **yetiştin**.'],['Hızlı hızlı denerim, belki tutar','On denemede bir tuttu. Pazar günü o bir **gelmeyebilir**.']]),
  dict(z='Cumartesi akşamı',b='Hazırsın. Bir saat daha var. Ne yaparsın?',a=dict(),
   o=[['Birine çalarım, yanlışta durmadan','Annen dinledi. Bir yerde şaştın, **devam ettin**; fark etmedi.','son','Sahne provası yaptın'],['Yeni bir parçaya başlarım','Beynin iki parçayı karıştırdı. Pazar sabahı girişte **duraksadın**.','son','Zamansız heves']]),
  ex='Çalışmak ile çalmak **ayrı** iştir. Biri durur, bozar, tekrar eder. Öteki hiç durmaz.'),
 B('adim','Yirmi dakikanın içi',
  T('Her gün yirmi dakika, haftada bir üç saatten **iyidir**. Tuğla gibi: her gece bir sıra örülür.',a=yazi(240,140,'5 + 10 + 5',52,OR)),
  ZZ('5: ısın','Bir gam, yavaş, **eşit**. Bugünkü parçanın tonunda. Sonra gözünü kapat, aynı gam.',k=KL(80,lo='C4',hi='C5',w=420,h=120,parmak='C4=1 D4=2 E4=3 F4=1 G4=2 A4=3 B4=4 C5=5')),
  ZZ('10: bir düğüm','Bugün **tek** bir zor yer. Dört ölçüden kısa. Ayrı ayrı eller, sonra birlikte, sonra önüne arkasına bağla.',a=ob('porte',240,100,n='C5 B4 A4 G4 F4 E4 D4 C4',w=420,hl='2 3 4')),
  ZZ('5: keyif','Bildiğin bir şeyi **durmadan** çal ya da kulaktan bir ezgi ara. Kapağı gülümseyerek kapat; yarın dönmek istersin.',a=ob('kalabalik',240,230,n=6)),giris=1),
 dict(t='pyduy',h='Kulak kahvaltısı',b='Isınma: iki nota duy, ikincisini bul. Bütün oktav açık.',set=[2,3,4,5,7,9,12],n=6,ex='Her çalışmaya bununla başla: bir dakika sürer, on yılda **kulak** yapar.'),
 tani('Öğretmen ne derdi?',
  q3('Bir yeri yedi kez doğru, sekizincide yanlış çaldın ve kapattın. Beynin gece **hangisini** saklar?',dict(a=yazi(240,140,'✓✓✓✓✓✓✓ ✗',40)),['En çok sonuncuyu','Yalnız doğruları','Hiçbirini'],'Son tekrar **iz** bırakır. Yanlışla bitirme: yavaşla, bir kez doğru çal, **öyle** kapat.',['','Keşke; beyin ayırmaz.','Uyku tam da bunun için.']),
  q3('Üç aydır aynı parça. Güzel çalıyorsun, sıkıldın. Ne yapmalı?',dict(k=KL(80,lo='C4',hi='C5',w=420,h=120)),['Dinlendirip yenisine geçmek','Kusursuz olana dek sürdürmek','Piyanoyu bırakmak'],'Dinlenen parça bir ay sonra **daha iyi** gelir. Üç parça elde tut: biri yeni, biri olgun, biri eski dost.',['','Kusursuzluk sıkıntıyla gelmez.','Sıkılan sen değilsin, parça.'])),tag='Yap')

REV=[dict(k='Gürlük nereden gelir?',v='Tuşun ne hızla indiğinden; bastırmak sonradan bir şey değiştirmez.'),dict(k='Pedal değiştirme',v='Yeni akora bastığın an ayağı kaldır, hemen yeniden bas.'),dict(k='Ezgiye akor bulmak',v='Uzun ve vuruş başındaki notalar hangi akorun içindeyse o.'),dict(k='Alberti',v='Pes, tiz, orta, tiz: çözülmüş akor.'),dict(k='On iki ölçü blues',v='4 Do, 2 Fa, 2 Do, Sol, Fa, Do ve başa atan Sol; hepsi yedili.'),dict(k='Fa anahtarı',v='İki noktanın arasındaki çizgi Fa. Sol elin kâğıdı.'),dict(k='Senkop',v='Vurgunun beklenen yerden yanına kayması: ragtime.'),dict(k='Zor bir yer',v='Tek ölçü, yarı hız, sonra önüne arkasına bağla; yanlışla bitirme.')]
