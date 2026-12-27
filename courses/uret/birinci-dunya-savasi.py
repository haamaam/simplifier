from bds2 import *
ID='birinci-dunya-savasi'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Birinci Dünya Savaşı ve Çanakkale',sub='',cat='kultur',icon='🎖️',theme='yesil',hero='bds',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Savaşa giden yaz','Yanlış sokak, altı haftalık plan ve siper.',[kivilcim,bati,siper]),
 ('Bölüm 2: Osmanlı savaşta','İki gemi, Sarıkamış ve bir boğaz.',[osmgir,sarikamis,bogaz,mart18]),
 ('Bölüm 3: Gelibolu','25 Nisan şafağından sessiz tahliyeye.',[cikarma,yaz_,tahliye]),
 ('Bölüm 4: Dünya savaşı','Çöl, Verdun, denizaltılar ve evde kalanlar.',[cepheler,yipratma,deniz,geri]),
 ('Bölüm 5: Nasıl bitti, ne bıraktı?','1917, son saldırı, barış masası ve miras.',[rusya,son,baris,miras])],harita=H,yerler=Y,
 sub='Bir şoförün yanlış sokağa sapmasından dört imparatorluğun çöküşüne. Boğaz’a yirmi altı mayını sen döşe, 25 Nisan sabahı haritaya bak, mermi perdesinin arkasında yürü, savaşı değiştiren telgrafı çöz.',
 review=[dict(k='28 Haziran 1914',v='Saraybosna suikastı. 37 gün sonra Avrupa savaştaydı.'),dict(k='Marne, Eylül 1914',v='Almanya’nın altı haftalık planı bitti; siper savaşı başladı.'),dict(k='Yavuz ve Midilli',v='Osmanlı’ya sığınan Goeben ve Breslau; 29 Ekim 1914’te Karadeniz baskınını yaptılar.'),dict(k='Nusret’in hattı',v='Erenköy koyunda kıyıya paralel 26 mayın: 18 Mart 1915’te üç zırhlı battı.'),dict(k='25 Nisan 1915',v='Kara çıkarması: Seddülbahir ve Arıburnu. 57. Alay Conkbayırı’na yetişti.'),dict(k='Tahliye',v='Aralık 1915 – Ocak 1916; neredeyse kayıpsız.'),dict(k='Kut',v='29 Nisan 1916: 13 bin kişilik İngiliz ordusu teslim oldu.'),dict(k='Yürüyen perde',v='Topçu ateşi piyadenin önünden 90’ar metre sıçrar.'),dict(k='Konvoy',v='Toplu gemi, okyanusta daha zor bulunur; kayıp %1’in altına indi.'),dict(k='Zimmermann telgrafı',v='Meksika’ya ittifak önerisi; ABD 6 Nisan 1917’de savaşa girdi.'),dict(k='Mondros',v='30 Ekim 1918. Osmanlı ateşkesi.'),dict(k='11 Kasım 1918, 11.00',v='Almanya ile ateşkes, Compiègne’de bir vagonda.'),dict(k='Versay',v='28 Haziran 1919. Sorumluluk maddesi: 231.')])
