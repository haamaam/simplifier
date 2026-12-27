"""Birinci Dünya Savaşı ve Çanakkale, birinci yarı (birinci-dunya-savasi.py kullanır)."""
from osmanli_ortak import *
import math
F=FF('bds-')
OS='#c8963a';IT='#b98a52';IL='#7f9bb8';RU='#7c8f63';NT='#d9d3c4'
cik=lambda s,yok:' '.join(k for k in s.split() if k not in yok.split())
ALM='DEU PLDE PLPO RUKA FRAL LTKL';AHM='AUT HUN CZE SVK SVN HRV HRIS SRVO ROTR ROBU UKGA UKZA UKCE PLGA ITTR BIH'
OSM='TUR TRTR SYR LBN ISR PSX JOR IRQ SAHI SAAS YEKU';BUL='BGR BGPL BGMK BGRO'
FR='FRA FRVI';GB='GBR IRL';SIR='SRB SRNI SRSA KOS MKD MNE'
RUS='RUS UKR BLR EST LVA LTU LTVI BLBA UKVO UKRI FIN POL KAZ GEO GEAB GEBA GEAH AZE ARM TRKA MDA UZB TKM KAB'
BOLGE=dict(
 alm=dict(ad='Almanya',lej='Almanya, Avusturya ve ortakları',renk=IT,il=ALM,x=11.5,y=51.8),avus=dict(ad='Avusturya-Macaristan',lej='Almanya, Avusturya ve ortakları',renk=IT,il=AHM,x=17.5,y=47.2),
 osm=dict(ad='Osmanlı',lej='Almanya, Avusturya ve ortakları',renk=IT,il=OSM,x=34,y=38.8),bul=dict(ad='Bulgaristan',lej='Almanya, Avusturya ve ortakları',renk=IT,il=BUL,x=25.2,y=42.7),
 osmt=dict(ad='Osmanlı',lej='1914 Osmanlı toprağı',renk=OS,il=OSM,x=34,y=38.8),
 fra=dict(ad='Fransa',lej='Fransa, Britanya, Rusya ve ortakları',renk=IL,il=FR,x=2.3,y=46.8),gbr=dict(ad='Britanya',lej='Fransa, Britanya, Rusya ve ortakları',renk=IL,il=GB,x=-1.6,y=52.7),
 rus=dict(ad='Rusya',lej='Fransa, Britanya, Rusya ve ortakları',renk=IL,il=RUS,x=35,y=54.5),sir=dict(ad='Sırbistan',lej='Fransa, Britanya, Rusya ve ortakları',renk=IL,il=SIR,x=21.0,y=43.6),bel=dict(ad='Belçika',lej='Fransa, Britanya, Rusya ve ortakları',renk=IL,il='BEL',x=4.6,y=50.7),
 ita=dict(ad='İtalya',lej='Sonradan katılanlar',renk='#a9bdd0',il='ITA',x=12.4,y=43),rom=dict(ad='Romanya',lej='Sonradan katılanlar',renk='#a9bdd0',il='ROU RODO BGDO',x=25.6,y=44.6),yun=dict(ad='Yunanistan',lej='Sonradan katılanlar',renk='#a9bdd0',il='GRC GRNA GRMK GREP GRTE GRKR GRAD GRIO',x=22,y=39.3))
IKI='alm avus fra gbr rus sir'
H=harita(BOLGE,DENIZ)
Y=yerkur({
'saray':('Saraybosna','Avusturya yönetiminde',43.86,18.41,'kıvılcım','28 Haziran 1914’te bir şoför yanlış sokağa saptı.'),
'belgrad':('Belgrad','Sırbistan',44.80,20.46,'başkent','Savaşın ilk mermileri buraya düştü: 29 Temmuz 1914.'),
'viyana':('Viyana','Avusturya-Macaristan',48.21,16.37,'başkent','On bir dilin konuşulduğu imparatorluğun başkenti.'),
'berlin':('Berlin','Almanya',52.52,13.40,'başkent','Avrupa’nın en güçlü kara ordusu buradan yönetiliyordu.'),
'paris':('Paris','Fransa',48.86,2.35,'başkent','Eylül 1914’te Alman öncüleri 40 kilometre yakınına geldi.'),
'londra':('Londra','Britanya',51.51,-0.13,'başkent','Dünyanın en büyük donanması ve sömürge imparatorluğu.'),
'petro':('Petrograd','Rusya',59.93,30.32,'başkent','Bugünkü Petersburg. 1917’de iki devrim burada oldu.'),
'verdun':('Verdun','Fransa',49.16,5.38,'on ay','1916’da on ay süren savaşın kalesi.'),
'ypres':('Ypres','Belçika',50.85,2.89,'ilk gaz','22 Nisan 1915: ilk büyük zehirli gaz saldırısı.'),
'somme':('Somme','Fransa',50.0,2.70,'1916','1 Temmuz 1916: Britanya ordusunun en kanlı günü.'),
'roma':('Roma','İtalya',41.90,12.50,'başkent','İtalya 1915’te taraf değiştirip İtilaf’a katıldı.'),
'istanbul':('İstanbul','Osmanlı',41.01,28.97,'başkent','Karadeniz ile Akdeniz arasındaki kapının anahtarı.'),
'canakkale':('Çanakkale','Osmanlı',40.15,26.40,'boğaz','18 Mart 1915 ve dokuz ay kara savaşı.'),
'sarikamis':('Sarıkamış','Rus sınırı',40.33,42.59,'Aralık 1914','Allahuekber Dağları’nın ardındaki garnizon kasabası.'),
'erzurum':('Erzurum','Osmanlı',39.90,41.27,'kale','3. Ordu’nun merkezi. 1916’da Ruslar aldı, 1918’de geri alındı.'),
'kut':('Kut','bugünkü Irak',32.51,45.82,'kuşatma','29 Nisan 1916: 13 bin kişilik İngiliz ordusu teslim oldu.'),
'bagdat':('Bağdat','bugünkü Irak',33.31,44.37,'cephe','11 Mart 1917’de İngilizlerin eline geçti.'),
'basra':('Basra','bugünkü Irak',30.51,47.80,'petrol yolu','İngilizler Kasım 1914’te buraya çıktı: İran petrolünü korumak için.'),
'kanal':('Süveyş Kanalı','Mısır',30.45,32.35,'can damarı','Britanya ile Hindistan arasındaki en kısa yol. Osmanlı 1915 ve 1916’da iki kez denedi.'),
'gazze':('Gazze','bugünkü Filistin',31.50,34.47,'cephe','1917’de iki saldırı durduruldu, üçüncüsü geçti.'),
'kudus':('Kudüs','cephe',31.78,35.22,'9 Aralık 1917','Osmanlı ordusu şehri çatışmadan boşalttı.'),
'medine':('Medine','Hicaz',24.47,39.61,'kuşatma','Fahrettin Paşa ateşkesten sonra da iki buçuk ay teslim olmadı: Ocak 1919.'),
'mondros':('Mondros','Limni adası',39.87,25.27,'30 Ekim 1918','Osmanlı ateşkesi bu limanda, bir İngiliz zırhlısında imzaladı.'),
'compiegne':('Compiègne','Fransa',49.43,2.91,'11 Kasım 1918','Almanya ile ateşkes, ormandaki bir tren vagonunda.'),
'versay':('Versay','Fransa',48.80,2.12,'28 Haziran 1919','Barış, saraydaki Aynalı Salon’da imzalandı.'),
'brest':('Brest-Litovsk','bugünkü Belarus',52.10,23.70,'3 Mart 1918','Sovyet Rusya savaştan çekildi.'),
'sofya':('Sofya','Bulgaristan',42.70,23.32,'başkent','Bulgaristan 1915’te katılınca Almanya’dan İstanbul’a tren yolu açıldı.'),
'tanne':('Tannenberg','bugünkü Polonya',53.50,20.13,'Ağustos 1914','Bir Rus ordusu kuşatılıp yok edildi.'),
'galicya':('Galiçya','bugünkü Ukrayna',49.55,25.30,'cephe','1916’da 30 bin Osmanlı askeri burada, müttefiki için savaştı.'),
'jutland':('Jutland açıkları','Kuzey Denizi',56.70,5.90,'31 Mayıs 1916','İki yüz elli gemilik deniz savaşı.')},'berlin londra basra bagdat compiegne somme versay','bds-')
# ── Gelibolu haritaları: arka resim + enlem/boylam → sahne noktası
_G=json.load(open(f'{KOK}/uret/veri/gelibolu.json'))
def PG(ad,la,lo):
  f=_G[ad];n=2**f['z']*256;x=(lo+180)/360*n;y=(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
  return round((x-f['x0'])/f['w']*480,1),round((y-f['y0'])/f['h']*290,1)
GY=dict(seddul=(40.047,26.184),ari=(40.238,26.279),suvla=(40.300,26.235),conk=(40.252,26.3085),alci=(40.083,26.223),kilit=(40.147,26.379),canak=(40.152,26.405),kum=(40.004,26.200),ecea=(40.185,26.357),kaba=(40.206,26.270),kanli=(40.2303,26.287),alay=(40.2365,26.2905),koca=(40.2595,26.321),nusr=(40.035,26.330),kepez=(40.103,26.385),anaf=(40.283,26.325))
def gh(ad,**k): return dict(h=ob('resim',240,145,n='bds-h-'+ad,w=480,cer=0,z=-9),**k)
def nk(ad,k,t,dx=0,dy=-12,c='#a3231b',**o):
  x,y=PG(ad,*GY[k]);return {k+'_n':ob('daire',x,y,w=5,c=c),k+'_t':yazi(x+dx,y+dy,t,o.pop('z1',16),'#1d1d22')}
def yl(ad,a,b,t='',c='#a3231b',w=5,**k):
  (x,y),(u,v)=PG(ad,*(GY[a] if isinstance(a,str) else a)),PG(ad,*(GY[b] if isinstance(b,str) else b));return ok(x,y,u,v,t,c=c,w=w,**k)
def fes(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='kalpak',biyik=1,c='#8a7a55'),**k)))
def er(x,y=238,/,**k): return dict(kisi(x,y,**dict(dict(sapka='migfer',c='#6b7050'),**k)))
CAM=dict(zf=ob('fon',240,145,z=-9,c='#cbd0cd'),zz=ob('zemin',240,240,z=-8,c='#7d6a4a'))
KAR=dict(zf=ob('fon',240,145,z=-9,c='#cfd8e2'),zz=ob('zemin',240,232,z=-8,c='#f3f6fa'))
def cb(x,h,t,d='',c='#8a9aba',y=220,w=70): return ob('cubuk',x,y,h=h,w=w,t=t,d=d,c=c)

# ───────── 1
kivilcim=D('kivilcim','Yanlış sokak',11,
 B('zaman','28 Haziran 1914, Saraybosna',
  F('Avusturya-Macaristan tahtının varisi **Franz Ferdinand**, eşi Sophie ile üstü açık arabada. Bosna altı yıl önce imparatorluğa katılmış; Sırp milliyetçileri öfkeli. Yol boyunca altı genç suikastçı bekliyor.','ferdinand','Sabah'),
  ZZ('10.10','İçlerinden biri bomba atıyor. Bomba arabanın arkasından sekip **bir sonrakinin** altında patlıyor. Yaralılar var; varis sağ. “Hastaneye, yaralıları görmeye gidelim” diyor.',**KIR,a=ob('bdsaraba',150,232,s=0.8),b=ob('bdsaraba',350,232,s=0.8),c=ob('daire',360,190,w=26,c='#f2a03c')),
  ZZ('10.50','Güzergâh değişti ama **şoföre söylenmedi**. Yanlış sokağa sapıyor, durup geri almaya çalışıyor. Tam önünde, umudunu kesmiş 19 yaşındaki **Gavrilo Princip** duruyor. İki el ateş.',**KIR,a=ob('bdsaraba',220,232,s=1),b=kisi(400,236,c='#33353d',t='Princip')),
  F('Varis ve eşi yarım saat içinde öldü. Princip yaşı küçük olduğu için idam edilmedi, 1918’de hapiste veremden öldü. Arkasında kalan otuz yedi gün dünyayı değiştirdi.','saray','Öğle')),
 A('Bir cinayet nasıl dünya savaşı olur?',
  M('Avrupa’nın büyükleri iki kampa bölünmüştü. Biri vurulursa ötekiler yardıma **söz vermişti**. Bir yanda Almanya ile Avusturya; öte yanda Fransa, Rusya ve Britanya.',50,16,3600,bolge=IKI,lej='1',lejyer='sag'),
  M('Üstüne eski hesaplar: Fransa 1871’de **Alsas-Loren’i** kaybetmişti. Avusturya ile Rusya Balkanlar için yarışıyordu. Almanya’nın yeni donanması Britanya’yı ürkütmüştü.',50,14,2800,boya='FRAL:#c8553d SRB:#c8553d BIH:#d9a05a',yaz='Alsas-Loren@7.0,50.0|Balkanlar@19.6,45.3'),
  T('Bir de **tren tarifesi**. Milyonlarca askeri cepheye taşımak haftalar sürüyordu; planlar dakikasına kadar yazılıydı. Komşun seferberlik ilan edince beklersen, savaşa **geç** başlardın. Kimse beklemedi.',yeni=1,**KIR,t=ob('tren',240,220,s=1.6),s=ob('saat',400,70,s=1.1,n=6))),
 B('adim','Otuz yedi gün',
  M('Domino taşlarını sırayla devir. Her adımda **kimin** kime söz verdiğine bak.',49,16,3400,goster='saray',bolge='',lej=''),
  M('Avusturya, Almanya’dan “**arkandayız**” sözünü aldıktan sonra Sırbistan’a kabul edilmesi zor bir liste verdi. Sırbistan neredeyse hepsini kabul etti; yetmedi. **28 Temmuz: savaş.**',47,18.5,1900,t='Avusturya → Sırbistan',boya='SRB:#7f9bb8 SRNI:#7f9bb8 SRSA:#7f9bb8 KOS:#7f9bb8 MKD:#7f9bb8',bolge='avus',goster='belgrad viyana',oklar='16.4,48.0 19.0,46.4 20.4,45.1:#a3231b:7'),
  M('Kendini Slavların koruyucusu sayan **Rusya** orduyu topladı.',52,26,3600,t='Rusya kıpırdıyor',bolge='avus sir rus',goster='petro',oklar='34,53.5 29,51 25.5,49.6:#2f5a8a:8'),
  M('**Almanya** 1 Ağustos’ta Rusya’ya, 3 Ağustos’ta onun ortağı Fransa’ya savaş açtı. Planı iki cepheli savaştan korkuya dayanıyordu: önce Fransa’yı altı haftada yen, sonra doğuya dön.',51,14,3400,t='Almanya → Rusya, Fransa',bolge='alm avus sir rus fra',goster='berlin paris',oklar='13,52.8 18,53.6 22,54.4:#a3231b:7|10,50.4 7.6,49.8 5.4,49.4:#a3231b:7'),
  M('Fransa’nın sınırı kalelerle doluydu. Alman ordusu yolu **Belçika’dan** geçirdi. Belçika tarafsızdı ve bunu Britanya güvenceye almıştı. **4 Ağustos: Britanya da savaşta.** Sömürgeleriyle birlikte dünya da.',50.5,5,1500,t='Belçika ve Britanya',bolge='alm fra gbr bel',goster='londra paris',oklar='6.4,51.0 4.8,50.8 3.4,50.3:#a3231b:8|0.4,51.2 1.6,50.9 2.6,50.6:#2f5a8a:6'),giris=1),
 tani('Kim suçlu?',
  q3('1914 Ağustos’unda Londra’da, Berlin’de, Paris’te gençler gönüllü yazılmak için kuyruğa girdi. Çoğu ne bekliyordu?',dict(**KIR,**{f'k{i}':kisi(60+i*62,236,c=c,yuz='mutlu') for i,c in enumerate(['#4a6a8a','#6a5a3a','#5a6a4a','#33353d','#7a4a3a','#4a5a6a'])}),['Noel’de evde olmayı','On yıl sürecek bir savaşı','Barış görüşmelerini'],'Son büyük savaşlar **haftalar** sürmüştü. Makineli tüfeğin, dikenli telin ve ağır topun buluşmasının ne demek olduğunu kimse bilmiyordu.',['','Bunu söyleyen birkaç kişiye kimse kulak asmadı.','O masa dört yıl sonra kuruldu.']),
  q3('“Şoför doğru sokağa sapsaydı savaş çıkmazdı.” Tarihçilerin çoğu buna nasıl bakar?',dict(m=dict(M('',50,16,3600,bolge=IKI)['a']['m'])),['Kıvılcım başka gün çakabilirdi: barut hazırdı','Kesinlikle doğru','Suikastın savaşla ilgisi yok'],'Hangi ülkenin payı ne kadar, yüz yıldır **tartışılıyor**. Ortak nokta şu: ittifaklar, planlar ve korkular, küçük bir olayı durduracak **freni** sökmüştü.',['','Önceki on yılda dört benzer bunalım atlatılmıştı.','Olayların zinciri oradan başlıyor.'])),tag='Öğren')

# ───────── 2
BATIP=dict(en=49.6,boy=4.6,km=760,yon='d',alan='BEL LUX FRA FRAL DEU PLDE',renk=['#b98a52','#a9bdd0'],adlar=['Almanya','Fransa ve ortakları'])
SONG='6.4,48.8 7.0,48.4 6.95,47.9 7.1,47.5'
bati=D('bati','Altı haftalık plan',10,
 A('Kapı gibi dön',
  M('Alman planı bir **döner kapı** gibiydi: sağ kanat Belçika’dan geçip Paris’in batısından dolanacak, Fransız ordusunu arkadan sıkıştıracaktı. Bir buçuk milyon asker, günde otuz kilometre yürüyüş.',49.8,4.6,800,bolge='alm fra bel',goster='paris',oklar='6.3,50.9 4.6,50.7 2.9,50.1 2.0,49.2 2.2,48.4 3.8,48.1:#a3231b:9',yaz=''),
  T('Askerin sırtında **otuz kilo**, ağustos sıcağı. Bir süvari tümeni günde kırk vagon yem yiyordu. Ordu ilerledikçe kendi tren hattından **uzaklaştı**; Fransızlar ise Paris’in raylarına yaklaşıyordu.',yeni=1,**KIR,**{f'a{i}':er(70+i*70,236,c='#7a7f72',sapka='migfer',adim=1) for i in range(5)})),
 dict(t='ghcephe',h='Ağustostan kasıma',b='Kahverengi yan Alman ordusunun elinde. **Nerede** durduğuna ve son karede çizginin **iki ucuna** dikkat et.',goster='paris verdun ypres',**BATIP,kare=[
  dict(t='4 Ağustos 1914',b='Sınır. Alman ordusu tarafsız Belçika’ya giriyor. Belçikalılar beklenmedik bir direniş gösteriyor; köyler yakılıyor, siviller kurşuna diziliyor.',p='5.9,51.2 6.1,50.5 6.1,49.9 5.95,49.5 '+'6.4,48.85 7.1,48.4 6.9,47.9 7.1,47.5'),
  dict(t='5 Eylül',b='Paris’e **kırk kilometre**. Hükümet Bordeaux’ya taşındı. Ama Alman ordusu yorgun, aç ve iki kolu arasında **elli kilometrelik** boşluk var.',p='4.9,51.45 4.3,50.8 3.2,50.2 2.6,49.5 2.75,49.0 3.6,48.75 4.4,48.65 5.0,48.85 5.35,49.2 5.9,48.9 '+SONG,ok='3.2,50.2 2.8,49.6 2.95,49.05:#a3231b:7'),
  dict(t='12 Eylül',b='**Marne Savaşı**. Fransız ve İngilizler o boşluğa girdi. Paris taksileri bile altı bin asker taşıdı. Almanlar altmış kilometre geri çekilip bir ırmağın ardında **siper kazdı**.',p='4.7,51.4 3.9,50.8 3.1,50.2 2.8,49.8 2.9,49.45 3.6,49.42 4.2,49.28 5.0,49.22 5.4,49.25 5.6,48.95 '+SONG,ok='2.6,48.95 3.0,49.2 3.4,49.38:#2f5a8a:7',g='bds-marne'),
  dict(t='Kasım 1914',b='İki ordu birbirini **yandan** dolanmaya çalıştı, kuzeye doğru koştu, koştu… deniz bitti. **700 kilometrelik** kesintisiz siper: İsviçre’den Kuzey Denizi’ne.',p='2.75,51.15 2.9,50.85 2.8,50.4 2.75,50.0 2.85,49.5 3.5,49.42 4.2,49.25 5.0,49.22 5.45,49.28 5.55,48.95 '+SONG)],
  tur=[dict(b='Planın **bittiği** kare: ilk kez geri dönülüyor.',kare=[2],ip='Çizgi hangi karede doğuya kaydı?',ex='Marne. Altı haftada bitecek savaş artık bitmeyecekti.'),
       dict(b='Dolanacak **kanat kalmadı**: çizginin iki ucu da kapalı.',kare=[3],ip='Kuzey ucunda deniz görünen kareyi bul.',ex='Bu çizgi üç buçuk yıl boyunca çoğu yerde **on kilometreden** az oynayacak. Önünden dolanamıyorsan üstünden geçmek zorundasın: bütün facia bundan.')]),
 A('Doğuda başka savaş',
  M('Doğuda cephe üç kat uzundu, siper onu dolduramadı; ordular ileri geri aktı. Ağustos sonunda **Tannenberg’de** bir Rus ordusu kuşatıldı: telsizleri şifresizdi, Almanlar dinliyordu.',52,22,2300,bolge='alm avus rus',goster='tanne berlin',yaz='1.500 km cephe@28,50.5')),
 tani('Kurmay masası',
  q3('Siper savaşında saldıran neden hep **daha çok** kaybediyor? Taraflar aynı silahlara sahip.',dict(a=ob('bdssiper',240,145)),['Saldıran açıkta yürür, savunan yerin altında','Saldıranın askeri daha acemi','Savunanın sayısı hep çok'],'Bir makineli tüfek dakikada **500 mermi** atar. Açıkta 200 metre, iki dakikadır. Üstelik savunan trenle yedek getirir, saldıran çamurda yürür.',['','Çoğu yerde aynı alaylar bir gün saldırdı, bir gün savundu.','Çoğu kez azdı.']),
  q3('Almanya 1914 sonunda en korktuğu durumdaydı. Neydi?',dict(m=dict(M('',50.5,16,3300,bolge='alm avus fra gbr rus sir')['a']['m'])),['İki cephede birden savaşmak','Denizsiz kalmak','Avusturya’nın taraf değiştirmesi'],'Bütün plan bunu **önlemek** için yapılmıştı. Bundan sonra gözler yeni ortaklara çevrildi. Biri Rusya’nın güneyinde, Boğazların başındaydı.',['','Kuzey Denizi’ne kıyısı vardı, ama abluka altındaydı.','Avusturya sonuna kadar yanında kaldı.'])),tag='Yap')

# ───────── 3
siper=D('siper','Siperde bir gün',11,
 dict(t='dokun',h='Yeraltı evi',a=dict(s=ob('bdssiper',240,145)),
  yer=dict(basamak=[278,170,'ateş basamağı'],tahta=[210,232,'tahta zemin'],oyuk=[125,205,'yan oyuk'],kum=[318,100,'kum torbaları'],tel=[420,112,'dikenli tel']),d=[
  dict(b='İki metre derindesin; nöbette **dışarıyı** nasıl göreceksin?',hedef='basamak',ok='**Ateş basamağı**. Şafakta ve alacakaranlıkta herkes orada, süngü takılı bekler: baskın o saatlerde gelir.',yan=dict(kum='Oraya çıkarsan başın görünür. Keskin nişancı tam onu bekliyor.')),
  dict(b='Ayakların haftalardır suda. Deri morarıyor, kokuyor, doktor kesmekten söz ediyor. Siperde bunu azaltan şey?',hedef='tahta',ok='**Tahta ızgara**, kuru çorap ve ayağı balina yağıyla ovmak. “Siper ayağı” binlerce askeri sakat bıraktı; subay her gün ayak denetledi.',yan=dict(oyuk='Orası kuru ama nöbette değil, uykuda.')),
  dict(b='Topçu ateşi başladı. Yer sarsılıyor. En az **ne kadar** sürer, bilmiyorsun.',hedef='oyuk',ok='**Yan oyuk**. Mermi doğrudan gelmezse kurtarır. Altı gün, bir milyon mermi: sağ çıkanların bir kısmı titremeyi, konuşamamayı yıllarca üstünden atamadı. Adı sonradan kondu: **savaş travması**.',yan=dict(basamak='Baş yukarıda bekleme.')),
  dict(b='Gece görevi: elli metre ileri, sessizce, **makasla**.',hedef='tel',ok='**Dikenli tel**. Top mermisi onu kesmez, havaya kaldırıp daha da karıştırır. Somme sabahı askerler bunu öğrenecekti.',yan=dict(tahta='İçeriyi değil, ileriyi düşün.'))],
  ex='Siper düz kazılmaz, **zikzak** kazılır: içine giren bir mermi ya da bir asker bütün hattı boydan boya vuramasın diye.'),
 B('kartlar','Gün nasıl geçer?',
  F('Nöbetin çoğu **beklemekti**: çamur taşımak, tel onarmak, bit ayıklamak, uyumaya çalışmak. Sekiz on gün önde, sonra geride dinlenme. Bu karede biri nöbette, ötekiler ölü değil, uyuyor.','siper','Beklemek','zamanın onda dokuzu'),
  ZZ('Yemek','Konserve et, taş gibi peksimet, çay. Su petrol bidonunda taşındığı için benzin kokardı. Sıcak yemek, taşıyıcı vurulmazsa **akşam** gelirdi.',i='benzin kokulu çay',**CAM,a=ob('kutu',150,210,w=70,h=50,t='SU',c='#6b7050',tc='#fff'),b=ob('kutu',270,220,w=80,h=30,t='peksimet',c='#e0c48f',z1=14),c=ob('kutu',380,215,w=50,h=40,t='et',c='#9aa2ac')),
  ZZ('Fareler ve bitler','Fareler kedi kadar olur, uyuyanın cebinden ekmek çalardı. **Bit** daha tehlikeliydi: beş gün ateşle yatıran siper hummasını taşırdı. Doğuda ve Anadolu’da ise tifüsü: kurşundan çok öldürdü.',i='asıl düşman',**CAM,a=yazi(240,140,'bit → humma, tifüs',26,K)),
  ZZ('Mektup','Batı cephesine haftada **on iki milyon** mektup gelirdi. Subay okur, yer adını karalardı. Asker de çoğu şeyi yazmazdı: “iyiyim, ayaklarım kuru.”',i='sansürlü',b=ob('belge',240,140,w=200,h=170,t='iyiyim,\nayaklarım kuru',z1=17))),
 A('24 Aralık 1914',
  T('Flandre, ilk savaş Noeli. Alman siperlerinde **mumlar** yanıyor, biri şarkı söylüyor. Karşıdan alkış. Sabah birkaç kişi elleri havada ortaya çıkıyor.',**dict(GECE),**{f'm{i}':ob('daire',290+i*34,170,w=5,c='#ffd257') for i in range(6)},a=er(110,238,yuz='saskin'),b=ob('balon',150,70,t='Şarkı mı o?')),
  T('Yüz bin kadar asker o gün **ateş kesti**: ölülerini gömdüler, düğme ve sigara değiştiler, top oynadıklarını yazanlar var. Komutanlar öfkelendi, ertesi yıl yasakladı. Bir daha bu ölçüde olmadı.',yeni=1,**KAR,a=er(150,236),b=er(330,236,c='#7a7f72'),c=ob('daire',240,226,w=9,c='#6a4a2a'))),
 karar('Gaz!',
  dict(z='22 Nisan 1915, Ypres',b='Karşı siperden **sarı yeşil** bir bulut, yere yapışık, rüzgârla geliyor. Çamaşır suyu gibi kokuyor. Maskeniz yok; daha icat edilmedi.',a=dict(**CAM,a=er(130,238,yuz='saskin',t='sen'),b=ob('kutu',380,205,w=230,h=80,t='',c='#c9cf6a',cc='#c9cf6a')),
   o=[['Bezi ıslatıp ağzıma bağlar, siperin üst basamağına çıkarım','Klor suda çözünür ve havadan **ağırdır**: dibe çöker. Yanıyorsun ama nefes alıyorsun.'],['Siperin en dibine, yere yatarım','Klor **oraya** dolar. O gün binlerce kişi böyle öldü.']]),
  dict(z='1917',b='Yeni bir gaz: neredeyse kokusuz. Saatler sonra deride kabarcık, gözde körlük. Maskeyi taktın. Yetti mi?',a=dict(b=dict(c='#cbb48a',cc='#cbb48a')),
   o=[['Giysimi çıkarır, sabunla yıkanırım','**Hardal gazı** deriden işler, giyside günlerce kalır. Maske yalnız ciğeri korur.','son','Doğru refleks'],['Yetti, maske var','Akşam sırtın ve koltuk altların su topladı.','son','Yarım koruma']]),
  ex='Gaz, ölenlerin yüzde birini öldürdü ama **korkunun** adı oldu. 1925’te kullanılması yasaklandı.'),
 A('Yüzsüz askerler',
  F('Uçaktan çekilmiş bir gaz saldırısı: silindirler açılmış, rüzgâr doğru. Rüzgâr **dönerse** bulut geri gelirdi; birkaç kez geldi. O yüzden sonra gaz, mermiyle atıldı.','gaz'),
  F('1916, Somme. Makineli tüfekçiler ilk maskelerle: kimyaya batırılmış, iki camlı bir **bez torba**. Bir saat sonra camlar buğulanır, nefes yetmez. Bir asker artık karşısındakinin yüzünü göremiyordu.','ates')),tag='Yap')

# ───────── 4
osmgir=D('osmgir','İki gemi, bir imza',11,
 A('Yalnız kalan devlet',
  M('1914 yazında Osmanlı iki yıl önce **Balkanları** kaybetmişti: ordu yorgun, hazine borçlu, donanma eski. Rusya boğazları istiyordu. İstanbul önce Britanya’ya, sonra Fransa’ya ittifak önerdi; ikisi de geri çevirdi.',40,33,3300,bolge='osmt rus gbr fra',goster='istanbul'),
  F('Savunma Bakanı **Enver Paşa**, 32 yaşında, Almanya hayranı. 2 Ağustos 1914’te Almanya ile **gizli** bir ittifak imzalandı. Kabinenin çoğu günler sonra öğrendi.','enver')),
 B('zaman','Parası ödenmiş gemiler',
  ZZ('Halkın gemileri','Osmanlı, İngiliz tezgâhlarına iki dev zırhlı ısmarlamıştı: **Sultan Osman** ve **Reşadiye**. Parası, maaş kesintileri ve bağış makbuzlarıyla toplandı; kadınlar saçını satıp verdi.',**derin(170),g=ob('bdsgemi',240,170,duman=0)),
  ZZ('1 Ağustos','Gemileri teslim almaya beş yüz Osmanlı denizcisi gelmişti. Savaş kapıdaydı; İngiliz askerleri gemilere çıkıp **el koydu**. İstanbul’da öfke patladı.',**derin(170),g=ob('bdsgemi',240,170,duman=0),x=ob('carpi',240,140,w=50)),
  F('10 Ağustos: Akdeniz’de İngilizlerden kaçan iki Alman gemisi, **Goeben** ve Breslau, Çanakkale’den içeri alındı. Tarafsız ülkenin bunu yapması yasaktı. Çözüm: “satın aldık.” Mürettebata fes giydirildi. Yeni adları **Yavuz** ve Midilli.','yavuz','10 Ağustos'),
  M('29 Ekim: Osmanlı bayrağı taşıyan filo, Alman amiral Souchon’un komutasında **Karadeniz’e** çıktı, Odessa ve Sivastopol’u topa tuttu. Emir Enver’dendi; bakanların çoğu sabah gazeteden öğrendi.',44.5,32,1300,t='29 Ekim',bolge='osmt rus',goster='istanbul',oklar='29.2,41.3 30.0,43.6 30.8,46.0:#a3231b:6|29.4,41.3 31.5,42.8 33.4,44.4:#a3231b:6',yaz='Odessa@30.7,46.9|Sivastopol@34.6,45.1'),
  ZZ('Kasım','Rusya, Britanya ve Fransa savaş ilan etti. Birkaç bakan istifa etti. Padişah **cihat** çağrısı yaptı; sömürgelerdeki milyonlarca Müslümanın ayaklanması umuluyordu. Beklenen olmadı.',**ODA,a=fes(150,c='#5a2f3a',t='sadrazam',yuz='uzgun'),b=ob('gazete',330,150,s=1.6))),
 kk('Bir Osmanlı bakanı','Sabah gazeteyi açtın',
  dict(z='30 Ekim 1914',b='Donanma senden habersiz Rusya’yı bombalamış. Rusya’nın cevabını bekliyorsun. Barıştan yanasın.',a=dict(**ODA,a=fes(120,c='#3a4a6a',t='sen',yuz='saskin'),g=ob('gazete',320,140,s=1.8)),
   o=[['Rusya’dan özür dileyip Alman gemilerini göndermeyi öneririm','Sadrazam Said Halim de bunu istedi. Rusya şart koştu: **bütün** Almanlar gitsin. Ama başkenti Yavuz’un topları görüyordu.'],['Oldu bir kere, savaşalım derim','Kabinede bu sesin sahibi azdı ama **orduyu** elinde tutuyordu.']]),
  dict(z='2 Kasım',b='Rusya savaş ilan etti. İstifa edebilirsin; yerine Enver’e yakın biri gelecek.',a=dict(g=None),
   o=[['İstifa ederim','Dört bakan öyle yaptı. Sonra **sorumlu** değildiler, ama masada da değildiler.','son','Kapı kapandı'],['Kalır, içeriden frenlemeye çalışırım','Sadrazam kaldı; savaş boyunca her önemli karar yine başka odada verildi.','son','Fren tutmadı']]),
  ex='Osmanlı’nın tarafsız kalıp kalamayacağı hâlâ **tartışılır**. Savaşa giriş biçimi ise tartışmasız: bir avuç insanın kararı, 20 milyon kişinin hayatı.'),
 tani('Hesap',
  q3('Almanya için Osmanlı’nın **ordusundan** daha değerli olan neydi?',dict(m=dict(M('',42,30,2600,bolge='osmt rus',goster='istanbul canakkale',oklar='22.5,37.5 25.5,39.8 28.8,41.0 32,43.5 34,45.5:#2f5a8a:6')['a']['m'])),['Boğazların Rusya’ya kapanması','Anadolu’nun buğdayı','Yemen’deki limanlar'],'Rusya buğdayını satıp silahını bu yoldan alıyordu: dış ticaretinin **yarısından çoğu**. Kapı kapanınca Rus askeri mermisiz kaldı. İtilaf’ın kapıyı kırmaya gelmesi an meselesiydi.',['','Buğday Osmanlı’ya bile yetmeyecekti.','Çok uzak ve abluka altında.']),
  q3('Britanya 1914’te kendi parasıyla yapılmış iki Osmanlı gemisine el koydu. Askerî olarak **mantıklıydı**; siyasi bedeli ne oldu?',dict(**derin(170),g=ob('bdsgemi',240,170,duman=0,t='')),['Kararsız halkı karşı tarafa itti','Bedeli olmadı','Osmanlı donanması güçlendi'],'İki gemi kazandılar, iki gemi ve bir **boğaz** kaybettiler. Bağış makbuzu hâlâ sandıkta duruyordu.',['','Dokuz ay sonra Gelibolu’da ödediler.','Yerine Alman gemileri geldi ama bu İngiltere’nin kârı değil.'])),tag='Öğren')

# ───────── 5
sarikamis=D('sarikamis','Sarıkamış, eksi yirmi',9,
 A('Haritada kolay görünen',
  M('Aralık 1914. Enver Paşa bizzat 3. Ordu’nun başında. Plan: iki kolordu dağların **arkasından** dolanıp Sarıkamış’ı alacak, Rus ordusu Tannenberg’deki gibi kuşatılacak.',40.4,42.2,330,bolge='osmt',boya='TRKA:#7f9bb8',goster='erzurum sarikamis',oklar='41.7,40.2 41.9,40.65 42.35,40.6 42.55,40.4:#a3231b:7',yaz='Allahuekber Dağları@42.5,40.72|cephe@42.05,40.05'),
  T('Haritada olmayanlar: yükseklik **3.000 metre**, yol yok, gece eksi yirmi beş. Bir kısmının ayağında **çarık** vardı. Kışlık malzemeyi taşıyan gemiler Karadeniz’de batırılmıştı.',yeni=1,**KAR,a=fes(120,232,c='#b9a878',yuz='uzgun'),b=fes(240,232,c='#b9a878',yuz='uzgun'),c=fes(360,232,c='#b9a878',yuz='uzgun'),d=yazi(240,70,'−25 °C',36,MV))),
 kk('Bir tümen komutanı','Emir geldi',
  dict(z='24 Aralık, akşam',b='Askerin iki gündür sıcak yemek yemedi. Emir: “Bu gece Allahuekber’i **aşacaksınız**.” Tipi başlıyor. Köyde ahırlar var, yarın hava açabilir.',a=dict(**KAR,a=fes(130,232,c='#7a6a45',t='sen'),b=ob('ev',340,232,s=1.3)),
   o=[['Emri uygular, geceleyin yola çıkarım','Gerçekte tümenler yürüdü. On dört saat. Oturan **bir daha kalkmadı**. Sabah tümenden bir alay kaldı.'],['Askeri ahırlara sokar, gecikmeyi üstlenirim','Tarihte böyle yapan az oldu; gecikenler azarlandı, görevden alındı. Askerin **yaşardı**, baskın ise gecikirdi.']]),
  dict(z='Dağın öbür yanı',b='Sarıkamış’ı görüyorsun. Ruslar az. Elinde bin kişi kaldı, çoğunun parmakları donmuş; tüfeğin mekanizması buz tutmuş.',a=dict(b=None,c=yazi(330,120,'1.000 / 10.000',28,K)),
   o=[['Hemen saldırırım','Kasabaya giren küçük birlikler oldu, tutunamadı. Rus takviyesi **trenle** geldi.','son','Kapıdan döndü'],['Geriden gelenleri beklerim','Geriden gelen olmadı. Bekleyen birlik geceyi açıkta geçirdi.','son','Kimse gelmedi']]),
  ex='Harekât iki haftada bitti. Kayıp sayısı tartışmalı: tahminler çoğunlukla **60 bin ile 90 bin** arasında; önemli bölümü donarak ve tifüsten öldü. “Hepsi tek gecede dondu” sözü ise doğru değil.'),
 A('Sonrası',
  T('3. Ordu’nun çöküşü Doğu Anadolu’yu açık bıraktı. Hayatta kalanlarla gelen **tifüs** ordudan köylere yayıldı; doktorların bile yarısı öldü. Ruslar 1916’da Erzurum’u ve Trabzon’u aldı.',**KAR,a=ob('belge',240,130,w=190,h=150,t='tifüs',z1=30)),
  T('Bir komutan planı **haritaya** bakarak yapar. İyisi yola, havaya, ayakkabıya da bakar. Napolyon’un, sonra Hitler’in Rusya’da öğrendiği şey: kış, tarafsız bir ordudur; **hazırlıksız** olana saldırır.',yeni=1,a=kt(125,130,'plan',170,90,'#dfe6f2',z1=28),b=kt(355,130,'yol, hava,\nayakkabı',170,90,'#fff1cc',z1=24))),
 tani('Nerede kırıldı?',
  q3('Aynı plan **mayısta** yapılsaydı en büyük engel ortadan kalkar mıydı?',dict(**KIR,a=fes(150,236),b=fes(300,236)),['Soğuk evet, ikmal hayır','Evet, kesin bir zafer olurdu','Hayır, hiçbir şey değişmezdi'],'Binlerce hayat kurtulurdu. Ama yine **tek patikadan** yürüyen, topunu geride bırakan bir ordu olurdu. Kış felaketi büyüttü, tek başına yaratmadı.',['','Rusların demiryolu vardı, Osmanlı’nın en yakın rayı 900 kilometre gerideydi.','Ölenlerin çoğunu soğuk ve hastalık aldı.']),
  q3('Haber İstanbul’a **sansürlü** geldi: gazeteler sustu. Aileler gerçeği ne zaman öğrendi?',dict(**ODA,g=ob('gazete',240,140,s=2)),['Çoğu yıllar sonra','Ertesi hafta, gazetelerden','Hiçbir zaman gizlenmedi'],'Osmanlı’da da, Britanya’da da kötü haber saklandı. Türkülerde kaldı. Bugün her ocakta binlerce kişi o yolu **anma yürüyüşüyle** aşıyor.',['','Resmî açıklama “başarı”ydı.','Sansür buyruğu belgelidir.'])),tag='Öğren')

# ───────── 6 · Boğaz
B1=lambda **k:gh('bogaz',**k)
bogaz=D('bogaz','Bir kapının anahtarı',10,
 A('Neden Çanakkale?',
  M('Batıda siper kilitlenmişti. Britanya’nın Donanma Bakanı’nın bir fikri vardı: savaş gemileri **Boğaz’dan** geçsin, İstanbul’u topa tutsun. Osmanlı düşer, Rusya’ya silah yolu açılır, Balkanlar bize katılır.',41,28,2200,bolge='osmt rus',goster='istanbul canakkale',oklar='23.0,37.6 25.2,39.4 26.6,40.3 28.4,40.85:#2f5a8a:7|29.3,41.4 32,43.6 34.5,45.2:#2f5a8a:5'),
  F('Bakan 40 yaşındaki **Winston Churchill**. “Eski gemilerle, asker çıkarmadan” dedi. Amiraller çekingendi ama hayır demedi. Bu iş onu koltuğundan edecek, yirmi beş yıl sonra ise Hitler’e karşı başbakan olacaktı.','churchill'),
  T('Boğaz 60 kilometre uzun; en dar yeri, Çanakkale ile Kilitbahir arası, **1.250 metre**. Yukarıdan bak: gemiler sağdaki geniş koyda manevra yapabilir, ileride ise tek sıra olmak zorunda.',yeni=1,**B1(**nk('bogaz','canak','Çanakkale',50,22),**nk('bogaz','kilit','Kilitbahir',-52,16),**nk('bogaz','seddul','Seddülbahir',50,-14),**nk('bogaz','kepez','Kepez',28,14),t9=yazi(PG('bogaz',40.052,26.318)[0],PG('bogaz',40.052,26.318)[1],'geniş koy',16,'#1d3550')))),
 B('kartlar','Kapıyı ne tutuyordu?',
  ZZ('Mayın','Suyun birkaç metre altında, zincirle dibe bağlı, dokununca patlayan toplar. Boğaz’a **on sıra**, dört yüze yakın. Rusların Karadeniz’e bıraktıkları bile toplanıp kullanıldı.',i='asıl engel',**derin(70),h=ob('bdshat',240,130,n=5,dip=100)),
  ZZ('Tabyalar','Kıyıdaki kalın duvarlı toplar. Çoğu eskiydi, ağır mermi **azdı**: bazılarında top başına otuz atım. O yüzden yalnız yakına gelene ateş edildi.',i='taş ve eski top',**KIR,a=ob('kutu',150,215,w=150,h=50,t='',c='#a89a7a'),b=ob('cizgi',160,196,x2=300,y2=150,c='#3a3f48',w=14)),
  ZZ('Gezgin obüsler','Tepelerin **arkasına** saklanan, atı arabaya koşulup yer değiştiren toplar. Zırhlıyı batıramazlar; ama tarama gemilerini kovarlar.',i='görünmeyenler',**KIR,a=ob('kutu',110,200,w=220,h=90,t='',c='#8fa36a',cc='#8fa36a'),b=ob('daire',330,222,w=16,c='#5a4630'),c=ob('cizgi',330,220,x2=300,y2=176,c='#3a3f48',w=9)),
  ZZ('Projektörler','Gece mayın toplamaya gelen küçük gemileri **ışıkla** yakalayıp ateşe tutmak. Tarayıcılar balıkçıydı; barışta uskumru avlarlardı.',i='gece nöbeti',**GECE,a=ob('daire',90,220,w=12,c='#ffe9a8'),b=ob('cizgi',90,220,x2=420,y2=140,c='#ffe9a8',w=20),g=ob('bdsgemi',390,160,s=0.35,duman=0)),b='Dördü **birbirini** korur: zırhlı topu susturur ama mayından geçemez, mayını toplayan gemi ise toptan geçemez.'),
 tani('Kilit mantığı',
  q3('Amiral “önce mayınları temizleyelim” diyor. Neden **bir türlü** temizlenemiyor?',B1(**nk('bogaz','kepez','Kepez',28,14)),['Toplar tarayıcıyı kovuyor','Mayınlar çok derine bırakılmış','Tarama ipi yok'],'Mayın topu korur, top mayını korur. Zinciri bir yerden kırmak için ya toplar **karadan** alınacaktı ya da hepsi birden, aynı gün, zırhlılarla susturulacaktı.',['','Geminin karnına değecek derinlikte.','Balıkçılar bu işi biliyordu.']),
  q3('Şubatın 19’unda dış tabyalar topa tutuldu ve sustu. Savunma için bu **kötü** bir haber miydi?',B1(**nk('bogaz','seddul','sustu',46,-14),**nk('bogaz','kum','sustu',46,-6)),['Kısmen: asıl hat içerideydi','Evet, savaş o gün bitti sayılır','Hayır, tabyalar hiç zarar görmedi'],'Karşı tarafın niyeti belli oldu: bir ay boyunca **uyarı** almış oldular. İçerideki hatlar güçlendi, obüsler geldi. Baskın, baskın olmaktan çıktı.',['','Boğaz daha 50 kilometre uzundu.','Dıştakiler yıkıldı.'])),tag='Öğren')

# ───────── 7 · 18 Mart
_yol=[[(40.010,26.155),(40.028,26.205),(40.050,26.255),(40.076,26.297),(40.090,26.318),(40.083,26.336),(40.064,26.338),(40.047,26.3265),(40.036,26.305),(40.022,26.268),(40.008,26.215),(39.998,26.155)]]
def _yollar():
  R=[]
  for i in range(6):
    d=(i%3-1)*0.0035;e=(i//3)*0.004;R.append([list(PG('bogaz',la+(d if k<4 else d*0.6)+(-e if k in(3,4,5) else 0),lo+(-e if k in(3,4,5) else 0)+(d*0.6 if k>4 else 0))) for k,(la,lo) in enumerate(_yol[0])])
  return R
mart18=D('mart18','18 Mart',12,
 A('Bir gözlemcinin defteri',
  T('Şubat sonundan beri İtilaf gemileri her gün giriyor, tabyaları dövüyor, sonra **aynı koyda** sağa dönüp çıkıyor. Kıyıdaki Binbaşı Nazmi Bey bunu not ediyor. Koyun adı **Erenköy**, öteki adı Karanlık Liman.',**B1(o1=ob('cizgi',*PG('bogaz',40.02,26.19),x2=PG('bogaz',40.088,26.315)[0],y2=PG('bogaz',40.088,26.315)[1],c='#c8372d',w=4),o2=yl('bogaz',(40.088,26.322),(40.02,26.265),c='#c8372d',w=4),t=yazi(PG('bogaz',40.046,26.352)[0]+20,PG('bogaz',40.046,26.352)[1],'Erenköy koyu',16,'#1d1d22'))),
  F('Elde kalan son **26 mayın**. 8 Mart gecesi, sis ve yağmur. Küçük mayın gemisi **Nusret** ışıksız yola çıkıyor. Kaptanı Yüzbaşı Hakkı kalp hastasıydı; kısa süre sonra öldü. Geminin kendisi bugün Tarsus’ta.','nusret')),
 dict(t='bdsmayin',h='Yirmi altı mayın',b='Sıra sende. Önce gemileri izle, sonra hattı bırak.',yol=_yollar(),tara=[list(PG('bogaz',la,lo)) for la,lo in [(40.020,26.170),(40.046,26.235),(40.075,26.285),(40.095,26.325),(40.112,26.352)]],gen=20,ty=[PG('bogaz',40.079,26.262)[0]-26,PG('bogaz',40.079,26.262)[1]-20],
  eski=[[list(PG('bogaz',a,b)),list(PG('bogaz',c,d))] for a,b,c,d in [(40.100,26.333,40.091,26.357),(40.107,26.342,40.099,26.366),(40.116,26.352,40.108,26.380),(40.125,26.364,40.118,26.392)]],et=[PG('bogaz',40.128,26.318)[0]-8,PG('bogaz',40.128,26.318)[1]],ad=[['Çanakkale',PG('bogaz',40.150,26.42)[0],PG('bogaz',40.150,26.42)[1]+6],['Seddülbahir',PG('bogaz',40.057,26.193)[0]+8,PG('bogaz',40.057,26.193)[1]]],dik=-45,par=52,coz=list(PG('bogaz',40.050,26.3265)),
  ex='Nusret hattı boğaza dik değil, **kıyıya paralel** döşedi: tarayıcıların bakmadığı yere, gemilerin döndüğü yere. On gün boyunca kimse fark etmedi. Bir deniz uçağı gördü sandı, raporu ciddiye alınmadı.'),
 B('zaman','O gün',
  ZZ('11.15','On sekiz büyük zırhlı, üç sıra hâlinde giriyor. Dünyanın gördüğü en büyük bombardımanlardan biri. Tabyalar toz içinde; telefon telleri kopuk.',**derin(170),a=ob('bdsgemi',120,172,s=0.6),b=ob('bdsgemi',270,176,s=0.75),c=ob('bdsgemi',410,170,s=0.5)),
  F('13.58: Fransız **Bouvet** geri dönüyor. Bir patlama, sonra bir daha. İki dakika içinde alabora. 640 denizci içeride. Komutanlar bunu top mermisi sandı; kimse o koydan kuşkulanmadı.','bouvet','13.58'),
  ZZ('16.00','Aynı koyda **Inflexible**, sonra **Irresistible** mayına çarpıyor. Yardıma giden **Ocean** da. Amiral gemileri geri çekiyor: üç zırhlı battı, üçü ağır yaralı.',**derin(150),g=ob('bdsgemi',240,170,yat=0.35,t='',c='#5b626c'),h=ob('bdshat',330,230,n=3,dip=60,g=44)),
  F('Rumeli Mecidiye Tabyası’nda vinç kırıldı. **Seyit Onbaşı** 200 kiloyu aşan mermiyi sırtında taşıdı; Ocean’ı dümeninden vurduğu anlatılır. Bu fotoğraf sonradan, **tahta** mermiyle çekildi: “aynı ağırlığı bir daha kaldıramadım” demiş.','seyit','Akşamüstü')),
 tani('Ertesi sabah',
  q3('19 Mart. İtilaf’ın daha çok gemisi var; Osmanlı tabyalarında ağır mermi **bitmek üzere**. Neden bir daha denemediler?',dict(**derin(170),g=ob('bdsgemi',240,170)),['Merminin azaldığını bilmiyorlardı','Zırhlıların kömürü bitti sandılar','Churchill vazgeçti'],'Mayınlar da duruyordu. Bir savaşta karşı tarafın **ne kadar yorgun** olduğunu göremezsin. Savunma komutanı Cevat Paşa’nın raporu bugün elimizde; amiralin elinde yoktu.',['','Limni’de depoları doluydu.','Churchill ısrar etti; sahadaki amiral istemedi.']),
  q3('Bir küçük gemi, 26 mayın ve bir **gözlem defteri** üç zırhlı batırdı. En değerlisi hangisiydi?',dict(a=kt(125,130,'26 mayın',170,90,'#dfe6f2',z1=26),b=kt(355,130,'defter',170,90,'#fff1cc',z1=26)),['Defter','Mayınların patlama gücü','Geminin hızı'],'Nerede döndüklerini o söyledi. Dört yüz mayın hiçbir gemiyi batırmamıştı. Yirmi altısı **doğru yerde** olduğu için batırdı.',['','Aynı mayınlardan içeride yüzlercesi vardı.','Nusret saatte 15 deniz mili ancak yapardı.'])),tag='Yap')
