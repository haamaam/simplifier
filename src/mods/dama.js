/* ── Turkish draughts (dama) ───────────────────────────────────────────────
     dama  8×8 board as a 64-char string, row 0 at the top: w/b men, W/B kings, '.' empty.
           You are white (w), moving up. Men step one square forward or sideways and capture the
           same way (never backwards); kings slide any distance in the four directions and capture
           by jumping one piece at any distance. Capturing is compulsory and you must take the most
           pieces; captured pieces leave at once; a king may not turn straight back mid-capture.
           A man ending its move on the top row becomes a king.
           s.goal: caps:N (take N or more) · king (promote) · net:N (after your move, the forced
           reply and your next move you are N pieces up; s.sol holds both your moves) · s.mode
           'game' plays the computer; 'ask' shows the board with options s.o / s.a.
     bot: s._play(s.sol) / s._skip().                                                       */
/*DMCORE*/
const DMD=[[-1,0],[0,-1],[0,1],[1,0]];
function dmOwn(p,side){return p!=='.'&&(side==='w'?p==='w'||p==='W':p==='b'||p==='B');}
function dmMoves(B,side){const caps=[],simple=[],fw=side==='w'?-1:1,b=[...B];
  const at=(r,c)=>r<0||r>7||c<0||c>7?null:b[r*8+c];
  for(let i=0;i<64;i++){const p=b[i];if(!dmOwn(p,side))continue;const r0=i>>3,c0=i&7,king=p===p.toUpperCase(),dirs=king?DMD:DMD.filter(d=>d[0]!==-fw);
    const dfs=(r,c,path,cp,last)=>{let any=false;
      for(const d of dirs){if(last&&d[0]===-last[0]&&d[1]===-last[1])continue;
        if(king){let rr=r+d[0],cc=c+d[1];while(at(rr,cc)==='.'){rr+=d[0];cc+=d[1];}const e=at(rr,cc);if(!e||dmOwn(e,side))continue;
          let lr=rr+d[0],lc=cc+d[1];while(at(lr,lc)==='.'){any=true;const ei=rr*8+cc,li=lr*8+lc,fi=r*8+c;const sv=b[ei];b[ei]='.';b[li]=b[fi];b[fi]='.';
            dfs(lr,lc,[...path,li],[...cp,ei],d);b[fi]=b[li];b[li]='.';b[ei]=sv;lr+=d[0];lc+=d[1];}}
        else{const e=at(r+d[0],c+d[1]);if(!e||e==='.'||dmOwn(e,side))continue;if(at(r+2*d[0],c+2*d[1])!=='.')continue;any=true;
          const ei=(r+d[0])*8+c+d[1],li=(r+2*d[0])*8+c+2*d[1],fi=r*8+c,sv=b[ei];b[ei]='.';b[li]=b[fi];b[fi]='.';dfs(r+2*d[0],c+2*d[1],[...path,li],[...cp,ei],d);b[fi]=b[li];b[li]='.';b[ei]=sv;}}
      if(!any&&cp.length)caps.push({f:i,path,caps:cp});};
    dfs(r0,c0,[],[],null);
    if(!caps.length)for(const d of dirs){let rr=r0+d[0],cc=c0+d[1];while(at(rr,cc)==='.'){simple.push({f:i,path:[rr*8+cc],caps:[]});if(!king)break;rr+=d[0];cc+=d[1];}}}
  if(caps.length){const mx=Math.max(...caps.map(m=>m.caps.length));return caps.filter(m=>m.caps.length===mx);}return simple;}
function dmApply(B,m){const b=[...B],p=b[m.f];b[m.f]='.';for(const c of m.caps)b[c]='.';const t=m.path[m.path.length-1];let q=p;if(p==='w'&&t<8)q='W';if(p==='b'&&t>=56)q='B';b[t]=q;return b.join('');}
function dmCount(B,side){let n=0;for(const p of B)if(dmOwn(p,side))n++;return n;}
function dmKey(m){return m.f+':'+m.path.join(',');}
function dmFind(B,side,f,path){return dmMoves(B,side).find(m=>m.f===f&&m.path.join(',')===path.join(','));}
/* goal check for a whole solution; returns {ok, B} */
function dmCheck(B0,g,sol){const [k,a]=String(g).split(':');let B=B0;const m1=dmFind(B,'w',sol[0][0],sol[0].slice(1));if(!m1)return{ok:false,err:'ilk hamle yasal değil'};B=dmApply(B,m1);
  if(k==='caps')return{ok:m1.caps.length>=+a,B};if(k==='king')return{ok:B.split('W').length>B0.split('W').length,B};
  if(k==='net'){const rep=dmMoves(B,'b');if(rep.length!==1)return{ok:false,err:'rakibin cevabı zorunlu değil ('+rep.length+')'};B=dmApply(B,rep[0]);if(!sol[1])return{ok:false,err:'ikinci hamle yok'};
    const m2=dmFind(B,'w',sol[1][0],sol[1].slice(1));if(!m2)return{ok:false,err:'ikinci hamle yasal değil'};B=dmApply(B,m2);
    const d0=dmCount(B0,'w')-dmCount(B0,'b'),d1=dmCount(B,'w')-dmCount(B,'b');return{ok:d1-d0>=+a,B,rep:rep[0]};}
  return{ok:false};}
function dmEval(B){let v=0;for(let i=0;i<64;i++){const p=B[i];if(p==='w')v+=1+(7-(i>>3))*0.04;else if(p==='W')v+=3.2;else if(p==='b')v-=1+(i>>3)*0.04;else if(p==='B')v-=3.2;}return v;}
function dmSearch(B,side,depth,al,be){const ms=dmMoves(B,side);if(!ms.length)return{v:side==='w'?-99:99};if(!depth)return{v:dmEval(B)};let best=null;
  if(side==='w'){let v=-1e9;for(const m of ms){const r=dmSearch(dmApply(B,m),'b',depth-1,al,be).v;if(r>v){v=r;best=m;}al=Math.max(al,v);if(al>=be)break;}return{v,m:best};}
  let v=1e9;for(const m of ms){const r=dmSearch(dmApply(B,m),'w',depth-1,al,be).v;if(r<v){v=r;best=m;}be=Math.min(be,v);if(al>=be)break;}return{v,m:best};}
/*DMCORE-END*/
let DMSID=0;
const DMSTART='........'+'bbbbbbbb'+'bbbbbbbb'+'........'+'........'+'wwwwwwww'+'wwwwwwww'+'........';
const dmSq=i=>'abcdefgh'[i&7]+(8-(i>>3));
function dmBoard(el,B,o){o=o||{};el.innerHTML=[...B].map((p,i)=>`<button class="dmc${(i>>3)%2===(i&7)%2?' l':''}${o.sel===i?' sel':''}${o.dst&&o.dst.has(i)?' dst':''}${o.src&&o.src.has(i)?' src':''}${o.hit&&o.hit.has(i)?' hit':''}${o.lit&&o.lit.has(i)?' lit':''}" data-i="${i}"${(i&7)===0?` data-rk="${8-(i>>3)}"`:''}${i>=56?` data-fl="${'abcdefgh'[i&7]}"`:''}>${p==='.'?'':`<i class="dmp ${p.toLowerCase()==='w'?'w':'b'}${p===p.toUpperCase()?' k':''}"></i>`}</button>`).join('');}
R.dama=function(s){const id=++DMSID,mode=s.mode||'play';
  if(mode==='ask'){const {o,a}=shuf(s);choice(o,a,s.ex,`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="sorutahta"><div class="dmb" id="dmb"></div></div>`,()=>dmBoard($('dmb'),s.pos,{lit:new Set(s.lit||[])}));return;}
  const game=mode==='game';let B=game?(s.pos||DMSTART):s.pos,sel=null,pre=[],ply=0,tries=0,won=false,busy=false,over=false,hits=new Set();
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="dmb" id="dmb"></div><p class="hfcue" id="dmm"></p>${game?'<p class="dmsc" id="dmsc"></p>':''}`;
  const legal=()=>busy||over?[]:dmMoves(B,'w');
  const cands=()=>legal().filter(m=>sel!=null&&m.f===sel&&pre.every((p,k)=>m.path[k]===p));
  const draw=()=>{if(DMSID!==id)return;const L=legal(),src=new Set(L.map(m=>m.f)),dst=new Set(cands().map(m=>m.path[pre.length]));
    const shown=pre.length?(()=>{let b=[...B];const f=sel;let cur=f;for(const p of pre){b[p]=b[cur];b[cur]='.';cur=p;}return b.join('');})():B;
    dmBoard($('dmb'),shown,{sel:pre.length?pre[pre.length-1]:sel,src:sel==null?src:null,dst,hit:hits});
    if(game)$('dmsc').textContent=`Senin taşların: ${dmCount(B,'w')} · rakip: ${dmCount(B,'b')}`;
    $('dmb').querySelectorAll('.dmc').forEach(b=>b.onclick=()=>tap(+b.dataset.i));};
  const tap=i=>{if(busy||over||won||DMSID!==id)return;const L=legal();
    if(sel!=null){const cs=cands().filter(m=>m.path[pre.length]===i);if(cs.length){pre.push(i);const done=cs.find(m=>m.path.length===pre.length);if(done&&cs.length===1){play(done);return;}if(done&&cs.every(m=>m.path.length===pre.length)){play(done);return;}draw();return;}}
    if(L.some(m=>m.f===i)){sel=i;pre=[];$('dmm').textContent='';}else if(sel!=null&&!pre.length){sel=null;}
    else if(L.length&&L[0].caps.length&&!L.some(m=>m.f===i)){$('dmm').textContent='Yeme zorunlu: en çok taş yiyen hamleyi yapmalısın.';}
    draw();};
  const play=m=>{hits=new Set(m.caps);B=dmApply(B,m);sel=null;pre=[];if(SOUND&&A())tok();ply++;
    if(game)return after();
    if(s.goal&&String(s.goal).startsWith('net')&&ply===1){busy=true;draw();const rep=dmMoves(B,'b');
      const go=()=>{if(DMSID!==id)return;if(rep.length){hits=new Set(rep[0].caps);B=dmApply(B,rep[0]);}busy=false;$('dmm').textContent=rep.length?`Rakip ${rep[0].caps.length?'zorunlu olarak yedi':'oynadı'}. Şimdi sıra sende.`:'';draw();};if(s._fast)go();else setTimeout(go,600);return;}
    fin();};
  const fin=()=>{draw();tries++;const [k,a]=String(s.goal).split(':');const d=(dmCount(B,'w')-dmCount(B,'b'))-(dmCount(s.pos,'w')-dmCount(s.pos,'b'));
    const ok=k==='caps'?[...hits].length>=+a:k==='king'?B.split('W').length>s.pos.split('W').length:d>=+a;
    if(ok){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:tries===1?cheer():'Oldu',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:'Olmadı',x:fmt(s.why||'Bu hamle istenen sonucu vermedi.')+(tries>=2&&s.hint?' '+fmt('İpucu: '+s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:reset}});}};
  const reset=()=>{B=s.pos;sel=null;pre=[];ply=0;hits=new Set();busy=false;$('dmm').textContent='';draw();bar({main:{l:'Hamleni yap',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
  const after=()=>{draw();if(!dmCount(B,'b')||!dmMoves(B,'b').length)return end(true);busy=true;$('dmm').textContent='Rakip düşünüyor…';
    setTimeout(()=>{if(DMSID!==id)return;const r=dmSearch(B,'b',s._fast?1:4,-1e9,1e9);hits=new Set(r.m.caps);B=dmApply(B,r.m);busy=false;$('dmm').textContent=r.m.caps.length?`Rakip ${r.m.caps.length} taş yedi.`:'Sıra sende.';draw();
      if(!dmCount(B,'w')||!dmMoves(B,'w').length)end(false);},s._fast?0:450);};
  const end=w=>{over=true;draw();if(w){cur.tot++;cur.ok++;cur.done++;cur.xp+=40;hit(true);upd();bar({fb:{ok:true,t:'Kazandın',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else bar({fb:{ok:false,t:'Rakip kazandı',x:'Taş kaybettiğin anlara dön: rakibe zorunlu yeme ile kombinezon fırsatı mı verdin?'},alt:{l:'Tekrar oyna',on:()=>R.dama(s)},main:{l:'Devam',on:()=>{cur.tot++;cur.done++;next();}}});};
  s._play=sol=>{s._fast=1;for(const mv of sol){if(won)break;const m=dmFind(B,'w',mv[0],mv.slice(1));if(!m)throw new Error('dama: yasal değil '+mv);play(m);}};
  s._skip=()=>{B=B.replace(/[bB]/g,'.');end(true);};
  draw();bar({main:{l:game?'Oyna: taşına dokun':'Hamleni yap',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};

HERO.dama={html:()=>`<div class="hdm dmb" id="hdmb"></div>`,bind:()=>{const e=$('hdmb');if(e)dmBoard(e,DMSTART);}};
/* info-card figure: static board s.pos (64 chars), s.lit / s.dst square indexes */
W.dmfig={top:true,html:()=>`<div class="dmb hdm dmfig" id="dmfig"></div>`,bind:s=>dmBoard($('dmfig'),s.pos,{lit:new Set(s.lit||[]),dst:new Set(s.dst||[])})};
