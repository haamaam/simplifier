/* ── tavla (backgammon) ────────────────────────────────────────────────────
     tavla  a board you play by tapping. The learner is the light side, moving from 24 down to 1,
            home in the bottom right; the dark side moves 1 → 24.
            s.pos {me:{point:count}, op:{point:count}, bm, bo} (bar me / op); checkers not on the
            board or bar are borne off. s.dice [a,b].
            s.mode 'play' (default): play the whole roll legally (both dice if possible, the larger
              if only one fits); pass when s.goal holds afterwards. Goals (array = all of them):
              hit[:n] · pt:N (two or more of yours on N) · n:N:K · enter · off:K · noblot ·
              shots:K (opponent hits you with at most K of 36 rolls) · max:N (nothing of yours above N).
              s.shots shows the opponent's hitting chances after the play; s.pip the pip counts.
            s.mode 'ask': the board and the options s.o (answer s.a).
            s.mode 'game': a full game against the computer from s.pos (default the start).
     bot: s._play(seq) plays [[from,to],…] (25 = bar, 0 = off); s._skip() ends a game.     */
/*TVCORE*/
function tvNew(o){const p=Array(25).fill(0);for(const k in o.me||{})p[+k]+=o.me[k];for(const k in o.op||{})p[+k]-=o.op[k];
  const S={p,bm:o.bm||0,bo:o.bo||0,om:0,oo:0};S.om=15-tvCnt(S,1);S.oo=15-tvCnt(S,-1);return S;}
function tvCnt(S,side){let n=side>0?S.bm:S.bo;for(let i=1;i<=24;i++)if(S.p[i]*side>0)n+=Math.abs(S.p[i]);return n;}
function tvCopy(S){return{p:[...S.p],bm:S.bm,bo:S.bo,om:S.om,oo:S.oo};}
function tvKey(S){return S.p.join(',')+'|'+S.bm+'|'+S.bo+'|'+S.om;}
function tvDice(d){return d[0]===d[1]?[d[0],d[0],d[0],d[0]]:[d[0],d[1]];}
function tvHome(S){if(S.bm)return false;for(let i=7;i<=24;i++)if(S.p[i]>0)return false;return true;}
function tvCan(S,f,d){if(f===25){if(!S.bm)return null;const t=25-d;return S.p[t]>=-1?t:null;}
  if(S.bm||S.p[f]<=0)return null;const t=f-d;if(t>=1)return S.p[t]>=-1?t:null;
  if(!tvHome(S))return null;if(t===0)return 0;for(let i=f+1;i<=6;i++)if(S.p[i]>0)return null;return 0;}
function tvMove(S,f,t){const N=tvCopy(S);if(f===25)N.bm--;else N.p[f]--;if(t===0)N.om++;else{if(N.p[t]===-1){N.p[t]=0;N.bo++;}N.p[t]++;}return N;}
function tvFlip(S){const p=Array(25).fill(0);for(let i=1;i<=24;i++)p[i]=-S.p[25-i];return{p,bm:S.bo,bo:S.bm,om:S.oo,oo:S.om};}
function tvMax(S,left,M){if(!left.length)return 0;const k=tvKey(S)+'#'+left.join('');if(M&&M.has(k))return M.get(k);let best=0;const tried=new Set();
  out:for(let j=0;j<left.length;j++){const d=left[j];if(tried.has(d))continue;tried.add(d);
    for(let f=25;f>=1;f--){const t=tvCan(S,f,d);if(t==null)continue;const v=1+tvMax(tvMove(S,f,t),left.filter((_,i)=>i!==j),M);if(v>best)best=v;if(best===left.length)break out;}}
  if(M)M.set(k,best);return best;}
/* legal next moves [from,to,die] when `need` more dice must still be used; hi: only one die fits in the whole roll */
function tvLegal(S,left,need,M,hi){const out=[],tried=new Set();
  for(let j=0;j<left.length;j++){const d=left[j];if(tried.has(d))continue;tried.add(d);
    for(let f=25;f>=1;f--){const t=tvCan(S,f,d);if(t==null)continue;if(1+tvMax(tvMove(S,f,t),left.filter((_,i)=>i!==j),M)===need)out.push([f,t,d]);}}
  if(hi&&need===1&&left.length===2&&left[0]!==left[1]){const h=Math.max(...left);if(out.some(m=>m[2]===h))return out.filter(m=>m[2]===h);}
  return out;}
/* every distinct result of a roll: Map key → {S, seq} */
function tvFinals(S,dice){const L0=tvDice(dice),M=new Map(),need0=tvMax(S,L0,M),out=new Map(),seen=new Set();
  const go=(st,left,need,seq)=>{const k=tvKey(st)+'#'+left.join('');if(seen.has(k))return;seen.add(k);
    if(!need){const kk=tvKey(st);if(!out.has(kk))out.set(kk,{S:st,seq});return;}
    for(const [f,t,d] of tvLegal(st,left,need,M,need0===1)){const i=left.indexOf(d);go(tvMove(st,f,t),left.filter((_,j)=>j!==i),need-1,[...seq,[f,t]]);}};
  go(S,L0,need0,[]);return out;}
/* rolls out of 36 with which the opponent can hit one of your checkers */
function tvShots(S){const F=tvFlip(S);let n=0;
  for(let a=1;a<=6;a++)for(let b=a;b<=6;b++){for(const {S:G} of tvFinals(F,[a,b]).values())if(G.bo>F.bo){n+=a===b?1:2;break;}}return n;}
function tvPip(S,side){let n=0;for(let i=1;i<=24;i++){if(side>0&&S.p[i]>0)n+=S.p[i]*i;if(side<0&&S.p[i]<0)n+=-S.p[i]*(25-i);}return n+25*(side>0?S.bm:S.bo);}
function tvGoal(S0,S1,g){return(Array.isArray(g)?g:[g]).every(x=>{const [k,a,b]=String(x).split(':');
  if(k==='hit')return S1.bo-S0.bo>=(+a||1);if(k==='pt')return S1.p[+a]>=2;if(k==='n')return S1.p[+a]>=+b;
  if(k==='enter')return S1.bm===0;if(k==='off')return S1.om-S0.om>=+a;if(k==='noblot')return!S1.p.some((v,i)=>i&&v===1);
  if(k==='shots')return tvShots(S1)<=+a;if(k==='max'){if(S1.bm)return false;for(let i=24;i>+a;i--)if(S1.p[i]>0)return false;return true;}
  return false;});}
/* the computer's taste, seen from its own (flipped) side */
function tvEval(F,G){let v=12*(G.bo-F.bo)+4*(G.om-F.om)-0.03*tvPip(G,1);
  const opAt=j=>j>=1&&j<=24&&G.p[j]<0;
  for(let i=1;i<=24;i++){if(G.p[i]>=2)v+=i<=6?3:i<=11?1.5:0.5;
    if(G.p[i]===1){let near=G.bo&&i<=6,far=false;for(let j=1;j<i;j++)if(opAt(j)){if(i-j<=6)near=true;else if(i-j<=12)far=true;}
      v-=near?3+(i<=12?1:0):far?1:0;}}
  return v;}
/*TVCORE-END*/
let TVSID=0;
const tvX=i=>i>=19?170+(i-19)*24+12:i>=13?4+(i-13)*24+12:i>=7?4+(12-i)*24+12:170+(6-i)*24+12;
function tvSvg(S,o){o=o||{};const T=12,src=o.src||new Set(),dst=o.dst||[],lit=o.lit||new Set();
  let h=`<svg viewBox="0 0 340 274" class="tvb"><rect x="0" y="${T}" width="340" height="250" rx="6" fill="#5c3a21"/><rect x="4" y="${T+4}" width="144" height="242" fill="#d8b47c"/><rect x="170" y="${T+4}" width="144" height="242" fill="#d8b47c"/><rect x="316" y="${T+4}" width="21" height="242" rx="3" fill="#47301c"/>`;
  for(let i=1;i<=24;i++){const x=tvX(i),top=i>=13,col=i%2?'#9c3424':'#f3e7cc';const y0=top?T+4:T+246,y1=top?T+112:T+138;
    h+=`<path d="M${x-12} ${y0} L${x+12} ${y0} L${x} ${y1}Z" fill="${col}"${lit.has(i)?' stroke="#2f80ed" stroke-width="2"':''}/><text x="${x}" y="${top?9:272}" class="tvn">${i}</text>`;}
  const chk=(x,y,me,ring)=>`<circle cx="${x}" cy="${y}" r="10.5" fill="${me?'#fbf6ea':'#2a1f19'}" stroke="${ring?'#f2b705':me?'#7a6248':'#000'}" stroke-width="${ring?3:1.2}"/>`;
  for(let i=1;i<=24;i++){const v=S.p[i];if(!v)continue;const n=Math.abs(v),me=v>0,top=i>=13,x=tvX(i);
    for(let k=0;k<Math.min(n,5);k++){const y=top?T+15+k*21:T+235-k*21;h+=chk(x,y,me,me&&k===Math.min(n,5)-1&&(o.sel===i||src.has(i)&&o.sel==null));}
    if(n>5){const y=top?T+15+4*21:T+235-4*21;h+=`<text x="${x}" y="${y+4}" class="tvc ${me?'':'d'}">${n}</text>`;}}
  for(let k=0;k<Math.min(S.bm,3);k++)h+=chk(159,T+150+k*21,true,k===0&&(o.sel===25||src.has(25)));if(S.bm>3)h+=`<text x="159" y="${T+154}" class="tvc">${S.bm}</text>`;
  for(let k=0;k<Math.min(S.bo,3);k++)h+=chk(159,T+100-k*21,false,false);if(S.bo>3)h+=`<text x="159" y="${T+104}" class="tvc d">${S.bo}</text>`;
  for(let k=0;k<S.om;k++)h+=`<rect x="319" y="${T+240-k*7}" width="15" height="5.5" rx="1.5" fill="#fbf6ea"/>`;
  for(let k=0;k<S.oo;k++)h+=`<rect x="319" y="${T+6+k*7}" width="15" height="5.5" rx="1.5" fill="#2a1f19" stroke="#000" stroke-width=".6"/>`;
  for(const t of dst){if(t===0){h+=`<rect x="317" y="${T+130}" width="19" height="114" rx="3" fill="#27ae60" opacity=".45"/>`;continue;}
    const top=t>=13,n=S.p[t]>0?S.p[t]:0,k=Math.min(n,4),y=top?T+15+k*21:T+235-k*21;h+=`<circle cx="${tvX(t)}" cy="${y}" r="11" fill="none" stroke="#1e8449" stroke-width="3.5" stroke-dasharray="4 2.5"/>`;}
  if(o.tap){for(let i=1;i<=24;i++){const top=i>=13;h+=`<rect data-p="${i}" x="${tvX(i)-12}" y="${top?T:T+125}" width="24" height="125" fill="transparent"/>`;}
    h+=`<rect data-p="25" x="148" y="${T}" width="22" height="250" fill="transparent"/><rect data-p="0" x="314" y="${T}" width="26" height="250" fill="transparent"/>`;}
  return h+'</svg>';}
const TVPIPS={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
const tvDie=(v,used,dark)=>`<span class="tvdie${used?' used':''}${dark?' dk':''}">${[...Array(9)].map((_,i)=>`<i${TVPIPS[v].includes(i)?' class="on"':''}></i>`).join('')}</span>`;
function tvDiceHtml(all,left,dark){const l=[...left];return all.map(v=>{const k=l.indexOf(v);if(k>=0){l.splice(k,1);return tvDie(v,false,dark);}return tvDie(v,true,dark);}).join('');}
const tvFmtShots=n=>`Rakibin seni vurma ihtimali: <b>${n}/36</b> (yaklaşık %${Math.round(n/36*100)})`;
const tvPt=p=>p===25?'kırık pul':p===0?'dışarı':p;

R.tavla=function(s){const id=++TVSID,mode=s.mode||'play';
  if(mode==='game')return tvGame(s,id);
  const S0=tvNew(s.pos);
  if(mode==='ask'){const {o,a}=shuf(s);s._ans=s.o[s.a];
    const lit=new Set(s.lit||[]);
    choice(o,a,s.ex,`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="tvwrap">${s.dice?`<div class="tvtop"><div class="tvdice">${tvDiceHtml(tvDice(s.dice),tvDice(s.dice))}</div></div>`:''}${tvSvg(S0,{lit})}${s.pip?`<p class="tvpip">Senin pip sayın <b>${tvPip(S0,1)}</b> · rakibin <b>${tvPip(S0,-1)}</b></p>`:''}</div>`);return;}
  const all=tvDice(s.dice);let S=S0,left=[...all],M=new Map(),need0=tvMax(S0,all,M),need=need0,hist=[],sel=null,tries=0,won=false,done=false;
  stage.innerHTML=`<h2>${esc(s.q||'Tavla')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="tvwrap"><div class="tvtop"><div class="tvdice" id="tvd"></div><button class="tvu" id="tvu">Geri al</button></div><div id="tvbd"></div>${s.pip?`<p class="tvpip">Senin pip sayın <b>${tvPip(S0,1)}</b> · rakibin <b>${tvPip(S0,-1)}</b></p>`:''}<p class="hfcue" id="tvm"></p></div>`;
  const legal=()=>done||!need?[]:tvLegal(S,left,need,M,need0===1);
  const draw=()=>{const mv=legal(),src=new Set(mv.map(m=>m[0]));if(sel==null&&src.has(25))sel=25;
    const dst=sel==null?[]:[...new Set(mv.filter(m=>m[0]===sel).map(m=>m[1]))];
    $('tvd').innerHTML=tvDiceHtml(all,left);$('tvbd').innerHTML=tvSvg(S,{src,dst,sel,tap:1,lit:new Set(s.lit||[])});
    $('tvu').disabled=!hist.length||done;
    if(!done)$('tvm').textContent=sel==null?(need?'Oynamak istediğin pula dokun.':''):sel===25?'Kırık pulun önce girmeli: yeşil yerlerden birine dokun.':'Yeşil yerlerden birine dokun.';
    $('tvbd').querySelectorAll('[data-p]').forEach(r=>r.onclick=()=>tap(+r.dataset.p));};
  const tap=p=>{if(done||TVSID!==id)return;const mv=legal();
    if(sel!=null){const ms=mv.filter(m=>m[0]===sel&&m[1]===p).sort((x,y)=>x[2]-y[2]);if(ms.length){play(ms[0]);return;}}
    sel=mv.some(m=>m[0]===p)&&sel!==p?p:null;draw();};
  const play=m=>{hist.push({S,left,need});S=tvMove(S,m[0],m[1]);left=[...left];left.splice(left.indexOf(m[2]),1);need--;sel=null;if(SOUND&&A())tok();
    if(!need)fin();else draw();};
  const reset=()=>{S=S0;left=[...all];need=need0;hist=[];sel=null;done=false;$('tvm').textContent='';draw();bar({main:{l:'Zarları oyna',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
  const fin=()=>{done=true;draw();tries++;const ok=tvGoal(S0,S,s.goal);
    const sh=s.shots?tvFmtShots(tvShots(S)):'';$('tvm').innerHTML=sh;
    if(ok){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(tries===1);upd();bar({fb:{ok:true,t:tries===1?cheer():'Oldu',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:'Olmadı',x:fmt(s.why||'Bu hamle istenen sonucu vermedi.')+(tries>=2&&s.hint?' '+fmt('İpucu: '+s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:reset}});}};
  $('tvu').onclick=()=>{if(done||!hist.length)return;const h=hist.pop();S=h.S;left=h.left;need=h.need;sel=null;draw();};
  s._play=seq=>{for(const [f,t] of seq){const m=legal().filter(x=>x[0]===f&&x[1]===t).sort((x,y)=>x[2]-y[2])[0];if(!m)throw new Error('tavla: yasal değil '+f+'→'+t);play(m);}};
  draw();bar({main:{l:'Zarları oyna',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};

function tvGame(s,id){let S=tvNew(s.pos||{me:{24:2,13:5,8:3,6:5},op:{1:2,12:5,17:3,19:5}}),all=[],left=[],need=0,need0=0,M=new Map(),hist=[],sel=null,over=false,busy=false,odice=null;
  stage.innerHTML=`<h2>${esc(s.q||'Bilgisayara karşı')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="tvwrap"><div class="tvtop"><div class="tvdice" id="tvd"></div><button class="tvu" id="tvu">Geri al</button></div><div id="tvbd"></div><p class="tvpip" id="tvpip"></p><p class="hfcue" id="tvm"></p></div>`;
  const roll=()=>[1+rnd(6),1+rnd(6)];
  const legal=()=>!need||busy||over?[]:tvLegal(S,left,need,M,need0===1);
  const draw=()=>{if(TVSID!==id)return;const mv=legal(),src=new Set(mv.map(m=>m[0]));if(sel==null&&src.has(25))sel=25;
    const dst=sel==null?[]:[...new Set(mv.filter(m=>m[0]===sel).map(m=>m[1]))];
    $('tvd').innerHTML=odice?tvDiceHtml(tvDice(odice),[],true):tvDiceHtml(all,left);$('tvbd').innerHTML=tvSvg(S,{src,dst,sel,tap:1});
    $('tvpip').innerHTML=`Pip: sen <b>${tvPip(S,1)}</b> · rakip <b>${tvPip(S,-1)}</b> · toplanan: sen ${S.om}, rakip ${S.oo}`;
    $('tvu').disabled=!hist.length||busy||over;$('tvbd').querySelectorAll('[data-p]').forEach(r=>r.onclick=()=>tap(+r.dataset.p));};
  const msg=t=>{$('tvm').innerHTML=t;};
  const myTurn=()=>{odice=null;hist=[];all=[];left=[];need=0;sel=null;draw();bar({main:{l:'Zar at',on:myRoll},alt:{l:'Şimdilik geç',on:pass}});};
  const myRoll=()=>{const d=roll();all=tvDice(d);left=[...all];M=new Map();need0=need=tvMax(S,all,M);hist=[];sel=null;
    if(!need){msg(`${d[0]}-${d[1]} geldi ama oynayabileceğin hamle yok.`);draw();bar({main:{l:'Sıra rakipte',on:opTurn}});return;}
    msg(`${d[0]}-${d[1]} attın. Pula dokun, sonra yeşil yere.`);draw();bar({main:{l:'Zarları oyna',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
  const tap=p=>{if(over||busy||TVSID!==id)return;const mv=legal();
    if(sel!=null){const ms=mv.filter(m=>m[0]===sel&&m[1]===p).sort((x,y)=>x[2]-y[2]);if(ms.length){play(ms[0]);return;}}
    sel=mv.some(m=>m[0]===p)&&sel!==p?p:null;draw();};
  const play=m=>{hist.push({S,left,need});S=tvMove(S,m[0],m[1]);left=[...left];left.splice(left.indexOf(m[2]),1);need--;sel=null;if(SOUND&&A())tok();draw();
    if(S.om===15)return end(true);if(!need){const kn=s.koc?tkKonus(hist[0].S,all,S):null;if(kn){msg('');bar({fb:{ok:false,n:1,t:kn.t,x:kn.x},alt:{l:'Böyle kalsın',on:opTurn},main:{l:'Geri al',on:()=>{const h=hist[0];S=h.S;left=h.left;need=h.need;hist=[];sel=null;draw();bar({main:{l:'Zarları oyna',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});}}});return;}msg('Hamlen bitti.');bar({main:{l:'Sıra rakipte',on:opTurn}});}};
  $('tvu').onclick=()=>{if(busy||over||!hist.length)return;const h=hist.pop();S=h.S;left=h.left;need=h.need;sel=null;draw();bar({main:{l:'Zarları oyna',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
  const opTurn=()=>{if(over)return;busy=true;need=0;const d=roll();odice=d;const F=tvFlip(S);let best=null,bv=-1e9;
    for(const f of tvFinals(F,d).values()){const v=tvEval(F,f.S)+Math.random()*0.3;if(v>bv){bv=v;best=f;}}
    const hitBefore=S.bm;msg(`Rakip ${d[0]}-${d[1]} attı.`);draw();bar({main:{l:'Rakip oynuyor…',dis:true,on:()=>{}}});
    let G=F,k=0;const seq=best?best.seq:[];
    const stepAi=()=>{if(TVSID!==id)return;if(k<seq.length){G=tvMove(G,seq[k][0],seq[k][1]);k++;S=tvFlip(G);if(SOUND&&A())tok();draw();setTimeout(stepAi,s._fast?0:450);return;}
      busy=false;if(!seq.length)msg(`Rakip ${d[0]}-${d[1]} attı ama oynayamadı.`);else if(S.bm>hitBefore)msg(`Rakip ${d[0]}-${d[1]} attı ve pulunu kırdı. Önce onu sokmalısın.`);
      if(S.oo===15)return end(false);setTimeout(()=>{if(TVSID===id&&!over)myTurnKeep();},s._fast?0:500);};
    setTimeout(stepAi,s._fast?0:500);};
  const myTurnKeep=()=>{const m=$('tvm').innerHTML;myTurn();msg(m);};
  const end=win=>{over=true;busy=false;draw();const mars=win?S.oo===0:S.om===0;
    if(win){cur.tot++;cur.done++;cur.ok++;cur.xp+=40;hit(true);upd();bar({fb:{ok:true,t:mars?'Mars! Çifte galibiyet':'Kazandın',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{cur.combo=0;upd();bar({fb:{ok:false,t:mars?'Mars oldun':'Bu sefer rakip kazandı',x:'Tavlada zar büyük rol oynar; iyi oyuncu da kaybeder. Kararlarını düşün: açık pul bıraktın mı, kapı yapabileceğin bir zarı kaçırdın mı?'},alt:{l:'Tekrar oyna',on:()=>{TVSID++;R.tavla(s);}},main:{l:'Devam',on:()=>{cur.tot++;cur.done++;next();}}});}};
  s._skip=()=>{S={...S,p:Array(25).fill(0),bm:0,om:15};end(true);};
  myTurn();}

HERO.tavla={html:()=>`<div class="htv">${tvSvg(tvNew({me:{24:2,13:5,8:3,6:5},op:{1:2,12:5,17:3,19:5}}))}</div>`,bind:()=>{}};
/* card figure (teaching scheme v2): a static board. s.pos {me,op,bm,bo}, s.lit [points outlined], s.dst [green targets] */
W.tvfig={top:true,html:s=>`<div class="tvfig">${tvSvg(tvNew(s.pos||{me:{24:2,13:5,8:3,6:5},op:{1:2,12:5,17:3,19:5}}),{lit:new Set(s.lit||[]),dst:s.dst||[]})}</div>`,bind:()=>{}};
