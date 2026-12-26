"""Navigasyonsuz İstanbul: kavşaklar ve tabelalar. Metinler OpenStreetMap'teki `destination` etiketlerinden (Aralık 2026, ODbL),
okunur kalsın diye en çok dört satıra indirildi. Renk kuralı: KGM, Erişme Kontrollü Karayollarında Trafik İşaretleme Standartları."""
K1='15 Temmuz Şeh. Köp.';K2='Fatih S. Mehmet Köp.';K3='Yavuz S. Selim Köp.'
Ye,Ma,Be='yesil','mavi','beyaz'
def d(y,z=Be,no='',git=None,h=None,yan=None,ara=None,uy=None,duz=0,sol=0):
  r=dict(z=z,y=y.split('/'),ok='asagi' if duz else 'sol' if sol else 'sag')
  for k,v in dict(no=no.split(),git=git,hedef=h.split() if h else None,yan=dict(a=yan[0],d=list(yan[1:])) if yan else None,ara=ara,uy=uy).items():
    if v:r[k]=v
  return r
E,W='E-5, doğuya','E-5, batıya';TE,TW='TEM, doğuya','TEM, batıya'
KG='**Köprüyü geçtin.** Artık Anadolu yakasındasın.';KA='**Köprüyü geçtin.** Artık Avrupa yakasındasın.'
N=dict(
# E-5 / O-1 doğuya
cob_e=('Çobançeşme',E,40.9890,28.8190,[d('Ataköy/Aksaray/Ankara',Ma,'D-100','inc_e',duz=1),d('Mahmutbey/Edirne/İstanbul Havalimanı',Ye,'O-7','bas_n')]),
inc_e=('İncirli',E,40.9975,28.8710,[d(f'Topkapı/{K1}/Ankara',Ma,'D-100','top_e',duz=1),d('Bahçelievler/Güngören',yan=('Bahçelievler','top_e','cob_w'))]),
top_e=('Topkapı',E,41.0180,28.9140,[d(f'Mecidiyeköy/{K1}/Ankara',Ye,'O-1','hal_e',duz=1),d('Aksaray/Sahilyolu/Avrasya Tüneli',git='avr_e',h='aksaray')]),
hal_e=('Haliç Köprüsü',E,41.0380,28.9360,[d(f'Okmeydanı/Mecidiyeköy/{K1}/Ankara',Ye,'O-1','okm_e',duz=1),d('Ayvansaray/Eyüpsultan/Eminönü',h='eminonu eyup',yan=('Eyüpsultan','okm_e','top_w'))]),
okm_e=('Okmeydanı',E,41.0560,28.9615,[d(f'Çağlayan/{K1}/Kadıköy/Ankara',Ye,'O-1','cag_e',duz=1),d(f'Kağıthane/İstanbul Havalimanı/{K2}',Ye,'O-2','has_n')]),
cag_e=('Çağlayan',E,41.0670,28.9780,[d(f'Mecidiyeköy/{K1}/Kadıköy/Ankara',Ye,'O-1','zin_e',duz=1),d('Çağlayan/Şişli/Taksim',h='sisli taksim',yan=('Şişli','zin_e','okm_w'))]),
zin_e=('Zincirlikuyu',E,41.0675,29.0050,[d(f'{K1}/Kadıköy/Ankara',Ye,'O-1','bey_e',ara=KG,uy='Köprüye çıktın; dönüşü yok. **Karşıya geçtin.** Şimdi Beylerbeyi çıkışından dönmek gerekir.',duz=1),d('Levent/Etiler/Sarıyer',git='buy_n',h='levent'),d('Gayrettepe/Beşiktaş',h='besiktas',yan=('Gayrettepe','bey_e','cag_w'))]),
bey_e=('Beylerbeyi',E,41.0385,29.0435,[d('Altunizade/Kadıköy/Ankara',Ye,'O-1','alt_e',duz=1),d('Üsküdar/Beylerbeyi/Beykoz',h='uskudar beylerbeyi',yan=('Beylerbeyi','alt_e','bal_w'))]),
alt_e=('Altunizade',E,41.0235,29.0475,[d('Kadıköy/Ankara',Ye,'O-1','cam_e',duz=1),d('Ümraniye/Çamlıca/Şile',h='camlica',yan=('Çamlıca','cam_e','alt_w'))]),
cam_e=('Çamlıca',E,41.0070,29.0605,[d('Kadıköy/Göztepe/Avrasya Tüneli',Ma,'D-100','uzu_s',duz=1),d('Dudullu/Sabiha Gökçen Hav./Ankara',Ye,'O-4','anb_e')]),
uzu_s=('Uzunçayır',E,41.0005,29.0545,[d('Göztepe/Bostancı/Kocaeli',Ma,'D-100','goz_e',duz=1),d('Akasya AVM/Ünalan/Acıbadem',h='akasya',yan=('Acıbadem','goz_e','alt_w')),d('Fikirtepe/Kadıköy',h='kadikoy',yan=('Fikirtepe','goz_e','alt_w'))]),
goz_e=('Göztepe',E,40.9930,29.0730,[d('Bostancı/Kartal/Kocaeli',Ma,'D-100','koz_e',duz=1),d('Göztepe/Ataşehir',h='goztepe',yan=('Göztepe','koz_e','uzu_w'))]),
koz_e=('Kozyatağı',E,40.9800,29.0970,[d('Kartal/Pendik/Kocaeli',Ma,'D-100',h='kartal bostanci',yan=('Maltepe',None,'bos_w'),duz=1),d(f'Ümraniye/{K2}/Ankara',Ye,'O-2 O-4','ana_n')]),
# E-5 / O-1 batıya
bos_w=('Bostancı',W,40.9650,29.1060,[d('Kadıköy/Harem/Edirne',Ma,'D-100','goz_w',duz=1),d(f'Ümraniye/{K2}/Ankara',Ye,'O-2','ana_n')]),
goz_w=('Göztepe',W,40.9940,29.0750,[d(f'Kadıköy/Harem/{K1}',Ma,'D-100','uzu_w',duz=1),d('Libadiye/Ümraniye/Çamlıca',yan=('Libadiye','koz_e','uzu_w'))]),
uzu_w=('Uzunçayır',W,40.9980,29.0585,[d('Acıbadem/Avrasya Tüneli/Üsküdar',Ma,'D-100','tun_w',duz=1),d(f'{K1}/Edirne',Ye,'O-1','alt_w'),d('Fikirtepe/Kadıköy',h='kadikoy',yan=('Fikirtepe','goz_e','alt_w'))]),
sog=('Söğütlüçeşme','Kadıköy çıkışı',40.9910,29.0360,[d(f'Fikirtepe/{K1}/Edirne/Ankara',Ma,'','uzu_n',duz=1),d('Acıbadem/Üsküdar',h='uskudar',yan=('Acıbadem','goz_e','alt_w'))]),
uzu_n=('Uzunçayır','E-5 girişi',40.9970,29.0560,[d(f'{K1}/Edirne',Ye,'O-1','alt_w',sol=1),d('Göztepe/Bostancı/Kocaeli',Ma,'D-100','goz_e')]),
tun_w=('Koşuyolu','Tünel yolu, batıya',41.0030,29.0370,[d('Avrasya Tüneli/Bakırköy',Ma,'','sah_w',ara='**Denizin altından** geçtin. Avrupa yakasındasın.',duz=1),d('Harem/Üsküdar',h='uskudar',yan=('Harem','goz_e','alt_w'))]),
sah_w=('Kazlıçeşme','Sahil yolu, batıya',40.9880,28.9120,[d('Bakırköy/Yeşilköy/Florya',h='bakirkoy yesilkoy',yan=('Ataköy','inc_e','cob_w'),duz=1),d('Topkapı/Çevreyolu',git='top_e')]),
alt_w=('Altunizade',W,41.0215,29.0485,[d(f'{K1}/Edirne',Ye,'O-1','bal_w',ara=KA,duz=1),d('Altunizade/Bağlarbaşı/Üsküdar',h='uskudar',yan=('Bağlarbaşı','cam_e','bal_w'))]),
bal_w=('Balmumcu',W,41.0560,29.0170,[d('Levent/Atatürk Havalimanı/Edirne',Ye,'O-1','zin_w',duz=1),d('Beşiktaş/Ortaköy/Karaköy',h='besiktas ortakoy karakoy',yan=('Balmumcu','bey_e','zin_w'))]),
zin_w=('Zincirlikuyu',W,41.0665,29.0125,[d('Mecidiyeköy/Aksaray/Edirne',Ye,'O-1','cag_w',duz=1),d('Levent/Sarıyer/2. Çevreyolu',git='buy_n',h='levent')]),
cag_w=('Çağlayan',W,41.0680,28.9830,[d('Aksaray/Otogar/Edirne',Ye,'O-1','okm_w',duz=1),d('Çağlayan/Şişli/Taksim',h='sisli taksim',yan=('Şişli','zin_e','okm_w'))]),
okm_w=('Okmeydanı',W,41.0565,28.9630,[d('Edirnekapı/Aksaray/Edirne',Ye,'O-1','top_w',duz=1),d('Okmeydanı/Kasımpaşa',yan=('Kasımpaşa','cag_e','top_w'))]),
top_w=('Topkapı',W,41.0300,28.9235,[d('Merter/Bakırköy/Atatürk Havalimanı',Ma,'D-100','inc_w',duz=1),d('Topkapı/Aksaray/Avrasya Tüneli',git='avr_e',h='aksaray')]),
inc_w=('İncirli',W,40.9980,28.8720,[d('Atatürk Havalimanı/Avcılar/Edirne',Ma,'D-100','cob_w',duz=1),d('Bakırköy/Bahçelievler',h='bakirkoy',yan=('Bakırköy','top_e','cob_w'))]),
cob_w=('Çobançeşme',W,40.9950,28.8240,[d('Küçükçekmece/Avcılar/Tekirdağ',Ma,'D-100',h='avcilar',yan=('Avcılar','cob_e',None),duz=1),d('Mahmutbey/Edirne/İstanbul Havalimanı',Ye,'O-7','bas_n'),d('Atatürk Havalimanı/Yeşilköy',h='yesilkoy',yan=('Yeşilköy','cob_e','bas_n'))]),
# tünel, doğuya
avr_e=('Yenikapı','Sahil yolu, doğuya',41.0020,28.9490,[d('Avrasya Tüneli/Üsküdar',Ma,'','tun_e',ara='**Denizin altından** geçtin. Anadolu yakasındasın.',duz=1),d('Kumkapı/Sultanahmet/Sirkeci',h='sultanahmet eminonu',yan=('Kumkapı','top_e','sah_w'))]),
tun_e=('Koşuyolu','Tünel çıkışı, doğuya',41.0035,29.0300,[d(f'Acıbadem/{K1}/Kocaeli',Ma,'D-100','uzu_n',duz=1),d('Koşuyolu/Üsküdar',h='uskudar',yan=('Koşuyolu','goz_e','alt_w'))]),
# Basın Ekspres
bas_n=('Güneşli','Basın Ekspres, kuzeye',41.0270,28.8120,[d('İkitelli/Başakşehir/İstanbul Havalimanı',Ye,'O-7','mah_n',duz=1),d('Güneşli/Bağcılar',h='gunesli',yan=('Güneşli','mah_n','bas_s'))]),
bas_s=('Güneşli','Basın Ekspres, güneye',41.0300,28.8110,[d('Yenibosna/Atatürk Havalimanı/Bakırköy',Ye,'O-7','cob_e',duz=1),d('Sefaköy/Halkalı',yan=('Sefaköy','cob_e','bas_n'))]),
mah_n=('Mahmutbey','Basın Ekspres, kuzeye',41.0590,28.8105,[d('Başakşehir/İstanbul Havalimanı',Ye,'O-7',h='havalimani',yan=('Başakşehir','mah_s',None),duz=1),d(f'{K2}/Kadıköy/Ankara',Ye,'O-2','has_e'),d('Masko/Mall of İstanbul',h='mall',yan=('İkitelli','mah_s',None))]),
mah_s=('Mahmutbey','O-7, güneye',41.0640,28.8130,[d('Güneşli/Atatürk Havalimanı/Bakırköy',Ye,'O-7','bas_s',duz=1),d(f'{K2}/Kadıköy/Ankara',Ye,'O-2','has_e')]),
# TEM doğuya
has_e=('Hasdal',TE,41.0990,28.9620,[d('Beşiktaş/Sarıyer/Ankara',Ye,'O-2','sey_e',duz=1),d('Kemerburgaz/İstanbul Havalimanı',Ma,'D-020',h='havalimani',yan=('Kemerburgaz','sey_e','mah_w'))]),
has_n=('Hasdal','Okmeydanı yolu, kuzeye',41.0900,28.9600,[d('Kemerburgaz/İstanbul Havalimanı',Ma,'D-020',h='havalimani',yan=('Kemerburgaz','sey_e','mah_w'),duz=1),d('Beşiktaş/Sarıyer/Ankara',Ye,'O-2','sey_e'),d('Otogar/Edirne',Ye,'O-2','mah_w')]),
has_s=('Hasdal','D-020, güneye',41.1080,28.9560,[d('1. Çevreyolu/Okmeydanı/Taksim',Be,h='taksim',yan=('Okmeydanı','cag_e','okm_w'),duz=1),d('Beşiktaş/Sarıyer/Ankara',Ye,'O-2','sey_e'),d('Otogar/Edirne',Ye,'O-2','mah_w')]),
sey_e=('Seyrantepe',TE,41.1020,28.9930,[d(f'{K2}/Kadıköy/Ankara',Ye,'O-2','kav_e',ara=KG,uy='**2. köprüyü** geçtin; hedef karşıda kaldı. Kavacık’tan dön.',duz=1),d('Levent/Sarıyer/Beşiktaş',git='lev_x')]),
kav_e=('Kavacık',TE,41.0885,29.0905,[d('Kadıköy/Ankara',Ye,'O-2','umr_e',duz=1),d('Kavacık/Beykoz/Riva',h='beykoz',yan=('Kavacık','umr_e','lev_w'))]),
umr_e=('Ümraniye',TE,41.0300,29.1200,[d('Kadıköy/Ankara',Ye,'O-2','ana_e',duz=1),d('Çamlıca/Ümraniye/Üsküdar',h='uskudar',yan=('Ümraniye','ana_e','kav_w'))]),
ana_e=('Ataşehir',TE,41.0050,29.1210,[d('Sabiha Gökçen Hav./Kocaeli/Ankara',Ye,'O-4 E-80',h='sabiha',yan=('Sultanbeyli',None,'ana_w'),duz=1),d('Kadıköy/Bostancı',Ma,'D-100','koz_s'),d('Ataşehir/Finans Merkezi',h='atasehir finans',yan=('Ataşehir','koz_s','umr_w'))]),
koz_s=('Kozyatağı','E-5 girişi',40.9810,29.0990,[d('Kadıköy/Harem/Edirne',Ma,'D-100','goz_w',sol=1),d('Bostancı/Kartal/Kocaeli',Ma,'D-100',h='bostanci kartal',yan=('Bostancı',None,'bos_w'))]),
# TEM batıya
ana_n=('Ataşehir','E-5’ten TEM’e',40.9960,29.1160,[d(f'Ümraniye/{K2}/Edirne',Ye,'O-2','umr_w',duz=1),d('Sabiha Gökçen Hav./Kocaeli/Ankara',Ye,'O-4 E-80',h='sabiha',yan=('Sultanbeyli',None,'ana_w')),d('Ataşehir/Finans Merkezi',h='atasehir finans',yan=('Ataşehir','koz_s','umr_w'))]),
anb_e=('Ataşehir','O-4, doğuya',41.0005,29.1090,[d('Sabiha Gökçen Hav./Kocaeli/Ankara',Ye,'O-4 E-80',h='sabiha',yan=('Sultanbeyli',None,'ana_w'),duz=1),d(f'Ümraniye/{K2}/Edirne',Ye,'O-2','umr_w'),d('Ataşehir/Yenisahra',h='atasehir',yan=('Ataşehir','koz_s','umr_w'))]),
ana_w=('Ataşehir',TW,40.9970,29.1320,[d(f'Ümraniye/{K2}/Edirne',Ye,'O-2','umr_w',duz=1),d('1. Çevreyolu/Çamlıca/Üsküdar',Ye,'O-4 O-1','alt_w')]),
umr_w=('Ümraniye',TW,41.0290,29.1190,[d(f'{K2}/Edirne',Ye,'O-2','kav_w',duz=1),d('Çamlıca/Ümraniye/Üsküdar',h='uskudar',yan=('Ümraniye','ana_e','kav_w'))]),
kav_w=('Kavacık',TW,41.0895,29.0920,[d(f'{K2}/İstanbul Havalimanı/Edirne',Ye,'O-2','lev_w',ara=KA,duz=1),d('Kavacık/Beykoz/Anadolu Hisarı',h='beykoz',yan=('Kavacık','umr_e','lev_w'))]),
lev_w=('Levent',TW,41.0920,29.0300,[d('İstanbul Havalimanı/Otogar/Edirne',Ye,'O-2','sey_w',duz=1),d('Levent/Beşiktaş/Sarıyer',git='lev_x')]),
sey_w=('Seyrantepe',TW,41.1010,28.9880,[d('Otogar/Gaziosmanpaşa/Edirne',Ye,'O-2','has_w',duz=1),d('Ayazağa/Vadistanbul',h='vadistanbul',yan=('Ayazağa','sey_e','has_w'))]),
has_w=('Hasdal',TW,41.0995,28.9640,[d('Otogar/Gaziosmanpaşa/Edirne',Ye,'O-2','mah_w',duz=1),d(f'Kemerburgaz/İstanbul Havalimanı',Ma,'D-020',h='havalimani',yan=('Kemerburgaz','sey_e','mah_w'))]),
mah_w=('Mahmutbey',TW,41.0625,28.8220,[d('Avcılar/Edirne',Ye,'O-3',h='avcilar',yan=('Bahçeşehir','has_e',None),duz=1),d('Güneşli/Atatürk Havalimanı/Bakırköy',Ye,'O-7','bas_s'),d('İkitelli O.S.B./Mall of İstanbul',h='mall',yan=('İkitelli','has_e',None))]),
# Büyükdere Caddesi, Barbaros
buy_n=('Levent','Büyükdere Caddesi, kuzeye',41.0830,29.0110,[d('Maslak/İstinye/Sarıyer',git='mas_n',duz=1),d(f'{K2}/Kadıköy/Ankara',Ye,'O-2','kav_e',ara=KG)]),
mas_n=('Maslak','Büyükdere Caddesi, kuzeye',41.1080,29.0200,[d('Sarıyer/Tarabya/Kilyos',h='sariyer',yan=('Hacıosman','kav_e','sey_w'),duz=1),d('İstinye/Emirgan/İstinyePark',h='istinyepark',yan=('İstinye','kav_e','sey_w'))]),
lev_x=('Levent çıkışı','TEM’den iniş',41.0890,29.0130,[d('Levent/Zincirlikuyu/Beşiktaş',git='zin_s',h='levent',sol=1),d('Maslak/İstinye/Sarıyer',git='mas_n')]),
zin_s=('Zincirlikuyu','Büyükdere Caddesi, güneye',41.0710,29.0148,[d('Balmumcu/Beşiktaş/Karaköy',h='besiktas karakoy',yan=('Balmumcu','bey_e','zin_w'),duz=1),d(f'{K1}/Kadıköy/Ankara',Ye,'O-1','bey_e',ara=KG),d('Mecidiyeköy/Şişli/Taksim',git='cag_w',h='taksim sisli mecidiyekoy')]),
bes_n=('Barbaros Bulvarı','Beşiktaş’tan yukarı',41.0530,29.0090,[d('Zincirlikuyu/Levent/Çevreyolu',git='buy_n',h='levent',duz=1),d(f'{K1}/Kadıköy/Ankara',Ye,'O-1','bey_e',ara=KG)]),
# havalimanı
iha=('Havalimanı çıkışı','D-020, güneye',41.2110,28.8330,[d('Göktürk/Kemerburgaz/Hasdal',Ma,'D-020','has_s',duz=1),d('Başakşehir/Mahmutbey/Bakırköy',Ye,'O-7','mah_s'),d(f'{K3}/Kocaeli/Ankara',Ye,'O-7','riv_e',uy='**3. köprüye** gidiyorsun: şehre hiç girmeden karşıya geçen yol. Uzun bir dönüş seni bekliyor.')]),
riv_e=('Riva','O-7, doğuya',41.1700,29.1600,[d('Kocaeli/Ankara',Ye,'O-7',yan=('Çekmeköy',None,'umr_w'),duz=1),d('Kavacık/Beykoz',git='kav_w',h='beykoz')]),
)
