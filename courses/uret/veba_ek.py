"""Kara Veba: derinleştirme (27 Aralık 2026). kara-veba.py bunu içeri alır.
Londra 1665 haftalık listeleri: Bills of Mortality (bütün ölümler, veba yazılanlar). Varış günleri yaklaşık, oyun modelidir."""
from ortak import *
from osmanli_ortak import harita,DENIZ,M
import random
F=FF('veb-')
HASTA='#b5483a';SAG='#6b7f9a'
H=harita({},[q for q in DENIZ if q[0].startswith(('Akd','Kar','Atl','Kuz'))])
KENT=dict(zf=ob('fon',240,145,z=-9,c='#d9dfe2'),zz=ob('zemin',240,240,z=-8,c='#a89f8c'))
SU=dict(zf=ob('fon',240,145,z=-9,c='#cfe0e8'),zz=ob('zemin',240,240,z=-8,c='#5f8aa0'))
def hr(b,en=47,boy=12.6,km=4350,**k): return M(b,en,boy,km,**k)

# ───────── önce
once=D('once','Gemilerden önce',8,
 A('Kalabalık bir kıta',
  T('1340. Avrupa’da yaklaşık **75 milyon** kişi yaşıyor; üç yüz yılda iki katına çıkmış. Orman kesilmiş, bataklık kurutulmuş, tarla tepeye tırmanmış. Boş toprak kalmamış.',a=cb(130,75,'1000 yılı','~35 mn'),b=cb(330,165,'1340','~75 mn',c='#c8553d')),
  T('1315’te yağmur aylarca durmadı, ekin çürüdü. **Büyük Kıtlık** iki üç yıl sürdü, kuzeyde her on kişiden biri öldü. O yıllarda büyüyen çocuklar 1347’de otuzlarında, dayanıksız yetişkinlerdi.',yeni=1,**KIR,a=ob('ev',110,240,s=1.1),b=kisi(260,yuz='uzgun',c='#8a7a4a'),c=kisi(350,yuz='uzgun',c='#7a6a5a',s=0.8))),
 B('kartlar','Hastalığı bekleyen dört şey',
  ZZ('Saman çatı','Ev dediğin ahşap, saman, sıkıştırılmış toprak. Tahıl içeride durur. Sıçan için **hem yuva hem kiler**. İnsan ile sıçan arasında bir karış saman var.',i='komşu sıçan',**KIR,a=ob('ev',160,240,s=1.6),b=ob('sican',330,236,s=1.2)),
  ZZ('Yığılmış kent','Paris 200 bin, Floransa 100 bin kişi. Sur dar, evler üst üste, bir yatakta dört beş kişi. Lağım sokağın ortasından akar.',i='dar sur',**KENT,a=ob('vbev',110,240,h=104,w=90,t=''),b=ob('vbev',210,240,h=120,w=90,t=''),c=ob('kalabalik',360,240,n=14)),
  ZZ('Hızlanan ticaret','Cenevizliler Karadeniz’den tahıl, kürk, ipek taşıyor. Kefe’den Messina’ya bir gemi **bir iki ayda** gider. İyi haber de kötü haber de artık çabuk geliyor.',i='gemiler',**SU,a=ob('gemi',240,250,s=1.7,an='salla')),
  ZZ('Eksik bir kitap','Hekimler ciddi, okumuş kişiler. Ama kitaplarında **mikrop** diye bir şey yok: hastalık, bedendeki dört sıvının dengesizliği. Tembellik değil; o günün bilgisi bu.',i='dört sıvı',a=kt(130,100,'kan',130,60,'#f6d9cf',z1=22),b=kt(350,100,'balgam',130,60,'#dfe6f2',z1=22),c=kt(130,200,'sarı safra',130,60,'#fff1cc',z1=20),d=kt(350,200,'kara safra',130,60,'#d8d3cc',z1=20))),
 tani('Zayıf halka',
  q3('Aynı hastalık 1347’de değil 1047’de gelseydi, neden daha **yavaş** yayılırdı?',dict(a=cb(130,75,'1000','~35 mn'),b=cb(330,165,'1340','~75 mn',c='#c8553d')),['Kentler küçük, yollar tenhaydı','İnsanlar o zaman daha temizdi, daha sık yıkanırdı','Hekimler o zaman daha iyiydi'],'Salgın iki şeyle yürür: **yakınlık** ve **trafik**. İkisi de üç yüz yılda katlanmıştı.',['','Yıkanma alışkanlığı büyük fark değildi.','Kitaplar aynıydı.']),
  q3('Kıtlıkta büyümüş bir köy ile iyi beslenmiş bir köye aynı hastalık giriyor. Fark nerede çıkar?',dict(**KIR,a=kisi(140,yuz='uzgun',c='#7a6a5a'),b=kisi(340,c='#6b7f9a')),['Hastaların kaçının öldüğünde','Köye gelen pirelerin sayısında','Hastalığın türünde'],'Beden, düşmanla **boş mideyle** dövüşür. 1348’in ölüm oranında 1315’in yağmuru da var.',['','Pire ev sahibinin açlığını sormaz.','Mikrop aynı.'])),tag='Öğren')

# ───────── yol
yol=D('yol','Salgının haritası',10,
 B('zaman','Yedi yıl, bir kıta',
  hr('Hastalık Kırım’daki **Kefe’de**. Kenti kuşatan ordunun ölülerini mancınıkla içeri attığı anlatılır; bunu yazan, orada olmayan bir noterdi. Sıçanın kapıdan girmesi için mancınık gerekmez.',en=43,boy=31,km=2600,t='1346',yaz='Kefe@35.4,45.03|İstanbul@28.98,41.0',oklar='35.2,44.6 32,43.2 29.4,41.4:#b5302a:6'),
  hr('Yazın **İstanbul**. İmparator Kantakuzenos on üç yaşındaki oğlunu kaybetti, hastalığı hekim titizliğiyle yazdı. Sonbaharda Messina ve İskenderiye.',en=37.5,boy=23,km=3000,t='1347',yaz='İstanbul@28.98,41.0|Messina@15.55,38.19|İskenderiye@29.9,31.2',oklar='28.7,40.4 24.8,37 19,36.4 16,37.8:#b5302a:6|28.2,40.2 26.8,36 29.4,31.8:#b5302a:6'),
  hr('Cenova, Venedik, Marsilya; yaza doğru Paris, sonbaharda **Londra**. İçeride günde birkaç kilometre: tahıl arabasının hızı.',en=46,boy=7,km=3000,t='1348',yaz='Marsilya@5.37,43.3|Paris@2.35,48.86|Londra@-0.12,51.5|Venedik@12.33,45.43|Barselona@2.17,41.38',oklar='15.2,38.4 9,40.6 5.8,42.9:#b5302a:6|5,43.8 4.6,46 2.8,48.4:#b5302a:6|1.6,49.4 0.4,50.4 0,51.1:#b5302a:6'),
  hr('Mürettebatı ölmüş bir gemi Norveç’te **Bergen’e** sürüklendi; anlatılan bu. Oradan İskandinavya, Baltık, en son Moskova. Çember, başladığı bozkıra döndü.',en=55.5,boy=20,km=4000,t='1349–53',yaz='Bergen@5.3,60.4|Moskova@37.6,55.75|Hamburg@10,53.55',oklar='0.4,52.6 2.4,56 4.8,60:#b5302a:6|10.5,54.4 18,56 24,57:#b5302a:6|24.5,57 31,58 37,56.2:#b5302a:6')),
 A('Hastalık ticaret yolunu izler',
  T('Bir memur olsan, hangi limanı kapatırdın? Az sonra deneyeceksin. Kural: deniz **hızlı**, kara **yavaş**.',a=cb(150,170,'gemi','günde ~40 km',c='#2f76a8'),b=cb(330,30,'kara','günde ~3 km',c='#8a5a30')),
  T('Bir limanı kapatmak hastalığı yok etmez, **başka yola** iter. Kazandığın şey zamandır: depo doldurursun, hastane kurarsın, haber alırsın.',yeni=1,a=kt(240,140,'kapatmak = zaman kazanmak',340,80,'#fff1cc',z1=24))),
 dict(t='vbyol',h='Hangi limanı kapatırdın?',tur=[
  dict(b='**Paris’i** koru. Tek liman kapatabilirsin. Salgın İstanbul’dan geliyor.',hedef='par',n=1,en=100,ex='**Marsilya**. İlk hastalanan Messina’yı kapatmak daha az kazandırırdı: gemiler Marsilya’ya doğrudan da gidiyordu.'),
  dict(b='**Floransa** denizden uzakta. İki liman kapat, en az üç ay kazandır.',hedef='flo',n=2,en=90,ex='**Cenova ve Venedik**. İçerideki kentin kapıları, onu besleyen limanlardır. Birini kapatıp ötekini unutursan kazancın iki hafta.'),
  dict(b='Yine **Paris**, bu kez iki liman. En az beş buçuk ay.',hedef='par',n=2,en=170,ex='Marsilya kapanınca hastalık **Cenova’dan karayla** dolaşıyordu; onu da kapattın. Önce yolu, sonra dolambacı görmek gerek.')]),
 tani('Haritadan ders',
  q3('Bir dağ köyü salgını **hiç** görmedi. En olası neden?',dict(a=ob('dag',240,230,s=1.7),b=ob('ev',240,236,s=0.8)),['Pazara gidip gelen yoktu','Dağın temiz havası mikrobu öldürdü','Köylüler daha dindardı'],'Tenhalık korur. Aynı köy ertesi yıl bir tüccar uğradığında hastalanabilirdi.',['','Sıçan ve pire dağda da yaşar.','Manastırlar en ağır kaybı verenlerdendi: hastalara onlar baktı.']),
  q3('Bugün uçaklar durdurulsa yeni bir solunum hastalığı **durur mu**?',dict(a=ob('ucak',240,110,s=1.3)),['Gecikir, ama durmaz','Kesin durur, içeri giremez','Hiç etkisi olmaz'],'2020’de de böyle oldu: sınır kapatmak çoğu yere **haftalar** kazandırdı. O haftaların nasıl kullanıldığı asıl farkı yarattı.',['','Başka yollar hep kalır.','Haftalar az şey değil.'])),tag='Yap')

# ───────── hasta
hasta=D('hasta','Bir haftanın günlüğü',8,
 B('zaman','Yedi gün',
  ZZ('Isırık','Ölen sıçanın piresi bacağından ısırdı. Hiçbir şey hissetmedin. Bakteri lenf yolundan en yakın **beze**, kasığına doğru gidiyor.',**ODA,a=kisi(200,c=SAG,t='sen'),p=ob('pirecik',250,214,an='zipla',s=1.2)),
  ZZ('3.–5. gün','Birden yüksek ateş, titreme, baş ağrısı. Kasığında ağrılı bir şişlik: **hıyarcık**. Bez, içinde çoğalan bakteriyle doldu. Adını biçiminden alıyor.',**ODA,a=kisi(200,c=HASTA,yuz='uzgun',t='sen'),b=yazi(340,120,'39–41°',34,K)),
  ZZ('6.–7. gün','Yol ayrımı. Kimi bedende şişlik patlar, ateş düşer: **kurtuldun**. Kiminde bakteri kana geçer; parmak uçları kararır.',**ODA,a=kisi(130,c=SAG,t='kurtulan'),b=kisi(340,c=HASTA,yuz='uzgun',t='kana geçti')),
  ZZ('Sonra','Sağ kalan büyük ölçüde bağışıktı; hastalara bakmak çoğu kez onların işi oldu. Tedavisiz hıyarcıklı vebada **her iki kişiden biri** kadar ölür.',**ODA,a=ob('kalabalik',140,240,n=5),b=ob('kalabalik',340,240,n=5,c='#b7aea2'))),
 B('kartlar','Aynı mikrop, üç hastalık',
  ZZ('Hıyarcıklı','Pire ısırığıyla. En yaygını. İnsandan insana kolay geçmez.',i='bezde',a=cb(240,85,'tedavisiz ölüm','%30–60',c='#e0a030')),
  ZZ('Kana geçen','Bakteri doğrudan kanda çoğalır. Şişlik çıkmadan, bazen **bir günde** öldürür. “Akşam sağlam yattı, sabah kalkmadı” kayıtları bundan olabilir.',i='kanda',a=cb(240,170,'tedavisiz ölüm','çok yüksek',c='#c8553d')),
  ZZ('Akciğer','Öksürükle havadan geçer. Kışın, kapalı odada en tehlikelisi. Tedavisiz neredeyse **herkes** ölür.',i='havada',a=cb(240,185,'tedavisiz ölüm','~%100',c='#8a2c2c')),
  ZZ('Bugün','Antibiyotik ilk **24 saatte** başlarsa çoğu kişi iyileşir. Son yıllarda en çok Madagaskar’da ve Kongo’da görülüyor.',i='ilaç var',a=cb(240,28,'tedaviyle ölüm','~%10',c='#5fb36a'))),
 tani('Yatağın başında',
  q3('Komşunun kasığında şişlik var, **öksürmüyor**. Ona çorba götürmek, öksüren hastaya götürmekten daha mı az tehlikeli?',dict(**ODA,a=kisi(150,c=HASTA,yuz='uzgun',t='komşu'),b=kisi(330,c=SAG,el=1,t='sen')),['Evet, ama evdeki pire sürer','Hayır, ikisi birebir aynı tehlike','Evet, hiç tehlikesi yok'],'Şişlikten kolay bulaşmaz; ama onu ısıran pireler **o evde**. 1348’de bu ayrımı kimse bilmiyordu.',['','Öksürük doğrudan yüzüne gelir.','Pireyi unuttun.']),
  q3('Bugün Madagaskar’dan dönen biri: ateş, titreme, koltuk altında **ağrılı şişlik**. En doğru cümle hangisi?',dict(a=ob('ucak',130,90),b=kisi(320,c=SAG,yuz='uzgun')),['“Doktora gezdiğim yeri söylerim”','“Bir hafta dinlenirim, kendi geçer”','“Evdeki antibiyotikten içerim”'],'Doktorun aklına veba gelmez; **gezdiğin yer** onu getirir. Uzak bir ülkeden dönüşteki her ateşte ilk cümlen bu olsun.',['','İlk 24 saat altın değerinde.','Yanlış ilaç iyileştirmez, belirtiyi örter.'])),tag='Öğren')

# ───────── floransa
floransa=D('floransa','Floransa, 1348',9,
 A('Bir tanık',
  F('**Giovanni Boccaccio**, 35 yaşında. Yüz bin kişilik Floransa’nın yarısı ya da daha çoğu birkaç ayda öldü; üvey annesi de onların arasındaydı. Hikâye kitabının başına “gözlerimle gördüm” diye yazdı.','boccaccio'),
  T('“Kardeş kardeşi, karı kocayı bıraktı. İnanılması zor ama anneler babalar **çocuklarını** görmeye gitmedi.” Komşular birbirinin ölümünü **kokudan** öğreniyordu.',yeni=1,**KENT,a=ob('vbev',130,240,h=112,w=100,t=''),b=ob('vbev',350,240,h=96,w=100,t=''),c=kisi(240,yuz='saskin',c=SAG,s=0.9))),
 B('kartlar','Dört yol',
  ZZ('Kapananlar','Küçük gruplar eve kapandı, ölçülü yedi içti, dışarıdan **haber bile** almadı.',i='eve kapan',a=ob('ev',240,240,s=1.8,isik=1)),
  ZZ('Vur patlasın','Kimi gece gündüz meyhanede: “En iyi ilaç gülmek.” Terk edilmiş evlere girip içtiler. Kalabalık, **akciğer** vebası için ziyafetti.',i='içip gülenler',**GECE,a=ob('kalabalik',240,240,n=14)),
  ZZ('Orta yolcular','Ne kapandı ne coştu: elinde çiçek, burnunda ot, işine gitti. Koku işe yaramadı; az temas belki biraz.',i='çiçekle gezen',**KENT,a=kisi(200,c=SAG,el=1),c=ob('daire',234,118,w=8,c='#d9738a')),
  ZZ('Kaçanlar','“Vebaya karşı en iyi ilaç, ondan kaçmak.” Varlıklılar köşklere gitti. Hastalık da bazılarıyla **birlikte gitti**.',i='köşke kaçan',**KIR,a=kisi(150,c='#6b3a4a',sapka='fotr'),b=ok(210,180,330,180),c=ob('ev',400,240,s=1.2))),
 karar('Atölyenin kapısı',
  dict(z='Mart 1348',b='Floransa’da küçük bir dokuma atölyen, **altı işçin** var. Pisa’dan gelen bir tüccar iki gün önce öldü. Onun getirdiği yün balyaları kapında, parası ödenmiş.',a=dict(**KENT,a=ob('vbev',120,240,h=104,w=100,t='atölye'),b=ob('kutu',290,212,w=110,h=56,t='yün',c='#e8dcc0',z1=20),c=kisi(400,c=SAG,t='sen')),
   o=[['Balyaları içeri alırım','Yün, pirenin en sevdiği yolculuk. On gün sonra iki işçin yatağa düştü.'],['Dışarıda bırakırım','Yağmur yedi, değeri düştü. Ama içindeki pireler aç kaldı. Ortağın “delisin” dedi.']]),
  dict(z='Nisan',b='Sokakta her gün **üç cenaze**. İşçilerin “ya kapat ya biz gideriz” diyor. Kapatırsan üç ay gelir yok; kentte tahıl pahalanıyor.',a=dict(b=dict(w=80,h=40),c=dict(yuz='uzgun')),
   o=[['Kapatır, ücretin yarısını veririm','Altısı da evinde kaldı. Kasan boşaldı ama haziranda **çalışacak insanın** vardı.'],['Devam: siparişler var','Bir ayda dördünü kaybettin. Ödenen siparişi dokuyacak el kalmadı.']]),
  dict(z='Mayıs',b='Kuzenin köşküne kaçıyor: “Gel, yerim var.” Karşı evde ateşlenen bir **çocuk** var, annesi ölmüş, kimse girmiyor.',a=dict(b=None,d=ob('vbev',290,240,h=88,w=80,t='komşu'),c=dict(yuz='saskin')),
   o=[['Pencereden yemek ve su bırakırım','İçeri girmeden yardım ettin. Çocuk on gün sonra kapıda göründü. **Bakılan** hastaların şansı daha yüksekti.','son','Uzaktan yakın'],['Kuzenimle giderim','Kurtuldun. Boccaccio seni yargılamaz; kendi kahramanları da aynısını yaptı. Çocuğu soran olmadı.','son','Kaçan']]),
  ex='O dönemde ölüm yalnız mikroptan değil, **bakımsızlıktan** da geldi: susuz kalan, ateşi düşmeyen, aç kalan hasta.'),
 A('Yüz hikâye',
  F('Kitabın çatısı: yedi genç kadın, üç genç erkek kente yakın bir köşke çekilir. On gün, her gün **on hikâye**: aşk, dolandırıcılık, kurnaz rahipler. Adı “Decameron”: on gün.','dekameron'),
  T('Dili de yeniydi: Latince değil, halkın konuştuğu **İtalyanca**. İnsanlar kendi seslerini duymak istedi. 2020’de eve kapanan çok kişi yine bu kitabı açtı.',yeni=1,a=kt(240,140,'10 kişi × 10 gün = 100',340,90,'#fff1cc',z1=28))),tag='Yap')

# ───────── defter
HF=[('2 May',388,0),('9 May',347,9),('16 May',353,3),('23 May',385,14),('30 May',400,17),('6 Haz',405,43),('13 Haz',558,112),('20 Haz',615,168),('27 Haz',684,267)]
HB=[('11 Tem',1268,725),('18 Tem',1761,1089),('25 Tem',2785,1843),('1 Ağu',3014,2010),('8 Ağu',4030,2817),('15 Ağu',5319,3880),('22 Ağu',5568,4237),('29 Ağu',7496,6102),('5 Eyl',8252,6988),('12 Eyl',7690,6544),('19 Eyl',8297,7165),('26 Eyl',6460,5533)]
hf=lambda L:[list(q) for q in L]
def df(b,ex,**k): r=dict(b=b,ex=ex,**k);r['is']=r.pop('tur_');return r
defter=D('defter','Ölümü saymak',10,
 A('Her perşembe bir kâğıt',
  F('Londra, 1665. Her perşembe bir peniye bir kâğıt satılır: geçen hafta **kaç kişi, neden öldü**. Zenginler “kaçma vakti geldi mi?” diye bakar. Tarihin ilk düzenli salgın verilerinden.','liste'),
  T('Bilgiyi kim topluyordu? “**Arayıcı**” denen yaşlı, yoksul kadınlar. Bir evde ölüm olunca gidip bakar, nedeni yazdırırlardı. Tıp eğitimi yok, ücret birkaç peni. Rüşvet kolay.',yeni=1,**ODA,a=kisi(150,c='#5a4a5a',sapka='esarp',sc='#e8e2d6',t='arayıcı'),b=kisi(330,c=SAG,yuz='uzgun',t='ev sahibi'))),
 A('Neden yalan?',
  T('Veba yazılırsa kapıya **kırmızı haç** çizilir, bütün aile **40 gün** içeri kilitlenir. Bu yüzden “ateş”, “diş”, “yaşlılık” yazdırılırdı. 1665’te dişten ölenler birden arttı!',**KENT,a=ob('vbev',240,240,h=130,w=100,hac=1),b=ob('vbev',130,240,h=100,w=76),c=ob('vbev',352,240,h=110,w=80)),
  T('Yalan listeyi kandırır, **toplamı** kandıramaz. Olağan bir haftada kaç kişi ölürdü? Üstü salgındır. Bugün buna **fazladan ölüm** denir.',yeni=1,a=cb(120,60,'olağan','350',c='#5fb36a'),b=cb(240,170,'bu hafta','ölen',c='#c8553d'),c=cb(360,110,'fazladan','fark',c='#8a2c2c'))),
 dict(t='vbdefter',h='Listeyi oku',tur=[
  df('İlkbahar 1665. Olağan hafta **350** ölüm. Kural: bir buçuk katını geçen **ilk** haftada alarm çal.','**13 Haziran**: 558 ölüm. Kral temmuzda kaçtı. O hafta listede “veba” yalnız 112 yazıyordu.',tur_='alarm',hf=hf(HF),olagan=350),
  df('**15 Ağustos** haftası: 5.319 ölüm, 3.880’i “veba” yazılmış. Olağan 350. Gizlenen veba ölümü kaç?','5.319 − 350 − 3.880 = **1.089**. Her beş vebadan biri başka adla gömüldü.',tur_='gizli',k=5,hf=hf(HB),olagan=350,tol=150),
  df('Salgının en kötü haftası, **19 Eylül**: 8.297 ölüm, 7.165’i “veba”. Aynı hesap.','Yaklaşık **780**. Yıl sonu: listeye göre 68 bin, tarihçilere göre **100 bine yakın**; kentin beşte biri.',tur_='gizli',k=10,hf=hf(HB),olagan=350,tol=150)]),
 A('Sayıdan bilim',
  T('Kumaş tüccarı **John Graunt** 1662’de bu kâğıtların altmış yıllığını topladı, saydı. Erkek bebek biraz daha çok doğuyor, çocukların üçte biri altı yaşını görmüyor… Nüfus bilimi böyle, merakla başladı.',a=ob('belge',240,140,w=180,h=180,t='1662',z1=30)),
  T('2020’de de aynı yöntem kullanıldı. Dünya Sağlık Örgütü’nün 2020–2021 hesabı: açıklanan 5,4 milyon, fazladan ölüm yaklaşık **15 milyon**.',yeni=1,a=cb(150,60,'açıklanan','5,4 mn'),b=cb(330,166,'fazladan','~15 mn',c='#c8553d'))),
 tani('Rakamla konuşan',
  q3('Bir ülke “salgından **sıfır** ölüm” diyor. Aynı ay toplam ölüm, geçen yılların bir buçuk katı. Ne dersin?',dict(a=cb(150,100,'olağan','1×',c='#5fb36a'),b=cb(330,150,'bu ay','1,5×',c='#c8553d')),['Bir şey sayılmıyor','Sıfır diyorsa sıfırdır','Doktorları çok iyi'],'Yalan bile gerekmez: test yapmayan ülke de **bilmediği** için sıfır der. Toplamı sor.',['','Mezarlık başka söylüyor.','O zaman toplam artmazdı.']),
  q3('Sıcak bir yaz haftasında ölümler olağanın %20 üstüne çıktı, **bulaşıcı hastalık yok**.',dict(a=ob('daire',170,120,w=52,c='#f2b83a'),b=yazi(330,136,'42°',56,K)),['Yöntem nedeni söylemez','Gizli bir salgın var demektir','Sayım yanlıştır, silinir'],'Fazladan ölüm “kaç?” der, “neden?” demez. Avrupa’da 2003 yazında **sıcaktan** ölen on binlerce kişi böyle fark edildi.',['','Sıcak dalgası da iz bırakır.','Fazlalık gerçek.'])),tag='Yap')

# ───────── eyam
eyam=D('eyam','Kendini kapatan köy',9,
 A('Bir top kumaş',
  F('İngiltere’nin ortasında küçük bir dağ köyü: **Eyam** (“İim” diye okunur). Eylül 1665’te terziye Londra’dan nemli bir kumaş geldi. Yardımcısı onu ateşin önüne astı; anlatılana göre ısınan pireler **uyandı**.','eyam'),
  T('Yardımcı bir haftada öldü. Kışın hastalık yavaşladı, ilkbaharda döndü. Haziran 1666’da köylüler eşyasını topladı. Kaçabilirlerdi; çevrede **kalabalık** kentler vardı.',yeni=1,**KIR,a=ob('ev',120,240),b=kisi(250,c=SAG,yuz='saskin'),c=ok(300,180,430,180,'Sheffield',dash=1))),
 soh('Kilisenin önünde','Mompesson','köyün genç rahibi, 28 yaşında',
  ['Kaçarsak hastalığı da **götürürüz**. Kimse köyden çıkmasın istiyorum. Sence dinlerler mi?',('Yalnız emredersen dinlemezler','“Öyle. Yeni geldim, beni sevmezler. Eski rahip Stanley’i yanıma alacağım; ona güveniyorlar.”'),('Kapıya asker koy','“Askerim yok. Hem zorla kapanan köyden gece kaçılır.”')],
  ['Yiyecek? Yüzlerce kişi haftalarca ne yiyecek?',('Dışarıdan biri getirmeli','“Devonshire Kontu söz verdi: sınıra ekmek, et, ilaç bırakacak. Biz de çıkmayacağız.”'),('Tarladan idare ederler','“Hasada iki ay var. Aç insan sınır dinlemez.”')],
  ['Parayı nasıl vereceğiz? Dokunduğumuz bozukluk hastalık taşıyabilir, öyle diyorlar.',('Sirkeli suya koyalım','“Sınır taşına delikler oyduk. İçine sirke, içine para. O taş **bugün de** duruyor.”'),('Veresiye alırız','“Yarın kim sağ kalır bilmiyorum ki.”')],
  ['Son bir şey: ayinleri açık havada yapacağım, aileler birbirinden **ayrı** dursun. Kilise kapalı. Kızacaklar.',('Doğru: kalabalık en tehlikelisi','“Mezarlığa da gömmeyeceğiz. Herkes kendi bahçesine, hemen.”'),('Kilise kapanmaz','“Dua dağda da edilir.”')]),
 A('On dört ay',
  T('Elizabeth Hancock sekiz günde kocasını ve **altı çocuğunu** kendi elleriyle gömdü. Mezarları bugün tarlada, küçük bir duvarın içinde. Mompesson’ın eşi Catherine de ağustosta öldü.',**KIR,**{f'm{i}':ob('mezar',70+i*56,240,s=0.8) for i in range(7)}),
  F('Kasım 1666’da bitti: yaklaşık **260 ölü**. Köyün kaç kişi olduğu tartışmalı: 350 diyen de var, 700 diyen de. Çevreye yayılmadı. Köy müzesinin çatısında bugün bir **sıçan** döner.','sican')),
 tani('Eyam’dan sonra',
  q3('Bazı tarihçiler soruyor: herkesi köyde tutmak yerine **sağlamları** yakındaki boş kırlara dağıtsalardı?',dict(**KIR,a=ob('ev',140,240),b=kisi(330,240,s=0.6,c=SAG),c=kisi(400,240,s=0.6,c=SAG)),['Köyde daha az kişi ölebilirdi','Hiçbir şey değişmezdi, aynı olurdu','Herkes ölürdü'],'Pireler evlerdeydi. Köy başkalarını korudu, **kendine** ağır ödedi. Bugünkü kural: hastayı ayır, sağlamı da hastayla **aynı yere kilitleme**.',['','Pirenin yaşadığı yer önemliydi.','Kıra çıkanlar pireden uzaklaşırdı.']),
  q3('2020’de limanda bekletilen bir yolcu gemisinde salgın **içeride** büyüdü; 3.700 kişinin 700’den çoğu hastalandı. Eyam’a benzeyen yanı?',dict(**SU,a=ob('gemi',240,250,s=1.8)),['Sağlamla hasta aynı yerdeydi','Gemiden kaçıp saklananlar oldu','Kimse yemek getirmedi'],'Dışarıyı korurken **içeridekini** de düşün: ayrı oda, ayrı hava, erken tahliye.',['','Kaçan olmadı.','Yemek kapılara bırakıldı.'])),tag='Yap')

# ───────── istanbul
istanbul=lambda ILK:D('istanbul','İstanbul’da karantina',9,
 A('Boğaz’ın eski misafiri',
  T('İstanbul bir liman ve kavşak: veba 542’den 1800’lere defalarca geldi. 1812’deki salgında on binlerce kişi öldü. Avrupalı elçiler yazın **Tarabya’ya**, Adalar’a çekilirdi.',**dict(SU,zf=ob('fon',240,145,z=-9,c='#d8e4ea')),a=ob('cami',130,240,s=1.2),b=ob('gemi',350,246,s=1.2,an='salla')),
  F('1836’da kent yine hastalandı. **Kız Kulesi** hastaneye çevrildi: suyun ortasında, kimsenin yanlışlıkla uğramayacağı bir yer. Bugün fotoğrafı çekilen kule, o günlerde bir **tecrit odasıydı**.','kizkulesi')),
 ILK,
 B('adim','Tahaffuzhane: temizlik fabrikası',
  F('1860’larda İzmir yakınında, **Urla’daki** adaya kurulan karantina merkezi. Hacdan, doğudan gelen gemiler buraya yanaşırdı. Binalar ve kazanlar bugün de yerinde. Yolcuysan şunları yaşardın:','urla'),
  ZZ('Gemide yoklama','Hekim gemiye çıkar: yolda hasta ya da ölü var mı? Karantinadaki gemi **sarı** bayrak çeker.',**SU,a=ob('gemi',220,250,s=1.7),b=ob('kutu',350,80,w=80,h=54,t='',c='#f2c230')),
  ZZ('Eşya kazana','Elbiseni, yatağını bir vagona koyarsın. Raylar onu koca bir **buhar kazanına** sokar: yüz dereceden sıcak. Bit de pire de biter.',**ODA,a=ob('kutu',330,170,w=180,h=110,t='buhar',c='#c9ced6',z1=30),b=ob('kutu',110,205,w=90,h=50,t='eşya',c='#e8dcc0'),c=ok(165,205,232,205)),
  ZZ('Yıkanma','Sen de duşa. Kadınlar ve erkekler ayrı kapıdan; çıkışta temiz bir önlük, sonra buharı üstünde elbisen.',**ODA,a=kisi(150,c='#f4efe2'),b=kisi(240,c='#f4efe2',s=0.8),c=kisi(330,c='#f4efe2')),
  ZZ('Bekleme ve kâğıt','Hasta çıkmadıysa kısa, çıktıysa günlerce koğuşta. Doktor her sabah bakar. Son gün bir kâğıt: “**temizdir**”. Onsuz İzmir’e ayak basamazsın.',a=ob('belge',240,140,w=170,h=170,t='temizdir',z1=26,muhur=1)),giris=1),
 tani('Adadaki memur',
  q3('Zengin bir yolcu: “Ailem birinci mevkide, hasta yok. Hamallarla **aynı** işlemden geçmeyelim.”',dict(**ODA,a=kisi(150,c='#6b3a4a',sapka='fotr',t='yolcu'),b=kisi(330,c='#3f5a6a',sapka='kasket',t='sen')),['Kural gemiye göre, herkese aynı','Onları gece kısa yoldan geçiririm','Para öderlerse olur'],'Marsilya’yı düşün: delik, **değerli** görülen şeyden açıldı. Pire mevki bilmez.',['','1720’de ipek de böyle geçti.','Bir kâğıdın değeri, satılmamasındadır.']),
  q3('Yolcuların bir bölümü adada bekletilmeye kızıyor, bağırıyor. Hangi söz işe yarar?',dict(**ODA,k=ob('kalabalik',240,240,n=12)),['“Hasta çıkmazsa salı günü gidiyorsunuz”','“Emir böyle, itiraz istemiyorum”','“Bilmiyoruz, bekleyin”'],'İnsan beklemekten çok **belirsizliğe** isyan eder. Kuralı ve tarihi söyle.',['','Emir korkutur, ikna etmez.','En kötüsü bu.'])),tag='Yap')

# ───────── sanat
sanat=D('sanat','Ölümle dans',8,
 A('Herkesi dansa kaldıran',
  F('1400’lerde kilise duvarlarında yeni bir resim: iskeletler papayı, kralı, köylüyü, bebeği **dansa** kaldırıyor. Adı **ölüm dansı**. Mesaj tek: sıra herkese gelir, rütbe sorulmaz.','dans'),
  F('**Pieter Bruegel**, 1562 dolayı: “Ölümün Zaferi”. İskelet ordusu yürüyor. Sağ alt köşede iki sevgili **müzik çalıyor**, hiçbir şeyin farkında değiller. İki yüz yıl geçmiş, Avrupa hâlâ o resmi görüyor.','olum')),
 A('Yarım kalan işler',
  F('**Siena**, 1339: çok daha büyük bir kilise başladı; bugünkü katedral onun yalnız **yan kolu** olacaktı. 1348’de ustalar öldü, para bitti. En sağdaki kemerler yeni yapının parçası; öyle kaldı.','siena'),
  T('Usta ölünce bilgi de ölür. El yazması yazacak kişi azaldı, emek pahalandı. Tarihçilerin bir bölümü yüz yıl sonra **matbaanın** kârlı olmasını biraz da buna bağlar.',yeni=1,a=cb(130,60,'emek ucuz','elle yaz'),b=cb(340,150,'emek pahalı','makine ara',c='#c8553d'))),
 fms('Veba efsaneleri','Çok anlatılır. Doğru mu, uydurma mı?',[('d','Doğru'),('e','Efsane')],
  ('🌹','İngilizlerin “Ring a ring o’ roses” tekerlemesi vebayı anlatır','e','Sözler 1800’lerde yazıya geçti; veba yorumu **İkinci Dünya Savaşı’ndan sonra** çıktı.','Tekerleme ne zaman yazıya geçti?'),
  ('🎭','Gagalı maske, 1348’in doktorlarının kıyafetidir','e','1600’lerin buluşu. Üç yüz yıl sonrası.','Önceki derslerden hatırla.'),
  ('🔥','Papa salgında iki büyük ateşin arasında oturdu','d','Hekimi kötü havadan korumak istedi. Sıcak, belki **pireleri** uzak tuttu.','Kötü hava kuramı ne gerektirir?'),
  ('📛','İnsanlar o yıllarda buna “Kara Ölüm” derdi','e','“Büyük ölüm” derlerdi. “Kara” sözü yüzyıllar sonra yerleşti.','Ad, olaydan çok sonra konabilir.'),
  ('🧬','Bakteri yüzlerce yıllık dişlerde bulundu','d','Diş özündeki kan kalıntısından DNA okundu.','Kemikler ne saklar?')),
 tani('Resmi okumak',
  q3('Ölüm dansı kralla köylüyü **yan yana** çiziyor. Salgından sonraki hangi değişimle aynı yöne bakar?',dict(a=ob('resim',240,140,n='veb-dans',w=250,cer=1)),['Emekçi kendi değerini fark etti','Krallar eskisinden daha güçlü oldu','Kiliseler boşaldı'],'Tarlada pazarlık, duvarda **eşitlik**: ikisi de aynı kuşağın eseri.',['','Tersine, sorgulandılar.','İnanç bitmedi, biçim değiştirdi.']),
  q3('Bir belgeselde 1348 sahnesinde gagalı doktorlar dolaşıyor. Bundan ne **çıkarırsın**?',dict(a=ob('resim',240,140,n='veb-gaga',w=180,cer=1)),['Öteki bilgilerini de denetlerim','Demek ki kıyafet daha eskiymiş','Belgesel tamamen uydurmadır'],'Bir hata her şeyi çürütmez ama **uyandırır**. Kaynağına bak: tarih veriyor mu, kim diyor?',['','Canlandırma kanıt değildir.','Acele: geri kalanı doğru olabilir.'])),tag='Öğren')

# ───────── snow
random.seed(7)
nk=lambda n,x,sx,y,sy,x0=16,x1=464:[[max(x0,min(x1,round(random.gauss(x,sx)))),max(16,min(284,round(random.gauss(y,sy))))] for _ in range(n)]
OL1=nk(52,246,46,146,36);OL2=nk(34,203,18,88,24,130,236)
snow=D('snow','Tulumbanın kolu',10,
 A('Suyu suçlayan doktor',
  F('Londra, 1854. **Kolera**: sabah sağlam, akşam ölü. Herkes yine “kötü hava” diyor. **John Snow** farklı düşünüyor: bağırsak hastalığıysa ağızdan girmeli. Suyla.','snow'),
  F('Eylül başında Soho’da on günde **500’den çok** kişi öldü. Snow kapı kapı gezdi, her ölümü haritaya küçük siyah bir çizgi olarak koydu. Bu, onun haritası. Çizgilerin ortasında bir tulumba var.','snowharita')),
 dict(t='vbsnow',h='Hangi tulumba?',tur=[
  dict(b='Her siyah kare bir ölüm. Evlerde musluk yok; su sokaktaki **tulumbadan**. Hangisinin kolunu sökersin?',tul=[['Broad',240,150],['Warwick',112,82],['Carnaby',82,226],['Rupert',384,236],['Titchfield',396,66]],dogru=0,olum=OL1,ex='**Broad Sokağı**. 8 Eylül’de kolu söktüler. Salgın zaten yavaşlamıştı ama kuşku artık haritadaydı.'),
  dict(b='Başka bir kasaba (kurgu). Ortada bir **duvar** var, tek kapısı güneyde. İnsanlar yürüyerek su alır.',tul=[['Kale',292,92],['Pazar',112,140],['Köprü',404,226],['Bahçe',82,250]],dogru=1,olum=OL2,duvar=[250,226,270],ex='**Pazar**. Kuş uçuşu Kale daha yakındı ama duvar vardı. Snow da mesafeyi **yürüyerek** ölçtü; haritasının asıl zekâsı buydu.')]),
 A('Uymayan iki ev',
  T('Kanıt, uymayanları açıklayınca güçlenir. Tulumbanın dibindeki **bira fabrikasında** 70 işçiden koleradan ölen yok. Neden? İşçiler bedava bira içiyor; tulumbaya gitmiyorlar.',**KENT,a=ob('vbev',150,240,h=120,w=100,t='bira'),b=ob('kalabalik',360,240,n=9)),
  T('Bir de tersi: kilometrelerce uzakta, Hampstead’de bir kadın öldü. Snow gitti, sordu: eskiden Broad Sokağı’nda otururmuş, suyunun tadını özler, **her gün bir şişe getirtirmiş**.',yeni=1,**KIR,a=ob('ev',360,240,s=1.2),b=kisi(130,c='#8a7a4a',t='şişeyi getiren'),c=ok(180,180,300,180)),
  F('Kuyunun bir metre ötesinde eski bir **lağım çukuru** sızdırıyordu; hasta bir bebeğin bezleri oraya yıkanmıştı. Bugün o sokakta kolsuz bir tulumba durur; hekimler her yıl toplanıp kolu yine söker.','tulumba')),
 tani('Haritacı gözü',
  q3('Bir düğünden sonra 60 kişi zehirlendi. Haritaya değil **menüye** bakacaksın. Snow gibi ilk sorun ne?',dict(a=kt(110,140,'pilav',120,70,'#fff1cc',z1=22),b=kt(240,140,'tavuk',120,70,'#f6d9cf',z1=22),c=kt(370,140,'ayran',120,70,'#dfe6f2',z1=22)),['Hasta olmayanlar neyi yemedi?','Yemek kişi başı kaç liraya çıktı?','Aşçı nereli?'],'Hastalar kadar **sağlamlar** da konuşur: bira fabrikası gibi.',['','Fiyat mikrop taşımaz.','Suçlu aramak kaynağı bulmaz.']),
  q3('Sel oldu, musluktan **bulanık** su geliyor. Evde ne yaparsın?',dict(a=ob('kutu',240,150,w=90,h=130,t='su',c='#c9b48e',z1=26)),['Kaynatırım, en az bir dakika','Tülbentten geçirir, dinlendiririm','Koklar, kokmuyorsa içerim'],'Kolera, tifo, ishal mikropları **kaynamada** ölür. Diş fırçalarken, salata yıkarken de o suyu kullan.',['','Tülbent mikrobu tutmaz.','Broad Sokağı’nın suyu berrak ve lezzetliydi.'])),tag='Yap')

# ───────── pire
pire=D('pire','Pireyi yakalayanlar',10,
 A('Hong Kong, 1894',
  F('Veba beş yüz yıl sonra yine dünyayı dolaşıyor. **Alexandre Yersin**, 30 yaşında. Hastanede yer bulamadı; bahçeye **samandan** bir kulübe kurdu, bahşişle ölülerin şişliklerinden örnek aldı.','yersin'),
  T('Mikroskopta kaynaşan küçük çubuklar. Sonra sokaktaki **ölü sıçanlara** baktı: aynı çubuklar. Bakteri bugün onun adını taşır: Yersinia pestis. Japon Kitasato da aynı günlerde bir bakteri bildirdi.',yeni=1,a=ob('daire',140,140,w=78,c='#e9dcc0'),**{f'b{i}':ob('daire',100+i*20,120+(i*37)%50,w=7,c=K) for i in range(5)},s=ob('sican',350,220,s=1.3,olu=1),e=yazi(245,150,'=',44,OR))),
 A('Peki sıçandan insana nasıl?',
  F('Dört yıl sonra Hindistan, Karaçi. **Paul-Louis Simond** bazı hastaların bacağında, şişlikten önce çıkan küçük bir **kabarcık** gördü. İçi bakteri dolu: bir şey ısırmış olmalı. Kanıt gerekiyordu.','simond'),
  T('Gözlemi: **yeni** ölmüş sıçana dokunan hastalanıyor, bir gün beklemiş ölüye dokunan hastalanmıyor. Beden soğuyunca onu kim terk eder? Pireler.',yeni=1,**ODA,a=ob('sican',130,232,s=1.2,olu=1),p=ob('pirecik',170,190,an='zipla',s=1.2),b=ob('sican',350,232,s=1.2,olu=1),t1=yazi(130,120,'sıcak: bulaştırır',19,K),t2=yazi(350,120,'soğuk: bulaştırmaz',19,Yy))),
 dict(t='vbdeney',h='Deneyi sen kur',b='Solda vebadan yeni ölmüş bir sıçan, sağda sağlam biri. Üç koşulu aç kapat, deney yap. Meslektaşların yalnız **tek şeyi** değiştiren iki deneye inanır.',ex='Simond’un kafesi buydu: dokunamayan iki sıçan. Pire varken sağlam olan **hastalandı**, pire yokken yaşadı. O gün, insanlığı vebanın ortaya çıkışından beri korkutan bir sırrı açtığını yazdı.'),
 A('On yıl inanmadılar',
  T('1898’de yayımladı, çoğu meslektaşı **inanmadı**. Hindistan’da bir kurul 1905’ten sonra deneyleri geniş ölçüde tekrarladı ve haklı buldu.',a=cb(130,40,'1898','deney'),b=cb(340,150,'1908','kabul',c='#5fb36a')),
  T('Sonuç limanlara yansıdı: gemi halatlarındaki o **teneke diskler** sıçan tırmanmasın diyedir. Bir de sıra: önce **pireyi** ilaçla, sonra sıçanı öldür. Tersini yaparsan aç pireler insana atlar.',yeni=1,**SU,a=ob('gemi',130,250,s=1.5),b=ob('cizgi',200,170,x2=440,y2=210,c='#8a6a3a',w=5),c=ob('daire',320,190,w=24,c='#c9ced6'))),
 tani('Deney kafası',
  q3('“Bu şurubu içtim, nezlem **bir haftada** geçti.” Simond ne sorardı?',dict(a=ob('kutu',240,150,w=80,h=120,t='şurup',c='#f0c9bd',z1=22)),['İçmeyenlerinki kaç günde geçti?','Şurubu günde kaç kaşık içtin, tok muydun?','Şurup kaç liraydı?'],'Nezle ilaçsız da bir haftada geçer. **Karşılaştırma yoksa** kanıt yok.',['','Doz sonraki soru.','Fiyat etki değildir.']),
  q3('Evde sıçan var. Komşun “hemen **zehir**” diyor. İlk iş?',dict(**ODA,a=ob('sican',240,236,s=1.5)),['Yiyeceği kapatır, deliği tıkarım','Zehri mutfağın köşelerine serperim','Kediyi içeri salarım'],'Yiyeceksiz ve girişsiz evde kalmaz. Zehir çocuğa ve evcil hayvana da **zehirdir**; duvar içinde ölen de sorun olur.',['','Çocuk varsa çok riskli.','Kedi bazısını tutar, delik kalır.'])),tag='Yap')

# ───────── asi
asi=D('asi','İstanbul’dan mektup',10,
 A('Edirne’den Londra’ya',
  F('1717. İngiliz elçisinin eşi **Mary Wortley Montagu**, yüzünde çiçek hastalığının izleriyle Osmanlı’ya geldi. Mektubunda anlattı: yaşlı kadınlar, hafif hastadan alınan sıvıyı **iğneyle** çocukların koluna veriyor.','montagu'),
  T('Çocuk hafif hastalanıp kalkıyor, bir daha çiçek olmuyordu. Montagu oğluna İstanbul’da, kızına 1721’de Londra’da yaptırdı. Yöntemin riski vardı; hastalığınki kat kat büyüktü.',yeni=1,a=cb(150,20,'iğneyle ölüm','~%2',c='#5fb36a'),b=cb(330,170,'hastalıkla ölüm','~%25',c='#c8553d'))),
 A('İnek çiçeği',
  F('**Edward Jenner**, 1796. Köylüler bilirdi: süt sağan kadınlar inekten hafif bir çiçek kapar, insan çiçeğine yakalanmazdı. Jenner bunu bahçıvanının sekiz yaşındaki oğlunda denedi. Bugün hiçbir **etik kurul** izin vermez.','jenner'),
  T('Latince inek “vacca”; Batı dillerindeki **vaccine** sözcüğü oradan. 20. yüzyılda bile 300 milyon ölü. 1977’de son doğal vaka, 1980’de ilan: insanın **sildiği** ilk hastalık.',yeni=1,a=cb(110,170,'20. yüzyıl','300 mn ölü',c='#c8553d'),b=cb(240,20,'1977','son vaka',c='#e0a030'),c=cb(370,2,'1980','0',c='#5fb36a'))),
 A('Aşı olmayanı koruyan aşı',
  T('R’yi hatırla: bir hasta kaç kişiye? R = 5 ise beş kişi. Beşten **dördü** aşılıysa hastalık yalnız bire geçer. Bebekler ve aşı olamayanlar, ötekilerin **arkasında** korunur.',a=kisi(80,c=HASTA,yuz='uzgun'),**{f'b{i}':kisi(190+i*56,c='#5fb36a' if i<4 else SAG,s=0.85) for i in range(5)}),
  T('Durdurma eşiği: **1 − 1/R**. R = 5 için 1 − 1/5 = %80. R büyüdükçe eşik yükselir. Aşağıda üç hastalık, üç köy.',yeni=1,a=yazi(240,140,'eşik = 1 − 1/R',42,OR))),
 dict(t='vbasi',h='Eşiği bul',tur=[
  dict(b='**Mevsim gribi**: bir hasta yaklaşık 1,5 kişiye. Aşın az; **en azıyla** durdur.',R=1.5,ex='Yaklaşık **üçte biri** yetti. Virüs her yıl değiştiği için grip aşısı yenilenir.'),
  dict(b='**Çiçek**: bir hasta 5 kişiye.',R=5,ex='**%80**. Dünya sonunda her vakanın çevresini halka halka aşılayarak bitirdi.'),
  dict(b='**Kızamık**: en bulaşıcılardan. Bir hasta 15 kişiye.',R=15,ex='**%94**. Bir okulda on çocuktan biri aşısızsa salgın çıkabilir. Kızamığın sık sık geri dönmesi bu yüzden.')]),
 tani('Sınıf kapısı',
  q3('30 kişilik sınıfta herkes kızamık aşılı, **bir çocuk** lösemi tedavisi görüyor, aşı olamıyor. Onu ne korur?',dict(**ODA,a=ob('kalabalik',180,240,n=12,c='#5fb36a'),b=kisi(380,c=SAG,s=0.8)),['Öteki 29’unun aşısı','Pencerelerin hep açık olması','Kendi bağışıklığı'],'Kapıdan girecek mikrobu taşıyacak **kimse yok**. Aşı bazen başkası için olunur.',['','Kızamık havada uzun süre kalır; yetmez.','Tedavi onu zayıflattı.']),
  q3('Biri diyor ki: “Bu hastalığı **kimse görmedi**, aşısı neden sürsün?”',dict(a=yazi(240,130,'yıllardır vaka yok',32,Yy)),['Aşı sayesinde görülmüyor','Haklı, artık bırakılabilir','Yalnız çocuklar olsun yeter'],'Duvar işe yaradığı için arkasını unutuyoruz. Çiçek aşısı ise bırakıldı: o hastalık **dünyadan silindi**.',['','Oran eşiğin altına inince geri gelir.','Eşik bütün topluluk için.'])),tag='Yap')

# ───────── grip
grip=D('grip','1918: iki kent',10,
 A('Adı yanlış grip',
  F('1918, Kansas’ta bir kışla. Sonbaharda bütün dünya. Savaşan ülkelerde sansür vardı; tarafsız İspanya’nın gazeteleri açıkça yazınca adı **İspanyol gribi** kaldı. Kaynağı büyük olasılıkla orası değildi.','funston'),
  T('Yaklaşık **50 milyon** ölü: savaşın kendisinden çok. Tuhaflığı şuydu: grip çoğu kez bebekle yaşlıyı öldürür, bu **yirmi otuz yaşındakileri** de. İlaç, aşı yok. Elde yalnız Ragusa’nın bilgisi var.',yeni=1,a=cb(110,140,'bebek','yüksek'),b=cb(200,40,'10 yaş','düşük'),c=cb(290,150,'28 yaş','yüksek',c='#c8553d'),d=cb(380,140,'yaşlı','yüksek'))),
 A('Bir geçit töreni',
  F('**Philadelphia**, 28 Eylül 1918. Hekimler uyardı; yönetim savaş geçidini iptal etmedi: **200 bin kişi** kaldırımda. Üç gün sonra hastanelerde boş yatak yoktu. Altı haftada 12 bin ölü.','gecit'),
  T('**St. Louis** ilk vakalardan hemen sonra okulları, sinemaları, kiliseleri kapattı; kalabalık yasak. En kötü haftasındaki ölüm oranı Philadelphia’nınkinin yaklaşık **sekizde biri** oldu.',yeni=1,a=cb(150,165,'Philadelphia','8',c='#c8553d'),b=cb(330,21,'St. Louis','1',c='#5fb36a')),
  F('Seattle polisleri, 1918. Tramvaya maskesiz binmek yasak. **Maske kavgaları** da oldu; San Francisco’da “Maske Karşıtları Birliği” bile kuruldu. Yüz yıl sonra çok tanıdık.','maske')),
 dict(t='vbegri',h='Eğriyi yatır',b='100 bin kişilik kent, **450 yatak**. En çok 45 gün kapatabilirsin. Çok erken kapatıp açarsan hastalık bekler. **Ne zaman, kaç gün?**',R=2,kap=450,gun=45,ex='Hasta sayısı çok azalmadı; **aynı güne yığılması** önlendi. “Eğriyi yatırmak” budur: yatağa sığan hastanın şansı artar.'),
 tani('Belediye başkanı',
  q3('Kapattın, vakalar düştü. Esnaf haklı olarak bunalmış: “Bitti işte, **açalım**.” Eğride ne gördün?',dict(a=cb(130,60,'şimdi','az'),b=cb(330,160,'erken açınca','2. dalga',c='#c8553d')),['Adım adım açar, izlerim','Hepsini bugün, birden açarım','Bir yıl açmam'],'St. Louis kasımda gevşedi, **ikinci tepeyi** gördü ve yeniden kapattı. Az hasta, bitmiş hasta değil.',['','Hastalanmamış insan hâlâ çok.','Bedel büyür: işsiz, aç, yalnız.']),
  q3('“Alınan önlemler abartıydı, bak **o kadar da** ölen olmadı.” Nerede yanılıyor olabilir?',dict(a=yazi(240,140,'olmayan felaket',36,G1)),['Önlemsiz hâlini görmedi','Hiç yanılmıyor, sayı ortada','Sayılar gizlendi'],'Buna **önlem paradoksu** denir: işe yarayan önlem, kendini gereksiz gösterir. İki kenti yan yana koymak bu yüzden değerli.',['','Karşılaştırma olmadan bilinemez.','Kanıtın yoksa iddia etme.'])),tag='Yap')

# ───────── sınav
sinav=D('sinav','Kriz masası',12,
 karar('Ada devleti',
  dict(z='1. gün',b='Hayali bir ada devletinin sağlık bakanısın. Komşu limanda bilinmeyen bir hastalık: 40 hasta, 6 ölü. Kuluçkası **2–9 gün**. Bugün oradan **üç gemi** geliyor; birinde muz var.',a=dict(**SU,g=ob('gemi',330,250,s=1.4,an='salla'),k=kisi(90,c='#3f5a6a',ceket=1,t='sen')),
   o=[['Açıkta 9 gün bekletirim','Muz karardı, ithalatçı küstü. 6. günde bir gemide **iki hasta** çıktı.'],['Ateş ölçer, içeri alırım','Kimsenin ateşi yoktu. Kuluçkadaki tayfa 6. günde pazarda dolaşıyordu.']]),
  dict(z='12. gün',b='Kentte ilk hasta. Danışmanın: “Duyurursak **turizm** biter; sessizce araştıralım.” Gazeteci arıyor.',a=dict(g=None,b=ob('balon',320,110,t='Doğru mu?')),
   o=[['Bildiğimi ve bilmediğimi söylerim','Üç otel iptali geldi. Ama kırk kişi “ben de hastayım” diye **kendisi** aradı.'],['“Söylenti” derim','İki gün sonra gerçek sızdı. O günden sonra söylediğin hiçbir şeye inanmadılar.']]),
  dict(z='20. gün',b='R = 1,8. Üç kart var: **okulları kapatmak**, hastaları ve yakınlarını **evde tutmak**, **sınırı** kapatmak. Bütçe ikisine yetiyor. Hastalık zaten içeride.',a=dict(b=None,c=ob('kutu',330,130,w=150,h=80,t='R = 1,8',tc='#1d1514',c='#f6d9cf',z1=26)),
   o=[['Evde tutmak ve okullar','R 0,8’e indi. Hastayı ayırmak **gün sayısını**, okul **yakınlığı** azalttı.'],['Sınır ve okullar','Dışarıdan gelen durdu, içeride büyüyen durmadı: R 1,3.']]),
  dict(z='45. gün',b='Vakalar azaldı. Sahilde bir mahalle suçlanıyor: “**Onlar** getirdi.” Camları kırılan dükkânlar var.',a=dict(c=None,d=ob('bina',330,240,h=100,w=120,t='')),
   o=[['Mahalleye gider, birlikte konuşurum','Kırılan camı birlikte taktınız. Strazburg’u hatırlayan biri vardı: **sendin**.','son','Salgın bitti, kent kaldı'],['Kendi hâline bırakırım','Hastalık haftalar içinde bitti. Nefret yıllar sürdü.','son','Yalnız hastalık bitti']]),
  ex='Beş yüz yıllık dört ders: en uzun kuluçka kadar **bekle**, açık konuş, R’yi **1’in altına** indir, suçlu arama.'),
 dict(t='vbyol',h='Haritayı bir daha oku',tur=[dict(b='**Köln’ü** koru: karanın ortasında. İki liman, en az dört ay.',hedef='kol',n=2,en=120,ex='Köln’e hastalık Paris’ten geliyordu; Paris’e de **Marsilya ve Cenova’dan**. Uzaktaki kenti korumak için yolun başına bakarsın.')]),
 fms('Kim, neyi buldu?','Her buluş hangi soruyu yanıtladı?',[('b','Ne kadar beklemeli?'),('k','Nereden geliyor?'),('s','Ne kadar büyük?')],
  ('⛵','Ragusa, 1377: adada otuz gün','b','En uzun kuluçkayı aşan bekleme.','Adada ne yapıyorlardı?'),
  ('🗺️','Snow, 1854: ölüm haritası','k','Ölümler bir **tulumbanın** çevresinde toplandı.','Haritanın ortasında ne vardı?'),
  ('📜','Londra listeleri, 1665','s','Olağandan fazlası, saklanamayan sayıdır.','Perşembe kâğıdı neyi sayardı?'),
  ('🐀','Simond, 1898: iki kafes','k','Sıçandan insana giden köprü: **pire**.','Kafesler arasında ne atlıyordu?'),
  ('🦠','Yersin, 1894: mikroskop','k','Hastalığın kendisi: bakteri.','Mikroskopta ne gördü?')),
 tani('Son iki',
  q3('Yeni bir hastalık: “hasta başına bulaşma **0,9**” deniyor. Haber başlığı “Salgın patladı!” Ne düşünürsün?',dict(a=yazi(240,140,'R = 0,9',50,Yy)),['1’in altında: kendiliğinden söner','Yakında herkes hastalanacak demektir','0,9 kişi olmaz, hata var'],'Yine de izlenir: davranış değişirse R de değişir.',['','1’in üstünde olsaydı.','Ortalama: on hasta dokuz kişiye.']),
  q3('Kuluçka çoğu kişide 4 gün, en uzun **11 gün**. Kaç gün beklenir?',dict(a=cb(120,140,'4','çoğu'),b=cb(240,60,'8',''),c=cb(360,16,'11','en geç',c='#c8553d')),['11','4','40'],'Süreyi **en geç kalan** belirler. Kırk gün geleneği güvenliydi, ama kuluçkayı bilen beklemeyi kısaltır.',['','Çoğunluğa göre seçersen geç kalanlar kaçar.','Bilgi, ada nöbetini kısaltır.'])),tag='Yap')

REV=[dict(k='Limanı kapatmak ne kazandırır?',v='Zaman. Hastalık başka yoldan dolaşır; o arada hazırlanırsın.'),dict(k='Fazladan ölüm',v='Bütün ölümler − olağan ölümler. Yazılan nedene bakmaz, kandırılamaz.'),dict(k='Eyam’ın sınır taşı',v='Köyden çıkmayan halk, parayı sirkeli deliklere bırakıp yiyecek aldı (1666).'),dict(k='Snow’un haritası',v='1854 Londra: kolera ölümleri Broad Sokağı tulumbasının çevresindeydi.'),dict(k='Bir deneyi inandırıcı yapan',v='İki deney arasında yalnız tek şeyin değişmesi. Simond: pire var / yok.'),dict(k='Aşı eşiği',v='1 − 1/R. Çiçekte %80, kızamıkta %94.'),dict(k='Eğriyi yatırmak',v='Hastaları aynı güne yığmamak; yataklar yetsin.')]
