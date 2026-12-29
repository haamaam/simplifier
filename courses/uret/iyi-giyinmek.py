"""İyi giyinmek: erkek stili, kalıptan tek parçaya. Metin giy1.py ve giy2.py, çizimler ve oyunlar src/mods/giyim.js."""
from giy2 import *
ID='iyi-giyinmek'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='İyi giyinmek',sub='',cat='hobi',icon='🧥',theme='lacivert',hero=ID,flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Kalıp','İlk izlenim, duruş, mezura ve terzi.',[ilk,ayna,kalip]),
 ('Bölüm 2: Dolap','Renk, kumaş, gömlek, ayakkabı ve az parçayla çok kombin.',[renk,kumas,gomlek,ayakkabi,dolap]),
 ('Bölüm 3: Seni ayıran parça','Kolye, yüzük, saat, bileklik, atkı, şapka.',[parca,kolye,metal,elde,atki]),
 ('Bölüm 4: Taşımak','Bakım, yere göre giyim, alışveriş ve kendi imzan.',[bakim,yer,alis,imza])],
 sub='Omuza oturan ceketten boynundaki zincire: erkek giyimi. Ceketi terziye tarif et, kolyenin boyunu bul, dolabını parana göre kur, aynadan bir parça eksilt.',
 review=[dict(k='Omuz dikişi',v='Omuz kemiğinin bittiği yerde durur. Terzinin düzeltemediği tek yer; bedeni ona göre seç.'),dict(k='Ceket bedeni',v='Göğüs çevresinin yarısı: 100 cm ise 50 beden.'),dict(k='Ceket kolu',v='Bilek kemiğinde biter, altından bir santim kadar gömlek görünür.'),dict(k='Tek canlı renk',v='Bir kıyafette bir canlı parça; gerisi sakin renk.'),dict(k='Üst ve alt',v='Koyulukları açıkça ayrılsın.'),dict(k='Kombin sayısı',v='Üst × alt × ayakkabı. Sade parça, sayıyı çarpar.'),dict(k='Başrol',v='Göze çarpan tek parça. İkincisi gelirse ikisi de zayıflar.'),dict(k='Kolye boyu',v='38 cm boyunda 50 cm köprücük kemiğine, 60 cm göğsün üstüne iner. Kalın boyunda bir boy uzunu.'),dict(k='İki kolye',v='Aralarında en az beş santim olsun.'),dict(k='925',v='Binde 925 gümüş. Damgası kilidin yanında olur.'),dict(k='Yüzük ölçüsü',v='Parmağın çevresi (mm) eksi 40. Kuyumcunun halkasıyla doğrula.'),dict(k='Takı çıkarılır',v='Makine, spor, ağır yük: yüzük parmağı soyabilir.'),dict(k='Son düğme',v='Ceketin en alttaki düğmesi iliklenmez, otururken hepsi açılır.')])
