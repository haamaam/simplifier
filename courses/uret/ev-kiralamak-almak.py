"""Ev kiralamak ve almak. Kaynaklar ev1.py ve ev2.py başlarında."""
from ev2 import *
ID='ev-kiralamak-almak'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Ev kiralamak ve almak',sub='',cat='kultur',icon='🔑',theme='yesil',hero='evara',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Karar','Kira mı, almak mı; gerçek aylık bedel.',[karar1,butce]),
 ('Bölüm 2: Evi seçmek','İlanı çöz, evi muayene et, güneşi hesapla.',[ilan,gezi,gunes]),
 ('Bölüm 3: Kiracı olmak','Sözleşme, anahtar, onarım, çıkış.',[sozlesme,teslim,otur,cikis]),
 ('Bölüm 4: Satın almak','Fiyat, bina, tapu, kredi, masraf, imza, proje.',[fiyat,yapi,tapu,kredi,masraf,imza,proje]),
 ('Bölüm 5: Sahada','Üç evle sınav ve telefonundaki kontrol listesi.',[son,liste])],
 sub='Kira mı, kredi mi: başa baş noktasını bul. Boş evde altı kusuru yakala, güneşi pusulayla seç, sözleşmenin geçersiz maddelerini ayır, tapuyu oku. Sonunda üç evi yan yana koyan kontrol listesi.',
 review=[dict(k='Net alan',v='Üstünde yürüdüğün alan; fiyatı buna böl.'),dict(k='Depozito',v='Konutta en çok üç aylık kira.'),dict(k='Kira artışı',v='Tüketici fiyatlarının on iki aylık ortalamasını geçemez.'),dict(k='Çıkmak için',v='Süre bitmeden en az 15 gün önce yazılı bildirim.'),dict(k='“Süren doldu”',v='Ev sahibi için tek başına çıkarma sebebi değildir.'),dict(k='Tahliye taahhütnamesi',v='Tarihli tahliye sözü; boş tarihle imzalanmaz.'),dict(k='Güney cephe',v='Kış güneşini alır, yazın korunması kolaydır.'),dict(k='Kat irtifakı',v='İnşaat aşaması tapusu; eski binada nedenini sor.'),dict(k='Yumuşak kat',v='Üst katlardan zayıf, çoğu kez dükkânlı zemin kat.'),dict(k='Ekspertiz değeri',v='Bankanın kredi payını hesapladığı değer.'),dict(k='DASK',v='Zorunlu deprem sigortası; binayı üst sınıra kadar öder.'),dict(k='Projeden satış',v='14 gün cezasız cayma; teslim en çok 48 ay.')])
