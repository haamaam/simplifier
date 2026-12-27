"""Balık tutmak, birinci yarı. Boy, adet ve dönem rakamları: 6/2 numaralı amatör tebliğ (RG 11.8.2024, 32629) ve 16.9.2026 değişikliği."""
from ortak import *
F=FF('blk-')
BM='#7f97a8'
DZ=dict(zf=ob('fon',240,145,z=-9,c='#dcebf5'),zz=ob('zemin',240,238,z=-8,c='#8a8f96'))
KS=dict(zf=ob('fon',240,145,z=-9,c='#dcebf5'),zs=ob('kutu',240,222,z=-8,w=520,h=70,t='',c='#4d8fb0',cc='#4d8fb0'),zz=ob('zemin',240,238,z=-7,c='#dfcb96'))
YAKA=dict(ky=ob('kutu',40,235,z=-6,w=190,h=220,t='',c='#8a7550',cc='#8a7550'))
def bal(x,y,w=120,c=BM,**k): return ob('blbalik',x,y,w=w,c=c,**k)
def su(ust=130): return derin(ust,'#4d8fb0','#dcebf5')
def tak(tip,**k): return dict(t=ob('bltakimc',240,145,tip=tip,**k))
def dg(tip,ad): return dict(d=ob('bldugum',240,145,tip=tip,ad=ad))
def ol(v=''): return dict(o=ob('blolta',240,145,vur=v))

# ───────── 1
ilk=D('ilk','İskelede ilk akşam',9,
 A('Kovadaki sekiz istavrit',
  T('Cumartesi, akşamüstü. İskelede yan yana on kişi. Yanındaki amcanın kovasında **sekiz istavrit** var, senin elinde ödünç bir kamış. Ucundaki takımda altı iğne, altısında da küçük bir tüy.',**DZ,a=kisi(120,238,c='#4a6a8a',yuz='saskin',t='sen'),b=kisi(300,238,c='#6a5a3a',sac='#8a8f96',sapka='kasket',t='amca'),k=ob('cuval',400,238,c='#5a8ab0')),
  F('Tutmaya çalıştığın balık bu: **istavrit**. Yıl boyu kıyıya gelir, sürüyle gezer, küçük ve parlak her şeye saldırır. İlk balık için daha iyisi yok.','istavrit'),
  T('Amca iki şey söyledi: “Dibe indir, sonra **yavaşça** yukarı çek. Balığın hangi derinlikte olduğunu bulana kadar bırakma.” On beş dakika sonra kamışın ucu üç kez hızlı hızlı titredi.',yeni=1,**tak('capari'))),
 B('soru','Başlamadan akla gelenler',
  ZZ('İzin ya da belge gerekiyor mu?','Olta ile avlanan Türkiye vatandaşı için **zorunlu değil**. Tarım müdürlüğünden isteyerek alınan bir belge var; olta için şart koşulmuyor. Tüfekle dalarak avlanmanın kuralları ayrıdır.',b=ob('belge',240,140,w=170,h=170,t='Amatör\nBalıkçı',z1=20)),
  ZZ('Ne almam gerek?','İskelede başlamak için: orta boy bir kamış ve makine seti, bir makara misina, bir iki hazır takım, birkaç kurşun. Pahalı kamış balık tutmaz; **doğru yer** tutar. İlk gün için ödünç almak en iyisi.',a=cb(120,70,'set','kamış + makine'),b=cb(240,25,'takım','misina, iğne',c='#e0a030'),c=cb(360,15,'yem','',c='#c9b89a')),
  ZZ('Tuttuğumu satabilir miyim?','Hayır. Amatörün balığı **satılmaz**; yenir, paylaşılır ya da bırakılır. Kural kitabının ilk cümlelerinden biri bu.',**DZ,a=kisi(150,238,c='#4a6a8a'),b=ob('cuval',240,238,c='#5a8ab0'),x=ob('carpi',350,160,w=30)),
  ZZ('Ya hiç tutamazsam?','Olur, sık olur. Bu kursun işi bunu azaltmak: **hangi balık, nerede, ne zaman, neye** gelir? Yanındaki amca sekiz tuttuysa şanslı olduğu için değil, bunları bildiği içindir.',**DZ,a=kisi(240,238,c='#4a6a8a',yuz='mutlu'))),
 karar('Titreşim geldi',
  dict(z='Kamış titriyor',b='Ucunda üç hızlı vuruş. Kalbin çarpıyor.',a=dict(**DZ,a=kisi(120,238,c='#4a6a8a',yuz='saskin',t='sen'),b=ob('balon',260,90,t='Tık tık tık!')),
   o=[['Kamışı var gücümle havaya kaldırırım','İstavritin ağzı incedir: iğne **yırtıp çıktı**. Küçük balıkta kısa bir bilek hareketi yeter.'],['Kısa bir bilek hareketi, sonra durmadan sararım','İğne oturdu. Sarmaya devam et; çaparide ilk balığın çırpınışı ötekileri de **çağırır**, takım dolabilir.']]),
  dict(z='Üç balık geldi',b='Üçü parmak kadar, **9 santim**. Kovadaki sekiz balık bir karış.',a=dict(b=None,c=bal(280,130,60),d=bal(360,150,60),e=bal(290,175,60)),
   o=[['Hepsini kovaya atarım','İstavritin yasal en küçük boyu **12 santim**. Bu üçü daha hiç yumurta bırakmamış.','son','Yanlış kovaya'],['Elimi ıslatıp bırakırım','Kuru el, balığın üstündeki koruyucu **sümüğü** soyar. Islak elle, suya yakın, çabuk.','son','Gelecek yıla']]),
  ex='O akşam: dört istavrit, iki dolaşık, bir kayıp kurşun. Tam olması gerektiği gibi bir **ilk gün**.'))

# ───────── 2
olta=D('olta','Kamış, makine, misina',11,
 B('adim','Takımın parçaları',
  dict(b='Bu, işe en çok yarayan takım: **spin** kamışı ve açık makara. Kıyıdan, iskeleden, gölden her yerde kullanılır. Parçalara sırayla dokun.',a=ol()),
  dict(t='Kamış',b='Gövdesinde iki sayı yazar. **Boy**: 2,40 ile 2,70 metre kıyı için iyi. **Atar**: “10–30 g” gibi; kaç gramlık kurşunu ya da sahte balığı fırlatmak için yapıldığını söyler. Sınırın çok üstünü atarsan kırılır.',a=ol('kamis')),
  dict(t='Uç',b='İnce uç, vuruşu gösteren **göstergedir**. Ucu çabuk eğilen kamış (hızlı aksiyon) vuruşu iyi hissettirir; baştan sona eğilen (yavaş aksiyon) ağzı ince balığı kaçırmaz.',a=ol('uc')),
  dict(t='Halkalar',b='Misina bunların içinden kayar. Biri çatlarsa misinayı **keser**. Ayda bir pamukla sil: pamuk takılıyorsa çatlak vardır.',a=ol('halka')),
  dict(t='Makine',b='Sayısı boyunu söyler: **2500–4000** kıyı için rahattır. Yanındaki 5,2:1 gibi oran, kolu bir çevirince kafanın kaç tur attığıdır.',a=ol('makine')),
  dict(t='Fren',b='En önemli düğme. Balık belli bir güçten fazla çekerse makine misina **verir**, kopmaz. Nasıl ayarlanacağını balık oltadayken göreceksin.',a=ol('fren')),
  dict(t='Misina',b='Kafaya, kenarından **iki milimetre** aşağıya kadar sarılır. Azsa uzağa gitmez, çoksa atarken yumak olur.',a=ol('misina')),giris=1),
 A('Misinanın iki sayısı',
  T('Makarada **0,25 mm · 5,5 kg** yazar. İlki kalınlık, ikincisi kopana kadar çektiği yük. Kalın sağlamdır, ama balık daha kolay **görür** ve daha yakına atarsın.',a=kt(240,130,'0,25 mm\n5,5 kg',240,120,'#fffdf6',z1=36)),
  T('Kalınlık iki katına çıkınca güç **dört katına** yakın artar, çünkü kesit alanı büyür. 0,20 mm yaklaşık 3,5 kg; 0,40 mm yaklaşık 13 kg.',yeni=1,a=ob('daire',150,140,w=22,c='#5f9fc0'),b=ob('daire',330,140,w=44,c='#5f9fc0'),t1=yazi(150,230,'0,20 · 3,5 kg',18,G1),t2=yazi(330,230,'0,40 · 13 kg',18,G1)),
  T('Üç tür var. **Naylon** ucuzdur, biraz esner: yeni başlayana. **Fluorokarbon** suda zor görünür, serttir: son bir iki metre için. **Örgü ip** üç kat güçlüdür, esnemez: her tıklamayı hissedersin.',yeni=1,a=kt(90,130,'naylon\nesner',130,90,'#dfe6f2'),b=kt(240,130,'fluoro\ngörünmez',130,90,'#dcefdf'),c=kt(390,130,'örgü\nesnemez',130,90,'#fff1cc'))),
 tani('Dükkânda',
  q3('İskeleden istavrit, mevsiminde biraz da lüfer istiyorsun. Tek takım alacaksın. Hangisi?',dict(**ol()),['2,40 m, atar 10–30 g, 3000 makine, 0,25 misina','3,90 m, atar 100–250 g, 8000 makine, 0,50 misina','1,60 m, atar 1–5 g, 1000 makine, 0,12 misina'],'Orta takım her işi **biraz** yapar. İkincisi dalgalı kumsal, üçüncüsü dere alabalığı içindir.',['','Kolun yorulur, küçük balığı hissetmezsin.','30 gramlık kurşunu atınca kırılır.']),
  q3('Amca eski misinasını gösteriyor: rengi solmuş, makaradan **yay gibi** kıvrılarak çıkıyor. Ne dersin?',dict(a=ob('halka',240,140,w=50,c='#b9c6cc'),b=ob('halka',270,150,w=40,c='#b9c6cc'),c=ob('halka',215,155,w=36,c='#b9c6cc')),['Değişmeli: güneş ve yük zayıflatmış','Kalınlaşmış, daha da sağlam','Isıtılırsa eskisi gibi olur'],'Naylon güneşte **yaşlanır**. Sık çıkan yılda bir, en azından ilk otuz metresini keser. Kesilen misina denize atılmaz: yüzlerce yıl kalır, kuş ve kaplumbağa boğar.',['','Kalınlaşmaz; esnekliğini yitirir.','Isı naylonu daha da zayıflatır.'])),tag='Öğren')

# ───────── 3
dugum=D('dugum','İki düğüm yeter',9,
 A('Zincirin zayıf halkası',
  T('5,5 kiloluk misinan var. Kötü bir düğüm onu **üçe** indirir. Balıkların çoğu misina koptuğu için değil, **düğüm kaydığı** için kaçar.',a=cb(140,150,'misina','5,5 kg',c='#5f9fc0'),b=cb(330,82,'kötü düğüm','3 kg',c='#c8553d')),
  T('Neden? Düğüm sıkışırken misina kendi üstüne sürtünür ve **ısınır**; naylon ısıda zayıflar. Bu yüzden değişmeyen bir kural var: sıkmadan önce **ıslat**. Tükürük yeter.',yeni=1,**dg('klinc',4))),
 B('adim','Geliştirilmiş kıskaç düğümü',
  dict(b='İğneyi, fırdöndüyü, sahte balığı bağlamak için. Naylonda ve fluorokarbonda çok sağlam. Kırmızı olan, elindeki **kısa uç**. Yanına bir ip ve bir anahtar al, birlikte yap.',a=dg('klinc',0)),
  dict(t='Geçir',b='Ucu halkadan geçir, on beş santim payı kalsın.',a=dg('klinc',0)),
  dict(t='Dola',b='Kısa ucu ana misinanın çevresine **beş altı kez** dola.',a=dg('klinc',1)),
  dict(t='Küçük ilmek',b='Geri dön, halkanın hemen dibinde oluşan **küçük boşluktan** geçir.',a=dg('klinc',2)),
  dict(t='Büyük ilmek',b='Şimdi oluşan büyük ilmeğin içinden de geçir. “Geliştirilmiş” dedikleri bu son geçiş: kaymayı önler.',a=dg('klinc',3)),
  dict(t='Islat ve çek',b='Islat. Ana misinayı **yavaşça** çek; halkalar yan yana dizilsin, üst üste binmesin. Ucu iki milimetreden kes.',a=dg('klinc',4)),giris=1),
 A('Gerçeğine bak',
  F('Kalın iple, sıkılmamış hâli. Solda halka, ortada **dolamalar**, üstte uç büyük ilmekten geçmiş. Ekrandakiyle aynı sırayı bulabiliyor musun?','clinch')),
 B('adim','Palomar düğümü',
  dict(b='**Örgü ipte** kıskaç kayar; palomar kaymaz. Hem de daha kısa: üç hareket. İp iki kat tutulduğu için biraz fazla ip ister.',a=dg('palomar',0)),
  dict(t='İki kat geçir',b='İpi ikiye katla, katlı ucu halkadan geçir.',a=dg('palomar',1)),
  dict(t='Gevşek düğüm at',b='Katlı ipin tümüyle basit bir düğüm yap. **Sıkma**; iğne ucunda sallanıyor.',a=dg('palomar',2)),
  dict(t='İğneyi ilmekten geçir',b='Ucundaki ilmeği aç, **iğnenin tamamını** içinden geçir.',a=dg('palomar',3)),
  dict(t='Islat ve çek',b='İki ipi birden çek. Ucu kes.',a=dg('palomar',4)),giris=1),
 dict(t='order',q='Kıskaç düğümünü sırala',items=['Ucu halkadan geçir','Ana misinaya beş altı kez dola','Halkanın dibindeki küçük boşluktan geçir','Büyük ilmeğin içinden geçir','Islat ve yavaşça çek'],ex='Elinle de yaptıysan bir hafta her akşam üç kez tekrarla. Karanlıkta, soğukta, **ıslak elle** yapabildiğin gün öğrenmişsindir.'),
 tani('Hangi düğüm, hangi hata?',
  q3('Örgü ipe kıskaç düğümü attın, çektin: düğüm **kayıp açıldı**. Neden?',dict(**dg('klinc',2)),['Örgü ip kaygan; palomar gerekir','İp çok kalın; daha incesi gerekir','Çok ıslattın; kuru olmalıydı'],'Örgü ip neredeyse sürtünmesizdir. Palomar’da ip **iki kat** olduğu için kendini kilitler.',['','Kalınlık kaymayı açıklamaz.','Islatmak zayıflatmaz; tersine korur.']),
  q3('Naylonda düğümü sıkınca yanında ipin **kıvırcıklaştığını** gördün. Ne olmuş?',dict(a=ob('cizgi',40,140,x2=230,y2=140,c='#2f55c8',w=5),b=ob('halka',250,128,w=16,c='#2f55c8'),c=ob('halka',274,152,w=14,c='#2f55c8'),d=ob('halka',300,130,w=16,c='#2f55c8'),e=ob('halka',322,150,w=12,c='#2f55c8')),['Kuru sıkıldı, sürtünmeden yandı','Misina sahteydi','İğnenin halkası küçüktü'],'Kıvırcık yer, ısıdan zayıflamış yerdir. Kes ve **yeniden** bağla; o kırk saniye, günün en iyi balığı eder.',['','En iyi misina da kuru sıkılırsa yanar.','Halkanın boyu ipi kıvırcıklaştırmaz.'])),tag='Yap')

# ───────── 4
takim=D('takim','İğne, kurşun, şamandıra',11,
 B('kartlar','Ucundaki dört parça',
  F('Numarası **büyüdükçe iğne küçülür**: 12 numara, 6 numaradan ufaktır. 1’den sonra sıra döner: 1/0, 2/0… büyüyerek gider. Ağzı küçük kefal için 10–12, çipura için 4–1, lüfer için 1/0–3/0.','igne','İğne','numara ters çalışır'),
  F('Yemi dibe indirir ve uzağa taşır. Akıntı ve dalga arttıkça ağırlaşır: durgun gölde 10 gram, Boğaz’da 100 gramın üstü. Kural: yerinde **duran en hafif** kurşun.','kursun','Kurşun','yettiği kadar'),
  ZZ('Fırdöndü','İki halkası birbirinden bağımsız döner. Yem dönerken misina **burulmasın** diye ana misina ile köstek arasına konur. Klipsli olanı, sahte balığı düğüm atmadan değiştirtir.',i='burulmayı önler',a=ob('daire',240,140,w=16,c='#c9ced6'),b=ob('halka',205,140,w=18,c='#8a8f96'),c=ob('halka',275,140,w=18,c='#8a8f96')),
  ZZ('Köstek','Ana misinadan ayrılan, ucunda iğne olan **ince parça**. Bilerek ana misinadan zayıf seçilir: takılınca yalnız o kopar, takımın kalanı geri gelir.',i='kopsun diye ince',a=ob('cizgi',100,80,x2=380,y2=80,c='#5f9fc0',w=6),b=ob('cizgi',240,80,x2=240,y2=200,c='#9fc6d8',w=3),t1=yazi(120,60,'ana misina 0,28',15,G1,x2=0),t2=yazi(330,170,'köstek 0,20',15,G1))),
 B('kartlar','Beş takım, beş iş',
  dict(t='Çapari',i='sürü balığı, dikine',b='Tek ipte tüylü birçok iğne, en altta kurşun. Dikine indirilip çekilir. İstavrit, uskumru, kolyoz. Tüzük: en çok **15 iğne**.',yeni=1,a=tak('capari')),
  dict(t='Dip takımı',i='yem yerde bekler',b='Kurşun dibe oturur, yem yanında durur. Kamış sehpada, ucuna bakılır. Çipura, karagöz, mırmır, sazan.',yeni=1,a=tak('dip')),
  dict(t='Şamandıra',i='yem ortada asılı',b='Yem istediğin derinlikte **asılı** kalır; şamandıra batınca vuruş var demektir. Kefal, tatlı su kefali, kızılkanat. Derinliği sen ayarlarsın.',yeni=1,a=tak('samandira')),
  dict(t='Spin',i='at, çek',b='Yem yok: **yaralı balık** gibi yüzen sahte bir balık. Sürekli atılıp çekilir. Levrek, lüfer, turna, alabalık.',yeni=1,a=tak('spin')),
  dict(t='Zoka',i='dişli balığa',b='Kurşun başlı, uzun saplı iğne ve üstüne sarılı balık eti. Önünde **tel ya da kalın misina**: lüferin dişi inceyi keser.',yeni=1,a=tak('zoka')),b='Her birinde sor: yem nerede duruyor, kim hareket ettiriyor?'),
 dict(t='bltakim',h='Takımı sen kur',tur=[
  dict(b='**Durgun bir göl**, akşamüstü. Hedef sazan: dipte beslenir, güçlüdür, ağzı etli.',kat=[
   dict(ad='Yem nerede dursun?',o=[['Dipte',1,''],['Yüzeyde',0,'Sazan yemini dipte, çamurun üstünde **eşeleyerek** arar.'],['Orta suda, hızla geçsin',0,'Sazan avcı değildir; kaçan şeyi kovalamaz.']]),
   dict(ad='Misina',o=[['0,14 mm',0,'2 kilo çeker. Beş kiloluk sazan ilk kaçışta koparır.'],['0,28 mm',1,''],['0,60 mm',0,'Koparmaz, ama durgun suda balık onu **halat** gibi görür, sen de uzağa atamazsın.']]),
   dict(ad='Kurşun',o=[['20 gram',1,''],['150 gram',0,'Akıntı yok. Ağır kurşun suya düşünce kıyıdaki balığı kaçırır, vuruşu da saklar.']]),
   dict(ad='Yem',o=[['Haşlanmış mısır',1,''],['Balık yaprağı',0,'Etçil balığın yemi. Sazan tane, hamur, solucan ister.']])],ex='İki üç avuç mısırı da aynı yere at: buna **yemleme** denir. Sazan sürüyle gezer, sofrayı bulunca kalır.'),
  dict(b='**Çanakkale**, ekim sabahı. Yüzeyde kaynaşma, martılar dalıyor: **lüfer**. Dişleri jilet gibi.',kat=[
   dict(ad='Yem',o=[['Yüzen sahte balık',1,''],['Ekmek içi',0,'Lüfer, o anda küçük balık kovalıyor. Ekmeğe dönüp bakmaz.']]),
   dict(ad='Uçtaki parça',o=[['0,16 mm görünmez misina',0,'Tek ısırık yeter: **kesildi**, sahte balık da gitti.'],['İnce çelik tel',1,'']]),
   dict(ad='Çekiş',o=[['Yavaş, dura dura',0,'Kaçan balık böyle yüzmez. Lüfer **hızlıya** saldırır.'],['Hızlı ve kesintisiz',1,'']])],ex='Martıyı izle: martı daldığı yerde küçük balık yüzeye **sıkıştırılmış** demektir; altında avcı var.')]),
 tani('Neden boş geldi?',
  q3('Yanındaki kefal tutuyor, sen tutamıyorsun. Aynı ekmek, aynı yer. Senin iğnen **2**, onunki **10** numara.',dict(a=ob('blyem',150,130,tip='ekmek',s=1.2),b=ob('blyem',340,140,tip='ekmek',s=0.6),t1=yazi(150,250,'2 numara',17,G1),t2=yazi(340,250,'10 numara',17,G1)),['Benim iğnem büyük geliyor','Onun iğnesi daha büyük ve sağlam','İğnenin rengi yanlış'],'10 numara, 2’den **küçüktür**. Kefalin ağzı ufacıktır; ekmeği emip bırakır, büyük iğne içeri girmez.',['','Numara büyüdükçe iğne küçülür.','Renk çok az fark eder.'])
  ,q3('Dip takımın her atışta **yosuna** takılıyor, her seferinde bütün takım gidiyor. Hangi değişiklik en çok kurtarır?',dict(**tak('dip')),['Kösteği ana misinadan ince yapmak','Ana misinayı kösteklerden ince yapmak','Daha ağır kurşun takmak'],'Zayıf halka **köstek** olunca yalnız o kopar. Bir de yem bir karış yukarıda dursun: yosunun üstünde.',['','O zaman takımın hepsi kopar.','Daha derine saplanır.'])),tag='Yap')

# ───────── 5
duyu=D('duyu','Balık seni nasıl bilir?',9,
 B('kartlar','Dört duyu',
  F('Yandaki o noktalı çizgi: **yan çizgi**. Suyun en küçük kıpırtısını duyar. Balık bununla zifiri karanlıkta avını bulur; senin kıyıdaki **ayak sesini** de böyle alır.','yancizgi','Yan çizgi','uzaktan dokunma'),
  ZZ('Koku','Burnu nefes için değil, yalnız koku içindir. Sazan, bir havuza damlayan birkaç damlayı seçer. Güneş kremi, sigara, benzin eli **yeme** geçer. Yemden önce elini suyla ve yosunla ov.',i='damladan tanır',**su(100),a=bal(300,190,110),b=ob('daire',120,190,w=7,c='#f2c53c'),o=ok(150,190,230,190,c='#fff')),
  ZZ('Görme','Yakını görür, rengi görür. Kırmızı ışık ilk beş metrede kaybolur; derinde kırmızı yem **siyah** görünür. Bulanık suda parlak ve titreyen, berrak suda doğal renk.',i='renk derinde değişir',a=kt(110,130,'yüzey',120,110,'#c8372d',tc='#fff'),b=kt(240,130,'5 metre',120,110,'#6a3a34',tc='#fff'),c=kt(370,130,'15 metre',120,110,'#23262d',tc='#fff')),
  ZZ('Tat','Yayının bıyığında, sazanın dudağında **tat alıcıları** vardır: yemi ağzına almadan tadar. Beğenmezse bir saniyede tükürür. Kamış ucundaki o tek küçük titreme budur.',i='bıyıkla tadar',**su(80),a=bal(240,180,200,'#6a6a4a',h=0.24))),
 A('Balığın penceresi',
  T('Balık yukarı bakınca, dışarısını yalnız tepesindeki **yuvarlak bir pencereden** görür. Işık suda kırıldığı için kıyıdaki sen, o pencerenin kenarında belirirsin.',p=ob('blpencere',240,145,egil=0)),
  T('Ne kadar **alçak** durursan o kadar görünmezsin. Dere kıyısında çömel, arkanda çalı olsun, gölgen suya düşmesin. Berrak suda bu, yemin kalitesinden önemlidir.',p=dict(egil=1)),
  T('Bir de ses. Su, sesi havadan **dört kat** hızlı taşır. Konuşman suya pek geçmez; ama kovanı betona vurman, kayada zıplaman, tekne tabanına düşürdüğün kurşun davul gibi duyulur.',yeni=1,**DZ,a=kisi(140,238,c='#4a6a8a',adim=1),b=kt(340,190,'GÜM',120,70,'#f6d9cf',z1=26))),
 fms('Balık bunu fark eder mi?','Berrak, sığ bir dere. Beş davranış.',[('e','Kaçırır'),('h','Pek umursamaz')],
  ('🥾','Kıyıdaki taşlarda sertçe yürümek','e','Yan çizgi titreşimi metrelerce öteden alır. **Yavaş ve yumuşak** bas.','Titreşim suya geçer mi?'),
  ('🗣️','Alçak sesle konuşmak','h','Havadaki ses suya girerken büyük bölümü yansır. Konuş, ama **tepinme**.','Ses havadan suya kolay geçer mi?'),
  ('🧴','Güneş kremi sürüp yemi takmak','e','Koku yemde kalır. Kremi **bileğinle** sür, ya da elini yıka.','Balığın burnu nasıldı?'),
  ('🎽','Parlak beyaz tişört','e','Pencerenin kenarında kıpırdayan **parlak leke**. Toprak rengi giy.','Yukarıdan seni görebilir mi?'),
  ('🌧️','Çiseleyen yağmurda durmak','h','Tersine: yağmur yüzeyi bulandırır, pencereyi **buğular**. Daha yakın durabilirsin.','Yağmurda pencere net mi?')),
 tani('Aynı dere, iki kişi',
  q3('Ali akıntıya karşı, **aşağıdan yukarı** doğru yürüyerek balık arıyor. Veli yukarıdan aşağı iniyor. Dere balığı başı akıntıya dönük durur. Kim daha az fark edilir?',dict(**su(120),a=bal(240,190,110),o=ok(60,150,150,150,'akıntı',c='#fff',tc='#fff')),['Ali: balığın arkasından yaklaşıyor','Veli: balık onu önünden görür, alışır','İkisi aynı'],'Balık oksijeni ve yemi önden bekler, başı **yukarı akıntıya** bakar. Arkasından gelen, kör noktadadır. Çamur da aşağı gider.',['','Önünden gelen ilk görülendir.','Balığın baktığı yön belli.']),
  q3('Yağmurdan sonra su **kahve gibi** bulandı. Hangi yem öne geçer?',dict(**derin(100,'#8a7550'),a=bal(300,190,110)),['Titreşen ya da kokan','Küçük ve doğal renkli','Şeffaf misina bağlı olan'],'Göz işe yaramayınca burun ve **yan çizgi** kalır: solucan demeti, dönen kaşık, çıngıraklı sahte.',['','Görülmeyen yemin rengi de işe yaramaz.','Misina zaten görünmüyor.'])),tag='Öğren')

# ───────── 6
GOL=dict(sazlik=[62,86,'sazlık kenarı'],yamac=[158,190,'dik yamaç'],agac=[322,212,'batık ağaç'],dip=[262,252,'en derin yer'],orta=[250,128,'açık su'],agiz=[418,92,'dere ağzı'])
KIYI=dict(kanal=[112,128,'kanal'],set=[158,104,'kum seti'],cayir=[252,172,'deniz çayırı'],kaya=[376,200,'kayalık'],iskele=[442,150,'iskele ayağı'],acik=[320,120,'açık deniz'])
nerede=D('nerede','Suya bakıp balığı görmek',11,
 A('Suyun yüzde doksanı boş',
  T('Büyük bir göl düşün. Balıkçılar “balığın onda dokuzu suyun **onda birinde**” der. Aradıkları üç şey var: **yemek, saklanacak yer, rahat su**. Üçü bir aradaysa orada balık vardır.',a=kt(90,130,'yemek',130,90,'#fff1cc',z1=24),b=kt(240,130,'sığınak',130,90,'#dcefdf',z1=24),c=kt(390,130,'rahat su',130,90,'#dfe6f2',z1=24)),
  T('Bu, ikiye kesilmiş bir göl. Dümdüz yerlere değil, **değişen** yerlere bak: sazın bittiği çizgi, dibin birden derinleştiği yamaç, batık ağaç, dere ağzı. Balık kenarları sever.',yeni=1,g=ob('blgol',240,145,yaz=0)),
  T('Yazın göl **katmanlanır**. Üstte ılık su, altta soğuk su; arada birkaç metrelik keskin bir geçiş. En dipte oksijen azalır. Balık çoğu zaman tam o **çizgide** durur: serin ama nefes alınır.',g=dict(yaz=1))),
 dokun('Göl: hangi yer?',dict(g=ob('blgol',240,145,yaz=0)),GOL,
  dict(b='**Turna** pusu kurar: yeşil çizgili gövdesi bitkinin arasında kaybolur, önünden geçene fırlar. Bahar sabahı. Nereye atarsın?',hedef='sazlik',ok='Sazın **bittiği** çizgi: içi değil, kenarı. Yemi saza paralel geçir.',yan=dict(orta='Açık suda saklanacak yer yok; turna pusucudur.',dip='Turna gözüyle avlanır, karanlık dibi sevmez.')),
  dict(b='Ağustos, öğle, 34 derece. Üst su ılık ve ışıklı; kesik çizgi soğuk suyun başladığı yer. **Sudak** ışığı sevmez, serinlik ister, ama nefes de alması gerekir.',a=dict(g=dict(yaz=1)),hedef='yamac',ok='Yamaç, **çizginin hemen altında**: serin, loş, oksijenli. Akşam sudak aynı yamaçtan yukarı, yem balığının yanına çıkar.',yan=dict(dip='En dipte yazın oksijen çok azdır; boş çıkar.',sazlik='Öğle güneşinde sazlık çok ılık ve aydınlık.')),
  dict(b='Üç gün yağdı. Dere, göle **bulanık, serin su ve solucan** taşıyor. Alabalık ve kefal acıktı.',a=dict(g=dict(yaz=0)),hedef='agiz',ok='Dere ağzı: hem yemek akıyor hem **oksijen**. Bulanık suyla temiz suyun birleştiği çizgiye at.',yan=dict(orta='Yemek oraya kadar gelmiyor.',agac='Sığınak var ama bugün sofra başka yerde.')),
  ex='Harita uygulamasında göle yukarıdan bakmak da işe yarar: koyu mavi derin, açık yeşil sığ. **Rengin değiştiği** yer yamaçtır.'),
 A('Kumsal da düz değildir',
  T('Kıyıdan bakınca her yer aynı görünür. Kesitte öyle değil: dalgalar kumu yığar, **set** olur; kıyıyla set arasında derin bir **kanal** kalır. Yengeç ve midye kırıkları orada birikir, balık da oraya girer.',k=ob('blkiyi',240,145)),
  T('Dışarıdan nasıl anlarsın? Dalga **setin üstünde** kırılıp köpürür; kanalda söner, su koyulaşır. Köpüğün bittiği koyu şerit aradığın yerdir. Çoğu acemi onun **üstünden** aşırıp boşa atar.')),
 dokun('Deniz kıyısı: hangi yer?',dict(g=ob('blkiyi',240,145)),KIYI,
  dict(b='Akşam, hafif dalgalı bir kumsal. **Mırmır** ve çipura kum içinde yengeç, kurt arıyor. Yirmi metre yeter mi?',hedef='kanal',ok='Kanal, kıyıya sandığından **yakın**. Büyük balık bazen dizinin önünde gezer.',yan=dict(acik='Uzağa atmak iyi hissettirir ama sofranın üstünden geçtin.',set='Setin üstü sığ ve çalkantılı; yem durmaz.')),
  dict(b='**Karagöz ve sargoz**: midye ve yengeç kırar, köpüklü suyu sever.',hedef='kaya',ok='Kayalık ve çevresindeki **beyaz su**. Köpük balığı gizler, dalga midyeyi koparır.',yan=dict(acik='Kum ve boşluk; kıracağı midye yok.')),
  dict(b='Gece, iskelede lamba yanıyor. Küçük balıklar ışığın altında dönüyor. **Levrek** nerede bekler?',hedef='iskele',ok='İskele ayağının **gölgesinde**, ışığın kıyısında. Aydınlığa çıkan küçüğü karanlıktan vurur. (Avlanmak için ışık yakmak amatöre **yasaktır**; var olan sokak lambası başka.)',yan=dict(acik='Yemek ışığın altında toplanmış.')),
  ex='Yeni bir yere vardığında ilk on dakika **atma, bak**: köpük nerede bitiyor, renk nerede değişiyor, martı nereye dalıyor?'),tag='Yap')

# ───────── 7
zaman=D('zaman','Ne zaman gitmeli?',10,
 A('Balığın saati',
  T('Balık **soğukkanlıdır**: vücudu suyla aynı sıcaklıktadır. Ilık suda çok yer, çok gezer; soğukta yavaşlar. Sazan 6 derecede günlerce yemeyebilir, alabalık ise 20’nin üstünde bunalır.',a=cb(120,30,'6°','sazan uyur'),b=cb(240,150,'20°','sazan acıkır',c='#5f9f68'),c=cb(360,90,'28°','yavaşlar',c='#e0a030')),
  T('Gün içinde en iyi iki saat: **şafak** ve **gün batımı**. Işık azalınca küçük balık sığınağından çıkar, büyük balık onu daha iyi görür. Öğlen, özellikle yazın, en boş saattir.',yeni=1,a=cb(70,130,'şafak','',c='#e0902c'),b=cb(150,60,'10.00'),c=cb(230,25,'öğle'),d=cb(310,55,'16.00'),e=cb(390,140,'gün batımı','',c='#e0902c')),
  T('Hafif **rüzgâr** iyidir: yüzeyi buruşturur, oksijen katar, yemi rüzgârın estiği kıyıya yığar. Yüzün rüzgâra dönük balık tut; atmak zor ama balık orada.',yeni=1,**su(140),o=ok(60,70,200,70,'rüzgâr',c=G1,ty=-6),a=bal(360,200,90),b=bal(300,230,60))),
 B('kartlar','Duyduklarının doğruluğu',
  ZZ('Ay','Büyük gelgitli denizlerde ay çok şeyi değiştirir. Türkiye’de gelgit **otuz santimi** zor bulur. Dolunayda geceleri aydınlık olduğu için balık beslenme saatini kaydırabilir. “Ay takvimi” satan uygulamalar kanıttan **fazlasını** söyler.',i='az kanıt',**GECE,a=ob('daire',240,110,w=40,c='#f4efd8')),
  ZZ('Basınç','“Basınç düşünce balık vurur.” Birçok balıkçı böyle der, araştırmalar karışık. Kesin olan: basınç düşerken **bulut ve rüzgâr** gelir, ışık azalır. Belki balığı kımıldatan odur.',i='tartışmalı',a=ob('saat',240,140,s=1.8)),
  ZZ('Su sıcaklığı','İşte asıl bakılacak sayı. Baharda su **ısınırken**, sonbaharda **soğurken** balık en çok yer. Beş liralık bir termometreyi ipe bağla, not al; ikinci yıl defterin altın olur.',i='güçlü kanıt',a=cb(150,60,'mart','9°'),b=cb(330,130,'mayıs','17°',c='#5f9f68')),
  ZZ('Yağmur','Hafif yağmur iyidir. Şiddetli yağmurdan sonraki ilk gün çamur, **ikinci üçüncü gün** çoğu zaman harikadır. Şimşek varsa kamışı bırak ve uzaklaş: karbon kamış **iletkendir**.',i='sonrası iyi',**su(130),**{f'y{i}':ob('cizgi',40+i*45,30+(i%3)*20,x2=36+i*45,y2=46+(i%3)*20,c='#5f8fb0',w=3) for i in range(10)})),
 A('On iki aylık defter',
  T('Mavi, o balığın kıyıdan ve iskeleden **bol** olduğu aylar. Marmara ve kuzey Ege için kabaca bir takvim; güneyde her şey biraz erken başlar.',t=ob('bltakvim',240,145,sat='istavrit:1-12|lüfer:9-12|palamut:8!,9-11|levrek:3-5,10-12|çipura:5-11|karagöz:9-12,1-4|kefal:4-11|kalamar:9-12,1-2')),
  T('Kırmızı, avın **yasak** olduğu dönem: balık yumurta bırakıyor. Turna 15 Aralık–31 Mart. Sazan çoğu ilde bahar boyu; tarihler **bölgeye** göre değişir. Doğal alabalık ise tersine, sonbahar ve kış yasaktır.',t=dict(sat='sazan (İst., Ank.):3-6!,7-11|sazan (İzm., Ant.):3-5!,6-11|turna:12!,1-3!,4-11|sudak:3-4!,5-11|doğal alabalık:10-12!,1-2!,3-9|palamut:4-8!,9-11',c='#5f9f68'))),
 tani('Takvime bak',
  q3('Mayıs başı, Ankara’da baraj gölü. Arkadaşın “sazan tam şimdi kıyıya geliyor, gidelim” diyor. Doğru söylüyor. Sorun ne?',dict(t=ob('bltakvim',240,145,sat='sazan (Ank.):3-6!,7-11|turna:12!,1-3!,4-11|sudak:3-4!,5-11',ay=5,c='#5f9f68')),['Yumurta için geliyor; 15 Haziran’a kadar yasak','Mayısta su çok soğuk olduğu için vurmaz','Sorun yok, bol olduğu zaman tutulur'],'Bol görünmesinin nedeni **yumurtlaması**. O gün turna ya da sudak serbest: takımı değiştir, aynı göle git.',['','Tersine, kıyıya ısındığı için geldi.','En kolay yakalandığı an, en çok zarar verdiğin andır.']),
  q3('Temmuz, tek boş günün pazar. Hangi saatte kıyıda olursun?',dict(a=cb(70,130,'05.30','',c='#e0902c'),b=cb(180,25,'13.00'),c=cb(290,45,'16.00'),d=cb(400,120,'20.30','',c='#e0902c')),['05.30: ışık az, su serin','13.00: güneş tepede, su berrak','16.00: sahil boşalınca'],'Yaz öğlesi balık derinde ve isteksizdir. Erken kalkanın ikinci kazancı: kıyı da **sessizdir**.',['','Balık seni de misinayı da görür.','Akşama doğru düzelir ama hâlâ erken.'])),tag='Öğren')

# ───────── 8
yem=D('yem','Yem kutusu',9,
 B('kartlar','Altı doğal yem',
  F('Kumda yaşayan deniz kurdu, çipuranın ve mırmırın **birinci** yemi. Satın alınır ya da kumda pompayla çıkarılır. İğneye çorap giydirir gibi geçirilir; ucu iki santim sallansın.','kum','Boru kurdu','dip balıkları'),
  F('Canlı karides, levreğin sevdiği lokma. **Kuyruğundan** takılırsa yaşar ve yüzer. Ölüsü de karagöz ve izmarit tutar.','karides','Karides','neredeyse hepsi'),
  dict(t='Midye',i='karagöz, sargoz',b='Kayalardan toplanan midyenin içi yumuşaktır, iğnede durmaz: üstüne ince **ip sar**. Sargoz için bir numara.',yeni=1,a=dict(b=ob('blyem',240,130,tip='midye'))),
  dict(t='Balık yaprağı',i='lüfer, zargana, lagos',b='İstavrit ya da zargananın yanından kesilen parmak kadar şerit. **Parlak yüzü** dışarıda, ucu serbest: akıntıda balık gibi dalgalanır.',yeni=1,a=dict(b=ob('blyem',240,130,tip='yaprak'))),
  dict(t='Solucan',i='tatlı suyun evrensel yemi',b='Yağmurdan sonra topraktan çıkar. Tek geçirme: **iki üç yerden** iğneye tak ki kıpırdasın. (Akarsuda alabalığa doğal yem **yasaktır**; yalnız yapay yem.)',yeni=1,a=dict(b=ob('blyem',240,130,tip='solucan'))),
  dict(t='Mısır ve ekmek',i='sazan, kefal',b='Konserve mısır, sazan için en temiz yem. Ekmek içini hamur yapıp nohut kadar yuvarla: kefal ve tatlı su kefali. İğnenin **ucu görünsün**.',yeni=1,a=dict(b=ob('blyem',240,130,tip='misir')))),
 A('Sahte yemin dili',
  F('**Döner kaşık**: kanadı çekildikçe döner, parlar ve titreşir. Yavaş çek; dönmeyi bıraktığı hız, en düşük hızındır. Alabalık, turna, levrek. İlk alınacak sahte bu.','sahte'),
  F('Püsküllü kaşık. Kanat titreşim, püskül **hacim** verir. Bulanık suda ve bitki arasında, iğnesi yukarı baktığı için az takılır.','spinning'),
  T('Bir de **rapala** denen sahte balıklar. Önündeki şeffaf dil ne kadar uzunsa o kadar derine dalar. Kutuda “F” yüzen, “S” batan demek. Düz çekme: çek, **dur**, çek. Vuruşların çoğu durduğun anda gelir.',yeni=1,**tak('spin'))),
 fms('Hangi sofraya ne koyarsın?','Menüyü bil, yemi seç.',[('k','Kurt, karides'),('y','Sahte balık, yaprak'),('t','Mısır, ekmek')],
  ('🏖️','Kumsalda çipura','k','Kumun içindekini yer. Yengeç de olur; yengeç **ufak balığı** eler, iri çipurayı bekler.','Kum içinde ne arıyordu?'),
  ('⚓','Limanda, yüzeyde ağzını açıp kapayan kefal','t','Yosun ve kırıntı süzer. Ekmek kırıntısıyla topla, aralarına **iğneli** olanı bırak.','Yüzeyde ne süzüyor?'),
  ('🌊','Boğaz’da küçük balık kovalayan lüfer','y','Kovalayan balığa kaçan bir şey ver.','Avcı mı, toplayıcı mı?'),
  ('🏞️','Gölde dibi eşeleyen sazan','t','Çamurdaki kabarcık zinciri onun **burnudur**. İki metre ötesine at.','Etçil mi?')),
 tani('Yemde ince ayar',
  q3('Solucanın hep **ucunu** yiyorlar, iğneye gelmiyorlar. Ne yaparsın?',dict(b=ob('blyem',240,130,tip='solucan')),['Daha küçük iğne ve daha kısa yem','Daha büyük iğne ve bütün solucan','Kamışı daha sert çekerim'],'Küçük balık kenarından kemirir. **Yemi ağza göre** küçült. Büyük balık istiyorsan tersini yap: kemirene aldırma, bekle.',['','Kemirecek yer çoğalır.','Ağzında iğne yok ki takılsın.'])
  ,q3('Yemleme için göle on kilo ekmek döktüler. Ertesi gün ekşi bir koku ve ölü yavru balıklar. Neden?',dict(**su(110),a=ob('ekmek',150,200),b=ob('ekmek',250,215),c=ob('ekmek',340,205)),['Çürüyen ekmek oksijeni tüketti','Balıklar ekmeği çok yedi','Ekmek suyu ısıttı'],'Yenmeyen her lokma dipte **çürür**, bakteriler oksijeni bitirir. Kural: yarım saatte yenecek kadar, avuç avuç.',['','Balık doyunca bırakır; kalan çürür.','Ekmek suyu ısıtmaz.'])),tag='Öğren')
