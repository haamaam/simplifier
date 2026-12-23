/* ── Çernobil gecesi (NK) ──────────────────────────────────────────────────────
     nktut     bring the power into a band with the control rods and hold it: s.bas start MW, s.bant [lo,hi], s.sn seconds, s.kay drift (xenon)
     nkbosluk  two unlabelled reactors, one pump slider: find the one that settles down by itself (s.ters swaps the sides)
     nkzehir   raise the power to 200 MW with at least 15 rods left inside; only waiting about a day makes that possible
     nkdugme   press AZ-5 with N rods inside; find the smallest N at which the button is still safe
     nkdoz     clear the roof: tool, lead apron, seconds per man; nobody above 250 mSv, s.is loads with s.kisi men
   All of them are simplified teaching models with invented units of reactivity; the real numbers are only in the texts.
   Actors: kor (core cut open), santral (whole plant), gosterge (dial), otobus, itfaiye, helikopter, robot
   bot: s._auto()                                                                                                    */
/*NKCORE*/
/* hold: N rods inside keep the power at 1600-90·(N-30-drift); lag about 2 s */
const nkDenge=(P,t,kay)=>30+(1600-P)/90-(kay||0)*t;
function nkTutAdim(P,N,t,kay,dt){return Math.max(20,Math.min(3400,P*(1+0.05*(nkDenge(P,t,kay)-N)*dt)));}
/* two reactors: water w (0.4..1). tip 1 = steam raises the power, tip -1 = steam lowers it */
function nkBosAdim(P,w,tip,dt){const buhar=Math.min(1.6,P/w/200);return Math.max(8,Math.min(3000,P*(1+(tip>0?0.55*(buhar-1):-0.8*(buhar-1))*dt)));}
/* xenon after the power drop at 00:28, h hours later (1 = level before the drop) and the rods that may stay inside */
function nkX(h){const a=0.1035,b=0.0753,I=2.18;return Math.exp(-b*h)+a*I/(b-a)*(Math.exp(-a*h)-Math.exp(-b*h));}
const nkPay=h=>Math.floor(12-40*(nkX(h)-1));
/* AZ-5 with N rods inside: power (200 MW = 1) every 0.05 s for 8 s; boom when it passes 100 */
function nkAz(N){const L=[1];let P=1,M=(30-N)/30;for(let i=1;i<=160;i++){const t=i*0.05,uc=t<1.5?t/1.5:Math.max(0,1-(t-3.5)/3.5),r=3.5*M*Math.min(1,uc)-0.16*t-1.1*(N/30)*Math.min(1,t/3)+0.02*Math.min(P-1,40);P=Math.max(0.02,P*(1+r*0.05));L.push(Math.min(P,130));if(P>100){while(L.length<161)L.push(130);return{L,boom:true};}}return{L,boom:false};}
function nkSinir(){for(let n=2;n<=30;n++)if(!nkAz(n).boom)return n;return null;}
/* roof: dose per second, seconds lost running in and out, seconds per load */
const NKALET=[{n:'Kısa kürek',r:4,p:14},{n:'Uzun saplı kürek',r:2.6,p:18}],NKONLUK=[{n:'Önlüksüz',x:1,k:20},{n:'Kurşun önlük',x:0.72,k:30}];
function nkDoz(a,o,sn){const A=NKALET[a],O=NKONLUK[o];return{doz:Math.round(A.r*O.x*sn),yuk:Math.max(0,Math.floor((sn-O.k)/A.p)),kos:O.k};}
/*NKCORE-END*/
/* the core cut open, centred on 0,0. o.n how far the rods are in (0..1), o.b steam in the water (0..1), o.p power (0..1) */
function nkKor(x,w,h,o){const L=-w/2,U=-h/2,n=o.n??0.5,b=o.b??0.2,p=o.p??0.4,T=o.T||0;aR(x,L-8,U-8,w+16,h+16,6,'#5b6270');aR(x,L,U,w,h,2,'#b4b8bf');
  x.strokeStyle='#9da2ab';x.lineWidth=1;for(let y=U+18;y<U+h;y+=18){x.beginPath();x.moveTo(L,y);x.lineTo(L+w,y);x.stroke();}
  x.save();x.beginPath();x.rect(L-8,U-70,w+16,h+78);x.clip();
  for(let i=0;i<5;i++){const X=L+w*(i+0.5)/5,cw=w*0.1;if(i%2===0){aR(x,X-cw/2,U,cw,h,2,'#3f8fd0');const g=Math.round(120+Math.min(1,p)*60);aR(x,X-3.5,U,7,h,1,`rgb(${215+Math.min(1,p)*40},${g},50)`);
      const m=Math.round(b*26);for(let k=0;k<m;k++){const u=((k*0.37+T*(0.25+b*0.4)+i*0.21)%1),y=U+h-u*h*(0.35+0.65*Math.min(1,b*1.3));aE(x,'rgba(255,255,255,.92)',X+(k%2?cw*0.33:-cw*0.33),y,2.2+u*2);}}
    else{aR(x,X-cw/2,U,cw,h,2,'#8cc3ea');const d=n*h,t0=U+0.18*h+d,t1=Math.min(U+h,U+0.82*h+d);if(o.uc!==0&&t1>t0){aR(x,X-cw*0.36,t0,cw*0.72,t1-t0,1,'#b4b8bf');x.strokeStyle='#4a4f59';x.lineWidth=1.5;x.strokeRect(X-cw*0.36,t0,cw*0.72,t1-t0);}aR(x,X-cw*0.4,U-64,cw*0.8,64+Math.min(h,d),2,'#1d1f26');}}
  x.restore();const q=Math.round(Math.min(1,p)*22);for(let k=0;k<q;k++){const s=k*2.399,X=L+w*(0.5+0.47*Math.sin(s*3.1+T*(1.3+k%3*0.3))),Y=U+h*(0.5+0.46*Math.cos(s*1.7+T*(1.1+k%4*0.25)));aE(x,'#ffe14d',X,Y,3.4);x.strokeStyle='#7a5a00';x.lineWidth=1;x.stroke();}
  if(p>1){x.save();x.globalAlpha*=Math.min(0.75,(p-1)*0.75);aR(x,L,U,w,h,2,'#ff5a1f');x.restore();}}
ACT.kor=(x,a)=>nkKor(x,a.w||220,a.h||150,a);
/* the whole plant as one loop of water and steam; a.p power, a.su pump speed, a.don turbine speed, a.ad names on, a.vana=0 steam valve shut */
ACT.santral=(x,a)=>{const T=a.T||0,su=a.su??1,don=a.don??1,ak=(c,p,v)=>{aL(x,c,9,p);x.setLineDash([5,13]);x.lineDashOffset=-T*40*v;aL(x,'rgba(255,255,255,.85)',3,p);x.setLineDash([]);x.lineDashOffset=0;};
  ak('#3f8fd0',[[20,72],[-60,72],[-170,72],[-170,40]],su);ak(a.vana===0?'#d8d2c6':'#c9ced6',[[-170,-60],[-170,-92],[0,-92],[0,-60]],a.vana===0?0:don);ak('#3f8fd0',[[40,0],[40,72],[20,72]],su);
  x.save();x.translate(-170,-8);nkKor(x,92,86,{n:a.n??0.4,b:a.b??0.3,p:a.p??0.5,T});x.restore();
  aP(x,'#8f98a6',[[-34,-46],[62,-66],[62,8],[-34,-12]]);for(let i=0;i<6;i++){const X=-22+i*15,h=11+i*4.2,k=Math.abs(Math.sin(T*6*don+i*0.5))*0.75+0.25;aR(x,X-2.5,-29-h*k,5,h*2*k,1,'#3b4250');}
  aL(x,'#3b4250',5,[[-40,-29],[92,-29]]);aR(x,90,-56,62,54,6,'#c98a2c');aP(x,'#fff',[[125,-50],[108,-26],[119,-26],[115,-8],[134,-34],[122,-34]]);aL(x,'#33353d',3,[[152,-40],[186,-40],[186,-70]]);aE(x,(a.isik??don)>0.25?'#ffd84a':'#d9d9d9',186,-84,14);x.strokeStyle='#8a7a3a';x.lineWidth=2;x.stroke();
  aE(x,'#2f6fa3',-60,72,19);x.save();x.translate(-60,72);x.rotate(T*5*su);for(let i=0;i<3;i++){x.rotate(2.094);aR(x,-3,-14,6,14,2,'#fff');}x.restore();
  if(a.vana===0){aL(x,'#c0392b',6,[[-94,-102],[-74,-82]]);aL(x,'#c0392b',6,[[-94,-82],[-74,-102]]);};
  if(a.ad){const c='#1d1d22';aT(x,'reaktör',-170,112,15,c);aT(x,'buhar',-30,-104,15,c);aT(x,'türbin',2,30,15,c);aT(x,'jeneratör',121,18,15,c);aT(x,'pompa',-60,120,15,c);}};
/* a dial: a.v 0..1, a.d the value in words, a.t the name, a.kir where the red part starts */
ACT.gosterge=(x,a)=>{const r=a.w||46,v=Math.max(0,Math.min(1,a.v??0)),A=u=>Math.PI*(0.85+u*1.3);aE(x,'#2b2f38',0,0,r+6);aE(x,'#fbf8ef',0,0,r);const yay=(p,q,c)=>{x.strokeStyle=c;x.lineWidth=r*0.14;x.beginPath();x.arc(0,0,r*0.82,A(p),A(q));x.stroke();};yay(0,a.kir??0.8,'#7aa37a');yay(a.kir??0.8,1,'#c8372d');
  const g=A(v+(a.titre?Math.sin((a.T||0)*30)*0.012:0));aL(x,'#c0392b',4,[[0,0],[Math.cos(g)*r*0.68,Math.sin(g)*r*0.68]]);aE(x,'#2b2f38',0,0,r*0.1);if(a.d)aT(x,a.d,0,r*0.62,a.z1||15,'#1d1d22');if(a.t)aT(x,a.t,0,r+24,15,a.tc);};
ACT.otobus=(x,a)=>{aR(x,-52,-46,104,38,6,a.c||'#e2b93b');for(let i=0;i<5;i++)aR(x,-46+i*19,-40,15,14,2,'#cfe4f4');aR(x,-52,-22,104,4,0,'#fff');for(const X of [-30,30]){aE(x,'#1d1d22',X,-8,9);aE(x,'#9aa0a8',X,-8,4);}if(a.t)aT(x,a.t,0,20,15);};
ACT.itfaiye=(x,a)=>{aR(x,-58,-44,76,34,3,'#c8372d');aR(x,20,-40,34,30,5,'#c8372d');aR(x,32,-35,18,13,2,'#cfe4f4');aL(x,'#e8e8e8',4,[[-54,-50],[26,-58]]);for(let i=0;i<7;i++)aL(x,'#e8e8e8',2,[[-50+i*11,-54-i],[-50+i*11,-46-i]]);aE(x,Math.sin((a.T||0)*9)>0?'#5aa0ff':'#24508a',37,-43,5);for(const X of [-38,-14,34]){aE(x,'#1d1d22',X,-8,9);aE(x,'#9aa0a8',X,-8,4);}if(a.t)aT(x,a.t,0,20,15);};
ACT.helikopter=(x,a)=>{const w=54*Math.abs(Math.cos((a.T||0)*22))+8;aL(x,'#3a4030',5,[[24,-4],[76,-12]]);aP(x,'#3a4030',[[70,-12],[82,-30],[82,-6]]);aE(x,'#5b6a4a',0,0,38,19);aE(x,'#cfe4f4',-20,-4,13,9);aL(x,'#33353d',4,[[0,-18],[0,-28]]);aL(x,'#33353d',4,[[-w,-28],[w,-28]]);if(a.yuk){aL(x,'#33353d',2,[[0,18],[0,42]]);aR(x,-13,42,26,20,4,'#b98b4a');}if(a.t)aT(x,a.t,0,-40,15);};
ACT.robot=(x,a)=>{aR(x,-28,-20,56,14,7,'#33353d');for(const X of [-19,0,19])aE(x,'#8a8f96',X,-13,5);aR(x,-17,-38,34,18,3,'#d9a62c');aL(x,'#33353d',4,[[10,-38],[30,-54],[38,-30]]);aE(x,a.olu?'#5a5a5a':'#6fd475',-8,-29,4);if(a.t)aT(x,a.t,0,20,15);};
/* the reactor block from outside: a.acik 0..1 roof gone, a.duman smoke, a.isin glow */
ACT.blok=(x,a)=>{const k=a.acik||0,T=a.T||0;if(a.isin){const g=x.createLinearGradient(0,-60,0,-230);g.addColorStop(0,'rgba(120,190,255,.75)');g.addColorStop(1,'rgba(120,190,255,0)');x.fillStyle=g;x.fillRect(-20,-230,40,170);}
  if(a.duman)for(let i=0;i<6;i++){const u=(T*0.22+i/6)%1;x.save();x.globalAlpha=(a.O??1)*(1-u)*0.6;aE(x,'#4a4d55',u*70+Math.sin(i*7)*6,-74-u*120,13+u*28);x.restore();}
  aR(x,64,-168,15,122,1,'#d8d3c8');for(let i=0;i<4;i++)aR(x,64,-164+i*30,15,13,0,'#c0463a');aR(x,-150,-56,110,56,1,'#c9ccd0');aR(x,46,-60,104,60,1,'#c9ccd0');
  const c='#aeb3ba';if(k<0.5)aR(x,-44,-104,92,104,1,c);else aP(x,c,[[-44,0],[-44,-84],[-34,-66],[-24,-74],[-12,-44],[8,-50],[20,-34],[32,-62],[48,-54],[48,0]]);if(k>=0.5)aE(x,'#ff7a2a',2,-46,20,8+Math.sin(T*6)*2);
  for(let i=0;i<4;i++)aR(x,-144+i*26,-42,16,9,1,'#6d7786');if(a.t)aT(x,a.t,0,20,15);};

const nkPuan=(s,ok,tries,t)=>{if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=25;hit(tries===1);upd();bar({fb:{ok:true,t,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
const nkYanlis=(tries,t,x,on)=>{if(tries===1)cur.tot++;cur.combo=0;buzz();upd();bar({fb:{ok:false,t,x:fmt(x)},alt:tries>2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on}});};
const nkKutu=L=>`<div class="nkg">${L.map(([i,n])=>`<div id="${i}k"><small>${n}</small><b id="${i}"></b></div>`).join('')}</div>`;
const nkYaz=(i,v,c)=>{const e=$(i);if(!e)return;if(e.textContent!==v)e.textContent=v;const k=$(i+'k');k.className=c||'';};
const nkCiz=(h,l)=>`<div class="dofw"><canvas id="nkc" width="480" height="${h}" role="img" aria-label="${l}"></canvas></div>`;
/* runs f(dt,x,time) every frame while this very canvas is on the page */
function nkDongu(f){const cv=$('nkc');let last=0,T=0;const lp=now=>{if($('nkc')!==cv)return;raf=requestAnimationFrame(lp);const dt=Math.min(0.05,(now-(last||now))/1000);last=now;T+=dt;const x=hi2('nkc');panelBg(x,480,cv.height/2);f(dt,x,T);};cancelAnimationFrame(raf);raf=requestAnimationFrame(lp);}
/* power graph: L values, box X Y W H, top value */
function nkGraf(x,L,X,Y,W,H,ust,c,n){aR(x,X,Y,W,H,4,'#fffdf6');x.strokeStyle='#cbbfae';x.lineWidth=1.5;x.stroke();if(L.length>1){x.save();x.beginPath();x.rect(X,Y,W,H);x.clip();aL(x,c,3.5,L.map((v,i)=>[X+W*i/(n-1),Y+H-Math.min(1.05,v/ust)*(H-6)-3]));x.restore();}}

R.nktut=s=>{let P=s.bas,N=Math.round(nkDenge(P,0,0)),N0=N,t=0,tut=0,bas=false,tries=1,bit=false,L=[],say=0;const [lo,hi]=s.bant,ust=Math.max(s.bas,hi)*1.15,sn=s.sn||6;
  stage.innerHTML=ktBasla(s)+nkCiz(210,'Reaktör ve güç çizgisi')+nkKutu([['nkp','Güç'],['nkt','Aralıkta geçen süre']])+`<div class="rnrow"><label for="nkn">İçerideki kontrol çubukları</label><input type="range" id="nkn" min="0" max="60" step="1" value="${N}"><output id="nko">${N}</output></div>`;
  $('nkn').oninput=e=>{N=+e.target.value;$('nko').textContent=N;bas=true;};
  const bitir=()=>{bit=true;nkPuan(s,true,tries,`${sn} saniye tuttun`);},
  dus=()=>{bit=true;nkYanlis(tries,'Güç dibe vurdu','Çubuklar fazla kaldı. Güç düşmeye başlayınca, dibe varmadan birkaç çubuk çek ve etkisini görmek için bir an bekle.',()=>{tries++;P=s.bas;N=N0;t=tut=0;L=[];bas=bit=false;$('nkn').value=N;$('nko').textContent=N;bekle();});},bekle=()=>bar({main:{l:'Aralığa getir ve tut',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});
  nkDongu((dt,x,T)=>{if(!bit&&bas){t+=dt;P=nkTutAdim(P,N,t,s.kay||0,dt);const ic=P>=lo&&P<=hi;tut=ic?tut+dt:0;if((say+=dt)>0.1){say=0;L.push(P);if(L.length>140)L.shift();}if(tut>=sn)bitir();else if(P<lo*0.35)dus();}
    x.save();x.translate(112,118);nkKor(x,150,116,{n:N/60,b:Math.min(1,P/3200*1.2+0.08),p:P/3200,T});x.restore();
    nkGraf(x,[],226,20,238,170,ust,'#b5483a',140);const y=v=>20+170-Math.min(1.05,v/ust)*164-3;aR(x,227,y(hi),236,y(lo)-y(hi),0,'#cfe9cf');aT(x,`${fmtN(lo)}–${fmtN(hi)} MW`,456,y(hi)-6,14,'#2f6b34','right');if(L.length>1)aL(x,'#b5483a',3.5,L.map((v,i)=>[227+236*i/139,y(v)]));
    nkYaz('nkp',fmtN(Math.round(P/10)*10)+' MW');nkYaz('nkt',`${tut.toFixed(0)} / ${sn} sn`,tut>0?'iyi':'');});
  s._auto=()=>{if(!bit)bitir();};bekle();};

R.nkbosluk=s=>{const T1=s.ters?[-1,1]:[1,-1];let w=1,P=[200,200],L=[[],[]],say=0,den=false,tries=0,bit=false;
  stage.innerHTML=ktBasla(s)+nkCiz(240,'İki reaktör, A ve B')+`<div class="rnrow"><label for="nkn">Pompaların gönderdiği su</label><input type="range" id="nkn" min="50" max="100" step="5" value="100"><output id="nko">%100</output></div><div class="dfb"><button class="toggle" id="nkr">Başa al</button></div>`;
  $('nkn').oninput=e=>{w=+e.target.value/100;$('nko').textContent='%'+e.target.value;if(w<=0.8&&!den){den=true;if(!bit)sor();}};
  $('nkr').onclick=()=>{w=1;P=[200,200];L=[[],[]];$('nkn').value=100;$('nko').textContent='%100';};
  const sor=()=>bar({alt:{l:'A reaktörü',on:()=>sec(0)},main:{l:'B reaktörü',on:()=>sec(1)}}),
  sec=i=>{if(bit)return;tries++;if(T1[i]<0){bit=true;nkPuan(s,true,tries,`${'AB'[i]} kendi kendine duruluyor`);}else nkYanlis(tries,'Buna bir daha bak','Suyu %60’a indir ve birkaç saniye bekle. Hangi çizgi tırmanıyor, hangisi alçalıp düzleşiyor?',sor);};
  nkDongu((dt,x,T)=>{const w1=w;[0,1].forEach(i=>{for(let k=0;k<1;k++)P[i]=nkBosAdim(P[i],w1,T1[i],dt);});if((say+=dt)>0.1){say=0;[0,1].forEach(i=>{L[i].push(P[i]);if(L[i].length>90)L[i].shift();});}
    [0,1].forEach(i=>{const X=122+i*236;x.save();x.translate(X-54,76);nkKor(x,82,84,{n:0.35,b:Math.min(1,P[i]/w1/900+0.05),p:P[i]/900,T});x.restore();aT(x,'AB'[i],X+52,46,30,'#1d1d22');aT(x,`${fmtN(Math.round(P[i]/10)*10)} MW`,X+52,86,18,P[i]>600?'#b5302a':'#1d1d22');nkGraf(x,L[i],X-106,140,212,84,1000,T1[i]>0&&P[i]>600?'#c8372d':'#2f6fa3',90);aT(x,'güç',X-98,157,14,'#6b645c','left');});});
  s._auto=()=>sec(T1.indexOf(-1));bar({main:{l:'Önce suyu kıs',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};

R.nkzehir=s=>{let h=0,N=30,P=30,tries=0,bit=false,not='';
  const sa=()=>{const d=30+h*60,g=Math.floor(d/1440);return `${String(Math.floor(d/60)%24).padStart(2,'0')}.30${g?` (${g} gün sonra)`:''}`;};
  stage.innerHTML=ktBasla(s)+nkCiz(200,'Reaktör ve ksenon miktarı')+nkKutu([['nks','Saat'],['nkp','Güç'],['nkx','İçerideki çubuk']])+`<div class="rnrow"><label for="nkn">İçerideki kontrol çubukları</label><input type="range" id="nkn" min="0" max="30" step="1" value="30"><output id="nko">30</output></div><div class="dfb"><button class="toggle" id="nkb">3 saat bekle</button><button class="toggle" id="nkr">00.30’a dön</button></div><p class="note" id="nkm" aria-live="polite"></p>`;
  const M=t=>{$('nkm').innerHTML=t;},top=()=>nkPay(h+0.5);
  $('nkn').oninput=e=>{N=+e.target.value;$('nko').textContent=N;const C=top();M(N<=C?(N<15?`Güç geldi ama içeride yalnız **${N}** çubuk kaldı. Kural en az 15 diyor.`.replace(/\*\*(.+?)\*\*/g,'<b>$1</b>'):'Güç geldi, çubuk da yeterli.'):N===0?'Bütün çubuklar dışarıda, güç yine gelmiyor. Ksenon nötronları yutuyor.':'Güç henüz gelmiyor.');};
  $('nkb').onclick=()=>{if(h>=36)return M('Bu kadar beklemek yeter; şimdi çubukları dene.');h+=3;N=30;$('nkn').value=30;$('nko').textContent=30;M(nkX(h+0.5)>nkX(h-2.5)?'Üç saat geçti, ksenon <b>arttı</b>.':'Üç saat geçti, ksenon <b>azaldı</b>.');};
  $('nkr').onclick=()=>{h=0;N=30;$('nkn').value=30;$('nko').textContent=30;M('');};
  const bak=()=>{if(bit)return;tries++;const C=top();if(N<=C&&N>=15){bit=true;P=200;nkPuan(s,true,tries,`${h} saat bekledin`);return;}
    nkYanlis(tries,N<=C?'200 MW var, güvenlik payı yok':'Güç 200 MW değil',N<=C?`İçeride ${N} çubuk kaldı, en az 15 gerekiyor. Şu an ksenon çok; onu azaltan tek şey zaman.`:(C<0?'Bütün çubukları çeksen de olmuyor. Ksenon kendiliğinden azalana kadar bekle.':'Çubukları biraz daha çek ya da ksenonun azalmasını bekle.'),kur);},kur=()=>bar({main:{l:'Reaktörü böyle teslim et',on:bak}});
  nkDongu((dt,x,T)=>{const C=top(),hd=N<=C?200:30;P+=(hd-P)*Math.min(1,dt*1.6);x.save();x.translate(120,112);nkKor(x,160,112,{n:N/30,b:P/700,p:P/450,T});x.restore();
    const X=nkX(h+0.5);aT(x,'ksenon',350,34,16,'#5a3a7a');aR(x,250,44,200,24,5,'#e7deee');aR(x,250,44,200*Math.min(1,X/1.5),24,5,'#7d4fa3');
    aT(x,'sonraki 36 saat',350,98,14,'#6b645c');aR(x,250,106,200,76,4,'#fffdf6');x.strokeStyle='#cbbfae';x.lineWidth=1.5;x.stroke();aL(x,'#7d4fa3',3,[...Array(37)].map((_,i)=>[250+200*i/36,178-nkX(i+0.5)/1.5*66]));aE(x,'#c8372d',250+200*h/36,178-X/1.5*66,6);
    nkYaz('nks',sa());nkYaz('nkp',Math.round(P/10)*10+' MW',N<=C?'iyi':'');nkYaz('nkx',String(N),N<15?'kotu':'iyi');});
  s._auto=()=>{h=24;N=15;bak();};kur();};

R.nkdugme=s=>{const S=nkSinir();let N=8,iz=null,t=0,den=[],tries=0,bit=false;
  stage.innerHTML=ktBasla(s)+nkCiz(220,'Reaktör ve düğmeden sonraki sekiz saniye')+`<div class="rnrow"><label for="nkn">Düğmeden önce içerideki çubuk</label><input type="range" id="nkn" min="2" max="30" step="1" value="8"><output id="nko">8</output></div><div class="dfb"><button class="toggle" id="nkb">AZ-5’e bas</button></div><p class="note" id="nkm" aria-live="polite">Çubuk sayısını seç, düğmeye bas, ne olduğuna bak.</p>`;
  $('nkn').oninput=e=>{N=+e.target.value;$('nko').textContent=N;iz=null;};
  $('nkb').onclick=()=>{iz=nkAz(N);iz.N=N;t=0;$('nkm').textContent='Çubuklar iniyor…';};
  const bak=()=>{tries++;if(N===S||N===S+1){bit=true;iz=null;nkPuan(s,true,tries,`Sınır ${S} çubuk`);return;}nkYanlis(tries,nkAz(N).boom?'Bu sayıda reaktör patlıyor':'Güvenli ama daha azı da yeter',nkAz(N).boom?'Birkaç çubuk artırıp düğmeye yeniden bas.':'Birer ikişer azalt; patlamaya ilk ne zaman rastlıyorsun?',kur);},
  kur=()=>bar({main:{l:'En az bu kadar gerekir',dis:den.length<2,on:bak}});
  nkDongu((dt,x,T)=>{let P=1,f=0;if(iz){t=Math.min(8,t+dt*(iz.boom?1:1.6));P=iz.L[Math.min(160,Math.floor(t/0.05))];f=Math.min(0.45,t*0.057);if(P>100)f=Math.min(f,0.3);if((t>=8||P>100)&&!iz.ok){iz.ok=1;if(!den.some(q=>q.N===iz.N))den.push(iz);$('nkm').innerHTML=iz.boom?`<b>${iz.N} çubukla patladı.</b> Düğme gücü düşürmeden önce yükseltti.`:`<b>${iz.N} çubukla durdu.</b>${Math.max(...iz.L)>10?' Ama önce güç fırladı; sınıra yakınsın.':''}`;if(!bit)kur();}}
    x.save();x.translate(112,122);nkKor(x,150,124,{n:Math.min(1,f+(iz?0:0)),b:Math.min(1,0.15+P/40),p:Math.min(2,0.25+P/30),T});if(P>100)aT(x,'PATLADI',0,8,26,'#fff');x.restore();
    nkGraf(x,[],226,24,238,170,1,'#000',2);const y=v=>188-Math.min(1,v/100)*132;x.setLineDash([7,6]);aL(x,'#c8372d',2,[[228,56],[462,56]]);x.setLineDash([]);aT(x,'patlama sınırı',456,48,14,'#b5302a','right');den.forEach(q=>aL(x,q.boom?'rgba(200,55,45,.35)':'rgba(47,125,67,.45)',2.5,q.L.filter(v=>v<=100).map((v,i)=>[227+236*i/160,y(v)])));if(iz){const m=iz.L.slice(0,Math.floor(t/0.05)+1).filter(v=>v<=100);if(m.length>1)aL(x,iz.boom?'#c8372d':'#2f7d43',4,m.map((v,i)=>[227+236*i/160,y(v)]));}
    aT(x,'güç',236,44,14,'#6b645c','left');aT(x,'8 saniye',456,212,14,'#6b645c','right');});
  s._auto=()=>{N=S;bak();};kur();};

R.nkdoz=s=>{let a=0,o=0,sn=60,tries=0,bit=false,K=0;
  stage.innerHTML=ktBasla(s)+nkCiz(180,'Çatıda çalışan askerler')+nkKutu([['nkd','Bir askerin aldığı doz'],['nky','Bir askerin attığı kürek'],['nkk','Gereken asker']])+`<div class="dfb" id="nka">${NKALET.map((q,i)=>`<button class="toggle" data-a="${i}">${q.n}</button>`).join('')}</div><div class="dfb nkal">${NKONLUK.map((q,i)=>`<button class="toggle" data-o="${i}">${q.n}</button>`).join('')}</div><div class="rnrow"><label for="nkn">Çatıda kalma süresi</label><input type="range" id="nkn" min="30" max="150" step="5" value="60"><output id="nko">60 sn</output></div>`;
  const ciz=()=>{const q=nkDoz(a,o,sn);K=q.yuk?Math.ceil(s.is/q.yuk):0;stage.querySelectorAll('[data-a]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.a===a));stage.querySelectorAll('[data-o]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.o===o));nkYaz('nkd',`${q.doz} / 250`,q.doz>250?'kotu':'iyi');nkYaz('nky',String(q.yuk));nkYaz('nkk',K?`${K} / ${s.kisi}`:'olmaz',K&&K<=s.kisi?'iyi':'kotu');};
  stage.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{a=+b.dataset.a;ciz();});stage.querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{o=+b.dataset.o;ciz();});$('nkn').oninput=e=>{sn=+e.target.value;$('nko').textContent=sn+' sn';ciz();};
  const bak=()=>{if(bit)return;tries++;const q=nkDoz(a,o,sn);if(q.doz<=250&&K&&K<=s.kisi){bit=true;nkPuan(s,true,tries,`${K} asker, kişi başı ${q.doz}`);return;}
    nkYanlis(tries,q.doz>250?'Sınır aşıldı':'Bu ekiple bitmez',q.doz>250?`Bir asker ${q.doz} alıyor, sınır 250. Süreyi kısalt ya da molozdan daha uzakta dur.`:`Her asker ${q.yuk} kürek atıyor, toplam ${s.is} gerek. Süreyi doza bakarak uzat; doz buna izin vermiyorsa başka bir donanım dene.`,kur);},kur=()=>bar({main:{l:'Ekibi çatıya çıkar',on:bak}});
  nkDongu((dt,x,T)=>{aR(x,0,0,480,180,0,'#dfe6ec');aR(x,0,128,480,52,0,'#7d828b');for(let i=0;i<9;i++)aP(x,'#23262d',[[330+i*15,128],[334+i*15,112-(i*7)%13],[346+i*15,114-(i*5)%9],[350+i*15,128]]);aT(x,'grafit parçaları',400,164,15,'#fff');
    const u=(T*0.35)%1,X=u<0.3?40+u/0.3*(a?210:245):u<0.75?(a?250:285):(a?250:285)-(u-0.75)/0.25*(a?210:245);x.save();x.translate(X,134);x.scale(0.8,0.8);ACT.kisi(x,{c:o?'#8a8f96':'#5a6a4a',sapka:'migfer',adim:u<0.3||u>0.75,T});x.restore();if(u>=0.3&&u<0.75){const e=Math.sin(T*8)*4;aL(x,'#8a5a2c',5,[[X+12,96+e],[a?334:328,122]]);}});
  s._auto=()=>{a=1;o=0;sn=95;ciz();bak();};ciz();kur();};

HERO.cernobil={html:()=>`<div class="hvb"><svg viewBox="0 0 200 120"><rect width="200" height="120" fill="#141a2b"/><circle cx="168" cy="22" r="9" fill="#f2e6b8"/><path d="M92 70 L84 8 H112 L104 70Z" fill="#7fc0ff" opacity=".45"/><path d="M0 96 H200 V120 H0Z" fill="#232b3d"/><rect x="20" y="66" width="60" height="32" fill="#8d95a3"/><rect x="118" y="64" width="64" height="34" fill="#8d95a3"/><path d="M76 98 V48 L82 60 L88 55 L94 72 L104 70 L110 78 L116 58 L122 64 V98Z" fill="#a9afb9"/><ellipse cx="100" cy="74" rx="11" ry="4" fill="#ff8a3a"/><rect x="128" y="22" width="8" height="42" fill="#d8d3c8"/><rect x="128" y="26" width="8" height="6" fill="#c0463a"/><rect x="128" y="42" width="8" height="6" fill="#c0463a"/><g fill="#ffd97a"><rect x="27" y="74" width="7" height="5"/><rect x="42" y="74" width="7" height="5"/><rect x="146" y="74" width="7" height="5"/><rect x="161" y="74" width="7" height="5"/></g></svg></div>`,bind:()=>{}};
