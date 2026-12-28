"""Japonya kursu haritası: Japonya il il (bugünkü iller, eski beyliklere YAKLAŞIK karşılık), çevresi ülke ülke; Pasifik’in batısı.
Kullanım: python -X utf8 jap_veri.py <ham veri klasörü> <arazi klasörü>  → veri/jap-harita.json, ../gorsel/jap-kabartma.jpg   Birim 500 m."""
import json,sys,os,unicodedata
import numpy as np
from shapely.geometry import shape,box
from shapely.ops import unary_union,transform
from cografya_veri import halkalar,ac,golge,KOK
PRO=dict(b0=97.0,e0=52.0,b1=172.0,e1=-13.0,kx=180.0,ky=222.6,u=2)
def sade(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and ord(c)<128)
MAN={'Heilongjiang':'MANC','Jilin':'MANC','Liaoning':'MANC','Guangdong':'CGUN','Guangxi':'CGUN','Fujian':'CGUN','Hainan':'CGUN','Hunan':'CORT','Jiangxi':'CORT','Hubei':'CORT','Anhui':'CORT','Jiangsu':'CORT','Shanghai':'CORT','Zhejiang':'CORT','Shandong':'CKUZ','Hebei':'CKUZ','Beijing':'CKUZ','Tianjin':'CKUZ','Shanxi':'CKUZ','Henan':'CKUZ'}
def uret(ham,ar):
  p=PRO;pr=lambda x,y,z=None:((np.asarray(x)-p['b0'])*p['kx'],(p['e0']-np.asarray(y))*p['ky']);cer=box(p['b0']-2,p['e1']-2,p['b1']+2,p['e0']+3)
  G={};AD={}
  for f in ac(ham,'ne_10m_admin_1_states_provinces'):
    q=f['properties'];a=q['adm0_a3'];n=q['name'] or ''
    if a=='JPN': k=sade(n)
    elif a=='CHN': k=MAN.get(n,'CHN')
    elif a=='RUS' and n=='Sakhalin': k='SAH'
    else: continue
    g=shape(f['geometry']).buffer(0)
    if k=='SAH': G['SAHG']=[g.intersection(box(140,44.5,145.2,50))];G['KURIL']=[g.intersection(box(145.2,43,158,51.5))];G['SAHK']=[g.intersection(box(140,50,145.5,56))];continue
    G.setdefault(k,[]).append(g);AD[k]=n if a=='JPN' else ''
  for f in ac(ham,'ne_10m_admin_0_countries'):
    a=f['properties']['ADM0_A3']
    if a in('JPN','CHN'): continue
    g=shape(f['geometry']).buffer(0).intersection(cer)
    if a=='RUS': g=g.difference(unary_union(G['SAHG']+G['KURIL']+G['SAHK']).buffer(.05))
    if not g.is_empty: G[a]=[g];AD[a]=f['properties']['NAME']
  il={};lab={};kucuk='GUM MHL FSM PLW MNP KIR NRU SLB HKG MAC SGP TWN Okinawa KURIL UMI'.split()
  for k,L in G.items():
    g=unary_union(L).intersection(cer);jp=k in AD and AD[k] and k[1:].islower() if len(k)>1 else False
    s=transform(pr,g).simplify(4 if jp or k in kucuk else 9).buffer(0);A=max((q.area for q in (s.geoms if hasattr(s,'geoms') else [s])),default=0)
    v=halkalar(s,40 if k in kucuk else min(260 if jp else 1500,A*.5))
    if v:
      il[k]=v;c=max((g.geoms if hasattr(g,'geoms') else [g]),key=lambda q:q.area).representative_point();lab[k]=[AD.get(k,''),round(c.x,1),round(c.y,1)]
  gol=[transform(pr,shape(f['geometry'])).simplify(6) for f in ac(ham,'ne_10m_lakes') if f['geometry'] and shape(f['geometry']).intersects(cer) and f['properties'].get('featurecla')!='Reservoir'];gol=[q for g in gol for q in halkalar(g.buffer(0),1500)]
  H=dict(pro='jap',siyasi=1,kure=1,tek='bölge',**{k:p[k] for k in('b0','e0','kx','ky','u')},w=round((p['b1']-p['b0'])*p['kx']),h=round((p['e0']-p['e1'])*p['ky']),zum=[120,7800],il=il,komsu={},gol=gol,irmak={},yol={},hat={},kabart='jap-kabartma',ilad=lab)
  H['kay']='Natural Earth · kabartma: Terrain Tiles';golge(ar,p,H['w'],H['h'],KOK+'/gorsel/jap-kabartma.jpg',2300,6)
  return H
if __name__=='__main__':
  H=uret(sys.argv[1],sys.argv[2]);f=f'{KOK}/uret/veri/jap-harita.json';json.dump(H,open(f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
  print(os.path.getsize(f)//1024,'KB',len(H['il']),H['w'],H['h']);print(' '.join(H['il']))
