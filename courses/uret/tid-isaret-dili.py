"""İşaret dili (TİD). Metin isd1.py ve isd2.py; işaretler, çizim ve oyunlar src/mods/isaret.js."""
from isd2 import *
ID='tid-isaret-dili'
if not os.path.exists(f'{KOK}/{ID}.json'):
  open(f'{KOK}/{ID}.json','w',encoding='utf-8').write(json.dumps(dict(id=ID,title='İşaret dili',sub='',cat='kultur',icon='🤟',theme='mor',hero='isaret',flag=True,review=[],units=[]),ensure_ascii=False))
yaz(ID,[
 ('Bölüm 1: İlk gün','Dört parça, seslenmek, selam.',[ilk,sesle,selam]),
 ('Bölüm 2: Parmak alfabesi','29 harf ve kendi adın.',[harf1,harf2,harf3,harf4,ad]),
 ('Bölüm 3: Cümle','Ben, sen, sorular, sıra, anlamadım.',[kisi,soru,sira,anlama]),
 ('Bölüm 4: Gündelik hayat','Sayılar, aile, mola, zaman, acil durum, sohbet.',[sayi,aile,gun,zaman,acil,son])],
 sub='Yan masana sağır bir arkadaş oturuyor. Türk İşaret Dili’yle selam ver, adını yaz, soru sor, cümle kur; işareti yandan, yavaş ve aynada izle.',
 review=[dict(k='Bir işaretin parçaları',v='Elin şekli, yeri, hareketi ve yüz.'),dict(k='Başparmak ağızda / çenede',v='Ağızda su, çenede erkek.'),dict(k='Halka boğazda / ağızda',v='Boğazda teşekkür, ağızda ilaç.'),dict(k='Evet hayır sorusu',v='Kaş kalkar, öne eğilirsin. Eller değişmez.'),dict(k='Ne, nerede, kim sorusu',v='Kaş iner.'),dict(k='Cümle sırası',v='Zaman, kim, neyi, iş. Olumsuz en sonda.'),dict(k='Bir ile on',v='Parmak durursa bir, sallanırsa on.'),dict(k='Dün ve yarın',v='Omzun arkası dün, önü yarın.'),dict(k='Seslenmek',v='El salla, omzuna iki hafif dokun, ışığı yavaşça yakıp söndür.'),dict(k='Noktalı harf',v='Harfin üstünde ya da altında parmak şıklatılır.'),dict(k='Anlamadıysan',v='Ben, anlamak, değil. Sonra: tekrar, yavaş, yaz.')])
