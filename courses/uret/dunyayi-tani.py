from dunya2 import *
ID='dunyayi-tani'
f=f'{KOK}/{ID}.json'
if not os.path.exists(f):
  open(f,'w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Dünya haritası',sub='',cat='kultur',icon='🌍',theme='petrol',hero='dunya',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Haritayı okumak','Kıtalar, yalan söyleyen harita, dünya saati.',[kita,boyut,saat]),
 ('Bölüm 2: Avrupa','Batı, kuzey, Tuna boyu ve Balkanlar.',[bati,kuzey,dogu]),
 ('Bölüm 3: Asya','Orta Doğu’dan Japonya’ya.',[ortadogu,ortaasya,guneyasya,gdasya,doguasya]),
 ('Bölüm 4: Afrika, Amerika, Okyanusya','Sahra, And Dağları, ada ülkeleri, kutuplar.',[kafrika,afrika,kamerika,oamerika,gamerika,okyanusya]),
 ('Bölüm 5: Dünya nasıl işler?','Boğazlar, uçuş yolları, nüfus, tuhaf sınırlar, karışan adlar, eşyanın yolculuğu.',[bogaz,ucus,nufus,sinir,karis,bir]),
 ('Bölüm 6: Boş dünya','Yazısız haritada son sınav.',[sinav])],harita=H,yerler=yerler,
 sub='100’den çok şehir ve yer, gerçek siyasi harita. Grönland’ı ekvatora indir, dört kıtayı aynı saatte buluştur, gemiyi boğazlardan geçir, Norveç’ten Kuzey Kore’ye iki sınırla git.',review=REV)
