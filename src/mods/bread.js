/* ── bakery ────────────────────────────────────────────────────────────────
     dough    flour fixed (s.flour g); water, salt, starter sliders → baker's percentages; goal
              hydration in [s.hmin, s.hmax], salt 1.8–2.2 %, starter in [s.smin, s.smax]
     starter  feed ratio (1:1:1 … 1:10:10) and room temperature → hours to peak; goal window
     ferment  temperature + hours → rise of the dough in a jar; goal rise in [s.lo, s.hi]
     oven     oven °C, minutes, steam → crust colour, core temperature, oven spring
     loaf     the whole bake at once; a loaf cross-section shows the result
     breadq   crumb picture + mcq                                                           */
function hyd(f,w,st){const sf=st/2;return (w+st/2)/(f+sf)*100;}
const dblH=(T,st)=>4*Math.pow(2,(24-T)/7)*Math.sqrt(20/Math.max(5,st));   /* doubling time of a sourdough bulk, hours */
const riseOf=(T,h,st)=>Math.pow(2,h/dblH(T,st));
const RATIOS=[[1,'1:1:1'],[2,'1:2:2'],[5,'1:5:5'],[10,'1:10:10']];
const peakH=(r,T)=>(2.5+Math.log2(1+2*r)*2.2)*Math.pow(2,(26-T)/8);
/* core: a ~900 g loaf heats with a time constant of ~70 min and stops near 99 °C (water); brown: crust colour index */
function ovenRes(T,min,steam){const core=Math.min(99,T-(T-25)*Math.exp(-min/70)),brown=min*Math.max(0,T-150)/700,spring=steam?1:0.55;return {core,brown,spring};}
function crustCol(b){const c=[[0,[236,214,170]],[2,[214,164,96]],[3.5,[170,104,48]],[5,[105,60,30]],[7,[40,26,18]]];let i=0;while(i<c.length-2&&b>c[i+1][0])i++;const [b0,c0]=c[i],[b1,c1]=c[i+1],t=Math.max(0,Math.min(1,(b-b0)/(b1-b0)));return `rgb(${c0.map((v,k)=>Math.round(v+(c1[k]-v)*t)).join(',')})`;}
function feel(H){return H<58?['Taş gibi sert','Yoğurması zor, ekmek sıkı ve kuru olur']:H<66?['Kolay, ele yapışmıyor','Tost ekmeği, simit ve pide hamurları bu aralıkta']:H<74?['Yumuşak, hafif yapışkan','Ev tipi ekşi maya ekmeğinin rahat aralığı']:H<82?['Çok yapışkan','Açık gözenekli ekşi maya somunu; tecrübe ister']:['Çorba gibi','Ciabatta bile buradan zor çıkar'];}
/* dough blob: higher hydration spreads wider and flatter, shine grows */
function doughSvg(H,rise){const sp=Math.max(0.6,Math.min(1.6,(H-50)/25)),w=70*sp*(rise||1)**0.35,h=46/sp*(rise||1)**0.6;
  return `<svg viewBox="0 0 220 120" class="dsvg"><ellipse cx="110" cy="108" rx="100" ry="10" fill="rgba(0,0,0,.12)"/><path d="M${110-w} 104 Q${110-w} ${104-h*1.2} 110 ${104-h*1.25} Q${110+w} ${104-h*1.2} ${110+w} 104Z" fill="#efe1c4" stroke="#d6c39d"/><ellipse cx="${110-w*0.3}" cy="${104-h*0.85}" rx="${w*0.25}" ry="${h*0.12}" fill="#fff" opacity="${Math.min(0.6,Math.max(0,(H-62)/30))}"/></svg>`;}
function jarSvg(rise,st,peak){const L=Math.min(1.12,0.32*rise),y=120-L*92,coll=rise>2.6;
  let b='';const r=rng(7);for(let i=0;i<Math.round(Math.min(rise,3)*9);i++){const x=40+r()*60,yy=y+6+r()*(118-y-8);b+=`<circle cx="${x.toFixed(1)}" cy="${yy.toFixed(1)}" r="${(1+r()*2.5*Math.min(rise,2.4)/2).toFixed(1)}" fill="rgba(255,255,255,.55)"/>`;}
  return `<svg viewBox="0 0 140 130" class="jar"><rect x="32" y="10" width="76" height="112" rx="10" fill="rgba(255,255,255,.35)" stroke="#9aa" stroke-width="2"/>
    <path d="M34 ${coll?y+10:y} ${coll?`Q70 ${y+22} 106 ${y+10}`:`Q70 ${y-10} 106 ${y}`} L106 118 Q106 120 104 120 L36 120 Q34 120 34 118Z" fill="${st?'#efe6cf':'#eadcbc'}"/>${b}
    <line x1="24" x2="32" y1="${120-0.32*92}" y2="${120-0.32*92}" stroke="#888"/><text x="2" y="${123-0.32*92}" font-size="8" fill="currentColor">1×</text>
    <line x1="24" x2="32" y1="${120-0.64*92}" y2="${120-0.64*92}" stroke="#888"/><text x="2" y="${123-0.64*92}" font-size="8" fill="currentColor">2×</text>
    <line x1="24" x2="32" y1="${120-0.96*92}" y2="${120-0.96*92}" stroke="#888"/><text x="2" y="${123-0.96*92}" font-size="8" fill="currentColor">3×</text>${peak?`<text x="70" y="${y-6}" font-size="9" text-anchor="middle" fill="currentColor">${peak}</text>`:''}</svg>`;}
/* loaf cross-section: q.rise (bulk), q.H, q.brown, q.spring, q.core */
function loafSvg(q,seed){const r=rng(seed||3),under=q.rise<1.45,over=q.rise>2.4,raw=q.core<93,ht=(over?30:under?40:46)*(0.75+0.25*q.spring),open=Math.max(0,Math.min(1,(q.H-58)/22));
  let holes='';const n=under?14:over?40:60;for(let i=0;i<n;i++){const a=r()*Math.PI*2,rr=Math.sqrt(r())*0.82,x=110+Math.cos(a)*rr*92,y=80-ht*0.45+Math.sin(a)*rr*ht*0.8;
    const sz=under?(r()<0.25?7+r()*9:1+r()*1.5):over?1+r()*2:(1+r()*3)*(0.6+open*1.4);holes+=`<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="${sz.toFixed(1)}" ry="${(sz*(0.6+r()*0.5)).toFixed(1)}" fill="${raw?'#c9b48c':'#d9c39a'}" opacity=".85"/>`;}
  const col=crustCol(q.brown),ear=q.spring>0.8&&!over;
  return `<svg viewBox="0 0 220 130" class="loaf"><ellipse cx="110" cy="122" rx="104" ry="6" fill="rgba(0,0,0,.15)"/><path d="M8 118 Q12 ${118-ht*2.1} 110 ${118-ht*2.2} Q208 ${118-ht*2.1} 212 118Z" fill="${col}"/>
    <path d="M16 116 Q20 ${116-ht*1.95} 110 ${116-ht*2.05} Q200 ${116-ht*1.95} 204 116Z" fill="${raw?'#efe2c6':'#f6ecd6'}"/><clipPath id="lc${seed}"><path d="M16 116 Q20 ${116-ht*1.95} 110 ${116-ht*2.05} Q200 ${116-ht*1.95} 204 116Z"/></clipPath><g clip-path="url(#lc${seed})">${holes}${raw?'<rect x="60" y="70" width="100" height="40" fill="rgba(200,180,140,.35)"/>':''}</g>
    ${ear?`<path d="M120 ${118-ht*2.2} q14 -9 26 -3" fill="none" stroke="${col}" stroke-width="5" stroke-linecap="round"/>`:''}</svg>`;}
function breadVerdict(q){const t=[];if(q.rise<1.45)t.push('Az mayalanmış: sıkı, nemli, yer yer büyük tüneller.');else if(q.rise>2.4)t.push('Fazla mayalanmış: hamur çöktü, ekmek yassı ve ekşi.');else t.push('Mayalanma tam kıvamında: eşit, açık gözenek.');
  if(q.core<93)t.push('İçi pişmemiş (merkez '+Math.round(q.core)+'°C).');if(q.brown<2)t.push('Kabuk soluk.');else if(q.brown>5)t.push('Kabuk yanık.');if(q.spring<0.8)t.push('Buhar yoktu: kabuk erken sertleşti, ekmek fırında açılamadı.');return t.join(' ');}
let BSID=0;
function grade3(ok,s,tries,failT,failX){if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return true;}
  if(tries===1)cur.tot++;cur.combo=0;buzz();return false;}
Object.assign(R,{
 dough(s){const F=s.flour||500,st=Object.assign({w:300,salt:5,starter:0},s.start);let tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="dwrap"><div id="dv"></div><div class="dfeel" id="df"></div></div><div class="gsum" id="dp"></div>
     <div class="msl"><div class="mrow"><label>Un</label><span></span><output>${F} g</output></div>${slider('dw','Su',F*0.4,F*0.95,5,st.w)}${slider('dsa','Tuz',0,F*0.04,0.5,st.salt)}${s.noStarter?'':slider('dst','Ekşi maya (%100 hidrasyon)',0,F*0.4,5,st.starter)}</div>`;
   const get=()=>{const w=+$('dw').value,sa=+$('dsa').value,sm=s.noStarter?0:+$('dst').value;return {w,sa,sm,H:hyd(F,w,sm),S:sa/(F+sm/2)*100,M:sm/F*100};};
   const draw=()=>{const g=get();$('dwv').textContent=g.w+' g';$('dsav').textContent=fmtN(g.sa)+' g';if(!s.noStarter)$('dstv').textContent=g.sm+' g';const [a,b]=s.noStarter&&g.H>=66?['Pide için fazla sulu','Açınca akar, desen tutmaz']:feel(g.H);
     $('dv').innerHTML=doughSvg(g.H);$('df').innerHTML=`<b>${a}</b><span>${b}</span>`;
     $('dp').innerHTML=`<span>Hidrasyon <b>%${Math.round(g.H)}</b></span><span>Tuz <b>%${fmtN(Math.round(g.S*10)/10)}</b></span>${s.noStarter?'':`<span>Maya <b>%${Math.round(g.M)}</b></span>`}`;return g;};
   ['dw','dsa','dst'].forEach(k=>$(k)&&$(k).addEventListener('input',draw));draw();
   const check=()=>{tries++;const g=draw(),bad=[];if(g.H<s.hmin-0.5||g.H>s.hmax+0.5)bad.push(`Hidrasyon %${s.hmin}–${s.hmax} olmalı; şu an %${Math.round(g.H)}.`);
     if(g.S<1.75||g.S>2.25)bad.push(`Tuz unun %1,8–2,2’si olmalı; şu an %${fmtN(Math.round(g.S*10)/10)}.`);if(!s.noStarter&&(g.M<(s.smin||0)-0.5||g.M>(s.smax||100)+0.5))bad.push(`Ekşi maya unun %${s.smin}–${s.smax}’i olmalı.`);
     if(grade3(!bad.length,s,tries))return;bar({fb:{ok:false,t:'Tarif tutmadı',x:esc(bad.join(' '))+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Hamuru tart',on:check}});},
 starter(s){let ri=s.start?.ri??0,T=s.start?.T??24,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="stw"><div id="sj"></div><div class="sinfo" id="si"></div></div>
     <p class="q">Besleme oranı (maya : un : su)</p><div class="seg" id="sr">${RATIOS.map(([r,l],i)=>`<button class="sgb" data-i="${i}" aria-pressed="${i===ri}">${l}</button>`).join('')}</div><div class="msl">${slider('stt','Oda sıcaklığı',16,30,1,T)}</div>`;
   const draw=()=>{T=+$('stt').value;$('sttv').textContent=T+' °C';const p=peakH(RATIOS[ri][0],T),fh=s.feedAt||22,at=(fh+p)%24;
     $('sj').innerHTML=jarSvg(2.4,1,'tepe');$('si').innerHTML=`<span>Besleme <b>${String(fh).padStart(2,'0')}:00</b></span><span>Tepeye çıkış <b>~${hhmm(p)}</b> sonra</span><span>Saat <b>${String(Math.floor(at)).padStart(2,'0')}:${String(Math.round(at%1*6)*10%60).padStart(2,'0')}</b></span>`;
     stage.querySelectorAll('.sgb').forEach((b,i)=>b.setAttribute('aria-pressed',i===ri));return p;};
   stage.querySelectorAll('.sgb').forEach(b=>b.onclick=()=>{ri=+b.dataset.i;gizle();});const gizle=()=>{draw();$('sj').innerHTML=jarSvg(1,1);$('si').innerHTML=`<span>Besleme <b>${String(s.feedAt||22).padStart(2,'0')}:00</b></span><span>Tepe ne zaman? <b>?</b></span>`;};$('stt').addEventListener('input',gizle);gizle();
   const check=()=>{tries++;const p=draw(),ok=p>=s.lo&&p<=s.hi;if(grade3(ok,s,tries))return;
     bar({fb:{ok:false,t:p<s.lo?'Çok erken tepe yapıyor':'Çok geç tepe yapıyor',x:`Tepe ${hhmm(p)} sonra; hedef ${s.lo}–${s.hi} saat.`+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Besle',on:check}});},
 ferment(s){const id=++BSID,stp=s.starter??20;let T=s.start?.T??22,h=s.start?.h??2,tries=0,anim=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="stw"><div id="fj"></div><div class="sinfo" id="fi"></div></div><div class="msl">${slider('ft','Hamurun sıcaklığı',16,32,1,T)}${slider('fh','Süre',0.5,16,0.5,h)}</div>`;
   const draw=(hh)=>{T=+$('ft').value;h=+$('fh').value;$('ftv').textContent=T+' °C';$('fhv').textContent=fmtN(h)+' saat';const x=hh??h,r=riseOf(T,x,stp);
     $('fj').innerHTML=jarSvg(r,0);$('fi').innerHTML=`<span>Hamur <b>${fmtN(Math.round(r*10)/10)} katına</b> çıktı</span><span>Bu sıcaklıkta ikiye katlanma <b>~${hhmm(dblH(T,stp))}</b></span>${r>2.6?'<span class="mno">Çöktü: gaz kaçtı, gluten yoruldu</span>':''}`;return r;};
   const play=()=>{cancelAnimationFrame(anim);let t0=0;const fr=ts=>{if(id!==BSID||!$('fj'))return;if(!t0)t0=ts;const k=Math.min(1,(ts-t0)/1400);draw(h*k);if(k<1)anim=requestAnimationFrame(fr);};anim=requestAnimationFrame(fr);};
   if(s.fixH){$('fh').value=s.fixH;$('fh').disabled=true;}const bekle=()=>{cancelAnimationFrame(anim);draw(0);$('fi').innerHTML='<span>Hamur yeni karıştı. Kararını ver, sonra bekle.</span>';};['ft','fh'].forEach(k=>$(k).addEventListener('input',bekle));bekle();
   const check=()=>{tries++;const r=Math.round(draw()*10)/10,ok=r>=s.lo&&r<=s.hi&&(!s.maxH||h<=s.maxH);play();if(grade3(ok,s,tries))return;
     bar({fb:{ok:false,t:r<s.lo?'Az mayalandı':r>s.hi?'Fazla mayalandı':'Çok uzun sürdü',x:(r<s.lo||r>s.hi?`Hamur ${fmtN(r)} katına çıktı${r>2.6?', sonra çöktü':''}; hedef ${fmtN(s.lo)}–${fmtN(s.hi)} katı.`:`En fazla ${s.maxH} saatin var.`)+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Mayalandır',on:check}});},
 oven(s){let T=s.start?.T??200,m=s.start?.m??25,steam=!!s.start?.steam,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div id="ol"></div><div class="gsum" id="os"></div>
     <div class="msl">${slider('ot','Fırın',160,260,10,T)}${slider('om','Süre',10,70,5,m)}</div><button class="toggle tri" id="osm" aria-pressed="${steam}">Buhar: kapaklı tencere, ilk 20 dk</button>`;
   const q0=()=>({rise:s.rise||1.9,H:s.H||72});
   const draw=()=>{T=+$('ot').value;m=+$('om').value;$('otv').textContent=T+' °C';$('omv').textContent=m+' dk';const o=ovenRes(T,m,steam),q=Object.assign(q0(),o);
     $('ol').innerHTML=loafSvg(q,5);$('os').innerHTML=`<span>Merkez <b class="${o.core>=96?'mok':'mno'}">${Math.round(o.core)} °C</b></span><span>Kabuk <b>${o.brown<2?'soluk':o.brown<3.5?'altın sarısı':o.brown<5?'koyu, karamelize':'yanık'}</b></span>${s.needSteam?`<span>Fırında açılma <b>${steam?'iyi':'zayıf'}</b></span>`:''}`;return o;};
   ['ot','om'].forEach(k=>$(k).addEventListener('input',draw));const cig=()=>{draw();$('ol').innerHTML=loafSvg(Object.assign(q0(),{brown:0,core:98,spring:0.6}),5);$('os').innerHTML='<span>Hamur fırına girmeyi bekliyor.</span>';};['ot','om'].forEach(k=>$(k).addEventListener('input',cig));$('osm').onclick=()=>{steam=!steam;$('osm').setAttribute('aria-pressed',steam);cig();};cig();
   const check=()=>{tries++;const o=draw(),bad=[];if(o.core<96)bad.push('İçi pişmedi: merkez en az 96 °C olmalı.');const want=s.crust||[2,5];if(o.brown<want[0])bad.push('Kabuk fazla soluk.');if(o.brown>want[1])bad.push('Kabuk fazla koyu.');if(s.needSteam&&!steam)bad.push('Buhar olmadan ekmek açılamadı.');
     if(grade3(!bad.length,s,tries))return;bar({fb:{ok:false,t:'Fırından çıkanlar',x:esc(bad.join(' '))+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar pişir',on:check}});};
   bar({main:{l:'Pişir',on:check}});},
 loaf(s){let tries=0;const st=Object.assign({lw:330,lt:22,lh:3,lo:200,lm:30},s.start);let steam=false;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div id="lf"></div><p class="note" id="lv"></p>
     <div class="msl">${slider('lw','Su (500 g un, 100 g ekşi maya)',250,450,10,st.lw)}${slider('lt','Mayalanma sıcaklığı',18,30,1,st.lt)}${slider('lh','Mayalanma süresi',1,14,0.5,st.lh)}${slider('lo','Fırın',180,260,10,st.lo)}${slider('lm','Pişirme süresi',15,70,5,st.lm)}</div><button class="toggle tri" id="lsm" aria-pressed="false">Buhar</button>`;
   const get=()=>{const v={};['lw','lt','lh','lo','lm'].forEach(k=>v[k]=+$(k).value);const H=hyd(500,v.lw,100),rise=riseOf(v.lt,v.lh,20),o=ovenRes(v.lo,v.lm,steam);return Object.assign({H,rise},o,v);};
   const draw=()=>{const q=get();$('lwv').textContent=q.lw+' g · %'+Math.round(q.H);$('ltv').textContent=q.lt+' °C';$('lhv').textContent=fmtN(q.lh)+' sa · '+fmtN(Math.round(q.rise*10)/10)+'×';$('lov').textContent=q.lo+' °C';$('lmv').textContent=q.lm+' dk';
     $('lf').innerHTML=loafSvg(ac?q:{rise:1.9,H:72,brown:0,core:98,spring:0.6},9);if(!ac)$('lhv').textContent=fmtN(q.lh)+' saat';return q;};let ac=false;
   ['lw','lt','lh','lo','lm'].forEach(k=>$(k).addEventListener('input',()=>{ac=false;draw();$('lv').textContent='';}));$('lsm').onclick=()=>{steam=!steam;$('lsm').setAttribute('aria-pressed',steam);draw();};draw();
   s._steam=v=>{steam=v;$('lsm').setAttribute('aria-pressed',v);draw();};
   const check=()=>{tries++;ac=true;const q=draw(),ok=q.H>=68&&q.H<=78&&q.rise>=1.5&&q.rise<=2.3&&q.core>=96&&q.brown>=2&&q.brown<=5&&steam&&q.lh<=(s.maxH||99);
     $('lv').textContent=breadVerdict(q)+(q.H<68?' Hamur sıkı (%'+Math.round(q.H)+'): gözenek kapalı.':q.H>78?' Hamur çok sulu: şekil tutmadı.':'');
     if(grade3(ok,s,tries))return;bar({fb:{ok:false,t:'Somun hedefi tutmadı',x:'Notlara bak ve bir şeyi değiştir.'+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar pişir',on:check}});};
   bar({main:{l:'Ekmeği pişir ve kes',on:check}});},
 breadq(s){const {o,a}=shuf(s);choice(o,a,s.ex,`<h2>${esc(s.q)}</h2><div class="bq">${loafSvg(Object.assign({rise:1.9,H:72,core:98,brown:3,spring:1},s.look),s.seed||4)}</div>`);}
});
HERO.bread={html:()=>`<div class="hbread">${loafSvg({rise:1.9,H:74,core:98,brown:3.6,spring:1},2)}</div>`,bind:()=>{}};
/* hamur: a dough. kab 1..2.6 rise, yay 0..1 how much it spreads, iz 0..1 depth of a finger mark, ger 1 tight skin lines, kat 1 being folded, delik 1 bubbles */
ACT.hamur=(x,a)=>{const k=Math.cbrt(a.kab||1),w=74*k*(1+(a.yay||0)*0.55),h=86*k*(1-(a.yay||0)*0.5)*(a.kab>2.45?0.72:1);x.fillStyle='#efe1c4';x.strokeStyle='#cdb68b';x.lineWidth=3;x.beginPath();x.moveTo(-w,0);x.bezierCurveTo(-w*1.1,-h*0.9,-w*0.5,-h*1.12,0,-h*1.1);x.bezierCurveTo(w*0.5,-h*1.12,w*1.1,-h*0.9,w,0);x.closePath();x.fill();x.stroke();
  if(a.delik)for(let i=0;i<14;i++)aE(x,'rgba(190,160,110,.45)',-w*0.75+(i*41)%Math.max(1,w*1.5),-8-((i*29)%Math.max(1,h*0.85)),1.5+(i%4)*k);if(a.ger)for(const s of [-1,0,1]){x.strokeStyle='#d9c598';x.lineWidth=2;x.beginPath();x.moveTo(s*w*0.55,-6);x.quadraticCurveTo(s*w*0.5,-h*0.7,0,-h*1.02);x.stroke();}
  if(a.iz){aE(x,'#cdb68b',0,-h*1.06+4,15,5+a.iz*13);aR(x,-9,-h*1.1-56+a.iz*14,18,60,9,'#e2ad88');}if(a.kat){aP(x,'#e3cfa2',[[w*0.95,-h*0.2],[w*0.7,-h*0.95],[-w*0.2,-h*1.18],[w*0.1,-h*0.6]]);aL(x,'#cdb68b',3,[[w*0.7,-h*0.95],[-w*0.2,-h*1.18]]);}if(a.cizik)aL(x,'#a8824a',5,[[-w*0.5,-h*0.96],[w*0.45,-h*0.9]]);if(a.t)aT(x,a.t,0,22,a.z1||15);};
/* kavanoz: sourdough jar, kab 0.6..2.6 level, kabar 1 bubbles, sivi 1 grey liquid on top */
ACT.kavanoz=(x,a)=>{const h=36*(a.kab||1),K=(a.T||0);aR(x,-42,-128,84,128,12,'rgba(200,220,232,.35)');aR(x,-37,-4-h,74,h,6,a.c||'#e8d6ad');aE(x,a.c||'#e8d6ad',0,-4-h,37,a.kab>1.6?7:3);if(a.kabar)for(let i=0;i<16;i++){const u=(K*0.18+i/16)%1;aE(x,'rgba(255,255,255,.75)',-30+(i*17)%60,-8-u*h*0.92,1.5+(i%3)*1.4);}if(a.sivi)aR(x,-37,-11-h,74,8,2,'#8a8578');
  x.strokeStyle='#9fb0ba';x.lineWidth=4;x.beginPath();x.roundRect(-42,-128,84,128,12);x.stroke();aR(x,-46,-138,92,13,4,'#c9a24a');if(a.serit!==0)aL(x,'#c0392b',3,[[-46,-40],[46,-40]]);if(a.t)aT(x,a.t,0,22,a.z1||15);};
/* somunk: a baked loaf cut in half; the look of loafSvg on the stage: rise, H, brown, core, spring */
ACT.somunk=(x,a)=>{const q={rise:a.rise??1.9,H:a.H??74,brown:a.brown??3.4,core:a.core??98,spring:a.spring??1},u=JSON.stringify(q);let I=BIMG[u];if(!I){I=BIMG[u]=new Image();I.src='data:image/svg+xml;utf8,'+encodeURIComponent(loafSvg(q,4).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" width="440" height="260" '));}if(I.complete&&I.width)x.drawImage(I,-110,-124,220,130);if(a.t)aT(x,a.t,0,24,a.z1||15);};
const BIMG={};
