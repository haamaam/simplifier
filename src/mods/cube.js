/* ── Rubik cube ────────────────────────────────────────────────────────────
     cube  a 3×3 cube drawn from two sides (top-front-right and bottom-back-left), turned with
           move buttons. s.setup moves are applied to a solved cube to make the start; the step
           is done when s.goal holds (see rkGoal) after at least s.min moves. s.sol is a solution
           (used by the bot and checked by validate); s.algo shows an algorithm as chips;
           s.hint is text for the hint button. Moves: U D L R F B (', 2) and x y z turn the cube.
     bot: tap the buttons of s.sol in order.                                                 */
/*RKCORE*/
const RKF=[[[0,1,0],'Y'],[[0,-1,0],'W'],[[0,0,1],'G'],[[0,0,-1],'B'],[[1,0,0],'O'],[[-1,0,0],'R']];
function rkNew(){const S=[];for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)for(let z=-1;z<=1;z++){const p=[x,y,z];for(const [n,c] of RKF){const a=n.findIndex(v=>v);if(p[a]===n[a])S.push({p:[...p],n:[...n],c});}}return S;}
const RKM={U:[1,1,1],D:[1,-1,-1],R:[0,1,1],L:[0,-1,-1],F:[2,1,1],B:[2,-1,-1],x:[0,0,1],y:[1,0,1],z:[2,0,1]};
function rkRot(v,a){const [x,y,z]=v;return a===0?[x,z,-y]:a===1?[-z,y,x]:[y,-x,z];}
function rkParse(str){return(str||'').trim().split(/\s+/).filter(Boolean).map(t=>{const m=/^([UDRLFBxyz])(2|'|’)?$/.exec(t);if(!m)throw new Error('hamle anlaşılmadı: '+t);return{f:m[1],q:m[2]==='2'?2:m[2]?3:1,t:m[1]+(m[2]==='2'?'2':m[2]?"'":'')};});}
function rkTurn(S,mv){const [a,l,s]=RKM[mv.f];let k=((s*mv.q)%4+4)%4;for(const st of S){if(l&&st.p[a]!==l)continue;for(let i=0;i<k;i++){st.p=rkRot(st.p,a);st.n=rkRot(st.n,a);}}}
function rkDo(S,str){for(const mv of rkParse(str))rkTurn(S,mv);return S;}
function rkInv(str){return rkParse(str).reverse().map(m=>m.f+(m.q===2?'2':m.q===1?"'":'')).join(' ');}
const rkK=v=>v.join(',');
function rkGoal(S,g){const ctr={};for(const st of S)if(st.p.filter(v=>v).length===1)ctr[rkK(st.n)]=st.c;
  const pc={};for(const st of S){const k=rkK(st.p);(pc[k]=pc[k]||[]).push(st);}const P=Object.values(pc).filter(a=>a.length>1);
  const ok=a=>a.every(st=>ctr[rkK(st.n)]===st.c),has=(a,c)=>a.some(st=>st.c===c),E=P.filter(a=>a.length===2),C=P.filter(a=>a.length===3);
  const set=a=>a.map(st=>st.c).sort().join('');
  const cross=()=>E.filter(a=>has(a,'W')).every(ok),f1=()=>cross()&&C.filter(a=>has(a,'W')).every(ok),f2=()=>f1()&&E.filter(a=>!has(a,'W')&&!has(a,'Y')).every(ok);
  const yedge=()=>f2()&&E.filter(a=>has(a,'Y')).every(ok);
  if(g.startsWith('piece:'))return P.filter(a=>set(a)===g.slice(6).split('').sort().join('')).every(ok);
  switch(g){case 'cross':return cross();case 'f1':return f1();case 'f2':return f2();
    case 'ycross':return f2()&&E.filter(a=>has(a,'Y')).every(a=>ctr[rkK(a.find(st=>st.c==='Y').n)]==='Y');
    case 'yedges':return yedge();
    case 'ycornpos':return yedge()&&C.filter(a=>has(a,'Y')).every(a=>a.map(st=>ctr[rkK(st.n)]).sort().join('')===set(a));
    case 'solved':return P.every(ok);}
  throw new Error('hedef bilinmiyor: '+g);}
/*RKCORE-END*/
let RKSID=0;
const RKC={W:'#f4f4f0',Y:'#ffd23f',G:'#19a356',B:'#1f6fd1',O:'#ff8a1f',R:'#d8282b'};
const RKG={cross:'Beyaz artıyı tamamla: dört beyaz kenar altta, yan renkleri kendi merkezleriyle aynı',f1:'Alt katmanı tamamla: beyaz yüz ve yanlardaki ilk sıra',f2:'İlk iki katmanı tamamla',ycross:'Üstte sarı artı yap',yedges:'Sarı kenarları yerine oturt: yan renkler merkezlerle aynı',ycornpos:'Sarı köşeleri doğru yerlerine götür (dönük olabilirler)',solved:'Küpü çöz'};
function rkSvg(S,view,size){const T=view?(v=>[-v[1],-v[0],-v[2]]):(v=>v);const pr=v=>[(v[0]-v[2])*0.866,(-v[1]+(v[0]+v[2])*0.5)];
  let o='';const face=(n)=>{const a=n.findIndex(v=>v),u=[0,1,2].filter(i=>i!==a);const q=[[-1.5,-1.5],[1.5,-1.5],[1.5,1.5],[-1.5,1.5]].map(([s,t])=>{const v=[0,0,0];v[a]=1.5*n[a];v[u[0]]=s;v[u[1]]=t;return pr(v);});return q;};
  for(const n of [[1,0,0],[0,1,0],[0,0,1]])o+=`<polygon class="rkbg" points="${face(n).map(p=>p.map(x=>x.toFixed(2)).join(',')).join(' ')}"/>`;
  for(const st of S){const n=T(st.n);if(n[0]+n[1]+n[2]!==1)continue;const p=T(st.p),a=n.findIndex(v=>v),u=[0,1,2].filter(i=>i!==a);
    const c=p.map((v,i)=>v+n[i]*0.5);const q=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([s,t])=>{const v=[...c];v[u[0]]+=s*0.43;v[u[1]]+=t*0.43;return pr(v);});
    o+=`<polygon fill="${RKC[st.c]}" class="rkst" points="${q.map(p=>p.map(x=>x.toFixed(2)).join(',')).join(' ')}"/>`;}
  const lab=view?[['D',[2.95,1.9]],['L',[0,-3.15]],['B',[-2.95,1.9]]]:[['R',[2.95,1.9]],['U',[0,-3.15]],['F',[-2.95,1.9]]];
  o+=lab.map(([t,[x,y]])=>`<text x="${x}" y="${y}" class="rkfl">${t}</text>`).join('');
  return `<svg viewBox="-3.3 -3.55 6.6 6.9" style="width:${size}px">${o}</svg>`;}
R.cube=function(s){const id=++RKSID,goal=s.goal||'solved',min=s.min||0;let S=rkDo(rkNew(),s.setup||''),hist=[],won=false,showA=!s.algo_hide&&!!s.algo;
  const pad=['R','L','U','D','F','B','y'].map(f=>[f,f+"'"]);
  stage.innerHTML=`<h2>${esc(s.q||'Küpü çevir')}</h2><p class="lead">${fmt(s.b||RKG[goal]||'')}</p>
    <div class="rkv"><div class="rkm" id="rkm"></div><div class="rks"><div id="rks"></div><small>Alttan, arkadan</small></div></div>
    <div class="rkinfo"><span id="rkn">Hamle: 0</span>${s.algo?`<span class="rkal" id="rkal">${showA?rkParse(s.algo).map(m=>`<b>${m.t}</b>`).join(' '):'<button class="rkh" id="rkah">Algoritmayı göster</button>'}</span>`:''}</div>
    <div class="rkpad">${pad.map(([a,b])=>`<button class="rkb" data-m="${a}">${a}</button>`).join('')}${pad.map(([a,b])=>`<button class="rkb pr" data-m="${b}">${b}</button>`).join('')}</div>
    <div class="rkx"><button class="btn ghost" id="rku">↶ Geri al</button><button class="btn ghost" id="rkr">Baştan</button>${s.hint?'<button class="btn ghost" id="rkhi">İpucu</button>':''}</div><p class="hfcue" id="rkhint"></p>`;
  const draw=()=>{$('rkm').innerHTML=rkSvg(S,0,230);$('rks').innerHTML=rkSvg(S,1,110);$('rkn').textContent=`Hamle: ${hist.length}${min?` / en az ${min}`:''}`;};
  const check=()=>{if(won||hist.length<min||!rkGoal(S,goal))return;won=true;cur.tot++;cur.ok++;cur.done++;cur.xp+=20;hit(true);upd();
    stage.querySelectorAll('.rkb').forEach(b=>b.disabled=true);bar({fb:{ok:true,t:`Oldu! ${hist.length} hamle`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  const mv=t=>{if(won)return;rkDo(S,t);hist.push(t);draw();if(SOUND&&A())tok();check();};
  stage.querySelectorAll('.rkb').forEach(b=>b.onclick=()=>{if(RKSID!==id)return;mv(b.dataset.m);});
  $('rku').onclick=()=>{if(won||!hist.length)return;rkDo(S,rkInv(hist.pop()));draw();};
  $('rkr').onclick=()=>{if(won)return;S=rkDo(rkNew(),s.setup||'');hist=[];draw();};
  if($('rkah'))$('rkah').onclick=()=>{$('rkal').innerHTML=rkParse(s.algo).map(m=>`<b>${m.t}</b>`).join(' ');};
  if($('rkhi'))$('rkhi').onclick=()=>{$('rkhint').innerHTML=fmt(s.hint);};
  draw();bar({main:{l:'Hamle yap',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};

HERO.cube={html:()=>{const S=rkDo(rkNew(),"R U R' F2 U'");return`<div class="hrk">${rkSvg(S,0,150)}</div>`;},bind:()=>{}};
/* info-card figure: s.setup applied to a solved cube; s.both adds the bottom-back view; s.algo shows chips */
W.kfig={top:true,html:s=>{const S=rkDo(rkNew(),s.setup||'');return `<div class="kfig"><div class="rkv"><div class="rkm">${rkSvg(S,0,150)}</div>${s.both?`<div class="rks">${rkSvg(S,1,86)}<small>Alttan, arkadan</small></div>`:''}</div>${s.algo?`<div class="rkal">${rkParse(s.algo).map(m=>`<b>${m.t}</b>`).join(' ')}</div>`:''}</div>`;},bind:()=>{}};
