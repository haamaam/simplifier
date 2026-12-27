"""Eski sınırlar için parçalı harita: Avrupa, Orta Doğu, Kuzey Afrika. Natural Earth illeri (kamu malı) tarihî parçalara birleştirilir.
Kullanım: python -X utf8 eski_veri.py <ham veri klasörü>  → veri/eski-harita.json, ../gorsel/eski-kabartma.jpg
Birim: 500 metre (u=2 birim/km). Sınırlar bugünkü il sınırlarından yaklaşık kurulur; DEVLET[yıl] listeleri kursların üreticisinde kullanılır."""
import json,sys,os
import numpy as np,shapely
from shapely.geometry import shape,box
from shapely.ops import unary_union,transform
from cografya_veri import halkalar,cizgi,ac,golge,KOK
PRO=dict(b0=-13.0,e0=71.5,b1=66.0,e1=11.0,kx=165.4,ky=222.4,u=2)   # kx = 2*111.32*cos(42°)
def grup(**k): return {n:p for p,L in k.items() for n in L}
AY={
'GRC':grup(GRMK=['Kentriki Makedonia','Dytiki Makedonia','Ayion Oros'],GRTR=['Anatoliki Makedonia kai Thraki'],GREP=['Ipeiros'],GRTE=['Thessalia'],GRIO=['Ionioi Nisoi'],GRKR=['Kriti'],GRAD=['Voreio Aigaio'],GRNA=['Notio Aigaio']),
'BGR':grup(BGPL=['Plovdiv','Pazardzhik','Stara Zagora','Sliven','Yambol','Burgas','Haskovo'],BGMK=['Blagoevgrad'],BGRO=['Smolyan','Kardzhali'],BGDO=['Dobrich','Silistra']),
'SRB':grup(SRVO=['Južno-Backi','Južno-Banatski','Severno-Backi','Severno-Banatski','Srednje-Banatski','Sremski','Zapadno-Backi'],SRNI=['Nišavski','Pirotski','Toplicki','Jablanicki','Pcinjski'],SRSA=['Raški']),
'ROU':grup(RODO=['Tulcea','Constanta'],ROTR=['Alba','Arad','Bihor','Bistrita-Nasaud','Brasov','Caras-Severin','Cluj','Covasna','Harghita','Hunedoara','Maramures','Mures','Salaj','Satu Mare','Sibiu','Timis'],ROBU=['Suceava']),
'UKR':grup(UKGA=["L'viv","Ivano-Frankivs'k","Ternopil'"],UKZA=['Transcarpathia'],UKCE=['Chernivtsi'],UKVO=['Volyn','Rivne'],UKRI=['Crimea']),
'RUS':grup(RUKA=['Kaliningrad'],UKRI=['Crimea']),
'POL':grup(PLDE=['West Pomeranian','Lubusz','Lower Silesian','Opole','Warmian-Masurian'],PLPO=['Greater Poland','Pomeranian','Kuyavian-Pomeranian','Silesian'],PLGA=['Lesser Poland','Subcarpathian']),
'LTU':grup(LTKL=['Klaipedos'],LTVI=['Vilniaus']),
'BLR':grup(BLBA=['Brest','Grodno']),
'FRA':dict(grup(FRAL=['Bas-Rhin','Haute-Rhin','Moselle']),**{'?guney':'FRVI'}),
'ITA':grup(ITTR=['Trento','Bozen','Trieste','Gorizia']),
'SAU':grup(SAHI=['Al Madinah','Makkah','Tabuk','Al Bahah'],SAAS=['`Asir','Jizan'],SAHA=['Ash Sharqiyah']),
'YEM':grup(YEKU=['Al Bayda\'','Al Hudaydah','Al Jawf','Al Mahwit','Amanat Al Asimah','Amran','Dhamar','Hajjah','Ibb',"Ma'rib",'Raymah','Sa`dah',"Sana'a",'Ta`izz']),
'GEO':grup(GEBA=['Ajaria'],GEAH=['Samtskhe-Javakheti'],GEAB=['Abkhazia']),
'TUR':grup(TRKA=['Kars','Ardahan','Artvin','Iğdir','Iğdır'],TRTR=['Edirne','Kirklareli','Kırklareli','Tekirdag','Tekirdağ']),
'HRV':grup(HRIS=['Istarska']),
}
VICHY=set("Ain;Allier;Alpes-Maritimes;Alpes-de-Haute-Provence;Ardèche;Ariège;Aude;Aveyron;Bouches-du-Rhône;Cantal;Corrèze;Creuse;Dordogne;Drôme;Gard;Gers;Haute-Garonne;Haute-Loire;Haute-Savoie;Haute-Vienne;Hautes-Alpes;Hautes-Pyrénées;Hérault;Indre;Isère;Jura;Loire;Lot-et-Garonne;Lot;Lozère;Puy-de-Dôme;Pyrénées-Orientales;Rhône;Savoie;Tarn-et-Garonne;Tarn;Var;Vaucluse;Corse-du-Sud;Haute-Corse".split(';'))
def eski(ham):
  p=PRO;pr=lambda x,y,z=None:((np.asarray(x)-p['b0'])*p['kx'],(p['e0']-np.asarray(y))*p['ky']);cer=box(-32,4,84,78)
  U={};AD={f['properties']['ADM0_A3']:[f['properties']['NAME_TR'],round(f['properties']['LABEL_X'],2),round(f['properties']['LABEL_Y'],2)] for f in ac(ham,'ne_10m_admin_0_countries')};kul=set()
  for f in ac(ham,'ne_10m_admin_1_states_provinces'):
    q=f['properties'];c=q['adm0_a3'];n=q['name'] or ''
    if c in('GRL','ATA') or f['geometry'] is None: continue
    g=shape(f['geometry']).buffer(0).intersection(cer)
    if g.is_empty: continue
    a=AY.get(c,{});k=a.get(n,c);
    if n in a: kul.add((c,n))
    if c=='FRA' and n in VICHY: k='FRVI'
    if c=='RUS' and k=='RUS' and q['region']=='x': pass
    U.setdefault(k,[]).append(g)
  for c,a in AY.items():
    for n in a:
      if (c,n) not in kul and n[0]!='?': print('ad yok',c,n)
  P={k:unary_union(v).buffer(0) for k,v in U.items()}
  # W Thrace is east of the Nestos, E Macedonia west of it; Dodecanese and Cyclades; Italian and Vichy pieces come from province lists
  def bol(k,b,yeni):
    P[yeni]=P[k].intersection(b);P[k]=P[k].difference(b)
  bol('GRTR',box(24.62,40,27,42),'GRBT');P['GRMK']=unary_union([P['GRMK'],P.pop('GRTR')])
  bol('GRNA',box(26.15,34,30,38),'GR12')
  b=P.get('CYN')
  if b is not None: P['CYP']=unary_union([P['CYP'],P.pop('CYN')]+([P.pop('CNM')] if 'CNM' in P else [])).buffer(.02).buffer(-.02)
  if 'KOS' in P: P['SRSA']=P['SRSA']   # Sandžak stays apart from Kosovo
  K=[k for k in P if not P[k].is_empty];G=[transform(pr,P[k]) for k in K];S=shapely.coverage_simplify(np.array(G,dtype=object),9)
  il={}
  for k,s in zip(K,S):
    s=s.buffer(0);A=max((q.area for q in (s.geoms if hasattr(s,'geoms') else [s])),default=0);v=halkalar(s,min(260,A*.5))
    if v: il[k]=v
  gol=[transform(pr,shape(f['geometry'])).simplify(5) for f in ac(ham,'ne_10m_lakes') if f['geometry'] and f['geometry']['coordinates'] and shape(f['geometry']).intersects(cer)];gol=[q for g in gol for q in halkalar(g.buffer(0),900)]
  irm={}
  R={'Danube':'tuna','Donau':'tuna','Dunav':'tuna','Dunarea':'tuna','Duna':'tuna','Rhine':'ren','Rhein':'ren','Volga':'volga','Tigris':'dicle','Dicle':'dicle','Euphrates':'firat','Al Furat':'firat','Firat':'firat','Nile':'nil','An Nil':'nil','Somme':'somme','Marne':'marne','Don':'don','Dnipro':'dinyeper','Dnieper':'dinyeper','Vistula':'vistul','Wisla':'vistul','Prut':'prut','Sakarya':'sakarya'}
  ad=set()
  for f in ac(ham,'ne_10m_rivers_lake_centerlines'):
    n=f['properties'].get('name_en') or f['properties'].get('name') or '';m=f['properties'].get('name') or '';ad.add(n)
    k=R.get(n) or R.get(m)
    if k and f['geometry']:
      g=shape(f['geometry']).intersection(cer)
      if not g.is_empty: irm.setdefault(k,[]).append(transform(pr,g).simplify(5))
  irm={k:cizgi(unary_union(v),40) for k,v in irm.items()}
  H=dict(pro='eski',siyasi=1,kure=1,tek='ülke',**{k:p[k] for k in('b0','e0','kx','ky','u')},w=round((p['b1']-p['b0'])*p['kx']),h=round((p['e0']-p['e1'])*p['ky']),zum=[60,7000],il=il,komsu={},gol=gol,irmak=irm,yol={},hat={},kabart='eski-kabartma',
         ilad={k:AD.get(k,[k,0,0]) for k in il})
  golge(ham,p,H['w'],H['h'],KOK+'/gorsel/eski-kabartma.jpg',1500,5)
  return H
if __name__=='__main__':
  H=eski(sys.argv[1]);f=f'{KOK}/uret/veri/eski-harita.json';json.dump(H,open(f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
  print(os.path.getsize(f),len(H['il']),list(H['irmak']));print(' '.join(sorted(H['il'])))
