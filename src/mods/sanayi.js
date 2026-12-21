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
      <div><span>Maliyet: ${syN(mode==='price'?price:m.price)} × (${syN(l.i)} + 1/${m.life})</span><div class="syb"><i class="r" style="width:${c/mx*100}%"></i></div><b>${syN(c)}</b></div><p class="${ok?'syok':'syno'}">${ok?'Yılda '+syN(g-c)+' artı: makine kâr eder.':'Yılda '+syN(c-g)+' eksi: el emeği daha ucuz.'}</p></div>`:''}</div>`;};
  const draw=()=>{$('syls').innerHTML=L.map((l,i)=>row(l,i,done||show.includes(i)||mode==='price')).join('');
    if(mode==='price')$('sypv').textContent=syN(price);
    $('syls').querySelectorAll('.sychip').forEach(b=>b.onclick=()=>{const k=+b.dataset.i;mark[k]=mark[k]===null?true:!mark[k];draw();});};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <div class="symach"><b>${esc(m.n)}</b><span>fiyat <b id="sypv0">${mode==='price'?'':syN(m.price)}</b>${mode==='price'?'<b id="sypv"></b>':''} · ömür <b>${m.life} yıl</b> · yılda <b>${m.save} iş günü</b> kurtarır</span></div>
    <div class="syfml">Yıllık kazanç = ücret × kurtarılan gün<br>Yıllık maliyet = fiyat × (faiz + 1 / ömür)</div>
    ${mode==='price'?`<div class="mrow"><label for="syp">Makinenin fiyatı</label><input type="range" id="syp" min="${s.min}" max="${s.max}" step="${s.step}" value="${price}"><output id="sypo"></output></div>`:''}
    <div id="syls"></div>`;
  if(mode==='price'){const sl=$('syp');const f=()=>{price=+sl.value;$('sypo').textContent=syN(price);draw();};sl.addEventListener('input',f);f();}
  const tgt=mode==='price'?L[s.land||0]:null,maxP=tgt?syMaxPrice(m,tgt):0;if(mode==='price')s._ans=Math.ceil(maxP/s.step-1e-9)*s.step-s.step;
  const check=()=>{tries++;
    if(mode==='mark'){const ok=mark.every((v,i)=>v===s._ans[i]);done=ok||tries>=3;draw();
      if(syFin(s,ok,tries,'Hesap doğru'))return;
      const wrong=L.filter((l,i)=>mark[i]!==s._ans[i]).map(l=>l.n);
      bar({fb:{ok:false,t:'Hesabı yeniden yap',x:esc(wrong.join(', '))+' için kazancı ve maliyeti hesapla, karşılaştır.'},alt:tries>=2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});return;}
    const ok=price<maxP-1e-9&&price>=maxP-s.step-1e-9;
    if(syFin(s,ok,tries,`${syN(price)} birime inince kâr ediyor`))return;
    bar({fb:{ok:false,t:price>maxP?'Hâlâ pahalı':'Daha ucuzu gerekmiyor',x:price>maxP?`${esc(tgt.n)} için maliyet kazancı aşıyor.`:`Makine bundan daha pahalıyken de kâr ediyordu. Kâr ettiği en yüksek fiyatı bul.`},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{if(mode==='mark')mark=s._ans.slice();else{price=s._ans;$('syp').value=price;$('sypo').textContent=syN(price);}draw();check();};};

R.systeam=function(s){const S=s.sites;let pick=S.map(()=>null),tries=0,done=false;s._ans=S.map(syEngBest);
  const draw=()=>{$('syst').innerHTML=S.map((x,i)=>`<div class="sysite"><div class="sysh"><b>${esc(x.n)}</b><span>kömür <b>${syN(x.cp)}</b>/ton${x.river?' · <b>akarsu var</b>':''}</span><small>${esc(x.d||'')}</small></div>
      <div class="syeng">${Object.keys(SYENG).map(k=>{const c=syEngCost(k,x);return `<button class="sychip${pick[i]===k?' on':''}${done&&k===s._ans[i]?' best':''}" data-i="${i}" data-k="${k}" ${c==null||done?'disabled':''}>${SYENG[k].n}${done&&c!=null?`<small>${syN(c)}</small>`:''}</button>`;}).join('')}</div></div>`).join('');
    $('syst').querySelectorAll('.sychip').forEach(b=>b.onclick=()=>{pick[+b.dataset.i]=b.dataset.k;draw();});};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>
    <table class="sytab"><tr><th></th><th>Sermaye</th><th>Kömür</th></tr>${Object.values(SYENG).map(e=>`<tr><td>${e.n}</td><td>${e.cap}</td><td>${e.coal?e.coal+' ton':'–'}${e.roy?' + Watt payı':''}${e.river?' (akarsu ister)':''}</td></tr>`).join('')}</table>
    <div class="syfml">Beygirgücü başına yıllık maliyet = sermaye + kömür (ton) × kömür fiyatı<br>Watt payı: Newcomen’e göre tasarruf edilen kömür parasının üçte biri</div><div id="syst"></div>`;
  const check=()=>{if(pick.some(p=>!p)){bar({fb:{ok:false,t:'Her yere bir makine seç',x:''},main:{l:'Kontrol et',on:check}});return;}
    tries++;const ok=pick.every((p,i)=>p===s._ans[i]);done=ok||tries>=3;draw();
    if(syFin(s,ok,tries,'Her yerde en ucuz güç'))return;
    const wrong=S.filter((x,i)=>pick[i]!==s._ans[i]).map(x=>x.n);
    bar({fb:{ok:false,t:`${wrong.length} yerde daha ucuzu var`,x:esc(wrong.join(', '))+': her makinenin maliyetini o yerin kömür fiyatıyla hesapla.'},alt:tries>=2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  draw();bar({main:{l:'Kontrol et',on:check}});
  s._auto=()=>{pick=s._ans.slice();draw();check();};};

HERO.sanayi={html:()=>`<div class="hsy"><svg viewBox="0 0 200 120"><rect x="0" y="100" width="200" height="20" fill="#5a4636"/><path d="M20 100 V60 L50 45 V60 L80 45 V60 L110 45 V100Z" fill="#8a4b32"/><rect x="128" y="20" width="16" height="80" fill="#6b3a28"/><rect x="118" y="70" width="60" height="30" fill="#9a5a3c"/>${[0,1,2].map(i=>`<rect x="${30+i*26}" y="72" width="12" height="16" fill="#f2c94c" opacity=".85"/>`).join('')}<g class="hsys"><circle cx="136" cy="12" r="8" fill="#bbb" opacity=".7"/><circle cx="150" cy="2" r="10" fill="#ccc" opacity=".55"/><circle cx="168" cy="-6" r="12" fill="#ddd" opacity=".4"/></g></svg></div>`,bind:()=>{}};
