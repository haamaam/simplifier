/* ── gok: the real sky over the horizon ────────────────────────────────────
     Star places are J2000; the Moon and planets come from short orbital elements (good to about a degree), so
     s.zmn = local time in Turkey 'YYYY-MM-DDTHH:MM' or 'gece' (tonight, 21:00) shows what is really there.
     s.az, s.alt   where you look (0 = north, 90 = east); drag to turn. s.fov degrees across (default 80)
     s.hedef       key(s) to touch; s.ciz constellations drawn as lines; s.ad 1 names shown; s.isik 0..1 city light
     s.saat 1      a time slider; s.gez 1 free look, no target. After a right touch s.goster [[a,b,ext]] lines are drawn. */
/*GOKCORE*/
const GKS={polaris:[2.53,89.26,2,'Kutup Yıldızı'],dubhe:[11.06,61.75,1.8,'Dubhe'],merak:[11.03,56.38,2.4,'Merak'],phecda:[11.9,53.69,2.4],megrez:[12.26,57.03,3.3],alioth:[12.9,55.96,1.8],mizar:[13.4,54.93,2.2,'Mizar'],alkaid:[13.79,49.31,1.9],
 kochab:[14.85,74.16,2.1],pherkad:[15.35,71.83,3],zumi:[15.73,77.79,4.3],eumi:[16.77,82.04,4.2],yildun:[17.54,86.59,4.4],etaumi:[16.29,75.76,5],
 caph:[0.15,59.15,2.3],schedar:[0.68,56.54,2.2],gcas:[0.95,60.72,2.2],ruchbah:[1.43,60.24,2.7],segin:[1.91,63.67,3.4],
 betelgeuse:[5.92,7.41,0.5,'Betelgeuse','#ffb070'],rigel:[5.24,-8.2,0.1,'Rigel','#bcd4ff'],bellatrix:[5.42,6.35,1.6],saiph:[5.8,-9.67,2.1],mintaka:[5.53,-0.3,2.2],alnilam:[5.6,-1.2,1.7,'Kemer'],alnitak:[5.68,-1.94,1.8],
 sirius:[6.75,-16.72,-1.46,'Sirius','#dfeaff'],mirzam:[6.38,-17.96,2],adhara:[6.98,-28.97,1.5],wezen:[7.14,-26.39,1.8],procyon:[7.66,5.22,0.4,'Procyon'],gomeisa:[7.45,8.29,2.9],
 aldebaran:[4.6,16.51,0.9,'Aldebaran','#ffb070'],elnath:[5.44,28.61,1.65],zetatau:[5.63,21.14,3],gammatau:[4.33,15.63,3.6],eptau:[4.48,19.18,3.5],alcyone:[3.79,24.11,2.9,'Ülker'],atlas:[3.82,24.05,3.6],electra:[3.75,24.11,3.7],maia:[3.76,24.37,3.9],merope:[3.77,23.95,4.2],taygeta:[3.755,24.47,4.3],
 capella:[5.28,46,0.1,'Capella','#fff0c0'],menkalinan:[5.99,44.95,1.9],hassaleh:[4.95,33.17,2.7],thetaaur:[6,37.21,2.6],castor:[7.58,31.89,1.6,'Castor'],pollux:[7.76,28.03,1.1,'Pollux'],alhena:[6.63,16.4,1.9],mebsuta:[6.73,25.13,3],
 regulus:[10.14,11.97,1.4,'Regulus'],algieba:[10.33,19.84,2],denebola:[11.82,14.57,2.1],zosma:[11.24,20.52,2.6],epsleo:[9.76,23.77,3],spica:[13.42,-11.16,1,'Spica','#bcd4ff'],arcturus:[14.26,19.18,-0.05,'Arcturus','#ffc890'],izar:[14.75,27.07,2.4],muphrid:[13.91,18.4,2.7],seginus:[14.53,38.31,3],nekkar:[15.03,40.39,3.5],alphecca:[15.58,26.71,2.2],
 vega:[18.62,38.78,0,'Vega','#dfeaff'],sheliak:[18.83,33.36,3.5],sulafat:[18.98,32.69,3.2],deneb:[20.69,45.28,1.25,'Deneb'],sadr:[20.37,40.26,2.2],albireo:[19.51,27.96,3],gienah:[20.77,33.97,2.5],deltacyg:[19.75,45.13,2.9],altair:[19.85,8.87,0.8,'Altair'],tarazed:[19.77,10.61,2.7],alshain:[19.92,6.41,3.7],
 antares:[16.49,-26.43,1,'Antares','#ff9a6a'],graffias:[16.09,-19.81,2.6],dschubba:[16.01,-22.62,2.3],shaula:[17.56,-37.1,1.6],kaus:[18.4,-34.38,1.85],nunki:[18.92,-26.3,2],
 alpheratz:[0.14,29.09,2.1],mirach:[1.16,35.62,2.05],almach:[2.07,42.33,2.1],muand:[0.95,38.5,3.9],scheat:[23.06,28.08,2.4],markab:[23.08,15.21,2.5],algenib:[0.22,15.18,2.8],m31:[0.71,41.27,3.8,'Andromeda gökadası','#e8e0ff'],hamal:[2.12,23.46,2],mirfak:[3.41,49.86,1.8],algol:[3.14,40.96,2.2],fomalhaut:[22.96,-29.62,1.2,'Fomalhaut']};
const GKC={uma:['Büyük Ayı','dubhe-merak merak-phecda phecda-megrez megrez-dubhe megrez-alioth alioth-mizar mizar-alkaid'],umi:['Küçük Ayı','polaris-yildun yildun-eumi eumi-zumi zumi-kochab kochab-pherkad pherkad-etaumi etaumi-zumi'],cas:['Kraliçe','caph-schedar schedar-gcas gcas-ruchbah ruchbah-segin'],
 ori:['Avcı','betelgeuse-bellatrix bellatrix-mintaka mintaka-alnilam alnilam-alnitak alnitak-betelgeuse alnitak-saiph saiph-rigel rigel-mintaka'],tau:['Boğa','aldebaran-gammatau gammatau-eptau eptau-elnath aldebaran-zetatau'],gem:['İkizler','castor-pollux castor-mebsuta mebsuta-alhena'],aur:['Arabacı','capella-menkalinan menkalinan-thetaaur thetaaur-elnath elnath-hassaleh hassaleh-capella'],
 leo:['Aslan','regulus-algieba algieba-epsleo algieba-zosma zosma-denebola denebola-regulus'],boo:['Çoban','arcturus-izar izar-nekkar nekkar-seginus seginus-arcturus arcturus-muphrid'],lyr:['Çalgı','vega-sheliak sheliak-sulafat sulafat-vega'],cyg:['Kuğu','deneb-sadr sadr-albireo gienah-sadr sadr-deltacyg'],aql:['Kartal','tarazed-altair altair-alshain'],sco:['Akrep','graffias-dschubba dschubba-antares antares-shaula'],
 peg:['Kanatlı At','scheat-markab markab-algenib algenib-alpheratz alpheratz-scheat'],and:['Andromeda','alpheratz-mirach mirach-almach mirach-muand']};
/* a, e, i, L, long. of perihelion, node at J2000 and change per century (JPL, short form) */
const GKP={venus:['Venüs',-4,'#fff6d8',0.72333566,0.00677672,3.39467605,181.9790995,131.60246718,76.67984255,58517.81538729,0.00268329,-0.27769418],mars:['Mars',0.8,'#ff9a6a',1.52371034,0.0933941,1.84969142,-4.55343205,-23.94362959,49.55953891,19140.30268499,0.44441088,-0.29257343],jupiter:['Jüpiter',-2.2,'#ffeccb',5.202887,0.04838624,1.30439695,34.39644051,14.72847983,100.47390909,3034.74612775,0.21252668,0.20469106],saturn:['Satürn',0.9,'#f3dc9a',9.53667594,0.05386179,2.48599187,49.95424423,92.59887831,113.66242448,1222.49362201,-0.41897216,-0.28867794]};
const GKE=[1.00000261,0.01671123,0,100.46457166,102.93768193,0,35999.37244981,0.32327364,0];
const DR=Math.PI/180,gkJD=ms=>ms/86400000+2440587.5;
function gkHel(p,T){const [a,e,i,L0,w0,O0,Lr,wr,Or]=p,L=L0+Lr*T,w=w0+wr*T,O=(O0+Or*T)*DR,M=(((L-w)%360+540)%360-180)*DR,om=w*DR-O,I=i*DR;let E=M;for(let k=0;k<8;k++)E-=(E-e*Math.sin(E)-M)/(1-e*Math.cos(E));const x=a*(Math.cos(E)-e),y=a*Math.sqrt(1-e*e)*Math.sin(E),c=Math.cos,s=Math.sin;
  return [(c(om)*c(O)-s(om)*s(O)*c(I))*x+(-s(om)*c(O)-c(om)*s(O)*c(I))*y,(c(om)*s(O)+s(om)*c(O)*c(I))*x+(-s(om)*s(O)+c(om)*c(O)*c(I))*y,s(om)*s(I)*x+c(om)*s(I)*y];}
const gkEq=(x,y,z)=>{const e=23.4393*DR,Y=y*Math.cos(e)-z*Math.sin(e),Z=y*Math.sin(e)+z*Math.cos(e);return [((Math.atan2(Y,x)/DR/15)+24)%24,Math.atan2(Z,Math.hypot(x,Y))/DR];};
function gkMoon(T){const s=v=>Math.sin(v*DR),l=218.32+481267.881*T+6.29*s(135+477198.87*T)-1.27*s(259.3-413335.36*T)+0.66*s(235.7+890534.22*T)+0.21*s(269.9+954397.74*T)-0.19*s(357.5+35999.05*T)-0.11*s(186.5+966404.03*T),b=5.13*s(93.3+483202.02*T)+0.28*s(228.2+960400.89*T)-0.28*s(318.3+6003.15*T)-0.17*s(217.6-407332.21*T);return [((l%360)+360)%360,b];}
/* everything that moves, at a UTC time in ms: {key:[ra,dec,mag,name,colour]} plus ._faz moon age in days */
function gkGezen(ms){const T=(gkJD(ms)-2451545)/36525,E=gkHel(GKE,T),o={};for(const k in GKP){const p=GKP[k],h=gkHel(p.slice(3),T),q=gkEq(h[0]-E[0],h[1]-E[1],h[2]-E[2]);o[k]=[q[0],q[1],p[1],p[0],p[2]];}
  const S=gkEq(-E[0],-E[1],-E[2]);o.gunes=[S[0],S[1],-26,'Güneş','#ffe9a0'];const [l,b]=gkMoon(T),c=Math.cos,s=Math.sin,m=gkEq(c(b*DR)*c(l*DR),c(b*DR)*s(l*DR),s(b*DR));o.ay=[m[0],m[1],-12,'Ay','#fffbe8'];const sl=(Math.atan2(-E[1],-E[0])/DR+360)%360;o._faz=((l-sl+360)%360)/360*29.53;return o;}
const gkLST=(ms,lon)=>{const d=gkJD(ms)-2451545;return (((280.46061837+360.98564736629*d+lon)%360)+360)%360/15;};
/* → [azimuth from north through east, altitude] */
function gkAA(ra,dec,lst,lat){const H=(lst-ra)*15*DR,d=dec*DR,f=lat*DR,alt=Math.asin(Math.sin(d)*Math.sin(f)+Math.cos(d)*Math.cos(f)*Math.cos(H)),az=Math.atan2(-Math.cos(d)*Math.sin(H),Math.sin(d)*Math.cos(f)-Math.cos(d)*Math.sin(f)*Math.cos(H));return [(az/DR+360)%360,alt/DR];}
/* stereographic picture centred on (az0, alt0); returns null behind you */
function gkPr(az,alt,az0,alt0,k){const a=(az-az0)*DR,h=alt*DR,h0=alt0*DR,c=Math.sin(h0)*Math.sin(h)+Math.cos(h0)*Math.cos(h)*Math.cos(a);if(c<-0.2)return null;const m=2*k/(1+c);return [m*Math.cos(h)*Math.sin(a),-m*(Math.cos(h0)*Math.sin(h)-Math.sin(h0)*Math.cos(h)*Math.cos(a))];}
const gkMs=t=>t==='gece'?(()=>{const d=new Date(),i=new Date(d.getTime()+3*3600e3).toISOString().slice(0,10);return Date.parse(i+'T21:00:00+03:00');})():Date.parse(t+':00+03:00');
/*GOKCORE-END*/
const GKY=[[0,'KUZEY'],[45,'kuzeydoğu'],[90,'DOĞU'],[135,'güneydoğu'],[180,'GÜNEY'],[225,'güneybatı'],[270,'BATI'],[315,'kuzeybatı']];
const gkSaat=ms=>new Date(ms+3*3600e3).toISOString().slice(11,16),gkGun=ms=>{const d=new Date(ms+3*3600e3);return d.getUTCDate()+' '+AYLAR[d.getUTCMonth()];};
/* one frame of sky on a canvas context of W×H; v = view {ms,az,alt,fov,lat,lon,isik,ciz,ad,sec,son,goster}; returns screen places */
/* labels next to their own star: tries above, below, right, left; avoids other labels (K) and other named stars (N) */
function gkYan(x,n,p,z,c,W,H,K,N){x.font=`800 ${z}px Nunito,system-ui`;const w=x.measureText(n).width/2+3,e=n==='Ay'?6:0;let en=null;
  [[0,-13-e],[0,z+12+e],[w+11+e,z*0.35],[-w-11-e,z*0.35],[w,-13-e],[-w,-13-e],[w,z+12+e],[-w,z+12+e]].forEach(([a,b],i)=>{const X=Math.max(w,Math.min(W-w,p[0]+a)),Y=Math.max(z+2,Math.min(H-5,p[1]+b)),my=Y-z*0.35;let u=i*0.5+Math.abs(X-p[0]-a)+Math.abs(Y-p[1]-b);
    for(const q of K)if(Math.abs(q[0]-X)<q[2]+w&&Math.abs(q[1]-Y)<z+1)u+=100;
    const uz=q=>Math.hypot(Math.max(0,Math.abs(q[0]-X)-w),Math.max(0,Math.abs(q[1]-my)-z*0.5)),ben=uz(p);for(const q of N)if(q!==p){const d=uz(q);if(d<9)u+=60;else if(d<=ben)u+=30;}
    if(!en||u<en[0])en=[u,X,Y];});K.push([en[1],en[2],w]);aT(x,n,en[1],en[2],z,c);}
/* a label kept inside the picture */
function gkY(x,n,X,Y,z,c,W,H){x.font=`800 ${z}px Nunito,system-ui`;const w=x.measureText(n).width/2+3;X=Math.max(w,Math.min(W-w,X));Y=Math.max(z+2,Math.min(H-5,Y));aT(x,n,X,Y,z,c);}
function gkCiz(x,W,H,v,t){const k=W/(4*Math.tan(v.fov/4*DR)),lat=v.lat??41,lon=v.lon??29,lst=gkLST(v.ms,lon),G=gkGezen(v.ms),P={},cx=W/2,cy=H*0.5,yer=(ra,dec)=>{const [a,h]=gkAA(ra,dec,lst,lat),p=gkPr(a,h,v.az,v.alt,k);return p&&[cx+p[0],cy+p[1],h,a];};
  const [,sh]=gkAA(G.gunes[0],G.gunes[1],lst,lat),gun=Math.max(0,Math.min(1,(sh+14)/16)),is=v.isik||0,g=x.createLinearGradient(0,0,0,H),mix=(a,b,u)=>`rgb(${a.map((q,i)=>Math.round(q+(b[i]-q)*u)).join(',')})`;
  g.addColorStop(0,mix(mix2([6,10,26],[34,38,58],is),[92,150,214],gun));g.addColorStop(1,mix(mix2([18,26,52],[92,78,74],is),[236,190,140],gun));x.fillStyle=g;x.fillRect(0,0,W,H);
  const esik=5.6-is*2.9-gun*6,R=rng(77);for(let i=0;i<420;i++){const ra=R()*24,dec=Math.asin(R()*2-1)/DR,mg=3.6+R()*2;if(mg>esik)continue;const p=yer(ra,dec);if(p&&p[2]>0){x.globalAlpha=(1-gun)*(6-mg)/4;aE(x,'#cfd8ee',p[0],p[1],0.8);x.globalAlpha=1;}}
  for(const q in GKS)P[q]=yer(GKS[q][0],GKS[q][1]);for(const q of ['venus','mars','jupiter','saturn','ay','gunes'])P[q]=yer(G[q][0],G[q][1]);
  for(const c of v.ciz||[])for(const e of GKC[c][1].split(' ')){const [a,b]=e.split('-');if(P[a]&&P[b])aL(x,'rgba(130,170,255,.65)',1.6,[[P[a][0],P[a][1]],[P[b][0],P[b][1]]]);}
  const yaz=[];for(const q in P){const p=P[q],s=GKS[q]||G[q];if(!p||p[2]<-1)continue;if(q==='gunes'){aE(x,'rgba(255,235,150,.35)',p[0],p[1],26);aE(x,'#fff6c8',p[0],p[1],13);continue;}
    if(q==='ay'){const R1=11;x.save();x.translate(p[0],p[1]);aE(x,'rgba(255,250,220,.14)',0,0,24);aE(x,gun>0.15?'rgba(60,70,92,.25)':'#39404f',0,0,R1);const f=G._faz/29.53*2*Math.PI,wx=f<Math.PI,c=Math.min(0.72,Math.cos(f)),gp=P.gunes?Math.atan2(P.gunes[1]-p[1],P.gunes[0]-p[0]):(wx?0:Math.PI);x.rotate(gp);x.fillStyle='#fffbe8';x.beginPath();x.arc(0,0,R1,-Math.PI/2,Math.PI/2);x.ellipse(0,0,Math.abs(c)*R1,R1,0,Math.PI/2,-Math.PI/2,c>0);x.fill();x.restore();}
    else{if(s[2]>esik&&!(v.zor||[]).includes(q))continue;const r=Math.max(1,3.6-s[2]*0.75)*(W/400),tw=G[q]?1:0.86+0.14*Math.sin(t*5+s[0]*9);x.globalAlpha=(1-gun*0.8)*tw;if(s[2]<1.2)aE(x,(s[4]||'#ffffff')+'33',p[0],p[1],r*2.6);aE(x,s[4]||'#ffffff',p[0],p[1],q==='m31'?r*1.8:r,q==='m31'?r*0.8:r);x.globalAlpha=1;}
    if(s[3]&&(v.ad||q===v.son))yaz.push([s[3],p[0],p[1],0,p]);}
  if(v.ad)for(const c of v.ciz||[]){const ks=[...new Set(GKC[c][1].split(/[ -]/))].map(q=>P[q]).filter(Boolean);if(ks.length&&!ks.some(p=>p[2]<0))yaz.push([GKC[c][0].toLocaleUpperCase('tr'),ks.reduce((a,p)=>a+p[0],0)/ks.length,ks.reduce((a,p)=>a+p[1],0)/ks.length+4,1]);}
  for(const [a,b,e] of v.goster||[]){const p=P[a],q=P[b];if(p&&q){const m=e||1;x.setLineDash([7,6]);aL(x,'#ffd257',2.4,[[p[0],p[1]],[p[0]+(q[0]-p[0])*m,p[1]+(q[1]-p[1])*m]]);x.setLineDash([]);}}
  /* the ground, with houses and the compass */
  const U=[];for(let a=-100;a<=100;a+=4){const p=gkPr(v.az+a,0,v.az,v.alt,k);if(p)U.push([cx+p[0],cy+p[1]]);}if(U.length){aP(x,'#0c0f16',[...U,[W*1.6,H*3],[-W*0.6,H*3]]);const RR=rng(5);for(let a=0;a<360;a+=5){const h=1.2+RR()*4,p=gkPr(a,0,v.az,v.alt,k),q=gkPr(a+4,0,v.az,v.alt,k),u=gkPr(a,h,v.az,v.alt,k),w=gkPr(a+4,h,v.az,v.alt,k);if(p&&q&&u&&w&&Math.abs(p[0])<W)aP(x,'#11151f',[[cx+p[0],cy+p[1]+3],[cx+u[0],cy+u[1]],[cx+w[0],cy+w[1]],[cx+q[0],cy+q[1]+3]]);}}
  for(const [a,n] of GKY){const p=gkPr(a,-3.5,v.az,v.alt,k);if(p&&Math.abs(p[0])<W/2+6&&cy+p[1]<H+34)gkY(x,n,cx+p[0],Math.min(H-7,cy+p[1]+6),n===n.toUpperCase()?16:12.6,'#ffd98a',W,H);}
  {const K=[];yaz.sort((p,q)=>(p[3]||0)-(q[3]||0));const N=yaz.map(q=>q[4]).filter(Boolean);for(const [n,X,Y,b,p] of yaz)if(X>-4&&X<W+4&&Y>-4&&Y<H)gkYan(x,n,p||[X,Y+13],13,b?'rgba(160,190,255,.95)':'#ffffff',W,H,K,N);}
  if(v.sec&&P[v.sec]){x.strokeStyle=v.iyi?'#6fd475':'#ff6b80';x.lineWidth=3;x.beginPath();x.arc(P[v.sec][0],P[v.sec][1],17+Math.sin(t*5)*1.5,0,7);x.stroke();}
  P._gun=gun;P._sh=sh;return P;}
const mix2=(a,b,u)=>a.map((q,i)=>q+(b[i]-q)*u);
R.gok=function(s){s._bit=0;let tries=0,done=false,P={},t0=performance.now(),surt=null,yurudu=0;const H=[].concat(s.hedef||[]),v={ms:gkMs(s.zmn||'gece'),az:s.az??180,alt:s.alt??30,fov:s.fov||80,isik:s.isik||0,ciz:s.ciz||[],ad:s.ad||0,zor:H,sec:null,son:null};const ms0=v.ms;s._v=v;
  stage.innerHTML=ktBasla(s)+`<div class="dofw gokw"><canvas id="gkc" width="400" height="340" role="img" aria-label="Gökyüzü" style="touch-action:pan-y;cursor:grab"></canvas></div><div class="gkb"><span id="gkz"></span><span class="gkh">◄ sürükleyerek dön ►</span></div>${s.saat?'<input type="range" id="gks" min="-240" max="600" step="10" value="0" aria-label="Saat">':''}<p class="note" id="gkn" aria-live="polite"></p>`;
  const lp=n=>{if(!$('gkc'))return;raf=requestAnimationFrame(lp);const x=hi2('gkc');P=gkCiz(x,400,340,v,Math.max(0,(n-t0)/1000));};
  const saat=()=>{$('gkz').innerHTML=`<b>${gkGun(v.ms)}, ${gkSaat(v.ms)}</b>`;};saat();
  if(s.saat)$('gks').addEventListener('input',()=>{v.ms=ms0+ +$('gks').value*60000;saat();if(s.bak)$('gkn').innerHTML='';});
  const c=$('gkc'),yr=e=>{const r=c.getBoundingClientRect();return [(e.clientX-r.left)/r.width*400,(e.clientY-r.top)/r.height*340];};
  c.addEventListener('pointerdown',e=>{surt=yr(e);yurudu=0;try{c.setPointerCapture(e.pointerId);}catch(_){}});
  c.addEventListener('pointermove',e=>{if(!surt)return;const p=yr(e),dx=p[0]-surt[0],dy=p[1]-surt[1];yurudu+=Math.abs(dx)+Math.abs(dy);if(yurudu>6){v.az=(v.az-dx*v.fov/400/Math.max(0.4,Math.cos(v.alt*DR))+360)%360;v.alt=Math.max(8,Math.min(80,v.alt+dy*v.fov/400));}surt=p;});
  c.addEventListener('pointercancel',()=>{surt=null;});c.addEventListener('pointerup',e=>{const p=yr(e);surt=null;if(yurudu<=8)dok(p);});
  const ad=k=>(GKS[k]||[])[3]||({venus:'Venüs',mars:'Mars',jupiter:'Jüpiter',saturn:'Satürn',ay:'Ay',gunes:'Güneş'})[k];
  const dok=([X,Y])=>{if(done||!H.length)return;let b=null,m=26;for(const k in P){const p=P[k];if(k[0]==='_'||!p||p[2]<0)continue;const q=GKS[k];if(q&&q[2]>5.6-v.isik*2.9&&!H.includes(k))continue;const d=Math.hypot(p[0]-X,p[1]-Y)-(H.includes(k)?5:0);if(d<m){m=d;b=k;}}if(b)sec(b);};
  const sec=b=>{tries++;v.sec=b;v.son=b;v.iyi=H.includes(b);if(v.iyi){done=true;v.goster=s.goster;v.ciz=s.ciz2||v.ciz;v.ad=s.ad2??v.ad;ktBit(s,tries<4,ad(H[0])||'Buldun',tries>1?`${tries}. denemede.`:'İlk denemede.');return;}
    buzz();bar({fb:{ok:false,t:ad(b)?`Bu ${ad(b)}`:'Bu değil',x:fmt(tries>1&&s.ip?s.ip:'Bir daha bak.')},alt:tries>2?{l:'Göster',on:()=>{const t=H[0],G=gkGezen(v.ms),q=GKS[t]||G[t],[a,h]=gkAA(q[0],q[1],gkLST(v.ms,29),41);v.az=a;v.alt=Math.max(12,Math.min(75,h));tries=9;setTimeout(()=>sec(t),700);}}:null,main:{l:'Yıldıza dokun',dis:true,on:()=>{}}});};
  s._auto=()=>{sec(H[0]);};
  if(!H.length)bar({main:{l:'Devam',on:()=>{cur.done++;next();}}});else bar({main:{l:'Gökyüzüne dokun',dis:true,on:()=>{}}});raf=requestAnimationFrame(lp);};
/* stage actors. gokkare: a frame of that sky, n = time text, az alt fov, l constellations, isim 1 names, isik, son shown name; ay: the Moon, gun age in days */
ACT.gokkare=(x,a)=>{x.save();x.beginPath();x.rect(-240,-145,480,290);x.clip();x.translate(-240,-145);gkCiz(x,480,290,{ms:gkMs(a.n||'gece')+(a.dk||0)*60000,az:a.az??180,alt:a.alt??30,fov:a.fov||80,isik:a.isik||0,ciz:a.l?a.l.split(' '):[],ad:a.isim||0,zor:[],goster:a.cizgi?a.cizgi.split(' ').map(q=>{const [m,n,e]=q.split('-');return [m,n,+e||1];}):null,lat:a.enlem},a.T||0);x.restore();};
ACT.ay=(x,a)=>{const w=a.w||50,f=(a.gun??14.8)/29.53*2*Math.PI,wx=f%(2*Math.PI)<Math.PI,c=Math.cos(f);aE(x,a.kizil?'#7a2f22':'#3b4252',0,0,w);if(!a.kizil){x.save();if(!wx)x.scale(-1,1);x.fillStyle='#fbf6df';x.beginPath();x.arc(0,0,w,-Math.PI/2,Math.PI/2);x.ellipse(0,0,Math.abs(c)*w,w,0,Math.PI/2,-Math.PI/2,c>0);x.fill();x.clip();for(const [X,Y,r] of [[-0.35,-0.3,0.2],[0.1,-0.42,0.17],[0.36,-0.14,0.18],[0.42,0.16,0.11],[-0.5,0.08,0.22],[-0.12,0.42,0.13]])aE(x,'rgba(150,145,130,.38)',(wx?1:-1)*X*w,Y*w,r*w);x.restore();}if(a.t)aT(x,a.t,0,w+22,a.z1||15,a.tc);};
ACT.kure=(x,a)=>{const w=a.w||30;aE(x,a.c||'#3f7fc0',0,0,w);if(a.kara!==0){aE(x,'#5f9a5a',-w*0.25,-w*0.2,w*0.42,w*0.3);aE(x,'#5f9a5a',w*0.3,w*0.3,w*0.3,w*0.24);}if(a.golge){x.save();x.beginPath();x.arc(0,0,w,0,7);x.clip();x.rotate((a.gyon||0)*DR);x.fillStyle='rgba(8,12,24,.62)';x.fillRect(0,-w,w,2*w);x.restore();}if(a.eksen)aL(x,'#c0392b',3,[[0,-w*1.35],[0,w*1.35]]);if(a.t)aT(x,a.t,0,w+20,15,a.tc);};
ACT.uzay=(x,a)=>{aR(x,-240,-145,480,290,0,'#0d1326');const R=rng(8);for(let i=0;i<70;i++)aE(x,'rgba(255,255,255,.55)',R()*480-240,R()*290-145,R()*1.2+0.3);};
