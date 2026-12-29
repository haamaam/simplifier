"""Araba alırken: kendi eksperin ol. Kaynaklar ve tarihler eksper1.py ile eksper2.py başlarında."""
from eksper2 import *
ID='araba-alirken'
def zeminsiz(o):   # drawings of parts float in the picture; only cars and people stand on a floor
  if isinstance(o,list):
    for v in o:zeminsiz(v)
  elif isinstance(o,dict):
    a=o.get('a')
    if isinstance(a,dict) and 'zz' in a and not any(isinstance(v,dict) and v.get('k') in('araba','kisi','dukkan','teker') for v in a.values()):del a['zz']
    for v in o.values():zeminsiz(v)
for d in[sen,ilan,kayit,eks,motor,soguk,duman,komp,triger,hararet,atmos,turbob,lpg,dizel,filtre,manuel,tork,cift,cvt,hangi,alt,govde,tip,kronik,defter,pazar,son,liste]:zeminsiz(d['steps'])
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='Araba alırken: kendi eksperin ol',sub='',cat='arac',icon='🔎',theme='petrol',hero='eksper',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: Gitmeden önce','Sana uyan araba, ilan, kayıtlar, ekspertiz.',[sen,ilan,kayit,eks]),
 ('Bölüm 2: Motorun ömrünü okumak','Ses, duman, basınç, triger, hararet.',[motor,soguk,duman,komp,triger,hararet]),
 ('Bölüm 3: Yakıtına göre','Atmosferik, turbo, LPG’li ve dizel ayrı ayrı.',[atmos,turbob,lpg,dizel,filtre]),
 ('Bölüm 4: Şanzımanına göre','Manuel, klasik otomatik, çift kavrama, CVT.',[manuel,tork,cift,cvt,hangi]),
 ('Bölüm 5: Gövde ve kullanım','Alttan bakış, kaza izleri, arabanın cinsi.',[alt,govde,tip]),
 ('Bölüm 6: Para ve karar','Bilinen dertler, masraf defteri, pazarlık, dört araba ve kontrol listen.',[kronik,defter,pazar,son,liste])],
 sub='Motoru sesinden, dumanından, basıncından oku; şanzımanın yorgunluğunu yolda yakala. Benzinli, turbo, LPG’li, dizel; manuel, otomatik, çift kavrama ve CVT ayrı ayrı. Sonunda arabanın başında açacağın kontrol listesi.',
 review=[dict(k='Soğuk marş',v='Kaput soğukken git; ses ve duman ilk marşta çıkar.'),dict(k='Mavi duman',v='Yağ yanıyor: gazda sürekliyse segman, bekleyince tek pufsa sübap lastiği.'),dict(k='Beyaz duman, ısınınca da',v='Kapak contası şüphesi.'),dict(k='Yağ damlatınca basınç yükseldi',v='Kaçak segmanda; değişmediyse sübapta.'),dict(k='Kompresyon kuralı',v='Silindirler arası fark yüzde 10’u geçmemeli.'),dict(k='Islak kayış',v='Yağın içinde çalışan triger kayışı; eski yağ ufalar, süzgeci tıkar.'),dict(k='LPG’de titreme',v='Yalnız gazdaysa LPG sistemi, iki yakıtta da varsa motor.'),dict(k='Kurum filtresi',v='Uzun yolda yakarak temizlenir; kül birikir, sonunda dolar.'),dict(k='Çift kütleli volan',v='İki parçalı, yaylı volan; boşta tıkırtı yorgunluk işaretidir.'),dict(k='Tork konvertörü kilidi',v='60–80’de sabit hızda titreme.'),dict(k='Kuru çift kavrama',v='Dur kalkta ısınır; kalkışta titreme aşınmadır.'),dict(k='CVT’de devir',v='Sabit kalması olağan, dalgalanması kayış kaymasıdır.'),dict(k='Punta kaynağı',v='Kapı fitilinin altındaki eşit çukurlar; yoksa o yan onarılmıştır.'),dict(k='Galeri garantisi',v='8 yaş ve 160 bin km altında: motor, şanzıman, elektrik; 3 ay ya da 5.000 km.')])
