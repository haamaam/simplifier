from para_ek import *
_E=os.path.dirname(os.path.abspath(__file__))+'/para.eski.json'
if not os.path.exists(_E):
  json.dump({f'{l}{i}':s for l,ss in adimlar(oku('para')).items() for i,s in enumerate(ss) if s['t'] in('budget','mncut','mnstmt','card','grow','mnspread')},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
KR='#b5483a';YS='#2f7d43';TR='#b85a00';GR='#6b645c';PB='#8a9aba'
def eski(k,**q): return dict(E[k],**q)
def iki(s):   # the 2024 amounts, doubled: 30.000 is below the 2027 minimum wage
  s=json.loads(json.dumps(s));s['income']*=2;s['step']=1000
  for c in s['cats']:
    if 'min' in c:c['min']*=2
  for k in('start','sol'):s[k]={a:b*2 for a,b in s[k].items()}
  s['hint']=s['hint'].replace('6.000','12.000');return s
E['nereye1']=iki(E['nereye1'])
def cb(x,h,t,d='',c=PB,y=220,w=70): return ob('cubuk',x,y,h=h,w=w,t=t,d=d,c=c)
ELIF=dict(c='#c0567a',kad=1,uzun=1)

nereye=D('nereye','Para nereye gidiyor?',10,
 A('Ayın yirmisi',
  T('**Elif**, 26 yaşında, ilk düzenli işi. Maaş ayın birinde yatıyor, yirmisinde hesap boş. Kötü bir şey de almıyor. “Nereye gitti bu para?”',zem=ZEMIN,a=kisi(140,**ELIF,yuz='uzgun',t='Elif'),b=ob('balon',180,110,t='Nereye gitti?'),p=ob('para',360,230,n=1)),
  T('Çoğu insan böyle yapar: harcar, **kalırsa** biriktirir. Harcama ise eldeki paraya göre genişler; neredeyse hiç kalmaz.',yeni=1,k1=ob('kutu',90,130,w=110,t='maaş'),o1=ok(150,130,185,130,w=3),k2=ob('kutu',250,130,w=120,t='harcama'),o2=ok(315,130,350,130,w=3),k3=ob('kutu',415,130,w=110,t='kalan: 0',c='#f6d9cf')),
  T('Sırayı değiştir: maaş gelince **önce** birikimi ayır, kalanla yaşa. Aynı maaş, aynı insan, başka bir ay sonu.',k2=dict(t='birikim',c='#dcefdf'),k3=dict(t='kalanla yaşa',c='#fff'))),
 A('Üç kutu',
  T('Elif harcamalarını üçe ayırıyor. **Mecburi**: kira, fatura, yol, mutfak. Bunlar kısa sürede değişmez.',a=cb(110,140,'mecburi','%60')),
  T('**Keyif**: dışarıda yemek, kahve, giysi. Sıfırlarsan plan iki hafta dayanır; bu kutu **olmalı**.',b=cb(240,48,'keyif','%20',c='#e0a030')),
  T('**Gelecek**: birikim ve borç kapatma. Oranlar herkeste aynı olamaz; kira yüksekse %5’le başla. Önemli olan kutunun **boş olmaması**.',c=cb(370,48,'gelecek','%20',c='#5f9f68'))),
 eski('nereye1',h='Elif’in ayını düzelt',b='Gelir 60.000 ₺; şu anki dağılım geliri **aşıyor**, birikime yer yok. Her lira bir yere gitsin, birikim en az %20 olsun.'),
 A('En acısız kesinti',
  T('Kısmaya kahveden başlamak en zorudur: her gün yeniden karar vermen gerekir.',zem=ZEMIN,a=kisi(120,**ELIF),f=ob('fincan',240,236,s=1.2,koy=0.8),y=yazi(360,130,'her gün\nirade ister',19,KR)),
  T('**Bir kez** iptal edilen şeyler en acısızıdır: gitmediğin salon, izlemediğin üyelik, eski telefon paketi. Bir kez uğraş, her ay kazan.',f=None,k=ob('belge',240,150,w=80,h=100,t='İPTAL',muhur=1),y=dict(t='bir kez\nuğraş',c=YS))),
 eski('nereye3',h='Yılda 50.000 ₺ bul',b='Hayat çekilmez olmasın: **keyif kaybı en fazla 3**. Kesintileri seç. Rakamlar aylık; yıllığı 12 ile çarp.'),tag='Yap')

sizinti=D('sizinti','Ekstreyi okumak',7,
 A('Beyin küçükleri unutur',
  T('Geçen ay neye para harcadın? Aklına gelenler büyükler: kira, mont, büyük market. **Küçükler** gelmez.',a=cb(110,150,'aklında','büyükler'),b=cb(300,20,'','küçükler: ?',c='#e0a030')),
  T('Oysa 95 liralık bir kahve, ayda 22 iş günü: **2.090 ₺**. Küçük olan tek bir kahve; toplamı değil.',b=dict(h=95,d='2.090 ₺')),
  T('Tahmin etme, **bak**. Kart ekstresi ve hesap hareketleri her şeyi yazar. Ayda bir kez, on beş dakika.',a=None,b=None,k=ob('belge',240,145,w=150,h=200,t='EKSTRE',z1=16))),
 eski('sizinti2',h='Elif’in kasım ekstresi',b='Her satırı bir kutuya koy. Toplamlar yukarıda birikecek: en çok nereye gidiyor?'),
 S('Elif ekstreyi ayırdı. Yemek siparişi neredeyse market kadar tutmuş; o ise “ayda bir iki kez” sanıyordu. En işe yarayan ilk adım?',['Haftalık bir sınır koyup onu ayrı bir karta yüklemek','Bir daha hiç sipariş vermemeye söz vermek','Kahveyi de tamamen bırakmak','Gelecek ay daha dikkatli olmaya çalışmak'],'“Dikkat edeceğim” ve “hiç” genelde ikinci hafta biter. Ayrı kartta para bitince karar **senin yerine** verilmiş olur.'),tag='Yap')

kart=D('kart','Kredi kartı nasıl çalışır?',10,
 A('Bedava olduğu gün, pahalı olduğu gün',
  T('Kart, bankanın sana verdiği kısa bir borçtur. Ay sonunda **ekstre** kesilir, on gün kadar sonra **son ödeme** günü gelir.',a=ob('cizgi',50,150,x2=430,y2=150,w=6),b=ob('daire',90,150,w=11,c=PB),c=ob('daire',300,150,w=11,c='#e0a030'),d=ob('daire',390,150,w=11,c='#c0392b'),y1=yazi(90,195,'alışveriş',16),y2=yazi(300,195,'ekstre',16),y3=yazi(390,195,'son ödeme',16)),
  T('O gün **tamamını** ödersen faiz sıfır. Bankanın parasını bir ay bedava kullanmış olursun.',y=yazi(240,70,'tamamı ödendi: 0 ₺ faiz',20,YS)),
  T('Tamamını ödemezsen iş değişir. Kalana **faiz** işler; faizin üstüne de vergi eklenir. Ayda yüzde 3–4 faiz, vergilerle **%4–5** eder.',y=dict(t='kalan borca her ay %4–5',c=KR))),
 A('Asgari ödeme tuzağı',
  T('Ekstrede bir de **asgari ödeme** yazar. Türkiye’de borcun %20 ile %40’ı arasıdır, oran kart limitine göre değişir. Ödersen gecikmiş sayılmazsın.',a=cb(150,150,'dönem borcu','30.000 ₺'),b=cb(330,30,'asgari (%20)','6.000 ₺',c='#e0a030')),
  T('Elif 6.000 ödedi, rahatladı. Kalan 24.000’e **1.000 ₺** kadar faiz işledi. O ay yine 6.000’lik harcadı.',yeni=1,a=cb(110,120,'kalan','24.000',c=PB),b=cb(220,10,'faiz','+1.000',c='#c0392b'),c=cb(330,30,'yeni harcama','+6.000',c='#e0a030')),
  T('Yeni ekstre: **31.000**. Bir yıl böyle sürerse 12.000 liradan fazla faiz öder ve borç **yerinde durur**. Asgari, borcu bitirmez; yalnız cezayı erteler.',yeni=1,a=cb(130,150,'geçen ay','30.000'),b=cb(330,155,'bu ay','31.000',c='#c0392b'),y=yazi(240,30,'12 ay sonra: aynı yer',18,KR))),
 karar('Elif’in kartı',
  dict(z='Son ödeme günü',b='Borç 20.000 ₺. Elif’in kenarda 22.000 ₺ birikimi var, mevduatta ayda %2,5 kazanıyor. Birikimine dokunmak istemiyor. Ne yapsın?',
   a=dict(zem=ZEMIN,a=kisi(120,**ELIF,t='Elif'),k=ob('belge',270,150,w=80,h=100,t='20.000 ₺',muhur=1),p=ob('para',400,230,n=8,t='22.000')),
   o=[['Asgariyi öder, birikimi durur','Birikim 550 ₺ kazandı, kart 700 ₺ yazdı. Bir ayda 150 ₺ geriye gitti.'],['Birikimin çoğuyla kartı kapatır, 2.000’i saklar','İçi burkuldu. Ama ertesi ay faiz satırı boştu.']]),
  dict(z='Üç ay sonra',b='Kart kapandı. Şimdi maaş gününde aynı şeyin tekrarlanmasını önlemek istiyor.',
   a=dict(k=None,p=dict(n=2,t='2.000')),
   o=[['Kart limitini yükseltir, rahat eder','Rahat etti, daha çok harcadı.','son','Kapı açık kaldı'],['Otomatik ödemeyi “tamamı” yapar, limiti düşürür','Bir daha asgari kelimesini görmedi.','son','Unutamaz']]),
  ex='Kart borcunu kapatmak, **risksiz** ayda %4–5 kazanmak gibidir. Sana bunu garanti veren başka bir yer yok.'),
 eski('kart1',h='Eksi hesaptan çık',b='**KMH**, yani eksi bakiye de karta benzer: bitiş tarihi yoktur, sessizce sürer. Borç 30.000 ₺, vergilerle ayda %5. Aylık ödemeni seç; **en fazla 24 ayda** bitsin.',balance=30000,rate=5,start=1750,pmin=1500,pmax=6000,step=250,months=24,sol=dict(cp=2250),ex='Ayda 1.750 ödeseydin 40 ay sürecek, faiz 39.000 ₺’yi geçecekti. 500 ₺ fazlası süreyi 23 aya, faizi yaklaşık yarıya indirdi.'),
 dict(t='anlat',h='Bankanın sana verdiği not',bicim='soru',beats=[
  T('Bankalar ödeme geçmişini ortak bir yerde toplar. Oradan çıkan sayıya **kredi notu** denir: 1 ile 1900 arası, yüksek olan iyi. Kredi, kart ve bazen ev kiralarken buna bakılır.',a=ob('cizgi',70,150,x2=410,y2=150,c='#8a7a6a',w=10),b=yazi(70,190,'1',18),c=yazi(410,190,'1900',18),d=ob('daire',330,150,w=13,c='#2f8a35'))|dict(t='Kredi notu nedir?'),
  T('En çok **zamanında ödemek**. Sonra borcunun limitine oranı: kartın sürekli dolu olması notu düşürür. Kısa sürede birçok bankaya başvurmak da iyi görünmez. Maaşın nota girmez; banka onu ayrıca sorar.',yeni=1,k1=ob('kutu',240,80,w=320,t='1. zamanında ödeme',c='#dcefdf',z1=20),k2=ob('kutu',240,150,w=320,t='2. borcun, limitine göre',c='#fff1cc',z1=20),k3=ob('kutu',240,220,w=320,t='3. sık başvuru',c='#f6d9cf',z1=20))|dict(t='Neyle yükselir, neyle düşer?'),
  T('Notun **düşük değil, yok** demektir: seni tanımıyorlar. Küçük limitli bir kart al, her ay tamamını öde. Birkaç ayda not oluşur. Sırf not için borçlanıp **faiz ödemek** gerekmez.',yeni=1,k1=ob('kutu',130,140,w=180,h=84,t='küçük limit',c='#d5e6f2',z1=20),o=ok(226,140,256,140),k2=ob('kutu',356,140,w=190,h=84,t='her ay tamamı',c='#dcefdf',z1=20))|dict(t='Hiç kredi kullanmadım. İyi mi?')]),
 S('Üç borcun var: kart 10.000 ₺ (ayda %4,5), taksitli kredi 40.000 ₺ (ayda %3,2), arkadaşa 5.000 ₺ (faizsiz, acelesi yok). Bu ay elinde fazladan 6.000 ₺ var. Nereye?',['Karta: en pahalı borç o','Krediye: en büyük borç o','Arkadaşa: en küçük borç o, tamamen biter','Üçüne 2.000’er lira'],'Fazladan her lira en yüksek faize gidince toplamda en az ödersin. Ama önce hepsinin **o ayki taksitini** yatır; gecikme hepsinden pahalıdır.'),tag='Yap')

taksit=D('taksit','Peşin mi, taksit mi?',8,
 A('Etiketin söylemediği',
  T('Aynı buzdolabı, üç etiket. **Peşin 30.000**. **Vade farksız 6 × 5.000**. **12 × 2.900**. Hangisi ucuz?',a=ob('kutu',90,140,w=130,h=90,t='peşin\n30.000',c='#fff',z1=18),b=ob('kutu',240,140,w=130,h=90,t='6 × 5.000\n= 30.000',c='#fff',z1=18),c=ob('kutu',390,140,w=130,h=90,t='12 × 2.900\n= 34.800',c='#fff',z1=18)),
  T('Toplamlara bakmak yetmez. Beş ay sonra vereceğin 5.000 lira, bugünkü 5.000 kadar **değerli değil**: o arada parayı bankada tutup faiz alırsın.',yeni=1,a=cb(130,120,'bugün','5.000 ₺'),b=cb(330,106,'5 ay sonra','≈ 4.400 ₺',c='#c9b89a')),
  T('Hepsini bugünün parasına çevirelim (bankada net ayda %2,5 kazandığını say): 6 taksit **28.200**, 12 taksit **30.500**, peşin **30.000**.',yeni=1,a=cb(100,141,'6 taksit','28.200',c='#5f9f68'),b=cb(240,150,'peşin','30.000'),c=cb(380,152,'12 taksit','30.500'))),
 S('Satıcı eğildi: “Peşin verirsen %10 indirim yaparım.” Aynı buzdolabı, aynı banka faizi. Şimdi hangisi en ucuz?',['Peşin: 27.000 ₺','6 × 5.000, vade farksız: bugünün parasıyla 28.200 ₺','12 × 2.900: aylık ödemesi en düşük','Hepsi aynı'],'27.000 hepsinden az. Vade farksız kampanya gördüğünde sor: “Peşine ne yaparsın?” İndirim varsa vade farkı oradaymış.'),
 A('Taksitin asıl tehlikesi',
  T('Matematik bazen taksitten yana. Ama taksit fiyatı **görünmez** yapar: “ayda sadece 3.300”.',zem=ZEMIN,a=kisi(120,**ELIF,t='Elif'),b=ob('balon',160,110,t='Ayda 3.300 olur ya'),k=ob('kutu',360,150,w=60,h=100,t='telefon',c='#2b2e34',tc='#fff',z1=13)),
  T('24 × 3.300 = **79.200 ₺**. Ve dört ayrı “sadece”, ayda 9.000 eder; gelecek ayın maaşı daha gelmeden harcanmıştır.',b=dict(t='79.200 ₺ mü?!'),y=yazi(360,60,'× 24',24,KR)),
  T('Elif’in kuralı: taksite, parası **hesapta varken** girer. Taksit nakit yetmediği için değil, faizden kazanmak için.',b=dict(t='Param var, yine de\ntaksit yaparım'),y=dict(t='para\nbankada',y=50,x=400,c=YS))),
 S('Vade farksız 6 taksitle 24.000 ₺’lik bir laptop alacaksın. Paranın tamamı hesabında. En akıllıcası?',['Taksitle alır, parayı kısa vadeli hesapta tutar, her ay oradan öderim','Peşin öderim, borçla uğraşmam','Taksitle alır, kalan parayla bir de tablet alırım','Beklerim, seneye ucuzlar'],'Aynı fiyatı geç ödüyorsun; arada faizi sen alıyorsun. Şartı, o paraya **dokunmaman**. Peşin indirimi varsa hesabı yeniden yap.'),tag='Yap')

fon=D('fonsuz','Kötü gün parası',8,
 A('Beklenmedik ama kesin',
  T('Diş, araba, telefon, bilet… Hangisinin **ne zaman** geleceği bilinmez. Ama her yıl birkaçı gelir. O zaman sürpriz sayılmaz.',a=ob('kutu',90,90,w=120,t='diş'),b=ob('kutu',240,90,w=120,t='araba'),c=ob('kutu',390,90,w=120,t='telefon'),y=yazi(240,190,'yılda birkaçı mutlaka',20,TR)),
  T('**Acil fon** bunun için kenarda durur. Hedef: **3–6 aylık** mecburi gider. Gözünü korkutmasın, ilk durak yalnız **bir ay**.',yeni=1,a=cb(110,30,'ilk durak','1 ay',c='#e0a030'),b=cb(240,90,'sağlam','3 ay',c='#a8b85a'),c=cb(370,170,'rahat','6 ay',c='#5f9f68')),
  T('Yatırım değildir: **hemen çekilebilsin** ve değeri oynamasın. Günlük faizli hesap ya da para piyasası fonu olur; hisse, altın, uzun vade olmaz.',yeni=1,a=ob('kutu',130,130,w=190,h=70,t='günlük hesap\npara piyasası fonu',c='#dcefdf'),b=ob('kutu',350,130,w=190,h=70,t='hisse, altın\nuzun vadeli hesap',c='#f6d9cf'))),
 karar('Elif’in kötü ayı',
  dict(z='Şubat',b='Arabanın debriyajı bitti: **18.000 ₺**. Araba işe gitmek için şart. Fonunda 12.000 ₺ var.',
   a=dict(zem=ZEMIN,a=kisi(120,**ELIF,yuz='uzgun',t='Elif'),p=ob('para',240,230,n=5,t='fon: 12.000'),o=ob('kutu',390,170,w=120,h=70,t='araba\n18.000 ₺',c='#f6d9cf')),
   o=[['Hepsini karta yazar, fona dokunmaz','Fon durdu, kartta 18.000 döndü. Üç ayda 2.500 ₺ faiz yazıldı.'],['Fonun tamamını kullanır, kalan 6.000’i 3 taksit yapar','Fon sıfırlandı ama borç üç ayda bitti.'],['Fondan 10.000 verir, 8.000’i 4 taksit yapar','Kenarda 2.000 kaldı, taksit bütçeye sığdı.']]),
  dict(z='Mart',b='Diş ağrısı başladı: dolgu **3.000 ₺**. Hekim “beklerse kanal tedavisi olur, üç katı” dedi.',
   a=dict(p=dict(n=1,t='az kaldı'),o=dict(t='diş\n3.000 ₺')),
   o=[['Bekler, maaştan sonra bakar','Beklemedi. Dolgu, kanal tedavisine döndü.','son','Ucuz olan geçti'],['Bu ayki birikimi dişe verir','Birikim bir ay durdu. Dolgu on beş dakika sürdü.','son','Fon bunun için']]),
  ex='Fonu kullanmak başarısızlık değil; **işini yapmış**. Sonraki ay yeniden doldurmaya başlarsın.'),
 S('Elif’in kartında 15.000 ₺ borç var (ayda %4,5), fonu ise hiç yok. Ayda 5.000 ayırabiliyor. Hangi sıra?',['Önce küçük bir tampon, sonra kart, sonra fonu tamamlamak','Önce kart bitsin, tampona gerek yok','Önce altı aylık fon, sonra kart','Önce yatırım: uzun vade en çok o kazandırır'],'Tampon olmadan karta yüklenirsen ilk masraf yine karta yazılır. Altı aylık fonu beklerken ise kart her ay %4,5 yazar.'),tag='Yap')

zaman=D('zaman','Zaman nasıl çalışır?',9,
 A('Getirinin getirisi',
  T('100.000 liran yılda %7 büyüsün. İlk yıl 7.000 kazanır. İkinci yıl **107.000’in** %7’si: 7.490. O fazladan 490, kazancın kazancıdır.',a=cb(110,100,'başta','100.000'),b=cb(240,107,'1. yıl','107.000'),c=cb(370,114,'2. yıl','114.490')),
  T('Buna **bileşik getiri** denir. İlk yıllar sıkıcıdır. Sonra çizgi kıvrılır: 10 yılda iki kat, 20 yılda dört, 30 yılda sekiz.',yeni=1,a=cb(90,20,'başta','1'),b=cb(190,40,'10 yıl','2 kat'),c=cb(290,80,'20 yıl','4 kat'),d=cb(390,160,'30 yıl','8 kat',c='#5f9f68')),
  T('Kafadan hesabı: **72’yi orana böl**, kaç yılda ikiye katlandığını bul. %8 ile 72 ÷ 8 = 9 yıl. Aynı şey enflasyon için de geçerli: %36 enflasyonda paran 2 yılda **yarıya** iner.',yeni=1,k=ob('kutu',240,120,w=280,h=80,t='72 ÷ oran = yıl',c='#f2d9a8',z1=26))),
 eski('zaman2',h='Ne kadar sürer?',b='Gri alan senin yatırdığın, yeşil çizgi toplam. Rakamlar enflasyon düşülmüş, yani **bugünün parasıyla**. Ayda 2.000 ₺, yılda %5 ile **1 milyon ₺** kaç yılda olur?'),
 eski('zaman3',h='Sekiz yıl geç başladın',b='Hedef yine 1 milyon ₺ ve %5; ama artık **15 yılın** var. Ayda en az ne kadar?'),
 S('Tanıdığın biri “ayda %10 garanti” diyor. 72 kuralıyla bak: paran kaç ayda ikiye katlanır, bu ne anlatır?',['7 ayda; bu kadar hızlısını kimse garanti edemez, kaçarım','72 ayda; makul, biraz koyarım','7 yılda; normal bir yatırım','10 ayda; riskli ama denenir'],'72 ÷ 10 ≈ 7 ay, yılda üç kattan fazla. Dünyanın en iyi yatırımcıları uzun vadede yılda %20’yi zor geçer. “Garanti” ile “yüksek” yan yana geliyorsa dolandırıcılıktır.'),tag='Yap')

enf=D('eriyen','Faiz mi, enflasyon mu?',9,
 A('Kazanırken kaybetmek',
  T('Enflasyon: aynı para, daha **küçük** alışveriş sepeti. Geçen yıl 1.000 liraya dolan sepet bu yıl 1.300 istiyorsa enflasyon %30’dur.',a=ob('cuval',130,220,s=2,t=''),at=yazi(130,250,'geçen yıl 1.000 ₺',16),b=ob('cuval',350,220,s=1.5),bt=yazi(350,250,'bu yıl 1.000 ₺',16)),
  T('Bankaya koydun, %25 faiz aldın. 1.000 lira 1.250 oldu. Sepet ise 1.300. Rakam büyüdü, sepet **küçüldü**.',yeni=1,a=cb(130,125,'paran','1.250',c='#5f9f68'),b=cb(330,130,'sepet','1.300',c='#c0392b')),
  T('Enflasyon düşülünce kalan gerçek kazanca **reel getiri** denir. Kabaca faizden enflasyonu çıkar. Eksiyse paran eriyor demektir.',y=yazi(240,40,'reel ≈ 25 − 30 = −5',22,KR))),
 A('İlandaki rakam eline geçmez',
  T('Banka vitrini: “**%38** faiz!” Bu **yıllık** ve **brüt**. Bir ay için kabaca on ikide birini alırsın, ondan da **stopaj** kesilir.',k=ob('kutu',240,130,w=260,h=110,t='%38\nyıllık, brüt',c='#f2d9a8',z1=28)),
  T('**Stopaj**, bankanın faizinden senin adına kestiği vergi. 2026’da kısa vadeli TL mevduatta %17,5. Oran değişir; hesap açarken sor.',yeni=1,a=cb(130,152,'brüt','%38'),b=cb(330,125,'net','%31',c='#5f9f68'),y=yazi(240,40,'stopaj %17,5 gitti',18,KR))),
 dict(t='estimate',q='Başka bir banka yıllık brüt %40 veriyor, stopaj %17,5. Net faiz yüzde kaç?',min=20,max=45,step=1,answer=33,tol=1,unit='%',ex='40 × 0,825 = 33. Enflasyon %30 ise gerçekten kazandığın 2–3 puan. Vitrindeki 40 ile 33 arasındaki fark, bankaları karşılaştırırken de geçerli: **neti** sor.'),
 A('Devletin koyduğu pay',
  T('**BES** (bireysel emeklilik) ile yatırdığın TL’nin üstüne devlet 2026’da **%20** ekliyor. 2025’te bu oran %30’du. 1.000 yatırırsan 200 eklenir.',a=cb(170,120,'sen','1.000'),b=cb(300,24,'devlet','+200',c='#5f9f68')),
  T('Karşılığı: para **uzun** kalır. Devlet payının tamamı ancak emeklilikte senin olur; 3 yıldan önce çıkarsan hiçbirini alamazsın. Yakında lazım olacak para oraya girmez.',yeni=1,a=cb(80,2,'3 yıldan az','0',c='#c0392b'),b=cb(180,25,'3 yıl','%15'),c=cb(280,58,'6 yıl','%35'),d=cb(380,100,'10 yıl','%60',c='#5f9f68'))),
 S('Enflasyon %30. Elif’in 50.000 lirası vadesiz hesapta, faiz %0 duruyor: “en azından riski yok” diyor. Ne demeli?',['Risksiz değil: bir yılda alım gücünün dörtte birine yakını kesin gider','Doğru, faiz almayan para erimez','Doğru, banka batmadıkça güvende','Zarar ancak parayı çekerse olur'],'50.000 ÷ 1,30 ≈ 38.500 liralık alışveriş gücü kalır. Belirsiz olan risk değil, **kesin** kayıp.'),tag='Yap')

nerede=D('nerede','Birikim nerede dursun?',9,
 A('Risk ne demek?',
  T('İki yatırım, ikisi de ortalama aynı büyüsün. Biri düz gidiyor, öteki bir yıl **+%40**, ertesi yıl **−%30**. **Risk**, sonucun ne kadar savrulduğudur.',a=ob('cizgi',50,200,x2=430,y2=130,c='#5f9f68',w=6),b=ob('cizgi',50,200,x2=140,y2=90,c='#c0392b',w=5),c=ob('cizgi',140,90,x2=230,y2=210,c='#c0392b',w=5),d=ob('cizgi',230,210,x2=330,y2=70,c='#c0392b',w=5),e=ob('cizgi',330,70,x2=430,y2=130,c='#c0392b',w=5)),
  T('Savrulma, **ne zaman** lazım olduğuna göre iyi ya da kötüdür. 20 yılın varsa bekler, toparlanır. Üç ay sonra lazımsa tam çukurda satmak zorunda kalabilirsin.',yeni=1,k1=ob('kutu',130,90,w=170,h=54,t='yakında lazım'),o1=ok(220,90,285,90),r1=ob('kutu',375,90,w=160,h=54,t='az savrulan',c='#dcefdf'),k2=ob('kutu',130,190,w=170,h=54,t='20 yıl sonra'),o2=ok(220,190,285,190),r2=ob('kutu',375,190,w=160,h=54,t='savrulsa da olur',c='#f2d9a8')),
  T('Tek bir şirketin hissesi batabilir. Yüzlerce şirkete bölünen bir **fonda** biri batınca fark etmezsin. Riski azaltmanın en ucuz yolu **bölmek**.',yeni=1,a=ob('kutu',120,130,w=90,h=90,t='tek\nşirket',c='#f6d9cf'),**{f'f{i}':ob('kutu',290+(i%5)*34,100+(i//5)*34,w=28,h=28,c='#dcefdf') for i in range(15)})),
 dict(t='anlat',h='Adlarını duyduğun yerler',bicim='kartlar',b='Her kartta aynı üç soru: nereden kazanır, ne kadar savrulur, parayı ne zaman geri alırsın?',beats=[
  dict(t='Vadeli mevduat',yeni=1,i='banka faiz verir',b='Parayı belli bir gün için bankaya verirsin, **faiz** alırsın. Tutar bellidir, savrulmaz; devlet güvencesinin bir üst sınırı vardır. Vadesinden önce çekersen faiz yanar. Zayıf yanı: faiz enflasyonun altında kalırsa para **erir**.',a=dict(k1=ob('kutu',240,80,w=320,t='savrulma: çok az',c='#dcefdf',z1=19),k2=ob('kutu',240,150,w=320,t='geri alma: vade günü',c='#fff1cc',z1=19),k3=ob('kutu',240,220,w=320,t='tehlikesi: enflasyon',c='#f6d9cf',z1=19))),
  dict(t='Yatırım fonu',yeni=1,i='paran bir havuza girer',b='Binlerce kişinin parası bir havuzda toplanır, yönetici onu dağıtır. **Para piyasası fonu** kısa vadeli kâğıtlar alır, neredeyse hiç savrulmaz. **Hisse fonu** şirketlere ortak olur, çok savrulur. Adına değil **içindekine** ve yıllık **yönetim ücretine** bak.',a=dict(k1=ob('kutu',240,80,w=340,t='para piyasası fonu: sakin',c='#dcefdf',z1=19),k2=ob('kutu',240,150,w=340,t='hisse fonu: dalgalı',c='#f6d9cf',z1=19),k3=ob('kutu',240,220,w=340,t='sor: yönetim ücreti kaç?',c='#fff1cc',z1=19))),
  dict(t='Altın ve döviz',yeni=1,i='fiyat farkı',b='İkisi de sana **faiz ya da kâr payı ödemez**; kazanç yalnız fiyat artarsa olur. Lira değer kaybederken koruyabilir, sonra yıllarca yerinde sayabilir. Kuyumcuda ve bankada **alış ile satış arasındaki farka** bak: bugün alıp bugün satsan bile o kadar kaybedersin.',a=dict(k1=ob('kutu',130,140,w=180,h=90,t='satış fiyatı\nsen alırken',c='#f6d9cf',z1=19),k2=ob('kutu',350,140,w=180,h=90,t='alış fiyatı\nsen satarken',c='#dcefdf',z1=19),y=yazi(240,240,'aradaki fark kuyumcunun, bankanın',17,TR))),
  dict(t='Hisse senedi',yeni=1,i='bir şirkete ortaklık',b='Şirketin küçük bir parçası senindir. Şirket büyürse fiyatı artar, bazıları her yıl **kâr payı** dağıtır. Tek bir şirket batabilir de. Yarın lazım olacak para için değil, **uzun yıllar** bekleyebilecek para için.',a=dict(k1=ob('kutu',240,80,w=320,t='savrulma: çok',c='#f6d9cf',z1=19),k2=ob('kutu',240,150,w=320,t='kazanç: fiyat + kâr payı',c='#dcefdf',z1=19),k3=ob('kutu',240,220,w=320,t='süre: uzun',c='#fff1cc',z1=19))),
  dict(t='Ev',yeni=1,i='kira ve değer',b='Kira getirir, değeri artabilir, içinde de oturabilirsin. Ama **bir parçasını satamazsın**: paraya çevirmek aylar sürer. Tapu harcı, bakım, boş kaldığı aylar ve vergi hesaba katılmadan kazancı olduğundan iyi görünür.',a=dict(h=ob('ev',140,220,s=1.1),k=ob('kutu',350,110,w=190,h=70,t='satması aylar sürer',c='#f6d9cf',z1=18),k2=ob('kutu',350,200,w=190,h=70,t='masrafı hesaba kat',c='#fff1cc',z1=18)))]),
 eski('nerede2',h='Hepsi tek hissede',b='Kırmızı çubuklar: 10 yıl sonra başlangıçtan **az** paranın kaldığı gidişatlar. Dağılımı değiştir, kırmızılara bak.'),
 eski('nerede3',h='10 yıllık para',b='En kötü %10’luk durumda bile **90.000 ₺** kalsın, ortada **140.000 ₺** olsun.'),
 eski('nerede4',h='3 yıl sonra ev peşinatı',b='Süre kısa. En kötü %10’luk durumda en az **94.000 ₺**, ortada **105.000 ₺** olsun.'),
 S('Elif’in dört parası var. Hangisi hisse fonuna en uygun?',['20 yıl dokunmayacağı 1.000 ₺’lik aylık birikim','Üç ay sonra vereceği kira depozitosu','Kötü gün fonu','Gelecek yazın tatil parası'],'Ötekilerin tarihi yakın: piyasa o hafta düşükse zararla satar. Yirmi yıl, birkaç kötü yılı atlatmaya yeter.'),tag='Yap')

tuzak=D('dolandirici','Telefondaki ses',9,
 A('Acele, korku, gizlilik',
  T('Dolandırıcının aracı bilgisayar değil, **duygun**. Önce korkutur: “Hesabınızdan para çekiliyor!”',zem=ZEMIN,a=kisi(110,c='#4a4a52',t='ses'),b=ob('balon',160,100,t='Hesabınız\nboşaltılıyor!'),e=kisi(370,**ELIF,yuz='saskin',t='Elif')),
  T('Sonra **acele** ettirir, ardından yalnız bırakır: “Kapatmayın. Kimseye söylemeyin, soruşturma gizli.”',b=dict(t='Kapatmayın!\nKimseye söylemeyin')),
  T('Gerçek banka, polis ya da savcı telefonda **şifre, kod, para** istemez. Numara gerçek görünebilir; taklit edilir. Kapat, kartın arkasındaki numarayı **sen** ara.',b=None,a=dict(o=0.35),y=yazi(230,90,'kapat, sen ara',22,YS))),
 dict(t='fmsort',q='Telefonuna düşenler',b='Hepsi aynı gün geldi. Hangisi gerçek, hangisi tuzak?',bins=[dict(k='ok',n='Gerçek olabilir'),dict(k='bad',n='Tuzak')],items=[
  dict(i='💬',t='“Kargonuz adres eksikliğinden bekliyor. 4,90 ₺ ödeyin: kargo-tr-odeme.co”',a='bad',ex='Amaç 4,90 değil, girdiğin kart bilgisi. Kargoyu firmanın kendi uygulamasından, takip numaranla sor.'),
  dict(i='💬',t='“1.250 ₺ harcama yapıldı. İşlem size ait değilse kartınızın arkasındaki numarayı arayın.”',a='ok',ex='Link yok, kod istemiyor, seni kendi bildiğin numaraya yönlendiriyor. Yine de mesajdan değil, kartın arkasından ara.'),
  dict(i='📞',t='“Savcılıktan arıyorum, adınıza hesap açılmış. Paranızı güvenli hesaba aktarın.”',a='bad',ex='“Güvenli hesap” diye bir şey yoktur. Devlet kimseden para aktarmasını istemez.'),
  dict(i='💬',t='“Onay kodunuz 481 902. Bu kodu kimseyle paylaşmayın.” (Az önce alışveriş yaptın.)',a='ok',ex='Kendi başlattığın işlemin kodu. Hiçbir şey yapmadan gelirse biri şifreni bulmuş demektir: şifreni değiştir.'),
  dict(i='🟢',t='Kuzeninin yeni numarasından: “Telefonum bozuldu, acil 8.000 ₺ lazım, akşam veririm.”',a='bad',ex='Eski numarasından ara ya da yalnız onun bileceği bir şey sor. Sesli mesaj da kanıt değil: ses taklit edilebiliyor.'),
  dict(i='🛒',t='İlandaki satıcı: “Kapora gönderin, başkası bakıyor, size ayırayım.” Fiyat piyasanın yarısı.',a='bad',ex='Ucuz, acele ve kapora: üçü bir arada. Görmediğin mala para gönderme; güvenli ödeme sistemi dışına çıkma.')]),
 A('Çabuk zengin ol',
  T('“Ayda %15 kazandırıyor, bak ben üç aydır alıyorum.” Arkadaşın yalan söylemiyor: ona **gerçekten** ödüyorlar.',zem=ZEMIN,a=kisi(120,c='#3f6fa8',t='arkadaşın'),b=ob('balon',170,100,t='Üç aydır\nalıyorum!'),p=ob('para',250,230,n=4)),
  T('Ama ödenen para kazanç değil, **sonradan girenlerin parası**. Yeni giren oldukça döner. Giriş yavaşladığı gün biter; son girenler her şeyini kaybeder. Adı **saadet zinciri**.',yeni=1,k=ob('kalabalik',110,232,n=9,t='yeni girenler'),o=ok(190,190,280,190,'parası'),e=ob('kalabalik',360,232,n=4,t='eskiler: “kazanç”'),zem=ZEMIN),
  T('Üç işaret: **garanti** yüksek getiri, “birini getir, prim al”, neye yatırıldığının belirsizliği. Şirketin izni var mı, **SPK**’nın listesinden bakılır.',yeni=1,k1=ob('kutu',240,70,w=300,t='garanti getiri',c='#f6d9cf'),k2=ob('kutu',240,130,w=300,t='adam getirene prim',c='#f6d9cf'),k3=ob('kutu',240,190,w=300,t='nasıl kazandığı belirsiz',c='#f6d9cf'))),
 karar('Annenin telefonu',
  dict(z='Salı, 14.10',b='Annen arıyor, sesi titriyor: “Bankadan arıyorlar, öteki telefonda bekliyor. Kod geldi, okuyayım mı?”',
   a=dict(zem=ZEMIN,a=kisi(120,c='#7a5a7a',kad=1,sac='#8a8f96',yuz='saskin',t='annen'),b=kisi(360,**ELIF,t='sen')),
   o=[['“Okuma, hemen kapat, ben bankayı arıyorum”','Kapattı. Karşıdaki iki kez daha aradı, açmadı.',1],['“Hangi banka, ne istiyorlar?” diye sorarım','Anlatırken öteki telefondaki ses bağırdı: “Süreniz doluyor!” Kodun ilk üç hanesini okudu.',1]]),
  dict(z='14.25',b='Annen kodu tam okumadığını söylüyor, ama emin değil. Kart bilgilerini de vermiş olabilir.',
   o=[['Yarın bankaya uğrarız','Akşam 9.400 ₺ çekilmişti.','son','Geç kaldı'],['Kartın arkasındaki numarayı arayıp kartı kapattırır, şifreyi değiştiririz','Kart dört dakikada kapandı. Bir deneme reddedilmiş.','son','Yetişti']]),
  ex='Olduysa utanma, **hemen** davran: kartı kapat, bankaya itiraz et, savcılığa ya da polise başvur. Bugün annenle bir kural koyun: kod soran olursa önce seni arasın.'),tag='Yap')

yaz('para',[('Bölüm 1: Paranın yolu','Maaştan kasaya: bordro, bütçe, etiket.',[nereye,sizinti,bordro,fiyat]),('Bölüm 2: Borç','Kart, taksit, kredi ve kötü gün parası.',[kart,taksit,kredi,fon]),('Bölüm 3: Büyük kararlar','Ev, araba, sigorta.',[ev,araba,sigorta]),('Bölüm 4: Büyütmek','Zaman, enflasyon, risk.',[zaman,enf,nerede]),('Bölüm 5: Korumak ve konuşmak','Dolandırıcı, satıcı, işveren, arkadaş.',[tuzak,hak,isten,konus]),('Bölüm 6: Hepsi bir arada','Elif’in bir yılı senin elinde.',[yil])],
 sub='Elif’in maaşı ayın yirmisinde bitiyor. Bordrosunu çöz, kartını kapat, kredinin içini gör, evi ve arabayı hesapla, hakkını iste, sonra bir yılını sen yönet. Türkiye’nin 2027’ye girerken geçerli kurallarıyla.',
 review=[dict(k='Birikim ne zaman ayrılır?',v='Maaş gelince, harcamadan önce.'),dict(k='Asgari ödeme',v='Borcun %20–40’ı. Cezayı önler, borcu bitirmez; kalana faiz işler.'),dict(k='Hangi borç önce?',v='Hepsinin taksitini yatır, fazlasını en yüksek faizliye ver.'),dict(k='Taksit ne zaman mantıklı?',v='Vade farksızsa, peşin indirimi yoksa ve para zaten hesabındaysa.'),dict(k='Acil fon',v='Önce bir aylık, sonra 3–6 aylık gider. Hemen çekilebilen yerde.'),dict(k='72 kuralı',v='72 ÷ oran = ikiye katlanma yılı. Enflasyonda yarıya inme yılı.'),dict(k='İlandaki faiz',v='Yıllık ve brüt. Stopajı düş, sonra enflasyonla karşılaştır.'),dict(k='Yakında lazım olan para',v='Değeri az oynayan yerde durur; hisseye uzun vadeli para girer.'),dict(k='Bankadan aradığını söyleyen ses',v='Kod, şifre, para istenmez. Kapat, kartın arkasındaki numarayı sen ara.'),dict(k='Saadet zinciri',v='Garanti yüksek getiri, adam getirene prim, belirsiz kazanç.'),dict(k='Net maaş neden yıl içinde düşer?',v='Biriken kazanç üst vergi dilimine geçer; ocakta sıfırlanır.'),dict(k='Birim fiyat',v='Fiyat ÷ miktar. Etiketteki küçük yazı; “ekonomik boy” her zaman ucuz değildir.'),dict(k='Kredi teklifleri nasıl karşılaştırılır?',v='Toplam geri ödeme ve yıllık maliyet oranıyla, ilandaki faizle değil.'),dict(k='Neyi sigortalamalı?',v='Başına gelince altından kalkamayacağını. Küçük hasarı kendin karşıla.'),dict(k='Cayma hakkı',v='İnternetten alışverişte 14 gün. Mağazadan alınan sağlam malda yok.'),dict(k='İşten çıkarılınca',v='İstifa imzalama; kıdem, ihbar ve 30 gün içinde İŞKUR başvurusu.')])
