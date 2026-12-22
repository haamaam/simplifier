/* ── tavla, second part ──
     tvatlas  one roll after another on a board (default the start): play it without being told the goal. s.tur = [{d:[a,b],
              iyi:[[[from,to],…],…], not}] iyi = the moves masters play (checked as resulting positions); s.pos optional
     tvkoc    a whole game with a coach: it compares your move with the best one it finds (every answer of the opponent
              weighed) and speaks up only when the gap is clear and can be put into words
   stage actor tvtahta: a board. me / op as text '6:5 8:3', hl '5 4' points, ok '8-5 6-5' arrows                       */
/*TV2CORE*/
const TKP=[0,0.25,0.9,1.7,2.6,3.2,1.7,2.3,0.9,0.5,0.45,0.4,0.15,0.3,0.3,0.4,0.6,0.7,1.9,0.6,2.7,2.3,1.4,0.9,0.5];
/* chance (of 36) that a man d points away gets hit, on an open board */
const TKV=[0,11,12,14,15,15,17,6,6,5,3,2,3,0,0,1,1,0,1,0,1];
/* value of a position for the light side; the dark side is to roll */
function tkDeger(S){const p=S.p,my=tvPip(S,1),op=tvPip(S,-1);let v=(op-my)*0.075+(S.bo?1.1*S.bo:0)-S.bm*1.1+(S.om-S.oo)*0.5;let temas=S.bm||S.bo,f=0,b=0;for(let i=1;i<=24;i++){if(p[i]>0)f=i;if(p[i]<0&&!b)b=i;}if(!temas&&b&&f>b)temas=1;if(!temas){let w=0;for(let i=1;i<=6;i++)if(p[i]>0)w+=Math.max(0,p[i]-3)*0.05;return v*1.5-w;}
  let ust=0,ev=0,eo=0;for(let i=1;i<=24;i++){if(p[i]>=2){v+=TKP[i];if(i<=6)ev++;ust++;if(ust>=3)v+=0.55*(ust-2);if(p[i]>4)v-=0.22*(p[i]-4);}else ust=0;if(p[i]<=-2){if(i>=19)eo++;v-=TKP[25-i];}}
  for(let i=1;i<=24;i++){if(p[i]===1){let q=1;for(let j=0;j<i;j++){const n=j===0?S.bo:Math.max(0,-p[j]);if(!n)continue;const d=i-j;let k=(TKV[d]||0)/36;if(d>6){let kap=0;for(let t=1;t<=6;t++)if(j+t<i&&p[j+t]>=2)kap++;k*=1-kap/7;}q*=1-k;}const kay=(25-i)*0.075+(i>=18?0.12:0.4)+(i>=18?0.5:1)*eo*0.42;v-=(1-q)*kay;if(i>=2&&i<=7||i===20||i===21||i===18)v+=0.45;if(i>=9&&i<=11)v+=0.75;}
    if(p[i]===-1){let q=1;for(let j=i+1;j<=24;j++)if(p[j]>0){q*=1-(TKV[j-i]||0)/36*0.9;}v+=(1-q)*(i*0.075+0.5+ev*0.4)*0.75;}}
  if(S.bo)v+=ev*0.42;if(p[24]>=2&&my>op+0)v-=0.15;return v;}
/* mean value after the best reply to each roll */
function tkBekle(S,hiz){const F=tvFlip(S);let t=0,n=0;for(let a=1;a<=6;a++)for(let b=a;b<=6;b++){if(hiz&&(a+b*3)%3)continue;let m=-1e9;for(const {S:G} of tvFinals(F,[a,b]).values()){const v=tkDeger(G);if(v>m)m=v;}const w=a===b?1:2;t-=m*w;n+=w;}return t/n;}
/* all results of a roll, best first: {S, seq, v} (two stages: static, then the opponent's replies for the first few) */
function tkSirala(S,d,k,ek){const L=[...tvFinals(S,d).values()].map(q=>({S:q.S,seq:q.seq,s:tkDeger(q.S)})).sort((a,b)=>b.s-a.s),U=L.slice(0,k||6);if(ek&&!U.some(q=>tvKey(q.S)===ek)){const e=L.find(q=>tvKey(q.S)===ek);if(e)U.push(e);}for(const q of U)q.v=tkBekle(q.S);return U.sort((a,b)=>b.v-a.v);}
/*TV2CORE-END*/
const tkAd=s=>s.map(([f,t])=>`${f===25?'kırık':f}→${t||'dışarı'}`).join(', ');
/* what the coach says about a finished move, or null. Masters' opening moves never differ by more than 2.3 here. */
function tkKonus(S0,d,S1){const k=tvKey(S1),L=tkSirala(S0,[d[0],d[d.length>2?0:1]],6,k),b=L[0],m=L.find(q=>tvKey(q.S)===k);if(!m||b.v-m.v<2.6)return null;const c=[];const a=tvShots(b.S),z=tvShots(S1);
  if(b.S.bo>S1.bo)c.push('Rakibin açık pulunu <b>kırabiliyordun</b>.');const kp=[4,5,6,7,3,20,21,18].filter(i=>b.S.p[i]>=2&&S1.p[i]<2);if(kp.length)c.push(`${kp[0]}. hanede <b>kapı</b> yapabiliyordun.`);if(z-a>=6)c.push(`Bu halinle rakip 36 atışın <b>${z}</b>’inde seni kırar; öteki hamlede ${a}.`);if(!c.length)return null;return {t:`Daha iyisi: ${tkAd(b.seq)}`,x:c.join(' ')};}
R.tvatlas=function(s){const id=++TVSID;s._bit=0;let i=0,yan=0;const show=()=>{const q=s.tur[i],S0=tvNew(q.pos||s.pos||{me:{24:2,13:5,8:3,6:5},op:{1:2,12:5,17:3,19:5}}),all=tvDice(q.d);let S=S0,left=[...all],M=new Map(),need0=tvMax(S0,all,M),need=need0,hist=[],sel=null,bit=false,den=0;const iyi=new Set(q.iyi.map(m=>tvKey(m.reduce((Z,[f,t])=>tvMove(Z,f,t),S0))));
    stage.innerHTML=`<p class="kicker">Zar ${i+1} / ${s.tur.length}</p>`+ktBasla(s)+`<div class="tvwrap"><div class="tvtop"><div class="tvdice" id="tvd"></div><button class="tvu" id="tvu">Geri al</button></div><div id="tvbd"></div><p class="hfcue" id="tvm"></p></div>`;
    const leg=()=>bit||!need?[]:tvLegal(S,left,need,M,need0===1);
    const ciz=()=>{const mv=leg(),src=new Set(mv.map(m=>m[0]));if(sel==null&&src.has(25))sel=25;const dst=sel==null?[]:[...new Set(mv.filter(m=>m[0]===sel).map(m=>m[1]))];$('tvd').innerHTML=tvDiceHtml(all,left);$('tvbd').innerHTML=tvSvg(S,{src,dst,sel,tap:1});$('tvu').disabled=!hist.length||bit;$('tvbd').querySelectorAll('[data-p]').forEach(r=>r.onclick=()=>dok(+r.dataset.p));};
    const dok=p=>{if(bit||TVSID!==id)return;const mv=leg();if(sel!=null){const ms=mv.filter(m=>m[0]===sel&&m[1]===p).sort((x,y)=>x[2]-y[2]);if(ms.length)return oyn(ms[0]);}sel=mv.some(m=>m[0]===p)&&sel!==p?p:null;ciz();};
    const oyn=m=>{hist.push({S,left,need});S=tvMove(S,m[0],m[1]);left=[...left];left.splice(left.indexOf(m[2]),1);need--;sel=null;if(SOUND&&A())tok();ciz();if(!need)bak();};
    const bas=()=>{S=S0;left=[...all];need=need0;hist=[];sel=null;bit=false;ciz();$('tvm').textContent='';bar({main:{l:'Zarları oyna',dis:true,on:()=>{}}});};
    const bak=()=>{bit=true;ciz();den++;if(iyi.has(tvKey(S))){const son=i===s.tur.length-1,t=den===1?'Usta hamlesi':'Tamam, bu!';$('tvm').innerHTML=`Rakip 36 atışın <b>${tvShots(S)}</b>’inde kırabilir.`;if(son)ktBit(s,yan<3,t,fmt(q.not));else{ding(1);bar({fb:{ok:true,t,x:fmt(q.not)},main:{l:'Zarları at',on:()=>{i++;show();}}});}return;}
      yan++;buzz();const z=tvShots(S),b=q.iyi[0],Sb=b.reduce((Z,[f,t])=>tvMove(Z,f,t),S0),a=tvShots(Sb);bar({fb:{ok:false,t:'Oynanır, ama daha iyisi var',x:den>1?`Ustalar: <b>${tkAd(b)}</b>. ${fmt(q.not)}`:(z>a+3?`Bu halinle rakip 36 atışın ${z}’inde kırar. `:'')+fmt(q.ip||'Yan yana kapı kurabilir misin?')},main:{l:den>1?'Ben de oynayayım':'Bir daha dene',on:bas}});};
    $('tvu').onclick=()=>{if(bit||!hist.length)return;const h=hist.pop();S=h.S;left=h.left;need=h.need;sel=null;ciz();};bas();s._coz=()=>{S=q.iyi[0].reduce((Z,[f,t])=>tvMove(Z,f,t),S0);need=0;den=0;bak();};};
  s._auto=()=>{i=s.tur.length-1;show();s._coz();};show();};
const tvPos=t=>Object.fromEntries(String(t||'').split(' ').filter(Boolean).map(q=>q.split(':').map(Number)));
const TVI={};
ACT.tvtahta=(x,a)=>{const u=JSON.stringify([a.me,a.op,a.hl,a.bm,a.bo]);let I=TVI[u];if(!I){I=TVI[u]=new Image();let v=tvSvg(tvNew({me:tvPos(a.me??'24:2 13:5 8:3 6:5'),op:tvPos(a.op??'1:2 12:5 17:3 19:5'),bm:a.bm||0,bo:a.bo||0}),{lit:new Set(String(a.hl||'').split(' ').filter(Boolean).map(Number))});const st='.tvn{font:700 8px sans-serif;fill:#6b645c;text-anchor:middle}.tvc{font:900 11px sans-serif;text-anchor:middle;fill:#3b2a1c}.tvc.d{fill:#fff}';v=v.replace(/<svg /,'<svg xmlns="http://www.w3.org/2000/svg" width="660" height="480" ').replace(/(<svg[^>]*>)/,`$1<style>${st}</style>`);I.src='data:image/svg+xml;utf8,'+encodeURIComponent(v);}
  if(I.complete&&I.width){const w=a.w||372,h=w*I.height/I.width;x.drawImage(I,-w/2,-h/2,w,h);}if(a.t)aT(x,a.t,0,132,16);};
ACT.tvzar=(x,a)=>{const w=a.w||62,n=Math.round(a.n||1),d=w*0.27;aR(x,-w/2,-w/2,w,w,w*0.2,'#fffdf6');x.strokeStyle='#8a7a62';x.lineWidth=2;x.stroke();for(const [p,q,k] of [[0,0,n%2],[-1,-1,n>1],[1,1,n>1],[1,-1,n>3],[-1,1,n>3],[-1,0,n===6],[1,0,n===6]])if(k)aE(x,'#1d1d22',p*d,q*d,w*0.085);if(a.t)aT(x,a.t,0,w/2+22,19,'#b85a00');};
