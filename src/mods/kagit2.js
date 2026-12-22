/* ── İskambil masası (KT): real games against three (or one) opponents ───────
     Seats: 0 you (bottom), then anticlockwise as in Turkey: 1 right, 2 opposite, 3 left.
     kgel     a whole hand of a trick game. s.tur 'batak' (s.koz, s.ihale:1 = auction first, or s.bid) or a king
              penalty 'rifki'|'kiz'|'erkek'|'kupa'|'elalmaz'|'son2', or 'maca' (hearts: each heart 1, queen of spades 13). s.seed deal, s.el own hand ("SA SK …", optional),
              s.hedef target (batak: tricks; king: at most this penalty). s.koc:0 switches the coach off.
     kgpisti  a whole game of pişti against one player; s.acik:1 the played cards can be looked up.
     kgakis   cards run past and vanish, then: which card is safest on an empty table? s.tur=[{n,seed}]
     kgihale  how many tricks is this hand worth? s.el=["…"], answered by dealing the other cards 200 times
     kgceza   which king penalty suits this hand? s.el, same method
     kgbj     21 against the house with the exact value of every choice; s.n right choices needed
     kgkasa   1000 hands of 21 by three kinds of player
     kgsay    keep the Hi-Lo count while cards run past; s.tur=[{n,ms,seed}]
     kgkaris  riffle against overhand: how many shuffles until old neighbours are gone?
     The coach deals the unseen cards at random many times (respecting colours a player has shown to be out of),
     plays every choice to the end and compares. It never looks at the real hidden cards.                       */
/*KG2CORE*/
const KTAD=['Sen','Rıza','Nur','Cem'];
const KTT={rifki:'Rıfkı',kiz:'Kız almaz',erkek:'Erkek almaz',kupa:'Kupa almaz',elalmaz:'El almaz',son2:'Son iki'};
const KTC={rifki:c=>c==='HK'?320:0,kiz:c=>c[1]==='Q'?100:0,erkek:c=>c[1]==='K'||c[1]==='J'?60:0,kupa:c=>c[0]==='H'?30:0,elalmaz:()=>0,son2:()=>0,batak:()=>0,maca:c=>c==='SQ'?13:c[0]==='H'?1:0};
const ktCeza=(tur,cs,no)=>cs.reduce((a,c)=>a+KTC[tur](c),0)+(tur==='elalmaz'?50:tur==='son2'&&no>=11?180:0);
function ktKar(d,R){for(let i=d.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[d[i],d[j]]=[d[j],d[i]];}return d;}
const ktSirala=h=>h.slice().sort((a,b)=>'SHCD'.indexOf(a[0])-'SHCD'.indexOf(b[0])||kgVal(b)-kgVal(a));
function ktDagitim(seed,el){const R=rng(seed*7919+13);for(let i=0;i<5;i++)R();const mine=el?(Array.isArray(el)?el.slice():el.split(' ')):null,d=ktKar(kgDeck().filter(c=>!mine||!mine.includes(c)),R);const H=[mine||d.splice(0,13)];while(H.length<4)H.push(d.splice(0,13));return H.map(ktSirala);}
const ktKur=(o,H)=>Object.assign({tur:'batak',koz:null,sira:0,ihaleci:-1,bid:0},o,{el:H.map(h=>h.slice()),yer:[],kim:[],kir:false,al:[0,0,0,0],cz:[0,0,0,0],no:0,gone:new Set(),bos:[{},{},{},{}]});
const ktKop=G=>Object.assign({},G,{el:G.el.map(h=>h.slice()),yer:G.yer.slice(),kim:G.kim.slice(),al:G.al.slice(),cz:G.cz.slice(),gone:new Set(G.gone),bos:G.bos.map(b=>Object.assign({},b))});
const ktAlir=(G,c)=>kgWin([...G.yer,c],G.koz)===G.yer.length;
function ktYasal(G,p){const h=G.el[p];
  if(!G.yer.length){const k=G.tur==='batak'?G.koz:G.tur==='rifki'||G.tur==='kupa'||G.tur==='maca'?'H':null;if(k&&!G.kir){const n=h.filter(c=>c[0]!==k);if(n.length)return n;}return h;}
  const f=h.filter(c=>c[0]===G.yer[0][0]);
  if(G.tur==='batak'){if(f.length){const w=f.filter(c=>ktAlir(G,c));return w.length?w:f;}
    const t=h.filter(c=>c[0]===G.koz);if(t.length){const w=t.filter(c=>ktAlir(G,c));return w.length?w:t;}return h;}
  if(f.length)return f;
  if(G.tur==='rifki'&&h.includes('HK'))return ['HK'];
  if(G.tur==='rifki'||G.tur==='kupa'){const t=h.filter(c=>c[0]==='H');return t.length?t:h;}
  if(G.tur==='kiz'||G.tur==='erkek'){const t=h.filter(c=>KTC[G.tur](c));return t.length?t:h;}
  return h;}
function ktAt(G,c){const p=G.sira,h=G.el[p];h.splice(h.indexOf(c),1);if(G.yer.length&&c[0]!==G.yer[0][0])G.bos[p][G.yer[0][0]]=1;if(c[0]===(G.tur==='batak'?G.koz:'H'))G.kir=true;
  G.yer.push(c);G.kim.push(p);G.gone.add(c);if(G.yer.length<4){G.sira=(p+1)%4;return null;}
  const w=G.kim[kgWin(G.yer,G.koz)],r={w,yer:G.yer,kim:G.kim,cz:ktCeza(G.tur,G.yer,G.no)};G.al[w]++;G.cz[w]+=r.cz;G.no++;G.yer=[];G.kim=[];G.sira=w;return r;}
/* the highest card of its colour that is still out, as far as player p can know */
function ktBas(G,p,c){for(let v=kgVal(c)+1;v<=14;v++){const q=c[0]+(v===14?'A':KGR[v-1]);if(!G.gone.has(q)&&!G.el[p].includes(q))return false;}return true;}
const ktMin=(a,f=kgVal)=>a.reduce((m,c)=>f(c)<f(m)?c:m),ktMax=(a,f=kgVal)=>a.reduce((m,c)=>f(c)>f(m)?c:m);
function ktSec(G,p){const L=ktYasal(G,p);if(L.length===1)return L[0];const son=G.yer.length===3,h=G.el[p];
  if(G.tur==='batak'){const K=G.koz,ucuz=c=>kgVal(c)+(c[0]===K?20:0);
    if(!G.yer.length){const b=L.filter(c=>c[0]!==K&&ktBas(G,p,c));const t=L.filter(c=>c[0]===K);
      if(G.ihaleci===p&&t.length>=3){let d=0;for(const r of KGR)if(!G.gone.has(K+r)&&!h.includes(K+r))d++;if(d){const m=ktMax(t);return ktBas(G,p,m)?m:t.length>=5?ktMin(t):m;}}
      if(b.length)return ktMin(b,c=>h.filter(q=>q[0]===c[0]).length);
      const n=L.filter(c=>c[0]!==K);if(n.length)return ktMin(n,c=>kgVal(c)+(kgVal(c)>=11&&!ktBas(G,p,c)?6:0)+h.filter(q=>q[0]===c[0]).length*0.7);return ktMax(t);}
    const w=L.filter(c=>ktAlir(G,c));if(!w.length)return ktMin(L,ucuz);if(son)return ktMin(w,ucuz);const m=ktMax(w);return m[0]===G.yer[0][0]&&ktBas(G,p,m)?m:ktMin(w,ucuz);}
  const cz=KTC[G.tur];
  if(!G.yer.length){if(G.tur==='son2'&&G.no<9)return ktMax(L);return ktMin(L,c=>kgVal(c)+(cz(c)?8:0)+(G.tur==='rifki'&&c[0]!=='H'?-3:0));}
  if(L[0][0]!==G.yer[0][0])return ktMax(L,c=>cz(c)*10+kgVal(c)+(h.filter(q=>q[0]===c[0]).length<3?2:0));
  const l=L.filter(c=>!ktAlir(G,c));if(l.length)return ktMax(l,c=>cz(c)*10+kgVal(c));
  if(son||(G.tur==='son2'&&G.no<9))return ktMax(L,c=>kgVal(c)-(cz(c)?30:0));return ktMin(L,c=>kgVal(c)+(cz(c)?30:0));}
/* one random way the unseen cards can lie */
function ktHayal(G,p,R){const see=new Set([...G.gone,...G.el[p]]),un=kgDeck().filter(c=>!see.has(c)),Q=[0,1,2,3].filter(q=>q!==p);
  for(let t=0;t<40;t++){const H=[[],[],[],[]];H[p]=G.el[p].slice();const cap=G.el.map(h=>h.length);ktKar(un,R);const bosN=t<39?c=>Q.filter(q=>!G.bos[q][c[0]]):()=>Q;let ok=true;
    for(const c of un.slice().sort((a,b)=>bosN(a).length-bosN(b).length)){const e=bosN(c).filter(q=>H[q].length<cap[q]);if(!e.length){ok=false;break;}let tot=0;for(const q of e)tot+=cap[q]-H[q].length;let r=R()*tot,g=e[0];for(const q of e){r-=cap[q]-H[q].length;if(r<=0){g=q;break;}}H[g].push(c);}
    if(ok)return H;}}
const ktFayda=(G,p)=>G.tur!=='batak'?-G.cz[p]:p===G.ihaleci?G.al[p]*0.5+(G.al[p]>=G.bid?4:0)+Math.min(G.al[p],G.bid)*0.5:G.al[p]+(G.al[p]?0:-4)+(G.ihaleci>=0&&G.al[G.ihaleci]<G.bid?2:0);
function ktSona(G){while(G.no<13)ktAt(G,ktSec(G,G.sira));return G;}
/* mean result of each candidate card over n imagined deals; pass T to add to an earlier tally */
function ktTart(G,p,cs,n,R,T){T=T||{n:0,v:{}};for(let i=0;i<n;i++){const H=ktHayal(G,p,R);for(const c of cs){const g=ktKop(G);g.el=H.map(h=>h.slice());ktAt(g,c);ktSona(g);T.v[c]=(T.v[c]||0)+ktFayda(g,p);}T.n++;}return T;}
/* tricks taken as declarer over n deals */
function ktEllerim(h,koz,n,R){const out=[];for(let i=0;i<n;i++){const d=ktKar(kgDeck().filter(c=>!h.includes(c)),R);out.push(ktSona(ktKur({koz,ihaleci:0,bid:5,sira:0},[h,d.slice(0,13),d.slice(13,26),d.slice(26)])).al[0]);}return out;}
function ktIhale(h,n=120){const R=rng(77);let best=null;for(const k of KGS){if(h.filter(c=>c[0]===k).length<3)continue;const a=ktEllerim(h,k,n,R),pr=[];for(let b=0;b<=13;b++)pr[b]=a.filter(x=>x>=b).length/n;let m=0;for(let b=1;b<=13;b++)if(pr[b]>=0.5)m=b;const ort=a.reduce((x,y)=>x+y,0)/n;const q={koz:k,a,pr,m,ort};if(!best||ort>best.ort)best=q;(q.all=0);if(!ktIhale.t)ktIhale.t={};ktIhale.t[k]=q;}return best;}
/* mean penalty of a hand in each of the six king contracts */
function ktCezalar(h,n){const o={};for(const t in KTT){const R=rng(991);let s=0;for(let i=0;i<n;i++){const d=ktKar(kgDeck().filter(c=>!h.includes(c)),R);s+=ktSona(ktKur({tur:t,sira:i%4},[h,d.slice(0,13),d.slice(13,26),d.slice(26)])).cz[0];}o[t]=s/n;}return o;}
/* pişti: two players */
const piP=c=>c==='D10'?3:c==='C2'?2:c[1]==='A'||c[1]==='J'?1:0;
function piKur(seed){const R=rng(seed*7919+5);for(let i=0;i<5;i++)R();const d=ktKar(kgDeck(),R);let i=0;while(d[3][1]==='J'){d.push(d.splice(3,1)[0]);if(++i>9)break;}const P={yer:d.splice(0,4),kap:3,deste:d,el:[[],[]],al:[0,0],pn:[0,0],ps:[0,0],son:-1,sira:0,gor:[[],[]],tur:0,ver:0};P.gor=[[P.yer[3]],[P.yer[3]]];piVer(P);return P;}
function piVer(P){P.el[0]=P.deste.splice(0,4);P.el[1]=P.deste.splice(0,4);P.ver++;}
const piKop=P=>Object.assign({},P,{yer:P.yer.slice(),deste:P.deste.slice(),el:P.el.map(h=>h.slice()),al:P.al.slice(),pn:P.pn.slice(),ps:P.ps.slice(),gor:P.gor.map(g=>g.slice())});
function piAt(P,c){const p=P.sira,h=P.el[p],t=P.yer[P.yer.length-1];h.splice(h.indexOf(c),1);P.gor[0].push(c);P.gor[1].push(c);const es=t&&t.slice(1)===c.slice(1),r={p,c,al:null,pis:0};
  if(t&&(es||c[1]==='J')){if(P.yer.length===1&&es){r.pis=c[1]==='J'?20:10;P.ps[p]+=r.pis;}r.al=[...P.yer,c];if(P.kap){P.gor[p].push(...P.yer.slice(0,P.kap));r.kap=P.yer.slice(0,P.kap);P.kap=0;}P.al[p]+=r.al.length;P.pn[p]+=r.al.reduce((a,q)=>a+piP(q),0);P.yer=[];P.son=p;}else P.yer.push(c);
  P.sira=1-p;if(!P.el[0].length&&!P.el[1].length){if(P.deste.length){piVer(P);r.ver=1;}else{P.bitti=1;if(P.yer.length&&P.son>=0){P.al[P.son]+=P.yer.length;P.pn[P.son]+=P.yer.reduce((a,q)=>a+piP(q),0);r.kalan=P.yer.length;}P.cok=P.al[0]>P.al[1]?0:P.al[1]>P.al[0]?1:-1;}}return r;}
const piTop=(P,p)=>P.pn[p]+P.ps[p]+(P.cok===p?3:0);
const piKalan=(P,p,c)=>4-[...P.gor[p],...P.el[p]].filter(q=>q.slice(1)===c.slice(1)).length;
function piSec(P,p){const h=P.el[p],n=P.yer.length,t=P.yer[n-1];if(n){const m=h.find(c=>c.slice(1)===t.slice(1));if(m)return m;const j=h.find(c=>c[1]==='J'),pu=P.yer.reduce((a,q)=>a+piP(q),0);if(j&&(n>=5||pu>=2||h.every(c=>c[1]==='J')))return j;}
  const L=h.filter(c=>c[1]!=='J');return (L.length?L:h).reduce((m,c)=>piR(P,p,c)<piR(P,p,m)?c:m);}
const piR=(P,p,c)=>piKalan(P,p,c)*3+piP(c)*2;
function piTart(P,p,n,R,T){T=T||{n:0,v:{}};const know=new Set([...P.gor[p],...P.el[p]]),un=kgDeck().filter(c=>!know.has(c)),o=1-p;
  for(let i=0;i<n;i++){ktKar(un,R);const g0=piKop(P);let k=0;g0.el[o]=un.slice(k,k+=P.el[o].length);if(P.kap&&!P.gor[p].includes(P.yer[0])){const y=un.slice(k,k+=P.kap);g0.yer.splice(0,P.kap,...y);}g0.deste=un.slice(k,k+P.deste.length);
    for(const c of P.el[p]){const g=piKop(g0);piAt(g,c);let z=0;while(!g.bitti&&z++<60)piAt(g,piSec(g,g.sira));T.v[c]=(T.v[c]||0)+piTop(g,p)-piTop(g,o);}T.n++;}return T;}
/* 21, exact for an endless shoe; the house stands on every 17. Values are per 1 unit staked. */
const BJV=[1,2,3,4,5,6,7,8,9,10],bjW=v=>v===10?4/13:1/13;
const bjTop=(h)=>{let t=h.reduce((a,b)=>a+b,0),y=h.includes(1)&&t<=11;return {t:y?t+10:t,y};};
const bjEkle=(t,y,v)=>{let s=y?t-10:t,a=y||v===1;s+=v;return a&&s<=11?{t:s+10,y:true}:{t:s,y:false};};
const bjKasa=(()=>{const M={};const go=(t,y)=>{const k=t+(y?'y':'');if(M[k])return M[k];if(t>21)return M[k]={b:1};if(t>=17)return M[k]={[t]:1};const o={};for(const v of BJV){const n=bjEkle(t,y,v),d=go(n.t,n.y);for(const q in d)o[q]=(o[q]||0)+d[q]*bjW(v);}return M[k]=o;};
  return up=>{const o={},st=up===1?{t:11,y:true}:{t:up,y:false};let W=0;for(const v of BJV){if((up===1&&v===10)||(up===10&&v===1))continue;const n=bjEkle(st.t,st.y,v),d=go(n.t,n.y),w=bjW(v);W+=w;for(const q in d)o[q]=(o[q]||0)+d[q]*w;}for(const q in o)o[q]/=W;return o;};})();
const BJD={};const bjD=u=>BJD[u]||(BJD[u]=bjKasa(u));
const bjDur=(t,u)=>{if(t>21)return -1;const d=bjD(u);let e=d.b||0;for(let q=17;q<=21;q++)e+=(d[q]||0)*(t>q?1:t<q?-1:0);return e;};
const BJM={};function bjCek(t,y,u){const k=t+(y?'y':'n')+u;if(k in BJM)return BJM[k];let e=0;for(const v of BJV){const n=bjEkle(t,y,v);e+=bjW(v)*(n.t>21?-1:Math.max(bjDur(n.t,u),bjCek(n.t,n.y,u)));}return BJM[k]=e;}
const bjIki=(t,y,u)=>BJV.reduce((e,v)=>e+2*bjW(v)*bjDur(bjEkle(t,y,v).t,u),0);
function bjDeger(h,u){const {t,y}=bjTop(h),o={cek:bjCek(t,y,u),dur:bjDur(t,u)};if(h.length===2)o.iki=bjIki(t,y,u);return o;}
const bjEn=o=>Object.keys(o).reduce((a,b)=>o[b]>o[a]+1e-9?b:a);
/* one hand by a rule; returns the result per unit staked */
function bjEl(kural,R){const ck=()=>{const i=Math.floor(R()*13);return i>8?10:i+1;};const h=[ck(),ck()],u=[ck(),ck()];const bj=q=>q.length===2&&bjTop(q).t===21;if(bj(h)||bj(u))return bj(h)&&bj(u)?0:bj(h)?1.5:-1;let k=1;
  for(;;){const {t,y}=bjTop(h);if(t>21)return -k;if(t===21)break;const a=kural(h,u[0],t,y);if(a==='dur')break;h.push(ck());if(a==='iki'){k=2;if(bjTop(h).t>21)return -2;break;}}
  while(bjTop(u).t<17)u.push(ck());const a=bjTop(h).t,b=bjTop(u).t;return b>21||a>b?k:a<b?-k:0;}
const BJK={tablo:(h,u)=>bjEn(bjDeger(h,u)),korkak:(h,u,t,y)=>t>=12&&!y||t>=18?'dur':'cek',kasa:(h,u,t)=>t>=17?'dur':'cek'};
const hiLo=c=>{const v=kgVal(c);return v<=6?1:v>=10?-1:0;};
function ktAkis(n,seed){const R=rng(seed*7919+3);for(let i=0;i<5;i++)R();return ktKar(kgDeck(),R).slice(0,n);}
/* memory round: n cards run past; the four in hand include one rank that is (nearly) used up. The answer must be one card. */
function ktHafiza(n,seed){for(let k=0;k<400;k++){const R=rng((seed+k)*7919+11);for(let i=0;i<5;i++)R();const d=ktKar(kgDeck(),R),hand=d.slice(0,4),seen=d.slice(4,4+n),s={hand,seen};if(hand.some(c=>c[1]==='J')||new Set(hand.map(c=>c.slice(1))).size<4)continue;const L=hand.map(c=>kgPisLeft(s,c)).sort((a,b)=>a-b);if(L[0]===0&&L[1]>=1&&L[2]>=2)return s;}return null;}
const riffle=(d,R)=>{let k=0;for(let i=0;i<52;i++)k+=R()<0.5?1:0;const a=d.slice(0,k),b=d.slice(k),o=[];while(a.length||b.length)o.push(R()*(a.length+b.length)<a.length?a.shift():b.shift());return o;};
const elden=(d,R)=>{const a=d.slice();let o=[];while(a.length)o=[...a.splice(0,5+Math.floor(R()*8)),...o];return o;};
const komsu=d=>d.reduce((n,c,i)=>n+(i&&c===d[i-1]+1?1:0),0);
/*KG2CORE-END*/
const ktAdi=c=>KGSN[c[0]]+' '+({A:'ası',J:'valesi',Q:'kızı',K:'papazı'}[c.slice(1)]||c.slice(1)),ktB=c=>c.charAt(0).toUpperCase()+c.slice(1);
/* ── the cards themselves: one drawing for the stage and for the buttons ── */
const KKC={};
function kkSuit(x,s,X,Y,h,c){x.save();x.translate(X,Y);x.scale(h/20,h/20);x.fillStyle=c;x.beginPath();
  if(s==='H'){x.moveTo(0,9);x.bezierCurveTo(-14,-1,-9,-11,-4,-10);x.bezierCurveTo(-1,-10,0,-7,0,-5.5);x.bezierCurveTo(0,-7,1,-10,4,-10);x.bezierCurveTo(9,-11,14,-1,0,9);}
  else if(s==='D'){x.moveTo(0,-10.5);x.quadraticCurveTo(3,-4,7.8,0);x.quadraticCurveTo(3,4,0,10.5);x.quadraticCurveTo(-3,4,-7.8,0);x.quadraticCurveTo(-3,-4,0,-10.5);}
  else if(s==='S'){x.moveTo(0,-10);x.bezierCurveTo(4,-4,9.5,-2,9,3);x.bezierCurveTo(8.5,7,3,7,1,4);x.lineTo(3,10);x.lineTo(-3,10);x.lineTo(-1,4);x.bezierCurveTo(-3,7,-8.5,7,-9,3);x.bezierCurveTo(-9.5,-2,-4,-4,0,-10);}
  else{x.arc(0,-5,4.6,0,7);x.closePath();x.moveTo(-0.3,2);x.arc(-4.9,2,4.6,0,7);x.closePath();x.moveTo(9.5,2);x.arc(4.9,2,4.6,0,7);x.closePath();x.moveTo(-1.2,-1);x.lineTo(1.2,-1);x.lineTo(3,10);x.lineTo(-3,10);}
  x.fill();x.restore();}
function kkFig(x,r,c,s){const sk='#f0c8a8',g='#d9a520',hr=r==='K'?'#8a8f96':r==='Q'?'#6b3f1f':'#c98a3a';x.save();x.translate(64,122);x.scale(1.12,1.12);
  aP(x,c,[[-32,34],[-24,4],[24,4],[32,34]]);aP(x,g,[[-9,4],[9,4],[5,34],[-5,34]]);aL(x,'#fff',2.5,[[-20,10],[-26,34]]);aL(x,'#fff',2.5,[[20,10],[26,34]]);
  if(r==='Q'){aE(x,hr,0,-14,21,24);aR(x,-21,-16,42,30,8,hr);}else if(r==='J'){aE(x,hr,0,-12,18,17);aR(x,-18,-12,36,16,5,hr);}else aE(x,hr,0,-14,18,19);
  aE(x,sk,0,-10,13.5,16);if(r==='K'){x.fillStyle=hr;x.beginPath();x.moveTo(-13,-8);x.quadraticCurveTo(-12,14,0,18);x.quadraticCurveTo(12,14,13,-8);x.quadraticCurveTo(6,-3,0,-3);x.quadraticCurveTo(-6,-3,-13,-8);x.fill();}
  aE(x,'#222',-5,-13,1.7);aE(x,'#222',5,-13,1.7);x.strokeStyle='#a0403a';x.lineWidth=2;x.beginPath();x.arc(0,r==='K'?0:-5,4,0.4,2.7);x.stroke();
  if(r==='J'){aP(x,c,[[-20,-22],[20,-22],[15,-36],[-12,-38]]);aL(x,g,3,[[-20,-22],[20,-22]]);aL(x,'#7aa86a',4,[[12,-34],[24,-46],[30,-44]]);}
  else{aP(x,g,[[-17,-22],[-19,-40],[-9,-31],[0,-44],[9,-31],[19,-40],[17,-22]]);for(const q of [-10,0,10])aE(x,c,q,-26,2.4);}
  x.restore();}
function kkCiz(c){if(KKC[c])return KKC[c];const v=document.createElement('canvas');v.width=128;v.height=180;const x=v.getContext('2d');
  if(c==='X'){aR(x,1,1,126,178,14,'#fff');aR(x,8,8,112,164,9,'#8a2430');x.save();x.beginPath();x.roundRect(8,8,112,164,9);x.clip();x.strokeStyle='#d98a8f';x.lineWidth=2;for(let i=-180;i<300;i+=16){x.beginPath();x.moveTo(i,0);x.lineTo(i+180,180);x.moveTo(i+180,0);x.lineTo(i,180);x.stroke();}x.restore();aE(x,'#8a2430',64,90,24,24);kkSuit(x,'S',64,90,28,'#f3d9b0');}
  else{const r=c.slice(1),col=kgRed(c)?'#c4262e':'#1b1b22';aR(x,1,1,126,178,14,'#fffdf7');x.strokeStyle='#cfc6b4';x.lineWidth=2;x.stroke();if('KQJ'.includes(r))kkFig(x,r,col,c[0]);
    x.fillStyle=col;x.font=`900 ${r==='10'?46:52}px Nunito,system-ui`;x.textAlign='left';if(r==='10'){x.save();x.translate(7,48);x.scale(0.85,1);x.fillText(r,0,0);x.restore();}else x.fillText(r,9,49);kkSuit(x,c[0],'KQJ'.includes(r)?104:28,'KQJ'.includes(r)?28:76,34,col);if(!'KQJ'.includes(r))kkSuit(x,c[0],80,124,r==='A'?84:66,col);}
  return KKC[c]=v;}
const KKU={},kkUrl=c=>KKU[c]||(KKU[c]=kkCiz(c).toDataURL());
const kk=(c,cls='',at='')=>`<span class="kk ${cls}" ${at} role="img" aria-label="${c==='X'?'kapalı kart':ktAdi(c)}" style="background-image:url(${kkUrl(c)})"></span>`;
/* stage actors. kart: n 'SA' or 'X' (closed), w width, par 1 golden rim; kartlar: a row or fan, n 'SA SK', ara gap, par '0 2' */
const kkKoy=(x,c,X,Y,w,par,r)=>{x.save();x.translate(X,Y);if(r)x.rotate(r);x.shadowColor='rgba(0,0,0,.28)';x.shadowBlur=7;x.shadowOffsetY=3;x.drawImage(kkCiz(c),-w/2,-w*0.703,w,w*1.406);x.shadowColor='transparent';if(par){x.strokeStyle='#ffc933';x.lineWidth=4.5;x.beginPath();x.roundRect(-w/2,-w*0.703,w,w*1.406,w*0.1);x.stroke();}x.restore();};
ACT.kart=(x,a)=>{const w=a.w||62;kkKoy(x,a.n,0,0,w,a.par);if(a.t)aT(x,a.t,0,w*0.703+18,a.z1||15,a.tc||'#fff');};
ACT.kartlar=(x,a)=>{const L=String(a.n).split(' '),w=a.w||56,g=a.ara||w*0.62,P=String(a.par??'').split(' '),m=(L.length-1)/2,ya=a.yel||0;L.forEach((c,i)=>kkKoy(x,c,(i-m)*g,Math.abs(i-m)**2*ya*0.9-(P.includes(String(i))?9:0),w,P.includes(String(i)),(i-m)*ya*0.045));if(a.t)aT(x,a.t,0,w*0.703+20,a.z1||15,a.tc||'#fff');};
ACT.cuha=(x,a)=>{aR(x,-240,-145,480,290,0,'#5b3a22');aR(x,-230,-135,460,270,26,a.c||'#1f6b4c');x.strokeStyle='rgba(255,255,255,.12)';x.lineWidth=2;x.beginPath();x.roundRect(-218,-123,436,246,20);x.stroke();};
ACT.oturan=(x,a)=>{aE(x,a.c||'#3f6fa8',0,0,17);aT(x,String(a.t||'')[0],0,6,17,'#fff');if(a.t)aT(x,a.t,0,32,13,'#dff0e6');};
/* strip: a deck as 52 thin coloured slivers in their present order (seed, k shuffles, yol 'r'|'e') */
const KSR={};const ksDeste=(yol,k,sd)=>{const q=yol+k+'_'+sd;if(KSR[q])return KSR[q];const d=k?(yol==='r'?riffle:elden)(ksDeste(yol,k-1,sd),rng(sd*31+k*977)):Array.from({length:52},(_,i)=>i);return KSR[q]=d;};
const ksHtml=d=>`<div class="kss">${d.map(i=>`<i style="background:hsl(${i*6.6} 72% 52%)"></i>`).join('')}</div>`;
ACT.serit=(x,a)=>{ksDeste(a.yol||'r',Math.round(a.kez||0),a.sd||4).forEach((i,j)=>{x.fillStyle=`hsl(${i*6.6} 72% 52%)`;x.fillRect(-208+j*8,-24,7.4,48);});if(a.t)aT(x,a.t,0,46,15,a.tc);};

/* shared: finish a step; `ok` false = target missed, may go on or play again */
const ktBit=(s,ok,t,x,again)=>{if(!s._bit){s._bit=1;cur.tot++;if(ok)cur.ok++;cur.done++;cur.xp+=ok?25:10;upd();}if(ok)ding(1);bar({fb:{ok,n:ok?0:1,t,x:[x,s.ex&&fmt(s.ex)].filter(Boolean).join('<br><br>')},alt:again?{l:/^kg/.test(s.t)?'Yeni el':'Yeniden',on:again}:null,main:{l:'Devam',on:next}});};
const ktBasla=(s,extra)=>`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>${extra||''}`;
const ktSuit=k=>`<b class="kts${k==='H'||k==='D'?' r':''}">${KGSY[k]}</b> ${KGSN[k]}`;
function ktElHtml(h,L,pick){const n=h.length,sat=n>7?[h.slice(0,Math.ceil(n/2)),h.slice(Math.ceil(n/2))]:[h];return sat.map(r=>`<div class="kth">${r.map(c=>`<button class="ktc${L&&!L.includes(c)?' yok':''}${pick===c?' on':''}" data-c="${c}" aria-label="${ktAdi(c)}">${kk(c)}</button>`).join('')}</div>`).join('');}
const ktKaydir=()=>{const e=$('ktel');if(e&&e.scrollIntoView)e.scrollIntoView({block:'end'});};

/* why the coach prefers another card; only says what can be checked on the table */
function ktNeden(G,best,c){const lead=!G.yer.length,ab=ktAdi(best),son=G.yer.length===3;
  if(G.tur==='batak'){const K=G.koz;
    if(lead){if(best[0]===K)return 'Koz çıkarsan herkes koz vermek zorunda kalır. Rakiplerin kozu biterse büyük kartlarına çakamazlar.';if(ktBas(G,0,best)&&!ktBas(G,0,c))return `${ktB(ab)} o rengin elde kalan en büyüğü: çakan olmazsa eli kesin alır.`;if(c[0]===K)return 'Kozunu şimdi harcama. Bir rengin bittiğinde onunla el alırsın.';if(kgVal(best)<kgVal(c)&&!ktBas(G,0,c))return `Senin ${ktAdi(c)} için daha büyüğü hâlâ dışarıda. Onu çıkarırsan büyük ihtimalle kaybeder; küçükle çık.`;return 'O renk sende azsa çabuk bitirirsin; sonra o renge koz çakabilirsin.';}
    const w=q=>ktAlir(G,q);if(w(best)&&w(c))return kgVal(best)<kgVal(c)?(son?'Son oynayan sendin: küçüğü de bu eli alıyordu.':'Küçüğü de şimdilik önde; büyüğünü sonraki ellere sakla.'):'Senden sonra oynayacaklar var. Küçük kartın üstüne çıkabilirler; büyüğü daha güvenli.';
    return 'Bu eli zaten alamıyorsun. En işe yaramaz kartını ver.';}
  if(lead)return kgVal(best)<kgVal(c)?'Küçük kartla çıkarsan eli büyük ihtimalle bir başkası alır.':'Şimdi tehlike yokken büyüğünden kurtul; sonra başına iş açar.';
  const w=q=>ktAlir(G,q);if(c[0]!==G.yer[0][0])return 'Rengin yok, yani eli alamazsın. En tehlikeli kartından kurtulmanın tam zamanı.';if(w(c)&&!w(best))return 'Senin kartın eli sana aldırıyor; öteki aldırmıyordu.';if(!w(c)&&!w(best))return 'İkisi de eli almıyordu. Büyüğünden kurtulma fırsatını kaçırdın.';return kgVal(best)>kgVal(c)?'Eli nasıl olsa alıyorsun; o zaman en büyüğünü burada harca.':'Senden sonra oynayacaklar var. Küçük atarsan üstüne çıkabilirler, el sana kalmaz.';}

R.kgel=function(s){const king=s.tur!=='batak',uid={},esik={maca:1.7,batak:0.5,rifki:34,kiz:24,erkek:22,kupa:20,elalmaz:20,son2:30}[s.tur];let seed=s.seed||1,ilk=true,G,T,RR,pick=null,busy=true,iyi=0,top=0,not='',H,teklif=null,geri=null,uyar=false;
  s._bit=0;const canli=()=>stage._kt===uid&&$('ktm');stage._kt=uid;
  const bekle=(ms,f)=>setTimeout(()=>{if(canli())f();},ms);
  const bilgi=()=>king?`<span><b>${KTT[s.tur]||'Maça kızı'}</b></span><span>Ceza puanın: <b>${G.cz[0]?'−'+G.cz[0]:0}</b></span><span>El ${Math.min(13,G.no+1)}/13</span>`:G.koz?`<span>Koz ${ktSuit(G.koz)}</span><span>${G.ihaleci===0?'Sen':KTAD[G.ihaleci]}: <b>${G.al[Math.max(0,G.ihaleci)]}/${G.bid}</b></span>${G.ihaleci?`<span>Sen: <b>${G.al[0]}</b></span>`:''}<span>El ${Math.min(13,G.no+1)}/13</span>`:'<span>İhale</span>';
  const ciz=(anim,win)=>{const L=!busy?ktYasal(G,0):null,Y=win?win.yer:G.yer,K=win?win.kim:G.kim;
    $('ktb').innerHTML=bilgi();
    $('ktm').innerHTML=[1,2,3].map(p=>`<div class="kto o${p}${!win&&G.sira===p&&G.koz!==undefined&&!teklif?' sira':''}"><i>${KTAD[p][0]}</i><small>${KTAD[p]}</small><em>${teklif?teklif[p]:king?(G.cz[p]?'−'+G.cz[p]:'0'):G.al[p]+' el'}</em></div>`).join('')+
      Y.map((c,i)=>`<div class="ktk k${K[i]}${anim&&i===Y.length-1&&!win?' gir':''}${win&&K[i]===win.w?' kaz':''}${win&&win.git?' git'+win.w:''}">${kk(c)}</div>`).join('')+(win?`<p class="ktw">${win.w?KTAD[win.w]+' aldı':'Sen aldın'}${win.cz?' · −'+win.cz:''}</p>`:!Y.length&&!busy&&!teklif?'<p class="ktw">Sıra sende: sen çıkıyorsun</p>':'');
    $('ktel').innerHTML=ktElHtml(G.el[0],L,pick);$('ktn').innerHTML=not;
    $('ktel').querySelectorAll('.ktc').forEach(b=>b.onclick=()=>dokun(b.dataset.c));};
  const dokun=c=>{if(busy||uyar)return;const L=ktYasal(G,0);if(!L.includes(c)){const f=G.yer[0]&&G.yer[0][0],var_=f&&G.el[0].some(q=>q[0]===f);
      not=!G.yer.length?`<b>${king?'Kupa':'Koz'} daha çıkmadı.</b> İlk kez ancak rengi olmayan biri atınca açılır; başka renkten çık.`:var_&&c[0]!==f?`<b>Renge uy.</b> ${ktB(KGSN[f])} istendi, elinde ${KGSN[f]} var.`:king?`<b>Rengin yoksa önce ceza kartı.</b> ${s.tur==='rifki'&&G.el[0].includes('HK')?'Kupa papazını atmak zorundasın: iyi haber.':'Elinde ceza kartı varken başka kart atamazsın.'}`:var_?'<b>Büyütmek zorundasın.</b> Yerdekini geçen kartın varken küçüğünü atamazsın.':'<b>Koz atmak zorundasın.</b> Rengin yok ama kozun var'+(L.length<G.el[0].filter(q=>q[0]===G.koz).length?'; yerdeki kozu geçebiliyorsan geçeceksin.':'.');buzz();ciz();return;}
    if(pick===c)oyna();else{pick=c;not='';ciz();bar({main:{l:`Oyna: ${ktAdi(c)}`,on:oyna}});}};
  const dusun=()=>{const L=ktYasal(G,0);T=null;if(L.length<2||s.koc===0)return;const g=G,step=()=>{if(!canli()||G!==g||busy)return;if(!T||T.n<24){T=ktTart(G,0,L,3,RR,T);setTimeout(step,8);}};setTimeout(step,60);};
  const siram=()=>{busy=false;pick=null;const L=ktYasal(G,0);if(L.length===1)pick=L[0];dusun();ciz();bar({main:pick?{l:`Oyna: ${ktAdi(pick)}`,on:oyna}:{l:'Kartını seç',dis:true,on:()=>{}}});ktKaydir();};
  const oyna=()=>{if(busy||!pick)return;const c=pick,L=ktYasal(G,0);
    if(L.length>1&&s.koc!==0){if(!T||T.n<18)T=ktTart(G,0,L,18-(T?T.n:0),RR,T);top++;let b=ktMax(L,q=>T.v[q]);if((T.v[b]-T.v[c])/T.n>esik){const U=ktTart(G,0,[b,c],50,RR),f=(U.v[b]-U.v[c])/U.n;
        if(f>esik){uyar=true;not='';ciz();const git=()=>{uyar=false;at(c);};bar({fb:{ok:false,n:1,t:`${ktB(ktAdi(b))} daha iyi olurdu`,x:ktNeden(G,b,c)+(king?` Ortalama fark: ${s.tur==='maca'?f.toFixed(1).replace('.',','):Math.round(f)} puan.`:'')},alt:{l:'Yine de oyna',on:git},main:{l:'Geri al',on:()=>{uyar=false;top--;pick=null;siram();}}});return;}}
      iyi++;}
    at(c);};
  const at=c=>{busy=true;pick=null;not='';bar({main:{l:'…',dis:true,on:()=>{}}});const w=ktAt(G,c);sonra(w);};
  const sonra=w=>{if(w){ciz(true,Object.assign({},w,{}));if(navigator.vibrate&&w.w===0)try{navigator.vibrate(12)}catch(e){}bar({main:{l:'…',dis:true,on:()=>{}}});bekle(1050,()=>{ciz(false,Object.assign({git:1},w));bekle(330,ilerle);});}else{ciz(true);bekle(520,ilerle);}};
  const ilerle=()=>{const ld=stage.querySelector('.lead');if(ld)ld.remove();if(G.no>=13)return bitti();if(G.sira===0)return siram();bar({main:{l:`${KTAD[G.sira]} oynuyor…`,dis:true,on:()=>{}}});busy=true;sonra(ktAt(G,ktSec(G,G.sira)));};
  const yeni=()=>{seed+=101;ilk=false;s._bit=1;kur();};
  const bitti=()=>{busy=true;ciz();$('ktm').innerHTML=`<table class="ktt">${[0,1,2,3].map(p=>`<tr class="${p?'':'ben'}"><td>${KTAD[p]}</td><td>${king?(G.cz[p]?'−'+G.cz[p]:'0')+' puan':G.al[p]+' el'}</td><td>${king?'':p===G.ihaleci?(G.al[p]>=G.bid?`✓ ${G.bid} demişti`:`battı (${G.bid})`):G.al[p]?'':'battı: hiç el yok'}</td></tr>`).join('')}</table>`;
    const ok=king?G.cz[0]<=(s.hedef??0):G.ihaleci===0?G.al[0]>=G.bid:G.al[0]>=(s.hedef||1),oran=top?`Koçun önerdiğine denk ya da yakın oynadığın karar: <b>${iyi}/${top}</b>.`:'';
    ktBit(s,ok,king?(G.cz[0]?`−${G.cz[0]} puan`:'Hiç ceza yemedin!'):G.ihaleci===0?(ok?`${G.bid} dedin, ${G.al[0]} aldın`:`${G.bid} dedin, ${G.al[0]} aldın: battın`):`${G.al[0]} el aldın`,(ok?'':king?'Aynı kurallarla yeni bir el dene ya da devam et. ':'Kart da bu işin parçası; yeni bir el dene ya da devam et. ')+oran,yeni);};
  const kur=()=>{H=ktDagitim(seed,ilk?s.el:null);RR=rng(seed+5);iyi=top=0;not='';teklif=null;busy=true;pick=null;
    stage.innerHTML=ktBasla(s)+'<div class="ktb" id="ktb"></div><div class="ktm" id="ktm"></div><div class="ktn" id="ktn" aria-live="polite"></div><div class="kte" id="ktel"></div>';
    if(!king&&s.ihale){G=ktKur({koz:null,sira:-1},H);ihale();}
    else{G=ktKur({tur:s.tur,koz:king?null:s.koz,ihaleci:king?-1:s.ihaleci??0,bid:s.bid||0,sira:s.sira??0},H);ciz();bar({main:{l:'Başla',on:ilerle}});}};
  const ihale=()=>{let en=4,kim=-1,kozu=null;teklif={};const B=[1,2,3].map(p=>ktIhale(H[p],50));[1,2,3].forEach((p,i)=>{const b=B[i];if(b&&b.m>=5&&b.m>en){en=b.m;kim=p;kozu=b.koz;teklif[p]=b.m+' el';}else teklif[p]='pas';});
    let k=null,n=Math.max(5,en+1);ciz();$('ktel').innerHTML+=`<div class="kti" id="kti"></div>`;
    const pan=()=>{$('kti').innerHTML=`<p>${kim>0?`En yüksek söz <b>${KTAD[kim]}: ${en} el</b>. Sen dağıttın, son söz senin.`:'Herkes pas dedi. Sen dağıttın, son söz senin.'}</p><div class="ktz">${[...KGS].map(q=>`<button data-k="${q}" aria-pressed="${k===q}">${ktSuit(q)}</button>`).join('')}</div><div class="ktz"><button data-n="-1" aria-label="azalt">−</button><strong>${n} el</strong><button data-n="1" aria-label="artır">+</button></div>`;
      $('kti').querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{k=b.dataset.k;pan();});$('kti').querySelectorAll('[data-n]').forEach(b=>b.onclick=()=>{n=Math.max(Math.max(5,en+1),Math.min(13,n+ +b.dataset.n));pan();});
      bar({alt:{l:'Pas',on:()=>basla(false)},main:{l:k?`${n} el, koz ${KGSN[k]}`:'Koz seç',dis:!k,on:()=>basla(true)}});};
    const basla=ben=>{const tk=teklif;teklif=null;let ic=0,koz=k,bid=n;if(!ben){if(kim>0){ic=kim;koz=kozu;bid=en;}else{ic=1;bid=4;koz=(B[0]||{koz:'S'}).koz;}}G=ktKur({koz,ihaleci:ic,bid,sira:ic},H);not=ben?`Sözün: <b>${bid} el</b>, koz ${KGSN[koz]}. İlk kartı sen çıkarsın.`:`İhale <b>${KTAD[ic]}</b>’${ic===3?'de':'da'}: ${bid} el, koz ${KGSN[koz]}. Batmamak için en az 1 el al; onu batırırsan daha iyi.`;ciz();bar({main:{l:'Başla',on:ilerle}});};
    pan();s._ihale=(kk_,nn)=>{k=kk_;n=nn;basla(!!kk_);};};
  s._auto=()=>{if(teklif)s._ihale(null);const G0=G;for(let k=0;k<200;k++){G=ktKop(G0);if(k)G.el=ktDagitim(seed+k,G0.el[0]);ktSona(G);if(king?G.cz[0]<=(s.hedef??0):G.ihaleci===0?G.al[0]>=G.bid:G.al[0]>=(s.hedef||1))break;}bitti();};kur();};

R.kgpisti=function(s){const uid={};stage._kt=uid;s._bit=0;let seed=s.seed||1,P,T,RR,pick=null,busy=true,uyar=false,iyi=0,top=0,not='',tablo=false;
  const canli=()=>stage._kt===uid&&$('ktm'),bekle=(ms,f)=>setTimeout(()=>{if(canli())f();},ms);
  const ciz=(r,fr)=>{const Y=fr||P.yer;$('ktb').innerHTML=`<span>Sen <b>${piTop(P,0)}</b> puan · ${P.al[0]} kart</span><span>Nur <b>${piTop(P,1)}</b> puan · ${P.al[1]} kart</span><span>Destede <b>${P.deste.length}</b></span>`;
    $('ktm').innerHTML=`<div class="kto o2${P.sira===1&&!P.bitti?' sira':''}"><i>N</i><small>Nur</small><em>${P.el[1].length} kart</em></div><div class="ktp">${Y.map((c,i)=>`<div class="kty${r&&i===Y.length-1?' gir'+r.p:''}${fr&&r&&r.al?' al'+(fr.git?r.p:''):''}" style="--i:${i-Math.max(0,Y.length-6)};${i<Y.length-6?'display:none':''}">${kk(P.kap&&i<P.kap&&!fr?'X':c)}</div>`).join('')}</div>${r&&r.pis?`<p class="ktw ktpis">${r.p?'Nur pişti yaptı':'PİŞTİ!'} +${r.pis}</p>`:r&&r.al?`<p class="ktw">${r.p?'Nur':'Sen'} ${r.al.length} kart ${r.p?'aldı':'aldın'}</p>`:!Y.length?'<p class="ktw">Masa boş</p>':Y.length>6?`<p class="ktw">Yerde ${Y.length} kart</p>`:''}`;
    $('ktn').innerHTML=not;$('ktel').innerHTML=`<div class="kth dort">${P.el[0].map(c=>`<button class="ktc${pick===c?' on':''}" data-c="${c}" aria-label="${ktAdi(c)}">${kk(c)}</button>`).join('')}</div>${s.acik?`<button class="toggle tri" id="ktg">${tablo?'Çıkanları gizle':'Çıkanlara bak'}</button>${tablo?`<div class="ktcik">${KGR.map(q=>{const n=P.gor[0].filter(c=>c.slice(1)===q).length,m=P.el[0].filter(c=>c.slice(1)===q).length;return `<span><b>${q}</b>${[0,1,2,3].map(i=>`<i class="${i<n?'g':i<n+m?'b':''}"></i>`).join('')}</span>`;}).join('')}</div><small class="note">Dolu: çıktı · sarı: sende · boş: hâlâ dışarıda</small>`:''}`:''}`;
    if($('ktg'))$('ktg').onclick=()=>{tablo=!tablo;ciz();};
    $('ktel').querySelectorAll('.ktc').forEach(b=>b.onclick=()=>{if(busy||uyar)return;if(pick===b.dataset.c)return oyna();pick=b.dataset.c;not='';ciz();bar({main:{l:`At: ${ktAdi(pick)}`,on:oyna}});});};
  const neden=(b,c)=>{const n=P.yer.length,t=n&&P.yer[n-1],es=q=>t&&q.slice(1)===t.slice(1);if(es(b))return n===1?'Yerde tek kart var ve aynısı sende: bu bir <b>pişti</b>, 10 puan.':'Üstteki kartın aynısı sende: yerdeki her şeyi alırdın.';if(b[1]==='J')return `Yerde ${n} kart birikti. Vale hepsini alır.`;if(c[1]==='J')return n?'Yerde az kart var. Valeyi yer dolunca kullanmak için sakla.':'Boş masaya atılan vale hiçbir şey almaz; üstelik rakibin valesine 20 puanlık pişti yem olur.';
      const kb=piKalan(P,0,b),kc=piKalan(P,0,c);if(kb<kc)return `Dışarıda en çok <b>${kc}</b> tane ${c.slice(1)} kaldı, ${b.slice(1)} ise <b>${kb||'hiç'}</b>. Rakibin eşini bulma ihtimali daha az.`;if(piP(c)>piP(b))return 'Puanlı kartı yere bırakma: rakip yeri alırsa puan da onun olur.';return 'Rakibin bu kartı alma ihtimali daha yüksek.';};
  const siram=()=>{const ld=stage.querySelector('.lead');if(ld)ld.remove();busy=false;pick=null;T=null;const g=P,step=()=>{if(!canli()||P!==g||busy)return;if(!T||T.n<60){T=piTart(P,0,10,RR,T);setTimeout(step,8);}};setTimeout(step,50);ciz();bar({main:{l:'Kartını seç',dis:true,on:()=>{}}});ktKaydir();};
  const oyna=()=>{if(busy||!pick)return;const c=pick,h=P.el[0];if(h.length>1&&s.koc!==0){if(!T||T.n<60)T=piTart(P,0,60-(T?T.n:0),RR,T);top++;const b=ktMax(h,q=>T.v[q]);if((T.v[b]-T.v[c])/T.n>1.1){const U=piTart(P,0,160,RR),f=(U.v[b]-U.v[c])/U.n;if(f>1.1){uyar=true;bar({fb:{ok:false,n:1,t:`${ktB(ktAdi(b))} daha iyi olurdu`,x:neden(b,c)+` Ortalama fark: ${f.toFixed(1).replace('.',',')} puan.`},alt:{l:'Yine de at',on:()=>{uyar=false;at(c);}},main:{l:'Geri al',on:()=>{uyar=false;top--;siram();}}});return;}}iyi++;}at(c);};
  const at=c=>{busy=true;pick=null;const once=P.yer.slice(),r=piAt(P,c);not='';if(r.kap&&r.p===0)not=`Kapalı kartları sen aldın: ${r.kap.map(ktAdi).join(', ')}. Bunları <b>yalnız sen</b> biliyorsun.`;else if(r.kap)not='Nur kapalı üç kartı da aldı. Onların ne olduğunu bilmiyorsun.';if(r.ver)not+=(not?' ':'')+`Yeni kartlar dağıtıldı (${P.ver}. dağıtım, son dağıtım 6).`;
    bar({main:{l:P.sira?'Nur oynuyor…':'…',dis:true,on:()=>{}}});if(r.al){const f=[...once,c];ciz(r,f);if(r.pis&&navigator.vibrate)try{navigator.vibrate(30)}catch(e){}if(r.pis)ding(r.p?0:3);bekle(r.pis?1500:1100,()=>{f.git=1;ciz(r,f);bekle(330,ilerle);});}else{ciz(r);bekle(650,ilerle);}};
  const ilerle=()=>{if(P.bitti)return bitti();ciz();if(P.sira===0)return siram();bekle(450,()=>at(piSec(P,1)));};
  const bitti=()=>{const a=piTop(P,0),b=piTop(P,1);$('ktel').innerHTML='';$('ktn').innerHTML='';$('ktm').innerHTML=`<table class="ktt"><tr><td></td><td>Sen</td><td>Nur</td></tr><tr><td>Puanlı kartlar</td><td>${P.pn[0]}</td><td>${P.pn[1]}</td></tr><tr><td>Pişti</td><td>${P.ps[0]}</td><td>${P.ps[1]}</td></tr><tr><td>Çok kart (${P.al[0]}–${P.al[1]})</td><td>${P.cok===0?3:0}</td><td>${P.cok===1?3:0}</td></tr><tr class="ben"><td>Toplam</td><td>${a}</td><td>${b}</td></tr></table>`;$('ktb').innerHTML='';
    ktBit(s,a>=b,a>b?`Kazandın: ${a}–${b}`:a===b?`Berabere: ${a}–${b}`:`Nur kazandı: ${b}–${a}`,top?`Koçun önerdiğine denk ya da yakın oynadığın karar: <b>${iyi}/${top}</b>. Tek oyunda şans çoktur; bu sayı uzun vadede kazandırır.`:'',()=>{seed+=7;s._bit=1;kur();});};
  const kur=()=>{P=piKur(seed);RR=rng(seed+9);iyi=top=0;not='Yerde üç kapalı, bir açık kart var.';stage.innerHTML=ktBasla(s)+'<div class="ktb" id="ktb"></div><div class="ktm iki" id="ktm"></div><div class="ktn" id="ktn" aria-live="polite"></div><div class="kte" id="ktel"></div>';ciz();bar({main:{l:'Başla',on:siram}});};
  s._auto=()=>{for(let k=0;k<200;k++){P=piKur(seed+k);while(!P.bitti)piAt(P,piSec(P,P.sira));if(piTop(P,0)>=piTop(P,1))break;}bitti();};kur();};

/* cards run past one at a time; done() afterwards */
function ktGoster(id,cs,ms,done,ok){let i=0;const step=()=>{const e=$(id);if(!e||!ok())return;if(i>=cs.length){e.innerHTML='<p class="ktw">Bitti</p>';return done();}e.innerHTML=`<div class="ktak">${kk(cs[i])}</div><small class="ktno">${i+1}/${cs.length}</small>`;i++;setTimeout(step,ms);};step();}
R.kgakis=function(s){const uid={};stage._kt=uid;let i=0,yan=0;const ok=()=>stage._kt===uid;
  const show=()=>{const q=ktHafiza(s.tur[i].n,s.tur[i].seed),ans=kgPisAns(q)[0];let pick=null,done=false,izle=0;s._q=q;
    stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length} · ${s.tur[i].n} kart</p>`+ktBasla(s)+'<div class="ktm kisa" id="ktm"><p class="ktw">Elini oku, sonra başlat</p></div><div class="ktn" id="ktn"></div><div class="kte" id="ktel"></div>';
    const el=a=>{$('ktel').innerHTML=`<div class="kth dort">${q.hand.map(c=>`<button class="ktc${pick===c?' on':''}" data-c="${c}" aria-label="${ktAdi(c)}"${a?'':' disabled'}>${kk(c)}${done?`<small>${kgPisLeft(q,c)||'hiç'} kaldı</small>`:''}</button>`).join('')}</div>`;$('ktel').querySelectorAll('.ktc').forEach(b=>b.onclick=()=>{if(!a||done)return;pick=b.dataset.c;el(true);bar({alt:{l:'Bir daha izle',on:oyn},main:{l:`At: ${ktAdi(pick)}`,on:bak}});});};
    const oyn=()=>{izle++;pick=null;el(false);$('ktn').innerHTML='';bar({main:{l:'İzle…',dis:true,on:()=>{}}});ktGoster('ktm',q.seen,s.tur[i].ms||950,()=>{$('ktm').innerHTML='<p class="ktw">Masa boş. Ne atarsın?</p>';el(true);bar({alt:{l:'Bir daha izle',on:oyn},main:{l:'Kartını seç',dis:true,on:()=>{}}});},ok);};
    const bak=()=>{const L=kgPisLeft(q,pick);if(pick!==ans){yan++;buzz();$('ktn').innerHTML=`<b>${pick.slice(1)}:</b> dışarıda hâlâ ${L} tane var, rakip pişti yapabilir. Yalnız <b>elindeki dört sayıyı</b> say; bir daha izle.`;pick=null;el(true);bar({main:{l:'Bir daha izle',on:oyn}});return;}
      done=true;el(true);ding(1);const son=i===s.tur.length-1;const t=`${ktB(ktAdi(ans))}: dışarıda ${ans.slice(1)} kalmadı`,x='Rakip onunla pişti yapamaz; ancak vale ile alabilir.';if(son)ktBit(s,yan<2,t,x);else bar({fb:{ok:true,t,x},main:{l:'Sıradaki',on:()=>{i++;show();}}});};
    el(false);bar({main:{l:'Kartları göster',on:oyn}});s._son=()=>{pick=ans;bak();};};
  s._auto=()=>{while(i<s.tur.length-1){i++;}show();s._son();};show();};

R.kgihale=function(s){let i=0,yan=0;const show=()=>{const h=ktSirala(s.el[i].split(' '));let k=null,n=5,done=false,tab=null;
    stage.innerHTML=`<p class="kicker">${i+1} / ${s.el.length}</p>`+ktBasla(s)+`<div class="kte">${ktElHtml(h)}</div><div class="kti" id="kti"></div><div id="kto"></div>`;
    const pan=()=>{$('kti').innerHTML=`<div class="ktz">${[...KGS].map(q=>`<button data-k="${q}" aria-pressed="${k===q}"${done?' disabled':''}>${ktSuit(q)}</button>`).join('')}</div><div class="ktz"><button data-n="-1" aria-label="azalt"${done?' disabled':''}>−</button><strong>${n<5?'Pas':n+' el'}</strong><button data-n="1" aria-label="artır"${done?' disabled':''}>+</button></div>`;
      $('kti').querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{k=b.dataset.k;pan();});$('kti').querySelectorAll('[data-n]').forEach(b=>b.onclick=()=>{n=Math.max(4,Math.min(13,n+ +b.dataset.n));pan();});if(!done)bar({main:{l:n<5?'Pas de':k?`${n} el, koz ${KGSN[k]}`:'Koz seç',dis:!k&&n>=5,on:bak}});};
    const bak=()=>{ktIhale.t={};const e=ktIhale(h,200);tab=ktIhale.t;const kz=n<5?e.koz:k,q=tab[kz]||(()=>{const a=ktEllerim(h,kz,200,rng(77)),pr=[];for(let b=0;b<=13;b++)pr[b]=a.filter(x=>x>=b).length/200;return {a,pr,koz:kz,m:0,ort:a.reduce((x,y)=>x+y,0)/200};})(),mx=Math.max(...[...Array(14).keys()].map(v=>q.a.filter(x=>x===v).length));
      $('kto').innerHTML=`<p class="ktl">Öteki 39 kart 200 kez dağıtıldı. Koz ${KGSN[kz]} iken aldığın el:</p><div class="kbr">${[...Array(12).keys()].map(v=>v+1).map(v=>{const m=q.a.filter(x=>x===v).length;return `<span class="${n>=5&&v>=n?'ok':''}"><em>${m||''}</em><i style="height:${Math.round(m/mx*62)}px"></i><b>${v}</b></span>`;}).join('')}</div>`;
      const m=e.m>=5?e.m:4,iyiKoz=n<5||e.ort-q.ort<=0.45,yakin=n<5?m===4||e.pr[5]<0.6:q.pr[n]>=0.45&&n>=m-1,ok=iyiKoz&&yakin,yz=Math.round((q.pr[Math.max(5,n)]||0)*100);
      const x=(n<5?`${e.m>=5?`En iyi kozla (${KGSN[e.koz]}) 5 eli %${Math.round(e.pr[5]*100)} tutuyor.`:`En iyi kozla bile 5 el yalnız %${Math.round(e.pr[5]*100)} tutuyor.`}`:`${n} el, dağıtımların <b>%${yz}</b>’inde tuttu.`+(iyiKoz?'':` ${ktB(KGSN[e.koz])} koz olsa ortalama ${(e.ort-q.ort).toFixed(1).replace('.',',')} el fazla alırsın: uzun renk koz olmalı.`)+(iyiKoz&&!yakin?(q.pr[n]<0.45?' Çok iddialı: çoğunda batarsın.':` Ürkek: ${m} el de tutuyordu, ihaleyi rakibe kaptırırsın.`):''))+' '+fmt((s.not||[])[i]||'');
      done=ok||yan>=3;pan();$('kto').scrollIntoView({block:'nearest'});if(!done){yan++;buzz();bar({fb:{ok:false,t:iyiKoz?(q.pr[n]<0.45&&n>=5?'Fazla söz verdin':'Daha fazlası var'):'Koz yanlış renk',x},main:{l:'Yeniden düşün',on:()=>{$('kto').innerHTML='';pan();}}});return;}
      const t=n<5?'Doğru: pas':`${n} el, koz ${KGSN[kz]}`;ding(1);if(i===s.el.length-1)ktBit(s,yan<3,t,x);else{bar({fb:{ok:true,t,x},main:{l:'Sıradaki el',on:()=>{i++;show();}}});}};
    pan();s._son=()=>{const e=ktIhale(h,200);k=e.koz;n=e.m>=5?e.m:4;bak();};};
  s._auto=()=>{i=s.el.length-1;show();s._son();};show();};

R.kgceza=function(s){let i=0,yan=0;const show=()=>{const h=ktSirala(s.el[i].split(' '));stage.innerHTML=`<p class="kicker">${i+1} / ${s.el.length}</p>`+ktBasla(s)+`<div class="kte">${ktElHtml(h)}</div><div class="kcz" id="kcz"></div>`;const O=ktCezalar(h,160),OR={rifki:80,kiz:100,erkek:120,kupa:97.5,elalmaz:162.5,son2:90},f=t=>O[t]-OR[t],best=ktMin(Object.keys(KTT),f);let done=false,no=[];
    const ciz=()=>{$('kcz').innerHTML=Object.keys(KTT).map(t=>`<button data-t="${t}" class="${done&&t===best?'ok':no.includes(t)?'yan':''}"${done||no.includes(t)?' disabled':''}><b>${KTT[t]}</b>${done||no.includes(t)?`<small>sana ort. −${Math.round(O[t])} · sıradan el −${Math.round(OR[t])}</small>`:`<small>${{rifki:'kupa papazı −320',kiz:'her kız −100',erkek:'papaz ve vale −60',kupa:'her kupa −30',elalmaz:'her el −50',son2:'son iki el −180'}[t]}</small>`}</button>`).join('');$('kcz').querySelectorAll('button').forEach(b=>b.onclick=()=>bak(b.dataset.t));};
    const bak=t=>{if(f(t)-f(best)<=9){best===t||(O['_']=1);done=true;const kaz=t;ciz();$('kcz').querySelector(`[data-t="${kaz}"]`).classList.add('ok');ding(1);const x=fmt((s.not||[])[i]||'');if(i===s.el.length-1)ktBit(s,yan<2,`${KTT[t]}: bu ele yakışan ceza`,x);else bar({fb:{ok:true,t:`${KTT[t]}: bu ele yakışan ceza`,x},main:{l:'Sıradaki el',on:()=>{i++;show();}}});return;}
      yan++;no.push(t);buzz();ciz();bar({fb:{ok:false,t:'Daha uygunu var',x:`${KTT[t]} oynasan ortalama −${Math.round(O[t])} yerdin. ${fmt((s.ip||[])[i]||'')}`},main:{l:'Başka ceza seç',dis:true,on:()=>{}}});};
    ciz();bar({main:{l:'Bir ceza seç',dis:true,on:()=>{}}});s._son=()=>bak(best);};
  s._auto=()=>{i=s.el.length-1;show();s._son();};show();};

R.kgbj=function(s){const R0=rng(s.seed||9);for(let i=0;i<7;i++)R0();const uid={};stage._kt=uid;let dogru=0,say=0,H,U,TT,busy;const V=c=>c[1]==='A'?1:Math.min(10,kgVal(c)),ck=()=>kgDeck()[Math.floor(R0()*52)],AD={cek:'Çek',dur:'Dur',iki:'İkiye katla'},yz=v=>(v>=0?'+':'−')+Math.abs(Math.round(v*100));
  const tp=h=>{const q=bjTop(h.map(V));return (q.y&&q.t<21?`${q.t-10}/${q.t}`:q.t);};
  const ciz=(ac,not)=>{stage.innerHTML=`<p class="kicker">Doğru karar: ${dogru} / ${s.n}</p>`+ktBasla(s)+`<div class="ktm bj"><div class="bjs"><small>Kasa${ac?': '+tp(U):''}</small><div>${kk(U[0])}${ac?U.slice(1).map(c=>kk(c)).join(''):kk('X')}</div></div><div class="bjs"><small>Sen: ${tp(H)}</small><div>${H.map(c=>kk(c)).join('')}</div></div></div><div class="ktn" id="ktn">${not||''}</div><div class="ktz" id="bjb"></div>`;};
  const el=()=>{do{H=[ck(),ck()];U=[ck(),ck()];}while(bjTop(H.map(V)).t===21||bjTop(U.map(V)).t===21||bjTop(H.map(V)).t>18||(bjTop(H.map(V)).t<8)||H[0]===H[1]);sor();};
  const sor=()=>{busy=false;TT=bjDeger(H.map(V),V(U[0]));ciz(false);$('bjb').innerHTML=Object.keys(TT).map(a=>`<button data-a="${a}">${AD[a]}</button>`).join('');$('bjb').querySelectorAll('button').forEach(b=>b.onclick=()=>sec(b.dataset.a));bar({main:{l:'Kararın?',dis:true,on:()=>{}}});};
  const sec=a=>{if(busy)return;busy=true;say++;const e=bjEn(TT),ok=TT[e]-TT[a]<0.012;if(ok)dogru++;ok?ding(1):buzz();const t=bjTop(H.map(V)),u=V(U[0]),ozet=Object.keys(TT).map(k=>`${AD[k]} <b>${yz(TT[k])}</b>`).join(' · ');let not='';
    if(a==='dur'){while(bjTop(U.map(V)).t<17)U.push(ck());}else H.push(ck());const nt=bjTop(H.map(V)).t;let son=a!=='cek'||nt>=21;if(a==='iki'||(a==='cek'&&nt===21))while(nt<=21&&bjTop(U.map(V)).t<17)U.push(ck());
    const ub=bjTop(U.map(V)).t;if(son)not=nt>21?'Battın.':ub>21?'Kasa battı, kazandın.':nt>ub?'Kazandın.':nt<ub?'Kasa kazandı.':'Berabere.';ciz(son,not);
    const bitir=dogru>=s.n||say>=s.n*3;const neden=e==='dur'?(t.t>=17?`${t.t} üstüne çekersen çoğunlukla batarsın.`:`Kasanın açık kartı zayıf: 16’ya kadar çekmek zorunda, batması kolay. Bırak o batsın.`):e==='iki'?'Sıradaki kart büyük ihtimalle 10’luk: avantaj sende, bahsi büyüt.':t.y?'As 1 de sayılabildiği için tek kartla batmazsın; çekmek bedava.':t.t<=11?'Tek kartla batman imkânsız.':'Kasa güçlü görünüyor; bu toplamla durursan çoğu zaman yenilirsin.';
    const f={ok,t:ok?`Doğru: ${AD[a]}`:`Daha iyisi: ${AD[e]}`,x:`${neden}<br>100 TL’lik bahiste ortalama: ${ozet} TL.${son&&ok&&nt<=21&&nt<ub&&ub<=21?' Bu eli kaybettin ama karar doğruydu.':''}`};
    if(bitir)ktBit(s,dogru>=s.n,`${say} kararda ${dogru} doğru`,f.x);else bar({fb:f,main:{l:son||nt>=21?'Yeni el':'Devam et',on:()=>son||nt>=21?el():sor()}});};
  s._auto=()=>{dogru=s.n-1;say=s.n-1;busy=false;sec(bjEn(TT));};el();};

R.kgkasa=function(s){const AD={korkak:['Hiç batmayan','12 ve üstünde hep durur'],kasa:['Kasayı taklit eden','17’ye kadar hep çeker'],tablo:['Hesaplı oynayan','her elde en iyi kararı verir']},S_={};let sr=rng(4242);for(let i=0;i<9;i++)sr();
  const ciz=()=>{stage.innerHTML=ktBasla(s)+`<div class="kks">${Object.keys(AD).map(k=>{const q=S_[k];return `<div class="kksr"><div><b>${AD[k][0]}</b><small>${AD[k][1]}</small></div><button data-k="${k}" class="toggle tri">1.000 el oyna</button><div class="kkb"><i class="${q&&q.t<0?'e':''}" style="width:${q?Math.max(2,Math.min(100,(10000+q.t/q.n*1000)/100)):100}%"></i><span>${q?`10.000 TL → ${fmtTL(10000+q.son)}${q.n>1000?` · ${q.n/1000} denemenin ortalaması ${fmtTL(10000+q.t/q.n*1000)}`:''}`:'10.000 TL'}</span></div></div>`;}).join('')}</div>`;
    stage.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{oyn(b.dataset.k);ciz();});const n=Object.values(S_).filter(q=>q.n>=5000).length;if(n===3)ktBit(s,true,'Üçü de eriyor, hızları farklı','Tek bin elde şans her şeyi gösterebilir. Beşer kez oynatınca ortalama ortaya çıktı: iyi oyun kaybı <b>yavaşlatır</b>, yok etmez.');else bar({main:{l:`Her oyuncuyu en az 5 kez oynat (${n}/3)`,dis:true,on:()=>{}}});};
  const fmtTL=v=>Math.round(v/10)*10+' TL',oyn=k=>{let t=0;for(let i=0;i<1000;i++)t+=bjEl(BJK[k],sr)*100;const q=S_[k]||(S_[k]={n:0,t:0});q.n+=1000;q.t+=t;q.son=t;};s._bit=0;
  s._auto=()=>{for(const k in AD)for(let i=0;i<5;i++)oyn(k);ciz();};ciz();};

R.kgsay=function(s){const uid={};stage._kt=uid;s._bit=0;let i=0,yan=0;const show=()=>{const q=s.tur[i],cs=ktAkis(q.n,q.seed),D=cs.reduce((a,c)=>a+hiLo(c),0);let v=0,done=false;
    stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length} · ${q.n} kart</p>`+ktBasla(s)+`<div class="kth3"><span>2–6 <b>+1</b></span><span>7–9 <b>0</b></span><span>10, J, Q, K, A <b>−1</b></span></div><div class="ktm kisa" id="ktm"><p class="ktw">Sıfırdan başla</p></div><div class="ktn" id="ktn"></div><div class="ktz" id="ksv"></div>`;
    const oyn=()=>{$('ktn').innerHTML='';$('ksv').innerHTML='';bar({main:{l:'Say…',dis:true,on:()=>{}}});ktGoster('ktm',cs,q.ms,()=>{$('ktm').innerHTML='<p class="ktw">Sayın kaçta kaldı?</p>';v=0;pan();},()=>stage._kt===uid);};
    const pan=()=>{$('ksv').innerHTML=`<button data-n="-1" aria-label="azalt">−</button><strong>${v>0?'+':v<0?'−':''}${Math.abs(v)}</strong><button data-n="1" aria-label="artır">+</button>`;$('ksv').querySelectorAll('button').forEach(b=>b.onclick=()=>{v+=+b.dataset.n;pan();});bar({alt:{l:'Bir daha izle',on:oyn},main:{l:'Kontrol et',on:bak}});};
    const bak=()=>{const f=x=>(x>0?'+':x<0?'−':'')+Math.abs(x);if(v!==D){yan++;buzz();$('ktn').innerHTML=yan>2?`Doğrusu <b>${f(D)}</b>: ${cs.map(c=>c.slice(1)).join(' ')}. İkili grupla: bir küçük bir büyük, birbirini siler.`:`${Math.abs(v-D)===1?'Çok yakın, bir kart kaçtı.':'Tutmadı.'} Bir daha izle; bir küçük ve bir büyük kart birbirini siler.`;return;}
      ding(1);const t=`Doğru: ${f(D)}`,x=D>0?'Artı: küçükler çıktı, destede büyükler kaldı. Oyuncunun lehine.':D<0?'Eksi: büyükler çıktı, destede küçükler kaldı. Kasanın lehine.':'Sıfır: deste dengede.';if(i===s.tur.length-1)ktBit(s,yan<3,t,x);else bar({fb:{ok:true,t,x},main:{l:'Daha hızlı',on:()=>{i++;show();}}});};
    bar({main:{l:'Kartları göster',on:oyn}});s._son=()=>{v=D;bak();};};s._auto=()=>{i=s.tur.length-1;show();s._son();};show();};

R.kgkaris=function(s){let r=0,e=0;const N=3;s._bit=0;const ciz=()=>{const a=ksDeste('r',r,4),b=ksDeste('e',e,4),ka=komsu(a),kb=komsu(b);
    stage.innerHTML=ktBasla(s)+[['Birbirine geçirerek',a,ka,r,'r'],['Elden ele aktararak',b,kb,e,'e']].map(([t,d,k,n,q])=>`<div class="ksb${k<=N?' ok':''}"><b>${t}</b><small>${n} kez</small>${ksHtml(d)}<p>Eski komşusu hâlâ yanında: <b>${k}</b> kart${k<=N?' ✓':''}</p><button class="toggle tri" data-q="${q}"${k<=N?' disabled':''}>Bir kez karıştır</button></div>`).join('');
    stage.querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>{b.dataset.q==='r'?r++:e++;ciz();});if(ka<=N&&kb<=N)ktBit(s,true,`${r} kez geçirmek, ${e} kez aktarmaya bedel`,'Geçirme her seferinde komşuların yaklaşık yarısını ayırır. Aktarma ise yalnız desteyi böldüğün birkaç yeri.');else bar({main:{l:'İkisini de 3 ya da altına indir',dis:true,on:()=>{}}});};
  s._auto=()=>{while(komsu(ksDeste('r',r,4))>N)r++;while(komsu(ksDeste('e',e,4))>N)e++;ciz();};ciz();};
