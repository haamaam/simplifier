/* ── Çizim: how to hold the pencil, which joint draws, where the paper stands ──
     ACT.rztutus {mod yaz|ciz}  side view: hand, pencil, how far from the point the fingers sit
     ACT.rzcizgi2 {mod}         the line each grip leaves
     ACT.rzegim  {mod yatik|dik} eye, paper and lines of sight, and the circle you end up with
     rzkol  {h,b,tur:[{b,e,ex}]} arm from above; tap a joint, see how long a line it draws; then choose the joint for a job
   bot: s._auto() */
const RZTEN='#e2ad88',RZTENK='#a86f4c';
function rzParmak(x,p,w){x.lineCap='round';x.lineJoin='round';for(const [r,k] of [[RZTENK,w+3],[RZTEN,w]]){x.strokeStyle=r;x.lineWidth=k;x.beginPath();p.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.stroke();}}
ACT.rztutus=(x,a)=>{const yz=a.mod==='yaz',an=(yz?-57:-27)*Math.PI/180,c=Math.cos(an),s=Math.sin(an),U=[-120,82],L=235,P=d=>[U[0]+c*d,U[1]+s*d];
  aR(x,-215,82,430,9,2,'#fffdf7');x.strokeStyle='#c9bda6';x.lineWidth=2;x.strokeRect(-215,82,430,9);aR(x,-240,91,480,34,0,'#b98a5c');
  const t=yz?46:118,k=yz?1:.9,G=P(t),n=[-s,c];/* n points to the hand side (down right) */
  const W=yz?[78,58]:[120,20],E=yz?[238,72]:[238,40];rzParmak(x,[W,E],44*k);
  /* middle finger and palm go under the pencil */
  rzParmak(x,[[W[0]-8,W[1]-4],[(G[0]+W[0])/2+6,(G[1]+W[1])/2+16],[G[0]+n[0]*7,G[1]+n[1]*7]],17*k);
  const B=P(14),D=P(L);aL(x,'#b57a1c',13,[B,D]);aL(x,'#f0b63c',9,[B,D]);aP(x,'#e9cfa2',[[U[0],U[1]],[B[0]+n[0]*6,B[1]+n[1]*6],[B[0]-n[0]*6,B[1]-n[1]*6]]);aE(x,'#2a2826',U[0]+c*2,U[1]+s*2,2.6);aL(x,'#d06a5a',12,[P(L-14),P(L)]);
  rzParmak(x,[[W[0]-2,W[1]-20],[(G[0]+W[0])/2+14,Math.min(G[1],W[1])-26],[G[0]+c*6-n[0]*4,G[1]+s*6-n[1]*4]],17*k);
  rzParmak(x,[[W[0]-14,W[1]-8],[(G[0]+W[0])/2+10,(G[1]+W[1])/2-4],[G[0]+c*18+n[0]*2,G[1]+s*18+n[1]*2]],19*k);
  /* distance from the point */
  const q=-24,A1=P(0),A2=P(t),m=[A1[0]-n[0]*-q*-1,0];const o=[-n[0]*24,-n[1]*24],p1=[A1[0]+o[0],A1[1]+o[1]],p2=[A2[0]+o[0],A2[1]+o[1]];aL(x,'#c8372d',2.5,[p1,p2]);for(const z of [p1,p2])aL(x,'#c8372d',2.5,[[z[0]-n[0]*7,z[1]-n[1]*7],[z[0]+n[0]*7,z[1]+n[1]*7]]);
  const mx=(p1[0]+p2[0])/2-n[0]*24-(yz?20:0),my=(p1[1]+p2[1])/2-n[1]*18;aT(x,yz?'3 cm':'8 cm',mx,my,20,'#c8372d');};
ACT.rzcizgi2=(x,a)=>{aR(x,-190,-105,380,210,4,'#fffdf7');x.strokeStyle='#c9bda6';x.lineWidth=2;x.strokeRect(-190,-105,380,210);x.lineCap='round';
  x.strokeStyle='#4a4644';x.lineWidth=5;x.beginPath();x.moveTo(-150,-18);x.quadraticCurveTo(-60,-88,20,-34);x.stroke();x.beginPath();x.moveTo(26,-40);x.quadraticCurveTo(90,-78,150,-28);x.stroke();aT(x,'uçtan tutuş: yay, kesik',0,-82,17,'#6a635c');
  x.strokeStyle='#8a8480';x.lineWidth=4;x.beginPath();x.moveTo(-150,58);x.quadraticCurveTo(0,54,150,57);x.stroke();aT(x,'geriden tutuş: tek hareket',0,30,17,'#6a635c');};
ACT.rzegim=(x,a)=>{const y=a.mod==='yatik';aR(x,-200,96,300,12,2,'#b98a5c');for(const X of [-185,80])aR(x,X,108,9,26,0,'#946a42');
  const e=[70,-84],p=y?[[-170,92],[40,92]]:[[-112,-42],[8,90]];
  if(!y){aP(x,'#7d9a6a',[[-52,96],[0,96],[-52,26]]);aT(x,'kitap',-34,80,13,'#fff');}
  aL(x,'#c9bda6',9,p);aL(x,'#fffdf7',6,p);
  x.setLineDash([6,6]);for(const q of p)aL(x,'#2457d6',2,[e,q]);x.setLineDash([]);
  aE(x,'#fff',e[0],e[1],17,11);x.strokeStyle='#2a2826';x.lineWidth=2.5;x.beginPath();x.ellipse(e[0],e[1],17,11,0,0,7);x.stroke();aE(x,'#5a3d26',e[0]-6,e[1]+3,6);aT(x,'göz',e[0]+38,e[1],17,'#4a4644');
  aT(x,y?'uzak uç küçük görünür':'iki uç gözüne eşit uzakta',-50,-118,17,'#2457d6');
  /* what you drew, seen straight on */
  aR(x,128,-30,84,100,3,'#fffdf7');x.strokeStyle='#c9bda6';x.lineWidth=2;x.strokeRect(128,-30,84,100);x.strokeStyle=y?'#c8372d':'#2f8a4a';x.lineWidth=4;x.beginPath();x.ellipse(170,20,24,y?39:24,0,0,7);x.stroke();aT(x,'çizdiğin daire',170,88,14,'#4a4644');};
const RZE={parmak:['Parmak',14,'4 cm'],bilek:['Bilek',22,'12 cm'],dirsek:['Dirsek',18,'30 cm'],omuz:['Omuz',24,'50 cm']};
R.rzkol=s=>{const J={omuz:[262,300],dirsek:[345,214],bilek:[256,138],parmak:[226,113]},P0=[204,90],ad=Object.keys(RZE),goz=new Set();let sec=null,t0=0,tur=-1,bit=false;
  stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2><p class="lead" id="rkb">${fmt(s.b)}</p><svg class="rzk" viewBox="0 0 440 340" id="rks" role="img" aria-label="Kolun üstten görünüşü"></svg><div class="rzkb">${ad.map(k=>`<button data-k="${k}"><b>${RZE[k][0]}</b><small>&nbsp;</small></button>`).join('')}</div><p class="rzkt" id="rkt" aria-live="polite"></p>`;
  const don=(p,o,a)=>{const c=Math.cos(a),q=Math.sin(a),x=p[0]-o[0],y=p[1]-o[1];return[o[0]+x*c-y*q,o[1]+x*q+y*c];},f=p=>p.map(v=>v.toFixed(1)).join(',');
  const yay=(k,a1,a2)=>{const L=[];for(let i=0;i<=24;i++)L.push(f(don(P0,J[k],a1+(a2-a1)*i/24)));return L.join(' ');};
  const RN={parmak:'#c8372d',bilek:'#d98a1e',dirsek:'#2f8a4a',omuz:'#2457d6'};
  const ciz=()=>{const n=performance.now()-t0,D=sec?RZE[sec][1]*Math.PI/180:0,az=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,a=!sec?0:az?D*.6:-D*Math.cos(n/900*Math.PI),ix=ad.indexOf(sec),g=k=>{const i=ad.indexOf(k);return sec&&i<ix?don(J[k],J[sec],a):J[k];},S=J.omuz,E=g('dirsek'),W=g('bilek'),K=g('parmak'),P=sec?don(P0,J[sec],a):P0;
    let h='<rect x="0" y="0" width="440" height="340" rx="14" fill="#cfa577"/><rect x="66" y="22" width="250" height="176" rx="3" fill="#fffdf7" stroke="#b9ad97" stroke-width="2"/>';
    for(const k of ad)if(goz.has(k)||k===sec){const q=RZE[k][1]*Math.PI/180;h+=`<polyline points="${yay(k,-q,q)}" fill="none" stroke="${RN[k]}" stroke-width="${k===sec?5:2.5}" stroke-linecap="round" opacity="${k===sec?1:.45}"/>`;}
    h+=`<ellipse cx="196" cy="342" rx="92" ry="42" fill="#5a7aa0"/><circle cx="196" cy="322" r="30" fill="#4a3426"/>`;
    const kol=(A,B,w,r)=>`<line x1="${A[0].toFixed(1)}" y1="${A[1].toFixed(1)}" x2="${B[0].toFixed(1)}" y2="${B[1].toFixed(1)}" stroke="${r}" stroke-width="${w}" stroke-linecap="round"/>`;
    h+=kol(S,E,42,'#5a7aa0')+kol(E,W,31,RZTEN)+kol(W,K,28,RZTEN)+kol(K,[(K[0]+P[0])/2+3,(K[1]+P[1])/2+3],12,RZTEN);const u=[K[0]-P[0],K[1]-P[1]],m=Math.hypot(...u)||1;h+=kol(P,[P[0]+u[0]/m*72+10,P[1]+u[1]/m*72-22],7,'#f0b63c')+`<circle cx="${P[0].toFixed(1)}" cy="${P[1].toFixed(1)}" r="3.5" fill="#1d1d22"/>`;
    const Y={omuz:S,dirsek:E,bilek:W,parmak:K};for(const k of ad)h+=`<circle cx="${Y[k][0].toFixed(1)}" cy="${Y[k][1].toFixed(1)}" r="${k===sec?11:6}" fill="${k===sec?RN[k]:'#fffdf7'}" stroke="#1d1d22" stroke-width="2"/>`;
    $('rks').innerHTML=h;};
  const M={parmak:'Yalnız parmakların oynuyor. **4 santim** kadar: harf, göz kapağı, kirpik.',bilek:'Kol masada duruyor, el dönüyor. **12 santim** kadar; çizgi hep yay olur.',dirsek:'Ön kolun bir sarkaç gibi. **30 santim** kadar: bir şişe, bir kafa.',omuz:'Bütün kol bir parça gibi gidiyor. **50 santim** kadar: sayfa boyu, düze en yakın çizgi.'};
  const boya=()=>stage.querySelectorAll('.rzkb button').forEach(b=>{const k=b.dataset.k;b.setAttribute('aria-pressed',k===sec);b.style.setProperty('--c',RN[k]);b.querySelector('small').textContent=goz.has(k)?RZE[k][2]:'dokun';});
  const kur=()=>{const r=4-goz.size;bar({main:r?{l:goz.size?`${r} eklem daha dene`:'Bir ekleme dokun',dis:true,on:()=>{}}:{l:s.tur?'Şimdi sen seç':'Devam',on:s.tur?sor:son}});};
  const son=()=>{cur.done++;cur.xp+=15;upd();next();};
  const sor=()=>{tur=tur<0?0:tur;sec=null;$('rkb').innerHTML=`<span class="kicker">${tur+1} / ${s.tur.length}</span><br>${fmt(s.tur[tur].b)}`;$('rkt').textContent='';boya();stage.scrollTop=0;bar({main:{l:'Eklemi seç',dis:true,on:()=>{}}});};
  const bak=()=>{const q=s.tur[tur],ok=q.e.includes(sec);bit=true;cur.tot++;if(ok)cur.ok++;hit(ok);upd();bar({fb:{ok,t:ok?'Evet':'Bu işe uymaz',x:fmt(q.ex)},main:{l:tur<s.tur.length-1?'Sıradaki':'Devam',on:()=>{bit=false;if(tur<s.tur.length-1){tur++;sor();}else son();}}});};
  const dok=k=>{if(bit)return;sec=k;t0=performance.now();if(tur<0){goz.add(k);$('rkt').innerHTML=fmt(M[k]);kur();}else{$('rkt').textContent='';bar({main:{l:`${RZE[k][0]} ile`,on:bak}});}boya();};
  stage.querySelectorAll('.rzkb button').forEach(b=>b.onclick=()=>dok(b.dataset.k));const lp=()=>{if(!$('rks'))return;ciz();requestAnimationFrame(lp);};lp();boya();kur();
  s._auto=()=>{ad.forEach(dok);if(s.tur){sor();while(tur<s.tur.length){dok(s.tur[tur].e[0]);bak();if(tur===s.tur.length-1)break;bit=false;tur++;sor();}}};s._dok=dok;s._sor=sor;};
