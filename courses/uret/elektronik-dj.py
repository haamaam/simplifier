from kur import *
import elektronik_ek as EK
K='#b5302a';Y='#2f7d43';OR='#b85a00';M='#2f6fa3'
ID='elektronik-dj'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Elektronik müzik ve DJ’lik',sub='',cat='kultur',icon='🎧',theme='mavi',hero='dj',flag=True,review=[],units=[]),ensure_ascii=False))
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',17),**k)
GEC=dict(zf=ob('fon',240,145,z=-9,c='#3a2f55'),zz=ob('zemin',240,238,z=-8,c='#241c38'))
SOK=dict(zf=ob('fon',240,145,z=-9,c='#dcebf5'),zz=ob('zemin',240,238,z=-8,c='#b8a888'))
def sen(x=120,**k): return kisi(x,238,**dict(dict(c='#c8773a',t='sen',tc='#fff'),**k))
def dal(x,d,t,**k): return ob('djdalga',x,120,d=d,t=t,w=120,n=2,**k)

ses=D('ses','Makineden ses',9,
 A('Titreşen elektrik',
  T('Kulaklıktan gelen o derin basın arkasında tel, tahta, nefes yok. Bir devre saniyede 55 kez ileri geri gidiyor, hoparlör onunla birlikte **titriyor**. Elektronik müzik burada başlar.',a=ob('djdalga',240,120,d='sine',w=380,n=4,h=44,akar=1,c='#8a5fd0')),
  T('**Sinüs**: en yalın dalga. Yuvarlak, derin, köşesiz. Kulüplerdeki alt bas budur.',ses='djsin',yeni=1,a=ob('djdalga',240,120,d='sine',w=340,h=44)),
  T('Çoğu ses tek nota gibi duyulur ama içinde daha ince, gizli sesler de taşır: **üst tınılar**. **Testere** dalgasında hepsi var: vızıltılı, dolu, parlak.',ses='djsaw',a=dict(d='saw',c=OR)),
  T('**Kare**: üst tınıların yarısı eksik. İçi boş, eski oyun konsolu gibi.',ses='djkare',a=dict(d='square',c=Y))),
 A('Sesi yontmak',
  T('**Filtre** bir kapıdır: parlak tınıları keser ya da bırakır. Dinle; aynı testere dalgası, yalnız kapı açılıp kapanıyor. Bir parçadaki “geliyor, geliyor” hissi çoğu zaman budur.',ses='djfiltre',a=ob('djdalga',100,120,d='saw',w=130,c=OR,t='testere'),o=ok(180,120,240,120),f=kt(310,120,'filtre',110,70,'#fdf0cf'),b=ob('djdalga',420,120,d='sine',w=90,n=1.5,t='koyu')),
  T('**Zarf** sesin zaman içindeki biçimidir: ne kadar çabuk yükselir, ne kadar uzun söner. Piyano vurur ve söner; yaylı **kabararak** gelir. Baştaki yükselişe **atak** denir.',yeni=1,z1=ob('cizgi',60,190,x2=80,y2=70,w=5,c=M),z2=ob('cizgi',80,70,x2=200,y2=190,w=5,c=M),y1=yazi(130,225,'vurur, söner',17),z3=ob('cizgi',280,190,x2=380,y2=70,w=5,c=OR),z4=ob('cizgi',380,70,x2=440,y2=190,w=5,c=OR),y2=yazi(360,225,'kabarır',17)),
  G('Dalga, filtre, zarf: bir **synthesizer** bu üçünü üreten kutudur. Bu, 1960’ların kablolu Moog’u; her ses, kabloları elle takarak **kurulurdu**.','djm-moog'),
  T('O yıllarda New York’taki Columbia-Princeton stüdyosunda iki Türk besteci de çalıştı: **Bülent Arel** ve **İlhan Mimaroğlu**. Dans müziği değil, saf ses bestelediler.',yeni=1,**SOK,a=kisi(150,238,c='#3a4a6a',ceket=1,t='Arel'),b=kisi(330,238,c='#5a4a3a',ceket=1,t='Mimaroğlu'),m=ob('djdalga',240,60,d='sine',w=200,h=20,akar=1))),
 dict(t='djsentez',h='Duyduğunu kur',tur=[
  dict(b='**Kulüp bası.** Göğüste hissedilen, köşesiz bir ses. Kulaklıkla **hedefi** dinle, dört ayarı bul.',h=dict(d='sine',k=30,a=0,s=45),m=45,ex='Sinüste filtre pek bir şey değiştirmez; kesecek üst tınısı yok. Eski davul makinelerinin uzun bası da bir **sinüs** kuyruğudur.'),
  dict(b='**Parlak ve kısa.** Sivri bir “pınk”.',h=dict(d='saw',k=75,a=0,s=15),m=57,ex='Kısa zarf, açık filtre: ritim çalan synthesizer’ların çoğu böyle kurulur.'),
  dict(b='**Uzaktan gelen koro.** Yavaş açılıyor, uzun sönüyor, koyu.',h=dict(d='saw',k=35,a=75,s=80),m=57,ex='Buna **pad** denir. Arkada durur, dinlediğini fark etmezsin; susunca oda boşalır.')],
  ex='Artık bir parçada duyduğun sesi dört soruyla sökebilirsin: hangi dalga, ne kadar parlak, nasıl başlıyor, nasıl sönüyor?'),
 S('Parça boyunca aynı nota tekrarlıyor ama gittikçe **yaklaşıyor** gibi. Prodüktör neyi çeviriyor?'.replace('**',''),['Filtreyi yavaşça açıyor','Parçayı hızlandırıyor','Notayı inceltiyor'],'Uzaktan gelen seste tizler havada ve duvarda kaybolur. Filtreyi açınca beyin bunu “yaklaşıyor” diye okur.'),tag='Yap')

adim=D('adim','On altı kutu',9,
 A('Davulcusuz davul',
  G('**Roland TR-808**, 1980. Alttaki on altı renkli düğme bir ölçüyü on altı eşit adıma böler. Düğmeye basarsan o adımda davul çalar. Nota bilmek gerekmez.','djm-808'),
  T('Gerçek davula benzemediği için az sattı, üretimi 1983’te bitti. İkinci elde ucuzladı; onu **parası olmayan gençler** aldı. Hip-hop ve teknonun sesi böyle doğdu.',a=kt(120,110,'stüdyolar:\n“gerçekçi değil”',200,84,'#f0cfc8'),b=kt(360,110,'ikinci el:\n“bu ses ne!”',200,84,'#d9f0dd'),o=ok(224,110,256,110)),
  T('Dört kutu bir **vuruş** eder; dört vuruş bir **ölçü**. Hız dakikadaki vuruştur: **BPM**. Her vuruşta bas davul varsa adı “four on the floor”, yani yere dört.',yeni=1,ses='djdort',a=ob('djadimlar',240,120,v=dict(kk='x...x...x...x...'),h=52,ak=1,t='her dört kutuda bir')),
  T('Kutulara konan sesler: kalın **bas davul**, **alkış**, sert **trampet**, kısa “tıs” diyen **kapalı zil**, uzun “tsss” diyen **açık zil**. Sırayla dinle.',yeni=1,ses='djvur',a=ob('djadimlar',240,120,v=dict(kk='x...............',al='...x............',sn='......x.........',hh='.........x......',oh='............x...'),h=34,ak=1)),
  T('Vuruşlar **1, 5, 9 ve 13.** kutularda başlar; ikinci vuruş demek, 5. kutu demek. İki vuruşun tam ortası 3, 7, 11 ve 15. kutulardır.',yeni=1,a=ob('djadimlar',240,120,v=dict(kk='x...x...x...x...',oh='..x...x...x...x.'),h=52,ak=1,t='vuruşlar ve ortaları'))),
 dict(t='djadim',h='Kalıbı kur',tur=[
  dict(b='**House.** Bas davul her vuruşta. Alkış **2. ve 4.** vuruşta. Açık zil her iki vuruşun **tam ortasında**.',v=dict(kk='x...x...x...x...',al='....x.......x...',oh='..x...x...x...x.'),bpm=124,ex='Bas “yere bas” der, aradaki zil “kaldır”. Dizin bu ikisi arasında gidip gelir; dans dediğimiz şey bu boşlukta olur.'),
  dict(b='**Kulakla.** Hip-hop hızında bir kalıp. Zil açık; bas ile trampeti duyarak yerleştir.',v=dict(k8='x.....x...x.....',sn='....x.......x...',hh='x.x.x.x.x.x.x.x.'),acik=['hh'],dinle=1,bpm=88,ex='Trampet yine 2 ve 4’te ama bas artık **düzensiz**. Yere dört basmak yürütür; bu ise baş sallatır.')],
  ex='İki kalıp, aynı on altı kutu. Türlerin çoğu, bu kutuların **hangilerinin boş** kaldığıdır.'),
 A('Dört türün imzası',
  T('**House**, 120–126 BPM. Bas davul her vuruşta, 2 ve 4’te alkış, araya sıcak **akorlar**, yani birlikte basılan notalar girer.',ses='djhouse',a=ob('djadimlar',240,120,v=dict(kk='x...x...x...x...',al='....x.......x...',oh='..x...x...x...x.'),h=44,ak=1,t='house')),
  T('**Tekno**, 125–140 BPM. Bas davul yine her vuruşta, ama akor yerine tek notaya takılmış bir **bas** ve makine gibi ziller.',ses='djtechno',a=dict(v=dict(kk='x...x...x...x...',hh='x.xxx.xxx.xxx.xx'),t='tekno')),
  T('**Hip-hop**, 80–100 BPM. Bas davul seyrek ve **düzensiz**, trampet 2 ve 4’te. Zil hafif **sallanır**: her ikinci vuruşu biraz geç gelir, insan çalıyor gibi olur.',ses='djhiphop',a=dict(v=dict(k8='x......x..x.....',sn='....x.......x...',hh='x.x.x.x.x.x.x.x.'),t='hip-hop')),
  T('**Drum and bass**, 165–180 BPM. Trampet kırık kırık koşar; altındaki bas onun **yarı hızında** ağır ağır yürür.',ses='djdnb',a=dict(v=dict(kk='x.........x.....',sn='....x..x.x..x..x',hh='x.x.x.x.x.x.x.x.'),t='drum and bass'))),
 dict(t='tani',h='Üç saniyede tür',tur=[
  dict(b='Önce ayağınla vuruşu bul, sonra karar ver.',ses='djtechno2',a=dict(a=ob('djplak',240,125,w=80,c='#8a919e',hiz=4)),o=['Tekno','Hip-hop','Drum and bass'],ex='Yere dört, 130’un üstünde hız, tek notaya kilitli bas: **tekno**. Melodi değil, hipnoz ister.',no=['','Hip-hop yavaştır ve bas davulu düzensizdir.','Drum and bass’ta trampet kırık kırık koşar.']),
  dict(b='Ya bu?',ses='djdnb2',a=dict(a=ob('djplak',240,125,w=80,c='#2f7d43',hiz=6)),o=['Drum and bass','House','Tekno'],ex='170 dolayı hız, **kırık** davul, altında yarı hızda bas. İngiltere’de 90’larda, hızlandırılmış funk davullarından doğdu.',no=['','House her vuruşa düzenli basar.','Teknoda bas davul hiç şaşmaz.']),
  dict(b='Bu hangisi?',ses='djhiphop2',a=dict(a=ob('djplak',240,125,w=80,c='#c0561f',hiz=1.6)),o=['Hip-hop','Drum and bass','House'],ex='90 dolayında BPM, zilde hafif **sallanma** (swing): çift kutular biraz geç geliyor.',no=['','Hız bunun iki katı olurdu.','House dakikada 120’nin üstündedir.']),
  dict(b='Son bir tane.',ses='djhouse2',a=dict(a=ob('djplak',240,125,w=80,c='#8a5fd0',hiz=3)),o=['House','Tekno','Hip-hop'],ex='Tekno gibi yere dört, ama daha yavaş, alkışlı ve **akorlu**. İçinde hâlâ disko ve **gospel**, yani siyah kiliselerinin koro müziği duyulur.',no=['','Teknoda böyle sıcak akorlar enderdir.','Bas davul her vuruşta; hip-hopta öyle değil.'])]),
 S('Bir arkadaşın “bu parça ruhsuz, makine gibi” diyor. Hızı ve sesleri değiştirmeden ilk neyi denersin?',['Bazı vuruşları biraz geç çaldırmayı','Bas davulun sesini açmayı','Parçayı iki kat uzatmayı'],'Buna **swing** denir. İnsan davulcu kutunun tam ortasına vurmaz; birkaç milisaniyelik gecikme makineyi yürütür.'),tag='Yap')

dogus=D('dogus','Bodrumdan doğan müzik',9,
 A('Bronx, 1973',
  G('**DJ Kool Herc**. 11 Ağustos 1973’te Bronx’ta, kız kardeşi Cindy’nin düzenlediği partide çaldı. Şunu gördü: insanlar en çok şarkının **davul kaldığı** yerde dans ediyor.','djm-herc'),
  T('O yer yalnız birkaç saniye sürer: **break**. Herc aynı plaktan iki tane aldı. Biri break’in sonuna gelince ötekini başa sardı. Beş saniye, beş dakika oldu.',ses='djbreak',a=ob('djplak',130,120,w=80,t='1. plak: break',hiz=3),b=ob('djplak',350,120,w=80,t='2. plak: başa sar',c='#3fb6c9',hiz=-3),o=ok(215,70,265,70,c=OR,iki=1)),
  T('**Hip-hop** böyle doğdu: iki pikap bir çalgıya dönüştü. Uzayan break’in üstünde dans edenlere “break boy”, konuşana “MC” dendi.',yeni=1,**GEC,a=kisi(90,238,c='#c8372d',el=1,t='MC',tc='#fff'),p=ob('djplak',200,190,w=34),q=ob('djplak',290,190,w=34,c='#3fb6c9'),b=kisi(400,238,c='#3f8a6a',adim=1,t='b-boy',tc='#fff'))),
 A('Chicago ve Detroit',
  T('12 Temmuz 1979, Chicago. Bir beysbol maçında binlerce **disko plağı** patlatıldı. Rock dinleyicilerinin bir bölümü diskodan bıkmıştı. Kısa sürede disko radyolardan **silindi**.',**SOK,p=ob('djplak',240,150,w=60,c='#d99ac0'),x=ob('carpi',240,150,w=44)),
  G('Ama kulüplerde sürdü. Chicago’da **Frankie Knuckles**, Warehouse adlı kulüpte eski diskoları uzatıp altına davul makinesi koydu. Plakçılar o plakları kulübün adıyla ayırdı: **house**.','djm-knuckles'),
  G('**Kraftwerk**. Düsseldorflu dört kişi; “robotuz” dediler, müziği makineye çaldırdılar. Detroit’te üç lise arkadaşı, Atkins, May ve Saunderson, bunu funk ile birleştirdi: **tekno**.','djm-kraftwerk'),
  T('1989’da Berlin Duvarı yıkılınca doğuda binlerce **sahipsiz** bodrum kaldı. Eski bir mağazanın kasa dairesinde Tresor açıldı. Detroit’in müziği orada ikinci evini buldu.',yeni=1,**GEC,a=ob('bina',110,238,w=120,h=150,c='#6a6a78'),b=kt(330,190,'kasa dairesi',190,90,'#8a8f9a'),p=ob('djplak',330,100,w=40))),
 A('Yanlış makine',
  G('**TB-303**, 1981. Tek başına çalan gitaristlere sahte basçı olsun diye yapıldı. Kimseyi inandıramadı, üretimi 1984’te bitti, ikinci elde çok ucuza düştü.','djm-303'),
  T('Chicago’da üç genç, Phuture, birini alıp düğmelerini **çalarken** çevirdi. Çıkan cıvıldayan sese **acid** dendi. Tasarımcının hiç düşünmediği bir kullanım bir tür yarattı.',ses='djacid',a=ob('djdalga',240,120,d='saw',w=380,n=6,h=40,akar=1,c='#c9b400'))),
 dict(t='fmsort',q='Bu gece neredesin?',b='Yalnız gördüğün ve duyduğun şeyin **tarifi** var. Hangi şehirdeki partidesin?',bins=[dict(k='n',n='New York'),dict(k='c',n='Chicago'),dict(k='d',n='Detroit')],items=[
  dict(i='🔁',t='1975, mahalle salonu. İki pikapta aynı plak dönüyor, biri mikrofonda kalabalığı coşturuyor, ortada dans yarışı var.',a='n',ex='Uzayan break, MC, b-boy: **hip-hop**. Grandmaster Flash aynı işi plağa işaret koyarak kusursuzlaştırdı.',no='Herc iki aynı plağı hangi şehirde kullanıyordu?'),
  dict(i='🪩',t='1982, bir kulüp. Uzatılmış eski disko şarkıları çalıyor, altlarına davul makinesi eklenmiş.',a='c',ex='Knuckles’ın Warehouse geceleri: **house**.',no='Disko radyodan silinince hangi kulüpte yaşadı?'),
  dict(i='🤖',t='1987. Söz neredeyse yok. Robot gibi soğuk melodiler, altında funk gibi kıvrılan bir bas.',a='d',ex='**Tekno**. Derrick May’in tarifi: George Clinton ile Kraftwerk’in bir **asansörde** mahsur kalması.',no='Kraftwerk’i funk ile kimler birleştirdi?'),
  dict(i='🟡',t='1987. Bas davul her vuruşta. Bas cıvıldıyor, çalarken bir koyulaşıp bir parlıyor.',a='c',ex='Phuture’un “Acid Tracks” plağı, 1987.',no='303’ün düğmelerini çalarken çeviren Phuture hangi şehirdendi?')]))

esle=D('esle','İki plak, tek davul',10,
 A('DJ ne yapar?',
  G('İki çalar, ortada iki sesi karıştıran **mikser**. Biri salona çalarken öteki yalnız **kulaklıkta** çalar. DJ sıradakini orada hazırlar; salon farkına varmadan geçer.','djm-kurulum'),
  T('Hazırlamak iki iştir. Önce **hız**: iki parçanın BPM’i eşitlenir. Sonra **faz**: vuruşlar üst üste getirilir. İkisi tutmazsa salon bunu “ayak sesi” gibi duyar.',ses='djkayma',a=ob('djadimlar',240,80,v=dict(kk='x...x...x...x...'),h=44,t='A'),b=ob('djadimlar',240,180,v=dict(kk='.x....x....x....'),h=44,t='B: hem hızı hem yeri başka')),
  G('Hızı bu sürgü değiştirir: **pitch**. Rakamlar yüzdedir. Pikapta hızla birlikte **ton** da değişir, bu yüzden büyük farklar sesi bozar.','djm-pitch'),
  T('Faz için plak parmakla hafifçe **itilir** ya da yavaşlatılır. Hız eşitse bir kez itmek yeter. Hız eşit değilse sonsuza kadar iter durursun.',yeni=1,p=ob('djplak',240,130,w=90,hiz=3),o=ok(330,60,372,110,'ileri it',c=OR,tx=40))),
 dict(t='djesle',h='Oturt',tur=[
  dict(b='A salonda, B kulaklığında. **Önce hız** sürgüsüyle BPM’leri eşitle, **sonra** iterek vuruşları sarı çizgide buluştur.',a=124,c=128,ex='Dört BPM’lik fark yaklaşık yüzde üç. Kulak bu kadar ton değişimini çoğu parçada **fark etmez**.'),
  dict(b='Şimdi B daha **yavaş** bir parça.',a=126,c=122,ex='Hız önce, faz sonra. Tersini yapan her düzeltmeyi iki kere yapar.'),
  dict(b='**Gözün kapalı.** Göstergeler yok. Ayak sesi hızlanıyorsa hızlar farklı; hep aynı aralıksa yalnız faz kaymış.',a=124,c=127,kor=1,ex='Bugünün çalarlarında **SYNC** düğmesi bunu bir saniyede yapar. Ama vuruşu yanlış okuduğunda seni kurtaran, kulağındır.')],
  ex='Bunun adı **beatmatch**. Gerçek öğrenme süresi günler değil haftalardır; her gün on dakika yeter.'),
 dict(t='tani',h='Kulaklıktan rapor',tur=[
  dict(b='İki bas davul **üst üste başladı**. Yirmi saniye sonra ayak sesi gibi dağıldı. Neyi düzeltirsin?',a=dict(a=ob('djplak',130,130,w=70,t='A',hiz=3),b=ob('djplak',350,130,w=70,t='B',c='#3fb6c9',hiz=3.3)),o=['Hızı','Fazı','Sesin yüksekliğini'],ex='Zamanla **artan** fark hız farkıdır. İtersen yirmi saniye daha kazanırsın, o kadar.',no=['','Faz baştan doğruydu.','Yükseklik vuruşun yerini değiştirmez.']),
  dict(b='Baştan beri **hep aynı** aralıkla çift vuruş duyuyorsun: “ta-tak, ta-tak”. Değişmiyor.',a=dict(a=ob('djplak',130,130,w=70,t='A',hiz=3),b=ob('djplak',350,130,w=70,t='B',c='#3fb6c9',hiz=3)),o=['Fazı','Hızı','Hiçbirini'],ex='Aralık sabitse hızlar **eşit**. Bir kez it, bitsin.',no=['','Hız farklı olsa aralık durmadan değişirdi.','Salon bu çift vuruşu duyar.']),
  dict(b='Vuruşlar kusursuz ama alkışlar **ters** düşüyor: A’da alkış varken B’de yok.',a=dict(a=ob('djadimlar',240,80,v=dict(al='....x.......x...'),h=44,t='A'),b=ob('djadimlar',240,180,v=dict(al='x.......x.......'),h=44,t='B')),o=['B bir vuruş kaymış','B çok hızlı çalıyor','B’nin tonu yanlış'],ex='Vuruş tuttu ama **“bir”** tutmadı. B’yi 1. vuruşta başlatman gerekirdi. Sıradaki dersin konusu bu.',no=['','Hız farkında vuruşlar da dağılırdı.','Ton vuruşun yerini etkilemez.'])]),
 S('1975’ten, davulcunun **elle** çaldığı bir plağı SYNC ile eşledin. Yarım dakika sonra vuruşlar dağıldı. Neden?',['Davulcunun hızı oynuyor, SYNC onu sabit sayıyor','Eski plaklar yeni parçalardan daha kısık','İki parçanın tonu birbirine uymuyor'],'SYNC çoğu zaman parçaya **tek bir hız** yazar. Makineyle yapılmış parçada haklı çıkar; insan eli ise bir hızlanır bir yavaşlar. Orada kulağın gerekir.'),tag='Yap')

gecis=D('gecis','Görünmez geçiş',10,
 A('Müzik cümleyle konuşur',
  T('Dört vuruş bir ölçü, sekiz ölçü bir **cümle**: 32 vuruş. Dans müziğinde yeni bir şey neredeyse hep yeni cümlenin **ilk vuruşunda** olur. Saymayı bilen geleceği bilir.',a=kt(75,110,'1–8',90,70,'#8db7da'),b=kt(185,110,'9–16',90,70,'#a9c9e3'),c=kt(295,110,'17–24',90,70,'#cfdfec'),d=kt(405,110,'25–32',90,70,'#f0b48a'),y=yazi(240,190,'ölçüler: her kutu bir cümle',18)),
  G('Plağa yandan bak: koyu ve parlak **halkalar** var. Dolu yerler ile seyrek yerler oluğun biçimini değiştirir. DJ’ler break’i böyle **gözle** bulur.','djm-plak'),
  T('Çoğu dans parçasının başında ve sonunda yalnız **davul** vardır. Bestecinin DJ’e bıraktığı koridordur: iki parça orada üst üste biner.',yeni=1,a=kt(80,80,'davul',110,54,'#cfdfec'),a2=kt(240,80,'melodi',200,54,'#8db7da'),a3=kt(400,80,'davul',110,54,'#cfdfec'),b=kt(400,180,'davul',110,54,'#f6d3bb'),o=ok(400,110,400,150,c=OR),y=yazi(200,186,'B burada girer',18,OR))),
 A('Bir salonda bir bas',
  T('Mikserde her kanalın üç düğmesi var: **tiz, orta, bas**. İki parçanın tizleri birlikte yaşar. İki **bas** yaşayamaz: birbirini boğar, ses çamura döner.',a=kt(120,60,'tiz',120,46,'#d9f0dd'),b=kt(120,125,'orta',120,46,'#fdf0cf'),c=kt(120,190,'bas',120,46,'#f0cfc8'),a2=kt(350,60,'tiz',120,46,'#d9f0dd'),b2=kt(350,125,'orta',120,46,'#fdf0cf'),c2=kt(350,190,'bas',120,46,'#f0cfc8'),x=ob('carpi',235,190,w=18),t=ob('tik',235,60,w=16)),
  T('Çözüm **bas değiş tokuşu**: yeni parça bası kapalı girer. Cümle başında eskisinin bası kapanır, yenisininki **aynı anda** açılır. Pist bunu taze bir güç gibi hisseder.',c2=dict(t='bas: kapalı',c='#e2d8c4'),x=None,o=ok(185,190,285,190,'değiş',c=OR))),
 dict(t='djgecis',h='Canlı geçiş',b='46 saniyen var. B’nin basını **kapat**, 2. bloğun başında B’yi **başlat**, 3. bloğun başında basları **değiştir**, sonra A’yı kapat.',ex='Bütün iş dört düğmeye basmaktı; zor olan **ne zaman**. Yeni başlayanların çoğu erken basar. Cümleyi bekleyen, on yıldır çalıyor gibi duyulur.'),
 A('İki parça anlaşır mı?',
  T('Her parçanın bir **tonu** vardır: melodinin dönüp dinlendiği nota ve ona uyan notalar. Ortak notası çok olan tonlar birlikte güzel duyulur. **Dinle.**',ses='djuyum',a=ob('djplak',130,130,w=70,t='8A'),b=ob('djplak',350,130,w=70,c='#3fb6c9',t='9A')),
  T('Ortak notası az olan iki ton birbirine sürter; ses titrek ve **ekşi** gelir. Dinle, farkı duyacaksın.',ses='djcatis',b=dict(c='#c8372d',t='3A')),
  T('DJ programı tonu saat kadranı gibi yazar: 1’den 12’ye, yanında A ya da B. Uyanlar: **komşu sayı, aynı harf** ya da **aynı sayı, öteki harf**.',yeni=1,m=kt(240,110,'8A',90,64,'#fdf0cf'),a=kt(90,110,'7A',90,64,'#d9f0dd'),b=kt(390,110,'9A',90,64,'#d9f0dd'),c=kt(240,220,'8B',90,54,'#d9f0dd'),o1=ok(190,110,142,110,c=Y),o2=ok(290,110,338,110,c=Y),o3=ok(240,148,240,186,c=Y))),
 dict(t='tani',h='Tonlar tutuyor mu?',tur=[
  dict(b='Salonda **12A** çalıyor. Melodiler üst üste binecek. Hangisini hazırlarsın?',a=dict(a=ob('djplak',130,130,w=70,t='12A',hiz=3),b=ob('djplak',350,130,w=70,c='#3fb6c9',t='?')),o=['1A','6A','11B'],ex='Saat kadranında 12’den sonra **1** gelir; ikisi komşudur.',no=['','Kadranda tam karşısı; en uzak yer.','Komşu sayı ama harfi de değişmiş. İkisi birden değişmez.']),
  dict(b='Bu geçişi dinle. Vuruşlar yerinde ama bir şey **ters**. Ne?',ses='djcatis',a=dict(a=ob('djplak',130,130,w=70,t='A',hiz=3),b=ob('djplak',350,130,w=70,c='#c0561f',t='B',hiz=3)),o=['Tonlar çatışıyor','Hızlar farklı','B’nin sesi kısık'],ex='Sayılara bakmadan da duyulur: titreyen, ekşi bir ses.',no=['','Hız farklı olsa vuruşlar dağılırdı.','İkisi de rahatça duyuluyor.']),
  dict(b='Çok istediğin parça **3A**, salonda **8A** var. Yine de çalacaksın. Nerede geçersin?',a=dict(a=ob('djplak',130,130,w=70,t='8A',hiz=3),b=ob('djplak',350,130,w=70,c='#c8372d',t='3A')),o=['İkisinde de yalnız davul varken','İki melodi üst üste binerken','İki vokal aynı anda söylerken'],ex='Ton notalarda yaşar. Davulun melodisi yok; **yalnız davul** çalan koridorda çatışacak bir şey kalmaz.',no=['','Çatışan notalar tam orada duyulur.','Vokal de melodidir; o da çatışır.'])]),
 S('Yeni parçanın vokali, eskisinin vokaliyle aynı anda başladı. Kural olarak ne yanlış?',['İki ön plan yarışıyor','İki vokal daima yanlış tondadır','Vokalli parça hiç çalınmaz'],'Bas için geçerli olan söz için de geçerli: aynı anda **bir** kişi konuşur. Vokali, ötekinin çalgısal bölümüne denk getir.'),tag='Yap')

pist=D('pist','Pisti okumak',9,
 A('Gece bir hikâyedir',
  T('Yeni başlayan en iyi on parçasını **ilk yarım saatte** çalar. Gerisi iniş olur. Oysa gecenin bir eğrisi var: ısın, yüksel, doruk, bırak.',a=ob('cizgi',50,210,x2=160,y2=180,w=6,c=M),b=ob('cizgi',160,180,x2=310,y2=70,w=6,c=M),c=ob('cizgi',310,70,x2=370,y2=80,w=6,c=OR),d=ob('cizgi',370,80,x2=440,y2=170,w=6,c=M),y1=yazi(90,240,'22.00',16),y2=yazi(340,240,'01.00',16),y3=yazi(340,50,'doruk',17,OR)),
  T('İlk saatte iş, insanları dans ettirmek değil, **içeri sokup rahatlatmaktır**. Bara, sohbete yer bırakan DJ, bir sonrakine sıcak bir salon verir.',yeni=1,**GEC,a=kisi(120,238,c='#5a7a9a'),b=kisi(190,238,c='#9a5a7a',kad=1),c=kisi(350,238,c='#c8773a',t='sen',tc='#fff'),p=ob('djplak',420,200,w=30)),
  T('Sıradaki parça üç süzgeçten geçer. **Enerji**: saatin istediği kadar mı? **Hız**: fark en çok yüzde 6 mı? **Ton**: komşu sayı ya da öteki harf mi?',yeni=1,a=kt(90,120,'enerji\n1–5',130,90,'#fdf0cf'),b=kt(240,120,'hız\nen çok %6',130,90,'#cfe6f5'),c=kt(390,120,'ton\n8A → 9A',130,90,'#d9f0dd'))),
 dict(t='djset',h='Beş saatlik gece',b='Kutunda dokuz parça var. Beş anın her birine **bir** parça seç.',
  saat=[dict(ad='22.00',en=2,pist='sohbet ediyor, ayaklar kıpırdıyor'),dict(ad='23.00',en=3,pist='ilk dansçılar ortada'),dict(ad='00.00',en=4,pist='doldu'),dict(ad='01.00',en=5,pist='eller havada'),dict(ad='02.00',en=3,pist='gülümseyerek yavaşlıyor')],
  sandik=[dict(n='Kadife',bpm=118,ton='7A',en=2),dict(n='Ay Işığı',bpm=104,ton='2B',en=2),dict(n='Merdiven',bpm=121,ton='8A',en=3),dict(n='Limon',bpm=122,ton='1B',en=3),dict(n='Cam Tavan',bpm=125,ton='9A',en=4),dict(n='Kırmızı Hat',bpm=140,ton='9A',en=4),dict(n='Fırtına',bpm=128,ton='9B',en=5),dict(n='Çelik',bpm=130,ton='3A',en=5),dict(n='Sabah Vapuru',bpm=122,ton='9A',en=3)],
  ex='Üç süzgeçten geçirdin: **enerji, hız, ton**. Son söz yine pistindir. Plan bir haritadır; insanlar başka yere giderse haritayı bırak.'),
 karar('Pist boşaldı',
  dict(z='00.20',b='Çok sevdiğin **bilinmedik** bir parçaya geçtin. Pistin yarısı bara yürüdü.',a=dict(**GEC,s=sen(110),p=ob('djplak',190,200,w=30),h=ob('kalabalik',360,238,n=5,w=24)),
   o=[['Cümle bitince tanıdık bir ritme dönerim','Kesmedin, bekledin. İki dakikada yarısı geri geldi.'],['Hemen parçayı keserim','Ani sessizlik kalanları da durdurdu. İnsanlar **sana** baktı. Tanıdık bir parçayla toparladın.']]),
  dict(z='00.45',b='Biri kabine geldi, telefonunu uzatıyor: “**Bunu çalsana!**” Yavaş bir pop şarkısı.',a=dict(h=dict(n=10,x=375,w=17),m=kisi(260,238,c='#d98ac0',kad=1,el=1,t='istek',tc='#fff')),
   o=[['Gülümser, “bakarım” derim, akışı sürdürürüm','Kimseyi kırmadın. Gecenin sonunda, yavaşlarken gerçekten çaldın.'],['Hemen çalarım','Bir kişi mutlu, altmış kişi durdu.']]),
  dict(z='02.00',b='Mekân sahibi: “Bir saat **daha** çal, para aynı.”',a=dict(m=kisi(260,238,c='#3a4a6a',ceket=1,t='sahibi',tc='#fff'),h=None),
   o=[['Önce saatlik ücreti konuşuruz','“Tamam, yarısı kadar ekleyelim.” Baştan **yazılı** olsaydı bu konuşma hiç olmazdı.','son','İş'],['Bu seferlik olsun, çalarım','Ertesi hafta da “geçen sefer çalmıştın” dedi.','son','Gelenek']])),
 S('Senden önceki DJ salonu coşkulu bir dorukta bıraktı, sen başlıyorsun. İlk parça?',['Enerjisi yakın, hızı uyan bir parça','En sakin ısınma parçan','Salondaki herkesi şaşırtacak bambaşka bir hız'],'Devraldığın hikâyenin **ortasındasın**. İlk işin güven vermek; kendi yönüne birkaç parça sonra dönersin.'),tag='Yap')

basla=D('basla','Kendi odandan başla',8,
 A('Ne almalı?',
  T('Başlamak için pikap şart değil. Bilgisayar ya da telefon, ücretsiz bir DJ programı, sonra ikinci el bir **kontrolcü**: bilgisayara bağlanan, iki çarklı küçük masa. Asıl gerekli olan, iyi kapanan bir **kulaklık**.',a=kt(100,110,'1\nprogram',130,90,'#d9f0dd'),b=kt(240,110,'2\nkulaklık',130,90,'#fdf0cf'),c=kt(380,110,'3\nkontrolcü',130,90,'#cfe6f5')),
  G('Üretmek istiyorsan yol ayrı: önceleri, kaydettiğin sesi tuşlara dağıtan böyle bir **sampler** gerekirdi. Bugün aynı işi bilgisayarda **DAW** denen müzik programları yapıyor; ücretsiz olanları var.','djm-mpc'),
  T('İlk ay yalnız **on parça** ile çalış. Her birinin cümlelerini, break’ini, sonunu ezbere bil. Bin parçalık bir klasörü tanımayan, onunla bir şey anlatamaz.',yeni=1,a=ob('djplak',160,120,w=70,t='10 parça: tanıyorsun'),b=ob('djplak',350,120,w=40,c='#8a919e',t='1000 parça: ?'))),
 A('Kulağın yedeği yok',
  T('Sesin şiddeti **desibel** (dB) ile ölçülür. Konuşma 60, elektrikli süpürge 75, kulüp 100 dolayıdır. Üç desibel artınca kulağa gelen enerji **iki katına** çıkar.',a=ob('cubuk',100,210,h=90,w=60,c='#5f9f68',t='konuşma',d='60 dB'),b=ob('cubuk',240,210,h=112,w=60,c='#d9a62c',t='süpürge',d='75 dB'),c=ob('cubuk',380,210,h=150,w=60,c='#c8372d',t='kulüp',d='100 dB')),
  T('85 desibelde sekiz saat, **100 desibelde on beş dakika**. Her üç desibelde güvenli süre yarıya iner.',yeni=1,a=ob('cubuk',90,210,h=150,w=60,c='#5f9f68',t='85 dB',d='8 saat'),b=ob('cubuk',200,210,h=75,w=60,c='#d9a62c',t='88 dB',d='4 saat'),c=ob('cubuk',310,210,h=20,w=60,c='#d9791e',t='94 dB',d='1 saat'),d=ob('cubuk',420,210,h=6,w=60,c='#c8372d',t='100 dB',d='15 dk')),
  T('Çıkışta kulağın **çınlıyorsa** sınırı geçmişsindir. İç kulaktaki tüy hücreleri yenilenmez. Müzisyen tıpası sesi boğmaz, yalnız kısar; bir geceye iki kahve parası.',yeni=1,**GEC,a=sen(150),y=yazi(150,60,'zzzz…',26,'#ffd257'),b=kt(340,130,'tıpa: −15 dB\nsüre: 32 kat',200,90,'#d9f0dd'))),
 karar('İlk kayıt',
  dict(z='Pazar',b='Yarım saatlik ilk setini kaydettin. Dinledin: üç geçiş **kötü**.',a=dict(s=sen(110,tc='#1d1d22'),b=ob('belge',330,130,w=120,h=140,t='set 1')),
   o=[['Geçişleri not alır, yalnız onları çalışırım','Bir hafta sonra aynı üç geçiş temizdi. Kayıt, en dürüst öğretmendir.'],['Siler, bütün seti baştan çalarım','İkinci kayıtta aynı üç yerde yine takıldın. Bu kez **not aldın**.']]),
  dict(z='İki ay sonra',b='Seti internete koyacaksın. Parçalar **başkalarının**.',a=dict(b=dict(t='set 9')),
   o=[['Hakları gözeten bir platforma koyar, liste yazarım','Bir yapımcı adını listede görüp teşekkür etti, yeni parçasını yolladı.','son','Çevre'],['“Hepsi benim” diye koyarım','Kayıt iki günde kaldırıldı. Küçük çevrede adın böyle duyuldu.','son','Kısa yol']])),
 S('Prova odası 94 desibel: güvenli süre bir saat. 6 desibel kesen ucuz bir tıpa taktın. Süren ne olur?',['Dört saat','İki saat','Altı saat'],'6 desibel, iki kere üç eder. Süre iki kez ikiye katlanır: 1 saat, 2 saat, **4 saat**.'))

yaz(ID,[('Bölüm 1: Ses ve ritim','Dalga, filtre, on altı kutu.',[ses,EK.kokler,adim,dogus]),('Bölüm 2: Üretmek','Bas, dilim, miks, düzen.',[EK.bas,EK.ornek,EK.miks,EK.duzen]),('Bölüm 3: Kabin','Hızı eşle, cümleyi bekle, numaranı seç, kabloyu tanı.',[esle,gecis,EK.dub,EK.kablo,pist]),
 ('Bölüm 4: Kendi işin','Türkiye’nin devreleri, ilk kayıt, ilk parça.',[EK.turkiye,basla,EK.parca,EK.sinav])],
 sub='Bir sesi sıfırdan kur, on altı kutuya bir house kalıbı diz, iki plağı kulakla aynı vuruşa oturt, canlı bir geçiş yap ve beş saatlik geceyi planla. Bas yaz, karışmış bir davul kaydını onar, miks yap, ilk parçanın iskeletini kur. Kulaklık önerilir.',
 review=EK.REV+[dict(k='Sinüs, testere, kare',v='Yuvarlak ve derin; dolu ve vızıltılı; içi boş.'),dict(k='Filtre açılınca',v='Tizler gelir, ses yaklaşıyormuş gibi olur.'),dict(k='Four on the floor',v='Her vuruşta bas davul: 1, 5, 9 ve 13. kutular.'),dict(k='Break',v='Şarkının yalnız davul kalan yeri. Hip-hop onu uzatarak doğdu.'),dict(k='House adını nereden aldı?',v='Chicago’daki Warehouse kulübünden.'),dict(k='Fark zamanla artıyorsa',v='Hızlar farklı. Aralık sabitse yalnız faz kaymış.'),dict(k='Bir cümle',v='8 ölçü, 32 vuruş. Yeni parça ilk vuruşta girer.'),dict(k='Bas değiş tokuşu',v='Yeni parça bası kapalı girer; cümle başında baslar aynı anda değişir.'),dict(k='100 dB’de güvenli süre',v='15 dakika. Her 3 dB’de yarıya iner.')])
