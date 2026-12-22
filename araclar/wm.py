"""wm.py search "terms"  |  wm.py get "File:Name.jpg" out.jpg [width]   (Wikimedia Commons; prints licence and author)"""
import sys,json,subprocess,urllib.parse,re,io,time
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf8')
def fetch(u):
  # curl verifies certificates with the Windows store (Python's own list is out of date here)
  r=subprocess.run(['curl','-sSfL','--retry','1','--retry-max-time','20','-m','60','-A','edu-course-images/1.0 (generic client)',u],capture_output=True)
  if r.returncode: raise SystemExit(r.stderr.decode()[:200])
  return r.stdout
def api(**k):
  k.update(format='json');u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(k)
  for n in range(4):
    try:r=json.loads(fetch(u))
    except ValueError: time.sleep(20);continue
    if 'query' in r: return r
    if 'error' not in r: return {'query':{'pages':{},'search':[]}}
    print('bekle:',str(r)[:140]);time.sleep(4*(n+1))
  raise SystemExit('yanit yok')
strip=lambda h:re.sub(r'\s+',' ',re.sub('<[^>]+>','',h or '')).strip()[:110]
def info(titles,w=900):
  r=api(action='query',titles=titles,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=w)
  for p in r['query']['pages'].values():
    if 'imageinfo' not in p: print('YOK',p.get('title'));continue
    i=p['imageinfo'][0];m=i['extmetadata'];g=lambda k:strip(m.get(k,{}).get('value'))
    yield p['title'],i,g('LicenseShortName'),g('Artist'),g('DateTimeOriginal'),g('ImageDescription')
if sys.argv[1]=='search':
  r=api(action='query',list='search',srsearch=sys.argv[2]+' filetype:bitmap',srnamespace=6,srlimit=int(sys.argv[3]) if len(sys.argv)>3 else 10)
  t='|'.join(x['title'] for x in r['query']['search'])
  for a in (info(t) if t else []): print(a[0],'|',a[1]['width'],'x',a[1]['height'],'|',a[2],'|',a[3][:50],'|',a[4][:30],'|',a[5][:90])
else:
  for a in info(sys.argv[2],int(sys.argv[4]) if len(sys.argv)>4 else 900):
    u=a[1].get('thumburl') or a[1]['url'];d=fetch(u);open(sys.argv[3],'wb').write(d);print(a[0],a[2],a[3],a[4],len(d)//1024,'KB')
