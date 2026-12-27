from kur import *
import piyano_ek as EK
ID='piyano'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t'] in('keys','ear','staff','chord')},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
TR='#b85a00';YS='#2f7d43';GR='#6b645c'
def eski(k,**q): return dict(E[k],**q)
def KL(y=90,x=240,**k): return ob('klavye',x,y,**k)
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def P(s,bpm=100,ad=None,**k):
  r=dict(s=s,bpm=bpm,**k)
  if ad:r['ad']=ad
  return r
def akis(h,b,nota,**k): return dict(t='pyakis',h=h,b=b,nota=nota,**k)
DUN1='G4:1 E4:1 E4:2 F4:1 D4:1 D4:2 C4:1 D4:1 E4:1 F4:1 G4:1 G4:1 G4:2'
DUN2='G4:1 E4:1 E4:2 F4:1 D4:1 D4:2 C4:1 E4:1 G4:1 G4:1 C4:4'
NA1='E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 D4:1 C4:1 C4:1 D4:1 E4:1 E4:1.5 D4:0.5 D4:2'
NA2='E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 D4:1 C4:1 C4:1 D4:1 E4:1 D4:1.5 C4:0.5 C4:2'
NB='D4:1 D4:1 E4:1 C4:1 D4:1 E4:0.5 F4:0.5 E4:1 C4:1 D4:1 E4:0.5 F4:0.5 E4:1 D4:1 C4:1 D4:1 G3:2'
Cc='C3+E3+G3';Gg='B2+D3+G3';Ff='C3+F3+A3';Am='C3+E3+A3';Em='B2+E3+G3'
def L(*a): return ' '.join(f'{c}:{d}' for c,d in a)
ESDUN1=L((Cc,4),(Gg,4),(Cc,4),(Cc,4));ESDUN2=ESDUN1
ESN1=L((Cc,4),(Gg,4),(Cc,4),(Gg,4));ESN2=L((Cc,4),(Gg,4),(Cc,4),(Gg,2),(Cc,2));ESNB=L((Gg,4),(Gg,2),(Cc,2),(Gg,2),(Cc,2),(Am,1),(Ff,1),(Gg,2))
TWI='C5:1 C5:1 G5:1 G5:1 A5:1 A5:1 G5:2 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1 C5:2'

harita=D('harita','Haritayı oku',7,
 A('88 tuş, 12 nota',
  T('Piyanonun önüne oturan herkes aynı şeyi görür: birbirine benzeyen 88 tuş. Oysa üstünde bir **harita** çizili. Bir kez gördün mü kaybolmazsın.',k=KL(70,lo='C3',hi='B5',w=450,h=130)),
  T('Siyah tuşlara bak: **ikili**, **üçlü**, ikili, üçlü… Klavye boyunca hep böyle tekrar eder.',k=dict(yak='C#3 D#3 C#4 D#4 C#5 D#5',yak2='F#3 G#3 A#3 F#4 G#4 A#4 F#5 G#5 A#5')),
  T('**İkili** grubun hemen solundaki beyaz tuş **Do**’dur. Nerede olursan ol.',k=dict(yak='C3 C4 C5',yak2='',ad='do')),
  T('Do’dan sonra beyazlar sırayla gider: Do Re Mi Fa Sol La Si, sonra yeniden **Do**. İki Do arası bir **oktav**: aynı nota, daha ince.',ses=P('C4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 C5:2',140),k=dict(yak='',ad=1,lo='C4',hi='C5',w=420))),
 dict(t='pybul',h='Do avı, Fa avı',b='**Do** ikili grubun solunda, **Fa** üçlü grubun solunda. Bu klavyede ikişer tane var; hangisine basarsan bas.',**{'not':['Do','Fa']},n=6,sn=5),
 A('Siyahların adı yok mu?',
  T('Var, ama komşusundan ödünç. Do ile Re arasındaki siyah: **Do diyez** (Do’nun incesi) ya da **Re bemol** (Re’nin kalını). Tek tuş, iki ad.',ses=P('C4:1 C#4:1 D4:2',90),k=KL(80,lo='C4',hi='E4',w=300,h=140,yak='C#4',ad=1)),
  T('Yan yana iki tuşun arası **yarım ses**. Mi ile Fa’nın, Si ile Do’nun arasında siyah yok: onlar zaten **yarım ses** komşu.',ses=P('E4:1 F4:2 -:1 B4:1 C5:2',100),k=dict(lo='C4',hi='C5',w=420,yak='E4 F4',yak2='B4 C5'))),
 dict(t='pybul',h='Bütün beyazlar',b='Yakındaki **Do**’dan ya da **Fa**’dan say. Her seferinde bir öncekinden hızlı bulacaksın.',**{'not':['Do','Re','Mi','Fa','Sol','La','Si']},n=10,sn=6,need=7,ex='Piyanistler tuşlara değil, siyah grupların **şekline** bakar. Karanlıkta çalabilmeleri bundan.'),tag='Yap')

nabiz=D('nabiz','İlk şarkı',9,
 A('Çekiç, tel, nabız',
  T('Floransa, 1700 civarı. **Bartolomeo Cristofori** bir sorunu çözer: klavsen teli **çeker**, ne kadar sert bassan ses aynıdır.',k=kisi(120,235,c='#6a4a5a',sac='#d8d2c8'),y=Y(330,120,'klavsen: hep aynı ses',18,GR)),
  T('O, teli çekmek yerine **çekiçle vurur**. Yavaş bas: fısıltı. Hızlı bas: gök gürültüsü. Adını da böyle koyar: *piano e forte*, **hafif ve güçlü**.'.replace('*piano e forte*','“piano e forte”'),yeni=1,k=ob('cekic',240,130,canli=1,ad=1)),
  T('Tuşa basmak kolay. Müziği müzik yapan ise **ne zaman** bastığın. Şarkının altında bir nabız akar; notalar onun üstüne oturur.',yeni=1,ses=P(DUN1,132),k=KL(80,lo='C4',hi='G4',w=380,h=140,ad=1))),
 A('Elini yerleştir',
  T('Parmaklar numaralı: **başparmak 1**, serçe 5. Başparmağı orta Do’ya koy, ötekiler sırayla otursun. Beş parmak, beş tuş; el hiç kaymaz.',k=KL(80,lo='C4',hi='G4',w=380,h=140,ad=1,parmak='C4=1 D4=2 E4=3 F4=4 G4=5')),
  T('Birazdan notalar **düşecek**. Bloğun altı kırmızı çizgiye değdiği an bas. Blok **uzunsa** nota da uzundur.',yeni=1,k=KL(150,lo='C4',hi='G4',w=380,h=90,ad=1),a=kt(88,95,'',60,60,'#3f7fd0'),b=kt(240,65,'',60,110,'#3f7fd0'),c=ob('cizgi',50,146,x2=430,y2=146,c='#d8433b',w=4))),
 akis('Daha dün annemizin','Bir Alman halk ezgisi; bizde bu sözlerle yaşar. Önce **Beklesin** ile tuşları öğren, sonra **Tempoda**.',DUN1,es=ESDUN1,bpm=104,alan=['C4','G4'],parmak='5 3 3 4 2 2 1 2 3 4 5 5 5',ex='Bir ezgiyi nabzın üstünde çaldın. Altındaki kalın sesler sol elin işi; onu şimdilik ben çalıyorum.'),
 akis('İkinci yarısı','Başı aynı. Sonunda büyük bir atlama var: Do, Mi, Sol, Sol ve **eve dönüş**.',DUN2,es=ESDUN2,bpm=104,alan=['C4','G4'],parmak='5 3 3 4 2 2 1 3 5 5 1'),tag='Yap')

nese=D('nese','Neşeye Övgü',10,
 A('Soru cümlesi, cevap cümlesi',
  G('1824, Viyana. Beethoven artık **hiç duymuyor**. Dokuzuncu Senfoni bitince alkışı fark etmez; bir şarkıcı onu seyirciye döndürür. O gecenin ezgisi beş parmağa sığar.','pyn-beethoven'),
  T('İlk cümleyi dinle. **Re**’de biter. Kulağın “ee, sonra?” der.',yeni=1,ses=P(NA1,132),k=KL(80,lo='C4',hi='G4',w=380,h=140,ad=1,yak='D4')),
  T('İkincisi neredeyse aynı ama **Do**’da biter. Soru cevaplanır. Bu “ev” notasına **tonik** denir; şarkıların çoğu ona dönerek biter.',ses=P(NA2,132),k=dict(yak='C4'))),
 dict(t='mzsec',h='Bitti mi, sürüyor mu?',tur=[
  dict(q='Bu ezgi tamamlandı mı?',ses=P('G4:1 A4:1 G4:1 E4:1 D4:1 E4:1 C4:2',120),o=['Bitti: eve döndü','Sürüyor: askıda kaldı'],ex='Son nota **Do**.'),
  dict(q='Peki bu?',ses=P('C4:1 E4:1 G4:1 E4:1 F4:1 E4:1 D4:2',120),o=['Sürüyor: askıda kaldı','Bitti: eve döndü'],ex='**Re**’de bıraktı. Re, Do’ya inmek ister.'),
  dict(q='Bu kez ev başka bir nota. Kulağın yine anlar.',ses=P('D4:1 F#4:1 A4:1 B4:1 A4:1 F#4:1 E4:1 D4:2',120),o=['Bitti: eve döndü','Sürüyor: askıda kaldı'],ex='Ev **Re** idi. Önemli olan notanın adı değil, **öncekilerin nereyi ev yaptığı**.'),
  dict(q='Son bir tane.',ses=P('C5:1 B4:1 A4:1 G4:1 A4:1 G4:1 B4:3',120),o=['Sürüyor: askıda kaldı','Bitti: eve döndü'],ex='**Si**, Do’nun yarım ses altında: en sabırsız nota. Yukarı çekilir.')]),
 akis('Soru ve cevap','İki cümle arka arkaya. Uzun ve kısa notalara dikkat: “taam-ta” gibi bir yer var.',NA1+' '+NA2,es=ESN1+' '+ESN2,bpm=112,alan=['C4','G4'],need=0.7),
 akis('Orta bölüm','Burada başparmağın bir kez aşağı, **alttaki Sol**’e uzanacak. İki yerde notalar ikiye bölünür: “ta-ka”.',NB,es=ESNB,bpm=96,alan=['G3','G4'],need=0.65),
 akis('Baştan sona','Bütün ezgi: soru, cevap, orta bölüm, cevap.',NA1+' '+NA2+' '+NB+' '+NA2,es=ESN1+' '+ESN2+' '+ESNB+' '+ESN2,bpm=112,alan=['G3','G4'],need=0.65,ex='Dokuzuncu Senfoni’nin ana ezgisini baştan sona çaldın. Gerçek bir piyanoda da parmaklar ve sıra **aynı**.'),tag='Yap')

kulak=D('kulak','Kulaktan bul',9,
 A('Hangi nota değil, ne kadar uzakta',
  T('“Bu hangi nota?” sorusunu binlerce insandan ancak biri cevaplar. Müzisyenlerin çoğu bunu **yapamaz** ve gerek duymaz.',k=kt(240,130,'“Bu hangi nota?”',260,76,'#ffd9cf',z1=24)),
  T('Onların sorusu başka: “bir öncekinden **yukarı mı aşağı mı**, **ne kadar**?” Buna göreli kulak denir ve **çalışarak** açılır.',k=dict(t='Yukarı mı? Ne kadar?',c='#d9f0dd')),
  T('Üç büyüklüğü ayır: **adım** (komşu tuş), **atlama** (bir tuş geç), **sıçrama** (daha uzak).',yeni=1,k=KL(80,lo='C4',hi='G4',w=380,h=140,ad=1),ses=[P('C4:1 D4:2',90,'adım'),P('C4:1 E4:2',90,'atlama'),P('C4:1 G4:2',90,'sıçrama')])),
 dict(t='pyduy',h='Adım mı, atlama mı?',b='Sarı tuş ilk nota. İkincisini **kulağınla bul**. Yanlış basarsan yönünü söylerim.',set=[2,4,7],n=6,hi='G4',ad=1),
 dict(t='pyduy',h='Bütün oktav',b='Şimdi uzağa da gidebilir.',set=[2,4,5,7,9,12],n=6,ex='Önce **uzaklığı** duy, sonra parmağını götür. Deneyerek bulmaktan hızlıdır.'),
 dict(t='pyduy',h='Dört notalık ezgi',b='Bu kez üç nota arkadan geliyor. Kısa ezgiyi **içinden söyle**, sonra çal.',uz=3,n=5,hi='A4',gam=[0,2,4,5,7,9],bpm=92,ex='Radyodan duyduğun bir ezgiyi çıkarmak bunun **uzunudur**. Dört nota, dört nota ilerlersin.'),
 eski('annemizin2',h='Kulaktan bir şarkı',b='İsim yok, ışık yok. Bu ezgiyi tanıyorsun; başlangıç **Sol**. Dinle ve çıkar.'),tag='Yap')

akor=D('akor','Üç nota, bir duygu',9,
 A('Bir bas, bir atla',
  T('Bir tuşa bas, birini atla, birine bas, birini atla, birine bas. Üçü birden: **akor**. Şarkının altındaki zemin budur.',k=KL(80,lo='C4',hi='C5',w=420,h=130,ad=1,yak='C4 E4 G4'),ses=P('C4:0.6 E4:0.6 G4:0.6 C4+E4+G4:3',110)),
  T('Yarım sesleri say: Do’dan Mi’ye **4**, Mi’den Sol’e **3**. Dört artı üç: **majör**. Aydınlık, yerine oturmuş.',o1=Y(135,262,'4',30,YS),o2=Y(255,262,'3',30,YS),ses=P('C4+E4+G4:3',90)),
  T('Ortadakini **yarım ses** indir: üç artı dört, **minör**. Tek tuş oynadı, hava karardı.',k=dict(yak='C4 D#4 G4'),o1=dict(t='3',c='#5a4a8a'),o2=dict(t='4',c='#5a4a8a'),ses=[P('C4+E4+G4:3',90,'majör'),P('C4+D#4+G4:3',90,'minör')])),
 eski('renk2',h='Aydınlık mı, karanlık mı?',b='Üç nota birlikte gelecek. **Ortadaki** notayı duymaya çalış: yüksek mi, alçak mı duruyor?',n=8,need=6),
 eski('majakor3',h='Re majör',b='Re’den başla, dört ve üç say. Bu kez parmağın bir **siyah tuşa** düşecek.'),
 eski('minakor1',h='La minör',b='La’dan başla: önce **üç**, sonra **dört**.',ex='Hepsi beyaz tuş. La minör ile Do majör **aynı tuşları** paylaşır; pop şarkıları ikisi arasında gidip gelir.'),
 S('Beyaz tuşlarda Mi’den başlayıp “bir bas, bir atla” yaptın: Mi, Sol, Si. Majör mü, minör mü?',['Minör: Mi’den Sol’e üç yarım ses var','Majör: hepsi beyaz tuş','Majör: Mi’den Sol’e dört yarım ses var','Tek başına söylenemez, tona bağlı'],'Mi ile Fa arasında siyah tuş **yok**; o yüzden Mi’den Sol’e yalnız üç adım. Beyaz olması majör yapmaz, **saymak** gerekir.'),tag='Yap')

solel=D('solel','Sol el giriyor',10,
 A('Ezginin altındaki zemin',
  T('Sağ el **ezgiyi** çalar, sol el altına akor döşer. Aynı ezgiyi önce yalın, sonra zeminle dinle.',k=KL(80,lo='C3',hi='C6',w=460,h=120),ses=[P(TWI,120,'yalnız ezgi'),P(TWI,120,'sol elle',bas=L((Cc,4),(Ff,2),(Cc,2),(Ff,2),(Cc,2),(Gg,2),(Cc,2)))]),
  T('Çocuk şarkılarının ve Batı halk ezgilerinin çoğuna **üç akor** yeter: Do, Fa, Sol.',yeni=1,a=KL(60,120,lo='C4',hi='B4',w=190,h=80,yak='C4 E4 G4',t='Do: ev'),b=KL(60,350,lo='C4',hi='C5',w=200,h=80,yak='F4 A4 C5',t='Fa: gezinti'),c=KL(185,240,lo='G4',hi='E5',w=170,h=70,yak='G4 B4 D5',t='Sol: eve dönmek ister')),
  T('Hangisini seçeceğini **ezgi söyler**: o an çalan nota akorun içindeyse uyar. Ezgi La’daysa Fa akoru (Fa, **La**, Do) kucaklar.',yeni=1,k=KL(80,lo='C4',hi='C5',w=420,h=130,ad=1,yak='F4 A4 C5'),ses=[P('A4:3',90,'La + Fa akoru',bas='F3+A3+C4:3'),P('A4:3',90,'La + Sol akoru',bas='G3+B3+D4:3')])),
 dict(t='mzsec',h='Hangi zemin uyuyor?',tur=[
  dict(q='Aynı ezgi, iki ayrı sol el. Hangisi **oturuyor**?',iki=[P('E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 D4:1',120,'birinci',bas=L((Cc,4),(Gg,4))),P('E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 D4:1',120,'ikinci',bas=L(('A#2+D3+F3',4),('C#3+F3+G#3',4)))],o=['Birinci','İkinci'],ex='İkincisinde ezginin notaları akorların **dışında** kaldı.'),
  dict(q='Ezgi şurada duruyor: Fa, Fa, Mi, Mi. Zemini dinle, hangisi?',iki=[P('F4:1 F4:1 E4:1 E4:1',110,'birinci',bas=L((Gg,2),(Ff,2))),P('F4:1 F4:1 E4:1 E4:1',110,'ikinci',bas=L((Ff,2),(Cc,2)))],o=['İkinci: Fa, sonra Do','Birinci: Sol, sonra Fa'],ex='Fa notası Fa akorunda, Mi notası Do akorunda. Akor değişimi ezgiyi **izledi**.')]),
 dict(t='pyakis',h='Sol el sende',b='Ezgiyi ben çalıyorum, sen **zemini**. Akor bloğu çizgiye değince tuşuna bas.',pad=[['Do',Cc],['Fa',Ff],['Sol',Gg]],nota='1:4 2:2 1:2 2:2 1:2 3:2 1:2',ust=TWI,bpm=96,sik=3),
 dict(t='pyakis',h='Daha uzun',b='Neşeye Övgü, iki cümle. Sonunda akor iki kat **hızlı** değişir: Sol, Do.',pad=[['Do',Cc],['Fa',Ff],['Sol',Gg]],nota='1:4 3:4 1:4 3:4 1:4 3:4 1:4 3:2 1:2',ust=(NA1+' '+NA2).replace('4:','5:'),bpm=112,sik=3,ex='Şimdi iki elin de işini biliyorsun. Gerçek piyanoda önce **ayrı ayrı**, sonra yarı hızda **birlikte** çalışılır.'),
 S('Ezgi bir an Si notasında duruyor. Do, Fa, Sol akorlarından hangisi onu en iyi taşır?',['Sol: içinde Si var','Do: ev akoru her şeye uyar','Fa: Si’ye en yakın akor','Hiçbiri, Si akorsuz çalınır'],'Sol akoru Sol, **Si**, Re’den kurulur. Si aynı zamanda Do’ya çıkmak isteyen nota; Sol akorunun “eve dönelim” demesi bundan.'),tag='Yap')

dort=D('dortakor','Dört akor, yüzlerce şarkı',10,
 A('Pop’un ortak sırrı',
  T('Do, Sol, La minör, Fa. Bu dört akor sırayla dönünce kulağın “bunu biliyorum” der: **yüzlerce** pop şarkısı bu sırayı kullanır.',k=KL(80,lo='C4',hi='E5',w=440,h=120),ses=P('C4+E4+G4:2 G4+B4+D5:2 A4+C5+E5:2 F4+A4+C5:2 C4+E4+G4:4',92)),
  T('Fikir yeni değil. **Pachelbel**’in 1700 dolaylarında yazdığı **Kanon**, sekiz akorluk böyle bir döngüyü baştan sona hiç değiştirmeden çalar.',ses=P('E5:2 D5:2 C5:2 B4:2 A4:2 G4:2 A4:2 B4:2',110,bas=L((Cc,2),(Gg,2),(Am,2),(Em,2),(Ff,2),(Cc,2),(Ff,2),(Gg,2)))),
  T('Ama akorları hep kökünden çalarsan elin klavyede **zıplar**. Ustalar zıplamaz: aynı üç notayı başka **sırayla** basar. Do, Mi, Sol yerine Mi, Sol, Do. Buna **çevirme** denir.',yeni=1,a=KL(40,lo='C4',hi='C5',w=330,h=70,yak='C4 E4 G4',t='Do akoru'),b=KL(170,lo='C4',hi='C5',w=330,h=70,yak='E4 G4 C5',t='yine Do akoru'),ses=[P('C4+E4+G4:2',80,'kök'),P('E4+G4+C5:2',80,'çevirme')])),
 dict(t='pyyakin',h='El zıplamasın',b='Bir sonraki akorun üç notasını, eline **en yakın** yerden bul. Ortak notalar varsa parmağın orada kalsın.',dizi=[['Do',[0,4,7]],['Sol',[7,11,2]],['La minör',[9,0,4]],['Fa',[5,9,0]],['Do',[0,4,7]]],ex='Piyanistin akıcı çalmasının sırrı hız değil, **az yürümek**.'),
 dict(t='pyakis',h='Şarkıya eşlik',b='Dört akoru vaktinde değiştir. Ezgi benden.',pad=[['Do',Cc],['Sol',Gg],['Lam',Am],['Fa',Ff]],nota=' '.join(['1:4 2:4 3:4 4:4']*2),ust=' '.join(['E5:1.5 D5:0.5 C5:1 G4:1 D5:1.5 C5:0.5 B4:1 G4:1 C5:1.5 B4:0.5 A4:1 E4:1 A4:1 C5:1 C5:2']*2),bpm=100,sik=3),
 dict(t='pyakis',h='Kanon',b='Bu kez akor her **iki** vuruşta değişir. İkinci turda üste ikinci bir ses eklenecek.',pad=[['Do',Cc],['Sol',Gg],['Lam',Am],['Mim',Em],['Fa',Ff]],nota=' '.join(['1:2 2:2 3:2 4:2 5:2 1:2 5:2 2:2']*2),ust='E5:2 D5:2 C5:2 B4:2 A4:2 G4:2 A4:2 B4:2 C5+E5:2 B4+D5:2 A4+C5:2 G4+B4:2 F4+A4:2 E4+G4:2 F4+A4:2 D4+B4:2',bpm=84,sik=3),
 S('Do, Sol, La minör, Fa ile bir şarkıya eşlik ediyorsun. Arkadaşın “çok pes, iki yarım ses yukarı al” dedi. Ne çalarsın?',['Re, La, Si minör, Sol','Re, Sol, La minör, Fa','Mi, Si, Do diyez minör, La','Re, La, Si majör, Sol'],'Her akoru **aynı miktarda** kaydırırsın; minör olan minör **kalır**. Şarkı aynı şarkı, yalnız evi taşındı.'),
 dict(t='pyakis',h='Yeni ton',b='Arkadaşının tonunda çal. Zemin değişti, **his** aynı.',pad=[['Re','D3+F#3+A3'],['La','C#3+E3+A3'],['Sim','D3+F#3+B3'],['Sol','D3+G3+B3']],nota=' '.join(['1:4 2:4 3:4 4:4']*2),ust=' '.join(['F#5:1.5 E5:0.5 D5:1 A4:1 E5:1.5 D5:0.5 C#5:1 A4:1 D5:1.5 C#5:0.5 B4:1 F#4:1 B4:1 D5:1 D5:2']*2),bpm=100,sik=3),tag='Yap')

nota=D('nota','Notayı oku',9,
 A('Beş çizgi, bir merdiven',
  T('Nota yazısı bir **grafiktir**: soldan sağa zaman, aşağıdan yukarıya incelik. Yukarı çıkan ses, kâğıtta da yukarı çıkar.',k=ob('porte',240,120,n='C4 D4 E4 F4 G4 A4 B4 C5',canli=1,w=440),ses=P('C4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 C5:2',130)),
  T('Merdivenin basamağı: **çizgi, ara, çizgi, ara**. Komşu nota bir basamak yukarıda ya da aşağıdadır, başka kural yok.',k=dict(n='E4 F4 G4 A4 B4',ad=1,canli=0)),
  T('Baştaki süslü işaret **sol anahtarı**. Kıvrımı alttan **ikinci çizgiye** dolanır ve der ki: “burası Sol”. Bütün öteki notalar ondan sayılır.',k=dict(n='G4',ad=1,cz='2',hl='0')),
  T('Bir çapa daha: **orta Do**, porteye sığmaz, altındaki küçük ek çizgide oturur. Sol ile Do aklında olsun; gerisi komşuluk.',k=dict(n='C4 G4 C5',cz='',hl='0 1 2'))),
 eski('porte2',h='İlk beş nota',b='Portede beliren notayı klavyede çal. **Do** ve **Sol** çapan; ötekileri onlardan say.'),
 A('Kısa, uzun',
  T('İçi **dolu** nota bir vuruş, içi **boş** nota iki vuruş sürer. Kuyruk yukarı da baksa aşağı da baksa fark etmez.',k=ob('porte',240,120,n='G4:1 G4:1 G4:2 E4:1 E4:1 E4:2',canli=1),ses=P('G4:1 G4:1 G4:2 E4:1 E4:1 E4:2',110)),
  T('Bir şarkıyı okurken tek tek değil **şekil** olarak bak: çıkıyor mu, iniyor mu, atlıyor mu? Göz, kulağın öğrendiği üç büyüklüğü arar.',k=dict(n='C4:1 C4:1 G4:1 G4:1 A4:1 A4:1 G4:2'),ses=P('C4:1 C4:1 G4:1 G4:1 A4:1 A4:1 G4:2',110))),
 dict(t='mzsec',h='Kâğıttaki hangisi?',tur=[
  dict(q='Kâğıtta notalar **basamak basamak çıkıyor**, sonra bir kez **sıçrayıp iniyor**. Hangi ses o?',iki=[P('C4:1 D4:1 E4:1 F4:1 C4:2',120,'birinci'),P('C4:1 F4:1 E4:1 D4:1 C4:2',120,'ikinci')],o=['Birinci','İkinci'],ex='İkincisi sıçrayıp basamak basamak **iniyordu**.'),
  dict(q='İki **boş** nota, sonra dört **dolu** nota.',iki=[P('E4:1 E4:1 G4:1 G4:1 E4:2 C4:2',120,'birinci'),P('G4:2 E4:2 C4:1 D4:1 E4:1 C4:1',120,'ikinci')],o=['İkinci','Birinci'],ex='Uzunlar **baştaydı**.')]),
 eski('notadan1',h='Portede bir şarkı',b='Oku ve çal. Bir de ses çıkmadan **şekline** bak; bu ezgiyi tanıyacaksın.'),
 eski('porte3',h='Daha geniş',b='Tuş adları yok, aralık geniş. Çapaların **Do, Sol, üst Do**.'),tag='Yap')

gam=D('gam','Neden siyah tuş var?',8,
 A('Aynı şarkı, başka basamak',
  T('Beyaz tuşları Do’dan Do’ya çal: tanıdık merdiven, **majör gam**. Şimdi aynı şeyi yine yalnız beyazlarla **Re**’den dene. Bir şey bozuk.',k=KL(80,lo='C4',hi='D5',w=440,h=120,ad=1),ses=[P('C4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 C5:2',160,'Do’dan'),P('D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 C5:1 D5:2',160,'Re’den')]),
  T('Çünkü basamaklar **eşit değil**. Do’dan başlayınca aralar şöyle: tam, tam, **yarım**, tam, tam, tam, **yarım**. Kulağın bu sırayı tanıyor.',k=dict(hi='C5',yak='E4 F4',yak2='B4 C5'),y=Y(240,240,'tam · tam · yarım · tam · tam · tam · yarım',19)),
  T('Re’den başlayıp **aynı sırayı** korumak istersen iki yerde siyaha çıkman gerekir: Fa diyez, Do diyez. Siyah tuşlar bunun için var: her şarkı **her yerden** çalınabilsin.',k=dict(lo='D4',hi='D5',yak='F#4 C#5',yak2=''),y=None,ses=P('D4:1 E4:1 F#4:1 G4:1 A4:1 B4:1 C#5:1 D5:2',160))),
 eski('gam2',h='Sol’den başla',b='Tam, tam, yarım, tam, tam, tam, yarım. Nerede siyaha çıkman gerektiğini **say ve dinle**.'),
 A('Beş parmak, sekiz nota',
  T('Sekiz nota var ama beş parmağın. Hile: üçüncü notadan sonra **başparmağı alttan geçir**. El durmadan kayar.',k=KL(80,lo='C4',hi='C5',w=430,h=140,ad=1,parmak='C4=1 D4=2 E4=3 F4=1 G4=2 A4=3 B4=4 C5=5'),ses=P('C4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 C5:2',130)),
  T('İnerken tersi: başparmağa varınca **üçüncü parmak üstten** atlar. 5 4 3 2 1, sonra **3** 2 1.',ses=P('C5:1 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 C4:2',130))),
 akis('Parmak geçişli gam','Blokların üstünde **parmak numarası** yazıyor. Ekranda tek parmakla da olur ama gerçek piyanoda bu sıra şart; elinle taklit et.','C4:1 D4:1 E4:1 F4:1 G4:1 A4:1 B4:1 C5:2 B4:1 A4:1 G4:1 F4:1 E4:1 D4:1 C4:2',bpm=120,alan=['C4','C5'],parmak='1 2 3 1 2 3 4 5 4 3 2 1 3 2 1',ex='Bu geçiş, bir oktavı aşan **her** ezginin anahtarı.'),tag='Yap')

makam=D('makam','Piyanonun çalamadığı ses',6,
 A('İki tuşun arasında kalan nota',
  T('Piyanonun akordu bir **uzlaşmadır**: oktav on iki **eşit** parçaya bölünür. Her tondan çalabilirsin ama aradaki sesler yoktur.',k=KL(80,lo='C4',hi='C5',w=420,h=130)),
  T('Türk müziği o araları kullanır. **Uşşak** makamını dinle, sonra piyanonun yapabildiği en yakınını. **İkinci** nota farklı duruyor.',ses=[dict(c='0:1 150:1 300:1 500:1 700:2 500:1 300:1 150:1 0:3',kok=220,bpm=100,ad='Uşşak'),dict(c='0:1 200:1 300:1 500:1 700:2 500:1 300:1 200:1 0:3',kok=220,bpm=100,ad='piyano')]),
  T('O nota, La’nın üstünde, **Si bemol ile Si’nin arasında** bir yerdedir. Ud ve ney oraya basar; piyanoda orası **tahtadır**.',k=dict(lo='A4',hi='C5',w=300,h=150,ad=1),o=ob('ok',222,50,x2=222,y2=78,c='#d8433b',w=6),y=Y(222,40,'burada',18,'#d8433b')),
  T('Bu bir kusur değil, bir **seçim**. Piyano araları feda etti, karşılığında her tona geçebildi. Makam müziği ise tonu feda etti, **araların inceliğini** aldı.',yeni=1,a=kt(130,130,'piyano:\n12 eşit basamak',190,90,'#d5e6f2'),b=kt(350,130,'makam:\nincecik perdeler',190,90,'#ffe3bf'))),
 dict(t='mzsec',h='Perde mi, tuş mu?',tur=[
  dict(q='Hangisi piyanoda **çalınamaz**?',iki=[dict(c='0:1 200:1 400:2 200:1 0:2',kok=220,bpm=90,ad='birinci'),dict(c='0:1 150:1 300:2 150:1 0:2',kok=220,bpm=90,ad='ikinci')],o=['İkinci','Birinci'],ex='İkincide ortadaki ses iki tuşun **arasındaydı**.'),
  dict(q='Şimdi biri minör gam, öteki Uşşak. **Uşşak** hangisi?',iki=[dict(c='0:1 150:1 300:1 500:1 300:1 150:1 0:2',kok=220,bpm=100,ad='birinci'),dict(c='0:1 200:1 300:1 500:1 300:1 200:1 0:2',kok=220,bpm=100,ad='ikinci')],o=['Birinci','İkinci'],ex='İkinci nota Uşşak’ta biraz **aşağıda** durur; ağırlığı buradan gelir.'),
  dict(q='Yalnız iki nota. Hangisinde ikinci ses **araya** düşüyor?',iki=[dict(c='0:1.5 100:1.5 0:2',kok=220,bpm=80,ad='birinci'),dict(c='0:1.5 150:1.5 0:2',kok=220,bpm=80,ad='ikinci')],o=['İkinci','Birinci'],ex='Yarım ses 100 sent; duyduğun ses 150 sentteydi. Bu farkı duymak gerçek bir **kulak**tır.')]),tag='Yap')

EL='E5:0.5 D#5:0.5 E5:0.5 D#5:0.5 E5:0.5 B4:0.5 D5:0.5 C5:0.5 A4:1 -:0.5 C4:0.5 E4:0.5 A4:0.5 B4:1 -:0.5 E4:0.5 G#4:0.5 B4:0.5 C5:1 -:0.5 E4:0.5 E5:0.5 D#5:0.5 E5:0.5 D#5:0.5 E5:0.5 B4:0.5 D5:0.5 C5:0.5 A4:1 -:0.5 C4:0.5 E4:0.5 A4:0.5 B4:1 -:0.5 E4:0.5 C5:0.5 B4:0.5 A4:3'
LA='A2:0.5 E3:0.5 A3:2';LE='E2:0.5 E3:0.5 G#3:2'
ESEL=f'-:1 -:3 {LA} {LE} {LA} -:3 {LA} {LE} {LA}'
elise=D('elise','Für Elise',10,
 A('Kayıp bir kâğıt',
  T('1810’da Beethoven bir kâğıda “Elise için” diye küçük bir parça yazar. Ölümünden kırk yıl sonra bulunur, kopyası çıkarılır, **aslı kaybolur**. Elise’in kim olduğunu hâlâ bilmiyoruz.',k=ob('belge',240,135,w=150,h=190,t='Für Elise',z1=20)),
  T('Bütün parça küçük bir **titremeyle** başlar: Mi ile Re diyez, yan yana iki tuş. Kararsız kalmış gibi.',yeni=1,k=KL(80,lo='A4',hi='E5',w=400,h=140,ad=1,yak='E5 D#5'),ses=P('E5:0.5 D#5:0.5 E5:0.5 D#5:0.5 E5:0.5 B4:0.5 D5:0.5 C5:0.5 A4:2',84)),
  T('Sonra iki el **nöbetleşir**: sol el üç nota tırmanır, sağ el üç notayla karşılık verir. Bunlar yeni değil: sırayla çalınmış **La minör** ve **Mi majör** akorları.',k=dict(lo='A2',hi='C5',w=450,ad=0,yak='A2 E3 A3 C4 E4 A4'),ses=P('A2:0.5 E3:0.5 A3:0.5 C4:0.5 E4:0.5 A4:1.5 -:0.5 E2:0.5 E3:0.5 G#3:0.5 E4:0.5 G#4:0.5 B4:2',84))),
 akis('İlk nefes','Yalnız titreme ve iniş. Yavaş başla; parmak numaraları gerçek parçanınki.','E5:0.5 D#5:0.5 E5:0.5 D#5:0.5 E5:0.5 B4:0.5 D5:0.5 C5:0.5 A4:3',bpm=76,alan=['A4','E5'],parmak='5 4 5 4 5 2 4 3 1',say=3,giris=1,sik=1.3),
 akis('Bütün giriş','Sol eli ben çalıyorum; sen onun **sustuğu** yerlerde karşılık veriyorsun. “Beklesin” ile bir kez dolaşmadan tempoya geçme.',EL,es=ESEL,bpm=72,alan=['C4','E5'],say=3,giris=1,sik=1.5,need=0.65,ex='Dünyanın en çok çalınan piyano parçasının girişini, eşlikle çaldın.'),
 A('Yanlış nota yok',
  T('Son olarak: kendi müziğin. Gamdan iki notayı çıkarırsan geriye **beş** nota kalır ve hiçbiri ötekiyle çarpışmaz. Adı **pentatonik**; blues, rock ve dünyanın pek çok halk ezgisi onu kullanır.',k=KL(80,lo='A4',hi='A5',w=420,h=130,yak='A4 C5 D5 E5 G5 A5',ad=1),ses=P('A4:1 C5:1 D5:1 E5:1 G5:1 A5:2',140)),
  T('Birazdan bir eşlik başlayacak. Yalnız **sarı** tuşlara bas. Az nota çal, **boşluk** bırak, hoşuna giden üç notayı **tekrar et**.')),
 dict(t='pydoga',h='Doğaçla',b='Doğrusu yok. Bir cümle söyle, sus, cevap ver.',es='A2+C3+E3:4 F2+A2+C3:4 C3+E3+G3:4 G2+B2+D3:4',v=dict(kk='x...x...',sn='..x...x.',hh='xxxxxxxx'),sub=2,bpm=92,yak='A4 C5 D5 E5 G5 A5',lo='A4',hi='A5',tekrar=3,enaz=12,ex='Bir önceki turda çaldığın üç notayı ikinci turda **yeniden** çalarsan dinleyen “şarkı” duyar. Müzik, tekrar edilen fikirdir.'),tag='Yap')

yaz(ID,[('İlk şarkı','Harita, nabız, beş parmak, dokunuş',[harita,nabiz,nese,EK.dokunus]),('Kulak ve akor','Duyduğunu bulmak, üç notayla zemin',[kulak,akor,solel,EK.zemin]),('İki el','Dört akor, sol elin kumaşları, blues',[dort,EK.dokuma,EK.blues]),
 ('Kâğıt ve merdiven','İki porte, gam, Bach ve ragtime',[nota,EK.fa,gam,EK.bach,EK.rag]),('Uzaklara','Makam, Beethoven, Satie ve kendi çalışman',[makam,elise,EK.satie,EK.ic,EK.calis])],
 sub='Düşen notalarla nabzın üstünde çal, duyduğunu kulaktan bul, sol eli ekle. Tuşa fısılda ya da gürle, pedalı kulağınla değiştir, şarkılara akor bul, blues çal; Bach, Joplin, Beethoven ve Satie’den birer cümle senin olsun.',
 review=EK.REV+[dict(k='Do nerede?',v='İkili siyah grubun hemen solunda. Fa, üçlü grubun solunda.'),dict(k='Majör ve minör',v='Kökten 4 + 3 yarım ses majör, 3 + 4 minör.'),dict(k='Ev notası',v='Ezginin dönüp dinlendiği nota: tonik.'),dict(k='Üç temel akor',v='Do ev, Fa gezinti, Sol eve dönmek ister. Ezginin notası hangi akorun içindeyse o uyar.'),dict(k='Çevirme',v='Aynı üç nota, başka sıra. El zıplamasın diye en yakını seçilir.'),dict(k='Majör gam',v='Tam, tam, yarım, tam, tam, tam, yarım.'),dict(k='Porte çapaları',v='Sol anahtarı ikinci çizgiye dolanır: Sol. Orta Do altta ek çizgide.')])
