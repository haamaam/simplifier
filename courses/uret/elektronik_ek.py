"""Elektronik müzik ve DJ'lik: derinleştirme dersleri (elektronik-dj.py kullanır)."""
from ortak import *
F=FF('djm-')
GEC=dict(zf=ob('fon',240,145,z=-9,c='#3a2f55'),zz=ob('zemin',240,238,z=-8,c='#241c38'))
SOK=dict(zf=ob('fon',240,145,z=-9,c='#dcebf5'),zz=ob('zemin',240,238,z=-8,c='#b8a888'))
def TS(m,ses,/,t=None,i=None,**a):   # beat with a named sound
  r=T(m,yeni=1,ses=ses,**a)
  if t:r['t']=t
  if i:r['i']=i
  return r
def qs(b,ses,a,o,ex,no=('','','')): return dict(q3(b,a,o,ex,no),ses=ses)
PL=lambda c='#e8752c',h=2:dict(a=ob('djplak',240,125,w=80,c=c,hiz=h))
AD=lambda **v:ob('djadimlar',240,120,v=v,h=44,ak=1)

# ───────── kökler
kokler=D('kokler','Elektriğin ilk şarkıları',10,
 A('Dokunmadan çalınan çalgı',
  F('1920’ler, Leningrad. Fizikçi **Lev Termen** iki antenli bir kutu yaptı: bir elin havada **perdeyi**, ötekisi gürlüğü değiştiriyor. Hiçbir yere dokunmuyorsun. Çalgının adı kendi adından: **theremin**.','theremin'),
  TS('Dinle: nota **basamaklarla** değil, kayarak geliyor. Çalan elin titremesi bile duyuluyor. Eski uzay filmlerinin “uuuu” sesi bu çalgıdan ya da onun taklidinden.','dktheremin',a=ob('djdalga',240,120,d='sine',w=360,n=5,h=40,akar=1,c='#8a5fd0'))),
 B('zaman','Bant, kablo, ardışık notalar',
  ZZ('1948','Paris radyosunda **Pierre Schaeffer** tren seslerini plağa kaydetti, kesti, tersten çaldı. Müzik artık **kaydedilmiş sesten** de yapılabiliyordu. Bugünkü örneklemenin dedesi.',**SOK,a=ob('tren',240,232,s=1.6)),
  ZZ('1963','Londra, BBC. **Delia Derbyshire** bir dizi müziğini tek tek kaydedilmiş notaları bant parçalarıyla **makasla ve yapıştırıcıyla** ekleyerek kurdu: “Doctor Who”. Tek synthesizer yoktu; adı yıllarca jenerikte yazmadı.',a=ob('kutu',240,130,w=340,h=36,t='',c='#5a3a24'),**{f'k{i}':ob('cizgi',110+i*52,112,x2=104+i*52,y2=148,w=3,c='#f4efe4') for i in range(6)}),
  F('**Wendy Carlos** Bach’ı Moog synthesizer ile çaldı; “Switched-On Bach” bir milyondan çok sattı. Makine artık laboratuvardan çıkıp **oturma odasına** girmişti.','wendy','1968'),
  F('**Donna Summer** ve Giorgio Moroder: “I Feel Love”. Bas davuldan ezgiye her şey **synthesizer**, bir tek ses insan. Brian Eno stüdyoya koşup demiş ki: “Geleceğin sesini duydum.”','summer','1977')),
 A('Ardışık notalar',
  TS('“I Feel Love”ın kalbi bir **sequencer**: sıraya dizilmiş notaları durmadan, aynı kusursuzlukla döndüren kutu. İnsan eli böyle çalamaz; ayak da böyle duramaz. (Bu, ona benzer bir döngü.)','dksira',a=AD(kk='x...x...x...x...')),
  F('**Giorgio Moroder**, Münih’te çalışan İtalyan bir plakçı. Disko, rock ve makine onun stüdyosunda buluştu. House da tekno da bu kapıdan geçti; yıllar sonra Daft Punk ona bir şarkı ayırdı.','moroder')),
 fms('Kim, neyi, nasıl?','Dört öncü, üç yol. Sesi **nereden** aldılar?',[('b','Banttan, makasla'),('d','Devreden, düğmeyle'),('h','Havadan, elle')],
  ('👐','Antenin çevresinde dolaşan el','h','**Theremin**: dokunmadan çalınan ilk elektronik çalgı.','Termen’in kutusu.'),
  ('✂️','Tek tek kaydedilip eklenen notalar','b','Delia Derbyshire, 1963.','Dizi müziği.'),
  ('🔌','Kablolarla kurulan Bach','d','Wendy Carlos’un **Moog**’u.','Bir milyon satan plak.'),
  ('🚂','Tersten çalınan tren','b','Schaeffer, 1948. Adına “somut müzik” dedi.','Paris radyosu.'),
  ('🔁','Hiç şaşmayan ardışık notalar','d','Moroder’in **sequencer**’ı.','Geleceğin sesi.')),
 tani('Yeni çalgı, eski itiraz',
  q3('1968’de bazı eleştirmenler “makineyle Bach **olmaz**” dedi. Aynı itiraz daha önce hangi çalgı için yapılmıştı?',dict(a=ob('porte',240,100,n='D5:1 G4:1 A4:1 B4:1',w=360)),['Piyano, klavsencilerce','Davul, dansçılarca','Hiçbiri için'],'Her yeni çalgı önce **sahte** bulunur, sonra klasik olur. Bugünkü yapay zekâ tartışması da benzer sorular soruyor; cevabı henüz yok.',['','Davul zaten en eskilerden.','Sakson, elektrogitar, pikap… hepsi için.']),
  q3('Sequencer notayı insandan **düzgün** çalıyor. O zaman insanın işi ne?',dict(a=AD(kk='x...x...x...x...')),['Neyin döneceğini ve ne zaman değişeceğini seçmek','Makineden hızlı çalmak','Makineyi temizlemek'],'Moroder’in dehası parmakta değil **karardaydı**: basın yanına yalnız bir ses, yalnız bir davul koydu.',['','Bu yarışı kaybettik.','O da gerekli, ama şarkı yapmaz.'])),tag='Öğren')

# ───────── bas
bas=D('bas','Bas yazmak',10,
 A('Davulun boş bıraktığı yer',
  TS('Bas davul vururken bas da çalarsa ikisi birbirini **boğar**. En kolay çözüm: bas, davulun **aralarına** girsin. Güm–bas–güm–bas: dizin kendiliğinden kalkar.','djhouse',a=ob('djadimlar',240,120,v=dict(kk='x...x...x...x...',bs='..x..x....x..x..'),h=52,ak=1,t='basın yeri: davulun araları')),
  T('Hangi nota? Parçanın **kökünden** (ev notası) başla. Kök, beşinci, bir de yedinci: üç perde bir parçaya yeter. Çok nota koyan bas, dans ettirmez; **anlatır**.',yeni=1,a=ob('klavye',240,80,lo='A3',hi='A4',w=420,h=120,ad=1,yak='A3 A4',yak2='E4 G4')),
  T('Sonra **boşluk**. Dört vuruşun birinde hiçbir şey çalma. Salon o boşluğa düşer ve bir sonraki basla kalkar.',yeni=1,a=yazi(240,130,'●  ● ●    ●        ',50,'#6a4fb0'),b=yazi(350,200,'burası',20,OR))),
 dict(t='djbas',h='Bası kulaktan yaz',tur=[
  dict(tip='kopya',b='Hedefi dinle: **tek perde**, yalnız yerleri önemli. Koyu sütunlarda davul var; bas oralara girmiyor.',nota=[['Sol',43],['Mi',40],['La',33]],h=[-1,-1,2,-1,-1,-1,2,-1,-1,-1,2,-1,-1,-1,2,-1],bpm=122,ex='Dört nota, hep **tam ortada**. House’un ilk ve en sağlam bası bu; binlerce plakta var.'),
  dict(tip='kopya',b='Bu kez iki yerde perde **yukarı** çıkıyor.',nota=[['İnce La',45],['Sol',43],['Mi',40],['La',33]],h=[-1,-1,3,-1,-1,3,-1,0,-1,-1,3,-1,-1,1,-1,-1],bpm=122,ex='Kök ağır basar, ince olan **göz kırpar**. İki perde arasındaki o sıçrama basın dansı.'),
  dict(tip='serbest',kok=3,b='Şimdi **senin** basın. Çal açıkken kutuları değiştir; alttaki liste yol gösterir.',nota=[['İnce La',45],['Sol',43],['Mi',40],['La',33]],bpm=124,ex='Bu kuralları bildiğine göre artık **bozabilirsin**. Ama önce birini boz, hepsini değil.')]),
 B('kartlar','Üç bas kişiliği',
  TS('Yuvarlak, uzun, gövdeyi titretir; küçük hoparlörde **hiç** duyulmaz. Telefonda kaybolan parçanın suçlusu.','djsin',t='Alt bas',i='sinüs',a=ob('djdalga',240,120,d='sine',w=340,h=44)),
  TS('303’ün cıvıldayan bası: filtre açılıp kapanırken **konuşur**. Bas hem ezgi hem ritimdir.','djacid',t='Acid',i='testere + filtre',a=ob('djdalga',240,120,d='saw',w=360,n=5,h=40,akar=1,c='#c9b400')),
  TS('Hızlı davulun altında, **yarı hızda** ağır ağır yürüyen, hırlayan bas. Drum and bass’ın adındaki bass.','djdnb',t='Hırlayan',i='yarı hız',a=AD(kk='x.........x.....',sn='....x..x.x..x..x'))),
 tani('Neden dans ettirmiyor?',
  q3('Bas yazdın: on altı kutunun **on dördü** dolu. Kulağa meşgul, ayağa ölü geliyor. İlk ameliyat?',dict(a=yazi(240,140,'●●●●●●●●●●●●●●',34,'#6a4fb0')),['Yarısını sil','Sesini aç','Hızlandır'],'Bası dinleyen kulak değil **kalça**. Hareket iki nota arasında olur; orada boşluk bırak.',['','Daha gür bir kalabalık.','Daha hızlı bir kalabalık.']),
  q3('Parçan kulaklıkta harika, telefonun hoparlöründe bas **yok**. Herkes telefondan dinliyor.',dict(a=ob('djdalga',240,120,d='sine',w=340,h=44)),['Basa biraz üst tını eklerim','Bası iki kat açarım','“Hoparlör alın” yazarım'],'Telefon 200 hertzin altını veremez. Basın **üst tınıları** duyulursa beyin altını kendi tamamlar; buna kayıp temel denir.',['','Telefon yine veremez, kulaklık patlar.','Haklısın ama yalnız kalırsın.'])),tag='Yap')

# ───────── dilimleme
ornek=D('ornek','Dilimle, yeniden diz',10,
 A('Dört ölçülük hazine',
  T('1969’da **The Winstons** bir plağın arka yüzüne kısa bir davul solosu koydu: altı saniye. “Amen break”. Yirmi yıl sonra gençler onu örnekledi, hızlandırdı, dilimledi. Bugün **binlerce** parçada aynı altı saniye var.',a=ob('djplak',240,130,w=90,c='#c9a24a')),
  T('Davulcu **Gregory Coleman** bundan tek kuruş almadı, evsiz öldü. 2015’te bir hayranın kampanyası grubun solistine bir miktar para ulaştırdı. Örneklemenin en güzel ve en acı hikâyesi aynı.',yeni=1,**SOK,a=kisi(240,238,c='#6a5a4a',yuz='uzgun',sapka='kasket')),
  F('**MPC**, 1988: sesi on altı lastik pede dağıtan kutu. Parmakla çalınır. Roger Linn tasarladı; hip-hop’un “hafif geç kalan” sallantısı bu kutunun **swing** ayarından doğdu.','mpc60')),
 dict(t='djdilim',h='Break’i onar',tur=[
  dict(b='Bir davul kaydı sekiz dilime bölünmüş ve **karışmış**. Asıl kaydı dinle, dilimleri yer değiştirerek geri getir.',sira='DBEBDBEB',bas='EBBDBDBE',bpm=84,ex='Güm–tıs–**çat**–tıs. Trampetler 3 ve 7. dilimde: kaydın kemiği. Onları bulunca gerisi oturdu.'),
  dict(b='Bu kez gerçek bir break gibi: ikinci yarıda bas davul **öne kayıyor**.',sira='ABCBBDCF',bas='CBADBBFC',bpm=88,ex='Bas davul altıncı dilimde, trampetten hemen **önce**: “Amen”in ve funk’ın itişi oradan gelir.')]),
 B('kartlar','Aynı dilim, dört yeni hayat',
  TS('Olduğu gibi döndür. **Break**: hip-hop’un ilk yılları.','djbreak',t='Döngü',i='108 BPM',a=ob('djplak',240,125,w=80,hiz=3)),
  TS('Hızlandır, kes, yeniden sırala. **Jungle** ve drum and bass: Londra, 90’lar.','djdnb2',t='Hızlandır',i='176 BPM',a=ob('djplak',240,125,w=80,hiz=7,c='#2f7d43')),
  ZZ('Yavaşlat','Eski bir plaktan bir **akor** al, bir perde kalınlaştır, yavaşlat. Tozlu, sıcak: **lo-fi** ders çalışma listelerinin sesi.',i='lo-fi',a=ob('djplak',240,125,w=80,hiz=1,c='#b87642')),
  ZZ('Kendin kaydet','Kapı gıcırtısı, metro anonsu, annenin kahkahası. Telefonla kaydet, bir **pede** koy. Kimseden izin gerekmez; anneden başka.',i='senin sesin',**SOK,a=kisi(150,238,kad=1,sac='#b8b8bc',c='#8a5a6a'),b=ob('kutu',320,170,w=60,h=110,t='● REC',c='#23262d',tc='#ff8a7a',z1=15))),
 tani('Kimin sesi?',
  q3('Sevdiğin bir şarkının **iki saniyesini** aldın, parçanın omurgası yaptın, yayımlayacaksın.',dict(a=ob('djplak',150,120,w=60),b=ok(220,120,270,120),c=kt(360,120,'senin parçan',170,70,'#dcefdf',z1=20)),['İki ayrı izin gerekir','İki saniye serbest','Adını yazmak yeter'],'Bir izin **besteden**, bir izin **kayıttan**. İkisi çoğu kez ayrı kişilerdedir. Çözüm: kendin çal ya da “telifsiz” örnek paketi kullan.',['','Kısa olması yetmez.','Nezaket, izin değildir.']),
  q3('Örneği o kadar değiştirdin ki kendin bile **tanıyamıyorsun**.',dict(a=ob('djdalga',240,120,d='saw',w=340,n=6,h=40,akar=1)),['Yine de izin konusu sürer','Artık tümüyle benim','Kimse anlamaz, sorun yok'],'Ülkeye ve duruma göre değişir; mahkemeler farklı karar verdi. Yayımlayacaksan **sor** ya da kendi kaydını kullan.',['','Kanun kulağına sormuyor.','Yazılımlar tanıyor.'])),tag='Yap')

# ───────── miks
miks=D('miks','Herkese bir yer',10,
 A('Kalından inceye',
  T('Her ses bir **frekans** kuşağında yaşar. Frekans, saniyedeki titreşim: 50 hertz göğüste, 1.000 hertz konuşmada, 10.000 hertz ziller. İki ses aynı kuşaktaysa **kavga** eder.',a=kt(80,130,'50 Hz\ngöğüs',120,90,'#f2ddd8',z1=20),b=kt(240,130,'1.000 Hz\nkonuşma',150,90,'#fff1cc',z1=20),c=kt(400,130,'10.000 Hz\nziller',130,90,'#dfe6f2',z1=20)),
  T('Karıştırmaya **miks** denir. Üç aracı var: **gürlük** (kim önde?), **altını kesmek** (kim kalabalık yapıyor?), **uzaklık** (kim arkada?). Gerisi bunların inceliği.',yeni=1,a=kt(90,130,'gürlük',130,80,'#dcefdf',z1=24),b=kt(240,130,'alt kes',130,80,'#dcefdf',z1=24),c=kt(390,130,'uzaklık',130,80,'#dcefdf',z1=24)),
  T('Bir de sınır: hepsinin toplamı dijital **tavana** değerse ses yırtılır. Bir şeyi öne almak için önce ötekileri **kıs**. Usta mikser düğmeyi açmaktan çok kapatır.',yeni=1,a=ob('cubuk',150,220,h=170,w=60,t='toplam',d='patladı',c='#c8372d'),b=ob('cubuk',330,220,h=110,w=60,t='toplam',d='yer var',c='#4f9a5a'),c=ob('cizgi',60,66,x2=430,y2=66,w=3,c=K,dash=1))),
 dict(t='djmiks',h='Mikserin başındasın',tur=[
  dict(kes=0,b='Vokal **kayboluyor**, vuruş cılız. “Çal”a bas, dört sürgüyü ayarla: vokal akorların önünde, bas davul sağlam, toplam kırmızıya değmesin.',bas=[4,9,8,5],ex='Vokali açmak yerine akorları **kıstın**; yer açıldı. Dinleyen, kısılan akoru özlemez, vokali yeni duymuş gibi olur.'),
  dict(kes=1,b='Şimdi “**altı kes**” düğmesi de var: o sesin 300 hertz altını siler. Alt kat yalnız **iki** sese ait olsun.',bas=[7,7,7,7],ex='Akorların altını kesince **bas** birden netleşti. Kesilen şeyi tek başına dinlersen incelmiş gelir; birlikte dinlersen **temizlik** gelir.')]),
 B('kartlar','Uzaklık ve nefes',
  TS('**Yankı** (delay): ses bir süre sonra geri döner. Süreyi vuruşa uydur: 120 BPM’de bir vuruş **yarım saniye**. O zaman yankı da ritim çalar.','dkyanki',t='Yankı',i='tekrar',a=ob('daire',100,130,w=34,c='#e8752c'),b=ob('daire',200,130,w=26,c='#ec9a66'),c=ob('daire',285,130,w=18,c='#f0ba98'),d=ob('daire',355,130,w=11,c='#f4d5c0')),
  TS('**Oda** (reverb): binlerce küçük yankı üst üste. Banyo, kilise, stadyum. Çok oda = uzak. Vokale az, arkadaki akora çok.','dkoda',t='Oda',i='mesafe',a=ob('kutu',240,130,w=320,h=180,t='',c='#e9e2f2'),b=ob('kutu',240,130,w=200,h=110,t='',c='#d3c6e6'),c=ob('daire',240,130,w=22,c='#8a5fd0')),
  TS('**Pompa** (sidechain): bas davul her vurduğunda akorlar bir an kısılır. Hem yer açılır hem müzik **nefes alır**. Elektronik müziğin gizli imzası.','dkpompa',t='Pompa',i='nefes',a=AD(kk='x...x...x...x...')),
  TS('Aynı akor, pompasız. Duydun mu? Güzel, ama **kıpırdamıyor**.','dkpompasiz',t='Pompasız',i='karşılaştır',a=AD(kk='x...x...x...x...'))),
 tani('Hangi araç?',
  qs('Dinle: bir trampet, bir nota. Bu ses **uzaktan** mı, yakından mı?','dkoda',dict(a=ob('daire',240,130,w=22,c='#8a5fd0')),['Uzaktan: odası çok','Yakından: kuru'],'Kuru ses kulağının dibinde, odalı ses **salonun ucunda**. Uzaklık bir düğmedir.',['','Bir önceki kartla karşılaştır.']),
  qs('Ya bu?','dkduz',dict(a=ob('daire',240,130,w=60,c='#e8752c')),['Yakından: kuru','Uzaktan: odası çok'],'Hiç oda yok: sanki dolapta kaydedilmiş. Vokali böyle bırakırsan dinleyenin **kulağına** söyler.',['','Yankı duydun mu?']),
  q3('Miksini gece ikide, yüksek seste bitirdin; muhteşem. Sabah dinledin: **berbat**. Ders?',dict(**GEC,a=kisi(150,238,c='#c8773a',yuz='uzgun'),b=ob('saat',330,110,s=1.4,n=2)),['Kısık seste ve ertesi gün karar ver','Daha pahalı kulaklık al','Geceleri daha yüksek dinle'],'Yüksek ses her şeyi güzel gösterir ve kulak **yorulunca** tizi duymaz olur. Usta, konuşma seviyesinde miksler.',['','Kulaklık da aynı kulakta.','Yarın daha da kötü olur.'])),tag='Yap')

# ───────── düzen
duzen=D('duzen','Döngüden parçaya',9,
 A('Sekiz ölçülük hapis',
  T('Harika bir döngün var. Sekiz ölçü, dönüp duruyor, sen de dönüyorsun. Dört saat sonra hâlâ sekiz ölçü. Üreticilerin çoğu burada **ölür**.',**GEC,a=kisi(130,238,c='#c8773a',yuz='uzgun',t='sen',tc='#fff'),b=ob('djplak',330,130,w=70,hiz=3)),
  T('Çıkış kapısı **çıkarmaktır**. Bütün katmanları açık döngüyü al, sekiz kez yan yana kopyala. Şimdi baştan **sil**: başta yalnız davul kalsın, ikincide bas gelsin…',yeni=1,**{f'k{j}{i}':ob('kutu',90+i*42,60+j*34,w=38,h=28,t='',c=c if i>=j or i==7 and j==0 else '#e4dac8') for j,c in enumerate(['#d8433b','#6a4fb0','#2f76a8','#e0a030']) for i in range(8)}),
  T('Yolun ortasında bir **boşluk** (break): davul ve bas susar, akorlar kalır. Salon nefesini tutar. Sonra hepsi birden: **düşüş** (drop). Bütün gece bu iki an için gelinir.',yeni=1,a=ob('cizgi',40,200,x2=170,y2=120,w=7,c='#2f76a8'),b=ob('cizgi',170,120,x2=250,y2=190,w=7,c='#8a919e'),c=ob('cizgi',250,190,x2=262,y2=60,w=7,c='#c8372d'),d=ob('cizgi',262,60,x2=380,y2=60,w=7,c='#c8372d'),e=ob('cizgi',380,60,x2=440,y2=200,w=7,c='#2f76a8'),f=yazi(210,232,'boşluk',18),g=yazi(320,40,'düşüş',18,K))),
 dict(t='djduzen',h='Sekiz blokta bir gece',b='Kutulara dokunarak katmanları aç, kapat. Her blok bir ölçü çalar; gerçekte **sekiz ölçüdür**. Alttaki altı madde dolunca parça bitti.',ex='Bu iskelet dans müziğinin **yarısından çoğu**. Dinlediğin sıradaki parçada say: boşluk kaçıncı dakikada, düşüş kaçıncıda?'),
 tani('Düşüş neden vurmuyor?',
  q3('Boşluktan sonra her şey geri geldi ama salon **kıpırdamadı**. En olası neden?',dict(a=ob('cizgi',60,150,x2=230,y2=140,w=7,c='#8a919e'),b=ob('cizgi',230,140,x2=420,y2=120,w=7,c='#c8372d')),['Boşluk yeterince boş değildi','Düşüş yeterince gür değildi','Parça çok kısaydı'],'Yükseklik **karşıtlıktır**. Boşlukta bası ve davulu gerçekten kes; hatta son vuruşta her şeyi bir an **sustur**.',['','Gürlüğü zaten tavanda.','Üç dakikada da olur.']),
  q3('Parça yedi dakika. Radyo üç dakika istiyor. İlk **neyi** atarsın?',dict(a=kt(80,140,'giriş\n1 dk',110,80,'#dfe6f2',z1=18),b=kt(240,140,'gövde\n5 dk',150,80,'#fff1cc',z1=18),c=kt(400,140,'çıkış\n1 dk',110,80,'#dfe6f2',z1=18)),['Girişi ve çıkışı: onlar DJ için','Boşluğu ve düşüşü','Hızlandırırım'],'Uzun davullu başlangıç DJ’in **kapısıydı**; evdeki dinleyiciye gerekmez. O yüzden aynı parçanın “radio edit” ve “extended” hâli olur.',['','Şarkının kalbi gider.','Tuhaf bir çizgi film sesi.'])),tag='Yap')

# ───────── dub ve remix
dub=D('dub','Mikser bir çalgıdır',9,
 A('Kingston, arka yüz',
  F('1970’ler, Jamaika. Elektronik tamircisi **King Tubby** ve yapımcı **Lee “Scratch” Perry** (resimde) bitmiş şarkının vokalini siliyor, davula **yankı** veriyor, bası açıyordu. Plağın arka yüzüne basıldı; adı **dub**.','lee'),
  TS('Dinle: trampet bir kez vuruyor, yankısı **ritmin parçası** oluyor. Yeni nota yok; yalnız mikserdeki eller var. İlk kez mikser **çalgı** sayıldı.','dkdub',a=ob('daire',90,130,w=36,c='#2f7d43'),b=ob('daire',190,130,w=28,c='#c9b400'),c=ob('daire',275,130,w=20,c='#c8372d'),d=ob('daire',345,130,w=13,c='#8a919e')),
  T('New York’ta diskocular fikri aldı: **Tom Moulton** ve **Larry Levan** şarkıları dans için uzattı, davulu tek başına bıraktı. Uzun hâle geniş oluklu bir plak gerekti: **12 inçlik single**. Remix böyle iş kolu oldu.',yeni=1,a=ob('djplak',130,130,w=50,t='7 inç: 3 dk'),b=ob('djplak',340,125,w=85,c='#c9a24a',t='12 inç: 8 dk'))),
 B('kartlar','DJ’in el numaraları',
  TS('**Kesme**: cümle bitti, ötekine **pat** diye geç. Hip-hop’un doğal geçişi. Bir hata kaldırmaz: tam “bir”de.','dkkesme',t='Kes',i='bir’de',a=kt(130,130,'A',150,80,'#f2ddd8',z1=40),b=kt(350,130,'B',150,80,'#dfe6f2',z1=40),c=ob('cizgi',240,60,x2=240,y2=200,w=5,c=K)),
  TS('**Yankıyla çık**: son vuruşa yankı ver, A’yı kapat. Yankı sönerken B başlar. Hızları **uymayan** iki parça için kurtarıcı.','dkyankili',t='Yankıyla çık',i='hız uymuyorsa',a=ob('daire',110,130,w=34,c='#e8752c'),b=ob('daire',200,130,w=24,c='#ec9a66'),c=ob('daire',270,130,w=15,c='#f0ba98'),d=kt(380,130,'B',100,80,'#dfe6f2',z1=36)),
  TS('**Döngü daralt**: dört vuruş, iki, bir, yarım… makineli tüfek gibi hızlanır, sonra düşüş. Gecede **bir** kez.','dkdongu',t='Döngüyü daralt',i='gerilim',a=kt(90,130,'4',120,70,'#fff1cc',z1=30),b=kt(205,130,'2',80,70,'#fde0a8',z1=28),c=kt(285,130,'1',50,70,'#f8c878',z1=26),d=kt(338,130,'½',34,70,'#f0a040',z1=20),e=yazi(410,142,'!',50,K)),
  ZZ('Scratch','Plağı ileri geri sür, mikserin sürgüsüyle kes. Grand Wizzard Theodore, annesi “müziği kıs!” diye kapıyı açınca plağı eliyle durdurmuş; 1975’te **böyle** doğduğunu anlatır.',i='plak çalgı olur',a=ob('djplak',240,125,w=85,hiz=-5))),
 dict(t='tani',h='Nasıl geçti?',tur=[
  qs('İki parça. Geçişi dinle.','dkyankili',PL('#e8752c',3),['Yankıyla çıktı','Kesti','Döngüyü daralttı'],'Son akor **uzayarak** söndü, yeni parça onun içinden çıktı.',['','Pat diye olmadı.','Tekrar hızlanmadı.']),
  qs('Bu?','dkkesme',PL('#3fb6c9',3),['Kesti','Yankıyla çıktı','Döngüyü daralttı'],'Tam “**bir**”de: A bitti, B başladı. Aradan ışık sızmadı.',['','Sönen bir ses yoktu.','Tekrar yoktu.']),
  qs('Ya bu?','dkdongu',PL('#8a5fd0',5),['Döngüyü daralttı','Kesti','Yankıyla çıktı'],'4, 2, 1, yarım: koridor **daralıyor**, sonunda kapı.',['','Önce uzun bir tekrar vardı.','Sönmedi, sıkıştı.'])]),
 tani('Doğru numara',
  q3('Salonda 90 BPM hip-hop çalıyor; sıradaki parça **128** BPM house. Hızları eşitlemek için %40 değiştirmek gerekir.',dict(a=kt(130,140,'90 BPM',170,80,'#f2ddd8',z1=28),b=kt(350,140,'128 BPM',170,80,'#dfe6f2',z1=28)),['Yankıyla çıkar, temiz başlarım','Hız sürgüsünü sonuna iterim','İkisini üst üste çalarım'],'Yüzde altıyı geçen farkta ses bozulur. **Boşluk** yarat: yankı, sessizlik, bir anons, sonra yeni dünya.',['','Vokaller sincap olur.','Ayak sesi değil, at yarışı.']),
  q3('Yeni öğrendiğin döngü numarasını ilk yarım saatte **altı kez** yaptın. Salon?',dict(**GEC,a=ob('kalabalik',240,236,n=14)),['Artık duymuyor','Çıldırıyor','Numarayı sayıyor'],'Efekt **baharattır**. Tubby’nin yankısı güçlüydü, çünkü çoğu ölçüde **yoktu**.',['','İlkinde evet.','Yan kabindeki DJ sayıyor olabilir.'])),tag='Yap')
kablo=D('kablo','Kablolar ve ışıklar',9,
 B('adim','Ses nereden nereye?',
  T('Bir ses, çalardan salona **beş duraktan** geçer. Arıza çıktığında ezberin varsa yolu baştan sona yürür, bir dakikada bulursun.',**{f'k{i}':kt(52+i*94,130,t,84,64,'#dfe6f2',z1=15) for i,t in enumerate(['çalar','mikser','crossover','amfi','hoparlör'])}),
  F('**Mikser**: her kanalda önce **gain** (giriş), sonra üç EQ düğmesi, sonra sürgü. Işıklar yeşilde, en yükseği sarıya değsin. **Kırmızı** gürlük değil, bozulmadır.','mikser','Mikser'),
  ZZ('Crossover','Sesi ikiye böler: altlar **subwoofer**’a, üstler tepedeki hoparlörlere. Kulüpte göğsünü sallayan ses yerdeki o büyük kutudan gelir; tizler başının üstünden.',a=ob('kutu',120,190,w=130,h=90,t='altlar',c='#3a3f48',tc='#fff',z1=20),b=ob('kutu',330,80,w=100,h=70,t='üstler',c='#5b6270',tc='#fff',z1=20)),
  ZZ('Monitör','Kabindeki küçük hoparlör. Salonun sesi sana **geç** gelir: 30 metrede yaklaşık 90 milisaniye. Vuruşu salondan değil **monitörden** eşle.',a=yazi(240,120,'30 m  ≈  0,09 sn',38,OR),b=yazi(240,180,'neredeyse bir on altılık',20)),giris=1),
 kk('gecenin ilk DJ’i','21.40, kapı 22.00’de',
  dict(z='21.40',b='Kabinde sol çalardan **ses gelmiyor**. Mikserde sol kanalın ışığı da **yanmıyor**. İlk hareket?',a=dict(**GEC,a=kisi(110,238,c='#c8773a',t='sen',tc='#fff'),b=ob('kutu',330,150,w=180,h=90,t='CH 1  ○○○○\nCH 2  ●●●○',c='#23262d',tc='#9affc0',z1=20)),
   o=[['Kablosunu sağ kanala takarım','Ses geldi! Demek çalar ve kablo sağlam, **mikserin kanalı** ölü. Üçüncü kanala geçtin.'],['Hoparlörlere bakarım','Sağ kanaldan ses geliyor; hoparlörde sorun yok. **Beş dakika** gitti.']]),
  dict(z='21.52',b='Ses var ama **vızıltı** da var: sürekli, kalın bir “mmmm”.',a=dict(b=ob('djdalga',330,130,d='saw',w=200,n=6,h=30,akar=1)),
   o=[['Kabloları tek tek çekip dinlerim','Pikabın **toprak** kablosu yerinden çıkmış. Taktın, vızıltı sustu.'],['Sesi açar, bastırırım','Vızıltı da büyüdü. İlk sessiz geçişte herkes duydu.']]),
  dict(z='23.10',b='Salon dolu. Kendini duymuyorsun; mikserin ışıkları **kırmızı**.',a=dict(b=ob('kutu',330,150,w=180,h=90,t='●●●●●●',c='#23262d',tc='#ff5a4a',z1=30)),
   o=[['Kanalı kısar, sesçiden salonu açmasını isterim','Ses hem **gürleşti** hem temizlendi. Amfide yer vardı, mikserde yoktu.','son','Temiz ve gür'],['Biraz daha açarım','Koruma devresi atladı: on beş saniye **sessizlik**. En uzun on beş saniyen.','son','Sigorta']]),
  ex='Arızayı **ortadan** böl: çalışan bir şeyle yer değiştir. Elektrikçi de doktor da böyle arar.'),
 fms('Çantanda ne var?','Yarın gece çalacaksın. Hangisi gelmezse gece **biter**, hangisi yalnız zorlaşır?',[('b','Biter'),('z','Zorlaşır')],
  ('🎧','Kulaklık','b','Sıradakini hazırlayamazsın. Çantanda **ucuz** bir yedek dursun.','Eşlemeyi nerede yapıyordun?'),
  ('💾','Müziğin olduğu bellek','b','**İki** tane olsun, ikisi de aynı. Biri cebinde.','Ne çalacaksın?'),
  ('🔦','Küçük fener','z','Karanlıkta kablo aramak için. Telefon da olur.','Onsuz da çalınır mı?'),
  ('👂','Kulak tıpası','z','Bu gece biter gibi olmaz; ama **on yıl sonra** biter.','100 desibelde on beş dakika.'),
  ('🔌','Dönüştürücü kablo (RCA, jak)','z','Mekânda çoğu kez vardır. “Çoğu kez”e güvenen DJ bir kez **terler**.','Mekân sana ne verir?')),
 tani('Kırmızı ışık',
  q3('İki DJ aynı sistemde çalıyor. Biri kırmızıda, öteki yeşilde. Salonda hangisi daha **güçlü** duyulur?',dict(a=kt(130,140,'●●●●●●',180,80,'#23262d',tc='#ff5a4a',z1=30),b=kt(350,140,'●●●●○○',180,80,'#23262d',tc='#9affc0',z1=30)),['Yeşilde olan','Kırmızıda olan','Aynı'],'Tavana çarpan dalganın tepesi **düzleşir**: vuruşun yumruğu gider, kulak yorulur. Yeşilde kalan vuruş zıplar.',['','Daha çok gürültü, daha az vuruş.','İlk on dakika belki.'])  ,
  q3('Kabinden iki parçayı kusursuz eşledin. Salonun ucundaki arkadaşın “ses bana **geç** geliyor” dedi. Senin işin mi?',dict(**GEC,a=kisi(80,238,c='#c8773a',t='sen',tc='#fff'),b=ob('kalabalik',360,236,n=12)),['Hayır: ses hızının işi','Evet: eşlemeyi düzeltirim','Evet: daha gür çalarım'],'Ses saniyede 340 metre gider. Büyük alanlarda arkadaki hoparlörler bilerek **geciktirilir** ki herkes aynı anı duysun.',['','İki parça birbirine uyuyorsa iş tamam.','Gürlük hızı değiştirmez.'])),tag='Yap')

# ───────── Türkiye
turkiye=D('turkiye','Türkiye’nin devreleri',8,
 B('zaman','Kabloya dolanan bağlama',
  ZZ('1959','**Bülent Arel** Ankara’dan New York’a, Columbia-Princeton stüdyosuna davet edildi; sonra Yale Üniversitesi’nin elektronik müzik stüdyosunu **kendisi kurdu**. Notayı değil kabloyu yazıyordu.',**SOK,a=kisi(140,238,c='#3a4a6a',ceket=1,t='Arel'),b=ob('djdalga',330,120,d='sine',w=220,h=34,akar=1)),
  ZZ('1969','**İlhan Mimaroğlu**: hem besteci hem caz plakçısı. İki elektronik prelüdü Fellini’nin “**Satyricon**” filminde kullanıldı. New York’ta öldüğünde arkasında yüzlerce plak bıraktı.',a=ob('djplak',240,125,w=85,c='#c8372d')),
  ZZ('1974','**Erkin Koray**, “Elektronik Türküler”. Bağlamayı amfiye bağladı, saza pedal taktı. Bugün Londra’da, Berlin’de DJ’ler bu plağın ilk baskısını avuç dolusu paraya **arıyor**.',a=ob('djplak',240,125,w=85,c='#e0a030',hiz=3)),
  F('**Barış Manço**, “2023”: Cumhuriyet’in yüzüncü yılını hayal eden, synthesizer’larla örülü bir plak. Uzay, halk ezgisi ve makine aynı yüzde.','baris','1975'),
  ZZ('1990’lar–bugün','İstanbul’da ilk büyük tekno geceleri fabrikalarda, depolarda, Kilyos kumsalında yapıldı. Bugün Kapadokya’da gün doğumunda, Bodrum’da gün batımında **ney ve darbuka** dört dörtlük bir bas davulun üstünde.',**GEC,a=ob('kalabalik',240,236,n=18),b=ob('daire',390,70,w=24,c='#ffd257'))),
 A('Aksak bir kabin',
  T('Dans müziği dörde böler; bizim oyun havalarının çoğu **dokuza**. İkisini üst üste koyarsan ayak sesi olur. Çözüm: ya aksağı dörde **yatır** ya da bas davulu dokuza göre yaz. İkincisi pistin yarısını şaşırtır, yarısını bağlar.',a=kt(130,120,'4 + 4',160,80,'#dfe6f2',z1=30),b=kt(350,120,'2+2+2+3',180,80,'#fff1cc',z1=30),c=yazi(240,215,'aynı salonda',20)),
  T('Bir de **perde**: ud ile neyin bastığı ara sesler çoğu synthesizer’ın tuşunda yok. Ama yazılımda her notayı birkaç **sent** kaydırabilirsin. Makam artık makineye de söyletiliyor.',yeni=1,a=ob('klavye',240,80,lo='A4',hi='C5',w=300,h=140,ad=1),b=ob('ok',222,44,x2=222,y2=74,c='#d8433b',w=6))),
 tani('Sandıktan çıkan',
  q3('Babanın plaklarında 1974’ten psikedelik bir Türkçe parça buldun. 118 BPM, davulu canlı, **temposu dalgalı**. Sette nasıl kullanırsın?',dict(a=ob('djplak',240,125,w=85,c='#e0a030')),['Elle eşler, kısa tutarım','SYNC düğmesine basıp bırakırım','Hiç kullanmam, rafa koyarım'],'İnsan davulcu hızlanır, yavaşlar. Plağı **tutarak** götür ya da parçayı önceden düz bir ızgaraya oturt (edit).',['','Yarım dakikada dağılır.','Gecenin en güzel anını kaybedersin.']),
  q3('Bir türküyü bas davulla yeniden düzenledin ve yayımlamak istiyorsun. “Anonim” yazıyor.',dict(a=ob('kutu',240,140,w=280,h=80,t='söz-müzik: anonim',c='#f4efdc',z1=26)),['Ezgi serbest, kayıt değil','Her türkü tümüyle serbest','Hiçbir türkü asla kullanılamaz'],'Ezgi anonimse kimsenindir; ama örneklediğin **kaydın** bir sahibi vardır. Bir arkadaşına çaldır: sorun da biter, senin sesin olur.',['','Bazıları “anonim” sanılır, bestecisi vardır.','O zaman düğünler susardı.'])),tag='Öğren')

# ───────── ilk parça
parca=D('parca','İlk parçan, iki hafta',9,
 B('adim','Takvim',
  T('Bitmiş kötü bir parça, bitmemiş **on** harikadan çok şey öğretir. İki hafta, on dört akşam, bir parça.',a=yazi(240,140,'14 akşam = 1 parça',38,OR)),
  ZZ('1–3: malzeme','Bir davul kiti, bir bas, bir akor sesi, bir ezgi sesi. **Dört** ses, fazlası yok. Seçmek için kendine bir saat ver; hazır ses kataloğunda gezmek müzik yapmak değildir.',a=kt(72,130,'davul',98,70,'#f2ddd8',z1=20),b=kt(184,130,'bas',98,70,'#e6ddf2',z1=20),c=kt(296,130,'akor',98,70,'#dfe6f2',z1=20),d=kt(408,130,'ezgi',98,70,'#fff1cc',z1=20)),
  ZZ('4–6: döngü','Sekiz ölçü. Ayağın kıpırdamıyorsa **davula** dön. Kıpırdıyorsa dokunma.',a=AD(kk='x...x...x...x...',al='....x.......x...',oh='..x...x...x...x.')),
  ZZ('7–10: düzen','Kopyala, sil, boşluk aç, düşür. Örnek aldığın bir parçayı yanına koy ve bloklarını **say**: aynı iskeleti kullan. Bu hırsızlık değil, mimari.',a=ob('cizgi',60,200,x2=180,y2=120,w=7,c='#2f76a8'),b=ob('cizgi',180,120,x2=250,y2=190,w=7,c='#8a919e'),c=ob('cizgi',250,190,x2=262,y2=70,w=7,c='#c8372d'),d=ob('cizgi',262,70,x2=420,y2=70,w=7,c='#c8372d')),
  ZZ('11–13: miks','Kısık seste. Alt kes, gürlük, uzaklık. Telefonda, arabada, kulaklıkta dinle. **Not al**, sonra düzelt.',a=ob('cubuk',110,210,h=130,t='davul',c='#d8433b',w=54),b=ob('cubuk',200,210,h=105,t='bas',c='#6a4fb0',w=54),c=ob('cubuk',290,210,h=70,t='akor',c='#2f76a8',w=54),d=ob('cubuk',380,210,h=110,t='ezgi',c='#e0a030',w=54)),
  ZZ('14: bırak','Dosyayı dışa aktar, adını koy, birine yolla. **Yarın** yenisine başla.',a=kt(240,130,'v1_SON.wav',260,80,'#dcefdf',z1=30)),giris=1),
 kk('Ece, yatak odasında bir üretici','On birinci akşam',
  dict(z='21.00',b='Parça iyi gidiyor. İnternette **yeni** bir synthesizer eklentisi gördün: %70 indirim, bir saat kaldı.',a=dict(**GEC,a=kisi(130,238,c='#8a5fd0',kad=1,uzun=1,t='sen',tc='#fff'),b=ob('kutu',330,140,w=150,h=90,t='−%70',c='#ffd257',z1=38)),
   o=[['Kapatır, parçaya dönerim','İki saat sonra miks bitti. O eklentiyi bir daha **hatırlamadın**.'],['Alır, denerim','Gece üçe kadar hazır sesleri gezdin. Parça bekledi.']]),
  dict(z='Ertesi gün',b='Bir arkadaşın dinledi: “**Ortası sıkıcı**.” Sen orayı çok seviyorsun.',a=dict(b=kisi(330,238,c='#3f8a6a',t='arkadaş',tc='#fff')),
   o=[['“Kaçıncı saniyede?” diye sorarım','1.40. Orada **otuz iki** ölçü hiçbir şey değişmiyordu. Bir zil ekledin, düzeldi.'],['“Anlamıyorsun” derim','Üç kişi daha **aynı yeri** söyledi.']]),
  dict(z='Yayın akşamı',b='Bir dağıtım şirketiyle yüklemek ücretli, bir müzik paylaşım sitesi **bedava**. İlk parçan.',a=dict(b=kt(330,140,'yayınla',150,80,'#dcefdf',z1=28)),
   o=[['Önce bedava paylaşır, on kişiye bizzat yollarım','On kişiden dördü **yazdı**. Biri DJ’di; cuma gecesi çaldı.','son','Dört gerçek dinleyici'],['Her yere yükler, sayılara bakarım','Bir haftada 23 dinlenme. Kimin dinlediğini **bilmiyorsun**.','son','Yalnız bir sayı']]),
  ex='İlk on parçan başkaları için değil, **on birincisi** için.'),
 tani('Bitirme kasları',
  q3('Bilgisayarında **kırk iki** yarım parça var. Hangisi yarına ne yapar?',dict(a=yazi(240,140,'42 × yarım',50,K)),['Birini seçip bitirmek','Kırk üçüncüye başlamak','Hepsini silmek'],'Başlamak her gün çalışır; bitirmek **ayrı** bir kastır. En iyisini değil, en **bitmeye yakın** olanı seç.',['','Kırk iki kez denedin.','İçlerinde güzel sesler var; ayıkla, sakla.']),
  q3('Parçanı ünlü bir şarkının yanında dinledin: seninki **kısık**. İlk ne yaparsın?',dict(a=cb(150,150,'ünlü','gür'),b=cb(330,95,'senin','kısık',c='#8a919e')),['Aynı gürlüğe getirip öyle karşılaştırırım','Sesi tavana kadar açarım','Umudu keserim'],'Gür olan her zaman daha **iyi** gelir; kulağın hilesi. Eşitle, sonra dinle. Yayın siteleri zaten hepsini benzer düzeye çeker.',['','Yırtılır, site de geri kısar.','Fark çoğu kez yalnız gürlük.'])),tag='Yap')

# ───────── pistin kuralları + sınav
sinav=D('sinav','Işıklar yanmadan',8,
 B('kartlar','Pistin yazılmamış kuralları',
  F('Berlin’de eski bir elektrik santrali: **Berghain**. Kapıda telefonunun kamerasına çıkartma yapıştırılır. Kural basit: içeride olan **içeride kalır**. İnsan izlenmediğini bilince dans eder.','berghain','Kamera yok','Berlin'),
  ZZ('İzin','Kalabalık dokunmak için bahane değildir. Birinin alanına girmeden önce **göz**, sonra söz. “Hayır” ve “emin değilim” aynı cevaptır. Kabinden görüyorsan görevliye haber ver.',i='önce sor',**GEC,a=kisi(170,238,c='#c8372d'),b=kisi(310,238,c='#3f8a6a',kad=1),c=ob('balon',240,90,t='Dans edelim mi?')),
  ZZ('Su, mola, arkadaş','İçeceğini gözünün önünde tut. Saatte bir su, iki saatte bir **sessiz** bir köşe. Birlikte gelen birlikte döner. Biri kötüleşirse saklama: **112**.',i='birbirine bak',a=ob('kutu',150,150,w=60,h=100,t='SU',c='#8fd0f0',z1=22),b=yazi(330,170,'112',60,K)),
  ZZ('Son parça','Işık yanmadan önceki parçayı herkes hatırlar. Doruk olmak zorunda değil; **teşekkür** gibi olsun. Sonra kabini topla, sesçinin adını söyle, elini sık.',i='04.00',**GEC,a=ob('kalabalik',240,236,n=10),b=ob('daire',240,60,w=20,c='#fff3c4'))),
 dict(t='order',q='Makineyi eskiden yeniye sırala.',items=['Theremin','Bantla kesilen “Doctor Who”','Moog’la çalınan Bach','“I Feel Love”','TR-808','“Acid Tracks”'],ex='1920’ler, 1963, 1968, 1977, 1980, 1987. Her biri bir öncekinin **yanlış** kullanımından doğdu.'),
 fms('Hangi masada çözülür?','Bir dert, üç masa. **Nereye** gidersin?',[('u','Üretim: parçanın içinde'),('m','Miks: seslerin arasında'),('k','Kabin: iki parça arasında')],
  ('🦶','Bas var ama kimse kıpırdamıyor','u','Notaları yarıya indir, davulun **boşluğuna** koy.','Bas nereye girmeliydi?'),
  ('🌫️','Vokal akorların içinde kayboluyor','m','Akorları kıs, altlarını **kes**.','Açmak mı, kısmak mı?'),
  ('👟','“Ta-tak, ta-tak”: hep aynı aralık','k','Hız eşit, **faz** kaymış: bir kez it.','Aralık büyüyor mu, sabit mi?'),
  ('😐','Düşüş geldi, salon baktı','u','Boşluğu gerçekten **boşalt**.','Yükseklik neyle ölçülür?'),
  ('🐿️','Hızı %40 değiştirdin, vokal sincap oldu','k','Yankıyla çık, temiz başla.','Uymayan hızlar için hangi numara?'),
  ('📱','Telefonda bas yok','m','Basa **üst tını** ekle; beyin altını tamamlar.','Telefon hangi frekansı veremez?')),
 tani('Son iki parça',
  q3('808 satmadı, 303 satmadı, ikinci el pikap çöpe gidiyordu. Bu kurstaki **bütün** türler neyden doğdu?',dict(a=ob('djplak',150,120,w=60),b=kt(340,120,'808 · 303',180,80,'#fff1cc',z1=28)),['Yanlış kullanılan ucuz aletten','Büyük plak şirketlerinin planından','Konservatuvarların derslerinden'],'Bugün en ucuz alet cebinde: telefon. **Yanlış** kullanmaya başla.',['','Şirketler makineleri üretimden kaldırdı.','Arel ile Mimaroğlu hariç.']),
  q3('Yarın akşam bir saatin var. Bu kurstan sonra **ilk** ne yaparsın?',dict(**GEC,a=kisi(150,238,c='#c8773a',t='sen',tc='#fff'),b=ob('djplak',330,140,w=60)),['On parçanın cümlelerini sayarım','Bir saat ekipman videosu izlerim','Kendime iyi bir sahne adı ararım'],'Kalem, kâğıt, on parça. Her birinin **otuz iki** vuruşluk cümlelerini işaretle. DJ’lik de üretim de orada başlıyor.',['','Yarın akşam da biter.','İyi bir ad güzel şey; ama on parçadan sonra.'])),tag='Yap')

REV=[dict(k='Theremin',v='1920’ler; antenlerin çevresinde el gezdirilerek, dokunmadan çalınır.'),dict(k='Sequencer',v='Dizilmiş notaları kusursuz döndürür; “I Feel Love”, 1977.'),dict(k='Bas nereye girer?',v='Bas davulun boş bıraktığı kutulara; az nota, bol boşluk.'),dict(k='Alt kesmek',v='Akor ve vokalin gereksiz altını sil; alt kat bas davul ile basa kalsın.'),dict(k='Boşluk ve düşüş',v='Davul ve bas susar, sonra hepsi birden döner. Yükseklik karşıtlıktır.'),dict(k='Dub',v='Jamaika: bitmiş şarkıyı mikserle yeniden çalmak. Remixin kökü.'),dict(k='Hızı uymayan iki parça',v='Yankıyla çık, temiz başla.'),dict(k='Kırmızı ışık',v='Gürlük değil bozulma. Arıza ararken çalışan parçayla yer değiştir.')]
