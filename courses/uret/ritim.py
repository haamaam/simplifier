from kur import *
ID='ritim'
TR='#b85a00';YS='#2f7d43';GR='#6b645c'
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def V(bpm=90,sub=2,n=2,ad=None,bas=None,**r):
  q=dict(v=r,sub=sub,bpm=bpm,n=n)
  if ad:q['ad']=ad
  if bas:q['bas']=bas
  return q
def IZ(v,sub=2,x=240,y=110,**k): return ob('izgara',x,y,v=v,sub=sub,**k)
def SET(x=240,y=150,**k): return ob('davulset',x,y,**k)
def cal(h,b,v,bpm,**k): return dict(t='mzvur',h=h,b=b,v=v,bpm=bpm,**k)
HH='xxxxxxxx'
ROCK=dict(hh=HH,sn='..x...x.',kk='x...x...')
BUM=dict(al='..x...x.',kk='xx..xx..')
DISKO=dict(oh='.x.x.x.x',sn='..x...x.',kk='x.x.x.x.')
KAY=dict(hh=HH,sn='..x...x.',kk='x..xx...')
FUNK=dict(hh='x.x.x.x.x.x.x.x.',sn='....x..x.x..x..x',kk='x.x.......xx....')
SHUF=dict(hh='x.xx.xx.xx.x',sn='...x.....x..',kk='x.....x.....')
YARIM=dict(hh=HH,sn='....x...',kk='x..x....')
FILL=dict(hh='x.x.x.x.........',sn='....x...xxxx....',to='............xxxx',kk='x...............')

nabiz=D('nabiz','İçindeki saat',7,
 A('Ayağın zaten biliyor',
  T('Sevdiğin bir şarkı çalınca ayağın kendiliğinden yere vurur. Kimse öğretmedi. O vurduğun şeyin adı **vuruş**; müziğin kalp atışı.',k=SET(yak=''),ses=V(100,**ROCK,n=4)),
  T('Hızı **BPM** ile söylenir: dakikada kaç vuruş. 60 saniyenin temposu, 100 yürüyüş, 120–130 dans pisti.',yeni=1,k=ob('saat',240,120,w=54,n=3),ses=[V(60,**ROCK,ad='60'),V(100,**ROCK,ad='100'),V(126,**ROCK,ad='126')]),
  T('İnsanın içinde bir saat vardır ama biraz **bozuktur**: heyecanlanınca hızlanır, zorlanınca yavaşlar. Davulcunun ilk işi bu saati ayarlamak.',yeni=1,k=kisi(240,235,s=1.3),y=Y(90,120,'heyecan:\nhızlanır',19),y2=Y(390,120,'zorluk:\nyavaşlar',19))),
 dict(t='mztempo',h='Şarkının hızı kaç?',b='Müziğin **nabzına** dokun; ölçüyorum. Sayıyı tutturman değil, nabzı bulman önemli.',tur=[dict(ses=V(96,n=16,**ROCK),bpm=96),dict(ses=V(118,n=16,**DISKO),bpm=118,ex='Disko ve dans müziği çoğunlukla **110–130** arasında yaşar.'),dict(ses=V(72,n=12,sub=2,**ROCK),bpm=72,ex='Yavaş tempoda iki vuruş arası uzundur ve **acele etmek** kolaylaşır. Yavaş çalmak hızlıdan zordur.')]),
 cal('Alkış tut','Dört sayılık hazırlıktan sonra **her vuruşta** alkışla. Sonra ne kadar erken, ne kadar geç kaldığını göreceksin.',dict(hh=HH,al='x.x.x.x.'),92,ben=['al'],n=4,ex='Yeşil bandın içi, kulağın “tam zamanında” dediği yer. İyi davulcular ortalama **10–20 ms** sapar.'),
 cal('Müzik susarsa?','Üçüncü ölçüde ses **kesilecek**. Sen alkışa devam et. Geri geldiğinde hâlâ yerinde misin?',dict(hh=HH,al='x.x.x.x.'),92,ben=['al'],n=5,sus=[2,4],need=0.7,ex='Sessizlikte seni tutan şey kulağın değil, **içindeki saat**. Bu alıştırma onu ayarlar; davulcular ömür boyu yapar.'),tag='Yap')

bir=D('bir','“Bir” nerede?',8,
 A('Dörtlü kutular',
  T('Vuruşlar tek tek değil, **dörder** gelir: 1, 2, 3, 4… 1, 2, 3, 4… Her dörtlüye **ölçü** denir. Pop ve rock şarkılarının neredeyse hepsi böyledir.',k=IZ(dict(kk='x...',sn='..x.'),sub=1,w=70,h=44),ses=V(96,sub=1,n=3,kk='x...',sn='..x.')),
  T('**1** ölçünün kapısıdır. Akor orada değişir, şarkıcı oraya göre girer, dans adımı orada başlar. 1’i bilen **kaybolmaz**.',yeni=1,k=SET(yak='kk'),ses=V(96,n=4,bas=[36,41,43,36],**ROCK)),
  T('1’i nasıl bulursun? **En pes sesi** dinle: bas gitar ve bas davul oraya oturur. Bir de değişimi dinle: yeni bir şey **hep 1’de** başlar.',y=Y(240,30,'pes ses + değişim = 1',19)),
  T('Hayır. **Vals** üçer sayılır: güm-çak-çak. Trakya ve Karadeniz havalarında **yedi** ve **dokuz** vardır; onları Darbuka kursunda çalarsın. Bu kurstaki her şey dörtlüdür.',yeni=1,k=IZ(dict(kk='x..x..',sn='.xx.xx'),sub=1,w=60,h=44),ses=V(132,sub=1,n=4,kk='x..',sn='.xx'))),
 dict(t='mzbir',h='1’i yakala',b='Müzik ortasından başlayacak, tıpkı radyoyu açmak gibi.',tur=[
  dict(ses=V(92,n=14,bas=[36,41,43,36],**ROCK),kay=2,ip='Pes notanın **değiştiği** an 1’dir.',ex='Bas ses her ölçünün başında değişiyordu.'),
  dict(ses=V(112,n=16,bas=[36,36,41,43],**DISKO),kay=3,ip='Bas davul her vuruşta var, ona güvenme. **Pes notaya** bak.',ex='Bas davul burada her vuruştaydı; işareti **pes nota** verdi.'),
  dict(ses=V(100,n=14,bas=[33,36,41,43],hh=HH,sn='..x...x.',kk='x..xx...'),kay=1,ip='Trampet 2 ve 4’te. Ondan **bir önceki** vuruş 1 ya da 3; hangisinde pes ses giriyor?',ex='Artık bir şarkının ortasında kapıdan girip hangi vuruşta olduğunu bulabiliyorsun.')]),
 S('Bir dans dersinde hoca “beş, altı, yedi, sekiz” deyip başlatıyor. Neden sekize kadar sayıyor?',['Dans adımları iki ölçüde bir tamamlanır, 9. vuruş yine 1’dir','Şarkıların bir ölçüsü sekiz vuruştur','Sekiz, dansçının adım sayısıdır, müzikle ilgisi yok','Hızlı şarkılarda ölçü ikiye katlanır'],'Sekiz vuruş = **iki ölçü**. Şarkı cümleleri de çoğu zaman 4 ya da 8 ölçüde biter; bir şeyin değişeceğini böyle önceden **bilirsin**.'),tag='Yap')

ses=D('set','Bum, bum, çak',8,
 A('Üç ses, bir takım',
  T('Davul seti kalabalık görünür ama bir ritmi **üç ses** taşır. **Bas davul**: ayakla, pes, “güm”. Mideyi titreten bu.',k=SET(yak='kk',ad=1),ses=V(80,n=2,kk='x.x.x.x.')),
  T('**Trampet**: sert, tiz, “tak”. Altındaki teller onu tıslatır. Ritmin **omurgası** odur.',k=dict(yak='sn'),ses=V(80,n=2,sn='x.x.x.x.')),
  T('**Hi-hat**: üst üste iki zil, “ts ts ts”. Zamanı ince ince **ölçer**, ötekiler onun üstüne oturur.',k=dict(yak='hh'),ses=V(80,n=2,hh=HH)),
  T('Üçü birlikte: ayak, el, zil. Resimde hangisi yanarsa o çalıyor.',k=dict(yak=''),ses=V(84,n=4,**ROCK))),
 dict(t='mzsec',h='Hangisi kayboldu?',tur=[
  dict(q='Önce tam takım, sonra biri **eksik**. Hangisi?',iki=[V(88,ad='tam',**ROCK),V(88,ad='eksik',hh=HH,kk='x...x...')],o=['Trampet','Bas davul','Hi-hat'],ex='Tak sesi gidince ritmin **omurgası** çöker.'),
  dict(q='Şimdi?',iki=[V(88,ad='tam',**ROCK),V(88,ad='eksik',hh=HH,sn='..x...x.')],o=['Bas davul','Trampet','Hi-hat'],ex='Ağırlık gitti: ritim **havada** kaldı.'),
  dict(q='Son.',iki=[V(88,ad='tam',**ROCK),V(88,ad='eksik',sn='..x...x.',kk='x...x...')],o=['Hi-hat','Trampet','Bas davul'],ex='Vuruşların **arası** boşaldı; ritim yavaşlamış gibi gelir ama aynı hızda.')]),
 A('Davulsuz davul',
  T('1977. Queen bir şarkı ister ki **bütün stadyum** çalabilsin, çalgısız. Çözüm: ayak, ayak, alkış. *We Will Rock You* boyunca davul yoktur.'.replace('*We Will Rock You*','“We Will Rock You”'),k=IZ(BUM,h=44),ses=V(81,n=4,**BUM)),
  T('Oku: **1**’de ayak, hemen ardındaki **ve**’de bir ayak daha, **2**’de alkış, sonra **sus**. Sessizlik de ritmin parçası.',o=Y(240,240,'ayak ayak ALKIŞ (sus)',22))),
 cal('Stadyum','Sol başparmak ayak, sağ başparmak alkış. Sustuğun yerde gerçekten **sus**.',BUM,81,ben=['kk','al'],n=4,need=0.75,ex='İki ses ve bir boşluk; yetmiş bin kişi aynı anda çalabiliyor.'),tag='Yap')

arka=D('arka','Neden 2 ve 4?',10,
 A('Alkış nereye gider?',
  T('Konserde alkış tutan iki tür seyirci vardır. Biri **1 ve 3**’te vurur: marş gibi, sert, yere bakan.',k=IZ(dict(al='x...x...',kk='x...x...'),h=44),ses=V(100,n=4,hh=HH,kk='x...x...',al='x...x...')),
  T('Öteki **2 ve 4**’te vurur: müzik bir anda **sallanır**. Rock, soul, funk, pop: hepsi bu ikinci alkışın üstüne kuruludur.',k=dict(v=dict(al='..x...x.',kk='x...x...')),ses=V(100,n=4,hh=HH,kk='x...x...',al='..x...x.')),
  T('Güçlü vuruş 1’dir ama trampet **2 ve 4**’e vurur. Bas iter, trampet geri çeker. Bu çekişmeye **backbeat** denir; ayağını oynatan odur.',yeni=1,k=IZ(ROCK),ses=V(92,n=4,**ROCK)),
  T('Tanıdık geldi mi? “Billie Jean”den “Back in Black”e kadar **binlerce** şarkının davulu bu üç satırdan ibaret.')),
 dict(t='mzsec',h='Alkış nerede?',tur=[
  dict(q='Alkış 1 ve 3’te mi, 2 ve 4’te mi? Önce **pes sesten** 1’i bul.',ses=V(104,n=4,bas=[36,41,43,36],hh=HH,kk='x...x...',al='..x...x.'),o=['2 ve 4’te','1 ve 3’te'],ex='Güm **sonra** alkış.'),
  dict(q='Bunda?',ses=V(96,n=4,bas=[36,41,43,36],hh=HH,kk='x...x...',al='x...x...'),o=['1 ve 3’te','2 ve 4’te'],ex='Alkış güm’le **aynı anda** iniyordu.')]),
 dict(t='mzyaz',h='Kulağınla yaz',b='Izgarada hi-hat hazır. Bas ve trampetin yerini **duyarak** bul.',v=ROCK,ac=['hh'],sub=2,bpm=84,ex='Bu ızgara davulcunun notası. Artık duyduğun ritmi kâğıda dökebiliyorsun.'),
 cal('İlk rock ritmin','Zil benden. Sen güm ve tak.',ROCK,84,n=4),
 cal('Ezberden','Izgara kapalı, tempo gerçek şarkı hızında.',ROCK,100,n=6,gizli=1,sus=[3,4],ex='Bu ritimle bir grupta çalmaya başlayabilirsin. Gerçekten: pek çok grup öyle başladı.'),tag='Yap')

ve=D('ve','Vuruşların arası',10,
 A('Bir ve iki ve',
  T('İki vuruşun **tam ortasında** bir yer daha var. Ona “**ve**” denir: bir **ve** iki **ve** üç **ve** dört **ve**. Hi-hat hepsini çalar.',k=IZ(dict(hh=HH,kk='x.x.x.x.'),h=44),ses=V(80,n=3,hh=HH,kk='x.x.x.x.')),
  T('Vuruşun üstü **yer**, “ve” ise **hava**. Zıplarken yere değdiğin an vuruş, en tepedeki an “ve”dir.',yeni=1,a=ob('daire',240,120,w=20,c='#d8433b',an='zipla'),z=ob('cizgi',120,190,x2=360,y2=190),y=Y(240,240,'yer: vuruş        hava: ve',18)),
  T('Reggae gitarı yalnız **havada** çalar. O tembel, yaylanan his bundan.',yeni=1,k=IZ(dict(al='.x.x.x.x',kk='....x...'),h=44),ses=V(76,n=4,hh='.x.x.x.x',kk='....x...',sn='....x...'))),
 cal('Yalnız havada','Bas davul vuruşlarda. Sen **ve**’lerde alkışla. Yere çekilmemek zor; bas davulun **arasına** gir.',dict(al='.x.x.x.x',kk='x.x.x.x.'),84,ben=['al'],n=4,need=0.7),
 A('Bir güm kaydır',
  T('Rock ritmini al, ikinci **güm**’ü biraz öne koy ya da bir tane ekle. Bütün karakter değişir. Davulcuların asıl oyunu **bas davulda**dır.',k=IZ(KAY),ses=[V(92,n=4,ad='düz',**ROCK),V(92,n=4,ad='kaydırılmış',**KAY)]),
  T('2’den sonraki “ve” ile 3 arka arkaya: **gü-güm**. Trampet hiç oynamadı; o çiviyle çakılı.',o=ob('halka',274,196,w=36,c='#e0301e'))),
 dict(t='mzyaz',h='Fazla güm nerede?',b='Zil ve trampet yazılı. **Üç** bas davul var; hangi kutularda?',v=dict(hh=HH,sn='..x...x.',kk='x...xx..'),ac=['hh','sn'],sub=2,bpm=84,ex='3’ün **hemen ardındaki** “ve”.'),
 dict(t='mzyaz',h='Bir tane daha',b='Yine üç güm var ama başka yerde.',v=dict(hh=HH,sn='..x...x.',kk='x..x..x.'),ac=['hh','sn'],sub=2,bpm=84,ex='Son güm trampetle **aynı anda** indi; onu duymak en zoruydu.'),
 cal('Kendi çeşitlemen','Gü-güm geliyor. Acele etme: iki güm arası, zilin **bir** tıkı kadar.',KAY,80,n=4,need=0.7),tag='Yap')

disko=D('disko','Disko: yere dört',8,
 A('Pist neden durmaz?',
  T('1970’ler, New York. Kulüpte kimse adımını şaşırmasın diye bas davul **her vuruşa** konur: güm güm güm güm. Adı “**four on the floor**”.',k=IZ(dict(kk='x.x.x.x.'),h=48),ses=V(116,n=4,kk='x.x.x.x.')),
  T('Trampet yerinde: 2 ve 4. Asıl sihir zilde: hi-hat yalnız **ve**’lerde ve **açık** çalınır. “Güm-**tss**, güm-**tss**.”',k=dict(v=DISKO),ses=V(116,n=4,**DISKO)),
  T('Yer ve hava sürekli yer değiştirir; beden aşağı inerken müzik yukarı çeker. **House** ve bugünkü dans müziği hâlâ aynı iskeletle yürür.',yeni=1,k=SET(acik=1),ses=V(124,n=4,**DISKO))),
 dict(t='mzsec',h='Rock mı, disko mu?',tur=[
  dict(q='Bas davulu say.',ses=V(112,n=4,**DISKO),o=['Disko: güm her vuruşta','Rock: güm 1 ve 3’te'],ex='Dört güm, aralarında tss.'),
  dict(q='Bu biraz daha hızlı. Hız seni yanıltmasın.',ses=V(126,n=4,**ROCK),o=['Rock: güm 1 ve 3’te','Disko: güm her vuruşta'],ex='Türü **hız** değil, güm’ün yeri belirler.'),
  dict(q='Zil kapalı, tss yok. Yine de?',ses=V(104,n=4,hh=HH,sn='..x...x.',kk='x.x.x.x.'),o=['Disko: güm her vuruşta','Rock: güm 1 ve 3’te'],ex='“Stayin’ Alive” da böyledir ve dakikada yaklaşık **103** vuruştur: kalp masajında öğretilen hız.')]),
 dict(t='mzyaz',h='Pisti yaz',b='Üç satırın üçü de boş. Önce **bas**, sonra trampet, en son zil.',v=DISKO,ac=[],sub=2,bpm=104),
 cal('Güm-tss','Bu kez ayak ve **zil** sende. İki başparmak sırayla: yer, hava, yer, hava.',DISKO,100,ben=['kk','oh'],n=4,need=0.7,ex='Gerçek davulda bu, sağ ayak ile sağ elin konuşmasıdır.'),tag='Yap')

onalti=D('onalti','Dörde bölünce',9,
 A('Vuruşun içi',
  T('Bir vuruşu ikiye böldük. Dörde de bölünür: **onaltılık**. “Ta-ka-di-mi” diye say; dört hece, bir vuruş.',k=IZ(dict(hh='xxxx',kk='x...'),sub=4,w=70,h=48),ses=V(76,sub=4,n=6,hh='xxxx',kk='x...')),
  T('Bölünme **hız değildir**. Nabız aynı yerde durur, yalnız araya daha çok ses girer. Ayağın hâlâ yavaş vurur.',ses=[V(80,n=2,ad='ikiye',hh=HH,kk='x.x.x.x.'),V(80,sub=4,n=2,ad='dörde',hh='x'*16,kk='x...x...x...x...')])),
 dict(t='mzsec',h='Kaça bölünmüş?',tur=[
  dict(q='Güm’ler vuruş. Zil **bir güm’de** kaç kez çalıyor?',ses=V(72,sub=4,n=2,hh='x'*16,kk='x...x...x...x...'),o=['Dört','İki','Üç'],ex='Ta-ka-di-mi.'),
  dict(q='Dikkat, tempo hızlı.',ses=V(120,n=4,hh=HH,kk='x.x.x.x.'),o=['İki','Dört','Üç'],ex='Zil hızlı geldi ama güm’ler de hızlıydı. Bölünme **orandır**.'),
  dict(q='Bu biraz değişik.',ses=V(84,sub=3,n=2,hh='x'*12,kk='x..x..x..x..'),o=['Üç','İki','Dört'],ex='**Üçe** bölünmüş: yuvarlanan bir his. Sıradaki dersin konusu.')]),
 A('Altı saniyelik hazine',
  T('1969. The Winstons bir plağın **arka yüzüne** aceleyle bir parça doldurur. Ortasında davulcu **Gregory Coleman** dört ölçü tek başına kalır.',k=SET(),ses=V(136,sub=4,n=4,**FUNK)),
  T('Yaklaşık altı saniye. Yıllar sonra biri onu örnekleyiciye alır, ardından herkes. **Amen break** binlerce kayıtta kullanılır; hip hop’tan jungle’a türler ondan doğar.',yeni=1,k=IZ(FUNK,sub=4,w=24),ses=[V(136,sub=4,n=4,ad='gerçek hız',**FUNK),V(84,sub=4,n=2,ad='yavaş',**FUNK)]),
  T('Dinle: trampet yalnız 2 ve 4’te değil, **aralara da** dokunuyor. Hafif vurulan bu seslere **hayalet nota** denir. Coleman bundan tek kuruş telif almadı.')),
 dict(t='mzyaz',h='Hayaletleri yakala',b='Yarım ölçü, sekiz kutu, yavaş. Ana tak yazılı; **hafif** vuruşlar nerede?',v=dict(hh='x.x.x.x.',sn='....x...',gh='.......x',kk='x.x.....'),ac=['hh','sn','kk'],sub=4,bpm=60,ex='Hafif ses, ritmin **yağı**: fark edilmez ama çıkarınca makine gıcırdar.'),
 cal('Funk’a giriş','Bas davul onaltılıkta kayıyor. Yavaş ve **gevşek** çal.',dict(hh='x.x.x.x.x.x.x.x.',sn='....x.......x...',kk='x..x....x.x.....'),66,sub=4,n=4,need=0.7),tag='Yap')

salla=D('salla','Yuvarlanan ritim',8,
 A('Düz mü, sallanan mı?',
  T('Aynı notalar, iki his. **Düz** ritimde vuruş ikiye **eşit** bölünür. **Shuffle**’da üçe bölünür ve ortadaki **susar**: “daa-da, daa-da”. At koşusu gibi.',k=IZ(dict(hh='x.xx.xx.xx.x'),sub=3,w=32,h=48),ses=[V(100,n=4,ad='düz',**ROCK),V(100,sub=3,n=4,ad='shuffle',**SHUF)]),
  T('Blues, caz ve rock’n’roll bu yalpalama ile yürür. Nota kâğıdında **tam yazılamaz**; kulaktan kulağa geçer.',ses=V(120,sub=3,n=4,bas=[36,36,41,36],**SHUF))),
 dict(t='mzsec',h='Düz mü, shuffle mı?',tur=[
  dict(q='Zile kulak ver.',ses=V(108,sub=3,n=4,**SHUF),o=['Shuffle','Düz'],ex='Daa-da, daa-da.'),
  dict(q='Peki bu?',ses=V(108,n=4,**KAY),o=['Düz','Shuffle'],ex='Tıkların arası **eşitti**; kayan yalnız bas davuldu.'),
  dict(q='Bir de yavaş olanı.',ses=V(72,sub=3,n=3,**SHUF),o=['Shuffle','Düz'],ex='Yavaşlayınca yalpalama daha da belirginleşir.')]),
 A('Yarı hız yanılsaması',
  T('Şarkı coşmuşken bir an her şey **ağırlaşır**. Tempo değişmedi. Davulcu trampeti 2 ve 4’ten alıp yalnız **3**’e koydu. Buna **half-time** denir.',k=IZ(YARIM),ses=[V(140,n=4,ad='normal',**ROCK),V(140,n=4,ad='half-time',**YARIM)]),
  T('Trap ve dubstep’in o kocaman, ağır hissi budur: gerçekte **140 BPM**, ama başın yarısında sallanır.',y=Y(240,240,'tak seyrekleşince dünya yavaşlar',18))),
 cal('Shuffle çal','Üçlü sayılıyor ama sen yalnız güm ve tak’sın. Zilin **yalpasına** yaslan.',SHUF,92,sub=3,n=4),
 cal('Ağır çekim','Tempo hızlı, hareketin az. **Beklemek** burada çalmaktan zor.',YARIM,132,n=6,need=0.75,ex='Az vuruş, çok ağırlık. İyi davulcu neyi **çalmayacağını** bilir.'),tag='Yap')

final=D('final','Şarkıyı taşı',10,
 A('Geçiş ve dönüş',
  T('Aynı ritim sekiz ölçü dönerse uyutur. Davulcu bölüm sonunda onu **kırar**: trampetten tomlara yuvarlanır. Buna **fill** ya da atak denir.',k=IZ(FILL,sub=4,w=24,y=80),ses=V(92,sub=4,n=1,**FILL)),
  T('Fill’in tek kuralı var: yeni ölçünün **1**’ine tam zamanında in ve orada **crash** ziline vur. Bütün gerilim o an boşalır.',yeni=1,k=SET(yak='cr',ad=1),ses=V(92,sub=4,n=2,hh='x.x.x.x.........x.x.x.x.x.x.x.x.',sn='....x...xxxx........x.......x...',to='............xxxx................',kk='x...............x.......x.......',cr='................x...............')),
  T('Acemiler fill’de heyecanlanıp **hızlanır** ve 1’e erken düşer. Ellerin koşarken ayağın yavaşça saymaya **devam etsin**.',yeni=1,k=kisi(240,240,s=1.1),b=ob('balon',240,72,t='1 … 2 … 3 … 4 …'))),
 cal('Yuvarlan ve in','İki vuruş ritim, iki vuruş **yuvarlanma**, sonra yeniden 1. Trampet sende.',dict(hh='x.x.x.x.........',sn='....x...x.x.x.x.',kk='x...............'),76,sub=4,ben=['kk','sn'],n=4,need=0.7),
 cal('İçindeki saat, yeniden','İlk derste yaptığın sınav ama daha zoru: sekiz ölçü, ortada **üç ölçü** sessizlik.',ROCK,92,n=8,sus=[3,6],gizli=1,need=0.65,ex='Müzik susunca da taşıyabiliyorsan, müziği taşıyan artık **sensin**.'),
 dict(t='mzsec',h='Sokakta duyduğun',tur=[
  dict(q='Kapıdan geçerken duydun. Ne çalıyor?',ses=V(122,n=4,bas=[33,33,41,43],**DISKO),o=['Disko ya da house','Shuffle','Half-time'],ex='Yere dört, havada tss.'),
  dict(q='Bir barın önündesin.',ses=V(112,sub=3,n=4,bas=[36,41,36,43],**SHUF),o=['Blues shuffle’ı','Düz rock','Disko'],ex='Yalpalayan zil.'),
  dict(q='Yandaki arabadan.',ses=V(140,n=4,bas=[29,29,32,27],**YARIM),o=['Half-time: ağır ama tempo hızlı','Düz rock','Disko'],ex='Tak ölçüde **bir** kez, 3’te.'),
  dict(q='Sonuncusu.',ses=V(98,sub=4,n=2,bas=[33,33],**FUNK),o=['Funk: hayalet notalar','Half-time','Blues shuffle’ı'],ex='Onaltılık bölünme ve aralara dokunan trampet.')]),tag='Yap')

yaz(ID,[('Nabız','İç saat ve ölçünün kapısı',[nabiz,bir]),('Üç ses','Davul seti ve backbeat',[ses,arka]),('Aralar','“Ve”ler, kayan güm, disko',[ve,disko]),('Derinlik','Onaltılık, shuffle, half-time',[onalti,salla]),('Sahne','Atak ve taşımak',[final])],
 sub='Müziğin 1’ini bul, ritmi kulağınla ızgaraya yaz, çal ve kaç milisaniye saptığını gör. Rock’tan diskoya, Amen break’ten half-time’a.',
 review=[dict(k='1 nerede?',v='Pes sesin girdiği, bir şeyin değiştiği vuruş. Ölçünün kapısı.'),dict(k='Backbeat',v='Trampet 2 ve 4’te. Bas iter, trampet geri çeker.'),dict(k='Ve',v='İki vuruşun tam ortası: hava. Disko zili ve reggae gitarı orada çalar.'),dict(k='Four on the floor',v='Bas davul her vuruşta: disko, house.'),dict(k='Shuffle',v='Vuruş üçe bölünür, ortadaki susar: daa-da.'),dict(k='Half-time',v='Tempo aynı, trampet yalnız 3’te: her şey ağırlaşır.'),dict(k='Fill',v='Bölüm sonunda ritmi kıran yuvarlanma; 1’de crash ile biter.')])
