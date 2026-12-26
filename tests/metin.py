"""metin.py ids… : a course as plain text, everything a learner reads + what the picture is"""
import json,sys,os
SK={'k','id','t_','c','z','x','y','w','ho','f'}
def txt(v):
  return v if isinstance(v,str) else ''
def act(a):
  r=[]
  for n,v in (a or {}).items():
    if not isinstance(v,dict):continue
    s=v.get('k','')
    for q in('t','y1','ad','goster','sec','yaz','no','ne','l','m'):
      if v.get(q) not in(None,'',0) and isinstance(v[q],(str,int)):s+=f' {q}={v[q]}'
    if s:r.append(s)
  return ' ; '.join(r).replace('\n','/')
def dump(v,d=0):
  # generic: every string, keys kept short
  if isinstance(v,str):return v.replace('\n',' / ')
  if isinstance(v,(int,float)) or v is None:return ''
  if isinstance(v,list):
    r=[dump(q,d+1) for q in v];return ' | '.join(q for q in r if q)
  if isinstance(v,dict):
    r=[]
    for k,q in v.items():
      if k in('a',) and isinstance(q,dict):
        z=act(q)
        if z:r.append('{'+z+'}')
        continue
      if k in('r','p','rota','yol','ses','nota') and not isinstance(q,str):continue
      z=dump(q,d+1)
      if z:r.append((k+':' if k not in('b','h','t') else '')+z)
    return ' · '.join(r)
def ders(c):
  o=[f"##### {c['id']} — {c.get('title')}"]
  for u in c['units']:
    for l in u['lessons']:
      o.append(f"\n=== {l['id']}: {l['title']}")
      for j,s in enumerate(l['steps']):
        q={k:v for k,v in s.items() if k not in('t','h','beats','bicim','giris')};o.append(f"[{j}] {s['t']}{'/'+s['bicim'] if s.get('bicim') else ''} «{s.get('h','')}» "+(dump(q) if q else ''))
        for b in s.get('beats',[]):
          o.append('  - '+(f"<{b['t']}> " if b.get('t') else '')+b.get('b','')+(f" [foto {b['g']}]" if b.get('g') else '')+(' {'+act(b.get('a'))+'}' if act(b.get('a')) else ''))
  return '\n'.join(o)
if __name__=='__main__':
  IMG=json.load(open('courses/gorsel/kaynak.json',encoding='utf-8'))
  for i in sys.argv[1:]:
    print(ders(json.load(open(f'courses/{i}.json',encoding='utf-8'))))
