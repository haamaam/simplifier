"""ozet.py course : the course as short text, one line per step"""
import json,sys
sys.stdout.reconfigure(encoding='utf-8')
c=json.load(open(f'courses/{sys.argv[1]}.json',encoding='utf-8'));n=int(sys.argv[2]) if len(sys.argv)>2 else 520
for u in c['units']:
  print('##',u['title'])
  for l in u['lessons']:
    print('=',l['id'],'|',l['title'])
    for i,s in enumerate(l['steps']):
      d={k:v for k,v in s.items() if k!='t'};print(i,s['t'],json.dumps(d,ensure_ascii=False)[:(170 if s['t']=='info' else n)])
