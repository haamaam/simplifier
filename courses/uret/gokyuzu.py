from kur import *
import gokyuzu_ek as EK
_E=os.path.dirname(os.path.abspath(__file__))+'/gokyuzu.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku('gokyuzu')).items() for i,s in enumerate(ss) if s['t'] in('phase','season','eclipse')},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
W='#ffffff';SR='#ffd98a';AC='#b9c7e6';KR='#ff9a8a'
def eski(k,**q): return dict(E[k],**q)
U=ob('uzay',240,145,z=-9)
def Y(x,y,t,z=17,c=W,**k): return yazi(x,y,t,z,c,**k)
def gk(t,az,alt,fov=80,**k): return ob('gokkare',240,145,n=t,az=az,alt=alt,fov=fov,z=-8,**k)
def ay(x,y,gun,**k): return ob('ay',x,y,gun=gun,tc=W,**k)
def G(h,b,zaman,az,alt,hedef=None,**k):
  r=dict(t='gok',h=h,b=b,zmn=zaman,az=az,alt=alt,**k)
  if hedef:r['hedef']=hedef
  return r

ayd=D('ay','Ay neden değişir?',9,
 A('Ay hep yarı aydınlık',
  T('Bu gece Ay hilal, haftaya yarım, sonra yuvarlak. Ay küçülüp büyümüyor; yalnız **aydınlık yarısını** farklı yandan görüyorsun.',fon=U,a=ay(90,130,3.5,w=42,t='hilal'),b=ay(240,130,7.4,w=42,t='yarım'),c=ay(390,130,14.8,w=42,t='dolunay')),
  T('Güneş, Ay’ın hep **bir yarısını** aydınlatır, tıpkı lambanın önündeki portakal gibi. Öteki yarısı karanlıktır.',yeni=1,fon=U,o=ok(30,145,150,145,'güneş ışığı',c=SR),m=ob('kure',260,145,w=56,c='#d8d2bd',kara=0,golge=1)),
  T('Ay **Güneş tarafındaysa** aydınlık yüzü öbür yana bakar: göremeyiz, **yeni ay**. Bizim **arkamızdaysa** aydınlık yüzü tam karşımızdadır: **dolunay**.',yeni=1,fon=U,o=ok(20,60,110,60,'güneş',c=SR),d=ob('kure',250,150,w=26,t='Dünya',tc=W),y=ob('kure',130,150,w=15,c='#d8d2bd',kara=0,golge=1,t='yeni ay',tc=AC),z=ob('kure',390,150,w=15,c='#d8d2bd',kara=0,golge=1,t='dolunay',tc=SR)),
  T('Bir tur **29,5 gün** sürer. Türkiye’den bakınca: **sağı** aydınlıksa Ay **büyüyor**, **solu** aydınlıksa küçülüyor.',yeni=1,fon=U,a=ay(140,130,5,w=52,t='büyüyor'),b=ay(340,130,24,w=52,t='küçülüyor')),
  T('Bir turdaki sekiz görünüşün adı var. **Dördün**, turun dörtte biri demek. Dolunaydan önceki ve sonraki şişkin hâlin adı **şişkin ay**.',yeni=1,fon=U,**{f'e{i}':ay(66+(i%4)*116,78+(i//4)*128,q[0],w=28,t=q[1],z1=14) for i,q in enumerate([(0.3,'yeni ay'),(3.5,'hilal'),(7.4,'ilk dördün'),(11,'şişkin ay'),(14.8,'dolunay'),(18.5,'şişkin ay'),(22.1,'son dördün'),(26,'hilal')])})),
 eski('evre3',h='Sağ yarısı aydınlık',b='Sürgü Ay’ı yörüngesinde döndürür: solda yukarıdan görünüş, sağda Dünya’dan gördüğün. Sağ yarısı aydınlık olan evreyi bul; **kaçıncı güne** geldiğine de bak.'),
 S('Pazartesi akşamı incecik, sağı aydınlık bir hilal gördün. Ay ışığında yürümek istiyorsun; gece en aydınlık ne zaman olur?',['Yaklaşık 12 gün sonra','Ertesi gece','Yaklaşık 20 gün sonra','Aynı hafta sonu'],'Hilal 2–3 günlük, dolunay 15. günde: arada **12 gün** dolayı var. Sağı aydınlık olduğu için büyümekte olduğunu biliyorsun.'),
 A('Küçük bir sır: karanlık taraf',
  T('İnce hilalde Ay’ın geri kalanı da **soluk** görünür. O ışık Güneş’ten değil, **bizden** gider: Dünya’nın parlaklığı Ay’a vurup geri döner.',fon=U,a=ay(170,140,3,w=70),d=ob('kure',400,220,w=30),o=ok(370,200,262,160,c='#8fc0ff',dash=1)),
  T('Ufuktaki dev Ay ise bir **göz yanılgısı**. Kolunu uzatıp serçe parmağınla kapat: tepedeyken de aynı boydadır, parmağın ikisini de örter.',yeni=1,fon=U,a=ay(120,190,14.8,w=26,t='ufukta'),b=ay(360,70,14.8,w=26,t='tepede'),t=Y(240,150,'aynı boy',22,SR))))

saat=D('dogus','Ay ne zaman, nerede?',9,
 A('Dolunay ile Güneş nöbet değişir',
  T('Dolunayda Ay, Güneş’in **tam karşısında**. Güneş batarken Ay doğudan **doğar**, bütün gece kalır, sabah batar.',s=gk('2026-12-23T18:10',62,20,90)),
  T('Ay her gün yaklaşık **50 dakika geç** doğar. Dolunaydan bir hafta sonra gece yarısı doğar: sabah işe giderken gördüğün **yarım Ay** odur.',yeni=1,fon=U,a=ay(80,130,14.8,w=34,t='akşam 6’da doğar',z1=13),b=ay(240,130,18.5,w=34,t='akşam 9’da',z1=13),c=ay(400,130,22.1,w=34,t='gece yarısı',z1=13)),
  T('Yeni aydan sonraki ince hilal ise Güneş’in **hemen arkasındadır**: gün batınca batıda alçakta görünür, bir iki saatte batar.',yeni=1,s=gk('2027-03-10T19:35',262,22,80))),
 eski('dogus1',h='Gece yarısı doğan Ay',b='Saat gece yarısı; Ay **şimdi** ufuktan çıkıyor. Hangi evrede? Sürgüyü çevir, şemadaki doğuş saatine bak.'),
 eski('dogus2',h='İftardan hemen sonra',b='Güneş yeni battı. Batıda, alçakta bir Ay var. Onu o yere yakışan evreye getir.'),
 S('Bir romanda şöyle yazıyor: “Gece yarısıydı. Batı ufkunda ince bir hilal parlıyordu.” Bir gökbilimci bu cümleye ne der?',['Olmaz: ince hilal gece yarısı ufkun altındadır','Olur: hilal bütün gece gökyüzünde kalır','Olur ama yalnız yaz gecelerinde','Olmaz: hilal hep doğu ufkunda görünür'],'İnce hilal Güneş’e yakındır. Akşamki hilal Güneş’ten kısa süre sonra **batar**, sabahki ise şafaktan kısa süre önce doğar.'),
 G('Dolunay gecesi',"**23 Aralık 2026** akşamı. Güneş yarım saat önce battı. Ay’ı bul: hangi yöne bakman gerektiğini biliyorsun.",'2026-12-23T18:10',200,28,'ay',ip='Dolunayda Ay, batan Güneş’in tam karşısındadır.',ex='Güneş güneybatıda battı, Ay kuzeydoğudan doğdu. Kışın dolunay çok **yükseğe** çıkar: Güneş’in yazın gittiği yoldan gider.'),tag='Yap')

mevsim=D('mevsim','Güneşin yolu',10,
 A('Yaz neden sıcak?',
  T('Dünya Güneş’e en yakın **ocak** başında gelir. Yani yazın sebebi yakınlık **değil**.',fon=U,g=ob('daire',240,145,w=34,c='#ffc93c'),d=ob('kure',140,145,w=16,t='ocak: yakın',tc=W),e=ob('kure',410,145,w=16,t='temmuz: uzak',tc=W)),
  T('Sebep **eğiklik**. Dünya’nın ekseni 23,4 derece yatık. Haziranda bizim yarımız Güneş’e doğru **eğilir**.',yeni=1,fon=U,g=ob('daire',70,145,w=38,c='#ffc93c'),o=ok(120,145,250,145,c=SR),d=ob('kure',340,145,w=52,eksen=1,r=-23)),
  T('İki sonucu var: Güneş **daha dik** gelir, aynı ışık daha küçük yere düşer. Ve gündüz **uzar**. İkisi birleşince yaz olur.',yeni=1,fon=ob('fon',240,145,z=-9,c='#dcebf7'),z=dict(k='zemin',x=240,y=235,z=-5,c='#a9c78a'),a=ok(80,40,110,228,c='#e08a00',w=9),b=ok(260,150,430,228,c='#e0b060',w=9),t=yazi(110,30,'yaz: dik',18),u=yazi(300,130,'kış: yatık',18))),
 eski('neden1',h='İstanbul’da en uzun gün',b='Tarihi değiştir, **gündüzün en uzun** olduğu günü bul. Sağda Güneş’in öğlen yüksekliği görünüyor; ikisinin birlikte değişmesine bak.'),
 eski('kutup0',h='Batmayan Güneş',b='21 Haziran. Kuzeye git ve Güneş’in **hiç batmadığı** ilk yeri bul.'),
 A('Gölge bir saattir',
  T('Güneş 45 derecedeyse gölgen **boyun kadardır**. Daha kısaysa Güneş yüksek, daha uzunsa alçak.',fon=ob('fon',240,145,z=-9,c='#dcebf7'),z=dict(k='zemin',x=240,y=235,z=-5,c='#a9c78a'),k=kisi(200,235),g=ob('cizgi',200,240,x2=337,y2=240,c='#5a6a4a',w=10),o=ok(70,50,170,150,c='#e08a00',w=6),t=yazi(400,215,'gölge = boy',18)),
  T('Güneş öğlen **güneydedir**, yani gölgen **kuzeyi** gösterir. Pusulan yoksa öğlen gölgene bak. Türkiye’de öğlen saat **13** dolayıdır.',t=dict(t='kuzey →'))),
 S('Balkonuna domates dikeceksin, günde altı saat güneş istiyor. Dört dairen seçenek: balkonu hangi yöne bakanı tutarsın?',['Güney: güneş gün boyu o yanda dolaşır','Kuzey: gölgede kalmaz, serin olur','Doğu: güneş oradan doğar, akşama kadar kalır','Fark etmez: güneş öğlen tam tepededir'],'Türkiye’de Güneş hiç **tam tepeye** gelmez; doğudan güneye, oradan batıya döner. Kuzey balkon neredeyse hiç güneş görmez, doğu yalnız sabah.'),tag='Yap')

tutul=D('tutulma','Tutulma günü',9,
 A('Üçü bir çizgide',
  T('**29 Mart 2006**, Side. Öğlen vakti hava karardı, yıldızlar çıktı, kuşlar sustu. Neredeyse dört dakika sürdü: **tam Güneş tutulması**.',fon=U,g=ob('daire',240,130,w=52,c='#ffffff',o=0.35),m=ob('daire',240,130,w=42,c='#05070f')),
  T('Güneş, **Ay** ve Dünya sıraya girdi; Ay’ın gölgesi Dünya’ya düştü. Gölge küçüktür: yalnız dar bir şeritten **tam** görünür.',yeni=1,fon=U,g=ob('daire',60,145,w=40,c='#ffc93c'),m=ob('kure',270,145,w=12,c='#8a8a90',kara=0),d=ob('kure',400,145,w=34),a=ob('cizgi',270,134,x2=372,y2=143,c='#5a6480',w=2),b=ob('cizgi',270,156,x2=372,y2=147,c='#5a6480',w=2),t=Y(270,190,'Ay',16)),
  T('**Ay tutulmasında** sıra değişir: Dünya ortada. Bizim koca gölgemiz Ay’a düşer, Ay **kızarır**. Gece olan her yerden görünür.',yeni=1,fon=U,g=ob('daire',60,145,w=40,c='#ffc93c'),d=ob('kure',250,145,w=34),m=ay(410,145,0,w=16,kizil=1),t=Y(410,190,'kızıl Ay',16,KR)),
  T('Neden her ay olmaz? Ay’ın yolu **5 derece eğik**: çoğu ay gölge üstten ya da alttan geçer. Yılda iki dönemde yollar kesişir.',yeni=1,fon=U,g=ob('daire',60,145,w=34,c='#ffc93c'),d=ob('kure',400,145,w=26),m=ob('kure',290,95,w=10,c='#8a8a90',kara=0),a=ob('cizgi',60,145,x2=400,y2=145,c='#5a6480',w=2,dash=1),t=Y(290,65,'bu ay üstten geçti',15,AC)),
  T('Ay bazen Dünya’ya uzaktır ve biraz küçük görünür. O zaman Güneş’i tam örtemez, çevresinde parlak bir **halka** kalır. Yani Güneş tutulması üç türlü: **tam**, **halkalı**, **parçalı**.',yeni=1,fon=U,g=ob('daire',85,130,w=44,c='#ffffff',o=0.35),m=ob('daire',85,130,w=36,c='#05070f'),g2=ob('daire',240,130,w=44,c='#ffc93c'),m2=ob('daire',240,130,w=37,c='#05070f'),g3=ob('daire',395,130,w=44,c='#ffc93c'),m3=ob('daire',420,112,w=42,c='#05070f'),t1=Y(85,205,'tam',16),t2=Y(240,205,'halkalı',16),t3=Y(395,205,'parçalı',16))),
 eski('tutulma1',h='Güneş tutulması yakala',b='İki sürgü var: Ay’ın evresi ve yılın ayı. Örnek yılda yollar Mart ve Eylül’de kesişiyor. Ay’ın gölgesini Dünya’ya **düşür**.'),
 eski('tutulma2',h='Ay tutulması yakala',b='Bu kez Ay, **Dünya’nın gölgesine** girsin.'),
 A('Gözünü koru',
  T('Parçalı tutulmada kalan ince Güneş bile gözün arkasını **yakar**; acı duymazsın, sonradan görürsün. Güneş gözlüğü yetmez.',fon=U,g=ob('daire',240,135,w=52,c='#ffc93c'),m=ob('daire',262,122,w=48,c='#05070f'),x=ob('carpi',380,135,w=20)),
  T('Güvenli iki yol: **ISO 12312-2** yazılı tutulma gözlüğü ya da **yere bakmak**. Ağaç yaprakları arasından düşen ışık benekleri küçük küçük hilallere döner.',yeni=1,fon=ob('fon',240,145,z=-9,c='#cfc8b6'),a=ob('ay',110,120,gun=5,w=20),b=ob('ay',190,180,gun=5,w=20),c=ob('ay',270,110,gun=5,w=20),d=ob('ay',350,190,gun=5,w=20),t=yazi(240,255,'kaldırımda yüzlerce minik Güneş',17))),
 karar('2 Ağustos 2027',
  dict(z='Öğleden sonra',b='Türkiye’den **parçalı** tutulma görünüyor. Tutulma gözlüğün yok; arkadaşın iki güneş gözlüğünü üst üste takmış, sana uzatıyor.',a=dict(s=gk('2027-08-02T13:00',180,60,70)),
   o=[['Bir an bakıp geri veririm','O “bir an” bile yeter: ertesi gün görüşünün ortasında bir leke vardı.'],['Ağacın altına, yere bakarım','Kaldırım hilallerle doluydu. Herkes sana özendi.'],['Kevgiri tutar gölgesine bakarım','Her delik küçük bir Güneş çizdi. Mutfaktan bir teleskop!']]),
  dict(z='Çocuk telefonla',b='Yeğenin telefonunu doğrudan Güneş’e tutuyor, ekrandan bakıyor.',a=dict(s=gk('2027-08-02T13:20',185,60,70)),
   o=[['İzin veririm, ekran göze zarar vermez','Ekran zararsız; ama telefonu hizalarken gözü kenardan Güneş’e kaydı.','son','Tehlike ekranda değil'],['Telefonu yere, beneklere çevirtirim','Yüzlerce hilalin fotoğrafını çekti.','son','Daha güzel kare']]),
  ex='Tam tutulma **şeridinde** ve yalnız Güneş tamamen örtülüyken çıplak gözle bakılır. Şerit Türkiye’den geçmiyorsa o an hiç gelmez.'),tag='Yap')

kutup=D('kutup','Pusulasız kuzey',10,
 A('Yerinden kımıldamayan yıldız',
  T('Bu, kuzey gökyüzü. Dünya döndüğü için bütün yıldızlar gece boyunca **döner**. Biri hariç: **Kutup Yıldızı**.',s=gk('2027-03-20T20:30',0,42,85,isim=0)),
  T('Altı saat ilerlettik. Hepsi yer değiştirdi, o yerinde. Eski Türkler ona **Demirkazık** dermiş: göğün çakıldığı kazık.',s=dict(dk=360)),
  T('Parlak sanılır ama değildir; ellinci sıralarda gelir. O yüzden **kepçeyle** bulunur: yedi yıldızlı **Büyük Kepçe**.',s=dict(dk=0,az=25,alt=48,l='uma',isim=1)),
  T('Kepçenin sapına değil, **ağzının ucundaki** iki yıldıza bak. Aralarını aynı yönde **beş kez** uzat: Kutup Yıldızı.',s=dict(cizgi='merak-dubhe-6.4 polaris-polaris')),
  T('Bir marifeti daha var. Kuzeye gittikçe **yükselir**, güneye indikçe alçalır: Kuzey Kutbu’nda tam tepende, ekvatorda ufukta durur. Denizciler enlemlerini böyle ölçtü.',yeni=1,k1=ob('kutu',90,120,w=130,h=84,t='ekvator\n0°',c='#fdf0cf',z1=18),k2=ob('kutu',240,120,w=130,h=84,t='Türkiye\n36–42°',c='#d9f0dd',z1=18),k3=ob('kutu',390,120,w=130,h=84,t='kutup\n90°',c='#cfe6f5',z1=18))),
 G('Kepçeden kuzeye','İlkbahar akşamı. Kepçe çizgilerle duruyor. **Kutup Yıldızı’na** dokun.','2027-03-20T20:30',25,48,'polaris',ciz=['uma'],goster=[['merak','polaris',1]],ip='Kepçenin ağız ucundaki iki yıldızdan çık, aralarının beş katı kadar git.'),
 G('Çizgisiz gökyüzü','Haziran akşamı. Kepçe başka bir yerde ve kimse çizgi çekmemiş. Önce onu gözünle kur, sonra **Kutup Yıldızı’na** dokun.','2026-06-10T21:45',345,48,'polaris',ciz2=['uma'],goster=[['merak','polaris',1]],ip='Kepçe sol üstte, sapı yukarı bakıyor.'),
 A('Kepçe yoksa W',
  T('Sonbaharda kepçe ufka iner, binaların arkasında kalır. O zaman tam **karşısındaki** W’ye bak: **Kraliçe**.',s=gk('2026-10-15T20:30',15,40,95,l='uma cas',isim=1)),
  T('W’nin ortadaki sivri ucu, kabaca **Kutup Yıldızı’nı** gösterir. Kepçe alçaktayken W yüksekte olur; biri hep göğündedir.',s=dict(cizgi='gcas-polaris-1'))),
 G('Sonbahar gecesi','Kepçe çatıların arkasında. W’yi bul, oradan **Kutup Yıldızı’na** git.','2026-11-20T21:00',10,48,'polaris',ciz2=['cas'],goster=[['gcas','polaris',1]],ip='W tepeye yakın. Ortadaki ucunun baktığı yöne, aşağı in.'),
 S('Kaptan Kutup Yıldızı’nın ufuktan 41 derece yukarıda olduğunu ölçtü. Aylar sonra başka bir limanda 60 derece ölçtü. Ne olmuş?',['Gemi kuzeye gitmiş','Gemi güneye gitmiş','Mevsim değişmiş','Yıldız yer değiştirmiş'],'Kutup Yıldızı’nın yüksekliği **enleme eşittir**. 41 İstanbul, 60 ise Helsinki, Oslo dolayı. Kolunu uzatıp yumruğunu üst üste koy: her yumruk **10 derece**.'),tag='Yap')

yildiz=D('yildizlar','Mevsimin yıldızları',10,
 A('Kışın anahtarı: Avcı',
  T('Kış akşamı güneye dön. Yan yana dizilmiş üç yıldız: **Avcı’nın kemeri**. Gökyüzünde bundan kolay bulunan şekil yoktur.',s=gk('2027-01-15T21:00',140,36,75,l='ori',isim=0)),
  T('Omzundaki turuncu yıldız **Betelgeuse**, ayağındaki mavi beyaz **Rigel**. Renk **sıcaklıktır**: mavi olan çok daha sıcak.',s=dict(isim=1,az=130,alt=40,fov=55)),
  T('Kemer bir **ok** gibidir. Sola, aşağı uzat: göğün en parlak yıldızı **Sirius**. Sağa, yukarı uzat: turuncu **Aldebaran**, sonra küçük bir yıldız öbeği, **Ülker**.',s=dict(az=142,alt=44,fov=105,cizgi='mintaka-sirius-1 alnitak-aldebaran-1'))),
 G('Kemeri izle','Ocak akşamı, çizgi yok. Avcı’nın kemerini bul ve onu **sola, aşağı** uzatıp en parlak yıldıza dokun.','2027-01-15T21:30',165,36,'sirius',ciz2=['ori'],goster=[['mintaka','sirius',1]],ip='Kemer üç eş yıldızdır; Sirius hepsinden parlak, ufka daha yakın.'),
 G('Öteki yön','Aynı kemer, bu kez **sağa, yukarı**. Turuncu yıldıza, boğanın gözüne dokun.','2027-01-15T20:00',130,45,'aldebaran',ciz2=['ori','tau'],goster=[['alnitak','aldebaran',1]],ip='Kemeri kendi boyunun yaklaşık sekiz katı kadar uzat. Rengi turuncu.'),
 A('Yazın anahtarı: üçgen',
  T('Yaz gecesi tepeye yakın üç parlak yıldız, dev bir üçgen kurar: **Vega**, **Deneb**, **Altair**. Şehirden bile görünür.',s=gk('2026-07-20T22:30',110,58,95,isim=0,cizgi='vega-deneb-1 deneb-altair-1 altair-vega-1')),
  T('En parlağı ve en yükseği **Vega**. Güneye yakın, ötekilerden uzak duran **Altair**. **Deneb** ise Kuğu’nun kuyruğu.',s=dict(isim=1,l='lyr cyg aql'))),
 G('Üçgenin uzak köşesi','Temmuz gecesi, güneydoğuya bakıyorsun. Üçgeni gözünle kur; ötekilerden **en uzak** köşeye, Altair’e dokun.','2026-07-20T22:30',115,55,'altair',ciz2=['lyr','cyg','aql'],goster=[['vega','deneb',1],['deneb','altair',1],['altair','vega',1]],ip='Vega ile Deneb tepeye yakın, Altair daha aşağıda, güneye doğru.'),
 A('Bahar ve sonbahar',
  T('**İlkbahar:** Kepçenin **sapını** kıvrımı boyunca uzat; turuncu, parlak bir yıldıza varırsın: **Arcturus**. Güneyde yüksekte duran da **Aslan**.',s=gk('2027-04-25T22:00',150,62,115,isim=1,l='uma boo leo',cizgi='alkaid-arcturus-1')),
  T('**Sonbahar:** tepeye yakın dört yıldız büyük bir **kare** çizer: **Kanatlı At**. Bu mevsimin Avcı ya da Vega gibi parlak bir işareti yok; önce kareyi bul, gerisi ondan bulunur.',yeni=1,s=gk('2026-10-25T21:30',180,62,90,isim=1,l='peg and'))),
 A('Neden az yıldız görüyorsun?',
  T('Karanlık bir köyden: **binlerce** yıldız. Çıplak gözle görebileceğin en uzak şey de burada: **Andromeda gökadası**, 2,5 milyon ışık yılı.',s=gk('2026-11-20T21:00',200,68,90,isim=1,l='peg and')),
  T('Aynı gökyüzü, şehrin ortasından. Sokak lambaları göğü aydınlatır, sönük olanlar kaybolur. Gökyüzü yerinde; **kontrast** gitti.',s=dict(isik=1)),
  T('Gözün karanlığa **20–30 dakikada** alışır. Telefona bir kez bakarsan başa dönersin; ekranı kırmızıya çevir. Sönük bir şeye bakarken **biraz yanına** bak, daha iyi görürsün.',s=dict(isik=0))),tag='Yap')

gezegen=D('gezegen','Gezgin yıldızlar',9,
 A('Hangisi gezegen?',
  T('Çıplak gözle görünen beş “yıldız” aslında **gezegendir**: Merkür, Venüs, Mars, Jüpiter, Satürn. İlk ipucu: yıldızlar titrer, gezegenler **sabit** parlar. Çünkü yıldız bir noktadır, gezegen küçük bir yuvarlak.',s=gk('2027-03-20T20:30',130,45,75,isim=0,l='leo')),
  T('İkinci ipucu: hep **aynı yolda** dizilirler. Güneş’in ve Ay’ın geçtiği yol. Kuzeyde, kepçenin yanında gezegen **olmaz**.',s=dict(isim=1)),
  T('Üçüncüsü parlaklık ve renk. **Venüs**: en parlak, hep alacakaranlıkta. **Jüpiter**: bütün gece, beyaz sarı. **Mars** turuncu, **Satürn** solgun sarı.',yeni=1,fon=U,a=ob('daire',75,120,w=20,c='#fff6d8'),b=ob('daire',190,120,w=15,c='#ffeccb'),c=ob('daire',300,120,w=10,c='#ff9a6a'),d=ob('daire',405,120,w=9,c='#f3dc9a'),t=Y(75,175,'Venüs',16),u=Y(190,175,'Jüpiter',16),v=Y(300,175,'Mars',16),w=Y(405,175,'Satürn',16)),
  T('**Merkür** Güneş’ten hiç uzaklaşmaz: yılda birkaç hafta, alacakaranlıkta, ufkun hemen üstünde. Çoğu insan onu hiç görmeden yaşar. **Uranüs** ve **Neptün** ise dürbün ya da teleskop ister.',yeni=1,fon=U,g=ob('daire',240,300,w=70,c='#ffb347',o=0.55),h=ob('cizgi',0,252,x2=480,y2=252,c='#5a6480',w=3),m=ob('daire',300,205,w=6,c='#f4e6c8'),t=Y(300,180,'Merkür',16),u=Y(90,235,'ufuk',15,AC))),
 G('Akşam yıldızı','Güneş az önce battı. Batıda göze ilk çarpan ışığa halk **Çoban Yıldızı** der. Ona dokun.','2026-07-01T21:30',270,25,'venus',ip='Batı ufkunun üstünde, en parlak nokta.',ex='Çoban Yıldızı yıldız değil, **Venüs**. Güneş’e bizden yakın olduğu için ondan hiç uzaklaşmaz: gece yarısı tepede görünen parlak şey asla Venüs değildir.'),
 G('Aslan’ın misafiri','Mart gecesi, Aslan takımyıldızının yanında iki yabancı var. **En parlak** olana, Jüpiter’e dokun.','2027-03-20T20:30',128,48,'jupiter',ciz=['leo'],ip='Öteki yabancı daha sönük ve turuncu: o Mars.',ex='Dürbünle bakarsan Jüpiter’in yanında dizilmiş **dört nokta** görürsün: uyduları. Galileo 1610’da onları gördü ve “her şey Dünya’nın çevresinde dönmüyor” dedi.'),
 dict(t='anlat',h='Gökte başka neler görürsün?',bicim='kartlar',b='Yıldız ve gezegen dışında dört şey daha karşına çıkar. Hareketine bakınca hangisi olduğunu bilirsin.',beats=[
  dict(t='Uzay istasyonu',i='birkaç dakikada geçer',b='Venüs kadar parlak, hiç yanıp sönmeyen bir ışık batıdan doğuya **dört beş dakikada** geçer, bazen yolun ortasında söner: Dünya’nın gölgesine girmiştir. Yanıp sönüyorsa uçaktır.',yeni=1,a=dict(fon=U,c=ob('cizgi',40,210,x2=330,y2=90,c='#8fa3d0',w=2,dash=1),d=ob('daire',330,90,w=7,c='#ffffff'),t=Y(330,65,'istasyon',15))),
  dict(t='Kayan yıldız',i='bir saniye',b='Yıldız değil: kum tanesi kadar bir taş, havaya girip **yanar**. En bol geceler: **12–13 Ağustos** (Perseidler) ve **13–14 Aralık** (Geminidler).',yeni=1,a=dict(fon=U,c=ob('cizgi',150,60,x2=330,y2=170,c='#ffffff',w=4),d=ob('daire',330,170,w=6,c='#ffe9b0'),t=Y(240,230,'yaklaşık 1 saniye',16,SR))),
  dict(t='Samanyolu',i='karanlıkta bir bant',b='Yazın karanlık bir yerde gökyüzünü boydan boya kesen soluk bant. İçinde yaşadığımız **galaksiye** içeriden bakıyorsun: milyarlarca yıldızın toplam ışığı.',yeni=1,a=dict(fon=U,**{f'n{i}':ob('daire',30+i*7,250-i*3.2+((i*37)%46-23),w=1.5+(i*7%3),c='#dfe6ff',o=0.75) for i in range(60)},t=Y(130,60,'Samanyolu',17,AC))),
  dict(t='Dizili ışıklar',i='tren gibi',b='Arka arkaya dizilmiş, aynı hızla giden ışıklar: yeni fırlatılmış **internet uyduları**. Birkaç gün sonra aralanıp gözden kaybolurlar.',yeni=1,a=dict(fon=U,**{f'n{i}':ob('daire',90+i*26,190-i*9,w=4,c='#ffffff') for i in range(12)}))]),
 S('Gece 1’de tepeye yakın, çok parlak, titremeyen, beyaz sarı bir ışık görüyorsun; yarım saattir yerinden kımıldamadı. Ne olabilir?',['Jüpiter','Venüs','Uzay istasyonu','Uçak'],'Venüs gece yarısı tepede olamaz. Uzay istasyonu da çok parlaktır ama birkaç dakikada göğü **boydan boya geçer**. Titremeyen ve bekleyen: Jüpiter.'),
 G('Bu gece, senin göğün','Burası **bugünün** gökyüzü, İstanbul’dan, saat 21’den başlıyor. Parmağınla dön, sürgüyle saati ilerlet. Sonra pencereden bak: aynısı orada.','gece',180,35,None,ad=1,saat=1,ciz=['uma','umi','cas','ori','tau','gem','leo','boo','lyr','cyg','aql','peg','and','aur','sco']),tag='Yap')

olcek=D('olcek','Ne kadar uzak?',8,
 A('Güneş bir futbol topu olsun',
  T('Gerçek uzaklıklar akla sığmaz; küçültelim. Güneş **futbol topu** olsun, 22 santim. Orta noktaya koy.',f=ob('fon',240,145,z=-9,c='#4f9a4a'),c=ob('halka',240,145,w=60,h=4,c='#dff0dc'),l=ob('cizgi',240,0,x2=240,y2=290,c='#dff0dc',w=4),g=ob('daire',240,145,w=17,c='#ffc93c')),
  T('Dünya kaç santim? **İki milimetre**: bir susam tanesi. Topun yanında değil, **24 metre** ötede.',g=dict(x=60),c=None,l=None,o=ok(80,145,400,145,'24 metre',c='#ffffff',z1=22),d=ob('daire',415,145,w=3,c='#cfe6ff'),t=Y(415,180,'susam: Dünya',15)),
  T('Jüpiter bir **kiraz**, 125 metre ötede: sahanın dışında. Neptün 700 metre uzakta bir nohut. Arada neredeyse **hiçbir şey** yok.',yeni=1,f=ob('fon',240,145,z=-9,c='#4f9a4a'),g=ob('daire',30,145,w=12,c='#ffc93c'),d=ob('daire',42+3,145,w=2,c='#cfe6ff'),j=ob('daire',110,145,w=5,c='#c0392b'),n=ob('daire',440,145,w=4,c='#6fa8ff'),t=Y(110,175,'Jüpiter\n125 m',14),u=Y(430,175,'Neptün\n700 m',14))),
 S('En yakın yıldız Proxima, Neptün’den yaklaşık 9.000 kat uzakta. Aynı ölçekte (Neptün 700 metrede) onu nereye koyarsın?',['Yaklaşık 6.400 km öteye, başka bir kıtaya','Yaklaşık 2 km öteye, yan mahalleye','Yaklaşık 20 km öteye, komşu ilçeye','Yaklaşık 300 km öteye, başka bir şehre'],'700 m × 9.000 = 6.300 km: İstanbul’dan neredeyse **Pekin’e**. Top burada, öteki top orada; arada yalnız susamlar ve kirazlar. Gökyüzünün siyah olması boşuna değil.'),
 A('Işık da yolda',
  T('Işık saniyede **300.000 kilometre** gider: Dünya’yı bir saniyede yedi buçuk kez dolanır. Yine de Ay’dan **1,3 saniyede**, Güneş’ten **8 dakikada** gelir.',fon=U,g=ob('daire',60,145,w=36,c='#ffc93c'),d=ob('kure',420,145,w=20),o=ok(100,145,392,145,'8 dakika 20 saniye',c=SR,z1=18)),
  T('Kutup Yıldızı’ndan gelen ışık yaklaşık **430 yıldır** yolda. Sen onu **şimdiki** haliyle değil, 1500’lerin sonundaki haliyle görüyorsun.',yeni=1,fon=U,a=ob('daire',70,110,w=9,c='#ffffff'),o=ok(90,115,380,190,c=SR,dash=1),k=kisi(410,250,s=0.8),t=Y(210,215,'430 yıl',24,SR)),
  T('Yıldızlara bakmak **geçmişe** bakmaktır. Yan yana görünen iki yıldızın ışığı, yüzyıllar arayla yola çıkmış olabilir.',t=dict(t='gökyüzü bir albüm'))),
 S('Ay’daki bir astronotla konuşuyorsun. Soruyu sordun; o da hiç beklemeden cevap verdi. Cevabı en erken ne zaman duyarsın?',['Yaklaşık 2,6 saniye sonra','Yaklaşık 1,3 saniye sonra','Hemen, telefondaki gibi','Yaklaşık 8 dakika sonra'],'Radyo dalgası da ışık hızıyla gider: soru 1,3 saniyede varır, cevap 1,3 saniyede döner. Apollo kayıtlarında her sorudan sonra duyulan **sessizlik** budur.'))

yaz('gokyuzu',[('Bölüm 1: Ay','Neden değişir, ne zaman doğar, denizi nasıl çeker.',[ayd,saat,EK.ayyuz,EK.gelgit]),('Bölüm 2: Güneş','Mevsimler, tutulmalar, takvim ve güneş saati.',[mevsim,tutul,EK.takvim,EK.saat]),('Bölüm 3: Gece','Kuzeyi, mevsim yıldızlarını, gezegenleri ve hikâyelerini bul.',[kutup,yildiz,gezegen,EK.hikaye]),('Bölüm 4: Bakmak','Sekiz dünya, dürbün, fotoğraf, gece planı.',[EK.gezegenler,EK.durbun,EK.foto,EK.gece]),('Bölüm 5: Uzay','Yörünge, uzay çağı, uzaklık, yıldızların ömrü, gökadalar.',[EK.uydu,EK.uzaycag,olcek,EK.omur,EK.gokada,EK.sinav])],
 sub='İstanbul ufkundan gerçek gökyüzü. Pusulasız kuzeyi bul, gezegeni yıldızdan ayır, teleskoba doğru merceği tak, topu yörüngeye oturt, bir yıldızın ömrünü ağırlığından oku. Bu gecenin göğü de içinde.',
 review=EK.REV+[dict(k='Ay büyüyor mu?',v='Türkiye’den bakınca sağı aydınlıksa büyüyor, solu aydınlıksa küçülüyor.'),dict(k='Ay’ın saati',v='Dolunay gün batarken doğar; her gün 50 dakika gecikir. Yarım Ay sabah görünüyorsa küçülüyordur.'),dict(k='Yazın sebebi',v='Eksenin eğikliği: ışık daha dik, gündüz daha uzun. Yakınlık değil.'),dict(k='Tutulmalar',v='Güneş tutulması yeni ayda, Ay tutulması dolunayda. Yörünge eğik olduğu için her ay olmaz.'),dict(k='Tutulmaya bakmak',v='ISO 12312-2 gözlük ya da yerdeki benekler. Güneş gözlüğü yetmez.'),dict(k='Kutup Yıldızı',v='Kepçenin ağız ucundaki iki yıldızın arası, beş kez. Kepçe yoksa W’nin ortası.'),dict(k='Kutup Yıldızı’nın yüksekliği',v='Bulunduğun enlem. Uzatılmış yumruk 10 derece.'),dict(k='Avcı’nın kemeri',v='Sola aşağı Sirius, sağa yukarı Aldebaran ve Ülker.'),dict(k='Yaz üçgeni',v='Vega, Deneb, Altair.'),dict(k='Gezegen mi yıldız mı?',v='Gezegen titremez ve hep Güneş’in yolundadır. Venüs yalnız alacakaranlıkta.'),dict(k='Karanlığa alışmak',v='20–30 dakika. Kırmızı ekran; sönük şeye biraz yanından bak.')])
