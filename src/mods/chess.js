/* ── chess board ───────────────────────────────────────────────────────────
   Full move rules (castling, en passant, promotion to queen), a tappable board
   that shows where the picked piece can go, and these goals for a 'chess' step:
     line   play the solution line (sol, UCI); the other side's replies come from sol
     mate   give mate in n (default 1) — any move that forces it counts, so every
            correct solution is accepted; n > 2 plays a simple defender instead of searching
     reach  bring a piece to s.target in at most s.max moves (the other side never moves);
            squares the other side attacks are off limits
     clear  take every enemy piece (they never move), in at most s.max moves
   'chessq' shows a position and asks a multiple-choice question; info w:'chess' shows one. */
const sqI=s=>(8-+s[1])*8+(s.charCodeAt(0)-97),sqN=i=>'abcdefgh'[i&7]+(8-(i>>3));
const isW=p=>!!p&&p===p.toUpperCase(),own=(p,w)=>!!p&&isW(p)===w;
const PVAL={p:1,n:3,b:3,r:5,q:9,k:0};
function fenP(f){const [pl,t,cs,ep]=f.trim().split(/\s+/),b=[];
  for(const ch of pl.replace(/\//g,''))if(/\d/.test(ch))for(let i=0;i<+ch;i++)b.push('');else b.push(ch);
  return {b,w:t!=='b',cs:cs&&cs!=='-'?cs:'',ep:ep&&ep!=='-'?sqI(ep):-1};}
const ND=[[-2,-1],[-2,1],[-1,-2],[-1,2],[1,-2],[1,2],[2,-1],[2,1]],KD=[[-1,-1],[-1,0],[-1,1],[0,-1],[0,1],[1,-1],[1,0],[1,1]],
  BD=[[-1,-1],[-1,1],[1,-1],[1,1]],RD=[[-1,0],[1,0],[0,-1],[0,1]];
const on8=(r,c)=>r>=0&&r<8&&c>=0&&c<8;
/* is square sq attacked by side byW? */
function attacked(b,sq,byW){const r=sq>>3,c=sq&7,P=t=>byW?t.toUpperCase():t;
  const pr=byW?r+1:r-1;for(const dc of [-1,1])if(on8(pr,c+dc)&&b[pr*8+c+dc]===P('p'))return true;
  for(const [dr,dc] of ND)if(on8(r+dr,c+dc)&&b[(r+dr)*8+c+dc]===P('n'))return true;
  for(const [dr,dc] of KD)if(on8(r+dr,c+dc)&&b[(r+dr)*8+c+dc]===P('k'))return true;
  for(const [D,a,q] of [[BD,'b','q'],[RD,'r','q']])for(const [dr,dc] of D){let rr=r+dr,cc=c+dc;
    while(on8(rr,cc)){const x=b[rr*8+cc];if(x){if(x===P(a)||x===P(q))return true;break;}rr+=dr;cc+=dc;}}
  return false;}
const kingSq=(b,w)=>b.indexOf(w?'K':'k');
const inCheck=(P,w)=>{const k=kingSq(P.b,w);return k>=0&&attacked(P.b,k,!w);};
function pseudo(P){const {b,w}=P,ms=[];
  for(let i=0;i<64;i++){const p=b[i];if(!own(p,w))continue;const r=i>>3,c=i&7,t=p.toLowerCase();
    const add=(j,x)=>ms.push(Object.assign({f:i,t:j},x||{}));
    if(t==='p'){const d=w?-1:1,r1=r+d,last=w?0:7,start=w?6:1;
      if(on8(r1,c)&&!b[r1*8+c]){add(r1*8+c,r1===last?{pr:'q'}:0);if(r===start&&!b[(r+2*d)*8+c])add((r+2*d)*8+c,{dbl:1});}
      for(const dc of [-1,1]){if(!on8(r1,c+dc))continue;const j=r1*8+c+dc;
        if(b[j]&&!own(b[j],w))add(j,r1===last?{pr:'q'}:0);else if(j===P.ep)add(j,{ep:1});}}
    else if(t==='n'||t==='k'){for(const [dr,dc] of t==='n'?ND:KD){const rr=r+dr,cc=c+dc;if(on8(rr,cc)&&!own(b[rr*8+cc],w))add(rr*8+cc);}
      if(t==='k'){const home=w?60:4,R=w?'R':'r';
        if(i===home&&!attacked(b,i,!w)){
          if(P.cs.includes(w?'K':'k')&&b[i+3]===R&&!b[i+1]&&!b[i+2]&&!attacked(b,i+1,!w)&&!attacked(b,i+2,!w))add(i+2,{cs:'k'});
          if(P.cs.includes(w?'Q':'q')&&b[i-4]===R&&!b[i-1]&&!b[i-2]&&!b[i-3]&&!attacked(b,i-1,!w)&&!attacked(b,i-2,!w))add(i-2,{cs:'q'});}}}
    else for(const [dr,dc] of t==='b'?BD:t==='r'?RD:KD){let rr=r+dr,cc=c+dc;
      while(on8(rr,cc)){const x=b[rr*8+cc];if(own(x,w))break;add(rr*8+cc);if(x)break;rr+=dr;cc+=dc;}}}
  return ms;}
function play(P,m){const b=P.b.slice(),p=b[m.f],w=P.w;let cs=P.cs;
  b[m.t]=m.pr?(w?m.pr.toUpperCase():m.pr):p;b[m.f]='';
  if(m.ep)b[m.t+(w?8:-8)]='';
  if(m.cs){const home=w?60:4;if(m.cs==='k'){b[home+1]=b[home+3];b[home+3]='';}else{b[home-1]=b[home-4];b[home-4]='';}}
  if(p==='K')cs=cs.replace(/[KQ]/g,'');if(p==='k')cs=cs.replace(/[kq]/g,'');
  for(const [sq,f] of [[63,'K'],[56,'Q'],[7,'k'],[0,'q']])if(m.f===sq||m.t===sq)cs=cs.replace(f,'');
  return {b,w:!w,cs,ep:m.dbl?(m.f+m.t)/2:-1};}
const legal=P=>pseudo(P).filter(m=>!inCheck(play(P,m),P.w));
const uci=m=>sqN(m.f)+sqN(m.t)+(m.pr&&m.pr!=='q'?m.pr:'');
const findM=(P,u)=>legal(P).find(m=>sqN(m.f)+sqN(m.t)===u.slice(0,4));
const mated=P=>!legal(P).length&&inCheck(P,P.w);
/* can the side to move force mate within n of its own moves? */
function forced(P,n){for(const m of legal(P))if(mates(play(P,m),n))return true;return false;}
function mates(Q,n){const rs=legal(Q);if(!rs.length)return inCheck(Q,Q.w);if(n<=1)return false;return rs.every(r=>forced(play(Q,r),n-1));}
/* the defender for long mates: take loose pieces, otherwise keep the king free and central */
function defend(P){let best=null,bs=-1e9;
  for(const m of legal(P)){const Q=play(P,m);let sc=0;const cap=P.b[m.t];
    if(cap&&!attacked(Q.b,m.t,Q.w))sc+=1000*PVAL[cap.toLowerCase()];
    const k=kingSq(Q.b,P.w),kr=k>>3,kc=k&7;sc-=(Math.abs(kr-3.5)+Math.abs(kc-3.5))*6;
    sc+=legal({...Q,w:P.w,ep:-1}).length*2;if(legal(Q).some(x=>mated(play(Q,x))))sc-=10000;
    if(sc>bs){bs=sc;best=m;}}
  return best;}

/* pieces, drawn for this app (45×45 box) */
const PSV={p:'<circle cx="22.5" cy="13" r="5.5"/><path d="M17 33.5C18 27 19.5 23 20 19.5h5c.5 3.5 2 7.5 3 14z"/>',
 r:'<path d="M13 9h4v3h3V9h5v3h3V9h4v8l-3 2v11l3 3.5H13l3-3.5V19l-3-2z"/>',
 b:'<circle cx="22.5" cy="6.5" r="2.2"/><path d="M22.5 9C17 13.5 15.5 19 17 24.5c1 3 2 5.5 1 9h9c-1-3.5 0-6 1-9 1.5-5.5 0-11-5.5-15.5z"/><path class="ln" d="M20.5 15.5l4.5 4.5"/>',
 n:'<path d="M13.5 33.5c0-5.5 1.5-9.5 6-12.5-3 .3-6.3 1.2-8.2-.8-1.6-1.8.2-5.6 3.7-8.2l2.5-4.5 2.3 3.6c6.5.2 11.7 5.6 11.7 13.7 0 3.6-.7 6.2-1.4 8.7z"/><circle class="ey" cx="17.2" cy="14.6" r="1.3"/>',
 q:'<path d="M12 33.5l2-13-4.5-8.5 7.5 6.3L19 8.5l3.5 8.5 3.5-8.5 2 9.3 7.5-6.3-4.5 8.5 2 13z"/><circle cx="9.5" cy="11" r="2"/><circle cx="19" cy="7.5" r="2"/><circle cx="26" cy="7.5" r="2"/><circle cx="35.5" cy="11" r="2"/>',
 k:'<path d="M21 3.5h3v3h3v3h-3v3.5h-3V9.5h-3v-3h3z"/><path d="M13 33.5c0-8-1.5-13.5 3-16.5 3.5-2.2 9.5-2.2 13 0 4.5 3 3 8.5 3 16.5z"/><path class="ln" d="M17 25h11"/>'};
const pieceSvg=p=>`<svg class="pc ${isW(p)?'w':'b'}" viewBox="0 0 45 45" aria-hidden="true">${PSV[p.toLowerCase()]}<rect x="10.5" y="33.5" width="24" height="5" rx="2"/></svg>`;
const PNM={p:'piyon',n:'at',b:'fil',r:'kale',q:'vezir',k:'şah'};

/* the board widget: render(P, marks) and tap handling */
function boardUI(id,flip){return `<div class="cbw"><div class="cb${flip?' flip':''}" id="${id}" role="grid" aria-label="Satranç tahtası"></div><svg class="arr" id="${id}a" viewBox="0 0 8 8" aria-hidden="true"></svg></div>`;}
function boardDraw(id,P,o){o=o||{};const el=$(id);if(!el)return;const flip=el.classList.contains('flip'),chk=inCheck(P,P.w)?kingSq(P.b,P.w):-1;
  let h='';for(let k=0;k<64;k++){const i=flip?63-k:k,r=i>>3,c=i&7,p=P.b[i],cl=[(r+c)%2?'d':'l'];
    if(o.sel===i)cl.push('sel');if(o.last&&o.last.includes(i))cl.push('last');if(o.hl&&o.hl.includes(i))cl.push('hl');if(o.bad&&o.bad.includes(i))cl.push('bad');
    if(o.dots&&o.dots.includes(i))cl.push(p?'cap':'dot');if(i===chk)cl.push('chk');if(o.target===i)cl.push('tgt');
    const lab=(flip?r===0:r===7)?`<i class="fl">${'abcdefgh'[c]}</i>`:'',rl=(flip?c===7:c===0)?`<i class="rl">${8-r}</i>`:'';
    h+=`<button class="sq ${cl.join(' ')}" data-i="${i}" aria-label="${sqN(i)}${p?' '+(isW(p)?'beyaz ':'siyah ')+PNM[p.toLowerCase()]:''}">${lab}${rl}${p?pieceSvg(p):''}</button>`;}
  el.innerHTML=h;
  const a=$(id+'a');if(a)a.innerHTML=(o.arrows||[]).map(u=>{const f=sqI(u.slice(0,2)),t=sqI(u.slice(2,4)),X=i=>flip?7-(i&7)+0.5:(i&7)+0.5,Y=i=>flip?7-(i>>3)+0.5:(i>>3)+0.5;
    const x1=X(f),y1=Y(f),x2=X(t),y2=Y(t),L=Math.hypot(x2-x1,y2-y1),ux=(x2-x1)/L,uy=(y2-y1)/L,ex=x2-ux*0.3,ey=y2-uy*0.3;
    return `<line x1="${x1}" y1="${y1}" x2="${ex}" y2="${ey}"/><path d="M${x2} ${y2}L${ex-uy*0.22} ${ey+ux*0.22}L${ex+uy*0.22} ${ey-ux*0.22}Z"/>`;}).join('');}
const markSq=l=>(l||[]).map(sqI);

let CHSID=0;
const CHK={
 chess(s){let P=fenP(s.fen);const me=P.w,flip=!me,mode=s.goal||'line',n=s.n||1;
   let sel=-1,last=null,moves=0,fails=0,lock=false,k=0,done=false;const sid=++CHSID;
   const alive=()=>!done&&$('cb')&&+$('cb').dataset.sid===sid,later=(f,ms)=>setTimeout(()=>{if(alive())f();},ms);
   const target=s.target?sqI(s.target):-1,start=P;
   stage.innerHTML=`${s.kicker?`<p class="kicker">${esc(s.kicker)}</p>`:''}<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>${boardUI('cb',flip).replace('id="cb"','id="cb" data-sid="'+sid+'"')}<p class="cmsg" id="cm">${esc(me?'Beyaz oynar.':'Siyah oynar.')}${s.max?` En fazla ${s.max} hamle.`:''}</p>`;
   const danger=()=>s.avoid?[...Array(64).keys()].filter(i=>attacked(P.b,i,!me)&&!(P.b[i]&&!own(P.b[i],me))):[];
   const draw=x=>boardDraw('cb',P,Object.assign({sel,last,target,hl:markSq(s.hl),arrows:[]},x||{}));
   const msg=t=>{$('cm').innerHTML=t;};
   const reset=t=>{P=start;sel=-1;last=null;moves=0;k=0;draw();if(t)msg(t);};
   const fail=t=>{fails++;cur.combo=0;buzz();lock=true;
     if(fails===1)cur.tot++;
     const hint=fails>=2&&s.hint?' <b>İpucu:</b> '+fmt(s.hint):'';
     bar({fb:{ok:false,t:'Olmadı',x:t+hint},alt:fails>=3?{l:'Çözümü göster',on:showSol}:null,main:{l:'Tekrar dene',on:()=>{lock=false;reset();bar({main:{l:'Bir taşa dokun ve oyna',dis:true,on:()=>{}}});}}});};
   const win=t=>{done=true;lock=true;if(!fails){cur.tot++;cur.ok++;}cur.xp+=fails?5:20;cur.done++;hit(true);upd();
     bar({fb:{ok:true,t:t||cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
   const showSol=()=>{reset();lock=true;let j=0;const sol=s.sol||[];
     const stepSol=()=>{if(!$('cb'))return;if(j>=sol.length){bar({fb:{ok:true,t:'Çözüm buydu',x:fmt(s.ex||'')},main:{l:'Devam',on:()=>{cur.done++;next();}}});return;}
       const m=findM(P,sol[j]);if(!m)return;P=play(P,m);if(mode==='reach'||mode==='clear')P={...P,w:me,ep:-1};last=[m.f,m.t];draw();j++;tmo=setTimeout(stepSol,750);};
     bar({main:{l:'Oynatılıyor…',dis:true,on:()=>{}}});tmo=setTimeout(stepSol,400);};
   const reply=()=>{lock=true;later(()=>{let m=null;
       if(mode==='line'||(mode==='mate'&&n<=2)){const u=(s.sol||[])[k];m=u&&findM(P,u);if(!m&&mode==='mate')m=legal(P)[0];}
       else m=defend(P);
       if(!m){lock=false;return;}P=play(P,m);last=[m.f,m.t];k++;draw();lock=false;},550);};
   const after=(m,before)=>{moves++;k++;
     if(mode==='line'){const want=(s.sol||[])[k-1],alt=(s.alt||{})[k-1]||[];
       if(uci(m)!==want&&!alt.includes(uci(m))){draw();const why=s.why&&s.why[uci(m)];return fail(why||'Bu hamle yasal ama en güçlüsü değil. Rakibin cevabını düşün: neyi tehdit ediyorsun?');}
       if(alt.includes(uci(m))&&k<(s.sol||[]).length){/* an equally good alternative ends the puzzle */return win('Bu da işe yarar!');}
       if(k>=(s.sol||[]).length)return win();return reply();}
     if(mode==='mate'){if(mated(P))return win('Şah mat!');
       if(!legal(P).length)return fail('Pat! Rakibin hiç yasal hamlesi yok ama şahı tehdit altında değil: oyun berabere bitti.');
       if(n<=2){const left=n-Math.ceil(k/2)+1;if(!mates(P,left))return fail(left<=1?'Bu hamle mat değil.':'Bu hamleden sonra rakip kaçabiliyor. Ona hiç nefes aldırmayan hamleyi ara.');return reply();}
       const mine=P.b.filter(x=>own(x,me)).length;
       if(Math.ceil(k/2)>=s.max)return fail(`${s.max} hamlede mat gelmedi. Şahı kenara iterken ona dar bir kutu bırak, sonra kendi şahını da yaklaştır.`);
       reply();later(()=>{if(P.b.filter(x=>own(x,me)).length<mine)fail('Rakip korumasız bir taşını aldı. Taşlarını şahınla ya da birbiriyle koru.');},620);return;}
     if(mode==='reach'||mode==='clear'){P={...P,w:me,ep:-1};
       if(mode==='reach'&&P.b[target]&&own(P.b[target],me)&&before!==target){draw();return moves<=s.max?win(moves<s.max?'Rekor! Beklenenden kısa.':null):fail(`Hedefe ${moves} hamlede vardın; ${s.max} hamlede mümkün.`);}
       if(mode==='clear'&&!P.b.some(x=>x&&!own(x,me))){draw();return moves<=(s.max||99)?win():fail(`Hepsini ${moves} hamlede aldın; ${s.max} hamlede mümkün.`);}
       if(s.max&&moves>=s.max){draw();return fail(`${s.max} hamle bitti. Baştan dene: önce hedefin nereden ulaşılabilir olduğunu düşün, geriye doğru çalış.`);}
       draw();msg(`${moves}. hamle${s.max?' / '+s.max:''}`);}};
   const tap=e=>{const b=e.target.closest('.sq');if(!b||lock||done)return;const i=+b.dataset.i,ms=legal(P);
     if(sel>=0){const m=ms.find(x=>x.f===sel&&x.t===i);
       if(m){const before=sel;sel=-1;
         if((mode==='reach'||mode==='clear')&&danger().includes(i)){P=play(P,m);P={...P,w:me};last=[m.f,m.t];draw({bad:[i]});return fail('Bu kare rakibin tehdidi altında: taşın alınırdı. Kırmızıya dönen kareler yasak.');}
         P=play(P,m);last=[m.f,m.t];draw();if(SOUND&&A())tok();return after(m,before);}}
     if(own(P.b[i],P.w)){sel=sel===i?-1:i;draw({dots:sel<0?[]:ms.filter(x=>x.f===sel).map(x=>x.t),bad:sel<0?[]:danger()});}
     else{sel=-1;draw();}};
   $('cb').addEventListener('click',tap);draw();
   bar({main:{l:'Bir taşa dokun ve oyna',dis:true,on:()=>{}}});},
 chessq(s){const P=fenP(s.fen),{o,a}=shuf(s);
   choice(o,a,s.ex,`<p class="kicker">${esc(s.kicker||(P.w?'Beyaz oynar':'Siyah oynar'))}</p><h2>${esc(s.q)}</h2><div class="sorutahta">${boardUI('cbq',s.flip)}</div>`,
     ()=>boardDraw('cbq',P,{hl:markSq(s.hl),arrows:s.arrows||[]}));}
};
Object.assign(R,CHK);
W.chess={top:true,html:s=>boardUI('cbw',s.flip),bind:s=>{const P=fenP(s.fen);boardDraw('cbw',P,{hl:markSq(s.hl),arrows:s.arrows||[]});}};
HERO.chess={html:()=>`<div class="hchess">${boardUI('cbh')}</div>`,bind:()=>boardDraw('cbh',fenP('6rk/5Npp/8/8/8/8/6PP/6K1 b - - 0 1'),{last:[sqI('g5'),sqI('f7')]})};
