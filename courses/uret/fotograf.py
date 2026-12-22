import json
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fotograf.json')
old=json.load(open(P,encoding='utf-8'))

def info(h,b,**k): return dict(t='info',h=h,b=b,**k)
def vis(h,b,v): return info(h,b,w='vis',v=v)
def shot(h,b,shots,**k): return info(h,b,w='shot',shots=shots,**k)
def fosh(h,b,scene,goal,sol,**k): return dict(t='fosh',h=h,b=b,scene=scene,goal=goal,sol=sol,**k)
def pick(q,scene,shots,a,ex,**k): return dict(t='fopick',q=q,scene=scene,shots=shots,a=a,ex=ex,**k)
def dx(q,scene,o,ex,**k): return dict(t='fodx',q=q,scene=scene,o=o,a=0,sh=1,ex=ex,**k)
def est(q,mn,mx,st,ans,tol,unit,ex): return dict(t='estimate',q=q,min=mn,max=mx,step=st,answer=ans,tol=tol,unit=unit,ex=ex)
def mission(h,b,lst,tip=None):
  d=dict(t='mission',h=h,b=b,list=lst)
  if tip:d['tip']=tip
  return d
K=lambda **k:k
GV=[0.5,1,2,4,8,16]; PV=[1,1.5,2,3,5]

L=[]
# ───────────── Bölüm 1: Netlik ─────────────
def anlat(h,story,*beats):
  d=dict(t='anlat',h=h,beats=[dict(b=x) if isinstance(x,str) else x if isinstance(x,dict) else dict(b=x[0],p=x[1]) for x in beats])
  if story:d['story']=story
  return d
def cift(q,a,ex,p,o=('Lens (netlik)','Diyafram','Perde')): return dict(t='cift',q=q,o=list(o),a=a,ex=ex,p=p)
def Q(scene,cap,mode='A',**k): return K(scene=scene,body='ff',mode=mode,set=k,cap=cap)
def PG(cap,**k): return K(scene='portre',body='ff',mode='A',frame=False,set=dict(dict(iso=100,tri=True,f=1.8,fl=85,p=2.2),**k),cap=cap)
L.append(dict(id='makine',title='Makinenin içinde ne var?',tag='Öğren',mins=8,steps=[
 shot('Aynı yer, aynı kişi, aynı makine','İlk karede yapraklar yüzle yarışıyor. İkincide göz doğrudan yüze gidiyor. Farkı pahalı bir makine değil, içindeki **tek bir parça** yaratıyor. Bu kursta o parçaları tanıyıp istediğin sonucu bilerek seçeceksin. Önce kapağı açalım.',
   [Q('portre','Birinci kare',f=16,iso=100,fl=85,tri=True),Q('portre','İkinci kare',f=1.8,iso=100,fl=85,tri=True)],big=True),
 anlat('Kapağı açalım','makine',
  'Bu, yandan gördüğün bir fotoğraf makinesi. Solda, önünde arkadaşın duruyor. İçinde dört önemli parça var. Sırayla bakalım.',
  '**Lens:** makinenin önündeki kavisli cam. Arkadaşından gelen ışığı toplar ve içeri yollar.',
  '**Diyafram:** lensin içindeki delik. Göz bebeğin gibi büyüyüp küçülür. Büyükse içeri çok ışık girer, küçükse az.',
  '**Perde:** kapalı duran bir kapı. Fotoğraf çekme düğmesine, yani **deklanşöre** basınca açılır ve hemen kapanır.',
  '**Sensör:** en arkadaki yüzey. Üstüne düşen ışığı kaydeder; fotoğraf burada oluşur. Eskiden burada film vardı.',
  'Şimdi hepsi birlikte: düğmeye basılıyor, perde açılıyor, ışık lensten ve delikten geçip sensöre düşüyor, perde kapanıyor. Sonuç: önünde duran arkadaşının fotoğrafı.'),
 dict(t='parca',h='Hangi parça nerede?'),
 anlat('Hangi parça neyi değiştirir?','ayar',
  ('**Lens** ileri geri kayar. Bu, fotoğrafta **neyin keskin** olacağını seçer: fincan mı, arkadaşın mı?',[Q('kafe','Fincan keskin',f=1.8,iso=800,fo='bardak'),Q('kafe','Arkadaşın keskin',f=1.8,iso=800,fo='kisi')]),
  ('**Diyafram** büyüyüp küçülür. Bu, **arkanın ne kadar bulanık** olacağını belirler.',[Q('kule','Delik büyük',f=1.8,iso=100,tri=True),Q('kule','Delik küçük',f=22,iso=100,tri=True)]),
  ('**Perde** kısa ya da uzun açık kalır. Bu, **hareketin** donmasını ya da iz bırakmasını belirler.',[dict(Q('kosu','Kısa açıldı','S',s='1/1000',iso=100),ev=13),dict(Q('kosu','Uzun açıldı','S',s='1/30',iso=100),ev=13)])),
 cift('İki kare arasında hangi parçanın ayarı değişti?',2,'Kayalar iki karede de aynı; değişen yalnızca akan su. Hareketi perdenin açık kalma süresi belirler.',[K(scene='selale',body='ff',mode='S',set=K(s='1/500',iso=100,tri=True)),K(scene='selale',body='ff',mode='S',set=K(s='1/2',iso=100,tri=True))]),
 cift('Peki burada?',0,'Birinde tel, ötekinde papağan keskin. Keskinlik bir uzaklıktan ötekine taşındı: lens kaydı.',[K(scene='kafes',body='ff',mode='A',set=K(f=11,iso=400,fo='tel',tri=True,fl=135)),K(scene='kafes',body='ff',mode='A',set=K(f=11,iso=400,fo='papagan',tri=True,fl=135))]),
 cift('Son çift: ne değişti?',1,'Yüz iki karede de keskin, yani lens yerinde. Hareket eden bir şey de yok. Yalnızca öndeki fincanla arkadaki rafların bulanıklığı değişti: diyafram.',[K(scene='kafe',body='ff',mode='A',set=K(f=22,iso=400,tri=True,fo='kisi')),K(scene='kafe',body='ff',mode='A',set=K(f=1.4,iso=400,tri=True,fo='kisi'))])]))

L.append(dict(id='odak',title='Lens: neresi keskin?',tag='Yap',mins=7,steps=[
 anlat('Bir şey neden bulanık çıkar?','net',
  'Arkadaşın yakında, çalı uzakta. İkisinden de makineye ışık geliyor. Önce arkadaşının yalnızca gözünü izleyelim.',
  'Gözünden çıkan ışık lensin her yerine çarpar. Lens bu ışığı büker ve arkada yeniden bir araya getirir.',
  'Buluşma yeri tam sensörün üstü. Göz, fotoğrafta da küçücük bir **nokta** oldu. Her nokta böyle düşerse yüz **keskin** çıkar.',
  'Şimdi çalının bir yaprağı. O daha uzakta, bu yüzden ışığı daha **erken** buluşuyor ve sensöre varana kadar yeniden dağılıyor.',
  ('Yaprağın bir noktası sensörde bir **lekeye** yayıldı. Binlerce leke üst üste binince çalı **bulanık** çıkar.',[Q('portre','Yüz keskin, çalı bulanık',f=1.8,iso=100,fl=85,fo='kisi',tri=True)]),
  ('Lens biraz geri kayınca bu kez yaprak nokta oldu, göz leke. Buna **netlemek** denir: hangi uzaklığın keskin olacağını seçersin.',[Q('portre','Çalı keskin, yüz bulanık',f=1.8,iso=100,fl=85,fo='cali',tri=True)])),
 info('Netleme emrini nasıl verirsin?','Lensi elinle kaydırmazsın, makineye yerini söylersin. Telefonda konuya dokunursun. Fotoğraf makinesinde deklanşör iki kademelidir; üç konumu dene.',w='half'),
 anlat('Neden bazen hiç netleyemez?','yakin',
  'Telefonun içi de aynı düzende, yalnızca küçücük. Fincan yarım metre ötede; telefon lensi kaydırıp ışığı sensörde buluşturuyor: fincan keskin.',
  'Şimdi iyice yaklaştın. Işık daha geride buluşmak istiyor, lens de öne kayıyor. Ama kayabileceği yolun **sonuna geldi**: fincan bulanık kaldı.',
  'Çözüm yaklaşmak değil, **biraz geri çekilip 2× ile büyütmek**. Çoğu telefonun ana kamerası 10–20 cm’den yakına netleyemez.'),
 dict(t='mcq',q='Kutunun üstündeki küçücük yazıyı çekiyorsun. Telefon netleyip netleyip bırakıyor, yazı hep bulanık. Ne yaparsın?',o=['Bir karış geri çekilip 2× yaparım','Yazı büyüsün diye daha da yaklaşırım','Flaşı açıp aynı yerden çekerim'],a=0,sh=1,ex='Lens yolun sonunda; yaklaştıkça durum kötüleşir. Geri çekilince lens yeniden netleyebilir, yazıyı 2× büyütür. Flaş ışık verir ama netliği değiştirmez.')]))

L.append(dict(id='zoom',title='Zoom: lensteki mm',tag='Öğren',mins=7,steps=[
 anlat('Zoom yapınca ne oluyor?','mm',
  ('Telefonda 1×’ten 3×’e bastın. Kule büyüdü ama kenarlardaki şehir kadrajdan çıktı. Neden ikisi birden oluyor? Kapağı yine açalım.',[Q('kule','1×',f=22,iso=100,fl=24,p=1.3,tri=True),Q('kule','3×',f=22,iso=100,fl=85,p=1.3,tri=True)]),
  'Fotoğrafın kenarlarını sensörün kenarları belirler. Oradan lensin ortasına bir çizgi çek ve uzat. Lens sensöre **yakınsa** çizgiler çok açılır: geniş bir alan sığar.',
  'Lens **uzaklaştı**, sensör aynı boyda kaldı. Çizgiler daraldı: daha az şey sığıyor, sığanlar da fotoğrafı doldurduğu için **büyük** görünüyor.',
  '**mm** işte bu uzaklık: lens ile sensör arası. Lensin önünde yazar. 24–70 gibi iki sayı yazıyorsa lens **zoomludur**: halkasını çevirince mm 24 ile 70 arasında değişir.',
  'Telefonda mm yazmaz, × yazar. Arkadaki her kamera ayrı bir lenstir. 1× büyük bir makinede 26 mm’lik, 3× ise 77 mm’lik lens kadar görür. Modele göre biraz değişir.'),
 dict(t='mcq',q='Küçük bir oda, masada sekiz kişi. Sırtın duvarda, geri gidemiyorsun; herkes sığmıyor. Hangisi?',o=['Daha küçük mm (0,5× ya da 1×)','Daha büyük mm (3×)','mm fark etmez, ışığı artırırım'],a=0,sh=1,ex='Küçük mm’de lens sensöre yakındır, çizgiler açılır, daha geniş alan sığar. Kenardakiler biraz gerilmiş görünür; önemli kişileri ortaya al.'),
 dict(t='mcq',q='Konserdesin, sahne uzakta. Telefonunda 1× ve 3× kamera var. Şarkıcının yüzü seçilsin istiyorsun. Neden 3×?',o=['Dar bir alanı görür, o alan kadrajı doldurur','Daha çok ışık toplar','Daha hızlı netler'],a=0,sh=1,ex='Dar alan, büyük görüntü. Işıkta ise tersine: 3× kameranın sensörü ve deliği genelde daha küçüktür, karanlıkta 1× daha temiz çeker.')]))

L.append(dict(id='diyafram',title='Diyafram: arkası ne kadar bulanık?',tag='Yap',mins=9,steps=[
 anlat('Delik küçülünce ne olur?','delik',
  ('Lens yerinde duruyor, yüz keskin. Bu derste ona dokunmuyoruz; yalnızca turuncu parçayı, **diyaframı** oynatacağız.',[Q('portre','Delik büyük',f=1.8,iso=100,fl=85,tri=True)]),
  'Delik büyükken yapraktan geniş bir ışık demeti giriyor. Demet geniş olduğu için sensöre düşen leke de geniş.',
  'Delik küçülüyor. Kenardan gelen ışık (kesik çizgiler) artık diyaframa çarpıp kalıyor; içeri yalnızca ince bir demet giriyor.',
  ('İnce demet, küçük leke. Leke nokta kadar küçülünce çalı da keskin görünür.',[Q('portre','Delik küçük',f=22,iso=100,fl=85,tri=True)]),
  'Yüz neden değişmedi? Onun ışığı zaten sensörde buluşuyordu. Demet geniş de olsa ince de olsa aynı noktaya varıyor.',
  ('Bir bedeli var: delikten az ışık girdi. Perde aynı süre açık kalırsa fotoğraf **karanlık** çıkar.',[K(scene='portre',body='ff',ev=12,set=K(f=2.8,s='1/500',iso=100,fl=85,tri=True),cap='Büyük delik'),K(scene='portre',body='ff',ev=12,set=K(f=8,s='1/500',iso=100,fl=85,tri=True),cap='Küçük delik, aynı süre')])),
 anlat('Deliğin boyu nasıl yazılır?','fsayi',
  'Makine deliğin boyunu f/2, f/4, f/16 gibi yazar. Bu bir bölme işlemi: lensteki mm ÷ sayı. Geçen dersten **50 mm** bir lens alalım.',
  '**f/2:** 50’yi 2’ye böl. Delik 25 mm genişliğinde, kocaman.',
  '**f/4:** 50’yi 4’e böl. Delik 12,5 mm’ye indi.',
  '**f/16:** 50’yi 16’ya böl. Delik yaklaşık 3 mm. Sayı bu yüzden ters işler: **küçük sayı, büyük delik.**'),
 anlat('Diyafram makinede nereden ayarlanır?','kadran',
  'Makineye yukarıdan bakıyorsun. Üstteki harfli yuvarlak **mod kadranı**: hangi ayarı senin, hangisini makinenin yapacağını seçer. AUTO’da hepsini makine yapar.',
  'Kadranı **A** harfine çevir. A, İngilizce “aperture”, yani diyafram demek. Bazı makinelerde **Av** yazar, aynı şeydir.',
  'Artık parmağının altındaki tekerlek diyaframı yönetiyor. Çevirdikçe ekranda f sayısı değişir, lensin içindeki delik büyür ya da küçülür.',
  'Fotoğraf neden kararmıyor? Çünkü makine perdeyi kendiliğinden daha uzun açık tutuyor. Alttaki sayı bu süre: **1/500, saniyenin 500’de biri** demek. 1/30 daha uzun. Perde dersinde buna döneceğiz.',
  'Telefonların çoğunda delik sabittir, bu düğme yoktur. Portre modundaki f kaydırıcısı arka planı **yazılımla** bulanıklaştırır; gerçek yolları sonraki derste.'),
 fosh('“Buradaydık” fotoğrafı','Tepede arkadaşın, arkada şehrin kulesi. İkisi de keskin çıksın. Kadran A’da: sen f sayısını seç, ışığı makine halleder.','kule',['deep'],K(f=16),
   body='ff',mode='A',ro=['f'],set=K(f=2.8,iso=200,fo='kisi'),ctl=['focus','f'],gl=K(deep='Arkadaşın da kule de keskin'),hint='Netliği kuleye taşırsan yüz bulanır. Kulenin lekelerini küçültmen gerek: deliği küçült.',
   ex='Küçük delik, kulenin lekelerini nokta kadar küçülttü. Manzara ve kalabalık grup fotoğraflarında f/8–f/16 bu yüzden seçilir.'),
 fosh('Yapraklar yüzle yarışıyor','Parkta bir portre. Arkadaki her yaprak tek tek seçiliyor. Yalnızca yüz öne çıksın.','portre',['bokeh'],K(f=1.8),
   body='ff',mode='A',ro=['f'],set=K(f=11,iso=100,fl=85,fo='kisi',tri=True),ctl=['focus','f'],target='kisi',minBl=10,gl=K(bokeh='Yapraklar bulanık'),why='Yaprakların lekesini büyüt.',hint='Büyük leke için büyük delik gerekir: küçük f sayısı.',
   ex='Kursun ilk sayfasındaki ikinci kareyi az önce kendin çektin. Portrelerde f/1,8–f/2,8 bu yüzden sevilir.')]))

L.append(dict(id='bokeh',title='Arka planı erit: üç yol daha',tag='Yap',mins=10,steps=[
 anlat('Deliğe dokunmadan arkayı bulanıklaştır','arka',
  ('Arkadaşın çalının dibinde, yapraklar tek tek seçiliyor. Delik değişmeyecek. Üç ayrı yol var; **her biri bu kareden başlıyor**.',[PG('Başlangıç',gap=0.5)]),
  ('**1. yol: onu öne al.** Çalıdan birkaç metre uzaklaşsın, sen de o kadar geri git. Çalı netlenen yerden uzaklaştı, lekeleri büyüdü.',[PG('Başlangıç',gap=0.5),PG('Çalıdan uzakta',gap=8)]),
  ('**2. yol: sen yaklaş.** Arkadaşın yerinden kıpırdamadı. Sen ona sokulunca çalı, yüze göre çok daha uzakta kaldı.',[PG('Başlangıç',gap=0.5),PG('Yaklaşınca',gap=0.5,p=1.1)]),
  ('**3. yol: büyük mm.** İkiniz de yerinizdesiniz, yalnızca lens değişti. Görüntü büyüdü, lekeler de onunla büyüdü.',[PG('85 mm',gap=0.5),PG('135 mm',gap=0.5,fl=135)]),
  ('Üçü bir arada: yapraklar tamamen eridi. Tek bir yol yetmezse bir başkasını ekle.',[PG('Başlangıç',gap=0.5),PG('Üçü birden',gap=8,p=1.9,fl=135)])),
 cift('İki kare arasında ne değişti?',0,'Yüz iki karede de aynı boyda; demek ki ne sen yaklaştın ne lens değişti. Yalnızca arkası bulanıklaştı.',[PG('',gap=0.5),PG('',gap=16)],('Arkadaşın çalıdan uzaklaştı','Sen arkadaşına yaklaştın','Uzun lens takıldı')),
 fosh('Duvar dibinde portre','85 mm lens. Lensin deliği en fazla f/2,8 açılıyor ve şu an orada. Arkadaşın çalılara yaslanmış, yapraklar yüzle yarışıyor. Arkayı bulanıklaştır.','portre',['bokeh'],K(gap=8),
   body='ff',mode='A',ro=['f','fl'],set=K(f=2.8,iso=100,fl=85,gap=0.5,tri=True),ctl=['gap','fl'],gv=GV,minBl=10,gl=K(bokeh='Yapraklar bulanık'),why='Lekeler hâlâ küçük.',hint='“Arka plan”, arkadaşınla çalı arasındaki uzaklık. Onu artır.',
   ex='Birkaç metre yetti. Portre çekerken kimseyi duvara yaslamamanın sebebi bu.'),
 fosh('Dergi kapağı','Arkada tek bir yaprak bile seçilmesin. 50 mm lens takılı; gerisi sana kalmış.','portre',['bokeh'],K(f=1.8,p=1,gap=8),
   body='ff',mode='A',ro=['f','fl'],frame=False,set=K(f=8,iso=100,fl=50,gap=0.5,p=3),ctl=['f','p','gap'],pv=PV,gv=GV,minBl=14,gl=K(bokeh='Arka plan tamamen erisin'),why='Tek ayar yetmiyor; bir başkasını da kullan.',hint='Deliği büyüt, yaklaş ve arkadaşını çalılardan uzaklaştır: üçü birden gerekiyor.',
   ex='Tek ayar yetmedi, üçü birlikte yetti. Dergi portrelerindeki pürüzsüz arka plan böyle kurulur.'),
 shot('Telefon neden bu kadar eritemiyor?','Telefonun sensörü küçük, lensi birkaç milimetre. Lens küçük olunca deliği de küçük: f/1,8 yazsa bile delik 3–4 mm. Demet ince, lekeler küçük. Bu yüzden telefonda en çok işe yarayan yol **yaklaşmak**.',
   [K(scene='portre',body='ff',set=K(f=1.8,s='1/1000',iso=100,fl=85),cap='Büyük makine, f/1,8'),K(scene='portre',body='phone',mode='P',cap='Telefon, f/1,8')])]))

def KS(cap,s): return dict(Q('kosu',cap,'S',s=s,iso=100),ev=13)
def KM(cap,ev,**k): return dict(Q('kosu',cap,'M',**k),ev=ev)
L.append(dict(id='enstantane',title='Perde: anı dondur ya da akıt',tag='Yap',mins=11,steps=[
 anlat('Perde açıkken ne olur?','perde',
  'Solda dışarısı: parkta bir koşucu geçiyor. Sağda sensör. Önünde perde kapalı, sensör hiçbir şey görmüyor.',
  ('Perde açılıp hemen kapandı. Koşucu bu kadar kısa sürede yarım santim ilerledi. Işığı tek yere düştü: **donmuş**.',[KS('Perde 1/1000 sn açık','1/1000')]),
  ('Bu kez perde uzun süre açık. Koşucu ilerledikçe ışığı sensörde geçtiği her yere düşüyor. Fotoğrafta **iz** oluyor.',[KS('Perde 1/30 sn açık','1/30')]),
  'Ağaçlara bak. Perde onlar için de uzun açıktı ama kıpırdamadılar; ışıkları hep aynı yere düştü. Bu yüzden **yalnızca hareket eden** bulanıklaşır.',
  'Perdenin açık kaldığı süreye **enstantane** denir ve 1/30, 1/1000 gibi yazılır. Alttaki sayı büyüdükçe süre kısalır.'),
 anlat('Perde süresi nereden ayarlanır?','kadranS',
  'Mod kadranını bu kez **S** harfine çevir. S, “shutter”, yani perde demek. Bazı makinelerde **Tv** yazar, aynı şeydir.',
  'Aynı tekerlek artık perde süresini değiştiriyor. Diyaframı da makine ışığa göre kendisi ayarlıyor.',
  'Telefonda kamera uygulamasının **Pro** (Profesyonel) modunda S satırı aynı işi yapar. Yanındaki ISO’yu sonraki derste göreceksin. Pro modu yoksa ücretsiz kamera uygulamaları bu ayarı açar.'),
 fosh('Koşucuyu dondur','Kadran S’de. Koşucunun göğüs numarası okunsun.','kosu',['freeze'],K(s='1/500'),
   body='ff',mode='S',ro=['s'],ev=13,set=K(s='1/30',iso=200),ctl=['s','tri'],hint='Sehpa makineyi sabitler, koşucuyu değil. Perde daha kısa açık kalmalı.',
   ex='Kısa sürede koşucu ancak bir santim ilerledi; göz bunu fark etmez. Sehpa işe yaramadı, çünkü kıpırdayan makine değildi.'),
 anlat('Ne kadar kısa yeter?','hiz',
  '**1/125:** yürüyen bir insan donar. Ondan hızlı olan herkes bu sürede fazla yol alır ve iz bırakır.',
  '**1/500:** koşucu da dondu. Koşan çocuk ve köpek için de iyi bir başlangıç.',
  '**1/1000:** bisikletli de dondu. Top oyunları da bu civarda.',
  '**1/2000:** kuşun çırpan kanadı bile dondu. Kural basit: konu ne kadar hızlıysa perde o kadar kısa.'),
 anlat('Perdenin çözdüğü tartışma',None,
  dict(b='Dörtnala koşan atın dört ayağı aynı anda yerden kesilir mi? 1870’lerde kimse emin değildi. Ressamlar atı böyle çizerdi: bacaklar öne ve arkaya uzanmış (Théodore Géricault, 1821).',g='gericault-derby'),
  dict(b='Göz bu anı yakalayamaz, çünkü çok kısa sürer. 1878’de fotoğrafçı Eadweard Muybridge pistin kenarına 12 makine dizdi. At geçerken iplere takıldı, her ip bir perdeyi açtı.',g='muybridge-at'),
  dict(b='2. ve 3. karede yanıt var: dört ayak da havada. Ama ressamın çizdiği gibi açık değil, **karnın altında toplanmış**.',g='muybridge-at',z=[0.5,0.17,1.9],m=[[0.4,0.27,'2: havada'],[0.65,0.27,'3: havada']])),
 info('Atı kendin izle','Bunlar 1878’deki gerçek kareler. Her birinde perde saniyenin iki binde birinden kısa açık kaldı. Bir kareye dokun ya da oynat; yerdeki çizgiye bak.',w='kareler',g='muybridge-at',col=4,oran='400/257',son=11,bas=1,
   cap=['Bir ön ayak yerde, gövdeyi öne itiyor.','**Dört ayak da havada.** Yerdeki çizgiyle toynaklar arasındaki boşluğa bak.','**Hâlâ havada:** bacaklar karnın altında.','Bir arka ayak yere değdi.','Ağırlık arka ayakta.','İki arka ayak da yerde.','Bir arka, bir ön ayak yerde.','Gövde en uzun hâlinde ama en az bir ayak yerde. Ressamın yanıldığı an bu.','Ağırlık ön ayaklara geçti.','Yalnızca bir ön ayak yerde.','Son itiş; birazdan yeniden havada olacak.','At duruyor: karşılaştırmak için çekilmiş.']),
 anlat('Koşucu keskin, arkası akan çizgi','pan',
  ('Makine sabit dururken koşucu kadrajın içinde yer değiştirir. Uzun açık kalan perde onu bulanıklaştırır, ağaçlar keskin kalır.',[KS('Makine sabit, 1/30','1/30')]),
  ('Şimdi makineyi koşucuyla birlikte döndür. Kadrajda hep aynı yerde kaldığı için **o** keskin; kayan ağaçlar çizgiye dönüşür.',[dict(KS('Koşucuyu takip ederek, 1/30','1/30'),set=K(s='1/30',iso=100,pan=True))])),
 fosh('Hız hissi','Spor dergisi hız hissi istiyor: koşucu keskin olsun, arka plan akan çizgilere dönsün.','kosu',['pan'],K(s='1/30',pan=True),
   body='ff',mode='S',ro=['s'],ev=13,set=K(s='1/1000',iso=100),ctl=['s','pan','tri'],hint='Koşucuyu takip et; ama perde çok kısa açılırsa arka plan da donar.',
   ex='Buna **kaydırarak çekim** denir. Araba ve bisiklet yarışı fotoğraflarının klasik tekniğidir.'),
 fosh('İpeksi şelale','Ormanda bir şelale. Su ipek gibi aksın, kayalar keskin kalsın.','selale',['silk','steady'],K(s='1/2',tri=True),
   body='ff',mode='S',ro=['s'],set=K(s='1/250',iso=100),ctl=['s','tri','pan'],hint='Su aksın diye perde uzun açık kalmalı. O sırada makine elinde titrerse kayalar da bulanır.',
   ex='Uzun açık perde suyu akıttı. Sehpa makineyi kıpırdatmadığı için kayalar keskin kaldı.')]))

# ───────────── Bölüm 2: Işık ─────────────
L.append(dict(id='uc-musluk',title='Pozlama: kovayı doldur',tag='Yap',mins=11,steps=[
 anlat('Parlaklığı ne belirler?','kova',
  'Sensörü bir **kova**, ışığı da içine dolan su gibi düşün. Kova yeşil çizgiye kadar dolarsa fotoğrafın parlaklığı doğru çıkar.',
  ('Az dolarsa fotoğraf karanlık kalır. Taşarsa açık renkler bembeyaz olur ve ayrıntıları silinir.',[KM('Az ışık',13,s='1/1000',f=8,iso=100),KM('Fazla ışık',13,s='1/125',f=4,iso=100)]),
  '**Diyafram** musluğun genişliği. Delik büyükse kova hızla dolar, küçükse aynı sürede yarım kalır.',
  '**Enstantane** musluğun açık kaldığı süre. Kısa açarsan az, uzun açarsan çok dolar.',
  ('İki kova da **aynı** doldu, parlaklık aynı. Ama birinde koşucu dondu, ötekinde iz bıraktı. Seçim senin.',[KM('f/2,8 · 1/1000',13,s='1/1000',f=2.8,iso=100),KM('f/16 · 1/30',13,s='1/30',f=16,iso=100)]),
  ('Işık yetmezse **ISO** devreye girer: az dolmuş kovayı elektronik olarak çoğaltır. İçindeki pürüzler de çoğalır, fotoğraf karıncalanır: **gren**.',[KM('Akşam, ISO 800',6,s='1/500',f=2.8,iso=800),KM('Akşam, ISO 6400',6,s='1/500',f=2.8,iso=6400)])),
 anlat('Durak: ışığın ölçü birimi','durak',
  'Fotoğrafçılar “biraz daha ışık” demez, “bir durak daha” der. Şu an kovada doğru miktarda ışık olduğunu düşün.',
  '**+1 durak** ışığın iki katı, **−1 durak** yarısı demek. Bu kadar.',
  'Üç ayarın da kendi durakları var. Bu üç değişikliğin her biri tam +1 durak, yani iki kat ışık getirir.',
  'İşe yaradığı yer burası: perdeyi yarı süreye indirip 1 durak kaybettin. Deliği 1 durak büyütürsen parlaklık hiç değişmez.'),
 info('Diyafram adımları','Delikler gerçek oranlarında. Soldan sağa her adımda deliğin alanı yarıya iner: yarısı kadar ışık, yani −1 durak. f/8’den f/4’e gelmek iki adım: dört kat ışık.',w='irisrow'),
 fosh('Ölçersiz hesap','1/500 ve f/8 bu güneşte doğru parlaklık veriyordu. Koşucuyu iyice dondurmak için perdeyi 1/2000’e indirdin ve fotoğraf karardı. Aynı parlaklığa dön.','kosu',['exp','freeze'],K(f=4),
   body='ff',set=K(s='1/2000',f=8,iso=100),ctl=['f'],meter=False,hint='1/500 → 1/1000 → 1/2000: iki durak kaybettin. Diyaframda da iki adım.',
   ex='Enstantaneden 2 durak verdin, diyaframdan 2 durak aldın. Kova yine aynı doldu.'),
 info('Hangisini önce seçmeli?','Akşamüstü. Kadranı **M** harfine (manuel) çevirdin: üç ayarı da sen seçersin. Fotoğrafın altındaki cetvel **ölçer**: 0 doğru ışık, eksi karanlık, artı fazla parlak. Bir fotoğrafçının sırasını adım adım izle.',w='order'),
 pick('Üçü de aynı parlaklıkta. Düğün fotoğrafçısı hangisini teslim eder?','portre',[K(s='1/500',f=2.8,iso=100,cap='1/500 · f/2,8 · ISO 100'),K(s='1/30',f=11,iso=100,cap='1/30 · f/11 · ISO 100'),K(s='1/1000',f=11,iso=3200,cap='1/1000 · f/11 · ISO 3200')],0,
   'Kova üçünde de aynı doldu ama yolları farklı. Birinde arka plan eridi, gren yok. Birinde yapraklar yüzle yarışıyor, birinde kare karıncalı.',body='ff',set=K(fl=85,tri=True),cap=True),
 fosh('Üç ayar da senin','Bulutlu bir gün, kadran M’de. Koşucu keskin olsun, gren ISO 400’ü geçmesin, ölçer 0’a gelsin.','kosu',['freeze','clean','exp'],K(s='1/500',f=4,iso=100),
   body='ff',ev=13,set=K(s='1/30',f=8,iso=100),ctl=['s','f','iso'],isoMax=400,hint='Önce koşucuyu donduracak enstantane, sonra ölçer 0’a yaklaşana kadar diyafram, en son ISO.',
   ex='Önce hareketi, sonra ışığı çözdün; ISO’yu yükseltmeye gerek kalmadı.')]))

L.append(dict(id='titreme',title='Elde çekerken neden bulanır?',tag='Yap',mins=9,steps=[
 anlat('Elin hiç durmaz','titre',
  'Elinde bir lazer tuttuğunu düşün: duvardaki nokta hiç yerinde durmaz. Makine de elinde böyle, hep azıcık oynar.',
  ('Perde uzun açık kalırsa bu oynama fotoğrafa geçer. Koşucudan farkı: burada yalnızca konu değil, **her şey** aynı yöne kayar.',[K(scene='muze',body='ff',set=K(f=4,s='1/8',iso=200),cap='Elde, 1/8 sn'),K(scene='muze',body='ff',set=K(f=4,s='1/8',iso=200,tri=True),cap='Masaya dayalı, 1/8 sn')]),
  ('Büyük mm uzaktaki kuleyi büyüttüğü gibi elinin oynamasını da büyütür. İki kare de elde, 1/30 sn.',[K(scene='kule',body='ff',set=K(s='1/30',f=22,iso=100,fl=24),cap='24 mm'),K(scene='kule',body='ff',set=K(s='1/30',f=22,iso=100,fl=200),cap='200 mm')]),
  'Akılda tutması kolay bir sınır: perde süresi en fazla **1 bölü mm** olsun. 50 mm lensle 1/50’den uzun tutma.',
  ('Birçok lenste ve telefonda **sabitleme** vardır: içerideki parça elinin tersine kayar. Süreyi 8–16 kat uzatabilirsin. Ama yürüyen insanı dondurmaz; o senin elin değil.',[K(scene='muze',body='ff',set=K(s='1/15',f=4,iso=400,fl=85),cap='85 mm, 1/15'),K(scene='muze',body='ff',set=K(s='1/15',f=4,iso=400,fl=85,stab=True),cap='Sabitleme açık')])),
 fosh('Müzede, flaş yasak','85 mm lens, elindesin, sabitleme yok. ISO’yu makine seçiyor. Heykel titremesin, kare de fazla karıncalanmasın (ISO en çok 1600).','muze',['steady','clean'],K(s='1/125',f=2.8),
   body='ff',mode='ISO',set=K(f=4,s='1/15',fl=85),ctl=['s','f'],isoMax=1600,hint='85 mm için sınır 1/85: 1/125 seç. Perde kısalınca ışık azaldı ve ISO çıktı; ışığı delikten geri al.',
   ex='Perdeyi titremeye göre seçtin, kaybettiğin ışığı delikten aldın. ISO düşük kaldı.'),
 fosh('Masasız, sehpasız şelale','Patikada bir şelale. Makineyi koyacak yer yok ama lensinde sabitleme var. Su ipek gibi aksın, kayalar keskin kalsın.','selale',['silk','steady'],K(s='1/4',stab=True),
   body='ff',mode='S',ro=['s'],set=K(s='1/250',iso=100),ctl=['s','stab'],hint='Sabitlemeyi aç. Su için perde uzun, el için çok uzun olmamalı: 1/8 ile 1/4 arasını dene.',
   ex='Sabitleme sana 16 kat daha uzun bir süre verdi. Daha uzunu için bir kayaya yaslanman gerekirdi.'),
 pick('Müzeden üç kare getirdin, birini saklayacaksın. Hangisi?','muze',[K(s='1/8',f=4,iso=200,cap='1/8 · ISO 200'),K(s='1/60',f=4,iso=1600,cap='1/60 · ISO 1600'),K(s='1/60',f=4,iso=200,cap='1/60 · ISO 200')],1,
   'Biri titrek, biri karanlık. Kalan biraz karıncalı ama keskin ve aydınlık. Gren sonradan azaltılabilir; titreme ve karanlıkta kaybolan ayrıntı geri gelmez.',body='ff',set=K(fl=50),cap=True),
 anlat('Telefonun gece modu ne yapıyor?','gece',
  'Karanlıkta telefonun küçük deliğinden az ışık girer. Perdeyi uzun açsa elin titrer; kısa açsa kare karıncalı çıkar.',
  'Telefon ikisini de yapmaz. Art arda **çok sayıda kısa kare** çeker ve elinin kaymasını düzelterek bunları üst üste koyar.',
  'Karıncalar her karede başka yere düşer, ortalamada silinir; lamba ve binalar hep aynı yerde kalır. Sayaç bitene kadar kıpırdamaman bu yüzden istenir.')]))

L.append(dict(id='uzun-pozlama',title='Zamanı saniyelerce topla',tag='Yap',mins=8,steps=[
 anlat('Kalabalığın kaybolduğu fotoğraf',None,
  dict(b='Paris, 1838. Louis Daguerre penceresinden Temple Bulvarı’nı çekti. Saat sabah; cadde at arabası ve insan dolu. Ama fotoğraf bomboş.',g='daguerre-bulvar'),
  dict(b='Çünkü o günkü malzeme çok yavaştı: ışığı dakikalarca toplaması gerekiyordu. Yürüyen kimse aynı noktada yeterince kalmadı, **iz bırakmadı**.',g='daguerre-bulvar',z=[0.3,0.55,1.7]),
  dict(b='Bir kişi hariç. Köşede ayakkabısını boyatan adam dakikalarca kıpırdamadı. Fotoğrafı çekilen ilk insanlardan biri oldu ve bundan haberi yoktu.',g='daguerre-bulvar',z=[0.21,0.77,3.2],m=[[0.202,0.765,'ayakkabısını boyatan adam']])),
 anlat('Bugün gündüz nasıl yapılır?','nd',
  ('Gündüz perdeyi saniyelerce açarsan kova taşar, fotoğraf bembeyaz olur. En küçük delik ve en düşük ISO bile ancak 1/60’a izin verir.',[K(scene='meydan',body='ff',ev=14,set=K(f=16,s='1/60',iso=100,tri=True),cap='1/60 sn')]),
  ('Lensin önüne koyu bir cam takılır: **ND filtre**. Lensin güneş gözlüğü gibidir. Işık azaldıkça perde uzun açık kalabilir.',[K(scene='meydan',body='ff',ev=8,set=K(f=16,s='1',iso=100,tri=True),cap='1 sn: yürüyenler silikleşti')]),
  ('Daha koyu cam, daha uzun süre. Yürüyenler bütünüyle silindi, yerinden kıpırdamayanlar kaldı.',[K(scene='meydan',body='ff',ev=4,set=K(f=16,s='15',iso=100,tri=True),cap='15 sn')])),
 fosh('Meydanı boşalt','Gündüz, turist dolu bir bulvar. Fotoğrafta yalnızca duranlar kalsın. Kadran A’da.','meydan',['empty','steady','exp'],K(f=16,nd=True,tri=True),
   body='ff',mode='A',set=K(f=5.6,iso=100),ctl=['f','nd','tri','stab'],hint='Perdenin saniyelerce açık kalması gerek: ışığı kıs (filtre ve küçük delik), makineyi sabitle.',
   ex='Daguerre’in kazara bulduğunu bilerek yaptın. Kalabalık yerleri boş göstermenin yolu bu.'),
 anlat('Düğmeye basmak bile sarsar','sarsinti',
  ('Makine sehpada ama düğmeye parmağınla bastın. Makine titredi ve perde **tam o sırada** açıktı: bütün ışıklar çift.',[K(scene='gece',body='ff',set=K(f=8,s='1/2',iso=400,tri=True,shk=8),cap='Parmakla')]),
  ('2 saniyelik zamanlayıcı kullan. Sarsıntı söner, perde ondan sonra açılır. Telefonda da kamera ayarlarındaki zamanlayıcı aynı işi görür.',[K(scene='gece',body='ff',set=K(f=8,s='1/2',iso=400,tri=True),cap='2 sn zamanlayıcıyla')])),
 fosh('Işık izleri','Gece, ana cadde. Arabaların farları kadrajı geçen çizgilere dönsün; kare karıncalı olmasın (ISO en çok 200), parlaklık doğru olsun.','gece',['trail','exp','clean','steady'],K(s='4',f=11,iso=100,tri=True),
   body='ff',set=K(s='1/60',f=4,iso=3200),ctl=['s','f','iso','tri'],isoMax=200,hint='Araba kadrajı yaklaşık 2 saniyede geçiyor: perde 2–4 sn açık kalsın. Sonra ISO 100, en son ölçer 0’a gelene kadar deliği küçült.',
   ex='Duran binalar keskin kaldı; geçen arabalar yalnızca farlarını bıraktı.')]))

# ───────────── Bölüm 3: Makinenin bilmedikleri ─────────────
L.append(dict(id='olcer',title='Makine nerede yanılır?',tag='Yap',mins=9,steps=[
 anlat('Kar neden gri çıkar?','gri',
  ('Makine karda ne gördüğünü bilmez; yalnızca ışığın **ortalamasını** ölçer ve ortalama gri olsun ister. Bembeyaz kar griye döner.',[K(scene='kar',body='ff',mode='A',set=K(f=8,iso=100),cap='Makinenin kendi seçtiği')]),
  'Siyah bir şeyde tersi olur: kara kediyi karanlık sanır, ışığı artırır, kedi griye açılır. Sahnede tek renk baskınsa makineye güvenme.',
  'Düzeltmesi kolay. Makinede **±** düğmesi vardır: basılı tut, tekerleği çevir. Kar için artıya, kara kedi için eksiye. Buna **telafi** denir.',
  ('Telefonda ekrana dokun; yanında küçük bir güneş çıkar. Yukarı kaydırırsan fotoğraf aydınlanır.',[K(scene='kar',body='ff',mode='A',set=K(f=8,iso=100,comp=1.67),cap='+1⅔ telafiyle')])),
 fosh('Kayak tatili','Karda siyah bir köpek, kadran A’da. Kar bembeyaz çıksın.','kar',['exp'],K(comp=1.67),
   body='ff',mode='A',set=K(f=8,iso=100),ctl=['f','iso','comp'],gl=K(exp='Kar beyaz'),hint='f sayısını ya da ISO’yu değiştirince makine perdeyle dengeler, parlaklık aynı kalır. Ona “daha parlak” demenin yolu telafi.',
   ex='Deliği ve ISO’yu değiştirmek boşunaydı; makine her seferinde griye geri döndü. Telafi ona yeni bir hedef verdi.'),
 fosh('Gün batımında arkadaşın','Telefonla çekiyorsun, güneş arkadaşının arkasında. Yüzü aydınlık çıksın.','ters',['exp'],K(fo='kisi'),
   body='phone',mode='P',ctl=['focus','comp'],hint='Telefon parlaklığı bütün kareye göre ölçtü. Neye göre ölçeceğini söyle.',
   ex='Telefon bu kez yüze göre ölçtü. Bedeli: gökyüzü bembeyaz oldu.'),
 shot('İkisini birden istiyorsan','Gözün hem yüzü hem gökyüzünü görür, sensör göremez; aradaki fark çok büyük. Ayarla çözülmez, **yüze ışık eklemek** gerekir. Beyaz bir karton güneşi geri yansıtır, flaş daha fazlasını verir. Telefonun HDR ayarı da birkaç kareyi birleştirerek farkı azaltır.',
   [K(scene='ters',body='phone',mode='P',set=K(comp=1),cap='Gökyüzüne göre: yüz karanlık'),K(scene='ters',body='phone',mode='P',set=K(fo='kisi',mt='kisi'),cap='Yüze göre: gökyüzü beyaz'),K(scene='ters',body='phone',mode='P',set=K(fill=1,comp=1.33),cap='Beyaz kartonla'),K(scene='ters',body='phone',mode='P',set=K(fill=1.6,comp=1.33),cap='Flaşla')]),
 fosh('Fazla açılmış kar','Aynı köpek; biri telafiyi fazla açmış, karın dokusu silinmiş. **Patlama uyarısı** kurtarılamayacak kadar beyaz yerleri kırmızı çizer. Kar beyaz kalsın ama dokusu geri gelsin.','kar',['exp'],K(comp=1.33),
   body='ff',mode='A',set=K(f=8,iso=100,comp=3),ctl=['comp','blink'],hint='Patlama uyarısını aç; çizgiler kaybolana kadar telafiyi azalt.',
   ex='Bembeyaz olmuş yerde ayrıntı yoktur, sonradan geri gelmez. Karanlık yerler ise biraz açılabilir. Kararsızsan hafif karanlık çek.')]))

L.append(dict(id='lens',title='Arka planı büyüt, küçült',tag='Yap',mins=7,steps=[
 anlat('Kuleyi büyüten ne?','yuru',
  ('Arkadaşının dibindesin, geniş lens takılı. Yüzü kadrajı dolduruyor, arkadaki kule minicik.',[K(scene='kule',body='ff',mode='A',set=K(f=22,iso=100,fl=24,tri=True),cap='Yakından, 24 mm')]),
  ('Geri çekildin. Yüz küçülmesin diye lensi büyüttün. Yüz aynı boyda ama kule büyüdü.',[K(scene='kule',body='ff',mode='A',set=K(f=22,iso=100,fl=50,tri=True),cap='Biraz geriden, 50 mm')]),
  ('Biraz daha geri. Kule 400 metre ötede; senin iki adımın onun için hiçbir şey, yüz için çok şey. **Kuleyi büyüten lens değil, senin geri çekilmen.**',[K(scene='kule',body='ff',mode='A',set=K(f=22,iso=100,fl=85,tri=True),cap='Geriden, 85 mm')])),
 fosh('Kule heybetli dursun','Afiş için: arkadaşının portresi ve arkasında kocaman bir kule. Lensi değiştirdikçe yüz aynı boyda kalacak kadar yürüdüğünü varsay.','kule',['size'],K(fl=135),
   body='ff',mode='A',ro=['f','fl'],set=K(f=8,iso=100,fl=24),ctl=['fl','f'],bg='kule',szr=[2.4,9],gl=K(size='Kule büyük görünsün'),hint='Geri çekilip büyük mm kullan.',
   ex='Filmlerdeki devasa ay ve dibinde duran insanlar da böyle çekilir: çok uzaktan, çok büyük mm ile.'),
 fosh('Bütün şehir sığsın','Bu kez gezi albümü için: arkadaşın da şehrin tamamı da kadrajda olsun.','kule',['size'],K(fl=24),
   body='ff',mode='A',ro=['f','fl'],set=K(f=8,iso=100,fl=135),ctl=['fl','f'],bg='kule',szr=[0,0.7],gl=K(size='Şehrin tamamı sığsın'),hint='Tersini yap: yaklaş ve küçük mm kullan.',
   ex='Yaklaşınca arkadaşın büyük kaldı, arkası küçülüp genişledi.'),
 anlat('Selfie neden yüzü değiştirir?','burun',
  'Telefon yüzünden 30 cm uzakta. Burnun kulaklarından çok daha yakın olduğu için **büyük** çıkar; kulakların yanakların arkasında kaybolur.',
  '80 cm: burun küçüldü, kulaklar görünmeye başladı. Kolunu uzatmak bile işe yarar.',
  '2 metre: burnunla kulakların arasındaki fark önemsizleşti. Karşındakinin seni gördüğü yüz bu. Portreyi birkaç adım geriden, 2×–3× ile çektirmek bu yüzden iyi gelir.')]))

DXO=['Odak yanlış yere gitti','Konu hareket etti','Makine titredi','ISO çok yüksek: gren']
def dxo(first): return [first]+[o for o in DXO if o!=first]
L.append(dict(id='telefon',title='Teşhis ve çekim günü',tag='Yap',mins=11,steps=[
 shot('Portre modu: yazılım bulanıklığı','Telefon arka planı optikle değil yazılımla bulanıklaştırır: önce kişiyi keser, sonra arkasını bulandırır. Kesim kusursuz değildir: saçların ucuna ve omuz kenarına bak.',
   [K(scene='portre',body='phone',mode='P',set=K(pm=True),cap='Telefon, portre modu'),K(scene='portre',body='ff',set=K(f=1.8,s='1/1000',iso=100,fl=85),cap='Makine, 85 mm f/1,8')]),
 dx('Teşhis 1: Bu kare neden bulanık?','kafe',dxo('Odak yanlış yere gitti'),
   'Raflar keskin, yüz ve fincan yumuşak: netlik yanlış uzaklıkta. Titreme olsa her şey aynı yöne kayardı.',body='ff',set=K(f=1.8,s='1/250',iso=800,fo='duvar'),hide=True,kicker='Karışık teşhis'),
 dx('Teşhis 2: Ya bu?','kosu',dxo('Konu hareket etti'),
   'Ağaçlar ve yol keskin; yalnızca koşucu yatay bir iz bırakmış. Çözüm daha kısa enstantane.',body='ff',mode='S',set=K(s='1/60',iso=100),hide=True,kicker='Karışık teşhis'),
 dx('Teşhis 3: Ya bu?','portre',dxo('Makine titredi'),
   'Yüz, saçlar, yapraklar: her şey aynı yöne çift görünüyor. 85 mm lensle 1/8 elde tutulmaz.',body='ff',set=K(f=22,s='1/8',iso=100,fl=85),hide=True,kicker='Karışık teşhis'),
 dx('Teşhis 4: Son kare.','gece',dxo('ISO çok yüksek: gren'),
   'Hiçbir şey kaymamış, kenarlar keskin; ama her yüzey karıncalı. Işık azken sinyal çok yükseltilmiş.',body='ff',set=K(f=2.8,s='1/500',iso=12800),hide=True,kicker='Karışık teşhis'),
 fosh('Çekim günü 1: loş kafe','Akşam, loş bir kafe, elde, 50 mm, Otomatik ISO. Arkadaşın keskin, arkadaki raflar flu, kare titremesin, gren ISO 1600’ü geçmesin.','kafe',['focus','bokeh','steady','clean'],K(fo='kisi',f=1.8,s='1/60'),
   body='ff',mode='ISO',set=K(f=8,s='1/15',fo='bardak'),ctl=['focus','s','f'],target='kisi',bg='duvar',minBl=5,isoMax=1600,gl=K(focus='Arkadaşın net',bokeh='Raflar flu'),why='Diyaframı aç.',
   ex='Odağı seçtin, enstantaneyi titremeye göre, diyaframı arka plan için ayarladın; ışık açık diyaframdan geldiği için ISO düşük kaldı.'),
 fosh('Çekim günü 2: kulüp afişi','Akşamüstü, ışık azalıyor, Otomatik ISO. Afiş için koşucu keskin olsun, hız hissi olsun, gren ISO 1600’ü geçmesin.','kosu',['pan','clean'],K(s='1/30',f=8,pan=True),
   body='ff',mode='ISO',ev=10,set=K(s='1/500',f=2.8),ctl=['s','f','pan','tri'],isoMax=1600,
   ex='Kaydırarak takip ve uzun enstantane hız hissini verdi; uzun süre ışığı da artırdığı için ISO düşük kaldı.')]))

units=[dict(title='Bölüm 1: Netlik',lessons=L[0:6]),dict(title='Bölüm 2: Işık',lessons=L[6:9]),dict(title='Bölüm 3: Makinenin bilmedikleri',lessons=L[9:12])]
for u0,u in zip(old['units'],units):
  for k,v in u0.items():
    if k not in ('title','lessons'):u[k]=v
c={k:v for k,v in old.items() if k!='units'}
c['title']='Fotoğraf: netlik, ışık, derinlik'
c['sub']='Bir kamera simülatöründe odak, hareket, ışık ve derinliği gerçek sahnelerde kendin çöz; telefonla da makineyle de.'
c['review']=[dict(k='Bulanıklığın dört sebebi',v='Odak kaçar (bir uzaklık net, gerisi değil), konu hareket eder (yalnızca konu izli), makine titrer (her şey aynı yöne kayar), ISO yüksektir (keskin ama karıncalı).'),
 dict(k='Diyafram',v='Küçük f sayısı = büyük delik = arka plan flu, ışık çok. Büyük f sayısı = küçük delik = her şey net, ışık az.'),
 dict(k='Arka planı eritmenin dört yolu',v='Deliği büyüt, konuya yaklaş, konuyu arka plandan uzaklaştır, uzun lens tak.'),
 dict(k='1 durak',v='Işığı ikiye katlamak ya da yarıya indirmek: 1/250→1/125, f/4→f/2,8, ISO 200→400.'),
 dict(k='Elde güvenli enstantane',v='En az 1 / odak uzaklığı: 50 mm’de 1/50, 200 mm’de 1/200. Sabitleme 3–5 durak kazandırır.'),
 dict(k='Pozlama telafisi',v='Ölçer ortalamayı gri sanır: karda artıya, kara sahnede eksiye.'),
 dict(k='Sıkıştırma',v='Uzaktan uzun lensle çekince arka plan büyür; sebebi uzaklıkların oranı.'),
 dict(k='Portre modu',v='Yazılımla bulanıklık: saç ve kenarlarda kesim hataları yapar.')]
c['units']=units
open(P,'w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=1))
print(sum(len(l['steps']) for l in L),'adım')
