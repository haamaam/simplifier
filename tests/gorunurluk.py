"""gorunurluk.py dist out.json [ids|-] [light|dark] [width] : opens every step of every flagship course and reports what a learner
cannot see: drawn text that leaves the canvas, overlaps another text, is covered by a later shape, is too small or too pale;
page elements that are wider than the screen, cut off, or too pale; broken pictures; script errors."""
import sys, json, subprocess, time, re
from pathlib import Path
from playwright.sync_api import sync_playwright
root = Path(__file__).resolve().parent.parent
dist, out = sys.argv[1], sys.argv[2]
only = None if len(sys.argv) < 4 or sys.argv[3] == '-' else set(sys.argv[3].split(','))
mode = sys.argv[4] if len(sys.argv) > 4 else 'light'; W = int(sys.argv[5]) if len(sys.argv) > 5 else 360
port = 8790 + (1 if mode == 'dark' else 0) + (2 if W > 360 else 0) + (hash(out) % 40) * 4
HOOK = r"""
(()=>{const P=CanvasRenderingContext2D.prototype,F=P.fillText;window.__T=[];
const parse=c=>{const e=document.createElement('canvas');e.width=e.height=1;const x=e.getContext('2d');x.fillStyle=c;x.fillRect(0,0,1,1);return [...x.getImageData(0,0,1,1).data];};
const lum=c=>{const f=v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2]);};
window.__cr=(a,b)=>{const p=lum(a),q=lum(b);return (Math.max(p,q)+.05)/(Math.min(p,q)+.05);};window.__parse=parse;
const say=(x,b,c)=>{const w=Math.max(1,b[2]-b[0]),h=Math.max(1,b[3]-b[1]);let d;try{d=x.getImageData(b[0],b[1],w,h).data;}catch(e){return -1;}let n=0;for(let i=0;i<d.length;i+=4)if(Math.abs(d[i]-c[0])+Math.abs(d[i+1]-c[1])+Math.abs(d[i+2]-c[2])<70)n++;return n;};window.__say=say;
P.fillText=function(s,X,Y,...r){const x=this;s=String(s);if(!s.trim()||x.globalAlpha<0.05||!x.canvas.isConnected)return F.call(x,s,X,Y,...r);
 const m=x.measureText(s),t=x.getTransform(),pt=[[X-m.actualBoundingBoxLeft,Y-m.actualBoundingBoxAscent],[X+m.actualBoundingBoxRight,Y+m.actualBoundingBoxDescent],[X-m.actualBoundingBoxLeft,Y+m.actualBoundingBoxDescent],[X+m.actualBoundingBoxRight,Y-m.actualBoundingBoxAscent]].map(([a,b])=>[t.a*a+t.c*b+t.e,t.b*a+t.d*b+t.f]);
 const b=[Math.min(...pt.map(p=>p[0])),Math.min(...pt.map(p=>p[1])),Math.max(...pt.map(p=>p[0])),Math.max(...pt.map(p=>p[1]))].map(Math.round);
 const cv=x.canvas,css=cv.getBoundingClientRect().width/cv.width,px=parseFloat(/([\d.]+)px/.exec(x.font)?.[1]||16)*Math.hypot(t.a,t.b)*css;
 let bg=null;try{const d=x.getImageData(b[0],b[1],Math.max(1,b[2]-b[0]),Math.max(1,b[3]-b[1])).data;const k={};for(let i=0;i<d.length;i+=4*7){if(d[i+3]<10)continue;const q=[d[i]>>4,d[i+1]>>4,d[i+2]>>4].join();(k[q]=k[q]||[0,d[i],d[i+1],d[i+2]])[0]++;}const e=Object.values(k).sort((p,q)=>q[0]-p[0])[0];if(e)bg=e.slice(1);}catch(e){}
 const col=typeof x.fillStyle==='string'?parse(x.fillStyle):[0,0,0,255];F.call(x,s,X,Y,...r);
 window.__T.push({s,b,px,cr:bg?+window.__cr(col,bg).toFixed(2):null,col,n:say(x,b,col),cv});if(window.__T.length>400)window.__T.splice(0,200);};
window.__rapor=()=>{const o=[],T=window.__T.filter(t=>t.cv.isConnected),L=new Map();T.forEach(t=>L.set(t.s+t.b.join(),t));const A=[...L.values()];
 for(const t of A){const {width:w,height:h}=t.cv,x=t.cv.getContext('2d');if(t.b[0]<-3||t.b[1]<-3||t.b[2]>w+3||t.b[3]>h+3)o.push(['tasma',t.s]);if(t.px<8.4)o.push(['minik',t.s,+t.px.toFixed(1)]);if(t.cr!==null&&t.cr<2.2)o.push(['soluk',t.s,t.cr]);const s=say(x,t.b,t.col);if(t.n>20&&s<t.n*0.62)o.push(['ortulu',t.s,+(s/t.n).toFixed(2)]);}
 for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){const a=A[i],b=A[j];if(a.cv!==b.cv)continue;const X=Math.min(a.b[2],b.b[2])-Math.max(a.b[0],b.b[0]),Y=Math.min(a.b[3],b.b[3])-Math.max(a.b[1],b.b[1]);if(X>3&&Y>3)o.push(['ustuste',a.s+' × '+b.s]);}
 const st=document.getElementById('stage'),VW=innerWidth;const bgOf=e=>{for(let q=e;q;q=q.parentElement){const s=getComputedStyle(q);if(s.backgroundImage!=='none')return null;const c=parse(s.backgroundColor);if(c[3]>200)return c;if(c[3]>10)return null;}return parse(getComputedStyle(document.body).backgroundColor);};
 for(const e of document.querySelectorAll('#stage *, #bar *')){const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(!r.width||s.visibility==='hidden'||s.display==='none')continue;
  if(e.tagName==='IMG'&&e.complete&&!e.naturalWidth)o.push(['kirikresim',e.alt||e.src.slice(0,60)]);
  const own=[...e.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).map(n=>n.textContent.trim()).join(' ');if(!own||e.closest('svg'))continue;let kay=false;for(let q=e;q&&q!==document.body;q=q.parentElement)if(/auto|scroll/.test(getComputedStyle(q).overflowX))kay=true;
  if(!kay&&(r.right>VW+2||r.left<-2))o.push(['ekrandisi',own.slice(0,50)]);if(e.scrollWidth>e.clientWidth+3&&e.clientWidth>0&&s.display!=='inline')o.push(['kutudantasan',own.slice(0,50)]);
  let op=1;for(let q=e;q;q=q.parentElement)op*=+getComputedStyle(q).opacity;const g=bgOf(e);if(g&&op>0.6&&!e.closest(':disabled')){const c=parse(s.color),k=window.__cr(c,g);if(k<2.6)o.push(['soluk',own.slice(0,50),+k.toFixed(2)]);}if(parseFloat(s.fontSize)<9)o.push(['minik',own.slice(0,50),parseFloat(s.fontSize)]);}
 if(document.documentElement.scrollWidth>VW+2)o.push(['sayfagenis',document.documentElement.scrollWidth]);return o;};
})();"""
KEY = "()=>{const c=window.__simp.cur;return c.L.steps[c.q[c.pos]]}"
courses = []
for f in sorted((root / 'courses').glob('*.json')):
    c = json.loads(f.read_text(encoding='utf-8'))
    if c.get('flag') and (not only or c['id'] in only): courses.append(c)
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '-d', dist], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1.2)
R = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge', args=['--mute-audio'])
        cx = b.new_context(viewport={'width': W, 'height': 740}, reduced_motion='reduce', color_scheme=mode); cx.add_init_script(HOOK); pg = cx.new_page()
        E = []; pg.on('pageerror', lambda e: E.append(str(e)[:200]))
        for c in courses:
            pg.goto('about:blank'); pg.goto(f'http://localhost:{port}/#{c["id"]}'); pg.wait_for_selector('.node'); pg.wait_for_timeout(400); li = -1
            for u in c['units']:
                for l in u['lessons']:
                    li += 1
                    for si, s in enumerate(l['steps']):
                        def al(yer):
                            for q in pg.evaluate('()=>window.__rapor()'): R.append([c['id'], f'{li}:{si}{yer}', s['t'], *q])
                            while E: R.append([c['id'], f'{li}:{si}{yer}', s['t'], 'HATA', E.pop()])
                        try:
                            pg.evaluate(f'()=>{{window.__T=[];window.__simp.open({li},{si})}}'); pg.wait_for_timeout(230); al('')
                            if s['t'] == 'anlat':
                                for k in range(1, len(s['beats'])): pg.evaluate("()=>{window.__T=[];document.getElementById('main').click()}"); pg.wait_for_timeout(130); al(f'.{k}')
                            elif s['t'] in ('karar', 'dokun') and s.get('d'):
                                if s['t'] == 'karar':
                                    for k in range(len(s['d']) + 2):
                                        q = pg.query_selector('#stage .opt:not([disabled])')
                                        if not q: break
                                        q.click(); pg.wait_for_timeout(60); al(f'.{k}s'); m = pg.query_selector('#main:not([disabled])')
                                        if not m or m.inner_text().strip() == 'Devam': break
                                        pg.evaluate("()=>{window.__T=[];document.getElementById('main').click()}"); pg.wait_for_timeout(230); al(f'.{k + 1}')
                            elif pg.evaluate(f'()=>!!({KEY})()._auto'): pg.evaluate(f'()=>({KEY})()._auto()'); pg.wait_for_timeout(260); al('+')
                        except Exception as e: R.append([c['id'], f'{li}:{si}', s['t'], 'HATA', str(e)[:160]])
            print(c['id'], sum(1 for r in R if r[0] == c['id']), flush=True)
        b.close()
finally: srv.terminate()
json.dump(R, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
