/* ── circuit board ─────────────────────────────────────────────────────────
     board  4×3 node grid, 17 edges (9 horizontal, then 8 vertical). Pick a part from the
            palette (counts in s.parts), tap an edge to place it; tap a battery/LED to flip it,
            a switch to toggle it. Nodal analysis (battery = 6 V with 0.5 Ω inside, bulb 12 Ω,
            LED 2 V + 15 Ω, fuse 1 A) runs on every change; current shown as moving dashes.
            goals: light | series | parallel | switch | and | or | led
            s.fixed: [[edge, part, flip]] pre-placed and locked; s.sol: [[edge, part, flip]]   */
const BC=4,BRW=3,BSP=80,BM=40;
const BEDGES=(()=>{const e=[];for(let r=0;r<BRW;r++)for(let c=0;c<BC-1;c++)e.push([r*BC+c,r*BC+c+1]);for(let r=0;r<BRW-1;r++)for(let c=0;c<BC;c++)e.push([r*BC+c,(r+1)*BC+c]);return e;})();
const bxy=n=>[BM+(n%BC)*BSP,BM+Math.floor(n/BC)*BSP];
const PARTN={wire:'Kablo',bulb:'Ampul',battery:'Pil',switch:'Anahtar',res:'Direnç',led:'LED',fuse:'Sigorta',erase:'Sil'};
/* solve: parts {e,p,flip,on,blown} → {v, I per part, short} */
function bSolve(parts){const N=BC*BRW;let leds=parts.map(()=>true);let out=null;
  for(let it=0;it<6;it++){const G=Array.from({length:N},()=>new Float64Array(N)),J=new Float64Array(N);
    const addG=(a,b,g)=>{G[a][a]+=g;G[b][b]+=g;G[a][b]-=g;G[b][a]-=g;};
    parts.forEach((q,i)=>{const [a,b]=BEDGES[q.e];if(q.p==='wire'||(q.p==='switch'&&q.on)||(q.p==='fuse'&&!q.blown))addG(a,b,1000);
      else if(q.p==='bulb')addG(a,b,1/12);else if(q.p==='res')addG(a,b,1/(q.r||220));
      else if(q.p==='battery'){const [m,p]=q.flip?[b,a]:[a,b];addG(m,p,2);J[p]+=6*2;J[m]-=6*2;}
      else if(q.p==='led'&&leds[i]&&!q.blown){const [an,ca]=q.flip?[b,a]:[a,b];addG(an,ca,1/15);J[an]+=2/15;J[ca]-=2/15;}});
    for(let k=0;k<N;k++)G[k][k]+=1e-9;G[0][0]+=1e-6;
    /* gaussian elimination */
    const A=G.map((r,i)=>[...r,J[i]]);for(let c=0;c<N;c++){let p=c;for(let r=c+1;r<N;r++)if(Math.abs(A[r][c])>Math.abs(A[p][c]))p=r;[A[c],A[p]]=[A[p],A[c]];const d=A[c][c]||1e-12;
      for(let r=0;r<N;r++){if(r===c)continue;const f=A[r][c]/d;if(f)for(let k=c;k<=N;k++)A[r][k]-=f*A[c][k];}}
    const v=A.map((r,i)=>r[N]/(r[i]||1e-12));
    const I=parts.map((q,i)=>{const [a,b]=BEDGES[q.e],dv=v[a]-v[b];if(q.p==='wire'||(q.p==='switch'&&q.on)||(q.p==='fuse'&&!q.blown))return dv*1000;if(q.p==='bulb')return dv/12;if(q.p==='res')return dv/(q.r||220);
      if(q.p==='battery'){const [m,p]=q.flip?[b,a]:[a,b];return (6-(v[p]-v[m]))*2*(q.flip?-1:1);}
      if(q.p==='led'){const [an,ca]=q.flip?[b,a]:[a,b];const vd=v[an]-v[ca];return leds[i]&&!q.blown&&vd>2?(vd-2)/15*(q.flip?-1:1):0;}return 0;});
    let changed=false;parts.forEach((q,i)=>{if(q.p!=='led')return;const [an,ca]=q.flip?[BEDGES[q.e][1],BEDGES[q.e][0]]:BEDGES[q.e],on=v[an]-v[ca]>2;if(on!==leds[i]){leds[i]=on;changed=true;}});
    out={v,I};if(!changed)break;}
  return out;}
function bEval(parts){let r=bSolve(parts),blown=false;
  for(let k=0;k<3;k++){let ch=false;parts.forEach((q,i)=>{if(q.p==='fuse'&&!q.blown&&Math.abs(r.I[i])>1){q.blown=true;ch=true;blown=true;}if(q.p==='led'&&!q.blown&&Math.abs(r.I[i])>0.04){q.blown=true;ch=true;}});if(!ch)break;r=bSolve(parts);}
  const st=parts.map((q,i)=>{const I=Math.abs(r.I[i]);return q.p==='bulb'?{I,br:Math.min(1.4,I*I*12/3)}:q.p==='led'?{I,br:q.blown?0:Math.min(1,I/0.02)}:{I};});
  const short=parts.some((q,i)=>q.p==='battery'&&Math.abs(r.I[i])>4);return {st,short,blown,v:r.v};}
function partSvg(q,s,i){const [a,b]=BEDGES[q.e],[x1,y1]=bxy(a),[x2,y2]=bxy(b),cx=(x1+x2)/2,cy=(y1+y2)/2,rot=y1===y2?0:90,I=s?s.I:0;
  const segs=[];let g='';const L=(x1,x2)=>{segs.push([x1,x2]);return `<line x1="${x1}" x2="${x2}" y1="0" y2="0" class="wr"/>`;};
  if(q.p==='wire')g=L(-40,40);
  else if(q.p==='bulb'){const br=s?s.br:0;g=L(-40,-14)+L(14,40)+(br>0.03?`<circle r="${16+br*14}" fill="#ffd257" opacity="${Math.min(0.85,br*0.8)}"/>`:'')+`<circle r="13" fill="${br>0.03?'#fff6c8':'#f3f3f3'}" stroke="#555" stroke-width="2"/><path d="M-6 4 q3 -10 6 0 q3 -10 6 0" fill="none" stroke="${br>0.03?'#e08a00':'#888'}" stroke-width="1.6" transform="rotate(${-rot})"/>`;}
  else if(q.p==='battery'){const f=q.flip?-1:1;g=L(-40,-6)+L(6,40)+`<rect x="-20" y="-16" width="40" height="32" rx="4" fill="#2b2b2b"/><rect x="${f>0?8:-20}" y="-16" width="12" height="32" rx="3" fill="#d4a017"/><text x="${f>0?14:-14}" y="5" font-size="13" font-weight="800" text-anchor="middle" fill="#2b2b2b" transform="rotate(${-rot} ${f>0?14:-14} 0)">+</text><text x="${f>0?-10:10}" y="5" font-size="13" font-weight="800" text-anchor="middle" fill="#fff" transform="rotate(${-rot} ${f>0?-10:10} 0)">−</text><text x="0" y="30" font-size="11" font-weight="800" text-anchor="middle" fill="currentColor" transform="rotate(${-rot} 0 24)">6 V</text>`;}
  else if(q.p==='switch')g=L(-40,-14)+L(14,40)+`<circle cx="-14" r="3" fill="#333"/><circle cx="14" r="3" fill="#333"/><line x1="-14" y1="0" x2="${q.on?14:10}" y2="${q.on?0:-16}" stroke="#333" stroke-width="3" stroke-linecap="round"/>`;
  else if(q.p==='res')g=L(-40,-18)+L(18,40)+`<path d="M-18 0 l3 -7 l6 14 l6 -14 l6 14 l6 -14 l6 14 l3 -7" fill="none" stroke="#7a4a24" stroke-width="2.2"/><text y="-12" font-size="9" text-anchor="middle" fill="currentColor" transform="rotate(${-rot} 0 -12)">${q.r||220} Ω</text>`;
  else if(q.p==='led'){const f=q.flip?-1:1,br=s?s.br:0;g=L(-40,-10)+L(10,40)+(br>0.05?`<circle r="${14+br*10}" fill="#ff3b3b" opacity="${0.25+br*0.4}"/>`:'')+`<path d="M${-9*f} -9 L${9*f} 0 L${-9*f} 9Z" fill="${q.blown?'#555':br>0.05?'#ff5252':'#c33'}" stroke="#600"/><line x1="${9*f}" x2="${9*f}" y1="-9" y2="9" stroke="#600" stroke-width="2.5"/>${q.blown?'<text y="-14" font-size="11" text-anchor="middle">💥</text>':''}`;}
  else if(q.p==='fuse')g=L(-40,-14)+L(14,40)+`<rect x="-14" y="-6" width="28" height="12" rx="3" fill="#fff" stroke="#555"/>${q.blown?'<path d="M-10 0 l6 -3 M10 0 l-6 3" stroke="#c33" stroke-width="2"/>':'<line x1="-14" x2="14" y1="0" y2="0" stroke="#555" stroke-width="1.5"/>'}`;
  const flow=I>0.002&&q.p!=='battery'?segs.map(([a,b])=>`<line x1="${a}" x2="${b}" y1="0" y2="0" class="flow" style="animation-duration:${Math.max(0.25,Math.min(3,0.6/I))}s"/>`).join(''):'';
  return `<g class="pt${q.fixed?' fx':''}" transform="translate(${cx} ${cy}) rotate(${rot})">${g}${flow}</g>`;}
let BDSID=0;
R.board=function(s){const id=++BDSID,stock=Object.assign({},s.parts||{});let tool=Object.keys(stock)[0]||'wire',parts=(s.fixed||[]).map(([e,p,f])=>({e,p,flip:!!f,on:false,fixed:true,r:s.r})).concat((s.pre||[]).map(([e,p,f])=>({e,p,flip:!!f,on:false,r:s.r})));let tries=0;
  const left=k=>(stock[k]||0)-parts.filter(q=>q.p===k&&!q.fixed).length;
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="bdw"><svg viewBox="0 0 320 240" class="bd" id="bd"></svg><div class="bdmsg" id="bm"></div></div><div class="pal" id="pl"></div><p class="note" id="bn">${s.tip?fmt(s.tip):'Bir parça seç, sonra iki nokta arasına dokun. Pile ya da LED’e dokunmak yönünü çevirir, anahtara dokunmak açıp kapar.'}</p>`;
  const pal=()=>{$('pl').innerHTML=Object.keys(stock).concat(['erase']).map(k=>`<button class="pb" data-k="${k}" aria-pressed="${tool===k}">${PARTN[k]}${k!=='erase'?` <i>${left(k)}</i>`:''}</button>`).join('');
    $('pl').querySelectorAll('.pb').forEach(b=>b.onclick=()=>{tool=b.dataset.k;pal();});};
  const draw=()=>{parts.forEach(q=>{if(q.p==='fuse'||q.p==='led')q.blown=false;});const ev=bEval(parts);s._ev=ev;
    let g=`<rect width="320" height="240" rx="14" fill="#f4efe4"/>`;for(let n=0;n<BC*BRW;n++){const [x,y]=bxy(n);g+=`<circle cx="${x}" cy="${y}" r="5" fill="#b9ad96"/>`;}
    g+=parts.map((q,i)=>partSvg(q,ev.st[i],i)).join('');
    g+=BEDGES.map(([a,b],e)=>{const [x1,y1]=bxy(a),[x2,y2]=bxy(b);return `<line class="edge" data-e="${e}" x1="${x1+(x2-x1)*0.15}" y1="${y1+(y2-y1)*0.15}" x2="${x2-(x2-x1)*0.15}" y2="${y2-(y2-y1)*0.15}"/>`;}).join('');
    $('bd').innerHTML=g;$('bd').querySelectorAll('.edge').forEach(el=>el.addEventListener('click',()=>tapEdge(+el.dataset.e)));
    $('bm').textContent=ev.short?'Kısa devre! Pil ısınıyor.':ev.blown?'Sigorta attı.':parts.some(q=>q.p==='led'&&q.blown)?'LED yandı: akım çok yüksek.':'';$('bm').className='bdmsg'+(ev.short||ev.blown?' bad':'');
    pal();return ev;};
  const tapEdge=e=>{if(id!==BDSID)return;const k=parts.findIndex(q=>q.e===e);
    if(k>=0){const q=parts[k];if(tool==='erase'){if(!q.fixed)parts.splice(k,1);}else if(q.p==='switch')q.on=!q.on;else if((q.p==='battery'||q.p==='led')&&!q.fixed)q.flip=!q.flip;else if(!q.fixed&&q.p!==tool&&left(tool)>0){parts[k]={e,p:tool,flip:false,on:false,r:s.r};}}
    else if(tool!=='erase'&&left(tool)>0)parts.push({e,p:tool,flip:false,on:false,r:s.r});
    if(SOUND&&A())tok();draw();$('bn').textContent='';};
  const lit=(ev,p)=>parts.map((q,i)=>q.p===p?ev.st[i].br:null).filter(x=>x!==null);
  const withSw=st=>{const sw=parts.filter(q=>q.p==='switch'),keep=sw.map(q=>q.on);sw.forEach((q,i)=>q.on=st[i]);const ev=bEval(parts);sw.forEach((q,i)=>q.on=keep[i]);parts.forEach(q=>{if(q.p==='fuse'||q.p==='led')q.blown=false;});return ev;};
  const check=()=>{tries++;const ev=draw(),bl=lit(ev,'bulb'),g=s.goal;let ok=false,why='';const need=s.bulbs||1,sw=parts.filter(q=>q.p==='switch').length;
    if(ev.short){why='Pilin iki ucu doğrudan kabloyla birleşmiş: akım ampule uğramadan pile dönüyor.';}
    else if(g==='light'){ok=bl.length>=need&&bl.every(b=>b>0.5);why=bl.length<need?'Ampulü devreye koy.':'Akım bir halka çizerek pile geri dönmeli.';}
    else if(g==='series'){ok=bl.length===2&&bl.every(b=>b>0.05&&b<0.4);why=bl.length<2?'İki ampulü de kullan.':bl.some(b=>b>=0.4)?'Ampuller fazla parlak: akım iki ampulden de sırayla geçmeli.':'İki ampul de yanmalı.';}
    else if(g==='parallel'){ok=bl.length===2&&bl.every(b=>b>0.7);why=bl.length<2?'İki ampulü de kullan.':'İki ampul de tam parlak yanmalı: her biri pile kendi yolundan bağlansın.';}
    else if(g==='switch'||g==='and'||g==='or'){const n=g==='switch'?1:2;if(sw<n){why=`${n} anahtar kullan.`;}else{const T=n===1?[[false],[true]]:[[false,false],[true,false],[false,true],[true,true]];
        const want=st=>g==='switch'?st[0]:g==='and'?st[0]&&st[1]:st[0]||st[1];ok=T.every(st=>{const e=withSw(st),b=lit(e,'bulb');return b.length>=1&&!e.short&&(want(st)?b.every(x=>x>0.5):b.every(x=>x<0.05));});
        why=g==='switch'?'Anahtar kapalıyken yanmalı, açıkken sönmeli.':g==='and'?'Ampul sadece iki anahtar da kapalıyken yanmalı.':'Anahtarlardan herhangi biri kapanınca yanmalı.';}}
    else if(g==='led'){const L=parts.map((q,i)=>q.p==='led'?[q,ev.st[i]]:null).filter(Boolean);ok=L.length&&L.every(([q,x])=>!q.blown&&x.I>0.005&&x.I<=0.04);
      why=!L.length?'LED’i devreye koy.':L.some(([q])=>q.blown)?'LED yandı: önüne direnç koy.':'LED yanmıyor: yönünü kontrol et (üçgenin ucu akımın gittiği yön).';}
    draw();
    if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:'Devre istediğimiz gibi çalışmıyor',x:esc(why)+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
    draw();bar({main:{l:'Devreyi dene',on:check}});};
HERO.circuit={html:()=>{const parts=[{e:9,p:'battery',flip:true},{e:0,p:'wire'},{e:10,p:'bulb'},{e:3,p:'wire'},{e:1,p:'wire'},{e:11,p:'bulb'},{e:4,p:'wire'}],ev=bEval(parts);
  return `<div class="hcirc"><svg viewBox="8 8 224 144" width="270">${parts.map((q,i)=>partSvg(q,ev.st[i],i)).join('')}</svg></div>`;},bind:()=>{}};
