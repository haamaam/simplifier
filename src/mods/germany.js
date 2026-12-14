/* ── Germany after 1945 ────────────────────────────────────────────────────
     gzmap   schematic map of the four zones; s.ask = the region to tap (uk us fr su berlin);
             s.colors false hides the colours and names; s.cor draws the three air corridors.
     gzlift  Berlin airlift planner: s.st state, s.ctl the controls shown
             (c47 c54 iv ap stack max), s.max54; s.need tonnes a day. Model: gzLift.
     gzmkt   1948 currency reform: exchange rate and price controls → shop window. Model: gzMkt.
     Both models are simplified teaching models, not historical statistics.
     bot: s._set(state) for gzlift / gzmkt; gzmap is tapped by data-r.                    */
/*GZCORE*/
/* Berlin airlift: daily tonnage from fleet, sorties, landing slots and weather */
function gzLift(o){const pay=o.c47+o.c54>0?(o.c47*3.5+o.c54*10)/(o.c47+o.c54):0,sor=o.max?4.6:3;
  const fleet=(o.c47+o.c54)*sor,wx=1-0.5*(o.fog||0),slots=o.ap*(60/o.iv)*24*wx*(o.stack&&o.fog?0.5:1);
  const fl=Math.min(fleet,slots),t=Math.round(fl*pay/10)*10;
  const risk=o.iv<3?'iv':o.stack&&o.fog?'stack':'';return{t,fl:Math.round(fl),fleet:Math.round(fleet),slots:Math.round(slots),pay,risk,lim:fleet<=slots?'fleet':'slots'};}
function gzLiftOk(o,G){const r=gzLift(o);return r.risk?r.risk:r.t<G.need?'short':'';}
/* 1948 currency reform: rate RM per DM, price controls kept or lifted */
function gzMkt(o){const sup=o.free?1.3:1,k=15/o.rate/sup,shelf=o.free?1:Math.min(1,1/k),black=o.free?0:1-shelf;
  const infl=o.free?Math.max(0,Math.round((k-1)*100)):0,sales=Math.min(1,k)*shelf,save=Math.round(100/o.rate);return{shelf,black,infl,sales,save,k};}
function gzMktOk(o,G){const r=gzMkt(o);if(r.shelf<G.shelf)return'shelf';if(r.black>G.black)return'black';if(r.infl>G.infl)return'infl';if(r.sales<G.sales)return'sales';return'';}
/*GZCORE-END*/
let GZSID=0;
const GZP={su:'10.9,53.95 11.5,54 12.1,54.2 13.4,54.6 14.2,53.9 14.4,53.3 14.6,52.6 14.7,52 15,51.1 14.3,50.9 12.9,50.4 12.1,50.3 11.9,50.4 10.9,50.3 10.2,50.6 10,50.9 10,51.4 10.5,51.9 10.9,52.3 11,53.1 10.8,53.6',
  uk:'6.9,53.6 8,53.7 8.6,53.9 8.6,54.9 9.9,54.8 10.9,54.3 10.9,53.95 10.8,53.6 11,53.1 10.9,52.3 10.5,51.9 10,51.4 9.6,51.6 8.6,51.3 8.1,50.9 7.2,50.6 6.4,50.3 6,50.8 6.1,51.8 6.8,52 7,52.6 7.2,53.2',
  us:'8.1,50.9 8.6,51.3 9.6,51.6 10,51.4 10,50.9 10.2,50.6 10.9,50.3 11.9,50.4 12.1,50.3 12.5,49.7 13.8,48.8 13,47.6 11,47.4 10,47.5 9.9,47.55 9.8,47.9 9.3,48.3 8.9,48.6 8.3,48.9 8.4,49.3 8.2,49.9 7.9,50.3 7.2,50.6',
  fr:'6.4,50.3 7.2,50.6 7.9,50.3 8.2,49.9 8.4,49.3 8.3,48.9 8.9,48.6 9.3,48.3 9.8,47.9 9.9,47.55 8.6,47.65 7.6,47.6 7.6,48.4 8.1,48.95 6.4,49.4 6.1,50.1'};
const GZN={su:'Sovyet',uk:'İngiliz',us:'Amerikan',fr:'Fransız',berlin:'Berlin'};
const gzXY=(lo,la)=>[(lo-5.6)*25,(55.2-la)*38].map(v=>Math.round(v*10)/10);
function gzMap(o){const col=o.colors!==false,cor=o.cor?[[10,53.55,'Hamburg'],[9.7,52.4,'Hannover'],[8.7,50.1,'Frankfurt']].map(([a,b,n])=>{const[x,y]=gzXY(a,b),[bx,by]=gzXY(13.4,52.5);return`<line x1="${x}" y1="${y}" x2="${bx}" y2="${by}" class="gzcor"/><circle cx="${x}" cy="${y}" r="3"/><text x="${x-4}" y="${y+12}" class="gzt">${n}</text>`;}).join(''):'';
  const[bx,by]=gzXY(13.4,52.5),lab={su:[12.2,51.4],uk:[8.5,52.5],us:[11.3,48.9],fr:[7.3,49.9]};
  return`<svg viewBox="0 0 245 305" class="gzsvg">${Object.entries(GZP).map(([k,p])=>`<polygon data-r="${k}" class="gzr ${col?k:'plain'}" points="${p.split(' ').map(q=>gzXY(...q.split(',').map(Number)).join()).join(' ')}"/>`).join('')}${col?Object.entries(lab).map(([k,p])=>{const[x,y]=gzXY(...p);return`<text x="${x}" y="${y}" class="gzt b">${GZN[k]}</text>`;}).join(''):''}${cor}<circle data-r="berlin" cx="${bx}" cy="${by}" r="${o.pick?11:6}" class="gzr gzb"/>${col?`<text x="${bx}" y="${by-13}" class="gzt b">Berlin</text>`:''}</svg>`;}
R.gzmap=function(s){const id=++GZSID;let won=false,tries=0;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="gzm" id="gzm">${gzMap({colors:s.colors,cor:s.cor,pick:1})}</div><p class="hfcue" id="gzc">Sadeleştirilmiş harita, 1945 sonrası sınırlar</p>`;
  stage.querySelectorAll('.gzr').forEach(e=>e.onclick=()=>{if(won||GZSID!==id)return;const r=e.dataset.r;tries++;if(tries===1)cur.tot++;
    if(r===s.ask){won=true;if(tries===1)cur.ok++;cur.done++;hit(tries===1);upd();$('gzm').innerHTML=gzMap({cor:s.cor});bar({fb:{ok:true,t:s.ok||cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else{cur.combo=0;buzz();e.classList.add('bad');$('gzc').textContent=(s.no&&s.no[r])||`Burası ${GZN[r]}${r==='berlin'?'':' bölgesi'}.`;}});
  bar({main:{l:'Haritaya dokun',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
function gzRun(s,id,check,okT,draw,say,label){let tries=0,won=false;const chk=()=>{if(won||GZSID!==id)return;tries++;const f=check();if(tries===1)cur.tot++;
    if(!f){won=true;if(tries===1)cur.ok++;cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:okT(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    cur.combo=0;buzz();const[t,x]=say(f);bar({fb:{ok:false,t,x},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Planı değiştir',on:()=>bar({main:{l:label,on:chk}})}});};
  draw();bar({main:{l:label,on:chk}});return()=>won;}
R.gzlift=function(s){const id=++GZSID,o=Object.assign({c47:0,c54:0,iv:8,ap:2,fog:0,stack:false,max:false},s.st),C=s.ctl;let isW=()=>false;
  const R_={c47:['C-47 (3,5 ton)',0,100,10,v=>v],c54:['C-54 (10 ton)',0,s.max54||225,15,v=>v],iv:['İki iniş arası',2,8,1,v=>v+' dk']};
  const T_={ap:()=>`Havaalanı: ${o.ap}${o.ap===3?' (Tegel açıldı)':''}`,stack:()=>`Siste inemeyen uçak: ${o.stack?'Berlin üstünde tur atsın':'üsse geri dönsün'}`,max:()=>`Ekipler: ${o.max?'bir günlük tam gayret':'normal tempo'}`};
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="gzl" id="gzl"></div><div id="gzk"></div>`;
  const draw=()=>{const r=gzLift(o),p=Math.min(100,r.t/s.need*80);$('gzl').innerHTML=`<div class="gzton"><b>${fmtN(r.t)}</b><span>ton / gün</span></div><div class="gzbar"><i style="width:${p}%" class="${r.t>=s.need?'ok':''}"></i><u></u></div><p class="gzneed">Gereken: ${fmtN(s.need)} ton</p>
      <div class="gz2"><div class="${r.lim==='fleet'?'lim':''}"><small>Uçakların yapabildiği sefer</small><b>${fmtN(r.fleet)}</b></div><div class="${r.lim==='slots'?'lim':''}"><small>Pistlerin alabildiği iniş</small><b>${fmtN(r.slots)}</b></div></div><p class="gzlim">Darboğaz: ${r.lim==='fleet'?'uçak sayısı':'pist'}${r.risk==='iv'?' · ⚠ inişler tehlikeli sıklıkta':r.risk==='stack'?' · ⚠ siste havada yığılma':''}</p>`;};
  const ctl=()=>{$('gzk').innerHTML=C.map(k=>R_[k]?`<div class="rnrow"><label for="gz${k}">${R_[k][0]}</label><input type="range" id="gz${k}" min="${R_[k][1]}" max="${R_[k][2]}" step="${R_[k][3]}" value="${o[k]}"><output>${R_[k][4](o[k])}</output></div>`:`<button class="gztg" data-k="${k}">${T_[k]()}</button>`).join('');
    C.forEach(k=>{const e=$('gz'+k);if(e&&R_[k])e.oninput=()=>{if(isW())return;o[k]=+e.value;e.nextElementSibling.textContent=R_[k][4](o[k]);draw();};});
    $('gzk').querySelectorAll('.gztg').forEach(b=>b.onclick=()=>{if(isW())return;const k=b.dataset.k;if(k==='ap')o.ap=o.ap===2?3:2;else o[k]=!o[k];if(SOUND&&A())tok();ctl();draw();});};
  s._set=v=>{Object.assign(o,v);ctl();draw();};ctl();
  isW=gzRun(s,id,()=>gzLiftOk(o,s),()=>`Günde ${fmtN(gzLift(o).t)} ton`,draw,f=>f==='iv'?['İnişler çok sık','Öndeki uçak pisti boşaltamadan arkadaki geliyor. Kaza riski var.']:f==='stack'?['Havada yığılma','Siste tur atan uçaklar birikir, pist beklemekle geçer, çarpışma tehlikesi doğar.']:['Yetmiyor',gzLift(o).lim==='fleet'?'Pist boş bekliyor. Daha çok yük için uçakları düşün.':'Uçaklar hazır ama pist yetişemiyor.'],'Planı uygula');};
function gzShop(r){const n=Math.round(r.shelf*12),I=['🍞','🧈','👞','🍳','🧀','🧵','🥔','🧥','🧼','🍎','🪣','☕'];return`<div class="gzshop"><div class="gzaw">DÜKKÂN</div><div class="gzsh">${I.map((x,i)=>`<span>${i<n?x:''}</span>`).join('')}</div></div>`;}
R.gzmkt=function(s){const id=++GZSID,o=Object.assign({rate:1,free:false},s.st);let isW=()=>false;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div id="gzl"></div><div id="gzk"></div>`;
  const row=(l,v,bad)=>`<div class="${bad?'bad':''}"><small>${l}</small><b>${v}</b></div>`,pc=v=>'%'+fmtN(Math.round(v*100));
  const draw=()=>{const r=gzMkt(o),G=s.goal;$('gzl').innerHTML=gzShop(r)+`<div class="gz4">${row('Dolu raf',pc(r.shelf),r.shelf<G.shelf)}${row('Karaborsa',pc(r.black),r.black>G.black)}${row('Fiyat artışı','%'+fmtN(r.infl),r.infl>G.infl)}${row('Satış',pc(r.sales),r.sales<G.sales)}</div><p class="gzlim">Kasadaki 1.000 eski mark → ${fmtN(1000/o.rate)} yeni mark</p>`;
    $('gzk').innerHTML=`<p class="gzq">Kaç eski mark, 1 yeni mark olsun?</p><div class="gzseg">${[1,10,100].map(v=>`<button data-v="${v}" class="${o.rate===v?'on':''}">${v}</button>`).join('')}</div><button class="gztg" id="gzf">Devletin sabit fiyatları: ${o.free?'kalktı':'sürüyor'}</button>`;
    $('gzk').querySelectorAll('.gzseg button').forEach(b=>b.onclick=()=>{if(isW())return;o.rate=+b.dataset.v;draw();});$('gzf').onclick=()=>{if(isW())return;o.free=!o.free;draw();};};
  s._set=v=>{Object.assign(o,v);draw();};
  isW=gzRun(s,id,()=>gzMktOk(o,s.goal),()=>'Vitrinler doldu',draw,f=>({shelf:['Raflar boş','Resmî fiyat, malın gerçek değerinin altında. Satıcı malı saklıyor ya da karaborsaya veriyor.'],black:['Karaborsa sürüyor','Mal hâlâ gizlice el değiştiriyor.'],infl:['Fiyatlar patladı','Mal az, para çok. Fiyatlar serbest kalınca fazla para fiyatlara yüklendi.'],sales:['Vitrin dolu, alan yok','Para o kadar azaldı ki kimse alışveriş yapamıyor, ücretler ödenemiyor.']})[f],'Reformu uygula');};
HERO.germany={html:()=>`<div class="hgz">${gzMap({cor:true})}</div>`,bind:()=>{}};
