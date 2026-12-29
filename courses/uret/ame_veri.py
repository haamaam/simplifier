"""Amerika haritası: 48 eyalet bugünkü sınırlarıyla; toprak alımlarını göstermek için altı eyalet kabaca bölünür. Çevresi: Kanada, Meksika, Karayipler.
Kullanım: python -X utf8 ame_veri.py <ham veri klasörü> <arazi klasörü>  → veri/ame-harita.json, ../gorsel/ame-kabartma.jpg   Birim 500 m.
Eski sınırlar eyaletlere yuvarlanmıştır: YAKLAŞIKTIR, kursta da böyle yazar."""
import json,sys,os
import numpy as np
from shapely.geometry import shape,box,Polygon
from shapely.ops import unary_union,transform
from cografya_veri import halkalar,cizgi,ac,golge,KOK
PRO=dict(b0=-128.0,e0=51.5,b1=-64.0,e1=16.5,kx=174.0,ky=222.6,u=2)
AD=dict(WA='Washington',OR='Oregon',CA='Kaliforniya',NV='Nevada',ID='Idaho',MT='Montana',WY='Wyoming',UT='Utah',AZ='Arizona',CO='Colorado',NM='New Mexico',TX='Teksas',OK='Oklahoma',KS='Kansas',NE='Nebraska',SD='Güney Dakota',ND='Kuzey Dakota',MN='Minnesota',IA='Iowa',MO='Missouri',AR='Arkansas',LA='Louisiana',WI='Wisconsin',IL='Illinois',MI='Michigan',IN='Indiana',OH='Ohio',KY='Kentucky',TN='Tennessee',MS='Mississippi',AL='Alabama',GA='Georgia',FL='Florida',SC='Güney Carolina',NC='Kuzey Carolina',VA='Virginia',WV='Batı Virginia',MD='Maryland',DE='Delaware',PA='Pennsylvania',NJ='New Jersey',NY='New York',CT='Connecticut',RI='Rhode Island',MA='Massachusetts',VT='Vermont',NH='New Hampshire',ME='Maine')
# eyalet: (yeni parça, kalan ana parçadan ayrılan alan)
BOLUM=dict(CO=[('CO2',[(-106.2,42),(-106.2,38.6),(-102,38),(-101,42)])],WY=[('WY2',[(-109.5,43.4),(-107.2,41.3),(-103,40.5),(-103,46),(-111.5,46),(-111.2,44.6)])],MT=[('MT2',[(-113.6,49.5),(-112.6,46.5),(-113.8,45.6),(-111.2,44.3),(-103,44),(-103,49.5)])],MN=[('MN2',[(-95.2,49.6),(-95.2,47.3),(-94,45.4),(-91,43.2),(-98,43),(-98,49.6)])],AZ=[('AZ2',[(-115.5,33.0),(-108.5,33.0),(-108.5,31),(-115.5,31)])])
ULKE=dict(CAN='CAN',MEX='MEX',CUB='CUB',USG='CUB')
def uret(ham,ar):
  p=PRO;pr=lambda x,y,z=None:((np.asarray(x)-p['b0'])*p['kx'],(p['e0']-np.asarray(y))*p['ky']);cer=box(p['b0']-2,p['e1']-2,p['b1']+2,p['e0']+2);P={}
  for f in ac(ham,'ne_10m_admin_1_states_provinces'):
    q=f['properties']
    if q['adm0_a3']!='USA': continue
    k=q['iso_3166_2'][3:];k='MD' if k=='DC' else k
    if k not in AD: continue
    g=shape(f['geometry']).buffer(0);P[k]=unary_union([P[k],g]).buffer(0) if k in P else g
  for k,L in BOLUM.items():
    for y,c in L: c=Polygon(c);P[y]=P[k].intersection(c).buffer(0);P[k]=P[k].difference(c).buffer(0)
  for f in ac(ham,'ne_10m_admin_0_countries'):
    a=f['properties']['ADM0_A3']
    if a=='USA': continue
    g=shape(f['geometry']).buffer(0).intersection(cer)
    if not g.is_empty: k=ULKE.get(a,'_DIG');P[k]=unary_union([P[k],g]) if k in P else g
  L={**AD,**{y:AD[k] for k,v in BOLUM.items() for y,_ in v},'CAN':'Kanada','MEX':'Meksika','CUB':'Küba','_DIG':''};il={};lab={}
  for k,g in P.items():
    s=transform(pr,g.buffer(.004).buffer(-.004)).simplify(6 if k in L and len(k)<3 else 10).buffer(0);A=max(q.area for q in (s.geoms if hasattr(s,'geoms') else [s]));v=halkalar(s,min(2500,A*.5))
    if v: il[k]=v;c=max((g.geoms if hasattr(g,'geoms') else [g]),key=lambda q:q.area).representative_point();lab[k]=[L.get(k,k),round(c.x,2),round(c.y,2)]
  gol=[q for f in ac(ham,'ne_10m_lakes') if f['geometry'] and shape(f['geometry']).intersects(cer) and f['properties'].get('featurecla')!='Reservoir' for q in halkalar(transform(pr,shape(f['geometry'])).simplify(6).buffer(0),14000)]
  R={'Mississippi':'mississippi','Missouri':'missouri','Ohio':'ohio','Rio Grande':'riogrande','Río Bravo del Norte':'riogrande','Colorado':'colorado','Columbia':'columbia','Hudson':'hudson','Arkansas':'arkansas','Platte':'platte','North Platte':'platte','St. Lawrence':'lawrence','Saint Lawrence':'lawrence','Snake':'snake','Tennessee':'tennessee'};irm={}
  for f in ac(ham,'ne_10m_rivers_lake_centerlines'):
    q=f['properties'];k=R.get(q.get('name') or '') or R.get((q.get('name_en') or '').replace(' River',''))
    if k and f['geometry']:
      g=shape(f['geometry']).intersection(cer)
      if not g.is_empty: irm.setdefault(k,[]).append(transform(pr,g).simplify(7))
  irm={k:cizgi(unary_union(v),60) for k,v in irm.items()}
  H=dict(pro='ame',siyasi=1,kure=1,tek='eyalet',**{k:p[k] for k in('b0','e0','kx','ky','u')},w=round((p['b1']-p['b0'])*p['kx']),h=round((p['e0']-p['e1'])*p['ky']),zum=[200,5600],il=il,komsu={},gol=gol,irmak=irm,yol={},hat={},kabart='ame-kabartma',ilad=lab)
  H['kay']='Natural Earth · kabartma: Terrain Tiles';golge(ar,p,H['w'],H['h'],KOK+'/gorsel/ame-kabartma.jpg',1700,5);return H
if __name__=='__main__':
  H=uret(sys.argv[1],sys.argv[2]);f=f'{KOK}/uret/veri/ame-harita.json';json.dump(H,open(f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print(os.path.getsize(f),len(H['il']),{k:len(v) for k,v in H['irmak'].items()},len(H['gol']));print(' '.join(H['il']))
