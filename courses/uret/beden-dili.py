"""Beden dili. Metin bed1.py, bed2.py, bed3.py; çizimler ve oyunlar src/mods/beden.js."""
from bed3 import *
ID='beden-dili'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Beden dili',sub='',cat='kultur',icon='🧍',theme='turuncu',hero='beden',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Okumak','Efsaneler, kollar, yüz, yalan ve iyi sorular.',[ilk,kol,taban,yz,yalan,sor]),
 ('Bölüm 2: Senin bedenin','Duruş, göz, eller, tokalaşma, ses, ağır durmak.',[durus,goz,eller,tok,ses,agir]),
 ('Bölüm 3: Aranızdaki boşluk','Mesafe, kültürler, ilgi, gruplar.',[mesafe,kultur,ilgi,grup]),
 ('Bölüm 4: İki büyük gün','İş görüşmesi ve cumartesi daveti.',[gorusme,son])],
 sub='Perşembe iş görüşmesi, cumartesi kimseyi tanımadığın bir davet. İnsanları sözlüksüz oku, yalan avında kendini sına, duruşunu, bakışını, sesini kur.',
 review=[dict(k='“Yüzde 93 sözsüz”',v='Yalnız duygu sorusunda, söz ile yüz çelişince. Genel kural değil.'),dict(k='Üç soru',v='Bağlam, normal hâl, küme.'),dict(k='Normal hâl',v='Kişinin sakin hâlini gör, sonra farkı ara. Duran hareket de farktır.'),dict(k='İçten gülümseme',v='Göz kısılır, göz kenarı kırışır. Kesin kanıt değil.'),dict(k='Yalan sezme isabeti',v='Ortalama yüzde 54; uzmanlar da aynı.'),dict(k='Yalan yerine',v='“Baştan anlat”, beklenmedik soru, kontrol edilebilir ayrıntı.'),dict(k='Rahat duruş',v='Ayak kalça altında, omuz bırakılmış, çene yere paralel, eller yanda.'),dict(k='Rahat bakış süresi',v='İki ile beş saniye, ortalama 3,3.'),dict(k='İyi tokalaşma',v='Avuç avuca, bilek dik, iki üç sallayış, göz göze, bırak.'),dict(k='Durak',v='Önemli sözden sonra bir nefes sus. Fiyattan sonra da.'),dict(k='Gerginlik',v='Dışarıdan sandığından az görünür.'),dict(k='Ortalama mesafeler',v='Yabancı 135 cm, tanıdık 92, yakın 32.'),dict(k='Kaş kaldırmak',v='Türkiye’de hayır. Almanya’da anlaşılmaz.'),dict(k='Açık grup',v='V ya da at nalı: omuzlar arasında boş dilim.'),dict(k='“Bakarız, çok yoğunum”',v='Hayırdır. Bir kez sor, bırak.')])
