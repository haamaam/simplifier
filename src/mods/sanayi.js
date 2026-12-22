/* ── sanayi (SY) ─────────────────────────────────────────────────────────────
     syflow   cottage workshop: N workers split between spinners and weavers; cloth/day = min(yarn/4, weavers·rate)
     sycost   does a machine pay? yearly saving = wage · days saved; yearly cost = price · (interest + 1/life)
              mode mark: tick the lands where it pays · mode price: slide the price down until one land pays
     systeam  which power source at which site? cost per horsepower-year = capital + coal use · coal price (+ Watt's
              royalty: a third of the coal saved against a Newcomen engine)                                        */
/*SYCORE*/
const SYYARN=4;
function syCloth(t,n,sp){const w=n-sp,yarn=sp*t.spin;return Math.min(yarn/SYYARN,w*t.weave);}
function syBest(t,n){let b=-1,bs=0;for(let s=0;s<=n;s++){const c=syCloth(t,n,s);if(c>b+1e-9){b=c;bs=s;}}return {s:bs,c:b};}
function syGain(m,l){return l.w*m.save;}
function syCost(m,l,price){return (price??m.price)*(l.i+1/m.life);}
function syPays(m,l,price){return syGain(m,l)>syCost(m,l,price);}
function syMaxPrice(m,l){return syGain(m,l)/(l.i+1/m.life);}
const SYENG={horse:{n:'Beygir',cap:22,coal:0},water:{n:'Su çarkı',cap:6,coal:0,river:1},newc:{n:'Newcomen',cap:5,coal:4},watt:{n:'Watt',cap:9,coal:1,roy:1}};
function syEngCost(k,site){const e=SYENG[k];if(e.river&&!site.river)return null;let c=e.cap+e.coal*site.cp;if(e.roy)c+=(SYENG.newc.coal-e.coal)*site.cp/3;return c;}
function syEngBest(site){let b=null,bk=null;for(const k in SYENG){const c=syEngCost(k,site);if(c!=null&&(b==null||c<b)){b=c;bk=k;}}return bk;}
/*SYCORE-END*/
const syFin=(s,ok,tries,t,x)=>{if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t,x:fmt(s.ex||'')+(x?' '+x:'')},main:{l:'Devam',on:next}});return true;}
  if(tries===1)cur.tot++;cur.combo=0;buzz();return false;};
const syN=v=>fmtN(Math.round(v*100)/100);

R.syflow=function(s){const t=s.tech,n=s.n||12;let sp=s.start??Math.round(n/2),tries=0;const best=syBest(t,n);s._ans=best.s;
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="sytech"><span>🧶 Bir eğirici: <b>${syN(t.spin)} çile iplik/gün</b></span><span>🧵 Bir dokumacı: <b>${syN(t.weave)} top kumaş/gün</b></span><span>1 top kumaş = <b>${SYYARN} çile</b> iplik</span></div>
    <div class="syppl" id="syp"></div><p class="syhint">Bir kişiye dokun: işini değiştir.</p>
    <div class="syflow"><div class="syfr"><span>Üretilen iplik</span><div class="syb"><i id="syy"></i></div><b id="syyv"></b></div>
      <div class="syfr"><span>Dokumacıların istediği</span><div class="syb"><i id="syn"></i></div><b id="synv"></b></div>
      <div class="syout"><span>Günde kumaş</span><b id="syc"></b><small id="sys"></small></div></div>`;
  const draw=()=>{const w=n-sp,yarn=sp*t.spin,need=w*t.weave*SYYARN,mx=Math.max(yarn,need,1),c=syCloth(t,n,sp);
    $('syp').innerHTML=Array.from({length:n},(_,i)=>`<button class="syw ${i<sp?'sysp':'sywv'}" data-i="${i}">${i<sp?'🧶<small>eğirir</small>':'🧵<small>dokur</small>'}</button>`).join('');
    $('syy').style.width=(yarn/mx*100)+'%';$('syn').style.width=(need/mx*100)+'%';$('syyv').textContent=syN(yarn)+' çile';$('synv').textContent=syN(need)+' çile';
    $('syc').textContent=syN(c)+' top';
    $('sys').textContent=yarn<need-1e-9?`İplik yetmiyor: dokumacılar günün %${Math.round((1-yarn/need)*100)}’inde boş bekliyor.`:yarn>need+1e-9?`İplik artıyor: günde ${syN(yarn-need)} çile kullanılmadan kalıyor.`:'İplik ve dokuma tam dengede.';
    $('syp').querySelectorAll('.syw').forEach(b=>b.onclick=()=>{const i=+b.dataset.i;sp=i<sp?sp-1:sp+1;draw();});};
  const check=()=>{tries++;const c=syCloth(t,n,sp);if(syFin(s,c>=best.c-1e-9,tries,`${n} kişiyle günde ${syN(c)} top`))return;
    bar({fb:{ok:false,t:`Günde ${syN(c)} top`,x:'Bu bölüşümle daha çok kumaş çıkabilir. Boş bekleyen ya da artan iplik var mı, bak.'+(tries>=2?` En iyisi ${best.s} eğirici, ${n-best.s} dokumacı.`:'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yeniden dene',on:check}});};
  draw();bar({main:{l:'Bu bölüşümle çalış',on:check}});
  s._auto=()=>{sp=best.s;draw();check();};};

R.sycost=function(s){const m=s.machine,L=s.lands,mode=s.mode||'mark',show=s.show||[];let tries=0,mark=L.map(()=>null),price=s.start??m.price,done=false;
  s._ans=L.map(l=>syPays(m,l));show.forEach(i=>mark[i]=s._ans[i]);
  const row=(l,i,full)=>{const g=syGain(m,l),c=syCost(m,l,mode==='price'?price:undefined),ok=g>c,mx=Math.max(g,c);
    return `<div class="syl"><div class="sylh"><b>${esc(l.n)}</b><span>ücret <b>${syN(l.w)}</b>/gün · faiz <b>%${Math.round(l.i*100)}</b></span>${mode==='mark'?`<button class="sychip${mark[i]?' on':''}" data-i="${i}" ${done||show.includes(i)?'disabled':''}>${mark[i]===null?'Seç':mark[i]?'Kâr eder':'Kâr etmez'}</button>`:''}</div>
      ${full?`<div class="sybars"><div><span>Kazanç: ${syN(l.w)} × ${m.save} gün</span><div class="syb"><i class="g" style="width:${g/mx*100}%"></i></div><b>${syN(g)}</b></div>
      <div><span>Masraf: ${syN((mode==='price'?price:m.price)*l.i)} faiz + ${syN((mode==='price'?price:m.price)/m.life)} yıpranma</span><div class="syb"><i class="r" style="width:${c/mx*100}%"></i></div><b>${syN(c)}</b></div><p class="${ok?'syok':'syno'}">${ok?'Yılda '+syN(g-c)+' artı: makine kâr eder.':'Yılda '+syN(c-g)+' eksi: el emeği daha ucuz.'}</p></div>`:''}</div>`;};
  const draw=()=>{$('syls').innerHTML=L.map((l,i)=>row(l,i,done||show.includes(i)||mode==='price')).join('');
    if(mode==='price')$('sypv').textContent=syN(price);
    $('syls').querySelectorAll('.sychip').forEach(b=>b.onclick=()=>{const k=+b.dataset.i;mark[k]=mark[k]===null?true:!mark[k];draw();});};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="symach"><b>${esc(m.n)}</b><span>fiyat <b id="sypv0">${mode==='price'?'':syN(m.price)}</b>${mode==='price'?'<b id="sypv"></b>':''} · ömür <b>${m.life} yıl</b> · yılda <b>${m.save} iş günü</b> kurtarır</span></div>
    <div class="syfml">Yıllık kazanç = ücret × kurtarılan gün<br>Yıllık masraf = faiz + yıpranma (fiyat ÷ ömür)</div>
    ${mode==='price'?`<div class="mrow"><label for="syp">Makinenin fiyatı</label><input type="range" id="syp" min="${s.min}" max="${s.max}" step="${s.step}" value="${price}"><output id="sypo"></output></div>`:''}
    <div id="syls"></div>`;
  if(mode==='price'){const sl=$('syp');const f=()=>{price=+sl.value;$('sypo').textContent=syN(price);draw();};sl.addEventListener('input',f);f();}
  const tgt=mode==='price'?L[s.land||0]:null,maxP=tgt?syMaxPrice(m,tgt):0;if(mode==='price')s._ans=Math.ceil(maxP/s.step-1e-9)*s.step-s.step;
  const check=()=>{tries++;
    if(mode==='mark'){const ok=mark.every((v,i)=>v===s._ans[i]);done=ok||tries>=3;draw();
      if(syFin(s,ok,tries,'Hesap doğru'))return;
      const wrong=L.filter((l,i)=>mark[i]!==s._ans[i]).map(l=>l.n);
      bar({fb:{ok:false,t:'Hesabı yeniden yap',x:esc(wrong.join(', '))+' için kazancı ve masrafı hesapla, karşılaştır.'},alt:tries>=2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});return;}
    const ok=price<maxP-1e-9&&price>=maxP-s.step-1e-9;
    if(syFin(s,ok,tries,`${syN(price)} birime inince kâr ediyor`))return;
    bar({fb:{ok:false,t:price>maxP?'Hâlâ pahalı':'Daha ucuzu gerekmiyor',x:price>maxP?`${esc(tgt.n)} için masraf kazancı aşıyor.`:`Makine bundan daha pahalıyken de kâr ediyordu. Kâr ettiği en yüksek fiyatı bul.`},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{if(mode==='mark')mark=s._ans.slice();else{price=s._ans;$('syp').value=price;$('sypo').textContent=syN(price);}draw();check();};};

R.systeam=function(s){const S=s.sites;let pick=S.map(()=>null),tries=0,done=false;s._ans=S.map(syEngBest);
  const draw=()=>{$('syst').innerHTML=S.map((x,i)=>`<div class="sysite"><div class="sysh"><b>${esc(x.n)}</b><span>kömür <b>${syN(x.cp)}</b>/ton${x.river?' · <b>akarsu var</b>':''}</span><small>${esc(x.d||'')}</small></div>
      <div class="syeng">${Object.keys(SYENG).filter(k=>syEngCost(k,x)!=null).map(k=>{const c=syEngCost(k,x);return `<button class="sychip${pick[i]===k?' on':''}${done&&k===s._ans[i]?' best':''}" data-i="${i}" data-k="${k}" ${c==null||done?'disabled':''}>${SYENG[k].n}${done&&c!=null?`<small>${syN(c)}</small>`:''}</button>`;}).join('')}</div></div>`).join('');
    $('syst').querySelectorAll('.sychip').forEach(b=>b.onclick=()=>{pick[+b.dataset.i]=b.dataset.k;draw();});};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <table class="sytab"><tr><th></th><th>Makine</th><th>Kömür</th></tr>${Object.values(SYENG).map(e=>`<tr><td>${e.n}</td><td>${e.cap}</td><td>${e.coal?e.coal+' ton':'–'}${e.roy?' + Watt payı':''}${e.river?' (akarsu ister)':''}</td></tr>`).join('')}</table>
    <div class="syfml">Beygirgücü başına yıllık maliyet = makine + kömür (ton) × kömür fiyatı<br>Watt payı: Newcomen’e göre tasarruf edilen kömür parasının üçte biri</div><div id="syst"></div>`;
  const check=()=>{if(pick.some(p=>!p)){bar({fb:{ok:false,t:'Her yere bir makine seç',x:''},main:{l:'Kontrol et',on:check}});return;}
    tries++;const ok=pick.every((p,i)=>p===s._ans[i]);done=ok||tries>=3;draw();
    if(syFin(s,ok,tries,'Her yerde en ucuz güç'))return;
    const wrong=S.filter((x,i)=>pick[i]!==s._ans[i]).map(x=>x.n);
    bar({fb:{ok:false,t:`${wrong.length} yerde daha ucuzu var`,x:esc(wrong.join(', '))+': her makinenin maliyetini o yerin kömür fiyatıyla hesapla.'},alt:tries>=2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{pick=s._ans.slice();draw();check();};};

HERO.sanayi={html:()=>`<div class="hsy"><svg viewBox="0 0 200 120"><rect x="0" y="100" width="200" height="20" fill="#5a4636"/><path d="M20 100 V60 L50 45 V60 L80 45 V60 L110 45 V100Z" fill="#8a4b32"/><rect x="128" y="20" width="16" height="80" fill="#6b3a28"/><rect x="118" y="70" width="60" height="30" fill="#9a5a3c"/>${[0,1,2].map(i=>`<rect x="${30+i*26}" y="72" width="12" height="16" fill="#f2c94c" opacity=".85"/>`).join('')}<g class="hsys"><circle cx="136" cy="12" r="8" fill="#bbb" opacity=".7"/><circle cx="150" cy="2" r="10" fill="#ccc" opacity=".55"/><circle cx="168" cy="-6" r="12" fill="#ddd" opacity=".4"/></g></svg></div>`,bind:()=>{}};

/* tezgah: a hand loom seen from the front; the shuttle runs at a.hiz strokes per second */
ACT.tezgah=(x,a)=>{aR(x,-72,-100,9,100,2,'#7a5232');aR(x,63,-100,9,100,2,'#7a5232');aR(x,-76,-106,152,10,2,'#8a6240');aR(x,-66,-26,132,10,3,'#8a6240');for(let i=0;i<19;i++)aL(x,'#cbbfae',1.4,[[-54+i*6,-96],[-54+i*6,-26]]);aR(x,-56,-50,112,24,0,a.c||'#c9886a');for(let i=0;i<4;i++)aL(x,'#a86a50',1,[[-56,-46+i*6],[56,-46+i*6]]);
  const u=Math.sin((a.T||0)*Math.PI*(a.hiz||0)),X=u*50;aL(x,'#b5483a',2,[[-56,-53],[X,-56]]);aP(x,'#5a3a1e',[[X-15,-57],[X-7,-62],[X+7,-62],[X+15,-57],[X+7,-52],[X-7,-52]]);if(a.t)aT(x,a.t,0,20,15);};
/* jenny: one wheel driving a.n spindles (0 = a bare water wheel, 1 = a spinning wheel) */
ACT.jenny=(x,a)=>{const n=Math.round(a.n||0),g=(a.T||0)*2.2,W=n===0?46:34,cx=n===0?0:-48;x.strokeStyle='#8a5a32';x.lineWidth=n===0?9:6;x.beginPath();x.arc(cx,0,W,0,7);x.stroke();for(let i=0;i<8;i++){const q=g+i*Math.PI/4;aL(x,'#8a5a32',3,[[cx,0],[cx+Math.cos(q)*W,Math.sin(q)*W]]);if(n===0)aL(x,'#6a4424',7,[[cx+Math.cos(q)*W,Math.sin(q)*W],[cx+Math.cos(q)*(W+12),Math.sin(q)*(W+12)]]);}aE(x,'#5a3a1e',cx,0,6);if(!n)return;
  aR(x,-20,44,120,7,2,'#8a6240');for(let i=0;i<n;i++){const X=n===1?40:-8+i*14.5,w=2+Math.sin(g*6+i)*1.2;aL(x,'#d9b48a',1.3,[[cx+W*0.7,-W*0.7+i*1.5],[X,30]]);aL(x,'#5a3a1e',3,[[X,44],[X,2]]);aE(x,'#fffaf0',X,28,5+w*0.4,13);aL(x,'#cbbfae',1.2,[[X,2],[X-10,-54]]);}aR(x,n===1?22:-24,-60,n===1?18:112,8,3,'#8a6240');};
/* newc: beam engine cut open. p 0 down … 1 up, buhar 1 steam in, soguk 1 cold spray, kap 1 separate condenser */
ACT.newc=(x,a)=>{const p=a.p??1,Y=-10-p*52,dy=(Y+36)*0.9;aR(x,30,44,120,44,14,'#8a4a2a');aT(x,'kazan',90,72,14,'#fff');for(let i=0;i<5;i++)aP(x,i%2?'#ff9d3c':'#f2662a',[[46+i*18,104],[58+i*18,104],[52+i*18,88-Math.sin((a.T||0)*9+i)*3]]);
  if(a.buhar)aR(x,62,Y,56,34-Y,0,'#e6e9ec');else aR(x,62,Y,56,34-Y,0,'#f7f3ec');if(a.buhar)for(let i=0;i<7;i++){const u=((a.T||0)*0.5+i/7)%1;aE(x,'rgba(160,170,180,.5)',70+(i*17)%42,34-u*(34-Y-6),5);}
  if(a.soguk)for(let i=0;i<9;i++){const u=((a.T||0)*1.4+i/9)%1;aE(x,'#3f86b5',90+Math.cos(i*2.4)*22*u,30-Math.sin(u*3.1)*16,2.4);}
  aR(x,56,-70,6,112,0,'#6b737a');aR(x,118,-70,6,112,0,'#6b737a');aR(x,62,Y-6,56,8,1,'#33353d');aT(x,'piston',152,Y+3,14,'#33353d','left');aL(x,'#33353d',4,[[90,Y-6],[90,-104+dy]]);
  aR(x,-9,-96,18,190,2,'#a8907a');aL(x,'#6a4424',11,[[-100,-104-dy],[90,-104+dy]]);aE(x,'#33353d',0,-104,7);aL(x,'#33353d',4,[[-100,-104-dy],[-100,40-dy]]);aR(x,-122,20,44,74,2,'#5a4a3a');aR(x,-118,58,36,36,0,'#4f8fbf');aR(x,-116,40-dy,32,8,1,'#33353d');aT(x,'su çekilir',-100,112,14,'#3f86b5');
  if(a.kap){aL(x,'#6b737a',7,[[124,26],[160,26],[160,44]]);aR(x,140,40,46,46,6,'#9fcbe6');aT(x,'soğuk',163,68,13,'#1d4a6a');}};
/* mavna: canal barge with coal · at: a horse walking */
ACT.mavna=(x,a)=>{aP(x,'#7a4a2c',[[-70,-22],[74,-22],[60,2],[-60,2]]);for(let i=0;i<16;i++)aE(x,i%2?'#2b2b31':'#3f3f48',-50+(i%8)*14,-25-((i/8)|0)*9,9,7);if(a.t)aT(x,a.t,0,22,15);};
ACT.at=(x,a)=>{const s=Math.sin((a.T||0)*5)*5,c=a.c||'#7a4e2c';for(const [X,q] of [[-20,s],[-13,-s],[14,-s],[21,s]])aL(x,c,6,[[X,-26],[X+q,-2]]);aE(x,c,0,-34,30,13);aP(x,c,[[16,-40],[30,-34],[40,-58],[30,-64]]);aE(x,c,41,-60,12,6);aL(x,'#3a2416',5,[[18,-44],[31,-64]]);aL(x,'#3a2416',4,[[-29,-38],[-38,-20]]);aE(x,'#1d1d22',42,-62,1.6);if(a.t)aT(x,a.t,0,20,15);};
