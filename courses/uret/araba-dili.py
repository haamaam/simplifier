from kur import *
ID='araba-dili'
_E=os.path.dirname(os.path.abspath(__file__))+f'/{ID}.eski.json'
if not os.path.exists(_E): json.dump({f'{l}{i}':s for l,ss in adimlar(oku(ID)).items() for i,s in enumerate(ss) if s['t'] in('otbody','otcar','otgear','otads','drift')},open(_E,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
E=json.load(open(_E,encoding='utf-8'))
KR='#b5483a';YS='#2f7d43';TR='#b85a00';GR='#6b645c';MV='#2f76a8'
def eski(k,**q): return dict(E[k],**q)
def ar(tip,x=240,y=200,**k): return ob('araba',x,y,tip=tip,**k)
def kt(x,y,t,w=170,h=64,c='#fff',**k): return ob('kutu',x,y,w=w,h=h,t=t,c=c,z1=k.pop('z1',18),**k)
def Y(x,y,t,z=19,c=TR,**k): return yazi(x,y,t,z,c,**k)

govde=D('govde','Bir bakışta tanı',8,
 A('Kutuları say',
  T('Arabacılar uzaktan markayı değil **siluetini** okur. Kolay yolu kutu saymak. Bu bir **sedan**: motor, kabin, bagaj. **Üç kutu**.',a=ar('sedan',kutu=3)),
  T('**Hatchback**: bagaj kutusu yok, arka cam kapakla birlikte açılır. **İki kutu**. Kısa, kolay park eder; koltuk yatınca dolap taşır.',a=ar('hatch',kutu=2)),
  T('**Station wagon**: yine iki kutu ama tavan **arkaya kadar** uzar. Sedan kadar alçak, kamyonet kadar iştahlı.',a=ar('station',kutu=2)),
  T('**SUV**: station’ın yüksek hali. Girip çıkmak kolay. Ama ağırlık yukarıda: daha çok yakar, virajda daha çok yatar. **Her SUV dört çeker değildir**.',a=ar('suv',c='#5a8a5a')),
  T('**Crossover**: SUV gibi yüksek görünür ama altı **binek araba**. Daha hafif, yolda daha rahat; araziye göre değil. Bugün “küçük SUV” diye satılanların çoğu budur.',a=ar('cross',kutu=2,c='#c98a2a')),
  T('**Hafif ticari**: kısa burun, arkası dik kutu, kayar kapı. Türkiye’de çok aile bunu binek diye kullanır: beş kişi ve bir dolap birlikte sığar. Rüzgârda sallanır, ruhsatında **kamyonet** yazabilir; hız sınırı ve muayene süresi buna göre değişir.',a=ar('van',kutu=2,c='#7a7f86'))),
 A('Keyif ve iş için olanlar',
  T('**Coupe**: iki kapı, arkaya akan çizgi. Arka koltuk çoğunlukla çantaya yarar.',a=ar('coupe',c='#b8433a')),
  T('**Roadster**: iki koltuk, açılan tavan. Tavan taşımadığı için gövde alttan güçlendirilir; yani üstü açık araba çoğu zaman **daha ağırdır**.',a=ar('roadster',c='#c98a2a')),
  T('**Pickup**: arkası açık kasa. Çoğu ayrı bir şasi üstüne oturur: yüke dayanıklı, yolda daha sert.',a=ar('pickup',c='#7a7f86'))),
 eski('govde2',q='Bisikletin dik girsin',b='Her hafta sonu bisikletini götürüyorsun, dik koymak istiyorsun. Yüksek araba sevmiyorsun.'),
 eski('govde3',q='Dar sokak, ayda bir dolap',b='Her akşam milim milim park ediyorsun. Ayda bir de ikinci el mobilya taşıyorsun.'),tag='Yap')

cekis=D('cekis','Kim çekiyor?',10,
 A('Önden, arkadan, dörtten',
  T('Motor bütün tekerleri çevirmez. **Önden çekiş**te ön tekerler hem **çeker** hem **döner**. Bugünkü arabaların çoğu böyle.',a=ar('hatch',motor='f',ceken='f')),
  G('Bunu yaygınlaştıran küçük bir araba: 1959’un **Mini**’si. Alec Issigonis motoru **enine** çevirdi, çekişi öne aldı; üç metrelik arabaya dört yetişkin sığdı.','oto-mini'),
  T('**Arkadan itiş**te işler ayrılır: arka iter, ön yalnız **yön verir**. Direksiyon daha berrak hisseder. Bedeli: ortadan geçen şaft ve karda patinaj.',yeni=1,a=ar('sedan',motor='f',ceken='r')),
  T('**Dört çeker** kalkışta ve rampada eşsizdir. Ama **frende** hiçbir üstünlüğü yoktur: her araba zaten dört tekeriyle durur.',a=ar('suv',motor='f',ceken='a',c='#5a8a5a'))),
 eski('cekis2',q='Ucuz ve geniş aile arabası',b='Motorun yerini ve çeken tekerleri seç. Beş kişi sığsın, karlı **%11 yokuşu** çıksın, en az parçayla yapılsın.'),
 S('Aynı kış lastikli iki araba karlı düzlükte fren yapıyor. Biri dört çeker, öbürü önden çekiş; ağırlıkları eşit. Hangisi önce durur?',['Aynı yerde dururlar','Dört çeker: dört tekeri de tutar','Önden çekiş: motor önü bastırır','Dört çeker: daha ağır basar'],'Karda insanı yanıltan budur: dört çeker kolay **hızlanır**, sürücü kendini güvende sanır; durma mesafesi ise yalnız **lastiğe** bağlıdır.'),
 A('Motor nerede?',
  T('Motor **ortadaysa** ağırlık arabanın kalbindedir: burnunu çevirmek kolaylaşır. Bedeli iki koltuk. Süper arabaların çoğu böyledir.',a=ar('coupe',motor='m',ceken='r',c='#b8433a')),
  G('Motor **arkadaysa** ağırlık iten tekerlerin üstünde: kalkış müthiş. **Porsche 911** altmış yıldır böyle. Eskileri virajda gazı kesene “sarkaç” gibi kuyruk atardı.','oto-911')),
 eski('yer2',q='Virajlı pist',b='Burnunu çabuk çevirsin, ön tekerler yalnız yön versin. Bagajın önemi yok.'),
 eski('yer3',q='Ucuz ama iyi kalkan',b='Dört çekere para vermeden, 0–100’ün lastik sınırını **4,6 saniyenin** altına indir.'),tag='Yap')

tut=D('tutunma','Tutunma: lastik ve ağırlık',11,
 A('Araba eğilir, tutuş taşınır',
  T('Fren yapınca burun **dalar**: ağırlık **öne** gelir. Ön lastikler yere daha çok basar, daha iyi tutar; arka hafifler.',a=ar('sedan',y=170,egim=-3,yo=1.45,yr=0.6),y=Y(240,40,'fren: ağırlık önde')),
  T('Gaza basınca tersi: burun kalkar, ağırlık **arkaya** gider. Arkadan itişli arabalar bu yüzden iyi kalkar.',a=dict(egim=3,yo=0.6,yr=1.45),y=dict(t='gaz: ağırlık arkada')),
  T('Virajın ortasında gazı **birden kesersen** ağırlık öne atlar, arka lastikler hafifler: kuyruk kayabilir. Panikte ilk yapılan hareket en kötüsüdür.',a=dict(egim=-3,yo=1.45,yr=0.6),y=dict(t='gazı kestin: arka hafif',c=KR))),
 A('İki kayma',
  T('**Önden kayma** (understeer): direksiyonu çevirirsin, araba **düz** gider. Ön lastik doymuştur. Çare: gazı **yumuşak** azalt, direksiyonu biraz geri al.',d=ob('donus',240,145,tur='on')),
  T('**Arkadan kayma** (oversteer): kuyruk öne geçmek ister. Çare: direksiyonu kuyruğun **kaydığı yöne** çevir, freni ve gazı sertçe kesme.',d=dict(tur='arka')),
  T('Üreticiler aile arabasını bilerek **önden kayacak** ayarlar: ürken sürücü gazı keser, araba kendiliğinden toparlanır.',d=dict(tur='normal'))),
 S('Yağmurda bir rampadan anayola çıkıyorsun. Gazdasın, direksiyon kırık ama araba dışarı doğru düz gidiyor. İlk hareketin?',['Gazı yumuşakça azaltır, direksiyonu biraz açarım','Direksiyonu daha da çok kırarım','Daha çok gaza basıp kendimi çekerim','El frenini çekip kuyruğu atarım'],'Ön lastiğin işi bitmiş: hem çekiyor hem dönüyor. Yükünü **azalt** ki dönecek gücü kalsın. Direksiyonu daha çok kırmak ona daha çok iş vermektir.'),
 A('Lastiğin kimliği',
  T('Bütün bunlar avuç içi kadar dört **lastik izinden** geçer. Yanağındaki yazı lastiğin kimliğidir. **205**: milimetre olarak genişlik.',l=ob('lyan',240,145,par=0)),
  T('**55**: yanak yüksekliği, genişliğin yüzde 55’i. Küçüldükçe araba daha keskin döner ama çukurda jantın canı yanar.',l=dict(par=1)),
  T('**R16**: 16 inç jant. **91**: taşıyabileceği yük kodu (615 kilo). **V**: dayanabileceği hız, 240 km/sa.',l=dict(par=2)),
  G('Az bilineni **DOT** kodu: son dört hane üretim **haftası ve yılı**. Bu lastikteki “3511”, 2011’in 35. haftası. Lastik dişi dolu olsa da **yaşlanınca** sertleşir.','oto-dot',[0.75,0.45,1.5]),
  T('Kural: altı yaşından sonra her yıl kontrol, on yaşında değişim. Kış lastiği ise yalnız kar için değil: **7 derecenin altında** yaz lastiği sertleşir.',yeni=1,k1=kt(130,130,'yaz lastiği\n7 °C üstü',180,84,'#ffe2c4',z1=20),k2=kt(350,130,'kış lastiği\n7 °C altı',180,84,'#cfe6f5',z1=20))),
 S('İkinci el araba bakıyorsun. Satıcı “lastikler sıfır gibi, dişler dolu” diyor. Yanakta DOT … 1017 yazıyor. 2026’dasın. Ne dersin?',['Dokuz yaşında: takım lastik parasını düşerim','Dişler doluysa yaşı önemli değil','1017 lastiğin modeli, yaşla ilgisi yok','2010 model, hiç kullanılmamış'],'2017’nin 10. haftası. Garajda duran arabanın lastiği dişini değil **esnekliğini** kaybeder; yağmurda ilk frende öğrenirsin. Dört lastik iyi bir pazarlık payıdır.'),tag='Yap')

guc=D('guc','Beygir mi, tork mu?',10,
 A('Bisikletle anla',
  T('**Tork**, pedala ne kadar **sert** bastığındır; birimi newton-metre, kısaca Nm. **Devir**, pedalı ne kadar **hızlı** çevirdiğin. **Güç** (beygir) ikisinin çarpımıdır.',k1=kt(78,130,'tork\nne kadar sert',134,84,'#d5e6f2',z1=17),a=yazi(163,140,'×',30),k2=kt(250,130,'devir\nne kadar hızlı',142,84,'#d9f0dd',z1=17),b=yazi(340,140,'=',30),k3=kt(412,130,'güç\nbeygir',110,84,'#f2d9a8')),
  T('**Dizel** ağır ve sert basar: az devirde çok tork. **Benzinli** daha hafif basar ama çok hızlı çevirir. İkisi aynı beygire farklı yoldan varır.',yeni=1,a=ob('cubuk',130,220,h=150,w=60,c='#6b7a8c',t='dizel: tork',d='250 Nm'),b=ob('cubuk',210,220,h=80,w=60,c='#c9d3dc',t='devir',d='4.000'),c=ob('cubuk',320,220,h=90,w=60,c='#b5703a',t='benzin: tork',d='155 Nm'),e=ob('cubuk',400,220,h=130,w=60,c='#ecd2b8',t='devir',d='6.200')),
  T('**Vites**, bisikletin dişlisi gibi. Küçük vites: tekere **çok kuvvet**, az hız. Büyük vites: az kuvvet, sakin motor.',yeni=1,k1=kt(130,130,'2. vites\ngüçlü, gürültülü',190,84,'#ffd9c4'),k2=kt(350,130,'6. vites\nzayıf, sakin',190,84,'#d9f0dd'))),
 eski('guc4',q='Sollama, benzinli',b='80 ile giden kamyonu geçeceksin, karşı şerit kısa süre boş. **En çok iten** vitesi bul.'),
 eski('guc5',q='Aynı sollama, dizel',b='Yol aynı, motor başka. Alışkanlıkla aynı vitese atma; dene.'),
 eski('guc6',q='Uzun rampa',b='110 ile otoyol rampası. 1.500 newton yetiyor. Hız kaybetmeden **en düşük devirde** çıkan vitesi bul.'),
 S('Galerici: “Bu dizel 250 Nm, şu benzinli 250 Nm. İkisi de aynı güçte.” Doğru mu?',['Hayır: güç için devir de gerekir','Evet: tork eşitse güç de eşittir','Evet ama yalnız ilk viteste','Hayır: dizelin torku ölçülemez'],'Benzinli o torku daha yüksek devirde de sürdürüyorsa **daha güçlüdür**. İlanda ikisine birlikte bak: tork kalkıştaki hissi, beygir hızlandıkça geleni söyler.'),tag='Yap')

motor=D('motor','Kaputun altı',10,
 A('Hava ne kadar, güç o kadar',
  T('**1.6**, silindirlerin toplam hacmi: 1,6 litre. Motor her turda o kadar **hava** yutar, ona göre yakıt yakar.',k=ob('beher',240,235,dol=0.8,c='#cfe6f2',t='1,6 litre',s=1.2)),
  T('**Turbo**, egzoz gazıyla dönen bir pervanedir: motora havayı **zorla basar**. 1.5 turbo, 2.0 atmosferik kadar güç verir. **Atmosferik**, havayı kendi emendir; ilanda **NA** yazar.',yeni=1,k1=kt(100,130,'egzoz gazı',140,60,'#e5d3c5'),o1=ok(172,130,205,130),p=ob('daire',240,130,w=30,c='#8a9097',an='don',t='✻',z1=34),o2=ok(275,130,308,130),k2=kt(385,130,'sıkışmış hava',150,60,'#cfe6f5')),
  T('Bedeli **turbo gecikmesi**: gaza basarsın, pervane hızlanana kadar bir an bir şey olmaz, sonra güç **birden** gelir. Yeni motorlarda az, eskilerde çok.',k1=dict(t='gaza bastın'),k2=dict(t='…bir saniye sonra'))),
 S('Eski bir turbo arabayla ıslak virajdasın. Hızlanmak için gaza bastın, bir şey olmadı; biraz daha bastın. Birazdan ne olabilir?',['Güç birden gelir, tekerler tutuşunu yitirir','Motor boğulur ve stop eder','Hiçbir şey: turbo virajda çalışmaz','Araba kendiliğinden yavaşlar'],'Gecikme bitince istediğinden **fazlası** bir anda gelir. Çözüm: gazı virajın ortasında değil, direksiyon açılırken ve **yavaş** vermek.'),
 A('Silindirler nasıl dizilir?',
  T('**Sıralı**: tek sıra. Dörtlü en yaygını; ucuz, dar. **Altılı** (I6) ipek gibi dengelidir ama **uzundur**, enine zor sığar.',a=ob('kutu',240,130,w=300,h=46,t='',c='#c9ced4'),**{f'c{i}':ob('daire',120+i*48,130,w=17,c='#8a5a3a') for i in range(6)}),
  T('**V6, V8**: iki sıra, V gibi açılı. Aynı sayıda silindir **yarı boyda**. **Boksör**: iki sıra karşılıklı yatar; motor alçak, araba yere yakın durur.',yeni=1,a=ob('kutu',130,130,w=150,h=96,t='',c='#c9ced4'),**{f'c{i}':ob('daire',82+(i%3)*48,108+(i//3)*46,w=16,c='#8a5a3a') for i in range(6)},t=yazi(130,205,'V6: kısa ve geniş',17),b=ob('kutu',355,130,w=190,h=46,t='',c='#c9ced4'),**{f'd{i}':ob('daire',285+i*47,130,w=15,c='#8a5a3a') for i in range(4)},u=yazi(355,205,'boksör: yatık',17))),
 A('Elektrik karışınca',
  T('**Hafif hibrit** (MHEV): elektrik yalnız yardım eder. **Tam hibrit** (HEV): fişi yoktur ama kısa süre **tek başına** elektrikle gider; şehir içinde çok az yakar.',k1=kt(130,110,'MHEV\nyardımcı',180,80,'#e8eef2',z1=20),k2=kt(350,110,'HEV\nfişsiz, şehirde cimri',200,80,'#d9f0dd',z1=18)),
  T('**Plug-in** (PHEV): fişe takılır, 50 kilometre kadar elektrikle gider. **Takmazsan** ağır bataryayı boşa taşır, daha çok yakar. **BEV**: yalnız elektrikli.',yeni=1,k1=kt(130,110,'PHEV\nher gece fişe tak',190,80,'#fff1cc',z1=18),k2=kt(350,110,'BEV\ndepo yok',180,80,'#cfe6f5',z1=20))),
 S('Komşun plug-in hibrit almış, “100 kilometrede 1,5 litre yazıyordu, 8 yakıyor” diye söyleniyor. İlk sorun ne olur?',['Her gün fişe takıyor musun?','Turbosu bozuk olabilir mi?','Lastikleri çok mu geniş?','Yağını değiştirdin mi?'],'1,5 litre, bataryanın **dolu** başladığı test turudur. Fişsiz kullanılan plug-in, sırtında 200 kilo yük taşıyan benzinlidir. Şarj yerin yoksa düz **hibrit** daha akıllıca.'),tag='Öğren')

vites=D('vites','Kutunun içi: şanzıman',8,
 A('Otomatiklerin hepsi bir değil',
  T('**Manuel**: debriyajla motoru tekerden **sen** ayırırsın. En ucuz onarım, en çok iş.',k=kt(240,130,'debriyaj → vites → bırak',330,70,'#e8eef2',z1=22)),
  T('**Tork konvertörlü** klasik otomatik: motorla vites arasında **sıvı** var. İki vantilatör gibi: biri dönünce rüzgârı ötekini çevirir. Yumuşak kalkar, trafiği sever.',yeni=1,a=ob('daire',170,130,w=40,c='#7a8a9a',t='✻',z1=50,an='don',hiz=120),o=ok(215,130,265,130,'sıvı',c=MV),b=ob('daire',310,130,w=40,c='#a8b6c2',t='✻',z1=50,an='don',hiz=70)),
  T('**Çift kavramalı** (DCT, DSG): iki kavrama. Biri 3. vitesteyken öteki **4.’yü hazır** bekletir; geçiş göz açıp kapayana kadar. Zayıf yanı: dur-kalkta kavramayı **ısıtır**, hele kuru tipse.',yeni=1,k1=kt(130,110,'1 – 3 – 5',160,60,'#f2d9a8',z1=24),k2=kt(350,110,'2 – 4 – 6',160,60,'#d5e6f2',z1=24),t=Y(240,205,'biri çalışır, öteki hazır bekler',19)),
  T('**CVT**: dişli yok, çapı değişen iki makara ve bir kayış. Vites geçişi **hissetmezsin**; gaza basınca motor bir devire çıkıp orada **uğuldar**. Az yakar, kimine sıkıcı gelir.',yeni=1,a=ob('daire',150,140,w=54,c='#8a9097'),b=ob('daire',330,140,w=28,c='#8a9097'),c=ob('cizgi',150,86,x2=330,y2=112,c='#33353d',w=6),d=ob('cizgi',150,194,x2=330,y2=168,c='#33353d',w=6)),
  T('**Yarı otomatik** (robotize): içi düz manuel, debriyaja ve vitese senin yerine **küçük motorlar** basar. Ucuz ve az yakar; ama geçişte araba bir an durup kafanı öne atar. İlanda “otomatik” diye geçebilir, sor.',yeni=1,k1=kt(130,120,'manuel kutu',170,64,'#f2d9a8'),o=ok(220,120,262,120),k2=kt(355,120,'vitesi robot\ndeğiştirir',170,80,'#d5e6f2')),
  T('**e-CVT**: hibritlerde olur. Adı benzer ama kayışı da kavraması da yoktur; motorla elektrik motorunu bir **dişli takımı** birleştirir. Uğultusu CVT’ye benzer, trafikte yıpranacak parçası azdır.',yeni=1,k1=kt(110,120,'benzinli\nmotor',130,80,'#f2d9a8'),k2=ob('daire',240,120,w=36,c='#8a9097'),k3=kt(370,120,'elektrik\nmotoru',130,80,'#d9f0dd'))),
 S('Deneme sürüşü. Gaza basınca motor 4.500 devire çıkıp orada uğulduyor, araba ise hızlanmaya devam ediyor. Hiç vites geçişi yok. Bu ne?',['CVT: normal çalışması böyle','Çift kavramalı: kavrama yanmış','Tork konvertörlü: sıvısı azalmış','Manuel: debriyaj kaçırıyor'],'CVT motoru en verimli **devirde tutar**, oranı kendisi değiştirir. Manuelde aynı belirti ise kötü haberdir: debriyaj bitmiştir. Aynı ses, iki ayrı anlam.'),
 S('Her gün iki saat İstanbul trafiği, rampalı yollar. Arabayı on yıl kullanacaksın. Hangi kutudan uzak durursun?',['Kuru kavramalı çift kavramalı','Tork konvertörlü otomatik','Hibritlerin e-CVT’si','CVT'],'Metre metre ilerlerken kavrama sürekli **yarım** basılıdır ve ısınır. Kuru tipte onu soğutan yağ da yoktur. Hibritlerin e-CVT’sinde ise kavrama hiç bulunmaz.'),tag='Öğren')

kultur=D('kultur','Neden kült oldular?',9,
 A('Dört araba, dört hikâye',
  G('1976’da bir avuç mühendis boş zamanlarında aile hatchback’ine güçlü motor taktı: **Golf GTI**. 5.000 satılır sanılıyordu, yüz binlerce sattı. **Hot hatch** sınıfı böyle yayıldı.','oto-gti'),
  G('**Toyota AE86**: 80’lerin ucuz, hafif, arkadan itişli Corolla’sı. Gösterişsiz bir arabaydı. On yıl sonra Initial D çizgi romanında tofu taşıyan bir genç onunla herkesi geçti; efsane oldu.','oto-ae86'),
  G('**Tofaş Şahin**: 80’lerden 2000’lere Türkiye’nin arabası. Yedek parçası her köşede, tamiri bakkal kadar yakın. Arkadan itişli ve ucuz olduğu için **modifiyenin okulu** oldu.','oto-sahin'),
  G('**Devrim**, 1961. Dört prototip 130 günde yapıldı. Cumhurbaşkanı bindi, yüz metre sonra durdu: **benzini konmamıştı**. Gazeteler bunu yazdı, seri üretime geçilmedi. İçlerinden biri bugün hâlâ çalışıyor.','oto-devrim')),
 A('Buluşmada duyacakların',
  T('**Sleeper**: dışı sıradan, içi canavar. **Restomod**: eski gövde, yeni motor ve fren. **Stance**: yere yapışık, jantı dışa yatık; amaç hız değil **duruş**.',a=ar('sedan',c='#8a8f86',t='sleeper: “dedemin arabası”')),
  T('**JDM**: Japonya iç pazarı için yapılmış araba. **Muscle**: orta boy Amerikan gövdesine koca V8. **Kamber**: tekerin içe ya da dışa yatıklığı.',a=ar('coupe',c='#c0632a',t='muscle')),
  T('**Stage 1**: yalnız yazılım. **Stage 2**: egzoz ve hava girişi de değişmiş. Güç artar ama şanzıman ve sigorta aynı kalır; **ruhsata işlenmeyen** değişiklik muayenede ve kazada karşına çıkar.',yeni=1,k1=kt(130,120,'Stage 1\nyazılım',170,80,'#d9f0dd',z1=20),k2=kt(350,120,'Stage 2\n+ parça',170,80,'#ffe2c4',z1=20))),
 S('Bir tanıdığın arabasını 5 santim alçalttı: yalnız yayları kesti, amortisörler eski. “Yol tutuşu arttı” diyor. Ne beklersin?',['Çukurda dibe vurur, tekeri yerden kesilebilir','Haklı: alçak araba her zaman iyi tutar','Fren mesafesi yarıya iner','Yakıt tüketimi iki katına çıkar'],'Amortisörün çalışacağı **yol** kısaldı; lastik yere basamadığı an tutuş sıfırdır. Doğrusu yay ile amortisörün **birlikte** ve ölçülü değişmesi: takım halinde “coilover”.'),
 S('Işıkta solgun, 1998 model bir sedan yanında durdu. Yeşil yandı, spor arabayı geride bıraktı. Buna buluşmada ne derler?',['Sleeper','Stance','Restomod','JDM'],'Bütün zevki şaşkınlıkta. Dikkatli göz ele veren ipuçlarını bulur: geniş lastik, büyük fren diski, sıradışı egzoz.'),tag='Öğren')

ilan=D('ilan','İlan okumak',9,
 A('Bir satır, on bilgi',
  T('“**1.5 dCi 110 bg 6MT FWD SW**”. Artık okuyabilirsin: 1,5 litre dizel, 110 beygir, altı ileri manuel, önden çekiş, station.',k=ob('belge',240,130,w=360,h=120,t='1.5 dCi 110 bg 6MT FWD SW',z1=21)),
  T('Öteki kısaltmalar: **PS** de beygirdir. **AT** otomatik, **MT** manuel. **AWD** dört çeker, **RWD** arkadan itiş. **HB** hatchback. **Nm** torkun birimi: newton-metre.',yeni=1,k1=ob('kutu',130,90,w=190,h=80,t='PS = beygir\nNm = tork',c='#fff1cc',z1=17),k2=ob('kutu',350,90,w=190,h=80,t='AT otomatik\nMT manuel',c='#d9f0dd',z1=17),k3=ob('kutu',240,195,w=330,h=56,t='FWD ön · RWD arka · AWD dört',c='#cfe6f5',z1=17)),
  T('**LPG**: benzinli motora sonradan takılan gaz düzeni. Yakıtı ucuzlatır, bagajdan yer yer. İki şeye bak: ruhsata **işlenmiş mi**, tankın **on yıllık** ömrü dolmuş mu? Biri eksikse araba muayenede kalır.',yeni=1,k1=kt(140,120,'ruhsatta\nLPG yazıyor mu?',210,84,'#fff1cc'),k2=kt(350,120,'tankın tarihi?',180,84,'#d5e6f2')),
  T('Beygir tek başına yetmez: neyi **taşıdığına** bak. Beygiri tona böl. 110 bg, 1,3 ton: ton başına **85**. 100’ün altı sakin, 150’nin üstü heyecanlı.',yeni=1,y=yazi(240,150,'110 bg ÷ 1,3 ton ≈ 85',28,TR)),
  T('Elektriklilerde güç **kilovat** yazar: 1 kW yaklaşık **1,36 beygir**. 150 kW, 204 beygir eder.',y=dict(t='150 kW × 1,36 = 204 bg'))),
 eski('ilan3',h='En atik kalkan',b='Şehirde iki kişi kullanacaksın, trafik ışığında **en atik** olanı istiyorsun. Beygire aldanma: **ton başına** hesapla.'),
 eski('ilan4',h='Karlı ilçe',b='Karlı bir ilçe, **beş kişisiniz**, kışın odun ve kayak taşıyorsunuz. Bütçe **en çok 900.000 ₺**. Lastiklere de bak.'),
 karar('Arabaya bakmaya gittin',
  dict(z='İlk dakika',b='Araba güzel. Satıcı seni beklerken motoru çalıştırmış, “ısınsın da rahat edesin” diyor.',a=dict(a=ar('sedan',c='#3f78b8')),
   o=[['Teşekkür eder, hemen sürerim','Sıcak motor her şeyi saklar. Ertesi sabah soğukta mavi duman ve zincir sesi vardı.'],['Soğumasını bekler, soğuk çalıştırırım','İlk çalışmada iki saniye tıkırtı duydun. Not ettin, fiyat düştü.']]),
  dict(z='Boya',b='Ön çamurluk ile kapının mavisi güneşte hafif farklı. Satıcı “küçük bir çizikti” diyor.',a=dict(a=dict(c='#4a86c4')),
   o=[['Ekspertize götürürüm','Rapor geldi: çamurluk değişmiş, ama direkler sağlam. Neye para verdiğini artık biliyorsun.','son','Bilerek karar'],['Çizik olur öyle, önemsemem','Altı ay sonra lastikler tek taraflı aşındı: şasi eğrilmiş.','son','Pahalı bir çizik']]),
  ex='Üç alışkanlık yeter: **soğuk** çalıştır, **gün ışığında** bak, **bağımsız** ekspertize götür. Acelesi olan satıcı, en iyi uyarıdır.'),
 S('İki ilan, aynı fiyat. A: dört çeker, 6 yıllık yaz lastikleri. B: önden çekiş, geçen yıl alınmış kış lastikleri. Kışın dağ yolundan işe gidiyorsun; lastiğe ayıracak paran yok. Hangisi?',['B: durmayı ve dönmeyi lastik belirler','A: dört çeker karda her şeyi çözer','A: eski lastik kışın yumuşar','Fark etmez, zincir takarım'],'Yokuş **çıkmak** işin yarısı; asıl iş **inmek**. Yaşlı yaz lastiği karda buz pateni gibidir ve dört çeker bunu değiştirmez.'),tag='Yap')

yaz(ID,[('Bölüm 1: Bak','Gövde ve çekiş',[govde,cekis]),('Bölüm 2: Sür','Tutunma, güç, vites',[tut,guc]),('Bölüm 3: Kaputun altı','Motor ve şanzıman',[motor,vites]),('Bölüm 4: Arabacıların arasında','Hikâyeler ve ilanlar',[kultur,ilan])],
 sub='Siluetten tanı, kimin çektiğini bil, lastiğin yaşını oku, doğru vitesi seç. Mini’den Şahin’e kült arabaların hikâyesi ve bir ilanı satır satır çözmek.',
 review=[dict(k='Kaç kutu?',v='Sedan üç, hatchback ve station iki.'),dict(k='Önden, arkadan, dörtten',v='FWD ucuz ve geniş; RWD direksiyonu berrak; AWD iyi kalkar ama aynı mesafede durur.'),dict(k='Ağırlık',v='Fren: öne. Gaz: arkaya. Viraj ortasında gazı birden kesme.'),dict(k='Understeer / oversteer',v='Önden kayma: yükü azalt. Arkadan kayma: kaydığı yöne çevir.'),dict(k='205/55 R16 91V',v='Genişlik, yanak yüzdesi, jant, yük kodu, hız sınırı.'),dict(k='DOT 1017',v='2017’nin 10. haftası. On yaşında değişir.'),dict(k='Güç',v='Tork × devir. Sollamada gücün tepesine yakın vites.'),dict(k='Turbo gecikmesi',v='Güç geç ve birden gelir; virajda gazı yavaş ver.'),dict(k='Şanzımanlar',v='Konvertör yumuşak, DCT hızlı ama trafikte ısınır, CVT uğuldar.'),dict(k='Plug-in',v='Fişe takılmazsa ağır bir benzinlidir.'),dict(k='Ton başına beygir',v='Beygir ÷ ton. 150 üstü heyecanlı.'),dict(k='Bakmaya gidince',v='Soğuk çalıştır, gün ışığında bak, bağımsız ekspertiz.')])
