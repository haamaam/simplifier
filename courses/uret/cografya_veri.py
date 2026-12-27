"""Harita verisi: Natural Earth (kamu malı) + OpenStreetMap otoyolları (ODbL) + Terrain Tiles kabartması → courses/uret/veri/<ad>-harita.json
Kullanım: python -X utf8 cografya_veri.py <ham veri klasörü> turkiye
Ham klasör: ne/*.geojson, osm/otoyol.json, ter/<x>_<y>.png (zoom 7). Bir kez çalışır; çıktı depoda durur.
Birim: 100 metre (u=10 birim/km). x = (boylam-b0)*kx, y = (e0-enlem)*ky."""
import json,sys,math,os
import numpy as np,shapely
from shapely.geometry import shape,box,LineString,MultiLineString
from shapely.ops import linemerge,unary_union,transform
from PIL import Image
KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
PRO=dict(turkiye=dict(b0=25.0,e0=42.7,b1=45.4,e1=35.3,kx=865.4,ky=1110.0,u=10),     # kx = 1113.2*cos(39°)
 dunya=dict(b0=-180.0,e0=82.0,b1=180.0,e1=-57.0,kx=85.3,ky=111.2,u=1))   # 1 unit = 1 km, true at 40°
def kodla(P):   # delta coded "x,y dx,dy …"
  o=[];X=Y=0
  for a,b in P:
    a,b=round(a),round(b)
    if o and a==X and b==Y: continue
    o.append(f'{a-X},{b-Y}');X,Y=a,b
  return ' '.join(o)
def halkalar(g,enaz):
  if g.is_empty: return []
  G=g.geoms if hasattr(g,'geoms') else [g]
  return [kodla(p.exterior.coords) for p in sorted((p for p in G if p.geom_type=='Polygon' and p.area>enaz),key=lambda p:-p.area)]
def cizgi(g,enaz=0):
  if g.is_empty: return []
  G=g.geoms if hasattr(g,'geoms') else [g]
  return [kodla(p.coords) for p in G if p.geom_type=='LineString' and p.length>enaz]
def ac(ham,f): return json.load(open(f'{ham}/ne/{f}.geojson',encoding='utf-8'))['features']
def turkiye(ham):
  p=PRO['turkiye'];pr=lambda x,y,z=None:((np.asarray(x)-p['b0'])*p['kx'],(p['e0']-np.asarray(y))*p['ky'])
  cer=box(p['b0']-.6,p['e1']-.6,p['b1']+.6,p['e0']+.6)
  I=[f for f in ac(ham,'ne_10m_admin_1_states_provinces') if f['properties']['adm0_a3']=='TUR']
  G=[transform(pr,shape(f['geometry'])) for f in I];K=[f['properties']['iso_3166_2'][3:] for f in I]
  S=shapely.coverage_simplify(np.array(G,dtype=object),9)
  tr=unary_union(list(S)).buffer(0)
  il={k:halkalar(s.buffer(0),60) for k,s in sorted(zip(K,S))}
  gen=box(20.5,29.5,50,47.5)   # the neighbours reach past the edge of every view
  U=[(f['properties']['ADM0_A3'],shape(f['geometry']).intersection(gen)) for f in ac(ham,'ne_10m_admin_0_countries')]
  U=[(k,transform(pr,g)) for k,g in U if not g.is_empty and k!='TUR'];SU=shapely.coverage_simplify(np.array([g for _,g in U],dtype=object),25)
  komsu={k:halkalar(g.buffer(0).difference(tr),900) for (k,_),g in zip(U,SU)};komsu={k:v for k,v in komsu.items() if v}
  gol=[transform(pr,shape(f['geometry'])).simplify(6) for f in ac(ham,'ne_10m_lakes') if f['geometry'] and f['geometry']['coordinates'] and shape(f['geometry']).intersects(cer)]
  gol=[q for g in gol for q in halkalar(g.buffer(0),350)]
  irm={}
  AD={'Kiz?lirmak':'kizilirmak','Sakarya':'sakarya','Dicle':'dicle','Tigris':'dicle','Firat':'firat','Al Furat':'firat','Murat':'murat','Aras':'aras','Ceyhan':'ceyhan','Byk Menderes':'menderes','Evros':'meric','Kelkit':'yesilirmak'}
  for f in ac(ham,'ne_10m_rivers_lake_centerlines'):
    n=f['properties'].get('name') or '';n=n if n in AD else ('Kiz?lirmak' if n.startswith('K') and n.endswith('lirmak') else n)
    if n in AD and f['geometry']:
      g=shape(f['geometry']).intersection(cer)
      if not g.is_empty: irm.setdefault(AD[n],[]).append(transform(pr,g).simplify(8))
  # the upper Sakarya is missing in Natural Earth
  E=json.load(open(ham+'/osm/sakarya.json',encoding='utf-8'))['elements'];q=linemerge(unary_union([LineString([(n['lon'],n['lat']) for n in w['geometry']]) for w in E if w['type']=='way' and len(w['geometry'])>1]));irm['sakarya']=[transform(pr,q).simplify(8)]
  irm={k:cizgi(unary_union(v),30) for k,v in irm.items()}
  yol={}
  for w in json.load(open(ham+'/osm/otoyol.json',encoding='utf-8'))['elements']:
    for r in w['tags']['ref'].split(';'):
      r=r.strip().replace('-','').lower()
      if r in('o1','o2','o3','o4','o5','o6','o7','o21','o30','o31','o32','o33','o51','o52','o53','o54'): yol.setdefault(r,[]).append(transform(pr,LineString([(q['lon'],q['lat']) for q in w['geometry']])))
  for r,L in yol.items():   # two carriageways → one line on a 1 km grid
    e=set()
    for l in L:
      n=max(1,int(l.length//4));P=[l.interpolate(i/n,True) for i in range(n+1)];P=[(round(q.x/10)*10,round(q.y/10)*10) for q in P]
      for a,b in zip(P,P[1:]):
        if a!=b: e.add((min(a,b),max(a,b)))
    m=unary_union([LineString(q) for q in e]).buffer(14).simplify(4);yol[r]=(m,e)
  out={}
  for r,(m,e) in yol.items():
    g=linemerge(unary_union([LineString(q) for q in e]));out[r]=cizgi(g.simplify(10),60)
  H=dict(pro='turkiye',**{k:p[k] for k in('b0','e0','kx','ky','u')},w=round((p['b1']-p['b0'])*p['kx']),h=round((p['e0']-p['e1'])*p['ky']),zum=[60,2000],tr=halkalar(tr,60),il=il,komsu=komsu,gol=gol,irmak=irm,yol=out,hat={},kabart='tr-kabartma')
  kabartma(ham,p,H['w'],H['h'],KOK+'/gorsel/tr-kabartma.jpg',1500)
  return H
# West and East Germany, North and South Vietnam: only for the cold war map
DDR={'Sachsen','Sachsen-Anhalt','Thüringen','Brandenburg','Mecklenburg-Vorpommern','Berlin'}
def dunya(ham,bol=0):
  p=PRO['dunya'];pr=lambda x,y,z=None:((np.asarray(x)-p['b0'])*p['kx'],(p['e0']-np.asarray(y))*p['ky']);cer=box(-180,p['e1'],180,p['e0'])
  U={};AD={};G0={}
  for f in ac(ham,'ne_10m_admin_0_countries'):
    q=f['properties'];k=q['ADM0_A3'];g=shape(f['geometry']).intersection(cer)
    if k=='ATA' or g.is_empty: continue
    G0[k]=g;AD[k]=[q['NAME_TR'],round(q['LABEL_X'],2),round(q['LABEL_Y'],2)]
  if bol:
    d=unary_union([shape(f['geometry']) for f in ac(ham,'ne_10m_admin_1_states_provinces') if f['properties']['adm0_a3']=='DEU' and f['properties']['name'] in DDR]).buffer(.004)
    g=G0.pop('DEU');G0['DEE']=g.intersection(d);G0['DEW']=g.difference(d);AD['DEE']=['Doğu Almanya',12.6,52.2];AD['DEW']=['Batı Almanya',9,51];AD.pop('DEU')
    g=G0.pop('VNM');n=box(100,17,112,26);G0['VNN']=g.intersection(n);G0['VNS']=g.difference(n);AD['VNN']=['Kuzey Vietnam',105,21];AD['VNS']=['Güney Vietnam',108,14];AD.pop('VNM')
  K=list(G0);G=[transform(pr,G0[k]) for k in K];S=shapely.coverage_simplify(np.array(G,dtype=object),13)
  il={}
  for k,s,g in zip(K,S,G):
    A=max((q.area for q in (g.geoms if hasattr(g,'geoms') else [g])),default=0);v=halkalar(s.buffer(0),min(1500,A*.5)) or halkalar(g.simplify(1).buffer(0),A*.5)
    if v: il[k]=v
    else: print('küçük',k,AD[k][0]);AD.pop(k)
  gol=[transform(pr,shape(f['geometry'])).simplify(8) for f in ac(ham,'ne_50m_lakes') if f['geometry'] and f['geometry']['coordinates']]
  gol=[q for g in gol for q in halkalar(g.buffer(0),3000)]
  H=dict(pro='dunya',siyasi=1,kure=1,tek='ülke',**{k:p[k] for k in('b0','e0','kx','ky','u')},w=round(360*p['kx']),h=round((p['e0']-p['e1'])*p['ky']),zum=[250,32000],il=il,komsu={},gol=gol,irmak={},yol={},hat={},kabart='dunya-kabartma',ilad=AD)
  H['alan']={k:round(shapely.area(transform(pr,G0[k]))/1000) for k in il}
  return H
def dunya2(ham): return dunya(ham,1)
def golge(ham,p,w,h,yol,W,zz):
  """grey hill shading to multiply over flat colours (terrarium tiles <ham>/ter<zz>)"""
  T=256;n=2**zz;d=f'{ham}/ter{zz}';xs=sorted({int(f.split('_')[0]) for f in os.listdir(d)});ys=sorted({int(f.split('_')[1][:-4]) for f in os.listdir(d)});A=np.zeros((len(ys)*T,len(xs)*T),np.float32)
  for i,x in enumerate(xs):
    for j,y in enumerate(ys):
      q=np.asarray(Image.open(f'{d}/{x}_{y}.png').convert('RGB')).astype(np.float32);A[j*T:j*T+T,i*T:i*T+T]=q[:,:,0]*256+q[:,:,1]+q[:,:,2]/256-32768
  Hh=round(W*h/w);lon=p['b0']+(np.arange(W)+.5)/W*(w/p['kx']);lat=p['e0']-(np.arange(Hh)+.5)/Hh*(h/p['ky'])
  X=np.clip(((lon+180)/360*n-xs[0])*T-.5,0,A.shape[1]-2);Y=np.clip(((1-np.log(np.tan(np.radians(lat))+1/np.cos(np.radians(lat)))/math.pi)/2*n-ys[0])*T-.5,0,A.shape[0]-2)
  x0=X.astype(int);y0=Y.astype(int);fx=(X-x0)[None,:];fy=(Y-y0)[:,None]
  E=np.maximum(0,(A[np.ix_(y0,x0)]*(1-fx)+A[np.ix_(y0,x0+1)]*fx)*(1-fy)+(A[np.ix_(y0+1,x0)]*(1-fx)+A[np.ix_(y0+1,x0+1)]*fx)*fy)
  adim=w/W*1000/p['u'];gy,gx=np.gradient(E,adim);k=12.0*(adim/20000)**.35;nz=1/np.sqrt(1+(k*gx)**2+(k*gy)**2);I=(gx*k*.5+gy*k*.5+.707)*nz
  C=np.clip(238+(I-.707)*190-np.clip(E/6000,0,1)*46,70,255);Image.fromarray(C.astype(np.uint8)).save(yol,quality=72,optimize=True,progressive=True);print(yol,os.path.getsize(yol)//1024,'KB')
def kabartma(ham,p,w,h,yol,W):
  """hypsometric tint + hill shading, equirectangular like the vector map"""
  T=256;z=7;n=2**z;xs=sorted({int(f.split('_')[0]) for f in os.listdir(ham+'/ter')});ys=sorted({int(f.split('_')[1][:-4]) for f in os.listdir(ham+'/ter')})
  A=np.zeros((len(ys)*T,len(xs)*T),np.float32)
  for i,x in enumerate(xs):
    for j,y in enumerate(ys):
      q=np.asarray(Image.open(f'{ham}/ter/{x}_{y}.png').convert('RGB')).astype(np.float32);A[j*T:j*T+T,i*T:i*T+T]=q[:,:,0]*256+q[:,:,1]+q[:,:,2]/256-32768
  Hh=round(W*h/w);lon=p['b0']+(np.arange(W)+.5)/W*(w/p['kx']);lat=p['e0']-(np.arange(Hh)+.5)/Hh*(h/p['ky'])
  X=((lon+180)/360*n-xs[0])*T-.5;Y=((1-np.log(np.tan(np.radians(lat))+1/np.cos(np.radians(lat)))/math.pi)/2*n-ys[0])*T-.5
  x0=np.clip(np.floor(X).astype(int),0,A.shape[1]-2);y0=np.clip(np.floor(Y).astype(int),0,A.shape[0]-2);fx=(X-x0)[None,:];fy=(Y-y0)[:,None]
  E=(A[np.ix_(y0,x0)]*(1-fx)+A[np.ix_(y0,x0+1)]*fx)*(1-fy)+(A[np.ix_(y0+1,x0)]*(1-fx)+A[np.ix_(y0+1,x0+1)]*fx)*fy
  adim=w/W*100;gy,gx=np.gradient(E,adim);k=5.0;nz=1/np.sqrt(1+(k*gx)**2+(k*gy)**2);isik=(gx*k*.5+gy*k*.5+.707)*nz   # light from the north west
  R=np.array([[0,214,226,190],[200,226,232,200],[600,240,236,206],[1000,238,224,184],[1500,226,202,156],[2100,204,172,128],[2800,184,150,116],[3600,232,226,220],[5200,255,255,255]],np.float32)
  C=np.stack([np.interp(E,R[:,0],R[:,i]) for i in(1,2,3)],-1);C=C*np.clip(.55+.63*isik,.45,1.16)[...,None]
  Image.fromarray(np.clip(C,0,255).astype(np.uint8)).save(yol,quality=80,optimize=True,progressive=True)
if __name__=='__main__':
  ad=sys.argv[2];H=globals()[ad](sys.argv[1]);f=f'{KOK}/uret/veri/{ad}-harita.json';json.dump(H,open(f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
  print(ad,os.path.getsize(f),{k:len(json.dumps(v)) for k,v in H.items() if isinstance(v,(dict,list))})
