"""Shared helpers for the course generators (courses/uret/<id>.py → courses/<id>.json).
A(heading, beat, …)  one guided page. A beat is
   T('sentence', id=dict(k='kisi',x=…,y=…), other=None, yeni=1)      actors (see src/mods/_sahne.js)
   G('sentence', 'picture', [x,y,zoom], ['x,y,label'], …)            a real picture from courses/gorsel"""
import json,os,re
KOK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def oku(id): return json.load(open(f'{KOK}/{id}.json',encoding='utf-8'))
def A(h,*b): return dict(t='anlat',h=h,beats=list(b))
def T(metin,/,yeni=0,sure=None,ses=None,**a):
  r=dict(b=metin)
  if ses:r['ses']=ses
  if a:
    # people are drawn a quarter larger than their plain size; speech bubbles move up with the heads
    for v in a.values():
      if v and v.get('k')=='kisi': v['s']=round(v.get('s',1)*1.25,2)
      if v and v.get('k')=='balon': v['y']=max(46,v['y']-26)
    r['a']=a
  if yeni:r['yeni']=1
  if sure:r['d']=sure
  return r
def G(b,g,z=None,*m):
  r=dict(b=b,g=g)
  if z:r['z']=z
  if m:r['m']=[list(q) for q in m]
  return r
def S(q,o,ex): return dict(t='mcq',q=q.replace('**',''),o=o,a=0,sh=1,ex=ex)          # first option is the right one
def D(id,title,mins,*steps,tag='Öğren'): return dict(id=id,title=title,tag=tag,mins=mins,steps=list(steps))
def karar(h,*d,ex='',k='Karar senin'):
  for q in d:
    for v in (q.get('a') or {}).values():
      if v and v.get('k')=='kisi': v['s']=round(v.get('s',1)*1.25,2)
  return dict(t='karar',h=h,k=k,d=list(d),ex=ex)
def kk(kim,h,*d,**k):   # a decision played as somebody: the name stays above every situation
  r=karar(h,*d,**k);r['kim']=kim;return r
def _boy(a):
  for v in (a or {}).values():
    if v and v.get('k')=='kisi': v['s']=round(v.get('s',1)*1.25,2)
  return a
def dokun(h,a,yer,*d,ex=''):
  for q in d: _boy(q.get('a'));_boy(q.get('son'))
  return dict(t='dokun',h=h,a=_boy(a),yer=yer,d=list(d),ex=ex)
def adimlar(c): return {l['id']:l['steps'] for u in c['units'] for l in u['lessons']}
# bicim.json: which pages of which course are told in another form (kartlar, zaman, oku); key 'lesson|heading'
def buyut(r):   # capital first letter, also inside **bold** or quotes
  k=next(i for i,h in enumerate(r) if h.isalnum());return r[:k]+{'i':'İ'}.get(r[k],r[k].upper())+r[k+1:]
def bicimle(c):
  B=json.load(open(f'{KOK}/uret/bicim.json',encoding='utf-8')).get(c['id'],{});kul=set()
  for u in c['units']:
    for l in u['lessons']:
      for s in l['steps']:
        q=B.get(l['id']+'|'+s.get('h',''))
        if not q or s['t']!='anlat' or l['id']+'|'+s['h'] in kul: continue
        kul.add(l['id']+'|'+s['h']);s['bicim']=q['bicim'];g=q.get('giris',0)
        if g: s['giris']=1
        for k in 'ti':
          for b,v in zip(s['beats'][g:],q.get(k,[])):
            if v: b[k]=v
        for b in s['beats'][g:]:
          # "**1. Tampon.** Öndeki…" under the title "Tampon" says the name twice
          # opened in any order: no "Ama…" from the page before, no second question under a question
          if b.get('t') and s['bicim'] in('soru','kartlar'):
            r=re.sub(r'^(?:Ama|Peki) ','',b['b'])
            if s['bicim']=='soru': r=re.sub(r'^[^.!?“*]{4,40}\? (?=\S)','',r)
            if r!=b['b']: b['b']=buyut(r)
          if b.get('t') and s['bicim']!='oku':
            m=re.match(r'\*\*(?:(?:\d+|Bir|İki|Üç)[.:] ?)?(.+?)[.:]?\*\*([.:]?) ?(?=\S)',b['b'])
            if m and m[1].casefold()==b['t'].casefold() and (m[2] or m[0].rstrip()[-3] in '.:?'):
              r=b['b'][m.end():].lstrip();b['b']=buyut(r)
            else:
              t=b['t'].rstrip('?');n=len(t)
              if b['b'][:n].casefold()==t.casefold() and b['b'][n:n+2] in ('. ',': ','? '):
                r=b['b'][n+2:];b['b']=buyut(r)
  for k in B:
    if k not in kul: print('bicim.json: sayfa bulunamadı:',c['id'],k)
  return c
def yaz(id,units,**ust):
  c=oku(id);c.update(ust);old=c['units'];out=[]
  for i,(t,desc,ls) in enumerate(units): out.append(dict(id=(old[i]['id'] if i<len(old) and 'id' in old[i] else f'u{i+1}'),title=t,desc=desc,lessons=ls))
  c['units']=out;bicimle(c);open(f'{KOK}/{id}.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=1))
  print(id,sum(len(u[2]) for u in units),'ders',sum(len(l['steps']) for u in units for l in u[2]),'adım')
# short actor makers
def kisi(x,y=235,/,**k): return dict(dict(k='kisi',x=x,y=y,s=1),**k)
def yazi(x,y,t,z=18,c='#1d1d22',**k): return dict(k='yazi',x=x,y=y,t=t,z1=z,c=c,**k)
def ok(x,y,x2,y2,t=None,**k):
  r=dict(k='ok',x=x,y=y,x2=x2,y2=y2,**k)
  if t:r['t']=t
  return r
def ob(k,x,y,/,**q): return dict(dict(k=k,x=x,y=y),**q)
ZEMIN=dict(k='zemin',x=240,y=236,z=-5)
