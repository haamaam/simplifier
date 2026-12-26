from kur import *
ID='renk'
TR='#b85a00';YS='#2f7d43';GR='#6b645c'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t'] in('mix','rgb','contrast','kelvin')},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
def eski(k,**q): return dict(E[k],**q)
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def dr(x,y,c,w=44,t=None,**k): return ob('daire',x,y,w=w,c=c,**dict(k,**({'t':t} if t else {})))
def gri(b): return dict(b,f='gri')
def oda(t=None,**k):
  r=ob('oda',240,140,**k)
  if t:r['t']=t
  return r

deger=D('deger','Gözünü kıs',7,
 A('Titreyen güneş',
  G('1872, Le Havre limanı. **Monet** sisli bir sabahı bir oturuşta boyar. Bu resmin adı koca bir akıma ad olacak: *İzlenim*.'.replace('*İzlenim*','“İzlenim”'),'monet-dogus'),
  G('Güneşe bak. Turuncu, gri-mavinin içinde neredeyse **titriyor**. Boyası gökyüzünden daha parlak gibi, değil mi?','monet-dogus',[0.6,0.33,2.4]),
  gri(G('Renkleri çıkardım. Güneş **kayboldu**. Demek ki gökyüzünden parlak değilmiş; onunla **aynı koyuluktaymış**.','monet-dogus',[0.6,0.33,2.4])),
  gri(G('Beynin rengi ve aydınlığı **ayrı yollardan** işler. Biri “orada güneş var” der, öteki “orada bir şey yok”. Titreme bu anlaşmazlıktır.','monet-dogus'))),
 A('Üç düğme',
  T('Her rengin üç özelliği var. **Ton**: kırmızı mı, mavi mi? Herkesin “renk” dediği bu.',a=dr(130,130,'#d8342a'),b=dr(240,130,'#e0b020'),c=dr(350,130,'#2f6fc0'),y=Y(240,220,'ton',24)),
  T('**Doygunluk**: ne kadar canlı? Çamaşır suyunda solan tişört doygunluğunu kaybeder.',a=dr(130,130,'#d8342a'),b=dr(240,130,'#b86a62'),c=dr(350,130,'#94807d'),y=dict(t='doygunluk')),
  T('**Değer**: ne kadar koyu ya da açık? Ressamların ilk öğrendiği budur. Gözünü **kısarsan** renk silinir, değer kalır.',a=dict(c='#5a1410'),b=dict(c='#d8342a'),c=dict(c='#f4b5ae'),y=dict(t='değer'))),
 dict(t='rndeger',h='Koyudan açığa',b='Ton seni kandıracak. **Gözünü kıs**, en karanlık olandan başlayarak dokun.',tur=[['#2b2f6b','#2f8f4a','#e88a2a','#f7e36a'],['#b01e28','#1f7fd0','#8a4fb0','#e8b53a','#3a2418'],['#e8322a','#0f5a3a','#f2a0b8','#7a5fc0','#c9d64a']],ex='Bir fotoğrafı siyah beyaza çevirince güzel duruyorsa **değerleri** sağlamdır. “Değer işi yapar, övgüyü renk alır” derler.'),
 S('Salonuna yeni bir halı aldın. Koltukla rengi bambaşka ama oda yine **dümdüz** ve sıkıcı duruyor. En olası neden?'.replace('**',''),['Halı, koltuk ve zemin aynı koyulukta','Halının tonu koltuğa uymuyor','Odada yeterince farklı renk yok','Halının deseni fazla küçük'],'Telefonla fotoğrafını çekip **siyah beyaz** yap: her şey tek bir griye döndüyse sorun renkte değil, değerdedir. Bir koyu ya da bir açık parça odayı uyandırır.'),tag='Yap')

goz=D('goz','Gözün yalan söyler',8,
 A('Aynı gri, iki ayrı gri',
  T('Soldaki kare **açık** gri, sağdaki **koyu** gri. Bundan eminsin.',k=ob('sis',240,145,u=0)),
  T('Aralarına aynı boyadan bir köprü koyuyorum. İkisi **aynı**ymış.',k=dict(kop=1)),
  T('Göz ışığı ölçmez, **karşılaştırır**. Koyu zemindeki kare komşusuna göre açık, açık zemindeki koyu görünür. Bildiğin hâlde yine göreceksin.',k=dict(kop=0))),
 dict(t='rnikiz',h='Kendin dene',b='Sağdaki kareyi, soldakiyle **aynı görünene** kadar ayarla. Hesap yapma, gözüne güven.',a='#17171c',b2='#efeee9',r=128,v0=96,ex='Boyacı kartelasında açık görünen gri, beyaz tavanın yanında **koyu** durur. Numuneyi hep duracağı yerin yanında dene.'),
 dict(t='rnart',h='Olmayan bayrak',b='Bu bayrakta bir terslik var. **Yirmi saniye** ortadaki noktaya bak; sonra ekran beyaz olacak.',sn=20,ex='Gözündeki hücreler camgöbeğine baka baka **yoruldu**. Beyaza dönünce yorulmayanlar öne geçti: camgöbeğinin karşıtı **kırmızı**, siyahın karşıtı **beyaz**. Cerrahların önlüğü bu yüzden yeşil: kana bakan gözde aynı iz oluşmasın diye.'),
 A('Mavi mi, beyaz mı?',
  T('2015’te bir **elbise** fotoğrafı dünyayı ikiye böldü. Yarısı “mavi siyah” dedi, yarısı “beyaz altın”. İkisi de aynı ekrana bakıyordu.',a=kt(130,130,'mavi\nsiyah',130,100,'#5b6fae',tc='#14141a',z1=24),b=kt(350,130,'beyaz\naltın',130,100,'#eceef6',tc='#a8873a',z1=24)),
  T('Beyin her renkten **ışığın payını** düşer. Gölgede sananlar maviliği gölgeye yazdı, beyaz gördü. Lamba altında sananlar mavi gördü. Gerçeği mavi-siyahtı.',yeni=1,k=kisi(240,235,s=1.4),b=ob('balon',240,66,t='ışık ne renk?')),
  T('Beyaz tişörtün mum ışığında da **beyaz** görünmesi aynı hesap sayesinde. Kamera bu hesabı yapamaz; o yüzden akşam fotoğrafları sararır.')),tag='Yap')

boya=D('karistir','Boya neden kararır?',9,
 A('Boya ışığı yutar',
  T('Sarı boyaya beyaz ışık düşer. Boya **mavi** kısmı yutar, gerisini geri yollar. Gözüne gelen artan ışıktır: sarı.',a=dr(330,170,'#f2cf1a',56),i1=ob('ok',90,60,x2=285,y2=140,c='#c23b2e',w=5),i2=ob('ok',110,40,x2=305,y2=120,c='#3a9a4a',w=5),i3=ob('ok',130,20,x2=318,y2=108,c='#2f6fc0',w=5)),
  T('Yani her boya bir **hırsız**. İki boyayı karıştırınca iki hırsız birden çalışır; geriye **daha az** ışık kalır. Bu yüzden karışım hep koyulaşır.',yeni=1,a=dr(130,130,'#f2cf1a',48),p=Y(210,142,'+',36,'#333'),b=dr(290,130,'#2a4fc0',48),o=ok(345,130,385,130),c=dr(430,130,'#3f7a45',36)),
  T('Sarı maviyi yutar, mavi kırmızıyı yutar. İkisinin de **dokunmadığı** ışık? Yeşil. Karışımdan o çıkar.',c=dict(c='#3f7a45',w=44))),
 eski('karistir1',q='Yeşil yap',b='Kaplardan boya ekle. Her dokunuş bir **ölçü**.'),
 eski('karistir2',q='Turuncu yap',b='Dikkat: bazı boyalar ötekilerden **çok daha güçlü**.'),
 eski('karistir3',q='Mor yap',b='Kırmızı ve mavi. Beklediğin kadar canlı çıkacak mı?'),
 A('Neden bulanık çıktı?',
  T('Kırmızı boya mavi ışığı, mavi boya kırmızı ışığı yutuyor. Geriye mora yetecek kadar ışık **kalmıyor**. Suç sende değil, boyalarda.',a=dr(150,130,'#c4202a',46),b=dr(330,130,'#2340b0',46),c=dr(240,175,'#4a2438',42)),
  T('Matbaacılar daha **az çalan** hırsızlar seçti: her biri ışığın yalnız üçte birini yutan camgöbeği, macenta ve sarı. Yazıcındaki kartuşlar bunlar.',yeni=1,a=dr(130,130,'#1fb0dc',46,'C',tc='#fff',z1=26),b=dr(240,130,'#dc2a90',46,'M',tc='#fff',z1=26),c=dr(350,130,'#f5d416',46,'Y',tc='#333',z1=26))),
 dict(t='mix',q='Canlı mor',rec=dict(C=1,M=3),pal=['Y','M','C','W','K'],b='Aynı renk, bu kez matbaa mürekkebiyle.',ex='Çocuk sulu boyasında mor çıkmıyorsa iki kap eksiktir: camgöbeği ve macenta.'),tag='Yap')

usta=D('ton','Boyacı ustası',9,
 A('Damla damla',
  T('Koyu boyalar ezicidir. Bir kova beyaza **bir damla** kırmızı pembe yapar. Bir kova kırmızıya bir damla beyaz? Hiçbir şey olmaz.',a=dr(130,130,'#f3b8b8',54),b=dr(350,130,'#c4202a',54),t1=Y(130,220,'beyaza 1 kırmızı',17),t2=Y(350,220,'kırmızıya 1 beyaz',17)),
  T('Kural: hep **açığın içine koyuyu**, azar azar. Tersini yaparsan pembeyi tutturana kadar elinde on kova pembe olur.',yeni=1,k=kisi(150,235,s=1.3,c='#e8e0d0'),b=kt(330,130,'açık + damla koyu',200,64,'#d9f0dd')),
  T('Karışımın bir huyu daha var: **ölçüsü** hiçbir zaman tam tutmaz. Aynı kodla hazırlanan iki kova bile birazcık ayrılır; ayrı ayrı görünmez, yan yana gelince göz yakalar.',yeni=1,k1=ob('kutu',130,120,w=205,h=88,t='1. kova',c='#e9b7b2',z1=18),k2=ob('kutu',355,120,w=205,h=88,t='2. kova: aynı kod',c='#e6b0ab',z1=18))),
 eski('ton1',q='Bebek odası pembesi',b='Az önceki kuralı uygula; sırayı ve ölçüyü sen bul.'),
 A('Siyah kirletir',
  T('Bir rengi koyultmak istedin, siyah kattın: renk **öldü**. Sarıya siyah katarsan yeşilimsi bir çamur çıkar.',a=dr(130,130,'#f2cf1a',48),p=Y(200,142,'+',34,'#333'),b=dr(260,130,'#1d1d22',36),o=ok(305,130,345,130),c=dr(405,130,'#6d6a1c',48)),
  T('Ressamlar rengi **karşıtıyla** söndürür: maviyi azıcık turuncuyla, kırmızıyı azıcık yeşille. Koyulaşır ama **yaşar**. Gölgeler böyle boyanır.',yeni=1,k=ob('cark',240,135,n='boya',hl='1 7'))),
 eski('ton3',q='Kahverengi',b='Paletinde kahverengi **yok**; hiçbir çarkta da yok. Nereden çıkar?',ex='Kahverengi diye ayrı bir ışık yoktur: o, **koyu turuncudur**. Turuncuyu azıcık maviyle söndürdün.'),
 eski('sinav0',q='Asker haki’si',b='Doğal yeşiller hiç saf değildir. Yeşilini **kır**.',ex='İçine giren azıcık kırmızı yeşili bastırdı. Doğada tek bir yaprak bile tüpten çıkmış yeşil değildir; acemi manzaraları bundan sahte durur.'),
 eski('ton4',q='Duvar grisi',b='Orta açıklıkta, temiz bir gri.'),
 S('Duvarı boyadın, kova bitti, bir karış kaldı. Yeni kovayı aynı koda göre yaptırdın ama birleşim belli oluyor. Usta bunu nasıl önlerdi?',['Bütün kovaları baştan tek kapta karıştırırdı','Yeni kovaya biraz su katardı','Birleşim yerini iki kat boyardı','Aynı markanın daha pahalı serisini alırdı'],'Aynı kodda bile kovalar arasında küçük farklar olur; duvarda **yan yana** gelince göz yakalar. Ustalar kovaları önce büyük bir kapta birleştirir.'),tag='Yap')

isik=D('isik','Işıkla boyamak',9,
 A('Kural tersine döner',
  T('Boya ışık **çalar**. Lamba ise ışık **ekler**. Karanlık bir duvara kırmızı ışık tut.',k=ob('isik',240,135,n='R')),
  T('Yeşili de aç. Kırmızı artı yeşil… **sarı**. Boyada çamur çıkardı; ışıkta aydınlandı.',k=dict(n='RG')),
  T('Üçü birden: **beyaz**. Telefonun ekranında beyaz boya yok; bu üç küçük lambadan milyonlarcası var.',k=dict(n='RGB')),
  T('Şimdi direğin arkasına bak: gölgeler **renkli**. Direk kırmızı lambayı kestiği yerde yalnız yeşil ve mavi kalır: camgöbeği. Gölge karanlık değil, **eksik ışıktır**.')),
 dict(t='rnspot',h='Işık masası',b='Lambaları açıp kapat, duvarı ve gölgeleri izle.',tur=[
  dict(q='Duvar **sarı** olsun.',on='RG',ex='Ekrandaki her sarı böyle yapılır.'),
  dict(q='Duvar **pembemsi mor** (macenta) olsun.',on='RB',ex='Gökkuşağında bu renk **yoktur**. Kırmızı ile mavi gökkuşağının iki ucudur; beyin aradaki boşluğu kendisi uydurur.'),
  dict(q='Üçü de açık. Üç gölgeden biri **sarı**. Onu hangi lamba yapıyor?',lamba='B',ex='Sarı gölgede kırmızı ve yeşil var, **mavi eksik**. Mavi lambayı kapatınca gölgesi de kayboldu.'),
  dict(q='Peki **macenta** gölge hangi lambanın?',lamba='G',ex='Matbaanın üç mürekkebi tam da bu üç gölgenin rengi: her biri **bir** ışığı eksiltir.')]),
 dict(t='rgb',q='Gün batımı',c=[250,130,70],b='Şimdi ara tonlar. Üç lambayı **kıs ve aç**, hedefi tuttur.',ex='Turuncu: kırmızı tam, yeşil yarım, mavi azıcık.',tol=12),
 dict(t='rgb',q='Zeytin',c=[110,120,45],b='Koyu bir renk: demek ki lambalar **kısık**.',ex='Karanlık renkler az ışıktır. Ekranda siyah, **hiç yanmayan** lambalardır.',tol=12),
 dict(t='rgb',q='Bir ten rengi',c=[225,170,140],b='Üç lamba da yanıyor ama eşit değil. Hangisi önde?',ex='Açık ya da koyu, bütün insan tenlerinde sıralama aynıdır: **kırmızı, yeşil, mavi**. Değişen yalnız ne kadar kısıldıkları.',tol=12),tag='Yap')

cark=D('cark','Karşı kıyıdaki renk',9,
 A('Çarkı kim çevirdi?',
  T('**Newton** prizmadan çıkan ışığı bir şerit olarak gördü, sonra iki ucunu birleştirip **daire** yaptı. Yan yana duranlar akraba, karşı karşıya duranlar **zıt**.',k=ob('cark',240,135,n='boya',w=100)),
  T('Zıtlar yan yana gelince birbirini **parlatır**: mavi denizde turuncu şamandıra. **Karışınca** ise birbirini söndürür. İki ayrı iş, aynı çift.',k=dict(hl='1 7')),
  T('Komşular ise kavga etmez: sarı, turuncu, kiremit. **Sakin** bir oda istiyorsan çarkın bir dilimini seç.',k=dict(hl='0 1 2')),
  T('İki hazır yol daha. **Tek renk**: aynı tonun açığı ve koyusu, en güvenlisi. **Üçlü**: çarkta eşit aralıklı üç renk, en neşelisi; biri baş rolde, ikisi az.',k=dict(hl='0 4 8'))),
 A('İki çark, iki cevap',
  T('Ressama sor: mavinin karşıtı **turuncu**. Ekrancıya sor: mavinin karşıtı **sarı**. İkisi de haklı.',a=ob('cark',130,130,n='boya',w=82,hl='1 7',t='ressamın çarkı'),b=ob('cark',350,130,n='isik',w=82,hl='0 6',t='ışığın çarkı')),
  T('Soldaki **boya geleneğinden**, sağdaki **ışığın ve gözün** ölçüsünden doğdu. Oda ve resim için soldaki yeter; ekran, ışık ve gözde kalan iz için sağdaki doğrudur.',a=dict(hl=''),b=dict(hl=''))),
 karar('Mavi koltuk',
  dict(b='Lacivert bir koltuğun var. Oda **uykulu** duruyor; iki yastıkla uyandıracaksın.',a=dict(k=oda(koltuk='#2b4a80')),o=[
   ['Hardal turuncusu yastık','Karşıt renk **az miktarda**: göz doğrudan oraya gider. Film afişleri de böyle çalışır: mavi gölge, turuncu ten.'],
   ['Koyu yeşil yastık','Hem komşu ton hem **aynı koyuluk**. Yastıklar koltuğun içinde kayboldu. Sakin ama uyandırmıyor.'],
   ['Bir ton açık mavi yastık','Aynı aile, farklı **değer**. Uyum var, enerji yok. Yatak odası için iyi seçim.']]),
  dict(b='Turuncuyu sevdin. Arkadaşın “duvarı da turuncu yap” diyor.',a=dict(k=dict(yastik='#dd8a26')),o=[
   ['Duvarı bej bırakırım, turuncu yalnız yastıkta kalır','Karşıt renkler **eşit** olunca bağrışır. Biri ev sahibi, öteki **misafir** olmalı. Yaygın ölçü: 60 zemin, 30 ikinci renk, 10 vurgu.'],
   ['Duvarı da turuncu yaparım','İki güçlü renk yarı yarıya: göz nereye bakacağını bilemez, bir süre sonra **yorulur**.']]),
  dict(b='Son hâli.',a=dict(k=dict(yastik='#dd8a26',tablo='#dd8a26',hal='#e8dcc8')),o=[['Turuncuyu bir kez de tabloda tekrarladım','Vurgu rengi **iki üç yerde** tekrar edince rastgele değil, bilinçli görünür.'],['Turuncuyu yalnız yastıkta bırakırım','O da olur. Tek vurgu daha cesurdur; tekrar daha **toparlayıcı**.']]),ex='Yastık, tablo, çiçek: vurgu rengini hep **kolay değişen** eşyaya ver.'),
 S('Düğün sabahı burnunun yanı kıpkırmızı. Ten rengi kapatıcı sürdün, kızarıklık hâlâ belli. Makyözün çantasından hangisi çıkar?',['Azıcık yeşil kapatıcı, sonra ten rengi','Bir ton daha açık ten rengi','Azıcık pembe kapatıcı, sonra ten rengi','Azıcık mor kapatıcı, sonra ten rengi'],'Karışınca **söndürme** işi: yeşil, kırmızının karşıtı. Aynı yöntemle sararan beyaz saçı **mor** şampuan nötrler.'),tag='Yap')

okunur=D('okunur','Okunan yazı',8,
 A('Güneşte menü',
  T('Açık gri zemin, biraz daha açık yazı. Tasarımcının ekranında **şıktı**. Güneş altındaki masada kimse okuyamıyor.',k=kt(240,130,'Günün çorbası   85',330,90,'#dcdcdc',tc='#b9b9b9',z1=26)),
  T('Okunurluğu renk farkı değil **değer farkı** belirler. Kırmızı yazı, yeşil zemin: ton olarak zıt ama koyulukları aynı. Göz titrer, harf kaybolur.',k=dict(c='#3f8a3a',tc='#d23a2e',t='Günün çorbası   85')),
  T('Bunun ölçüsü var: **kontrast oranı**. Beyaz üstüne beyaz 1’e 1, beyaz üstüne siyah **21’e 1**. Düz yazı için en az **4,5’e 1** gerekir; büyük başlıklara 3 yeter.',k=dict(c='#ffffff',tc='#111111',t='21 : 1'))),
 eski('okunur1',q='Toplantı salonu',b='Zemini değiştiremezsin. Yazının **koyuluğunu** ayarla; oran altta.'),
 eski('okunur2',q='İndirim afişi',b='Turuncuya beyaz yazı her vitrinde var. **Ölç** bakalım yetiyor mu.',ex='Turuncu sandığımızdan **açık** bir renktir. Beyaz 3’ü bile zor bulur, siyah 7’yi geçer.'),
 A('Herkes aynı grafiği görmez',
  T('Satış toplantısı. Bir çizgi **yükseliyor**, öteki **düşüyor**. Kırmızı ile yeşil: net, değil mi?',k=ob('grafik',240,140,n='kg')),
  T('Yaklaşık her **12 erkekten biri** kırmızı ile yeşili karıştırır. O, aynı grafiği **böyle** görüyor. Hangi çizgi gelir, hangisi gider?',k=dict(kor=1)),
  T('Dört kişilik bir masada fark etmezsin; yüz kişilik salonda **dört beş kişi** ne konuştuğunuzu anlamıyordur ve çoğu bunu söylemez.')),
 karar('Grafiği kurtar',
  dict(b='Aynı grafiği herkesin okuyacağı hâle getireceksin. **Tek** değişiklik hakkın var.',a=dict(k=ob('grafik',240,140,n='kg',kor=1)),o=[
   ['Çizgilerin ucuna adlarını yazar, birini kesikli yaparım','En sağlamı: bilgi artık **yalnız renkte** değil. Siyah beyaz çıktıda bile okunur.'],
   ['Kırmızıyı ve yeşili daha canlı yaparım','İkisi de aynı yöne kayar; karıştıran göz için hâlâ **aynı renk**.'],
   ['Kırmızı-yeşil yerine mavi-turuncu kullanırım','İyi bir düzeltme: bu çift neredeyse **herkeste** ayrışır. Ama siyah beyaz yazıcıda yine karışabilir.']]),
  dict(b='İki çözüm **birlikte**, üstelik karıştıran gözle bakıyorsun.',a=dict(k=dict(n='mt',etiket=1)),o=[['Bunu gönderirim','Trafik ışıkları da bunu yapar: kırmızı hep **üstte**dir. Renk görmeyen yeri okur.'],['Açıklama kutusunu da geri koyarım','Gerek yok: ad çizginin **ucunda** olunca göz kutuyla çizgi arasında gidip gelmez.']]),ex='Kural: renk bir bilgiyi **güçlendirir**, tek başına **taşımaz**.'),tag='Yap')

ampul=D('ampul','Ampul reyonu',9,
 A('Kutudaki üç sayı',
  T('Lambayı “kaç watt” diye alırdık. Watt yalnız **faturayı** söyler. Kutudaki asıl üç sayı başka.',k=ob('paket',240,130,lm='806',kel='2700',ra='80',s=1.15)),
  T('**lm (lümen)**: ne kadar ışık. Eski 60 watt’lık ampul yaklaşık **800 lümendi**. Oturma odası için metrekareye kabaca 150, mutfak tezgâhına 300 hesapla.'),
  T('**K (Kelvin)**: ışığın rengi. **2700** eski ampulün sıcak sarısı, **4000** nötr beyaz, **6500** kapalı günün mavimsi ışığı. Sayı büyüdükçe ışık **soğur**.',yeni=1,a=dr(110,130,'#ffc06a',46,'2700',tc='#333',z1=20),b=dr(240,130,'#fff1dc',46,'4000',tc='#333',z1=20),c=dr(370,130,'#dfe9ff',46,'6500',tc='#333',z1=20)),
  T('**Ra**: renkleri ne kadar **doğru** gösterdiği. Güneş 100. Ra 80 altında domates kiremit, yüzün yorgun görünür. Ayna ve mutfak için **90 üstü** ara.',yeni=1,a=dr(150,125,'#d3301f',54),b=dr(330,125,'#b4553c',54),t1=Y(150,215,'Ra 95',20,YS),t2=Y(330,215,'Ra 70',20,GR))),
 eski('ampul1',q='Yatak odası',b='Akşam kitap okuyup uyuyacağın oda. Odanın **rengini** izleyerek ayarla.'),
 eski('ampul2',q='Çalışma masası',b='Gündüz çalışacağın, kâğıt okuyacağın masa.'),
 karar('Reyonun önündesin',
  dict(z='1. raf',b='**Banyo aynası** için bir ampul. Sabah tıraş ve makyaj burada.',a=dict(p1=dict(k='paket',x=110,y=120,lm='806',kel='4000',ra='80',r='#fff4e0'),p2=dict(k='paket',x=240,y=120,lm='810',kel='4000',ra='95',r='#fff4e0'),p3=dict(k='paket',x=370,y=120,lm='1500',kel='6500',ra='80',r='#dfe9ff')),o=[
   ['Ortadaki: 810 lümen, Ra 95','Aynada önemli olan **rengin doğruluğu**. Evden çıkınca yüzünün rengi değişmez.'],
   ['Sağdaki: 1500 lümen, Ra 80','Çok ışık, **yanlış** renk. Aynada kusursuz görünen fondöten dışarıda maske gibi durur.'],
   ['Soldaki: 806 lümen, Ra 80, en ucuzu','Koridorda işini görür. Aynada ise tenin olduğundan **solgun** çıkar, fazladan makyaj yaparsın.']]),
  dict(z='2. raf',b='Salonda **dört spot** var, biri patladı. Ötekiler sıcak sarı ışık veriyor ama kutusunu atmışsın.',a=dict(p1=None,p2=None,p3=None,a=dr(90,120,'#ffc06a',34),b=dr(190,120,'#ffc06a',34),c=dr(290,120,'#4a4640',34),d=dr(390,120,'#ffc06a',34)),o=[
   ['2700 K alırım, en iyisi patlamayanlardan birinin üstünü okurum','Kelvin ampulün **üstünde** de yazar. Yan yana spotlarda 300 K fark bile tavanda **leke** gibi görünür.'],
   ['4000 K alırım, ikisinin ortası olsun','Tek beyaz spot, üç sarının arasında **morumsu** parlar. Göz karşılaştırdığı için fark büyür.']]),ex='Işık, odanın **bütün renklerinin** üstüne sürülen son kattır. Boyayı seçmeden önce ampulü seç.'),tag='Yap')

tarih=D('pigment','Uğruna ölünen renkler',8,
 A('Salyangozun moru',
  G('Ravenna, 6. yüzyıl. İmparator **Iustinianus**. Pelerinindeki mor bir süs değil, bir **yasadır**: halktan birinin o rengi giymesi yasaktı.','justinianus',None,[0.3,0.9,'mor pelerin']),
  T('Boya, Lübnan kıyısındaki bir **deniz salyangozunun** bezinden çıkardı. Bir gram boya için yaklaşık **on bin** salyangoz. Atölyeler şehrin dışındaydı; koku dayanılmazdı.',k=Y(240,120,'10.000 → 1 gram',40),y=Y(240,190,'Tyros moru',24,'#6a2a5a')),
  T('1856’da 18 yaşındaki **William Perkin** evde sıtma ilacı yapmaya çalışırken kabın dibinde mor bir leke buldu. Krallara ait renk birkaç yılda **sokağa** indi.',yeni=1,k=kisi(150,235,s=1.3,c='#4a4a5a'),b=dr(330,140,'#8a4a9a',52))),
 A('Altından pahalı mavi',
  G('**Vermeer**’in “İnci Küpeli Kız”ı, 1665 dolayları. Başörtüsünün mavisi Afganistan’da tek bir dağdan çıkan **lacivert taşından** dövüldü. Zaman zaman altından pahalıydı; ressam borçla öldü.','inci-kupe',[0.42,0.2,1.8]),
  G('1706, Berlin. Bir boyacı **kırmızı** yapmaya çalışır, malzemesi kirlidir, kaptan koyu bir **mavi** çıkar: **Prusya mavisi**. Ucuz, sağlam ve kazara.','buyuk-dalga'),
  G('Gemiyle Japonya’ya vardı. **Hokusai**’nin dalgasını dalga yapan, Avrupa’dan gelen o yeni boyadır. En “Japon” resmin mavisi **Alman**.','buyuk-dalga',[0.3,0.45,1.9])),
 A('Öldüren yeşil, saklanan kırmızı',
  T('1800’lerde evler parlak bir **yeşille** kaplandı: duvar kâğıdı, elbise, oyuncak. Rengin sırrı **arsenikti**. Nemli odalarda zehir havaya karışıyordu.',a=ob('oda',240,140,duvar='#3fa66a',koltuk='#7a4a3a')),
  T('**Edirne kırmızısı** ise Osmanlı’nın sırrıydı: kökboya, yağ, haftalar süren onlarca adım. Yıkandıkça solmazdı. Avrupa formülü öğrenmek için ustaları **kaçırdı**.',yeni=1,k=kt(240,125,'',260,130,'#b01e28'),y=Y(240,220,'Avrupa’daki adı: Türk kırmızısı',19))),
 S('Bir müzede 1650’den kalma bir tablo satışa çıkıyor. Laboratuvar, gökyüzünde Prusya mavisi buluyor. Uzman ne der?',['Ya sahte ya da sonradan boyanmış','Ressam çok zengin biriymiş','Tablo Berlin’de yapılmış olmalı','Mavi zamanla bu boyaya dönüşmüş'],'Prusya mavisi **1706’da** bulundu; 1650’de hiçbir palette yoktu. Pigmentlerin doğum tarihi sahteciliği ele veren en sessiz tanıktır.'),tag='Yap')

yaz(ID,[('Göz','Değer ve yanılsama',[deger,goz]),('Boya','Karıştırmak ve söndürmek',[boya,usta]),('Işık','Üç lamba, renkli gölgeler, çark',[isik,cark]),('Evde ve işte','Okunur yazı, doğru ampul',[okunur,ampul]),('Hikâye','Pigmentlerin tarihi',[tarih])],
 sub='Gözünü kısıp değeri gör, gözünün seni nasıl kandırdığını dene, boyayı karıştır, ışıkla renkli gölgeler yap. Sonra odana, yazına ve ampulüne uygula.',
 review=[dict(k='Değer',v='Rengin koyuluğu ya da açıklığı. Gözünü kısınca ya da siyah beyaz fotoğrafta görünür.'),dict(k='Boya ve ışık',v='Boya ışık çalar, karıştıkça kararır. Işık eklenir, karıştıkça beyaza gider.'),dict(k='Karşıt renk',v='Yan yana parlatır, karışınca söndürür. Vurgu olarak azı yeter.'),dict(k='Kahverengi',v='Koyu turuncu. Turuncuyu azıcık maviyle söndür.'),dict(k='Kontrast',v='Okunurluk değer farkıdır: düz yazıda en az 4,5’e 1.'),dict(k='Ampul',v='Lümen miktar, Kelvin renk, Ra doğruluk. Ayna ve mutfakta Ra 90 üstü.')])
