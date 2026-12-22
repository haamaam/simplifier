/* ── soap workshop ─────────────────────────────────────────────────────────
   Real soapmaking numbers: NaOH saponification values and fatty-acid profiles of common oils give
   the five usual bar qualities (hardness, cleansing, conditioning, bubbly, creamy).
     soap   formula bench: set oil percentages, reach quality ranges (goal) under rules (min/max/ban)
     lye    weigh the lye for a recipe on a kitchen scale (± 1 %)
     temp   bring lye solution and oils to a matching temperature, then mix
     trace  hold the stick blender until the batter reaches the wanted trace, no further
     soapq  look at a bar (with a defect) and answer
     info w:'cure'  curing timeline; w:'bench' free formula playground                          */
const OIL={ // [lauric, myristic, palmitic, stearic, ricinoleic, oleic, linoleic, linolenic], SAP NaOH, colour
 zeytin:{n:'Zeytinyağı',fa:[0,0,14,3,0,69,12,1],sap:0.135,col:'#e7e0a8'},
 hindistan:{n:'Hindistan cevizi yağı',fa:[48,19,9,3,0,8,2,0],sap:0.183,col:'#fbf8ef'},
 palm:{n:'Palm yağı',fa:[0,1,44,5,0,39,10,0],sap:0.142,col:'#f6ead0'},
 hint:{n:'Hint yağı',fa:[0,0,1,1,90,4,4,0],sap:0.128,col:'#f4eccb'},
 shea:{n:'Shea yağı',fa:[0,0,5,40,0,48,6,0],sap:0.128,col:'#f3ead6'},
 kakao:{n:'Kakao yağı',fa:[0,0,28,33,0,35,3,0],sap:0.137,col:'#efe0c0'},
 aycicek:{n:'Ayçiçek yağı',fa:[0,0,7,4,0,16,70,1],sap:0.134,col:'#f3ecc0'},
 badem:{n:'Tatlı badem yağı',fa:[0,0,7,2,0,71,18,0],sap:0.136,col:'#f2ebc8'},
 ic:{n:'Sığır iç yağı',fa:[0,6,28,22,0,36,3,1],sap:0.143,col:'#f7f1e2'}};
const QL=[['hard','Sertlik',29,54],['clean','Temizleme',12,22],['cond','Nemlendirme',44,69],['bubbly','Köpük',14,46],['creamy','Kremsilik',16,48]];
function quals(mix){const q={hard:0,clean:0,cond:0,bubbly:0,creamy:0};let tot=0;
  for(const [k,p] of Object.entries(mix)){if(!p||!OIL[k])continue;tot+=p;const [la,my,pa,st,ri,ol,li,ln]=OIL[k].fa,w=p/100;
    q.hard+=(la+my+pa+st)*w;q.clean+=(la+my)*w;q.cond+=(ol+li+ln+ri)*w;q.bubbly+=(la+my+ri)*w;q.creamy+=(pa+st+ri)*w;}
  for(const k in q)q[k]=Math.round(q[k]);q.tot=tot;return q;}
const lyeOf=(grams,sf)=>Object.entries(grams).reduce((a,[k,g])=>a+g*OIL[k].sap,0)*(1-(sf||0)/100);
function mixCol(mix){let r=0,g=0,b=0,t=0;for(const [k,p] of Object.entries(mix)){if(!p)continue;const c=OIL[k].col;r+=parseInt(c.slice(1,3),16)*p;g+=parseInt(c.slice(3,5),16)*p;b+=parseInt(c.slice(5,7),16)*p;t+=p;}
  return t?`rgb(${r/t|0},${g/t|0},${b/t|0})`:'#eee';}

/* a bar of soap; look: {col, soft 0..1, ash, pocket, sweat, crack, gel, lumpy, label} */
function barSvg(L,small){L=L||{};const col=L.col||'#efe3c4',rx=6+(L.soft||0)*22,dy=(L.soft||0)*10;
  const R=rng(42);let defects='';
  if(L.gel)defects+=`<ellipse cx="100" cy="74" rx="52" ry="26" fill="rgba(170,120,40,.28)"/>`;
  if(L.ash)for(let i=0;i<90;i++)defects+=`<circle cx="${24+R()*152}" cy="${30+dy+R()*26}" r="${0.8+R()*2.2}" fill="rgba(255,255,255,${0.5+R()*0.4})"/>`;
  if(L.pocket)for(let i=0;i<6;i++)defects+=`<ellipse cx="${40+R()*120}" cy="${50+R()*50}" rx="${3+R()*5}" ry="${2+R()*4}" fill="#fff" stroke="rgba(0,0,0,.15)"/>`;
  if(L.sweat)for(let i=0;i<14;i++){const x=26+R()*148,y=34+R()*70;defects+=`<ellipse cx="${x}" cy="${y}" rx="2.6" ry="3.4" fill="rgba(255,236,150,.9)" stroke="rgba(160,120,20,.5)"/><circle cx="${x-0.8}" cy="${y-1}" r=".9" fill="#fff"/>`;}
  if(L.crack)defects+=`<path d="M60 ${32+dy} l12 14 -8 10 14 12 -6 14 M128 ${32+dy} l-10 16 8 8 -12 14" fill="none" stroke="rgba(90,60,20,.55)" stroke-width="2.4"/>`;
  const top=L.lumpy?`M18 ${36+dy} q12 -10 22 0 t22 -2 t22 4 t22 -6 t22 4 t22 -3 t28 3`:'';
  return `<svg class="bar${small?' sm':''}" viewBox="0 0 200 140" aria-hidden="true"><ellipse cx="100" cy="128" rx="88" ry="8" fill="rgba(0,0,0,.18)"/>
    <rect x="14" y="${26+dy}" width="172" height="${96-dy}" rx="${rx}" fill="${col}" stroke="rgba(0,0,0,.18)" stroke-width="2"/>
    <rect x="22" y="${32+dy}" width="156" height="${14}" rx="${Math.max(4,rx-4)}" fill="rgba(255,255,255,.28)"/>
    ${top?`<path d="${top}" fill="none" stroke="${col}" stroke-width="10" stroke-linecap="round"/>`:''}${defects}
    ${L.label?`<text x="100" y="${84+dy/2}" text-anchor="middle" font-size="15" font-weight="800" fill="rgba(0,0,0,.35)">${esc(L.label)}</text>`:''}</svg>`;}
/* lather: big airy bubbles from 'bubbly', small dense ones from 'creamy' */
function latherSvg(q){const R=rng(9);let s='';const nb=Math.round(q.bubbly/3),nc=Math.round(q.creamy/1.6);
  for(let i=0;i<nc;i++)s+=`<circle cx="${20+R()*160}" cy="${54+R()*40}" r="${1.6+R()*2.4}" fill="rgba(255,255,255,.92)" stroke="rgba(120,150,170,.45)"/>`;
  for(let i=0;i<nb;i++)s+=`<circle cx="${20+R()*160}" cy="${30+R()*60}" r="${5+R()*9}" fill="rgba(255,255,255,.35)" stroke="rgba(120,150,170,.7)"/>`;
  return `<svg class="lather" viewBox="0 0 200 110" aria-hidden="true"><rect x="0" y="0" width="200" height="110" rx="14" fill="#cfe3ee"/>${s}<text x="10" y="104" font-size="11" font-weight="800" fill="#4a6a7a">Köpük testi</text></svg>`;}
const qBars=(q,goal)=>QL.map(([k,n,lo,hi])=>{const v=q[k],inr=v>=lo&&v<=hi,on=!goal||goal.includes(k);
  return `<div class="qrow${on?'':' dim'}"><span>${n}</span><div class="qtrack"><i class="qzone" style="left:${lo}%;width:${hi-lo}%"></i><i class="qv${inr?' in':''}" style="left:calc(${Math.min(100,v)}% - 2px)"></i></div><b>${v}</b></div>`;}).join('');

/* formula bench (task or playground) */
function benchUI(s,p){const oils=s.oils||Object.keys(OIL);
  return `<div class="bench"><div class="bview"><div id="bb${p}"></div><div id="bl${p}"></div></div>
    <div class="qbox" id="qb${p}"></div><p class="tot" id="tt${p}"></p>
    <div class="oils">${oils.map(k=>`<div class="oil"><label for="o${p}${k}">${esc(OIL[k].n)}</label><input type="range" id="o${p}${k}" min="0" max="100" step="5" value="${(s.start||{})[k]||0}"><output id="ov${p}${k}"></output></div>`).join('')}</div></div>`;}
function benchBind(s,p,onChange){const oils=s.oils||Object.keys(OIL),mix={};
  const draw=()=>{oils.forEach(k=>{mix[k]=+$('o'+p+k).value;$('ov'+p+k).textContent='%'+mix[k];});const q=quals(mix);
    $('qb'+p).innerHTML=qBars(q,s.goal);$('tt'+p).innerHTML=`Toplam: <b class="${q.tot===100?'ok':'no'}">%${q.tot}</b>${q.tot===100?'':' — yağlar %100 etmeli'}`;
    const soft=Math.max(0,Math.min(1,(29-q.hard)/20));$('bb'+p).innerHTML=q.tot?barSvg({col:mixCol(mix),soft}):'';$('bl'+p).innerHTML=q.tot?latherSvg(q):'';
    if(onChange)onChange(q,mix);};
  oils.forEach(k=>$('o'+p+k).addEventListener('input',draw));draw();return ()=>({q:quals(mix),mix:{...mix}});}

/* kitchen scale */
function scaleUI(){return `<div class="scale"><div class="sdish"></div><div class="sbody"><output id="sw">0</output><span>g</span></div>
  <div class="sbtn">${[-10,-1,1,10].map(d=>`<button class="listen alt" data-d="${d}"><span class="lt">${d>0?'+':''}${d} g</span></button>`).join('')}</div></div>`;}

const SOAPR={
 soap(s){let tries=0;
   stage.innerHTML=`${s.kicker?`<p class="kicker">${esc(s.kicker)}</p>`:''}<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>${benchUI(s,'')}<p class="note" id="hn"></p>`;
   const get=benchBind(s,'');
   const check=()=>{const {q,mix}=get(),bad=[];tries++;
     if(q.tot!==100)bad.push(`Yağların toplamı %${q.tot}; tam %100 olmalı.`);
     for(const [k,n,lo,hi] of QL)if((s.goal||[]).includes(k)&&(q[k]<lo||q[k]>hi))bad.push(`${n} ${q[k]}: ${q[k]<lo?'düşük':'yüksek'} (hedef ${lo}–${hi}).`);
     for(const [k,v] of Object.entries(s.min||{}))if((mix[k]||0)<v)bad.push(`${OIL[k].n} en az %${v} olmalı.`);
     for(const [k,v] of Object.entries(s.max||{}))if((mix[k]||0)>v)bad.push(`${OIL[k].n} en fazla %${v} olabilir.`);
     for(const k of s.ban||[])if(mix[k])bad.push(`Bu tarifte ${OIL[k].n} kullanılmıyor.`);
     if(s.minOils&&Object.values(mix).filter(Boolean).length<s.minOils)bad.push(`En az ${s.minOils} farklı yağ kullan.`);
     if(!bad.length){if(tries===1){cur.tot++;cur.ok++;}cur.xp+=20;cur.done++;hit(true);upd();
       bar({fb:{ok:true,t:pick(['Sağlam formül!','Bu sabun olur!','Usta işi!']),x:fmt(s.ex||'')+(s.kagit?kagitH(mix,s.kagit):'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();if(tries>=2&&s.hint)$('hn').innerHTML='<b>İpucu:</b> '+fmt(s.hint);
     bar({fb:{ok:false,t:'Henüz değil',x:esc(bad.join(' '))},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Formülü dene',on:check}});},
 lye(s){const need=lyeOf(s.recipe,s.sf),tol=Math.max(1,need*0.01);s._need=need;let w=0,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><table class="recipe">${Object.entries(s.recipe).map(([k,g])=>`<tr><td>${esc(OIL[k].n)}</td><td>${g} g</td><td class="sap">SAP ${String(OIL[k].sap).replace(".",",")}</td></tr>`).join('')}<tr class="sf"><td>Süper yağ</td><td>%${s.sf||0}</td><td></td></tr></table>${scaleUI()}<p class="note" id="hn"></p>`;
   const show=()=>{$('sw').textContent=w;$('main').disabled=!w;};
   stage.querySelectorAll('.sbtn button').forEach(b=>b.onclick=()=>{w=Math.max(0,w+ +b.dataset.d);show();if(SOUND&&A())tok();});
   const how=`${Object.entries(s.recipe).map(([k,g])=>`${g} × ${String(OIL[k].sap).replace('.',',')}`).join(' + ')} = ${fmtN(Math.round(lyeOf(s.recipe,0)*10)/10)} g${s.sf?`; %${s.sf} süper yağ için × ${fmtN(1-s.sf/100)} = ${fmtN(Math.round(need*10)/10)} g`:''}.`;
   const check=()=>{tries++;const ok=Math.abs(w-need)<=tol;
     if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.xp+=20;cur.done++;hit(true);upd();bar({fb:{ok:true,t:'Terazi doğru!',x:'Hesap: '+how+' '+fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();
     const msg=w>need?`${w} g fazla: sabunda serbest kostik kalır, cildi yakar.`:`${w} g az: yağların bir kısmı sabunlaşmaz, sabun yağlı ve yumuşak olur, çabuk bozulur.`;
     if(tries>=2)$('hn').innerHTML='<b>İpucu:</b> Her yağın gramını kendi SAP sayısıyla çarp, sonuçları topla'+(s.sf?`, sonra %${s.sf} indir.`:'.');
     bar({fb:{ok:false,t:'Tartı tutmadı',x:msg},alt:tries>=3?{l:'Hesabı göster',on:()=>{w=Math.round(need);show();bar({fb:{ok:true,t:'Hesap şöyle',x:how},main:{l:'Devam',on:()=>{cur.done++;next();}}});}}:null,main:{l:'Tekrar tart',on:check}});};
   bar({main:{l:'Tartımı onayla',dis:true,on:check}});},
 temp(s){let lt=s.lye0||85,ot=s.oil0||22,heat=false,t=0,iv=0,done=false;const lo=s.lo||35,hi=s.hi||45,gap=s.gap||5;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="thermos"><div class="th"><span>Kostikli su</span><div class="tube"><i id="tl"></i></div><output id="vl"></output></div><div class="th"><span>Yağlar</span><div class="tube"><i id="to"></i></div><output id="vo"></output></div></div>
     <div class="ctl"><button class="toggle" id="ht" aria-pressed="false">Ocak: kapalı</button><span class="clock" id="ck">0 dk</span></div><p class="note">Zaman hızlandırılmış: 1 saniye = 1 dakika. Hedef: ikisi de ${lo}–${hi} °C ve aralarındaki fark en fazla ${gap} °C.</p>`;
   const show=()=>{for(const [i,v] of [['l',lt],['o',ot]]){$('t'+i).style.height=Math.min(100,v)+'%';$('t'+i).className=v>=lo&&v<=hi?'in':v>hi?'hot':'';$('v'+i).textContent=Math.round(v)+' °C';}$('ck').textContent=t+' dk';};
   iv=setInterval(()=>{if(!$('tl')){clearInterval(iv);return;}t++;lt=22+(lt-22)*0.93;if(heat)ot+=3.2;else ot=22+(ot-22)*0.97;show();},1000);tmr=iv;
   on('ht',()=>{heat=!heat;$('ht').setAttribute('aria-pressed',heat);$('ht').textContent='Ocak: '+(heat?'açık':'kapalı');});
   const go=()=>{if(done)return;const ok=lt>=lo&&lt<=hi&&ot>=lo&&ot<=hi&&Math.abs(lt-ot)<=gap;
     if(ok){done=true;clearInterval(iv);cur.tot++;cur.ok++;cur.xp+=20;cur.done++;hit(true);upd();bar({fb:{ok:true,t:'Tam kıvamında!',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     buzz();const why=lt>hi?'Kostikli su hâlâ çok sıcak: iz çok hızlı gelir, sabun kalıpta ısınıp çatlayabilir.':ot<lo?'Yağlar soğuk: katı yağlar donar, karışım düzgün emülsiyon olmaz.':ot>hi?'Yağlar fazla ısındı: ocağı kapat, biraz soğusun.':lt<lo?'Kostikli su fazla soğudu.':'Sıcaklıklar arasında fark çok.';
     bar({fb:{ok:false,t:'Biraz bekle',x:why},main:{l:'Karıştır',on:go}});};
   show();bar({main:{l:'Karıştır',on:go}});},
 trace(s){const want=s.want||'hafif',W={hafif:[0.25,0.45],orta:[0.45,0.7],kalin:[0.7,0.9]}[want],speed=(s.speed||1)*0.06;let v=0,hold=false,raf2=0,done=false,drip=[];
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><canvas class="pot" id="pt" width="360" height="240"></canvas><p class="stg" id="sg"></p>
     <div class="ctl"><button class="dpad blend" id="bl">Blender (basılı tut)</button><button class="listen alt" id="dr"><span class="lt">Damlat ve bak</span></button></div>`;
   const cv=$('pt'),x=cv.getContext('2d');
   const stage_=()=>v<0.25?'Henüz emülsiyon yok: yüzeyde yağ damarları var.':v<0.45?'Hafif iz: damlalar yüzeyde bir an iz bırakıp kayboluyor.':v<0.7?'Orta iz: muhallebi kıvamı, damlalar yüzeyde bekliyor.':v<0.9?'Kalın iz: puding kıvamı.':'Dondu! Kaşıkla kalıba bastırılabilir ama desen yapılamaz.';
   const draw=()=>{x.clearRect(0,0,360,240);x.fillStyle='#6e7b85';x.beginPath();x.ellipse(180,130,170,100,0,0,7);x.fill();
     const a=Math.min(1,0.35+v*0.8);x.fillStyle=`rgba(${232-v*10|0},${214-v*6|0},${150+v*70|0},${a})`;x.beginPath();x.ellipse(180,130,156,88,0,0,7);x.fill();
     if(v<0.25){x.strokeStyle='rgba(200,170,60,.6)';x.lineWidth=3;for(let i=0;i<6;i++){x.beginPath();x.moveTo(60+i*40,110+(i%2)*30);x.quadraticCurveTo(90+i*40,90+(i%3)*40,120+i*40,120);x.stroke();}}
     const now=performance.now();drip=drip.filter(d=>now-d.t<d.life);
     for(const d of drip){const al=1-(now-d.t)/d.life;x.strokeStyle=`rgba(255,250,235,${al})`;x.lineWidth=5;x.lineCap='round';x.beginPath();x.moveTo(d.x,d.y);x.bezierCurveTo(d.x+30,d.y-20,d.x+60,d.y+20,d.x+90,d.y);x.stroke();}
     x.fillStyle='#9aa4ab';x.fillRect(170,0,20,hold?120:70);x.fillStyle='#5b656c';x.fillRect(160,hold?112:62,40,16);
     $('sg').textContent=done?stage_():drip.length?'Damlaya bak: ne kadar kalıyor?':'Damlat ve izine bak.';};
   const loop=()=>{if(!$('pt'))return;if(hold&&!done)v=Math.min(1,v+speed/60*(1+v));draw();raf2=requestAnimationFrame(loop);};raf=raf2=requestAnimationFrame(loop);
   const bl=$('bl');const st=e=>{e.preventDefault();hold=true;},en=()=>{hold=false;};
   bl.addEventListener('pointerdown',st);bl.addEventListener('pointerup',en);bl.addEventListener('pointerleave',en);
   on('dr',()=>{drip.push({x:120,y:120+Math.random()*30,t:performance.now(),life:v<0.25?150:v<0.45?1300:v<0.7?3200:6000});});
   const check=()=>{const ok=v>=W[0]&&v<W[1],over=v>=W[1];
     if(ok){done=true;cur.tot++;cur.ok++;cur.xp+=20;cur.done++;hit(true);upd();bar({fb:{ok:true,t:'İz yakalandı!',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     buzz();if(over){bar({fb:{ok:false,t:'Fazla karıştırdın',x:`${stage_()} Blenderı kısa vuruşlarla kullan, arada damlatıp bak. Yeni bir karışımla tekrar dene.`},main:{l:'Yeni karışım',on:()=>{v=0;bar({main:{l:'Kalıba dök',on:check}});}}});}
     else bar({fb:{ok:false,t:'Erken',x:stage_()+' Biraz daha karıştır.'},main:{l:'Kalıba dök',on:check}});};
   s._auto=()=>{v=(W[0]+W[1])/2;check();};bar({main:{l:'Kalıba dök',on:check}});},
 soapq(s){const {o,a}=shuf(s);choice(o,a,s.ex,`<p class="kicker">${esc(s.kicker||'Sabuna bak')}</p><h2>${esc(s.q)}</h2><div class="barq">${barSvg(s.look)}</div>`);}
};
Object.assign(R,SOAPR);
W.bench={html:s=>benchUI(s,'w'),bind:s=>{benchBind(s,'w');}};
W.cure={html:()=>`<div class="cure"><div id="cbar"></div><input type="range" id="cw" min="0" max="8" step="1" value="0" aria-label="Hafta"><div class="cstat" id="cs"></div></div>`,
  bind:s=>{const f=()=>{const w=+$('cw').value,soft=Math.max(0,0.6-w*0.12),ph=Math.max(9.3,10.6-w*0.25),water=Math.round(Math.min(12,w*2.6));
    $('cbar').innerHTML=barSvg({col:'#efe3c4',soft,label:w+'. hafta'});
    $('cs').innerHTML=`<span><b>${w}</b> hafta</span><span>Su kaybı <b>%${water}</b></span><span>pH <b>${fmtN(Math.round(ph*10)/10)}</b></span><span>${w<4?'Henüz değil':w<6?'Kullanılabilir':'Olgun'}</span>`;};
    $('cw').addEventListener('input',f);f();}};
HERO.soap={html:()=>`<div class="hsoap">${barSvg({col:'#e9dba0'})}${barSvg({col:'#f6efe0'})}${barSvg({col:'#e7c9a8'})}</div>`,bind:()=>{}};
/* recipe card in grams: oils g, 5 % superfat, water twice the lye, scent 3 % */
function kagitH(mix,g){const R0=Object.fromEntries(Object.entries(mix).filter(([,p])=>p).map(([k,p])=>[k,g*p/100])),l=lyeOf(R0,5);return `<table class="recipe"><tr><td><b>Tarif kâğıdın</b></td><td>${g} g yağ</td></tr>${Object.entries(R0).map(([k,v])=>`<tr><td>${OIL[k].n}</td><td>${Math.round(v)} g</td></tr>`).join('')}<tr><td>Kostik (%5 süper yağ)</td><td><b>${fmtN(Math.round(l*10)/10)} g</b></td></tr><tr><td>Su (kostiğin iki katı)</td><td><b>${Math.round(l*2)} g</b></td></tr><tr><td>Koku (en çok %3)</td><td>${Math.round(g*0.03)} g</td></tr></table>`;}
/* beher: a jug. dol 0..1 filled, c colour, buhar 1 steam, tane 1 white grains falling in */
ACT.beher=(x,a)=>{const d=a.dol??0.5,K=a.T||0;aR(x,-44,-104,88,104,10,'rgba(205,222,232,.45)');if(d>0)aR(x,-39,-4-92*d,78,92*d,7,a.c||'#bfe0f2');x.strokeStyle='#8fa2ae';x.lineWidth=4;x.beginPath();x.roundRect(-44,-104,88,104,10);x.stroke();for(let i=1;i<4;i++)aL(x,'#8fa2ae',2,[[-42,-i*24],[-30,-i*24]]);
  if(a.buhar)for(let i=0;i<5;i++){const u=(K*0.45+i/5)%1;aE(x,`rgba(170,180,190,${0.5*(1-u)})`,-24+i*12+Math.sin(K*2+i)*5,-110-u*52,6+u*10);}if(a.tane)for(let i=0;i<9;i++){const u=(K*0.8+i/9)%1;aE(x,'#ffffff',-14+(i*17)%28,-168+u*92,3.4);}if(a.t)aT(x,a.t,0,22,a.z1||15);};
/* sab: soap molecule, a water-loving head and an oil-loving tail pointing right */
const sabM=(x,X,Y,g,s)=>{x.save();x.translate(X,Y);x.rotate(g);x.scale(s,s);x.strokeStyle='#d99a2b';x.lineWidth=4.5;x.lineCap='round';x.beginPath();x.moveTo(8,0);for(let i=1;i<=5;i++)x.lineTo(8+i*8,i%2?-4:4);x.stroke();aE(x,'#3f86b5',0,0,8.5);x.restore();};
ACT.sab=(x,a)=>{sabM(x,-22,0,0,a.w||1.6);if(a.t)aT(x,a.t,0,40,15);};
/* misel: dirt caught by n soap molecules, kapla 0..1 how far they have closed in */
ACT.misel=(x,a)=>{const n=a.n??14,k=a.kapla??1;aE(x,a.kc||'#6b5a2a',0,0,a.w||34);for(let i=0;i<n;i++){const g=i/n*6.283,d=(a.w||34)+34+(1-k)*(70+(i%3)*24);sabM(x,Math.cos(g)*d,Math.sin(g)*d,g+3.1416,0.95);}if(a.t)aT(x,a.t,0,5,14,'#fff');};
/* kalip: soap in a wooden mould, dol 0..1, jel 0..1 the hot dark core */
ACT.kalip=(x,a)=>{aR(x,-92,-62,184,62,6,'#a87848');aR(x,-82,-54,164,48,3,'#7a5230');const d=a.dol??1;if(d>0)aR(x,-82,-6-48*d,164,48*d,3,a.c||'#efe3c4');if(a.jel)aE(x,`rgba(190,120,30,${0.55*Math.min(1,a.jel)})`,0,-30,78*a.jel,22*a.jel);if(a.havlu)aR(x,-100,-74,200,30,12,'#7a9ac0');if(a.t)aT(x,a.t,0,22,15);};
/* kalipsabun: the bar of barSvg on the stage; same look fields */
const SBI={};
ACT.kalipsabun=(x,a)=>{const L={col:a.c||'#e9dba0',soft:a.yum||0,ash:a.kul,pocket:a.cep,sweat:a.ter,gel:a.jel,crack:a.cat},u=JSON.stringify(L);let I=SBI[u];if(!I){I=SBI[u]=new Image();I.src='data:image/svg+xml;utf8,'+encodeURIComponent(barSvg(L).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" width="400" height="280" '));}if(I.complete&&I.width)x.drawImage(I,-80,-104,160,112);if(a.t)aT(x,a.t,0,24,a.z1||15);};
/* gozluk + eldiven for the workbench */
ACT.gozluk=(x,a)=>{for(const s of [-1,1]){aR(x,s*18-17,-13,34,26,9,'rgba(150,200,230,.6)');x.strokeStyle='#33353d';x.lineWidth=4;x.beginPath();x.roundRect(s*18-17,-13,34,26,9);x.stroke();}if(a.t)aT(x,a.t,0,34,15);};
ACT.eldiven=(x,a)=>{for(const s of [-1,1]){x.save();x.translate(s*20,0);aR(x,-12,-8,24,36,7,a.c||'#e8b23a');for(let i=0;i<4;i++)aR(x,-12+i*6,-24+(i%3)*2,5.4,20,3,a.c||'#e8b23a');aR(x,s>0?-18:12,-2,6,17,3,a.c||'#e8b23a');x.restore();}if(a.t)aT(x,a.t,0,46,15);};
ACT.pencere=(x,a)=>{aR(x,-34,-40,68,80,3,'#fff');aR(x,-28,-34,56,68,1,'#bfe0f5');const k=a.acik||0;aR(x,-28,-34,28*(1-k*0.7),68,0,'rgba(255,255,255,.55)');aR(x,28-28*(1-k*0.7),-34,28*(1-k*0.7),68,0,'rgba(255,255,255,.55)');aL(x,'#8a6a45',4,[[0,-34],[0,34]]);if(k)for(let i=0;i<3;i++){const u=((a.T||0)*0.5+i/3)%1;aL(x,`rgba(90,150,190,${1-u})`,3,[[-20+u*70,-18+i*16],[u*70,-18+i*16]]);}if(a.t)aT(x,a.t,0,58,15);};
