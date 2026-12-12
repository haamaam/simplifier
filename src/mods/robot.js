/* ── robot programming ─────────────────────────────────────────────────────
     robot  a grid world (s.map rows: '#' wall, '.' floor, 'S' start, 'G' goal, '*' star to
            pick up). s.dir start heading N|E|S|W. The learner builds a program from blocks
            (s.cmds: F L R rep until if) and runs it; done when the robot ends on G with every
            star collected. s.max caps the block count (forces loops). s.prog preloads a
            (buggy) program to fix. s.sol a solution, checked by validate.
     Program nodes: {k:'F'|'L'|'R'} {k:'rep',n,b:[]} {k:'until',b:[]} {k:'if',c:'wall'|'rfree'|'lfree',a:[],e:[]}
     bot: s._set(prog) then #rbrun with s._fast.                                        */
/*RBCORE*/
const RBD=[[0,-1],[1,0],[0,1],[-1,0]];
function rbWorld(map,dir){let sx=0,sy=0,gx=0,gy=0,stars=[];map.forEach((r,y)=>[...r].forEach((c,x)=>{if(c==='S'){sx=x;sy=y;}if(c==='G'){gx=x;gy=y;}if(c==='*')stars.push(x+','+y);}));
  return{map,sx,sy,gx,gy,stars,d:'NESW'.indexOf(dir||'E')};}
const rbWall=(W,x,y)=>y<0||y>=W.map.length||x<0||x>=W.map[y].length||W.map[y][x]==='#';
function rbCount(P){return P.reduce((a,n)=>a+1+(n.b?rbCount(n.b):0)+(n.a?rbCount(n.a):0)+(n.e?rbCount(n.e):0),0);}
function rbRun(W,P,lim){lim=lim||400;let x=W.sx,y=W.sy,d=W.d;const got=new Set(),tr=[{x,y,d,id:null}];let fail=null,steps=0,done=false;
  const atG=()=>x===W.gx&&y===W.gy;
  const cond=c=>{const f=(dd)=>rbWall(W,x+RBD[dd][0],y+RBD[dd][1]);return c==='wall'?f(d):c==='rfree'?!f((d+1)%4):!f((d+3)%4);};
  const ex=L=>{for(const n of L){if(fail||done)return;
    if(++steps>lim){fail='loop';return;}
    if(n.k==='F'){const nx=x+RBD[d][0],ny=y+RBD[d][1];if(rbWall(W,nx,ny)){fail='wall';tr.push({x,y,d,id:n._id,bump:1});return;}x=nx;y=ny;if(W.map[y][x]==='*')got.add(x+','+y);tr.push({x,y,d,id:n._id});}
    else if(n.k==='L'||n.k==='R'){d=(d+(n.k==='R'?1:3))%4;tr.push({x,y,d,id:n._id});}
    else if(n.k==='rep'){for(let i=0;i<n.n&&!fail&&!done;i++)ex(n.b);}
    else if(n.k==='until'){let g=0;while(!atG()&&!fail){if(++g>200){fail='loop';return;}const s0=steps;ex(n.b);if(steps===s0){fail='loop';return;}}}
    else if(n.k==='if'){ex(cond(n.c)?n.a:(n.e||[]));}}};
  ex(P);const left=W.stars.filter(s=>!got.has(s)).length;
  const ok=!fail&&atG()&&!left;return{ok,fail:fail||(ok?null:!atG()?'notgoal':'stars'),left,tr};}
/*RBCORE-END*/
let RBSID=0;
const RBN={F:'⬆ İleri',L:'↶ Sola dön',R:'↷ Sağa dön',rep:'🔁 Tekrarla',until:'⟳ Hedefe kadar tekrarla',if:'❓ Eğer'};
const RBC={wall:'önü duvarsa',rfree:'sağı boşsa',lfree:'solu boşsa'};
const RBF={wall:'Robot duvara çarptı.',loop:'Robot durmadan dönüyor: döngü hiç bitmiyor.',notgoal:'Program bitti ama robot hedefte değil.',stars:'Hedefe vardın ama yıldızların hepsini toplamadın.'};
R.robot=function(s){const id=++RBSID,W=rbWorld(s.map,s.dir),cmds=s.cmds||['F','L','R'];const cl=P=>JSON.parse(JSON.stringify(P||[]));
  let prog=cl(s.prog),cursor=prog,running=false,tries=0,won=false,uid=0;
  const H=s.map.length,Wd=Math.max(...s.map.map(r=>r.length)),cs=Math.min(40,Math.floor(300/Wd));
  stage.innerHTML=`<h2>${esc(s.q||'Robotu hedefe götür')}</h2><p class="lead">${fmt(s.b||'Bloklarla bir program yaz ve çalıştır.')}</p>
    <svg viewBox="0 0 ${Wd*cs} ${H*cs}" class="rbmap" style="max-width:${Wd*cs}px">${s.map.map((r,y)=>[...r].map((c,x)=>`<rect x="${x*cs}" y="${y*cs}" width="${cs}" height="${cs}" class="rbc ${c==='#'?'w':''}"/>${c==='G'?`<text x="${x*cs+cs/2}" y="${y*cs+cs*0.7}" class="rbi" style="font-size:${cs*0.6}px">🏁</text>`:c==='*'?`<text x="${x*cs+cs/2}" y="${y*cs+cs*0.7}" class="rbi rbst" data-s="${x},${y}" style="font-size:${cs*0.55}px">⭐</text>`:''}`).join('')).join('')}
    <g id="rbbot"><circle r="${cs*0.36}" class="rbb"/><path d="M0 ${-cs*0.3} L${cs*0.17} ${-cs*0.05} L${-cs*0.17} ${-cs*0.05}Z" class="rbn"/></g></svg>
    <div class="rbpal">${cmds.map(k=>`<button class="rbadd" data-k="${k}">${RBN[k]}</button>`).join('')}</div>
    <div class="rbprog" id="rbprog"></div>
    <div class="rbbar"><span id="rbcnt"></span><button class="btn ghost" id="rbclr">Temizle</button><button class="btn" id="rbrun">▶ Çalıştır</button></div><p class="hfcue" id="rbmsg"></p>`;
  const put=(x,y,d,bump)=>{const g=$('rbbot');if(!g)return;const bx=bump?RBD[d][0]*cs*0.25:0,by=bump?RBD[d][1]*cs*0.25:0;g.setAttribute('transform',`translate(${x*cs+cs/2+bx},${y*cs+cs/2+by}) rotate(${d*90})`);};
  const stars=got=>stage.querySelectorAll('.rbst').forEach(e=>e.style.opacity=got&&got.has(e.dataset.s)?'.15':'1');
  const slot=(L)=>`<button class="rbslot ${L===cursor?'on':''}" data-slot="1">＋ ${L===cursor?'buraya ekleniyor':'buraya ekle'}</button>`;
  const slots=[];
  const view=L=>{slots.push(L);const si=slots.length-1;return `<div class="rbl">${L.map(n=>{n._id=++uid;const x=`<button class="rbdel" data-del="${n._id}" aria-label="sil">✕</button>`;
      if(n.k==='rep')return `<div class="rbk rbct" data-id="${n._id}"><div class="rbh">🔁 Tekrarla <button class="rbn2" data-n="${n._id}">${n.n} kez</button>${x}</div>${view(n.b)}</div>`;
      if(n.k==='until')return `<div class="rbk rbct" data-id="${n._id}"><div class="rbh">⟳ Hedefe varana kadar tekrarla ${x}</div>${view(n.b)}</div>`;
      if(n.k==='if')return `<div class="rbk rbct" data-id="${n._id}"><div class="rbh">❓ Eğer <button class="rbn2" data-c="${n._id}">${RBC[n.c]}</button>${x}</div>${view(n.a)}<div class="rbh rbel">değilse</div>${view(n.e)}</div>`;
      return `<div class="rbk" data-id="${n._id}">${RBN[n.k]}${x}</div>`;}).join('')}${slot(L).replace('data-slot="1"',`data-slot="${si}"`)}</div>`;};
  const find=(L,i)=>{for(const n of L){if(n._id===i)return[L,n];for(const c of [n.b,n.a,n.e])if(c){const r=find(c,i);if(r)return r;}}return null;};
  const has=(L,T)=>L===T||L.some(n=>[n.b,n.a,n.e].some(c=>c&&has(c,T)));
  const draw=()=>{slots.length=0;uid=0;$('rbprog').innerHTML=prog.length||cursor!==prog?view(prog):`<p class="rbempty">Program boş. Yukarıdaki bloklara dokun.</p>${slot(prog).replace('data-slot="1"','data-slot="0"')}`;if(!prog.length&&cursor===prog)slots.push(prog);
    const n=rbCount(prog);$('rbcnt').textContent=`Blok: ${n}${s.max?` / en fazla ${s.max}`:''}`;$('rbcnt').className=s.max&&n>s.max?'rbover':'';
    $('rbprog').querySelectorAll('[data-slot]').forEach(b=>b.onclick=()=>{cursor=slots[+b.dataset.slot];draw();});
    $('rbprog').querySelectorAll('[data-del]').forEach(b=>b.onclick=()=>{if(running)return;const r=find(prog,+b.dataset.del);if(!r)return;const [L,nd]=r;if([nd.b,nd.a,nd.e].some(c=>c&&has(c,cursor)))cursor=L;L.splice(L.indexOf(nd),1);reset();draw();});
    $('rbprog').querySelectorAll('[data-n]').forEach(b=>b.onclick=()=>{const r=find(prog,+b.dataset.n);if(r){r[1].n=r[1].n>=9?2:r[1].n+1;reset();draw();}});
    $('rbprog').querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{const r=find(prog,+b.dataset.c);if(r){const ks=Object.keys(RBC);r[1].c=ks[(ks.indexOf(r[1].c)+1)%ks.length];reset();draw();}});};
  const reset=()=>{put(W.sx,W.sy,W.d);stars(null);$('rbmsg').textContent='';stage.querySelectorAll('.rbk.run').forEach(e=>e.classList.remove('run'));};
  stage.querySelectorAll('.rbadd').forEach(b=>b.onclick=()=>{if(running||won||RBSID!==id)return;const k=b.dataset.k;
    const n=k==='rep'?{k,n:3,b:[]}:k==='until'?{k,b:[]}:k==='if'?{k,c:'wall',a:[],e:[]}:{k};cursor.push(n);if(n.b)cursor=n.b;else if(n.a)cursor=n.a;if(SOUND&&A())tok();reset();draw();});
  $('rbclr').onclick=()=>{if(running)return;prog=[];cursor=prog;reset();draw();};
  const finish=res=>{running=false;tries++;
    if(res.ok&&!(s.max&&rbCount(prog)>s.max)){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:tries===1?cheer():'Çalıştı',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();
    const why=res.ok?`Çalıştı, ama ${rbCount(prog)} blok kullandın. En fazla ${s.max} blokla yaz: tekrar eden kısmı bir döngüye koy.`:RBF[res.fail]+(res.fail==='stars'?` (${res.left} kaldı)`:'');
    $('rbmsg').textContent=why;bar({fb:{ok:false,t:'Henüz değil',x:esc(why)+(s.hint&&tries>=2?'<br>'+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Programı düzelt',on:()=>{reset();bar({main:{l:'Programı yaz, sonra Çalıştır',dis:true,on:()=>{}}});}}});};
  $('rbrun').onclick=()=>{if(running||won||!prog.length)return;draw();const res=rbRun(W,prog);running=true;reset();
    if(s._fast){const t=res.tr[res.tr.length-1];put(t.x,t.y,t.d,t.bump);finish(res);return;}
    let i=0;const got=new Set();const tick=()=>{if(RBSID!==id||!$('rbbot'))return;const t=res.tr[i];put(t.x,t.y,t.d,t.bump);if(s.map[t.y][t.x]==='*')got.add(t.x+','+t.y);stars(got);
      stage.querySelectorAll('.rbk.run').forEach(e=>e.classList.remove('run'));if(t.id){const e=stage.querySelector(`.rbk[data-id="${t.id}"]`);if(e)e.classList.add('run');}
      if(++i<res.tr.length)setTimeout(tick,res.tr.length>40?150:260);else setTimeout(()=>finish(res),250);};tick();};
  s._set=P=>{prog=cl(P);cursor=prog;reset();draw();};
  reset();draw();bar({main:{l:'Programı yaz, sonra Çalıştır',dis:true,on:()=>{}}});};

HERO.robot={html:()=>`<div class="hrb"><div class="hrbg">${'.....'.split('').map((_,i)=>`<i>${i===0?'🤖':i===4?'🏁':i===2?'⭐':''}</i>`).join('')}</div><div class="hrbp"><span>🔁 Tekrarla 4 kez</span><span class="in">⬆ İleri</span></div></div>`,bind:()=>{}};
