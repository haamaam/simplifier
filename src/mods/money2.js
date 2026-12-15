/* ── Money exercises (para course) ─────────────────────────────────────────
     mnstmt    a card statement: pick a category chip, tap rows to file them; live totals.
               s.cats [{k,n}], s.rows [[date, shop, amount, catKey]]. Done when every row is
               filed right; then the totals, biggest first, with the count of small spends.
     mncut     yearly saving plan: toggle cuts; each has a monthly saving (m), a one-off cost
               (once) and a pain score. Goal: yearly saving ≥ s.goal with pain ≤ s.pain.
     mnspread  split 100.000 ₺ between one share, ten shares, an index fund and a deposit;
               500 seeded decades (or s.years) → histogram, worst 10 %, median, chance to lose.
               Goal s.goal {p10, med}. A simplified model, not a forecast.
     bot: s._auto() fills in s.sol (mncut / mnspread) or files every row (mnstmt).            */
/*MNCORE*/
/* seeded random so every phone and the validator see the same 500 decades */
function mnRng(seed){let a=seed>>>0;return()=>{a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};}
function mnGauss(r){let u=0,v=0;while(!u)u=r();v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);}
/* yearly real returns: mean, spread, yearly chance of a collapse and what is left after it */
const MNA=[{k:'one',n:'Tek şirketin hissesi',m:0.08,sd:0.4,crash:0.03,left:0.15},{k:'ten',n:'10 farklı şirketin hissesi',m:0.065,sd:0.24,crash:0,left:1},{k:'idx',n:'Endeks fonu (yüzlerce şirket)',m:0.06,sd:0.16,crash:0,left:1},{k:'dep',n:'Mevduat',m:0.005,sd:0.02,crash:0,left:1}];
function mnSpread(w,o){o=o||{};const N=o.n||500,Y=o.years||10,r=mnRng(o.seed||7),out=[];
  for(let i=0;i<N;i++){const v=MNA.map(()=>1);for(let y=0;y<Y;y++){const mkt=mnGauss(r);MNA.forEach((a,j)=>{const z=a.k==='dep'?mnGauss(r):0.7*mkt+0.71*mnGauss(r);let g=a.m+a.sd*z;if(a.crash&&r()<a.crash)g=a.left-1;v[j]*=Math.max(0.05,1+g);});}
    out.push(MNA.reduce((s,a,j)=>s+(w[a.k]||0)/100*v[j],0)*100000);}
  out.sort((a,b)=>a-b);const q=p=>out[Math.min(N-1,Math.floor(p*N))];return{vals:out,p10:q(0.1),med:q(0.5),p90:q(0.9),lose:out.filter(x=>x<100000).length/N};}
function mnSpreadOk(w,G){const r=mnSpread(w,{years:G.years});if(G.p10&&r.p10<G.p10)return'p10';if(G.med&&r.med<G.med)return'med';return'';}
/* cuts: yearly saving and pain of a chosen set */
function mnCut(items,on){let y=0,p=0;items.forEach((it,i)=>{if(on[i]){y+=(it.m||0)*12-(it.once||0);p+=it.pain||0;}});return{y,p};}
/*MNCORE-END*/
let MNSID=0;
R.mnstmt=function(s){const id=++MNSID,cat={};let pen=s.cats[0].k,tries=0,won=false;
  const tot=()=>{const t={};s.rows.forEach((r,i)=>{if(cat[i])t[cat[i]]=(t[cat[i]]||0)+r[2];});return t;};
  const draw=()=>{const t=tot(),mx=Math.max(1,...Object.values(t));
    $('mnc').innerHTML=s.cats.map(c=>`<button class="mnch${c.k===pen?' on':''}" data-k="${c.k}"><b>${esc(c.n)}</b><span>${t[c.k]?TL(t[c.k]):'—'}</span><i style="width:${(t[c.k]||0)/mx*100}%"></i></button>`).join('');
    $('mnr').innerHTML=s.rows.map((r,i)=>{const c=s.cats.find(c=>c.k===cat[i]);return`<button class="mnrow${cat[i]?' f':''}" data-i="${i}"><small>${esc(r[0])}</small><span>${esc(r[1])}</span><b>${TL(r[2])}</b><em>${c?esc(c.n):'?'}</em></button>`;}).join('');
    $('mnn').textContent=`${Object.keys(cat).length} / ${s.rows.length} satır`;
    stage.querySelectorAll('.mnch').forEach(b=>b.onclick=()=>{pen=b.dataset.k;draw();});
    stage.querySelectorAll('.mnrow').forEach(b=>b.onclick=()=>{if(won||MNSID!==id)return;const i=+b.dataset.i;cat[i]=cat[i]===pen?undefined:pen;if(!cat[i])delete cat[i];draw();if(Object.keys(cat).length===s.rows.length)bar({main:{l:'Kontrol et',on:check},alt:{l:'Şimdilik geç',on:pass}});});};
  const check=()=>{tries++;const bad=s.rows.map((r,i)=>cat[i]!==r[3]?i:-1).filter(i=>i>=0);
    if(!bad.length){won=true;const t=tot(),top=Object.entries(t).sort((a,b)=>b[1]-a[1]),small=s.rows.filter(r=>r[2]<=(s.small||200)),sm=small.reduce((a,r)=>a+r[2],0);
      $('mns').innerHTML=`<p><b>Ayın toplamı ${TL(s.rows.reduce((a,r)=>a+r[2],0))}.</b> En büyükten küçüğe:</p><ol>${top.map(([k,v])=>`<li>${esc(s.cats.find(c=>c.k===k).n)}: <b>${TL(v)}</b></li>`).join('')}</ol><p>${small.length} harcama ${TL(s.small||200)} ya da altında. Hepsi birlikte <b>${TL(sm)}</b>.</p>`;
      grade2(true,s,[],tries);return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bad.forEach(i=>{const e=stage.querySelector(`.mnrow[data-i="${i}"]`);if(e)e.classList.add('bad');});
    bar({fb:{ok:false,t:`${bad.length} satır yanlış kategoride`,x:'Kırmızı satırlara bir daha bak: dükkânın adı ne satıyor?'},alt:{l:'Şimdilik geç',on:pass},main:{l:'Düzelttim',on:()=>{stage.querySelectorAll('.mnrow.bad').forEach(e=>e.classList.remove('bad'));check();}}});};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><p class="hfcue">Önce üstten bir kategori seç, sonra o kategoriye giren satırlara dokun.</p><div class="mncs" id="mnc"></div><div class="mnst"><div class="mnsh">KART EKSTRESİ <span id="mnn"></span></div><div id="mnr"></div></div><div class="mnsum" id="mns"></div>`;
  draw();s._auto=()=>{s.rows.forEach((r,i)=>cat[i]=r[3]);draw();check();};bar({main:{l:'Satırları dağıt',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
R.mncut=function(s){const on=s.items.map(()=>false);let tries=0;
  const draw=()=>{const r=mnCut(s.items,on);$('mnl').innerHTML=s.items.map((it,i)=>`<button class="mncut${on[i]?' on':''}" data-i="${i}"><span><b>${esc(it.n)}</b><small>${it.m?TL(it.m)+' / ay':''}${it.once?` · bir kerelik ${TL(it.once)} masraf`:''}</small></span><em>${'●'.repeat(it.pain||0)||'○'}</em></button>`).join('');
    stage.querySelectorAll('.mncut').forEach(b=>b.onclick=()=>{on[+b.dataset.i]=!on[+b.dataset.i];draw();});
    $('mny').innerHTML=`Yılda <b>${TL(r.y)}</b> / hedef ${TL(s.goal)}`;$('mnyb').style.width=Math.min(100,r.y/s.goal*100)+'%';
    $('mnp').innerHTML=`Keyif kaybı <b>${r.p}</b> / en fazla ${s.pain}`;$('mnpb').style.width=Math.min(100,r.p/Math.max(1,s.pain)*100)+'%';$('mnpb').classList.toggle('over',r.p>s.pain);};
  const check=()=>{tries++;const r=mnCut(s.items,on),bad=[];if(r.y<s.goal)bad.push(`Yıllık tasarruf ${TL(r.y)}, hedefin altında. Aylık tutarı 12 ile çarpınca hangisi büyüyor?`);if(r.p>s.pain)bad.push('Keyif kaybı fazla: hayat çekilmez olursa plan iki ay sürmez. Hiç kullanmadığın şeyleri kesmek keyif götürmez.');
    if(grade2(!bad.length,s,bad,tries))return;bar({fb:{ok:false,t:'Plan tutmadı',x:esc(bad.join(' '))},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="mnmet"><div><span id="mny"></span><i><u id="mnyb"></u></i></div><div><span id="mnp"></span><i><u id="mnpb"></u></i></div></div><div class="mncl" id="mnl"></div><p class="hfcue">● keyif kaybı · ○ hiç fark etmezsin</p>`;
  draw();s._auto=()=>{s.sol.forEach(i=>on[i]=true);draw();check();};bar({main:{l:'Planı onayla',on:check}});};
R.mnspread=function(s){const w=Object.assign({one:0,ten:0,idx:0,dep:0},s.start||{one:100});let tries=0;const Y=s.years||10;
  const draw=()=>{let sum=0;MNA.forEach(a=>{w[a.k]=+$('mw'+a.k).value;sum+=w[a.k];$('mw'+a.k+'v').textContent='%'+w[a.k];});
    $('mnw').innerHTML=sum===100?'':`<span class="mno">Toplam %${sum}: %100 olmalı</span>`;if(sum!==100){$('mnh').innerHTML='';return null;}
    const r=mnSpread(w,{years:Y}),B=24,mx=s.cap||400000,h=new Array(B).fill(0);r.vals.forEach(v=>h[Math.min(B-1,Math.floor(v/mx*B))]++);const hm=Math.max(...h);
    const x0=100000/mx*B;$('mnh').innerHTML=`<svg viewBox="0 0 ${B*10} 90">${h.map((n,i)=>`<rect x="${i*10+1}" y="${80-n/hm*76}" width="8" height="${n/hm*76}" class="${i<x0?'lo':''}"/>`).join('')}<line x1="${x0*10}" x2="${x0*10}" y1="0" y2="80" class="mnz"/><text x="${x0*10+3}" y="10">başlangıç</text><text x="0" y="89">0</text><text x="${B*10}" y="89" text-anchor="end">${Math.round(mx/1000)} bin ₺ ve üstü</text></svg>`;
    $('mnk').innerHTML=`<div><small>Kötü durum (en kötü %10)</small><b>${TL(r.p10)}</b></div><div><small>Ortanca</small><b>${TL(r.med)}</b></div><div><small>Para kaybetme olasılığı</small><b>%${Math.round(r.lose*100)}</b></div>`;return r;};
  const check=()=>{tries++;const r=draw(),bad=[];if(!r)bad.push('Dağılım toplamı %100 olmalı.');else{if(s.goal.p10&&r.p10<s.goal.p10)bad.push(`Kötü durumda ${TL(r.p10)} kalıyor; en az ${TL(s.goal.p10)} olmalı. Tek bir şirkete bağlı kısım batınca ne kalıyor?`);if(s.goal.med&&r.med<s.goal.med)bad.push(`Ortanca ${TL(r.med)}; en az ${TL(s.goal.med)} olmalı. Hepsi mevduatta durursa para büyümez.`);}
    if(grade2(!bad.length,s,bad,tries))return;bar({fb:{ok:false,t:'Hedef tutmadı',x:esc(bad.join(' '))},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="mnhist" id="mnh"></div><div class="mnkpi" id="mnk"></div><div class="mnsls">${MNA.map(a=>`<label class="mnsl"><span>${esc(a.n)} <output id="mw${a.k}v"></output></span><input type="range" id="mw${a.k}" min="0" max="100" step="10" value="${w[a.k]}"></label>`).join('')}</div><p id="mnw"></p><p class="hfcue">${Y} yıl, 500 farklı olası gidişat. Sade bir model, tahmin değil; rakamlar enflasyon düşülmüş.</p>`;
  MNA.forEach(a=>$('mw'+a.k).addEventListener('input',draw));draw();
  s._auto=()=>{if(!s.goal){grade2(true,s,[],++tries);return;}MNA.forEach(a=>$('mw'+a.k).value=s.sol[a.k]||0);check();};bar({main:{l:s.goal?'Dağılımı onayla':'Gördüm',on:s.goal?check:()=>grade2(true,s,[],++tries)}});};
