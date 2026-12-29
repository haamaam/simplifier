"""Amerika: koloniden süper güce. Harita ame_veri.py, metin ame1.py ve ame2.py."""
from ame2 import *
ID='amerika'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Amerika: koloniden süper güce',sub='',cat='kultur',icon='🗽',theme='petrol',hero='amerika',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: On üç koloni','Boş olmayan kıta, açlık, tütün, çay ve bir bildirge.',[once,jam,cay,bag]),
 ('Bölüm 2: Devlet ve toprak','Üç kol, delege seçimi, bir imzayla iki kat büyüyen ülke.',[anayasa,secmen,lou,yol,altin]),
 ('Bölüm 3: Bölünen ülke','Pamuk, kölelik, İç Savaş ve yarım kalan özgürlük.',[pamuk,ayrilik,icsavas,sonra]),
 ('Bölüm 4: Çelik ve göç','Raylar, ovanın sahipleri, yürüyen bant, Ellis Adası, caz.',[ray,ova,bant,ellis,caz]),
 ('Bölüm 5: Kriz ve güç','Kıtanın dışı, 1929, Yeni Düzen, savaş fabrikaları.',[ada,marj,yeni,savas2]),
 ('Bölüm 6: Süper güç','Banliyö, yurttaş hakları, Watergate, çip, bugün.',[banliyo,hak,altmis,silikon,bugun,son])],harita=H,yerler=Y,
 sub='Bir bataklık kalesinden süper güce dört yüz yıl. Az oyla seçim kazan, Oregon vagonunu yükle, demiryolu saatini kur, Ford’un bandını dengele, 1929’da borcunu taşı. Bedelini ödeyenlerin hikâyesiyle birlikte.',
 review=[dict(k='1619',v='Aynı yıl ilk seçilmiş meclis ve ilk satılan Afrikalılar.'),dict(k='1776',v='Bağımsızlık Bildirgesi: “Bütün insanlar eşit yaratılmıştır.”'),dict(k='Üç kol',v='Kongre, başkan, mahkeme; her biri ötekini durdurabilir.'),dict(k='270',v='538 delegenin çoğunluğu. Az oyla da başkan olunabilir.'),dict(k='Louisiana, 1803',v='15 milyon dolara iki kat ülke.'),dict(k='Gözyaşı Yolu',v='1838: on altı bin Cherokee’nin zorla sürülmesi.'),dict(k='Çırçır, 1793',v='Pamuğu kârlı yaptı, köleliği büyüttü.'),dict(k='İç Savaş, 1861–65',v='698 bin asker ölüsü; kölelik bitti.'),dict(k='14. ek madde',v='Burada doğan yurttaştır; yasa önünde eşitlik.'),dict(k='1 derece = 4 dakika',v='Saat dilimlerini demiryolları kurdu, 1883.'),dict(k='Darboğaz',v='Bandın hızını en yüklü işçi belirler.'),dict(k='Teminatla alım',v='Az para, çok borç: küçük düşüş hepsini siler.'),dict(k='1933',v='Mevduat sigortası: banka koşusunu bitiren kural.'),dict(k='381 gün',v='Montgomery otobüs boykotu; örgütün zaferi.'),dict(k='Watergate, 1974',v='Kongre, mahkeme ve basın bir başkanı istifa ettirdi.')])
