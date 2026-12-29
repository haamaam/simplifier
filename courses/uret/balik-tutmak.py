from balik3 import *
ID='balik-tutmak'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Balık tutmak',sub='',cat='hobi',icon='🎣',theme='petrol',hero='balik',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Takım','İskelede ilk akşam, kamış, düğüm, iğne.',[ilk,olta,dugum,takim]),
 ('Bölüm 2: Balık gibi düşün','Duyuları, yeri, saati ve sofrası.',[duyu,nerede,zaman,yem]),
 ('Bölüm 3: Altı yol','Çapari, kumsal, spin, göl, dere, sandal.',[capari,surf,spin,tatli,alabalik,tekne]),
 ('Bölüm 4: Balık oltada','Mücadele, bırakmak, mutfak.',[mucadele,birak,mutfak]),
 ('Bölüm 5: Irmakta elle balık','Oltasız: doğru taş, sakin el, sağlam dönüş.',[elavi,elirmak,elsok,elhis,elcik,elgun]),
 ('Bölüm 6: Yola çıkmadan','Kurallar, tehlikeler, Türkiye haritası.',[kural,guvenlik,harita,sinav])],harita=H,yerler=Y,
 sub='İskelede ilk istavritten dere ağzındaki levreğe. Düğümü bağla, suyu oku, takımı kur, balığı kopartmadan kepçeye getir, cetvelle ölç, gerekirse bırak. Irmakta taşın altından elle balık çıkarmayı da öğren. Türkiye’nin suları ve güncel kurallarıyla.',
 review=[dict(k='İğne numarası',v='Büyüdükçe iğne küçülür; 1’den sonra 1/0, 2/0 diye büyür.'),dict(k='Düğümü sıkmadan önce',v='Islat: sürtünme ısısı misinayı zayıflatır.'),dict(k='Örgü ipe hangi düğüm?',v='Palomar; kıskaç kayar.'),dict(k='Fren kaça ayarlanır?',v='Misinanın dayanımının dörtte biri ile üçte biri arasına.'),dict(k='Balık kaçarken',v='Sarma. Durunca kaldır, indirirken sar; dönünce hızlı sar.'),dict(k='Balık nerede durur?',v='Değişen yerde: sazın bittiği çizgi, yamaç, batık ağaç, dere ağzı.'),dict(k='İstavritin en küçük boyu',v='12 cm (Eylül 2026’dan beri).'),dict(k='Akarsuda alabalık yemi',v='Yalnız yapay yem. 1 Ekim–28 Şubat yasak.'),dict(k='Trakonya battı',v='En çok 45 derecelik sıcak suda 30–90 dakika; ağırsa hastane.'),dict(k='Balon balığı',v='Hiçbir parçası yenmez; pişirmek zehri yok etmez.'),dict(k='Elle balık: hangi taş?',v='Akan suda, gölgede, tek ağızlı, içi geniş, oynamayan.'),dict(k='Elle balık: nereden kavranır?',v='Solungacın hemen arkası ve kuyruk sapı; ortadan sıkma.'),dict(k='Çayın suyu birden bulandı',v='Hemen kıyıya ve yukarı: sel ya da baraj suyu.'),dict(k='Bıyıklı balığın yumurtası',v='Zehirli; iç organlarla birlikte at.'),dict(k='Koyu etli balık ılıkta beklerse',v='Histamin oluşur; pişirmek kurtarmaz. Hemen buz.')])
