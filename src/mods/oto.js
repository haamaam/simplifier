/* ── Car culture (araba dili) ──────────────────────────────────────────────
     otbody  body types. Default: gallery s.list, tap each to read what it is (Devam after all).
             s.o (keys) + s.a: which silhouette fits s.q?
     otcar   garage: engine position (f|m|r) and driven wheels (f|r|a). Traction-limited model OTCORE:
             steepest snowy slope, best launch, cabin space, cost/complexity. s.goal = metric limits;
             exactly one layout satisfies it (checked by validate). s.free = just explore three layouts.
     otgear  pick a gear at s.v km/h with engine s.eng (atm|diz|tur): s.goal 'max' (most pull within the
             rev limit) or {need: N} (the highest gear that still gives N newtons at ≥1300 rpm).
     bot: s._skip() for gallery/explore, s._set(v) for otcar, gear buttons by data-g.        */
/*OTCORE*/
const OTW={ff:.61,fr:.53,fa:.57,mr:.43,ma:.44,rr:.39,ra:.40},OTSP={ff:5,fr:4,fa:4,mr:2,ma:2,rr:3,ra:3},OTCO={ff:1,fr:2,fa:3,mr:3,ma:4,rr:2,ra:3};
function otPull(k,mu){const w=OTW[k],h=.55/2.65;return k[1]==='a'?mu:k[1]==='f'?mu*w/(1+mu*h):mu*(1-w)/(1-mu*h);}
function otCar(k){if(OTW[k]==null)return null;const l=otPull(k,.9);return{snow:Math.round(otPull(k,.2)*1000)/10,launch:27.8/(9.81*l),space:OTSP[k],cost:OTCO[k],w:Math.round(OTW[k]*100),free:k[1]==='r'?1:0,mid:k[0]==='m'?1:0};}
function otMiss(k,G){const c=otCar(k);if(!c)return['x'];const m=[];if(G.snow&&c.snow<G.snow)m.push('snow');if(G.launch&&c.launch>G.launch)m.push('launch');if(G.space&&c.space<G.space)m.push('space');if(G.cost&&c.cost>G.cost)m.push('cost');if(G.free&&!c.free)m.push('free');if(G.mid&&!c.mid)m.push('mid');return m;}
const OTE={atm:{n:'1.6 atmosferik benzinli',max:6500,c:[[1000,110],[2000,138],[3000,150],[4200,158],[5500,146],[6500,122]]},diz:{n:'1.6 turbo dizel',max:4600,c:[[1000,130],[1600,245],[2000,260],[2800,255],[3700,215],[4600,150]]},tur:{n:'1.5 turbo benzinli',max:6200,c:[[1000,130],[1700,245],[3500,250],[4800,218],[5600,188],[6200,160]]}};
const OTG={2:8.3,3:5.4,4:4.0,5:3.2,6:2.7};
function otTq(e,r){const c=OTE[e].c;if(r<=c[0][0])return c[0][1];for(let i=1;i<c.length;i++)if(r<=c[i][0]){const[a,b]=c[i-1],[x,y]=c[i];return b+(y-b)*(r-a)/(x-a);}return c[c.length-1][1];}
function otGear(e,v,g){const rpm=v/3.6/.31*OTG[g]*60/(2*Math.PI),over=rpm>OTE[e].max,tq=over?0:otTq(e,rpm);return{rpm,over,tq,hp:tq*rpm/7024,F:tq*OTG[g]/.31*.9};}
function otBest(s){const g=[2,3,4,5,6].map(x=>[x,otGear(s.eng,s.v,x)]).filter(x=>!x[1].over);if(s.goal==='max')return g.sort((a,b)=>b[1].F-a[1].F)[0][0];const k=g.filter(x=>x[1].F>=s.goal.need&&x[1].rpm>=1300);return k.length?k[k.length-1][0]:null;}
/*OTCORE-END*/
let OTSID=0;
const OTB={sedan:['Sedan','Bagajı ayrı bir kutu: motor, kabin, bagaj. Bagaj kabinden ayrı, daha sessiz.','M6 44 L6 34 Q8 30 34 28 L54 14 Q58 12 94 12 L114 26 L150 29 Q155 32 154 44Z','M42 28 L57 16 L74 15 L74 28Z M78 28 L78 15 L93 15 L108 28Z'],
  hatch:['Hatchback','Arkası dik ve kısa. Cam, bagaj kapağıyla birlikte açılır; koltuk yatınca kabin yük alanı olur.','M16 44 L16 33 Q20 29 40 27 L60 13 Q64 11 114 12 L136 25 Q141 29 140 44Z','M48 27 L62 15 L82 15 L82 27Z M86 27 L86 15 L112 15 L122 27Z'],
  station:['Station wagon','Sedanın tavanı arkaya kadar uzatılmış hâli. Sedan kadar alçak, SUV kadar yük alır.','M6 44 L6 34 Q8 30 34 28 L54 14 Q58 12 138 13 L150 27 Q155 32 154 44Z','M42 28 L57 16 L76 15 L76 28Z M80 28 L80 15 L106 15 L106 28Z M110 28 L110 16 L135 16 L143 28Z'],
  coupe:['Coupe','İki kapı, alçak tavan, arkaya akan çizgi. Arka koltuk çoğunlukla göstermelik.','M6 44 L6 36 Q12 31 54 29 L78 18 Q86 15 102 17 L140 28 Q154 31 153 44Z','M62 29 L80 20 L104 20 L122 29Z'],
  roadster:['Roadster','İki koltuk, açılan tavan. Tavan taşıyıcı olmadığı için gövde alttan güçlendirilir.','M8 44 L8 36 Q14 31 66 30 L78 20 L81 20 L74 30 L106 31 Q114 26 122 30 L150 32 Q154 36 153 44Z',''],
  suv:['SUV','Yüksek gövde, yüksek oturuş. Biniş kolay; ağırlık yukarıda ve tüketim fazladır. Her SUV dört çeker değildir.','M8 35 L8 24 Q12 20 36 19 L52 5 Q56 3 138 4 L149 19 Q153 23 152 35Z','M44 20 L56 8 L76 8 L76 20Z M80 20 L80 8 L106 8 L106 20Z M110 20 L110 8 L135 8 L142 20Z'],
  cross:['Crossover','SUV gibi görünür, altı binek araba.','M12 41 L12 29 Q16 25 38 23 L56 9 Q60 7 118 8 L139 22 Q145 26 144 41Z','M46 23 L59 11 L80 11 L80 23Z M84 23 L84 11 L116 11 L128 23Z'],
  van:['Hafif ticari','Kutu gibi arka, kısa burun.','M8 43 L8 30 Q11 26 30 24 L46 5 Q49 3 146 3 Q151 4 151 10 L151 43Z','M37 24 L50 8 L70 8 L70 24Z M76 24 L76 8 L104 8 L104 24Z M110 24 L110 8 L145 8 L145 24Z'],
  pickup:['Pickup','Arkası açık kasa. Çoğunlukla ayrı bir şasi üstüne kurulur: yük ve çekmeye dayanıklı, yolda daha sert.','M6 42 L6 25 Q10 21 34 20 L50 6 L88 6 L94 22 L153 22 L153 42Z','M42 20 L54 9 L68 9 L68 20Z M72 20 L72 9 L85 9 L89 20Z']};
const otSil=k=>`<svg viewBox="0 0 160 60" class="otsil"><path d="${OTB[k][2]}" class="otb"/><path d="${OTB[k][3]}" class="otwn"/>${[36,124].map(x=>`<circle cx="${x}" cy="46" r="${k==='suv'||k==='pickup'?11:10}" class="ottr"/><circle cx="${x}" cy="46" r="5" class="otrm"/>`).join('')}</svg>`;
const otHead=s=>`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}`;
function otWin(s,first,t){cur.tot+=first?1:0;if(first)cur.ok++;cur.done++;cur.xp+=15;hit(first);upd();bar({fb:{ok:true,t,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
R.otbody=function(s){const id=++OTSID,list=shuffle([...(s.o||s.list)]),seen=new Set();let won=false,miss=0;
  stage.innerHTML=otHead(s)+`<div class="otgrid">${list.map(k=>`<button data-k="${k}">${otSil(k)}<b></b></button>`).join('')}</div><p class="otsay" id="otsay">${s.o?'':'Her birine dokun.'}</p>`;
  const btn=[...stage.querySelectorAll('.otgrid button')];
  btn.forEach(b=>b.onclick=()=>{if(won||OTSID!==id)return;const k=b.dataset.k;
    if(!s.o){btn.forEach(x=>x.classList.remove('on'));b.classList.add('on');b.querySelector('b').textContent=OTB[k][0];$('otsay').innerHTML=`<b>${OTB[k][0]}.</b> ${OTB[k][1]}`;seen.add(k);if(seen.size===list.length)bar({main:{l:'Devam',on:()=>{cur.done++;next();}}});return;}
    b.querySelector('b').textContent=OTB[k][0];if(k===s.o[s.a]){won=true;b.classList.add('on');otWin(s,!miss,OTB[k][0]);}else{if(!miss)cur.tot++;miss++;cur.combo=0;buzz();b.classList.add('off');$('otsay').textContent=(s.no&&s.no[k])||OTB[k][1];}});
  s._skip=()=>btn.forEach(b=>b.click());
  bar({main:{l:s.o?'Bir gövdeye dokun':'Hepsine dokun',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
function otTop(k){const e={f:[40,'ön'],m:[128,'orta'],r:[176,'arka']}[k[0]],d=k[1],ex=e[0],dv={f:d!=='r',r:d!=='f'};const sh=[];if(dv.f)sh.push([ex,48]);if(dv.r)sh.push([ex,168]);
  return`<svg viewBox="0 0 220 100" class="ottop"><path d="M14 50 Q14 18 40 18 L180 16 Q206 18 206 50 Q206 82 180 84 L40 82 Q14 82 14 50Z" class="otbody"/><path d="M70 26 L84 24 L84 76 L70 74Z M150 26 L142 25 L142 75 L150 74Z" class="otglass"/>
    ${sh.map(([a,b])=>`<line x1="${a}" y1="50" x2="${b}" y2="50" class="otsh"/>`).join('')}${dv.f?'<line x1="48" y1="16" x2="48" y2="84" class="otsh"/>':''}${dv.r?'<line x1="168" y1="16" x2="168" y2="84" class="otsh"/>':''}
    ${[[48,8,'f'],[48,80,'f'],[168,8,'r'],[168,80,'r']].map(([x,y,a])=>`<rect x="${x-13}" y="${y}" width="26" height="12" rx="3" class="otwh${dv[a]?' dr':''}"/>`).join('')}
    <rect x="${ex-13}" y="36" width="26" height="28" rx="4" class="oteng"/><text x="${ex}" y="53" class="ottx">motor</text><text x="14" y="98" class="otfr">← ön</text></svg>`;}
const OTNM={ff:'Önden çekiş (FWD)',fr:'Arkadan itiş (RWD)',fa:'Dört çeker (AWD)',mr:'Ortadan motorlu, arkadan itiş',ma:'Ortadan motorlu, dört çeker',rr:'Arkadan motorlu, arkadan itiş',ra:'Arkadan motorlu, dört çeker'};
R.otcar=function(s){const id=++OTSID,G=s.goal||{};let k=s.k||'ff',tries=0,won=false;const seen=new Set([k]);
  stage.innerHTML=otHead(s)+`<div id="ott"></div><div id="otm"></div><div id="otk"></div>`;
  const seg=(i,l,o)=>`<p class="otq">${l}</p><div class="otseg">${o.map(([v,t])=>`<button data-i="${i}" data-v="${v}" class="${k[i]===v?'on':''}">${t}</button>`).join('')}</div>`;
  const draw=()=>{const c=otCar(k),ms=s.free?[]:otMiss(k,G),row=(key,l,v,p,want)=>`<div class="otrow${want?(ms.includes(key)?' no':' ok'):''}"><small>${l}</small><i><u style="width:${p}%"></u></i><b>${v}</b></div>`;
    $('ott').innerHTML=otTop(k)+`<p class="otname">${OTNM[k]} · ağırlığın %${c.w}’${c.w%10===0?'ı':[1,5,8].includes(c.w%10)?'i':[2,7].includes(c.w%10)?'si':[3,4].includes(c.w%10)?'ü':[6].includes(c.w%10)?'sı':'u'} önde</p>`;
    $('otm').innerHTML=row('snow','Karda çıkabildiği yokuş','%'+fmtN(Math.round(c.snow)),c.snow*5,G.snow)+row('launch','Lastiğin izin verdiği 0–100',c.launch.toFixed(1).replace('.',',')+' sn',Math.min(100,320/c.launch),G.launch)+row('space','Kabin ve bagaj yeri',c.space+' / 5',c.space*20,G.space)+row('cost','Maliyet, karmaşıklık',c.cost+' / 4',c.cost*25,G.cost)+
      (G.free?`<div class="ottag ${ms.includes('free')?'no':'ok'}">${ms.includes('free')?'Ön tekerler hem dönüyor hem çekiyor':'Ön tekerler yalnız yön veriyor'}</div>`:'')+(G.mid?`<div class="ottag ${ms.includes('mid')?'no':'ok'}">${ms.includes('mid')?'Motor bir uçta: burun yön değiştirmeye direniyor':'Motor ortada: yön değiştirmeye istekli'}</div>`:'');
    $('otk').innerHTML=seg(0,'Motor nerede?',[['f','Önde'],['m','Ortada'],['r','Arkada']])+seg(1,'Motorun çevirdiği tekerler?',[['f','Ön'],['r','Arka'],['a','Dördü']])+'<p class="otsay" id="otsay"></p>';
    $('otk').querySelectorAll('button').forEach(b=>b.onclick=()=>{if(won||OTSID!==id)return;const n=b.dataset.i==='0'?b.dataset.v+k[1]:k[0]+b.dataset.v;if(!otCar(n)){const fix=b.dataset.i==='0'?b.dataset.v+'r':'f'+b.dataset.v;k=fix;draw();$('otsay').textContent='Motor ortada ya da arkadayken yalnız ön tekerleri çevirmek pek yapılmaz: ağırlık arkada kalır, ön tekerler patinaj yapar.';}else{k=n;draw();}if(SOUND&&A())tok();seen.add(k);if(s.free&&seen.size>=3)ready();});};
  const ready=()=>bar({main:{l:'Devam',on:()=>{cur.done++;next();}}});
  const NO={snow:'Karda yokuşu çıkamıyor: çekiş yapan tekerlerin üstünde yeterince ağırlık yok.',launch:'Kalkışta patinaj yapıyor: çekiş yapan tekerlerin üstünde yeterince ağırlık yok.',space:'İçeride yer kalmıyor: motor ya da şaft yeri yiyor.',cost:'Çok parça, çok maliyet.',free:'Ön tekerler hâlâ motora bağlı.',mid:'Ağırlık hâlâ bir uçta.'};
  const chk=()=>{if(won)return;tries++;const m=otMiss(k,G);if(!m.length){won=true;otWin(s,tries===1,OTNM[k]);return;}if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:'Bu iş için değil',x:NO[m[0]]},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Değiştir',on:()=>bar({main:{l:'Bu düzeni kur',on:chk}})}});};
  s._set=v=>{k=v;draw();};s._skip=ready;draw();
  if(s.free)bar({main:{l:'En az üç düzen dene',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});else bar({main:{l:'Bu düzeni kur',on:chk}});};
R.otgear=function(s){const id=++OTSID,E=OTE[s.eng],best=otBest(s);let g=s.g||6,tries=0,won=false;
  stage.innerHTML=otHead(s)+`<p class="otname">${E.n} · ${s.v} km/sa</p><div id="otc"></div><div class="otnum" id="otn"></div><p class="otq">Vites</p><div class="otseg">${[2,3,4,5,6].map(x=>`<button data-g="${x}">${x}</button>`).join('')}</div>`;
  const X=r=>20+r/7000*270,Y=t=>112-t/280*95,H=h=>112-h/170*95;
  const draw=()=>{const r=otGear(s.eng,s.v,g),pts=[];for(let q=1000;q<=E.max;q+=100)pts.push([q,otTq(s.eng,q)]);
    $('otc').innerHTML=`<svg viewBox="0 0 300 130" class="otcv"><rect x="${X(E.max)}" y="10" width="${290-X(E.max)}" height="102" class="otred"/><polyline points="${pts.map(([q,t])=>X(q)+','+Y(t)).join(' ')}" class="ottq"/><polyline points="${pts.map(([q,t])=>X(q)+','+H(t*q/7024)).join(' ')}" class="othp"/><line x1="${Math.min(290,X(r.rpm))}" y1="10" x2="${Math.min(290,X(r.rpm))}" y2="112" class="otrp"/>${[1,2,3,4,5,6].map(i=>`<text x="${X(i*1000)}" y="125" class="otax">${i}000</text>`).join('')}<text x="24" y="16" class="otlt">tork</text><text x="24" y="28" class="otlh">güç</text></svg>`;
    $('otn').innerHTML=`<div><small>Devir</small><b>${fmtN(Math.round(r.rpm/50)*50)}</b></div><div><small>Güç</small><b>${r.over?'–':Math.round(r.hp)+' bg'}</b></div><div class="${s.goal.need&&r.F<s.goal.need?'no':''}"><small>Tekerdeki itiş${s.goal.need?` (gereken ${fmtN(s.goal.need)})`:''}</small><b>${r.over?'–':fmtN(Math.round(r.F/10)*10)+' N'}</b></div>`;
    stage.querySelectorAll('.otseg button').forEach(b=>b.classList.toggle('on',+b.dataset.g===g));};
  stage.querySelectorAll('.otseg button').forEach(b=>b.onclick=()=>{if(won||OTSID!==id)return;g=+b.dataset.g;if(SOUND&&A())tok();draw();});
  const chk=()=>{if(won)return;tries++;if(g===best){won=true;otWin(s,tries===1,`${g}. vites`);return;}if(tries===1)cur.tot++;cur.combo=0;buzz();const r=otGear(s.eng,s.v,g);
    const x=r.over?['Devir sınırı aşıldı','Bu hızda bu vites motoru kırmızı bölgeye sokar.']:s.goal==='max'?['Daha çok itiş var','Devir sınırını aşmadan tekerdeki itişi büyüten bir vites daha var.']:r.F<s.goal.need?['İtiş yetmiyor','Araç hız kaybeder. Bir vites küçült.']:r.rpm<1300?['Motor boğuluyor','Devir çok düşük: araç titrer.']:['Gerekenden yüksek devir','Aynı işi daha düşük devirde yapan bir vites var.'];
    bar({fb:{ok:false,t:x[0],x:x[1]},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Vites değiştir',on:()=>bar({main:{l:'Bu viteste kal',on:chk}})}});};
  draw();bar({main:{l:'Bu viteste kal',on:chk}});};
HERO.oto={html:()=>`<div class="hot">${otTop('fr')}</div>`,bind:()=>{}};
/* otads  pick the right ad for a buyer. Each ad shows its spec line as tappable abbreviations (meaning pops up),
          weight, mileage, tyres and price; s.a is the right index, each ad has ex.                                  */
const OTDICT={turbo:'Egzoz gazıyla dönen bir türbin motora fazladan hava basar',PS:'Beygir (metrik)',kW:'Kilovat: × 1,36 = beygir',Nm:'Tork: motorun çevirme kuvveti',
  DCT:'Çift kavramalı otomatik',AT:'Tork konvertörlü klasik otomatik',CVT:'Kademesiz otomatik',MT:'Düz vites (manuel)',FWD:'Önden çekiş',RWD:'Arkadan itiş',AWD:'Dört tekerden çekiş',
  HB:'Hatchback: arkası kapaklı kısa gövde',SW:'Station wagon: uzun tavan, büyük bagaj',SUV:'Yüksek gövdeli arazi tipi',sedan:'Ayrı bagajlı üç kutu gövde',coupe:'İki kapılı, alçak gövde; arka koltuk dar',
  dizel:'Dizel motor: düşük devirde yüksek tork, az yakıt',hibrit:'Benzin motoru + elektrik motoru',NA:'Atmosferik: turbosuz',LSD:'Sınırlı kaymalı diferansiyel'};
R.otads=function(s){let pick=-1,tries=0,done=false,tip='';s._ans=s.a;
  const line=(l,i)=>l.split(' ').map(w=>OTDICT[w]?`<button class="otadw" data-w="${w}" data-i="${i}">${esc(w)}</button>`:`<span>${esc(w)}</span>`).join(' ');
  const draw=()=>{$('otads').innerHTML=s.ads.map((a,i)=>`<div class="otad${pick===i?' on':''}${done&&i===s.a?' best':''}" data-i="${i}"><div class="otadh"><b>${esc(a.t)}</b><span>${esc(a.price)}</span></div>
      <div class="otadl">${line(a.line,i)}</div><div class="otadk">${(a.kv||[]).map(([k,v])=>`<span>${esc(k)} <b>${esc(v)}</b></span>`).join('')}</div>
      ${tip&&tip.i===i?`<p class="otadt">${esc(tip.w)}: ${esc(OTDICT[tip.w])}</p>`:''}${done?`<p class="otadx">${fmt(a.ex)}</p>`:''}</div>`).join('');
    $('otads').querySelectorAll('.otad').forEach(d=>d.onclick=e=>{const w=e.target.closest('.otadw');if(w){tip={w:w.dataset.w,i:+w.dataset.i};draw();return;}if(done)return;pick=+d.dataset.i;draw();bar({main:{l:'Bunu al',on:check}});});};
  const check=()=>{tries++;const ok=pick===s.a;done=ok||tries>=2;draw();
    if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:'İyi seçim',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();
    bar({fb:{ok:false,t:'Bu ilan uymuyor',x:fmt(s.ads[pick].ex)},main:done?{l:'Devam',on:pass}:{l:'Başka ilan seç',on:()=>{bar({main:{l:'Bir ilan seç',dis:true,on:()=>{}}});}}});};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><p class="otadhint">Kısaltmalara dokun, anlamı açılır.</p><div id="otads"></div>`;
  draw();bar({main:{l:'Bir ilan seç',dis:true,on:()=>{}}});
  s._auto=()=>{pick=s.a;draw();check();};};
/* araba: a car from the side (the silhouettes of otbody). tip body key, c colour, egim nose angle (+ dips), yo yr load arrows on front/rear axle 0..1.5,
   kutu 1 shows the boxes, motor f|m|r, ceken f|r|a coloured wheels, bagaj 1 open boot note */
const OTP={},otP=d=>OTP[d]||(OTP[d]=new Path2D(d));
ACT.araba=(x,a)=>{const k=a.tip||'sedan',B=OTB[k],K=a.T||0,s=1.75,yr=k==='suv'||k==='pickup'?11:10,cek=a.ceken||'';x.save();x.scale(s,s);x.translate(-80,-56);aR(x,-20,56,200,2,0,'rgba(0,0,0,.18)');x.save();x.translate(80,44);x.rotate(-(a.egim||0)*Math.PI/180);x.translate(-80,-44);x.fillStyle=a.c||'#3f78b8';x.fill(otP(B[2]));if(B[3]){x.fillStyle='#d6e6f2';x.fill(otP(B[3]));}aR(x,7,k==='suv'||k==='pickup'?26:35,5,4,1.5,'#ffe9a0');
  if(a.kutu){x.strokeStyle='#ffb300';x.lineWidth=2;x.setLineDash([4,3]);const Q={sedan:[[4,26,29],[35,11,78],[115,24,42]],hatch:[[14,24,24],[40,10,103]],station:[[4,26,29],[35,9,121]],suv:[[6,16,28],[36,1,118]],cross:[[10,20,28],[38,5,108]],van:[[6,20,26],[32,0,120]]}[k]||[];for(const [X,Y,w] of Q)x.strokeRect(X,Y,w,46-Y);x.setLineDash([]);}if(a.motor){const X={f:20,m:92,r:130}[a.motor];aR(x,X-9,28,20,13,2,'#d9822b');aT(x,'motor',X+1,k==='sedan'||a.motor!=='f'?8:6,8,'#7a3f08');}x.restore();
  [36,124].forEach((X,i)=>{const on=cek==='a'||(cek==='f'&&!i)||(cek==='r'&&i);aE(x,on?'#d9822b':'#22252b',X,46,yr);aE(x,'#c9ced4',X,46,5);x.save();x.translate(X,46);x.rotate(-(a.hiz?K*9:0));aL(x,'#8a9097',1.6,[[-4,0],[4,0]]);aL(x,'#8a9097',1.6,[[0,-4],[0,4]]);x.restore();});
  const yk=(X,v)=>{if(!v)return;const l=v*16;aL(x,'#c0392b',3.2,[[X,62],[X,62+l]]);aP(x,'#c0392b',[[X-5,62+l-1],[X+5,62+l-1],[X,62+l+7]]);};yk(36,a.yo);yk(124,a.yr);x.restore();if(a.t)aT(x,a.t,0,a.yo||a.yr?72:26,a.z1||16);};
/* yol: a bend seen from above, araba path normal | on (understeer, runs wide) | arka (oversteer, tail out) */
ACT.donus=(x,a)=>{const K=a.T||0,u=Math.min(1,(K%3.2)/2.2),m=a.tur||'normal';x.lineCap='butt';x.strokeStyle='#5b6067';x.lineWidth=74;x.beginPath();x.moveTo(-60,145);x.lineTo(-60,40);x.quadraticCurveTo(-60,-60,60,-60);x.lineTo(240,-60);x.stroke();x.strokeStyle='rgba(255,255,255,.75)';x.lineWidth=2.5;x.setLineDash([12,10]);x.beginPath();x.moveTo(-60,145);x.lineTo(-60,40);x.quadraticCurveTo(-60,-60,60,-60);x.lineTo(240,-60);x.stroke();x.setLineDash([]);
  const P=q=>{if(q<0.35)return [-60,145-q/0.35*105,0];const w=Math.min(1,(q-0.35)/0.45),X=(1-w)*(1-w)*-60+2*w*(1-w)*-60+w*w*60,Y=(1-w)*(1-w)*40+2*w*(1-w)*-60+w*w*-60;if(q<0.8)return [X,Y,Math.atan2(2*(1-w)*0+2*w*120,2*(1-w)*100)];return [60+(q-0.8)/0.2*110,-60,Math.PI/2];};let [X,Y,g]=P(u);if(m==='on'&&u>0.4){const e=(u-0.4)/0.6;const p=P(0.4);X=p[0]+e*26;Y=p[1]-e*170;g=0.25;}if(m==='arka'&&u>0.45)g+=(u-0.45)*2.1;x.save();x.translate(X,Y);x.rotate(g);aR(x,-13,-26,26,52,7,'#c8372d');aR(x,-10,-12,20,11,3,'#d6e6f2');aR(x,-10,12,20,8,3,'#d6e6f2');for(const s of [-1,1]){x.save();x.translate(s*13,-16);x.rotate(m==='arka'&&u>0.5?-0.6:u>0.3&&u<0.85?0.4:0);aR(x,-3,-6,6,12,2,'#111');x.restore();aR(x,s*13-3,10,6,12,2,'#111');}x.restore();if(a.t)aT(x,a.t,0,132,17);};
/* lyan: a tyre sidewall with its code; par = which part glows 0..4 */
ACT.lyan=(x,a)=>{x.save();x.translate(0,250);aE(x,'#26282d',0,0,300);aE(x,'#33363c',0,0,282);aE(x,'#9aa1a8',0,0,176);aE(x,'#26282d',0,0,168);const D=[['205',-0.66],['/55',-0.36],['R16',0],['91',0.33],['V',0.53]];D.forEach(([s,g],i)=>{x.save();x.rotate(g);aT(x,s,0,-216,33,a.par===i?'#ffc933':'#e8eaec');x.restore();});if(a.dot){x.save();x.rotate(0.52);aT(x,a.dot,0,-222,22,a.par===5?'#ffc933':'#aab0b6');x.restore();}x.restore();};
