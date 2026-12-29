"""Demircilik ve bıçak. Metin dem1.py ve dem2.py, çizimler ve oyunlar src/mods/demirci.js."""
from dem2 import *
ID='demircilik'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Demircilik ve bıçak',sub='',cat='uretim',icon='⚒️',theme='turuncu',hero=ID,flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Ateş ve çekiç','Dükkân, tav rengi, beş vuruş, ilk kanca.',[dukkan,uc,tav,cekic,kanca]),
 ('Bölüm 2: Çeliğin içi','Karbon, su verme, meneviş, hurda seçmek.',[karbon,suver,hurda]),
 ('Bölüm 3: Bıçak','Ağız, yapım, sap ve kendi bıçağını bilemek.',[anatomi,agizd,yapim,sapd,bile]),
 ('Bölüm 4: Usta','Desenli çelik, göktaşı hançerler, yasa ve kendi ateşin.',[sam_,tarih,yasa,basla,gun])],
 sub='Kâmil Usta’nın yanında çıraklık: rengi oku, kanca döv, bıçağa su ver. Sonra evdeki kör bıçağı taşta kendin bile.',
 review=[dict(k='Dövme rengi',v='Turuncu, 900–1180 °C. Koyu kırmızıda vurulmaz, beyazda çelik yanar.'),dict(k='Karbon',v='%0,1–0,3 kanca ve menteşe; %0,6–1,0 bıçak ve yay; %2 üstü döküm, dövülmez.'),dict(k='Hacim aynı kalır',v='İncelen çubuk uzar, şişirilen çubuk kısalır.'),dict(k='Su verme',v='770 °C’nin az üstü (mıknatıs bırakır), sonra ılık yağ. Çıkınca eğe kaymalı.'),dict(k='Meneviş',v='Saman: ustura, bıçak. Kahve ve mor: balta, keski. Mavi: yay.'),dict(k='Bıçak için meneviş',v='200 °C fırında iki saat, iki kez; aynı gün.'),dict(k='Kıvılcım',v='Uzun ve düz: az karbon. Kısa ve yıldızlı: çok karbon.'),dict(k='Ocağa girmez',v='Galvanizli demir ve kapalı kap.'),dict(k='Yanan yağ',v='Metal kapak kapatılır. Su dökülmez.'),dict(k='Mutfak açısı',v='Her yanda 15–20 derece. Baltada 25–30.'),dict(k='Çapak',v='Ağız boyunca öbür yanda pürüz: o yan tamam, bıçağı çevir. En son deri kayış.'),dict(k='Bin numara taş',v='Tek taş alacaksan bu. Küçük numara kaba, büyük numara ince.'),dict(k='6136',v='Kama, hançer, sustalı yasak. Mutfak ve iş bıçağı yalnız işi için taşınır; santim sınırı yok.')])
