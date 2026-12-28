from japonya2 import *
ID='japonya'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Japonya: samuraydan Sony’ye',sub='',cat='kultur',icon='🗾',theme='petrol',hero='japon',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Kılıç ve tüfek','Adalar, samuraylar ve ülkeyi birleştiren üç adam.',[ada,samuray,tufek,uclu]),
 ('Bölüm 2: Kapalı ülke','İki yüz elli yıllık barış: yollar, borsa, baskı, kılıç.',[beylik,tokaido,kapali,pirinc,baski,kilic]),
 ('Bölüm 3: Bir ömürde sanayi','Kara gemilerden son samuraya, ipekten imparatorluğa.',[kara,devrim,ogrenci,saigo,ipek,imparator]),
 ('Bölüm 4: Savaş ve kül','1931’den 1952’ye.',[karanlik,ates,isgal]),
 ('Bölüm 5: Mucize ve sonrası','Radyo, kart, tren, balon, bugün.',[sony,toyota,tren,gunluk,balon,bugun,sinav])],harita=H,yerler=Y,
 sub='Bir samurayın pirinciyle başla, cep radyosuyla bitir. Tüfekçileri sıraya diz, Hokusai’nin dalgasını bas, kılıca su ver, pirinci güzden sat, Toyota hattını kur, balonda paranı koru.',
 review=[dict(k='Koku',v='Bir kişinin bir yıllık pirinci, yaklaşık 150 kilo; beylerin zenginlik ölçüsü.'),dict(k='Şogun ve imparator',v='Güç şogunda, kutsallık imparatorda: 1185–1868.'),dict(k='Tanegaşima, 1543',v='Portekiz tüfeğinin geldiği ada; otuz yılda on binlercesi yapıldı.'),dict(k='Sekigahara, 1600',v='Tokugawa Ieyasu’nun ülkeyi aldığı savaş. Kaybedenler uçlara kondu.'),dict(k='Sankin-kotai',v='Beylerin bir yıl Edo’da, bir yıl evde yaşaması; aileleri hep Edo’da.'),dict(k='Dejima',v='Kapalı yüzyıllarda Hollandalıların yelpaze adası, Nagazaki.'),dict(k='Dojima, 1730',v='Pirincin güz fiyatına bugünden söz verilen borsa.'),dict(k='Kento',v='Ağaç baskıda renkleri çizgiye oturtan köşe işareti.'),dict(k='Hamon',v='Kılıçta sert ağız ile esnek sırtın dalgalı sınırı.'),dict(k='Kara gemiler, 1853',v='Perry’nin gelişi; eşit olmayan antlaşmaların başlangıcı.'),dict(k='Meiji, 1868',v='Satsuma ve Çoşu önderliğinde yönetimin imparator adına alınması.'),dict(k='Zaibatsu',v='Mitsui, Mitsubişi gibi banka ve sanayi devi aileler.'),dict(k='Kanban',v='Parçayı ancak kartı gelince yapmak; stok azalır, hata görünür.'),dict(k='Andon ipi',v='Hatayı görenin hattı durdurması.'),dict(k='Nikkei 1989',v='38.916 tepesi; aynı sayı 2024’te geçildi.')])
