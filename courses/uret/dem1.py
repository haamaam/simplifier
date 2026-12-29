"""Demircilik ve bıçak, birinci yarı: dükkân, tav, çekiç, kanca, karbon, su verme, meneviş, hurda. demircilik.py kullanır.
Kaynaklar: Nordic Edge 1084 ısıl işlem, Forge Starter dövme sıcaklıkları, Knife Steel Nerds; sıcaklıklar yaklaşık."""
from ortak import *
F=FF('dem-')
def ors(**k): return dict(a=ob('dvors',240,145,**k))
def ocak(**k): return dict(a=ob('dvocak',240,145,**k))
def renk(ok_='',t='',**k): return dict(a=ob('dvrenk',240,145,**dict(k,**({'ok':ok_,'t':t} if ok_ else {}))))
def kri(mod,t=''): return dict(a=ob('dvkristal',240,145,mod=mod,t=t))
def kan(n,t='',**k): return dict(a=ob('dvkanca',240,145,ad=n,t=t,**k))
def bic(n,t='',**k): return dict(a=ob('dvbicak',240,145,ad=n,t=t,**k))
def kes(aci,kal,t='',**k): return dict(a=ob('dvkesit',240,145,aci=aci,kal=kal,t=t,**k))
def tas(aci,g=1,t='',**k): return dict(a=ob('dvtas',240,145,aci=aci,tas=g,t=t,**k))
def cap(c,k,t=''): return dict(a=ob('dvcapak',240,145,cap=c,kes=k,t=t))
def sam(kat,t='',**k): return dict(a=ob('dvsam',240,145,kat=kat,t=t,**k))
def kiv(c,t=''): return dict(a=ob('dvkiv',240,145,c=c,t=t))
def sap(n,t=''): return dict(a=ob('dvsap',240,145,ad=n,t=t))
def duk(**k): return dict(a=ob('dvdukkan',240,145,**k))
def yn(h,t): return {k:t for k in ('ocak','masa','ors','su','yag','tas') if k!=h}
USTA=dict(sac='#a8a49c',biyik=1,c='#5b4636')

# ───────── 1
dukkan=D('dukkan','Kâmil Usta’nın dükkânı',9,
 A('Cumartesi, sabah sekiz',
  T('Sen hafta içi masa başında çalışıyorsun. Bugün ilk kez bir **demirci dükkânına** çırak geldin. Kâmil Usta altmış yaşında, elinde kor bir çubuk.',**ODA,a=kisi(140,246,t='sen'),b=kisi(340,246,t='Kâmil Usta',**USTA)),
  F('“Demir soğukken inatçıdır,” dedi. “Isıt, **hamur olur**. Bütün işimiz bu: ısıt, vur, soğumadan yine ısıt.”','korluk'),
  T('Kurs boyunca onun yanındasın. Önce **kanca**, sonra çeliğin içi, sonra bir **bıçak**. En sonda kendi mutfağındaki kör bıçağı bileyeceksin; onun için dükkân gerekmez.',yeni=1,a=kan(5)['a'])),
 B('kartlar','Dört köşe, bir su',
  F('Ortada kor kömür, altından üflenen hava. Hava çoğalınca ateş **beyazlaşır**. Bugün birçok usta gazlı ocak kullanır.','ocak','Ocak','ısı'),
  F('Üstü düz, bir ucu boynuz gibi yuvarlak çelik kütle. Düz yüzde **ezilir**, boynuzda **bükülür**. Ağırdır; çekicin gücünü geri verir.','ors','Örs','masa'),
  ZZ('Çekiç','Bir iki kilo yeter. Yüzü hafif **bombeli** olur, kenarı düz olsa çubukta iz bırakır. Arka yüzü dardır, o ayrı iş görür.',i='el',**ors(**{'is':'cek','isi':1000})),
  ZZ('Maşa ve su','Çubuğun ucu bin derece, öbür ucu elinde. Kısa parçayı **maşa** tutar. Kovadaki su maşayı ve sapı soğutur.',i='yardımcı',**duk(isaret='4,-122,maşalar|115,140,su'))),
 dokun('Dükkânda elini uzat',duk(),dict(ocak=[82,150,'ocak'],masa=[245,70,'maşa askısı'],ors=[240,165,'örs'],su=[355,222,'su kovası'],yag=[419,235,'yağ tenekesi'],tas=[416,103,'taş motoru']),
  dict(b='Usta: “Şu çubuğu **kor et**.” Nereye götürürsün?',hedef='ocak',ok='Çubuğun ucu kömürün **içine** girer, üstüne konmaz.',yan=yn('ocak','Orada ısı yok. Ateş nerede?')),
  dict(b='Çubuk turuncu, ama boyu kısa, elinle tutamazsın. Ne alırsın?',hedef='masa',ok='Ağzı çubuğa **uyan** maşa seçilir; gevşek maşa çubuğu fırlatır.',yan=yn('masa','Önce tutacak bir şey gerek.')),
  dict(b='Şimdi **çekiçle** ezeceksin.',hedef='ors',ok='Sıcak yer örsün **üstünde**, soğuk uç senin tarafında.',yan=yn('ors','Vuracağın sağlam bir masa lazım.')),
  dict(b='Kör bir keskinin ağzını **taşlayacaksın**.',hedef='tas',ok='Motorlu taş. Gözlük takmadan yanına bile gidilmez.',yan=yn('tas','Dönen bir şey arıyorsun.')),
  dict(b='Maşanın sapı elini yakmaya başladı.',hedef='su',ok='**Maşa** suya girer. Kor çeliği suya atmak ise bambaşka bir iş; ikinci bölümde.',yan=yn('su','Yağ tutuşabilir. Soğutma kovası öbürü.'))),
 B('adim','Ateşi yakmadan önce',
  T('Usta önlüğü uzattı. “Önce bunlar. Ustalar **parmak sayısıyla** değil, giydiğiyle belli olur.”',**ODA,b=kisi(240,246,t='Kâmil Usta',**USTA)),
  ZZ('Göz','Gözlük hep takılı. Çelik dövülürken yüzeyinden **pul** kopar; bu pul sıcaktır ve göze gelir.',a=ob('dvors',240,145,**{'is':'cek','isi':1050,'isaret':'150,-90,pul,92,-40'})),
  ZZ('Giysi','Pamuk, yün, deri. **Naylon giyme**: kıvılcım değince erir, tene yapışır. Paça botun dışına.',a=kt(130,145,'pamuk\nyün\nderi',170,130,'#dcefdf',z1=24),b=kt(350,145,'naylon\npolyester\nterlik',170,130,'#f6d9cf',z1=24)),
  ZZ('Hava','Kömür ateşi **karbonmonoksit** çıkarır: kokusu yok, uyutur, öldürür. Kapı açık, baca çeker durumda olur. Kapalı garajda ocak yakılmaz.',**ocak(g=.6,isi=900,isaret='0,-120,baca')),
  ZZ('Kara demir','Rengi sönmüş demir hâlâ **400 derece** olabilir ve soğuk görünür. Yerde duran hiçbir demire elinle dokunma; önce elinin tersini yaklaştır.',**ors(isi=20)),giris=1))

# ───────── 2
uc=D('uc-demir','Demir, çelik, döküm',7,
 A('Aynı elementin üç hâli',
  T('Usta üç parça koydu: inşaat çubuğu, eski bir eğe, döküm tava. “Üçü de demir. Farkları içindeki bir **tutam kömür**.”',a=ob('dvuc',240,145)),
  T('O tutamın adı **karbon**. Yüz kilo demirde yarım kilosu bile her şeyi değiştirir. Karbonlu demire **çelik** denir.',yeni=1,**kri('demir','siyah noktalar karbon')),
  T('Az karbon: yumuşak, **bükülür**. Yüzde bire yakın karbon: su verilince sertleşir, **ağız tutar**. Yüzde ikiden çok: erimesi kolaylaşır ama çekiçte ufalanır.',yeni=1,a=cb(100,40,'%0,2','çubuk','#8fa07a',y=230),b=cb(240,85,'%0,9','eğe','#b98a42',y=230),c=cb(380,170,'%3,5','döküm','#8a5a4a',y=230))),
 B('kartlar','Hangisinden ne olur?',
  ZZ('Yumuşak çelik','Demirci çarşısının ekmeği: korkuluk, menteşe, **kanca**. Isıt, istediğin gibi bük. Ama bıçak yapma; ağzı bir günde yatar.',i='karbon %0,1–0,3',**kan(5)),
  ZZ('Karbonlu çelik','Bıçak, keski, yay, balta ağzı. Dövmesi daha **sert**, sıcaklığı daha naziktir. Paslanır; kuru tutulur, yağlanır.',i='karbon %0,6–1,0',**bic(7)),
  ZZ('Paslanmaz çelik','İçine en az yüzde on kadar **krom** konmuş çelik. Mutfak bıçaklarının çoğu böyledir. Ocakta doğru ısıtması zordur, işi fabrikaya kalır.',i='kromlu',**bic(7,bg='#dfe6ea')),
  ZZ('Döküm demir','Eritilip **kalıba** dökülür: tava, soba, motor bloğu. Çekiç vurursan kırılır. Dövülmez.',i='karbon %2–4',a=ob('dvuc',240,145,tek=2))),
 B('soru','Aklına takılan',
  ZZ('“Dövme demir” kapılar neden paslanmadan kalıyor?','Boyadan. Demir havada paslanır. Usta işi bitirince parçayı ısıtıp **balmumu** sürer ya da boyar; kaplama gidince pas gelir.',**kan(5)),
  ZZ('Paslanmaz gerçekten paslanmaz mı?','Zor paslanır. Üstündeki görünmez **krom tabakası** korur. Tuzlu suda ya da bulaşık makinesinde o tabaka yer yer delinir, benek yapar.',**bic(7,bg='#dfe6ea'))),
 fms('Eline ne almalı?','Usta bir iş söylüyor. Hangi demiri seçersin?',[('y','Yumuşak çelik'),('k','Karbonlu çelik'),('d','Döküm')],
  ('🚪','Bahçe kapısına menteşe','y','Menteşe kesmez, bükülür ve dövülür. Yumuşak çelik **kolay** dövülür.','Keskin ağız gerekiyor mu?'),
  ('🔪','Ağzını uzun süre tutan bir bıçak','k','Sertleşmesi için **karbon** gerekir.','Hangisi su verilince sertleşiyordu?'),
  ('🍳','Ağır, ısıyı tutan bir tava','d','Kalıba dökülür, kalın olur. Isıyı uzun süre **tutar**.','Dövülmeyen, kalıba dökülen hangisiydi?'),
  ('🪝','Duvara mont kancası','y','İlk işin bu olacak.','Ucu bükülecek. Kolay bükülen hangisi?'),
  ('🪛','Taş yontan bir keski','k','Ağzı darbede **ezilmemeli**.','Yumuşak uç taşta ne olur?')))

# ───────── 3
tav=D('tav','Rengi oku',9,
 A('Termometre senin gözün',
  T('Ocağın başında derece yok. Çelik ısındıkça **renk** değiştirir; usta sıcaklığı renkten okur. Bu yüzden ocak loş köşede durur: güneşte kızıl görünmez.',**renk()),
  T('Dövme aralığı **turuncu**. Koyu kırmızıda çelik sertleşmeye başlar, vurursan içinden çatlar. Beyazda ise **yanar**.',yeni=1,**renk('900,1180','burada vur')),
  T('Isıtıp dövmeye hazır hâle getirmeye **tav** denir. “Demir tavında dövülür” sözü buradan: turuncuyken birkaç saniyen var, geçince yeniden ocağa.',yeni=1,**ors(**{'is':'cek','isi':1050}))),
 B('adim','Bir tav nasıl alınır?',
  T('Ocağın önündesin. Sağ elin çekice yakın, sol elinde çubuk.',**ocak(g=.2,isi=500)),
  ZZ('Kömürün içine','Ucu kömürün **üstüne** değil, kor yatağın içine sok. Üstte hava çok olur, çelik pul pul olur.',**ocak(g=.4,isi=700)),
  ZZ('Körükle','Havayı ver, bekle. Kızıl, kiraz, **turuncu**. Çok hava ucu yakar, ortası soğuk kalır; acele etme.',**ocak(g=.9,isi=950)),
  ZZ('Bak, çıkar','Çubuğu sık sık bir parmak çekip **bak**. Kıvılcım saçıyorsa geç kaldın: orası kesilip atılır.',**ocak(g=.5,isi=1080)),
  ZZ('Vur, geri dön','Örse iki adım. Turuncuyken sert, kiraza dönünce hafif, **koyu kırmızıda dur**. Çekici bırak, ocağa dön.',**ors(**{'is':'cek','isi':1000})),giris=1),
 dict(t='dvtav',h='İlk tavın',b='Çubuğu **turuncuya** getir, örse al, soğumadan vur. Koyu kırmızıda vurma.',vur=14,tavmax=4,ex='Isınması uzun, soğuması **çabuk**. Demircinin günü bu yüzden ocakla örs arasında geçer.'),
 tani('Ne oluyor?',
  q3('Çubuğun ucundan maytap gibi **kıvılcım** çıkıyor.',ocak(g=1,isi=1350),['Uç yandı, kesilecek','Çubuk tam kıvamında','Kömür ıslak kalmış'],'Yanan yerin karbonu gitti, taneleri ayrıldı. Dövülse **ufalanır**.',['','Kıvam turuncuda kaldı.','Islak kömür çıtırdar, çubuk kıvılcım saçmaz.']),
  q3('Öğlen kapıyı açtın, güneş örsün üstünde. Çubuk sana hâlâ **gri** görünüyor.',ors(isi=560),['Göründüğünden sıcaktır','Artık tamamen soğumuştur','Tavı çoktan geçmiştir'],'Gün ışığı koyu kızılı **gizler**. Perdeyi ört, sonra karar ver. Eline de alma.',['','Dokunup öğrenmek istemezsin.','Tavı geçen çelik parlak olurdu.'])),tag='Yap')

# ───────── 4
cekic=D('cekic','Beş vuruş',10,
 A('Çelik kaybolmaz, yer değiştirir',
  T('Hamuru avucunla bastırınca yanlara yayılır. Sıcak çelik de öyle: bir yeri incelttiğinde o metal **başka yere gider**. Demirci çubuğu kesmeden uzatır.',**ors(**{'is':'cek','isi':1050})),
  T('Çekici kolunla değil, **ağırlığıyla** indir. Baş parmağın sapın üstünde değil yanında. Düz indirirsen iz kalmaz; yan indirirsen yarım ay çizer.',yeni=1,**ors(**{'is':'cek','isi':1050,'isaret':'-110,-104,yüzü düz insin'}))),
 B('kartlar','Beş hareket',
  ZZ('Uzatma','Çubuğu ezip boyunu **uzatırsın**. Her birkaç vuruşta çeyrek tur çevir ki kare kalsın.',i='incelir, uzar',**ors(**{'is':'cek','isi':1050})),
  ZZ('Dar yüzle açma','Çekicin dar arkası metali **iki yana** iter. Uzatma hızlanır, iz bırakır; sonra düz yüzle silinir.',i='hızlı',**ors(**{'is':'kenar','isi':1050})),
  ZZ('Şişirme','Çubuğu dik tut, tepesine vur. Boyu kısalır, ucu **kalınlaşır**. Çivi ve cıvata başı böyle çıkar.',i='kısalır, kalınlaşır',**ors(**{'is':'sisir','isi':1100})),
  ZZ('Bükme','Çubuğu boynuza yasla, taşan ucuna **hafif** vur. Sert vuruş bükmez, ezer.',i='halka, kanca',**ors(**{'is':'buk','isi':1000})),
  ZZ('Delme','Zımbayı bir yandan sok, çevir, öbür yandan çıkar. Matkaptan farkı: metal **atılmaz**, deliğin çevresinde kalır.',i='zımba',**ors(**{'is':'del','isi':1050}))),
 dict(t='dvdov',h='Çubuğu biçimlendir',b='Örsteki çubuk',tur=[
  dict(b='**Çivi başı** yap. Çubuğun gövdesi aynı kalsın, yalnız sağ ucu kalınlaşsın.',hedef='bas',vur=6,ex='Boyu **kısaldı**: başın metali gövdeden geldi. Çiviler yüzyıllarca tek tek böyle dövüldü.'),
  dict(b='Ortasına bir **boyun** aç: iki yanı kalın, ortası ince. Çubuğa, vuracağın yere dokun.',hedef='orta',vur=10,ex='Kenarı belli bir boyun için **dar yüz** iyi başlar, düz yüz bitirir.'),
  dict(b='Ucu **sivrilt**. Sağa doğru yavaş yavaş incelsin, sol yarı kalsın.',hedef='uc',vur=14,ex='Bütün işler buradan başlar: kancanın kuyruğu da bıçağın ucu da önce **sivriltilir**.')]),
 tani('Hangi vuruş?',
  q3('Çubuğun ucuna bir çivi başı lazım.',dict(a=kt(240,145,'uç: kalın olacak\ngövde: aynı',300,100,z1=22)),['Şişirme','Uzatma','Zımbayla delme'],'Dik tutup **tepesine** vurursun. Metal uca yığılır.',['','Uzatma tersini yapar: inceltir.','Delik değil, baş arıyorsun.']),
  q3('Yirmi santimlik çubuk, otuz santim olacak. Yeni parça yok.',dict(a=kt(240,145,'20 cm  →  30 cm',300,80,z1=26)),['Uzatma','Bükme','Şişirme'],'İnceltirsin, boyu **uzar**. Metal hep aynı miktar.',['','Bükünce boyu değişmez, biçimi değişir.','Şişirme kısaltır.'])),tag='Yap')

# ───────── 5
kanca=D('kanca','İlk işin: duvar kancası',9,
 B('adim','Bir çubuk, dört tav',
  T('Usta sana kalem kalınlığında, bir karışlık yumuşak çelik verdi. “Akşam bunu **evine** asacaksın.” Her adımdan önce çubuk yeniden turuncu olacak.',**kan(0)),
  ZZ('Ucu sivrilt','Çubuğu örsün kenarında hafif eğik tut, **uca doğru** vur. Çeyrek tur çevir, tekrarla. Önce kare sivriltilir, yuvarlatma en son.',i='1. tav',**kan(1)),
  ZZ('Ucuna salyangoz','İncelen ucu örsün kenarından taşır, hafif tıklat; **kıvrılmaya** başlar. Çevir, üstüne tıkla. Montun yırtılmasın diye uç böyle kapanır.',i='2. tav',**kan(2)),
  ZZ('Boynuzda bük','Kıvrık ucun **tersine**, boynuzun üstünde bük. Taşan yere hafif vur, çubuğu yavaşça ileri sür.',i='3. tav',**kan(3)),
  ZZ('Yassılt ve del','Üst ucu düz yüzde ez, **yaprak** gibi açılsın. Zımbayla iki vida deliği.',i='4. tav',**kan(4)),
  ZZ('Balmumu','Tel fırçayla pulu sil. Parça eli yakacak kadar sıcakken (kızıl **değilken**) balmumu sür; siyahlaşır, pası tutar.',i='bitiş',**kan(5)),giris=1),
 karar('Üçüncü tavda bir terslik',
  dict(b='Boynuzda büküyorsun. Çubuk **koyu kırmızıya** döndü ama kıvrım yarım.',a=ors(**{'is':'buk','isi':700}),o=[['Ocağa döner, yeniden ısıtırım','Yirmi saniye beklersin, üç vuruşta biter.'],['İki vuruş daha, bitti sayılır','İkinci vuruşta kıvrımın dışında ince bir **çatlak** belirdi. Usta baktı: “Şimdilik tutar ama ağır mont asma.”']]),
  dict(b='Kancanın ucu öne değil **yana** bakıyor.',a=kan(3),o=[['Isıtıp örsün üstünde yatırır, düzeltirim','Sıcakken bir iki hafif vuruş. Çelik **affeder**.'],['Mengeneye takar, soğukken çeviririm','Yumuşak çelik soğukken de biraz döner. Oldu ama boyunda **burulma izi** kaldı.']]),
  dict(b='Kanca bitti, yere bıraktın. Komşunun çocuğu kapıdan girdi, eğildi: “Bu ne?”',a=dict(**ODA,a=kisi(150,246,s=.8,t='çocuk'),b=kisi(350,246,t='sen')),o=[['“Dokunma, sıcak!” der, araya girerim','Çocuk durdu. Usta tebeşirle kancanın yanına **SICAK** yazdı; dükkânın eski alışkanlığı.'],['Gri olmuş, soğumuştur derim','Usta senden önce davranıp kancayı maşayla kovaya attı: **cosss**. Suyun kaynadığını hepiniz duydunuz.']]),
  ex='Kara demir en çok yakan demirdir. Sıcak parçanın **belli bir yeri** olur, yerde durmaz.'),
 soh('Mola','Kâmil Usta','Çayını örsün üstünde ısıtıyor',
  (['Kancan oldu. Söyle bakalım, neden önce sivrilttik, sonra büktük?'],('İncelen uç kolay bükülür, sonra ona ulaşamazdım.','Hah. **Sıra** işin yarısıdır.','Bükülen kancanın ucunu örste düz dövemezsin.',1),('Öyle gösterdiğiniz için.','Dürüst cevap. Ama bir daha düşün.','Bükülmüş uç örsün üstüne düz yatar mı?',0)),
  (['Kaç tavda bitirdin?'],('Yedi. Sizin dördünüze göre çok.','İlk kancam **on iki** tavdı, eğriydi, anam mutfağa astı.','Acele edip soğuk vurmaktansa çok tav iyidir.',1),('Dörtten sonra saymadım, soğukken de vurdum.','Kıvrımın dışına tırnağını sür, çatlak var mı?','Soğuk vuruş gizli çatlak bırakır.',0))),tag='Yap')

# ───────── 6
karbon=D('karbon','Bir bıçağın içinde',8,
 A('Neden çelik sertleşir de demir sertleşmez?',
  T('Geçen hafta kancayı kovaya attın, sonra vidayı sıkarken **bükülebildi**. Bugün aynı şeyi bir bıçakla yapacaksın; bu kez cam gibi olacak. Fark içeride.',**ODA,a=kisi(140,246,t='sen'),b=kisi(340,246,t='Kâmil Usta',**USTA)),
  T('Demir atomları **düzenli sıralar** hâlinde dizilir. Üstüne bastırınca sıralar birbirinin üzerinde kayar: çubuk bükülür.',yeni=1,**kri('demir','soğuk: karbon köşede toplanmış')),
  T('800 dereceye yaklaşınca sıralar açılır, küçük karbon atomları **her yere dağılır**. Çayda eriyen şeker gibi.',yeni=1,**kri('sicak','sıcak: karbon dağıldı')),
  T('Birden soğutursan karbon kaçamaz, sıraların arasına **sıkışır**. Sıralar eğrilir, artık kayamaz. Çelik sertleşti.',yeni=1,**kri('sert','birden soğudu: karbon hapis'))),
 B('adim','Üç durak',
  T('Bir bıçağa sertlik vermek tek hareket değil, **üç durak**. Sırası bozulursa bıçak ya yumuşar ya kırılır.',a=kt(90,145,'dinlendir',130,70,z1=20),b=kt(240,145,'su ver',130,70,z1=20),c=kt(390,145,'menevişle',130,70,z1=20),d=ok(158,145,172,145),e=ok(308,145,322,145)),
  ZZ('Dinlendirme','Dövmek taneleri büyütür. Kiraz rengine ısıt, **havada** soğut; üç kez. Taneler küçülür, bıçak kırılgan olmaz.',i='üç kez',**bic(3,c='#c5301a')),
  ZZ('Su verme','Yeniden **770 derecenin** az üstüne: mıknatıs artık yapışmaz. Bekletmeden ılık yağa. Adı su verme, ama bıçak çeliği çoğunlukla yağa girer.',i='birden soğut',a=ob('dvdal',240,145)),
  ZZ('Meneviş','Şimdi cam gibi sert. Fırında **200 derecede** iki saat, iki kez. Karbonun birazı gevşer: az yumuşar, çok sağlamlaşır.',i='geri ver',**kri('menevis','karbonun bir kısmı kurtuldu')),giris=1),
 B('soru','Neden, neden?',
  ZZ('Neden suya değil de yağa?','Su çok **hızlı** soğutur. Dışı büzülürken içi hâlâ şişkin kalır, ağız çatlar. Yağ daha yumuşak soğutur; bu çeliğe o hız yeter.',a=cb(140,170,'su','çatlatabilir','#6fa9c4',y=230),b=cb(340,100,'yağ','yeter','#b08a3a',y=230)),
  ZZ('Mıknatıs neden bırakıyor?','770 derecede demir **mıknatıslığını** kaybeder. Ustanın bedava termometresi: ipte bir mıknatıs değdirir. Bıraktıysa biraz daha ısıtır, sonra yağa.',**bic(3,c='#c5301a')),
  ZZ('Yumuşak çelik su alır mı?','Hayır; karbonu az, **sıkışacak bir şey yok**. Kancan bu yüzden bükülebiliyor. İyi ki de öyle: kırılan kanca istemezsin.',**kan(5))),
 tani('İçeride ne var?',
  q3('Bıçak yağdan çıktı. Usta **eğeyi** sürdü, eğe cam üstündeymiş gibi kaydı.',bic(5),['Sertleşmiş','Yumuşak kalmış','Yanmış'],'Eğe kayıyorsa bıçak eğe kadar sert. Şimdi hemen **menevişe**.',['','Yumuşak olsa eğe **ısırırdı**.','Yanan çelik ufalanır.']),
  q3('Aynı işlemi inşaat çubuğuna yaptın. Eğe rahatça **ısırıyor**.',ors(isi=20),['Karbonu az','Yağ sıcaktı','Meneviş eksikti'],'Karbon yoksa sıkışacak şey yok. İşlem doğru, **malzeme** yanlış.',['','Ilık yağ zaten istenir.','Meneviş yumuşatır, sertleştirmez.'])))

# ───────── 7
suver=D('su-ver','Yağın başında',10,
 A('Bir dakika, bütün iş',
  T('İki haftalık emek, sekiz saniyelik bir dalışa bağlı. Usta ışıkları kıstı. “Kimse konuşmasın. **Rengi göreceğim**.”',**ocak(g=.3,isi=800)),
  T('Yağ bitkisel, **50 derece** civarı: ılık yağ soğuktan daha akıcıdır, bıçağı eşit sarar. Yanında metal kapak durur. Tutuşursa kapak kapanır.',yeni=1,**duk(isaret='178,72,yağ|115,60,su')),
  T('Yanan yağa **su dökülmez**: su dibe iner, buharlaşır, alevi tavana fırlatır. Mutfakta da aynı kural.',yeni=1,a=kt(130,145,'kapağı kapat',190,80,'#dcefdf',z1=21),b=kt(350,145,'su dökme',190,80,'#f6d9cf',z1=21)),
  T('Bıçak yağa **uçtan ya da ağızdan**, dik girer. Yan yatarsa bir yüzü önce soğur, muz gibi eğilir. İçeride ileri geri oynat, sağa sola değil.',yeni=1,a=ob('dvdal',240,145))),
 A('Renkle geri ver',
  T('Fırın yoksa göz yine iş görür. Sertleşen parçayı zımparayla parlat, sırtından yavaşça ısıt. Yüzeyde ince bir **pas zarı** oluşur ve renk renk akar.',**renk(men=1)),
  T('Açık saman en **sert**: ustura, eğe. Kahve ve mor **darbe** yiyen işler: balta, keski. Mavi **esneyen** işler: yay, testere. Bu renklere meneviş denir.',yeni=1,**renk(men=1)),
  T('Mavi görünce geri dönülmez. Rengi beklediğin yere gelmeden **hemen** önce suya değdirip durdurursun. Bıçak için fırın daha güvenlidir.',yeni=1,**bic(6))),
 dict(t='dvsu',h='Su ver, geri ver',b='Karbonlu çelik',tur=[
  dict(b='**Mutfak bıçağı**: ağzını uzun tutsun, darbe yemeyecek. Meneviş saman renginde.',**{'is':'bicak'},men=[180,230],ex='Ağız sert, ama yere düşünce ikiye bölünmeyecek.'),
  dict(b='**Soğuk keski**: tepesine çekiç inecek, demir kesecek. Renk kahveyle mor arası.',**{'is':'keski'},men=[240,290],ex='Biraz sertlikten verdin, **darbeye** dayanır oldu.'),
  dict(b='**Yay**: her gün bin kez eğilip geri dönecek. Renk maviden griye.',**{'is':'yay'},men=[300,370],ex='Aynı çelik, aynı yağ. Yalnız son sıcaklık değişti ve bıçak yerine **yay** oldu.')]),
 fms('Meneviş rengi seç','Sert mi kalsın, yaylansın mı?',[('s','Saman: sert'),('m','Mor: darbe'),('y','Mavi: yay')],
  ('🪒','Ustura','s','Yalnız kılı keser, darbe yemez. Olabildiğince **sert**.','Ustura bir şeye çarpar mı?'),
  ('🪓','Balta ağzı','m','Oduna çarpar, budağa rastlar. **Dayanıklılık** ister.','Budağa çarpınca kırılsın mı?'),
  ('🪚','El testeresi','y','Kesiş sırasında **bükülür**, geri döner.','Testereyi eğince ne yapar?'),
  ('📏','Eğe','s','Başka çelikleri kazır; onlardan **sert** olmalı.','Kazıyan mı sert olur, kazınan mı?'),
  ('🔨','Zımba','m','Tepesine çekiç iner.','Çekiç yiyen iş hangisiydi?')),tag='Yap')

# ───────── 8
hurda=D('hurda','Hurdalıkta gözün açılsın',8,
 A('Her demirin bir kıvılcımı var',
  T('Usta kamyonetle seni hurdalığa götürdü. “Bıçak yatıyor burada, **görene**.” Etiket yok, damga yok. Demirin karbonunu nasıl bileceksin?',**ODA,a=kisi(140,246,t='sen'),b=kisi(340,246,t='Kâmil Usta',**USTA)),
  T('Taş motoruna hafif değdir, **kıvılcıma** bak. Az karbonda uzun, düz, sakin çizgiler çıkar.',yeni=1,**kiv(0,'az karbon: uzun, düz')),
  T('Orta karbonda çizgilerin ucunda **çatallar** belirir.',yeni=1,**kiv(1,'orta karbon: çatallı')),
  T('Çok karbonda çizgi kısa, her yerde **yıldız** patlar. Kıvılcımın yıldızı yanan karbondur. Bu, bıçak çeliğidir.',yeni=1,**kiv(2,'çok karbon: yıldızlı'))),
 B('kartlar','Raf raf hurda',
  F('Kamyon ve kamyonet makası. Kalın, karbonlu, bol. Türkiye’de birçok bıçak ustasının **ilk çeliği**. Eskisinde gizli çatlak olabilir, iyice bak.','makas','Yaprak yay','iyi'),
  ZZ('Eski eğe','Karbonu yüksek. Önce kızdırıp **yavaş soğutarak** yumuşatırsın, dişlerini taşlarsın, sonra döversin. Yeni ucuz eğelerin yalnız yüzü serttir.',i='iyi',a=ob('dvuc',240,145,tek=1)),
  ZZ('İnşaat çubuğu','Nervürlü demir. Karbonu az, içi **tutarsız**. Kanca ve maşa olur, bıçak olmaz.',i='kancaya',a=ob('dvuc',240,145,tek=0)),
  ZZ('Galvanizli boru','Üstü çinko kaplı, gri ve pullu parlar. Ocakta çinko **duman** olur; ateş, titreme, öksürük yapar. Ocağa girmez, bitti.',i='yasak',a=kt(240,145,'galvaniz\nocağa girmez',260,110,'#f6d9cf',z1=24)),
  ZZ('Yeni çelik','Bıçak çeliği satan yerlerden bir lama. Ne olduğu **yazar**, su verme tarifi bellidir. Sonunda usta da ilk bıçağı bundan yaptırdı.',i='en rahatı',**bic(0))),
 fms('Hurdadan seç','Bıçak için mi, kanca için mi, yerinde mi kalsın?',[('b','Bıçağa'),('k','Kancaya'),('d','Dursun')],
  ('🚚','Kamyon makası, çatlağı yok','b','Yay çeliği su alır. **Kalın**; önce uzatacaksın, kolun ağrıyacak.','Yayın karbonu nasıldı?'),
  ('🏗️','Artmış inşaat çubuğu','k','Kıvılcımı uzun ve düz. **Sertleşmez**, güzel bükülür.','Kıvılcımı nasıldı?'),
  ('🚿','Çinko kaplı su borusu','d','Dumanı **hasta eder**.','Üstündeki gri pul ne?'),
  ('📐','Dedenden kalma eğe','b','Önce yumuşat, dişini taşla. Kıvılcımı **yıldızlı**.','Eğe neden sert?'),
  ('🛢️','Kapalı, içinde ne olduğu bilinmeyen tüp','d','Kapalı kap ısınınca **patlar**. Dokunma, görevliye söyle.','İçinde ne var?')))
