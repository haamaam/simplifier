/* ── Elle balık: catching fish by hand from under river rocks ─────────────────
     The current always runs from right to left; the angler stands downstream (left) and reaches to the right.
     ACT.elbtas   {iki, gen 30–90, akis, gunes, el 0–1, ne balik|yilan|yengec, bw, bc, isaret}  rock cut open on the river bed
     ACT.elbirmak {isaret 'x,y,text|…', sen 'x,y'}   a river reach from above
     ACT.elbayak  {mod sikis|yuz|yan}   foot between stones; floating on the back; crossing sideways with a stick
     ACT.elbtut   {mod kuyruk|solungac|govde}  where the two hands hold the fish
     elbsec  {h,b,tur:[{b,o:[{iki,gen,akis,gunes,t,no}],d,ex}]}   which rock would you try?
     elbyok  {h,b,tur:[{b,ne,gen,iki,bw,bc,ad,kor,his,ex}]}  reach in: hold to move, let go when it tenses, say what it is, grip behind the gills
     elbgun  {h,b,sure,taslar:[{x,y,ad,b,ne,cm,son,al,iyi}],olay:{dk,b},ex}   one afternoon on the river
   bots: s._auto() */
const ELBTEN='#dfa983',ELBTENK='#9a6748';
function elbKol(x,P,w,ic){/* arm along P, the hand at its last point; ic = palm up */
  x.lineCap='round';x.lineJoin='round';const n=P.length,a=Math.atan2(P[n-1][1]-P[n-2][1],P[n-1][0]-P[n-2][0]),H=P[n-1];
  for(const [c,q] of [[ELBTENK,w+3],[ELBTEN,w]]){x.strokeStyle=c;x.lineWidth=q;x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.stroke();}
  x.save();x.translate(H[0],H[1]);x.rotate(a);for(const [c,e] of [[ELBTENK,2.6],[ELBTEN,0]]){for(let i=0;i<4;i++){x.strokeStyle=c;x.lineWidth=w*.27+e;x.beginPath();x.moveTo(2,(i-1.5)*w*.27);x.quadraticCurveTo(w*.6,(i-1.5)*w*.3+(ic?-3:3),w*1.05-(i===3?6:i===0?4:0),(i-1.5)*w*.3+(ic?-7:7));x.stroke();}x.lineWidth=w*.3+e;x.beginPath();x.moveTo(-w*.2,-w*.3);x.lineTo(w*.45,-w*.86);x.stroke();aE(x,c,0,0,w*.56+e/2,w*.56+e/2);}
  x.restore();}
function elbYilan(x,X,Y,T){const P=Array.from({length:22},(_,i)=>[X+i*5,Y+Math.sin(i*.75+T*2.2)*8]);aL(x,'#4a4a2c',11,P);aL(x,'#7c7a48',7,P);aE(x,'#5d5b34',X-3,Y+Math.sin(T*2.2)*8,9,6);aE(x,'#fff',X-6,Y-2+Math.sin(T*2.2)*8,1.8);}
function elbYengec(x,X,Y){for(const s of [-1,1])for(let i=0;i<3;i++)aL(x,'#7a5a3a',3.5,[[X+s*12,Y+2],[X+s*(24+i*4),Y-6+i*8],[X+s*(28+i*4),Y+4+i*7]]);for(const s of [-1,1]){aL(x,'#8a6440',5,[[X+s*12,Y-5],[X+s*24,Y-17]]);aE(x,'#a87850',X+s*27,Y-22,8,6);}aE(x,'#a87850',X,Y,18,12);aE(x,'#1d1d22',X-6,Y-7,2);aE(x,'#1d1d22',X+6,Y-7,2);}
/* the hand reaches the tail at u .48, the gills at .86, the nose at 1; coordinates −240…240 × −145…145 */
const elbBx=o=>{const g=o.gen??60;return Math.min(96,14+g)-g*.35+g*.1;};
function elbEl(o,u){const w=o.bw||84,fx=elbBx(o),kx=fx-w/2+4,P=[[-262,-62],[-168,40],[-118,76],[kx-14,80]];if(u>=.48)return[...P.slice(0,3),[Math.min(fx+w/2,kx-14+(u-.48)/.38*w*.74),82]];
  const L=[];let T=0;for(let i=1;i<P.length;i++){L.push(Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));T+=L[i-1];}let k=T*Math.max(.2,u/.48);const Q=[P[0]];for(let i=1;i<P.length;i++){if(k<=L[i-1]||i===P.length-1){const f=Math.min(1,k/L[i-1]);Q.push([P[i-1][0]+(P[i][0]-P[i-1][0])*f,P[i-1][1]+(P[i][1]-P[i-1][1])*f]);return Q;}k-=L[i-1];Q.push(P[i]);}return Q;}
function elbKesit(x,o,T){const g=o.gen??60,ax=o.akis??1,cx=Math.min(96,14+g)-g*.35;
  aR(x,-240,-145,480,290,0,'#d9ecf3');aR(x,-240,-92,480,240,0,'#5f9aa8');aP(x,'#6fa9b4',[[-240,-92],[240,-92],[240,-60],[-240,-52]]);
  if(o.gunes){for(let i=0;i<4;i++){x.save();x.globalAlpha=.17;aP(x,'#fff6c0',[[-190+i*120,-145],[-150+i*120,-145],[-200+i*120,96],[-262+i*120,96]]);x.restore();}aE(x,'#f7c948',196,-122,15);}
  else{aP(x,'#4f7f45',[[60,-145],[240,-145],[240,-104],[190,-112],[140,-100],[96,-116]]);x.save();x.globalAlpha=.2;aP(x,'#12333a',[[-70,-92],[240,-92],[240,96],[-150,96]]);x.restore();}
  for(let i=0;i<13;i++){const X=240-((T*ax*62+i*37)%480),Y=-78+(i*29)%104;aL(x,'rgba(255,255,255,.55)',2,[[X,Y],[X+12+ax*9,Y]]);}
  aR(x,-240,92,480,60,0,'#8d7b5c');for(let i=0;i<26;i++)aE(x,i%3?'#a8967a':'#776849',-236+i*19,97+(i*7)%9,8,5);
  /* the rock and the hollow under it */
  aP(x,'#6c6a66',[[-150,94],[-142,42],[-112,-8],[-52,-46],[30,-56],[104,-36],[148,14],[160,94]]);aP(x,'#7f7c76',[[-128,30],[-100,-8],[-46,-40],[28,-50],[92,-32],[20,-26],[-60,-6]]);
  x.fillStyle=o.kor?'#3d3a30':'#274b54';x.beginPath();x.moveTo(-152,93);x.lineTo(-146,58);x.quadraticCurveTo(-120,o.agiz?30:50,cx-g*.55,58);x.quadraticCurveTo(cx-g*.2,56-g*.62,cx+g*.42,60-g*.42);if(o.iki){x.quadraticCurveTo(cx+g,54,154,56);x.lineTo(160,93);}else x.quadraticCurveTo(cx+g*1.02,64,cx+g*.82,93);x.closePath();x.fill();
  if(o.iki&&!o.kor){for(let i=0;i<4;i++){const X=150-((T*70+i*74)%294);aL(x,'rgba(255,255,255,.85)',2.6,[[X,76+(i%2)*8],[X+17,76+(i%2)*8]]);}}
  if(o.el!==undefined&&o.el>0)elbKol(x,elbEl(o,o.el),25,true);
  const N=[Math.min(96,14+g)-8,74];if(!o.kor){if(o.ne==='yilan')elbYilan(x,cx-26,74,T);else if(o.ne==='yengec')elbYengec(x,N[0]-14,78);else if(o.ne==='balik'||o.ne===undefined&&o.bw){const w=o.bw||84,ger=o.ger?Math.sin(T*34)*.09:Math.sin(T*2)*.03;x.save();x.translate(cx+g*.1+(o.bx||0),70);x.scale(-1,1);x.rotate(ger);blBalik(x,w,o.bc||'#a08f5c',{h:.27});x.restore();}}
  if(o.kor){/* murky: you only see what is outside */x.save();x.globalAlpha=.94;x.fillStyle='#3d3a30';x.beginPath();x.moveTo(-138,93);x.lineTo(-132,60);x.quadraticCurveTo(-110,50,cx-g*.55,58);x.quadraticCurveTo(cx-g*.2,56-g*.62,cx+g*.42,60-g*.42);x.quadraticCurveTo(cx+g*1.02,64,cx+g*.82,93);x.closePath();x.fill();x.restore();aR(x,-136,93,cx+g*.8+136,8,0,'#8d7b5c');aT(x,'göremiyorsun',cx,82,14,'#d8cfb6');}
  if(!o.kucuk)aT(x,'akıntı',178,-72,15,'#fff');aL(x,'#fff',3,[[150,-78],[118,-78]]);aL(x,'#fff',3,[[126,-85],[117,-78],[126,-71]]);
  for(const q of String(o.isaret||'').split('|').filter(Boolean)){const [X,Y,t,ix,iy]=q.split(',');if(ix)aL(x,'#c8372d',2.5,[[+X,+Y+(+iy>+Y?6:-14)],[+ix,+iy]]);aT(x,t,+X,+Y,16,'#fff');}}
ACT.elbtas=(x,a)=>{x.save();x.beginPath();x.rect(-240,-145,480,290);x.clip();elbKesit(x,{...a,ne:a.ne,el:a.el},a.T||0);x.restore();};
/* a reach of river from above; rocks as [x,y,r] */
const ELBTASLAR=[[-150,-20,24],[-92,44,17],[-30,-34,30],[34,30,22],[96,-26,20],[150,48,26],[196,-10,18]];
function elbNehir(x,T,L){aR(x,-240,-145,480,290,0,'#86a860');aP(x,'#cdbf98',[[-240,-88],[-120,-96],[0,-82],[120,-92],[240,-80],[240,98],[120,104],[0,94],[-120,106],[-240,96]]);
  aP(x,'#5d9bab',[[-240,-74],[-120,-82],[0,-68],[120,-78],[240,-66],[240,84],[120,90],[0,80],[-120,92],[-240,82]]);
  for(let i=0;i<22;i++){const X=240-((T*46+i*53)%480),Y=-54+(i*31)%122;aL(x,'rgba(255,255,255,.42)',2,[[X,Y],[X+16,Y]]);}
  for(const [X,Y,r] of L){x.save();x.globalAlpha=.3;aE(x,'#12333a',X-r*.7,Y+3,r*1.5,r*.8);x.restore();aL(x,'rgba(255,255,255,.8)',2.5,[[X+r+4,Y-r*.7],[X+r+9,Y],[X+r+4,Y+r*.7]]);aE(x,'#6c6a66',X,Y,r,r*.84);aE(x,'#86837c',X-r*.15,Y-r*.2,r*.66,r*.5);}
  for(const [X,Y,s] of [[-196,-118,20],[92,-116,30],[128,-108,26],[40,122,24],[-60,126,18]]){aE(x,'#3f6b38',X,Y,s,s*.86);aE(x,'#558a49',X-s*.2,Y-s*.2,s*.6,s*.5);}}
ACT.elbirmak=(x,a)=>{const T=a.T||0;x.save();x.beginPath();x.rect(-240,-145,480,290);x.clip();elbNehir(x,T,ELBTASLAR);x.save();x.globalAlpha=.28;aE(x,'#12333a',104,-66,62,26);x.restore();
  aT(x,'akıntı',-176,60,15,'#fff');aL(x,'#fff',3,[[-146,66],[-206,66]]);aL(x,'#fff',3,[[-197,59],[-207,66],[-197,73]]);
  if(a.sen){const [X,Y]=a.sen.split(',').map(Number);aE(x,'#2457d6',X,Y,9);x.strokeStyle='#fff';x.lineWidth=3;x.beginPath();x.arc(X,Y,9,0,7);x.stroke();aT(x,'sen',X,Y+26,15,'#fff');}
  for(const q of String(a.isaret||'').split('|').filter(Boolean)){const [X,Y,t]=q.split(',');aT(x,t,+X,+Y,16,'#fff');}x.restore();};
ACT.elbayak=(x,a)=>{const T=a.T||0,m=a.mod||'sikis';aR(x,-240,-145,480,290,0,'#d9ecf3');const su=m==='yuz'?-34:m==='yan'?22:-6;aR(x,-240,su,480,150-su,0,'#5f9aa8');for(let i=0;i<9;i++){const X=240-((T*90+i*61)%480),Y=su+16+(i*23)%74;aL(x,'rgba(255,255,255,.6)',2.5,[[X,Y],[X+22,Y]]);}aR(x,-240,104,480,44,0,'#8d7b5c');for(let i=0;i<13;i++)aE(x,i%2?'#76736d':'#8b8880',-228+i*38,102,19,13);
  const g='#3b5b86',p='#46505f',ten=ELBTEN;x.lineCap='round';
  if(m==='sikis'){aE(x,'#6c6a66',18,88,30,24);aE(x,'#6c6a66',78,92,26,20);aL(x,p,19,[[48,96],[42,34],[-6,-14]]);aL(x,p,19,[[-6,-14],[-44,40],[-74,92]]);aL(x,g,34,[[-10,-20],[-58,-56]]);aE(x,ten,-84,-76,16);aL(x,ten,11,[[-50,-48],[-96,-22],[-128,2]]);aE(x,'transparent',0,0,1);x.strokeStyle='#c8372d';x.lineWidth=4;x.beginPath();x.arc(48,92,27,0,7);x.stroke();aT(x,'ayak iki taşın arasında',154,58,16,'#fff');aT(x,'su sırtından iter',128,-22,16,'#1f4f5c');aL(x,'#1f4f5c',4,[[118,-6],[56,-10]]);aL(x,'#1f4f5c',4,[[66,-18],[54,-10],[66,-2]]);}
  else if(m==='yuz'){const y=Math.sin(T*2)*3;aL(x,g,32,[[70,-24+y],[8,-20+y]]);aL(x,p,17,[[4,-18+y],[-62,-28+y],[-118,-32+y]]);aE(x,'#2a2826',-126,-38+y,9,12);aE(x,'#2a2826',-113,-46+y,7,11);aE(x,ten,100,-38+y,16);aP(x,'#4a3426',[[104,-22+y],[116,-30+y],[118,-44+y],[108,-52+y],[110,-38+y]]);aE(x,'#1d1d22',96,-47+y,2.2);aP(x,ten,[[88,-50+y],[84,-58+y],[93,-53+y]]);aL(x,ten,11,[[50,-22+y],[78,4+y],[112,-2+y]]);aT(x,'ayaklar önde ve yukarıda',-50,-72,16,'#1f4f5c');aT(x,'dibe basma',20,74,16,'#fff');}
  else{aL(x,'#7a5230',7,[[86,-70],[116,102]]);aL(x,p,18,[[10,-8],[-22,50],[-34,96]]);aL(x,p,18,[[10,-8],[38,48],[44,96]]);aL(x,g,34,[[10,-16],[14,-62]]);aE(x,ten,18,-94,16);aL(x,ten,11,[[18,-58],[58,-40],[94,-34]]);aT(x,'yüzün akıntıya, sopa önde',-112,-46,16,'#1f4f5c');aT(x,'üç ayak: ikisi hep yerde',-112,-22,16,'#1f4f5c');}
  if(a.t)aT(x,a.t,0,-122,17);};
ACT.elbtut=(x,a)=>{const m=a.mod||'solungac';aR(x,-240,-145,480,290,0,'#dcebf0');x.save();x.translate(0,6);x.rotate(m==='kuyruk'?Math.sin((a.T||0)*9)*.12:0);blBalik(x,350,a.c||'#a08f5c',{h:.26});x.restore();
  const el=(X,Y,ad)=>{x.strokeStyle='#c8372d';x.lineWidth=5;x.beginPath();x.ellipse(X,Y,34,50,0,0,7);x.stroke();aT(x,ad,X,Y+76,16,'#7d1f17');};
  if(m==='kuyruk'){el(124,6,'tek el, kuyrukta');aT(x,'çırpınır, kayar gider',-60,-92,17,'#7d1f17');}
  else if(m==='solungac'){x.strokeStyle='#2f8a4a';for(const [X,t] of [[-104,'baş ve gövde birleşimi'],[112,'kuyruk sapı']]){x.lineWidth=5;x.strokeStyle='#2f8a4a';x.beginPath();x.ellipse(X,6,X<0?32:24,46,0,0,7);x.stroke();aT(x,t,X,78,16,'#1f6a35');}}
  else{el(0,6,'ortadan sıkmak');aT(x,'iç organ ezilir, balık kayar',0,-92,17,'#7d1f17');}};

R.elbsec=s=>{let i=0;const show=()=>{const t=s.tur[i],sn=i===s.tur.length-1;let bit=false,ilk=true;const Q=t.o.map((_,k)=>k).sort(()=>Math.random()-.5);
    stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length}</p><h2 class="anh">${esc(s.h)}</h2><p class="lead">${fmt(t.b)}</p><div class="elbo">${Q.map(k=>`<button data-k="${k}"><canvas width="240" height="145" id="elb${k}"></canvas><span>${fmt(t.o[k].t)}</span></button>`).join('')}</div>`;
    const cz=T=>t.o.forEach((o,k)=>{const x=hi2('elb'+k);x.save();x.scale(.5,.5);x.translate(240,145);elbKesit(x,{...o,ne:'bos',kucuk:1},T);x.restore();});
    const cv=$('elb0');let t0=0;const lp=n=>{if($('elb0')!==cv)return;raf=requestAnimationFrame(lp);if(n-t0<50)return;t0=n;cz(n/1000);};cancelAnimationFrame(raf);raf=requestAnimationFrame(lp);
    const sec=k=>{if(bit)return;const ok=k===t.d,B=stage.querySelector(`[data-k="${k}"]`);if(ilk){cur.tot++;if(ok)cur.ok++;}B.classList.add(ok?'dog':'yan');if(ok){bit=true;if(sn){cur.done++;cur.xp+=20;}}hit(ok&&ilk);ilk=false;upd();bar({fb:{ok,t:ok?'Buna girilir':'Burada boşa uğraşırsın',x:fmt(ok?t.ex:t.o[k].no)},main:{l:ok?(sn?'Devam':'Sıradaki'):'Tekrar bak',on:ok?(sn?next:()=>{i++;show();}):()=>bar({main:{l:'Bir taş seç',dis:true,on:()=>{}}})}});};
    stage.querySelectorAll('.elbo button').forEach(b=>b.onclick=()=>sec(+b.dataset.k));bar({main:{l:'Bir taş seç',dis:true,on:()=>{}}});s._coz=()=>sec(t.d);};
  s._auto=()=>{for(;;){s._coz();if(i===s.tur.length-1)break;i++;show();}};show();};

/* where the fingers are on the fish, by u */
const ELBBOL=[[.46,'Boşluk: taş ve kum'],[.6,'İnce, sert, oynak: **kuyruk sapı**'],[.78,'Geniş, yumuşak: **karın**'],[.93,'Kemik kapak, ağır ağır açılıp kapanıyor: **solungaç**'],[9,'Sert ve sivri: **burun**']];
const elbBol=u=>ELBBOL.findIndex(q=>u<q[0]);
R.elbyok=s=>{let i=0,tries=0;const show=()=>{const t=s.tur[i],sn=i===s.tur.length-1,o={gen:t.gen||70,iki:t.iki,ne:t.ne,bw:t.bw||96,bc:t.bc,kor:t.kor,akis:.8};let D,bas=false,faz='bekle',bit=false;tries=0;
    stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length}</p><h2 class="anh">${esc(s.h)}</h2><p class="lead" id="elbb">${fmt(t.b)}</p>`+nkCiz(290,'Taşın altı, kesit')+`<div class="elbu"><span>Ürkme</span><i><b id="elbub"></b></i></div><p class="elbh" id="elbh" aria-live="polite"></p><button class="btn soi" id="elbi">Elini ilerlet (basılı tut)</button>`;
    const his=h=>{const e=$('elbh');if(e&&e.dataset.h!==h){e.dataset.h=h;e.innerHTML=fmt(h);}};
    const B=$('elbi'),ac=e=>{e.preventDefault();if(faz==='gir'||faz==='sok')bas=true;},ka=()=>{bas=false;};B.onpointerdown=ac;B.onpointerup=ka;B.onpointercancel=ka;B.onpointerleave=ka;B.onkeydown=e=>{if((e.key===' '||e.key==='Enter')&&!e.repeat)ac(e);};B.onkeyup=ka;B.oncontextmenu=e=>e.preventDefault();
    const kur=()=>{D={u:.12,k:0,s:1.8,ger:false};faz='bekle';bas=false;B.hidden=false;his('Elin suda. Avuç yukarı bakıyor.');bar({main:{l:'Elini uzat',on:()=>{faz='gir';bar({main:{l:'Yavaş yavaş…',dis:true,on:()=>{}}});}},alt:tries>2?{l:'Şimdilik geç',on:pass}:null});};
    const yan=(b,x)=>{faz='dur';bas=false;tries++;nkYanlis(tries,b,x,kur);};
    const bitir=(b,x)=>{if(bit)return;bit=true;faz='dur';bas=false;const ilk=tries===0;if(ilk){cur.tot++;cur.ok++;}if(sn){cur.done++;cur.xp+=25;}hit(ilk);upd();bar({fb:{ok:true,t:b,x:fmt(x)},main:{l:sn?'Devam':'Sıradaki taş',on:sn?next:()=>{i++;show();}}});};
    /* contact: name it by touch */
    const soru=()=>{faz='soru';bas=false;B.hidden=true;his(t.his);bar({main:{l:'Balık: sürdür',on:()=>tani(true)},alt:{l:'Balık değil: elimi çek',on:()=>tani(false)}});};
    const tani=b=>{const bl=t.ne==='balik';if(bl&&!b)return yan('Balıktı',`Dokunduğun şeyi yeniden oku: ${t.his} Bu bir **balık**.`);if(!bl&&b)return yan(t.ad,`${t.ex} Emin değilsen el **çekilir**.`);if(!bl)return bitir(`Doğru: ${t.ad}`,t.ex);faz='sok';B.hidden=false;kav();};
    const kav=()=>bar({main:{l:'Şimdi kavra',on:kavra}});
    const kavra=()=>{const q=elbBol(D.u);if(q===3)return bitir(`${t.ad}, ${t.cm} cm`,t.ex);yan(q<2?'Kuyruktan kaydı':q===2?'Ortasından kaydı':'Burnuna değdin',q<2?'Kuyruk sapını tek elle sıktın; balık bir vuruşta kurtuldu. Karnından **ileri**, solungaca kadar git.':q===2?'Karın kaygandır, tutunacak yer yok. Biraz daha ileri: **kemik kapağı** hissedince kavra.':'Fazla ileri gittin. Balık yüzüne değeni sevmez; **solungaçta** durmalıydın.');};
    nkDongu((dt,x,T)=>{if(faz==='gir'||faz==='sok'){D.s-=dt;if(D.s<=0){D.ger=!D.ger;D.s=D.ger?.95:1.5+((T*7.3)%1)*1.1;}const g=D.ger&&D.u>.3&&t.ne==='balik';
        if(bas){if(g)D.k+=dt*95;else{D.u+=dt*(faz==='gir'?.15:.085);D.k=Math.max(0,D.k-dt*6);}}else D.k=Math.max(0,D.k-dt*20);
        if(faz==='gir'&&D.u>=.48)soru();else if(D.u>1)D.u=1;
        if(faz==='sok')his(g?'**Gerildi!** Bırak, bekle.':ELBBOL[elbBol(D.u)][1]);else if(faz==='gir')his(g?'Parmağına su çarptı: içeride biri **kıpırdadı**. Bırak, bekle.':'Dipten, taşa sürtünmeden ilerle.');
        if(D.k>=100)yan('Ürktü, kaçtı','Balık gerildiğinde ilerledin. Kıpırdayınca **dur**, sakinleşince sürdür. Acele eden elini boş çeker.');}
      const w=$('elbub');if(w){w.style.width=Math.min(100,D.k)+'%';w.className=D.k>60?'cok':'';}
      x.save();x.translate(240,145);elbKesit(x,{...o,el:D.u,ger:D.ger&&(faz==='sok'||faz==='gir'&&D.u>.3)&&t.ne==='balik',bx:0},T);x.restore();});
    kur();s._coz=()=>{if(t.ne==='balik'){D.u=.86;kavra();}else tani(false);};s._D=()=>D;s._faz=()=>faz;};
  s._auto=()=>{for(;;){s._coz();if(i===s.tur.length-1)break;i++;show();}};show();};

R.elbgun=s=>{let dk=0,sec=-1,olduk=false,bitti=false;const yok=new Set(),kova=[],not=[],W=(p)=>[240+p.x,145+p.y];
  stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2><p class="lead" id="egb">${fmt(s.b)}</p>`+nkCiz(290,'Irmak, yukarıdan')+nkKutu([['eg1','Kalan süre'],['eg2','Sepet'],['eg3','Suda']])+'<div id="egp" class="egp" aria-live="polite"></div>';
  const kg=()=>kova.reduce((a,b)=>a+(b.kg||0),0);const yz=()=>{nkYaz('eg1',`${Math.max(0,s.sure-dk)} dk`,s.sure-dk<=20?'kotu':'');nkYaz('eg2',`${kova.length} balık`);nkYaz('eg3',dk<30?'rahatsın':dk<60?'üşüdün':'titriyorsun',dk>=60?'kotu':'');};
  const P=h=>{$('egp').innerHTML=h;};
  const bos=()=>{sec=-1;P('');bar({main:{l:'Bir taşa dokun',dis:true,on:()=>{}},alt:yok.size?{l:'Kıyıya çık',on:son}:null});};
  const gec=()=>{if(s.olay&&!olduk&&dk>=s.olay.dk)return olay();if(dk>=s.sure||yok.size>=s.taslar.length)return son();bos();};
  const olay=()=>{olduk=true;sec=-1;P(`<p>${fmt(s.olay.b)}</p>`);bar({alt:{l:'Kıyıya çık',on:()=>{not.push([1,s.olay.iyi]);son();}},main:{l:'Bir taş daha',on:()=>{not.push([0,s.olay.kotu]);son();}}});};
  const dok=k=>{if(bitti||olduk||yok.has(k)||$('egp').dataset.k==='1')return;sec=k;const t=s.taslar[k];P(`<b>${esc(t.ad)}</b><p>${fmt(t.b)}</p>`);bar({main:{l:'Elini sok (10 dk)',on:()=>yokla(k)},alt:{l:'Bunu geç',on:()=>{yok.add(k);not.push([t.gir?0:1,t.gir?`${t.ad}: iyi bir taşı atladın.`:`${t.ad}: ${t.neden}`]);gec();}}});};
  const yokla=k=>{const t=s.taslar[k];yok.add(k);dk+=10;yz();not.push([t.gir?1:0,t.gir?`${t.ad}: doğru yer.`:`${t.ad}: ${t.neden}`]);
    if(!t.cm){P(`<b>${esc(t.ad)}</b><p>${fmt(t.son)}</p>`);return bar({main:{l:'Sürdür',on:gec}});}
    $('egp').dataset.k='1';P(`<b>${esc(t.ne)}, ${t.cm} cm</b><p>${fmt(t.son)}</p>`);const kar=al=>{$('egp').dataset.k='';const ok=al===t.al;if(al)kova.push(t);yz();not.push([ok?1:0,`${t.ne}, ${t.cm} cm: ${t.kural}`]);gec();};bar({main:{l:'Sepete',on:()=>kar(1)},alt:{l:'Suya bırak',on:()=>kar(0)}});};
  const son=()=>{if(bitti)return;bitti=true;sec=-1;const d=not.filter(q=>q[0]).length,ok=d>=not.length*.7;cur.tot++;if(ok)cur.ok++;cur.done++;cur.xp+=30;hit(ok);upd();$('egb').hidden=true;
    P(`<b>${dk} dakika suda, sepette ${kova.length} balık</b><ul class="egl">${not.map(q=>`<li class="${q[0]?'i':'k'}">${fmt(q[1])}</li>`).join('')}</ul>`);bar({fb:{ok,t:ok?'Usta gözü':'Bir gün daha lazım',x:`${not.length} kararın <b>${d}</b> tanesi yerindeydi. ${fmt(s.ex)}`},main:{l:'Devam',on:next}});};
  $('nkc').onclick=e=>{const r=$('nkc').getBoundingClientRect(),X=(e.clientX-r.left)/r.width*480,Y=(e.clientY-r.top)/r.height*290;let b=-1,m=44;s.taslar.forEach((t,k)=>{const [a,c]=W(t),d=Math.hypot(a-X,c-Y);if(d<m){m=d;b=k;}});if(b>=0)dok(b);};
  nkDongu((dt,x,T)=>{x.save();x.translate(240,145);elbNehir(x,T,s.taslar.map(t=>[t.x,t.y,t.r||22]));aT(x,'akıntı',-196,74,14,'#fff');aL(x,'#fff',2.5,[[-172,80],[-220,80]]);aL(x,'#fff',2.5,[[-212,74],[-221,80],[-212,86]]);
    s.taslar.forEach((t,k)=>{const g=yok.has(k),S=k===sec;if(S){x.strokeStyle='#ffd257';x.lineWidth=5;x.beginPath();x.arc(t.x,t.y,(t.r||22)+7,0,7);x.stroke();}aE(x,g?'#4a4843':'#1d1d22',t.x,t.y,13);aT(x,g?'✓':String(k+1),t.x,t.y+6,16,'#fff');});x.restore();});
  yz();bos();s._dok=dok;s._auto=()=>{for(let k=0;k<s.taslar.length&&!bitti;k++){const t=s.taslar[k];if(t.gir){yokla(k);if(t.cm){$('egp').dataset.k='';if(t.al)kova.push(t);not.push([1,t.ne]);}}else yok.add(k);}son();};};
