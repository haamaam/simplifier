/* ── sky ───────────────────────────────────────────────────────────────────
     phase   day-in-cycle slider: orbit seen from above + the Moon seen from Earth + moonrise;
             goal: s.day ± s.tol (cyclic)
     season  date and latitude sliders (s.lock); noon sun altitude and day length from the
             declination formula; goal: s.q 'len' | 'alt' within [s.min, s.max]; sol {sd, sl}
     eclipse phase day + month sliders; the Moon's orbit is tilted 5.1° with nodes pointing at
             the Sun in March and September; goal s.want 'gunes' | 'ay'; sol {ed, em}
     stars   north sky from real coordinates, rotated by s.lst hours; tap s.target              */
const SYN=29.53;
const MOONP=[[0,'Yeni ay'],[3.7,'Hilal'],[7.4,'İlk dördün'],[11.1,'Şişkin ay'],[14.8,'Dolunay'],[18.5,'Şişkin ay (azalan)'],[22.1,'Son dördün'],[25.8,'Hilal (azalan)']];
const phName=d=>{let b=MOONP[0],bd=99;for(const p of MOONP){const x=Math.min(Math.abs(d-p[0]),SYN-Math.abs(d-p[0]));if(x<bd){bd=x;b=p;}}return b[1];};
function moonDisk(day,R,id){const p=((day%SYN)+SYN)%SYN/SYN,c=Math.cos(2*Math.PI*p),rx=Math.abs(c)*R,wax=p<0.5;
  const lit=wax?`M0 ${-R} A${R} ${R} 0 0 1 0 ${R} A${rx} ${R} 0 0 ${c>0?0:1} 0 ${-R}Z`:`M0 ${-R} A${R} ${R} 0 0 0 0 ${R} A${rx} ${R} 0 0 ${c>0?1:0} 0 ${-R}Z`;
  return `<defs><radialGradient id="mg${id}" cx="40%" cy="35%"><stop offset="0" stop-color="#fbf6e4"/><stop offset="1" stop-color="#d6cfb6"/></radialGradient></defs><circle r="${R}" fill="#262b3a"/><path d="${lit}" fill="url(#mg${id})"/><circle r="${R}" fill="none" stroke="rgba(255,255,255,.15)"/>`;}
function orbitSvg(day){const a=-(day/SYN)*2*Math.PI,mx=Math.cos(a+Math.PI)*70,my=Math.sin(a+Math.PI)*70;
  /* sun on the left: new moon sits between Earth and Sun (left), angle grows counter-clockwise as seen from the north */
  const ma=Math.atan2(my,mx);let g=`<svg viewBox="-110 -100 220 200" class="orb"><rect x="-110" y="-100" width="220" height="200" fill="#0d1222"/>`;
  for(let y=-90;y<=90;y+=22)g+=`<line x1="-108" x2="-70" y1="${y}" y2="${y}" stroke="#ffd257" stroke-width="1.2" opacity=".5" marker-end="url(#ra)"/>`;
  g+=`<text x="-106" y="-86" font-size="8" fill="#ffd257">Güneş ışığı →</text><circle r="70" fill="none" stroke="rgba(255,255,255,.2)" stroke-dasharray="3 4"/>`;
  g+=`<g><circle r="14" fill="#2c6bd1"/><path d="M0 -14 A14 14 0 0 0 0 14Z" fill="#8fb8ff" opacity=".55"/><path d="M0 -14 A14 14 0 0 1 0 14Z" fill="#061026" opacity=".55"/></g>`;
  g+=`<g transform="translate(${mx} ${my})"><circle r="8" fill="#262b3a"/><path d="M0 -8 A8 8 0 0 0 0 8Z" fill="#f3ecd2"/></g><line x1="0" y1="0" x2="${mx*0.78}" y2="${my*0.78}" stroke="rgba(255,255,255,.35)" stroke-dasharray="2 3"/>`;
  return g+`<defs><marker id="ra" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#ffd257"/></marker></defs></svg>`;}
const moonrise=d=>{const m=(6*60+d/SYN*24*60)%(24*60);return String(Math.floor(m/60)).padStart(2,'0')+':'+String(Math.round(m%60/10)*10%60).padStart(2,'0');};
function decl(doy){return 23.44*Math.sin(2*Math.PI*(doy-80)/365);}
function dayLen(lat,doy){const x=-Math.tan(lat*Math.PI/180)*Math.tan(decl(doy)*Math.PI/180);if(x<=-1)return 24;if(x>=1)return 0;return 2*Math.acos(x)*180/Math.PI/15;}
const noonAlt=(lat,doy)=>90-Math.abs(lat-decl(doy));
const AYLAR=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'];
function doyStr(d){const ml=[31,28,31,30,31,30,31,31,30,31,30,31];let m=0;d=Math.round(d);while(m<11&&d>ml[m]){d-=ml[m];m++;}return d+' '+AYLAR[m];}
const hhmm=h=>Math.floor(h)+' sa '+String(Math.round((h%1)*60)).padStart(2,'0')+' dk';
function eclipseOf(day,month){const ph=day/SYN*2*Math.PI,lat=5.1*Math.sin((month-2.5)*30*Math.PI/180+ph),dn=Math.min(day,SYN-day),df=Math.abs(day-SYN/2);
  /* lat: the Moon's height above the Sun–Earth plane right now; eclipse limits ~1.5° (solar) and ~1° (lunar) */
  return {lat,solar:dn<=1&&Math.abs(lat)<1.5,lunar:df<=1&&Math.abs(lat)<1};}
const STARS={polaris:[2.53,89.26,2.0,'Kutup Yıldızı'],dubhe:[11.06,61.75,1.8,'Dubhe'],merak:[11.03,56.38,2.3,'Merak'],phecda:[11.9,53.69,2.4],megrez:[12.26,57.03,3.3],alioth:[12.9,55.96,1.8],mizar:[13.4,54.93,2.2],alkaid:[13.79,49.31,1.9],
  caph:[0.15,59.15,2.3],schedar:[0.68,56.54,2.2,'Schedar'],gcas:[0.95,60.72,2.4],ruchbah:[1.43,60.24,2.7],segin:[1.91,63.67,3.4],
  kochab:[14.85,74.16,2.1],pherkad:[15.35,71.83,3.0],yildun:[17.53,86.58,4.4],eumi:[16.77,82.04,4.2],zumi:[15.73,77.79,4.3],eta_umi:[16.29,75.75,5.0]};
const CONS={uma:[['dubhe','merak'],['merak','phecda'],['phecda','megrez'],['megrez','dubhe'],['megrez','alioth'],['alioth','mizar'],['mizar','alkaid']],
  cas:[['caph','schedar'],['schedar','gcas'],['gcas','ruchbah'],['ruchbah','segin']],
  umi:[['polaris','yildun'],['yildun','eumi'],['eumi','zumi'],['zumi','kochab'],['kochab','pherkad'],['pherkad','eta_umi'],['eta_umi','zumi']]};
const CONSN={uma:'Büyük Ayı',cas:'Kraliçe (Kassiopeia)',umi:'Küçük Ayı'};
const UMA=['dubhe','merak','phecda','megrez','alioth','mizar','alkaid'],CAS=['caph','schedar','gcas','ruchbah','segin'],UMI=['kochab','pherkad','yildun','eumi','zumi','eta_umi'];
function skyPos(k,lst,sc){const [ra,dec]=STARS[k],r=(90-dec)*sc,t=(ra-lst)*15*Math.PI/180;return [r*Math.sin(t),-r*Math.cos(t)];}
let SKSID=0;
Object.assign(R,{
 phase(s){let d=s.start??10,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="phw"><div id="po"></div><div class="phr"><svg viewBox="-50 -50 100 100" class="mdisk" id="pd"></svg><p class="cap">Dünya’dan görünüş</p><p class="mr" id="pm"></p></div></div>
     <div class="msl">${slider('pday','Yeni aydan bu yana geçen gün',0,29.5,0.5,d)}</div>`;
   const draw=()=>{d=+$('pday').value;$('pdayv').textContent=fmtN(d)+'. gün';$('po').innerHTML=orbitSvg(d);$('pd').innerHTML=moonDisk(d,44,'p');
     $('pm').innerHTML=(s.names?`<b>${phName(d)}</b><br>`:'')+`Ay doğuşu ~<b>${moonrise(d)}</b>`;};
   $('pday').addEventListener('input',draw);draw();
   const check=()=>{tries++;const x=Math.abs(d-s.day),dist=Math.min(x,SYN-x),ok=dist<=(s.tol||1.5);
     if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(true);upd();bar({fb:{ok:true,t:`${phName(d)}, ${fmtN(d)}. gün`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();
     bar({fb:{ok:false,t:'Henüz değil',x:`Şu an: ${phName(d)}.`+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Bu evre',on:check}});},
 season(s){const L=s.lock||[];let doy=s.start?.doy??80,lat=s.start?.lat??41,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="ssw"><div id="so"></div><div id="sh"></div></div><div class="gsum" id="ss"></div>
     <div class="msl">${slider('sd','Tarih',1,365,1,doy)}${slider('sl','Enlem',-80,80,1,lat)}</div>`;
   if(L.includes('doy'))$('sd').disabled=true;if(L.includes('lat'))$('sl').disabled=true;
   const draw=()=>{doy=+$('sd').value;lat=+$('sl').value;$('sdv').textContent=doyStr(doy);$('slv').textContent=Math.abs(lat)+'° '+(lat>=0?'K':'G');
     const ang=(doy-172)/365*2*Math.PI,ex=Math.cos(ang)*-62,ey=Math.sin(ang)*30;  /* June solstice: Earth on the left, north pole leaning toward the Sun */
     $('so').innerHTML=`<svg viewBox="-90 -55 180 110" class="orb"><rect x="-90" y="-55" width="180" height="110" fill="#0d1222"/><ellipse rx="62" ry="30" fill="none" stroke="rgba(255,255,255,.2)" stroke-dasharray="3 4"/><circle r="11" fill="#ffd257"/><circle r="16" fill="#ffd257" opacity=".18"/>
       <g transform="translate(${ex} ${ey})"><circle r="9" fill="#2c6bd1"/><path d="M0 -9 A9 9 0 0 0 0 9Z" transform="rotate(${Math.atan2(-ey,-ex)*180/Math.PI})" fill="#061026" opacity=".65"/><line x1="-4.8" y1="11" x2="4.8" y2="-11" stroke="#fff" stroke-width="1.4"/><circle cx="4.8" cy="-11" r="1.8" fill="#fff"/></g>
       <text x="-86" y="50" font-size="8" fill="rgba(255,255,255,.6)">Eksen hep aynı yöne eğik (23,4°)</text></svg>`;
     const alt=noonAlt(lat,doy),len=dayLen(lat,doy),sunUp=alt>0;
     $('sh').innerHTML=`<svg viewBox="0 0 140 110" class="orb"><rect width="140" height="110" fill="${sunUp?'#8fc3ea':'#1a2340'}"/><rect y="78" width="140" height="32" fill="${lat>60||lat<-60?'#e6eef5':'#6f9b57'}"/>
       <path d="M10 78 Q70 ${78-2*Math.max(0,alt)/90*66} 130 78" fill="none" stroke="#fff" stroke-dasharray="3 3" opacity=".7"/><circle cx="70" cy="${78-Math.max(-6,alt)/90*66}" r="7" fill="#ffd257"/><text x="6" y="12" font-size="8.5" fill="${sunUp?'#1d2b44':'#fff'}">Öğlen güneş: ${Math.round(alt)}°</text></svg>`;
     $('ss').innerHTML=`<span>Gündüz <b>${len>=23.99?'24 saat (güneş batmıyor)':len<=0.01?'0 (güneş doğmuyor)':hhmm(len)}</b></span><span>Öğlen güneş yüksekliği <b>${Math.round(alt)}°</b></span>`;
     return {alt,len};};
   ['sd','sl'].forEach(k=>$(k).addEventListener('input',draw));draw();
   if(!s.q){bar({main:{l:'Devam',on:pass}});return;}
   const check=()=>{tries++;const v=draw(),x=s.q==='len'?v.len:v.alt,ok=x>=(s.min??-1e9)-1e-6&&x<=(s.max??1e9)+1e-6;
     if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();
     bar({fb:{ok:false,t:'Koşul tutmadı',x:fmt(s.miss||'')+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Kontrol et',on:check}});},
 eclipse(s){let d=s.start?.ed??5,m=s.start?.em??0,tries=0;
   stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div id="ew"></div><div class="gsum" id="es"></div>
     <div class="msl">${slider('ed','Ay’ın evresi (gün)',0,29.5,0.5,d)}${slider('em','Yılın ayı',0,11.5,0.5,m)}</div>`;
   const draw=()=>{d=+$('ed').value;m=+$('em').value;$('edv').textContent=fmtN(d)+'. gün';$('emv').textContent=AYLAR[Math.floor(m)]+(m%1?' ortası':' başı');
     const e=eclipseOf(d,m),mx=260-Math.cos(d/SYN*2*Math.PI)*70,my=55-e.lat*6,behind=Math.sin(d/SYN*2*Math.PI)<0;
     $('ew').innerHTML=`<svg viewBox="0 0 340 110" class="orb ecl"><rect width="340" height="110" fill="#0d1222"/><circle cx="-10" cy="55" r="40" fill="#ffd257"/><circle cx="-10" cy="55" r="50" fill="#ffd257" opacity=".15"/>
       <line x1="30" x2="340" y1="55" y2="55" stroke="rgba(255,210,80,.35)" stroke-dasharray="4 4"/><text x="34" y="104" font-size="8" fill="rgba(255,255,255,.55)">Yandan görünüş: Ay’ın yörüngesi bu çizgiye 5° eğik</text>
       <path d="M269 46 L340 50 L340 60 L269 64Z" fill="rgba(0,0,0,.6)"/>${e.solar?`<path d="M${mx+3} ${my-3} L${mx+3} ${my+3} L251 56 L251 54Z" fill="rgba(0,0,0,.85)"/>`:''}
       ${behind?'':`<circle cx="260" cy="55" r="9" fill="#2c6bd1"/>`}<circle cx="${mx}" cy="${my}" r="4.5" fill="${e.lunar?'#a4452c':'#e9e2c8'}" stroke="${e.solar?'#ffd257':'none'}"/>${behind?`<circle cx="260" cy="55" r="9" fill="#2c6bd1"/>`:''}</svg>`;
     $('es').innerHTML=`<span>Ay ekliptiğin <b>${Math.abs(e.lat).toFixed(1).replace('.',',')}° ${e.lat>=0?'üstünde':'altında'}</b> (o ay)</span><span>${e.solar?'<b class="mok">Güneş tutulması!</b>':e.lunar?'<b class="mok">Ay tutulması!</b>':phName(d)}</span>`;return e;};
   ['ed','em'].forEach(k=>$(k).addEventListener('input',draw));draw();
   const check=()=>{tries++;const e=draw(),ok=s.want==='gunes'?e.solar:e.lunar;
     if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:s.want==='gunes'?'Güneş tutuldu':'Ay kızıla döndü',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();const needPh=s.want==='gunes'?'yeni ay':'dolunay';
     const ph=s.want==='gunes'?Math.min(d,SYN-d)<=1:Math.abs(d-SYN/2)<=1;
     bar({fb:{ok:false,t:'Tutulma yok',x:ph?'Evre doğru, ama bu ay Ay, ekliptiğin çok üstünden ya da altından geçiyor. Ayı değiştir.':`Tutulma için önce ${needPh} gerekiyor.`+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar dene',on:check}});};
   bar({main:{l:'Tutulma var mı?',on:check}});},
 stars(s){const id=++SKSID,lst=s.lst??0,sc=1.7,hide=s.hide||[],tgt=s.target,lines=s.lines||[];let tries=0;
   const vis=k=>!hide.some(c=>(c==='uma'?UMA:c==='cas'?CAS:UMI).includes(k));const rnd=rng(s.seed||5);
   let bg='';for(let i=0;i<90;i++){const x=rnd()*240-120,y=rnd()*200-110;bg+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(0.3+rnd()*0.6).toFixed(2)}" fill="#fff" opacity="${(0.25+rnd()*0.45).toFixed(2)}"/>`;}
   const P={};for(const k of Object.keys(STARS))P[k]=skyPos(k,lst,sc);
   const ln=lines.map(c=>CONS[c].filter(([a,b])=>vis(a)&&vis(b)).map(([a,b])=>`<line x1="${P[a][0]}" y1="${P[a][1]}" x2="${P[b][0]}" y2="${P[b][1]}" stroke="#7fa6ff" stroke-width=".7" opacity=".7"/>`).join('')).join('');
   const st=Object.keys(STARS).filter(vis).map(k=>{const m=STARS[k][2];return `<circle class="st" data-k="${k}" cx="${P[k][0].toFixed(1)}" cy="${P[k][1].toFixed(1)}" r="${Math.max(0.9,3.4-m*0.6).toFixed(2)}" fill="#fff"/>`;}).join('');
   stage.innerHTML=`<h2 data-sk="${id}">${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="skyw"><svg viewBox="-120 -110 240 200" class="skysv" id="sk"><rect x="-120" y="-110" width="240" height="200" fill="url(#skg)"/>${bg}${ln}${st}<g id="skm"></g>
     <rect x="-120" y="${s.horizon??70}" width="240" height="40" fill="#0b0f12"/><text x="0" y="${(s.horizon??70)+13}" text-anchor="middle" font-size="7" fill="rgba(255,255,255,.5)">KUZEY ufku</text>
     <defs><linearGradient id="skg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050816"/><stop offset="1" stop-color="#1a2547"/></linearGradient></defs></svg></div>`;
   const svg=$('sk');
   svg.addEventListener('pointerdown',e=>{const r=svg.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*240-120,y=(e.clientY-r.top)/r.height*200-110;
     let best=null,bd=1e9;for(const k of Object.keys(STARS)){if(!vis(k))continue;const dd=Math.hypot(P[k][0]-x,P[k][1]-y);if(dd<bd){bd=dd;best=k;}}
     if(bd>9)return;tries++;const ok=best===tgt;
     $('skm').innerHTML=`<circle cx="${P[best][0]}" cy="${P[best][1]}" r="7" fill="none" stroke="${ok?'#6fd475':'#ff6b80'}" stroke-width="1.4"/>`+(ok&&s.show?s.show.map(([a,b])=>{const ext=s.ext||1;const bx=P[a][0]+(P[b][0]-P[a][0])*ext,by=P[a][1]+(P[b][1]-P[a][1])*ext;return `<line x1="${P[a][0]}" y1="${P[a][1]}" x2="${bx}" y2="${by}" stroke="#ffd257" stroke-width=".9" stroke-dasharray="3 2"/>`;}).join(''):'');
     if(ok){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=15;hit(true);upd();bar({fb:{ok:true,t:STARS[tgt][3]||'Buldun',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
     if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:STARS[best][3]?`Bu ${STARS[best][3]}`:'Bu değil',x:tries>=2&&s.hint?fmt(s.hint):'Tekrar dene.'},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Yıldıza dokun',dis:true,on:()=>{}}});});
   s._tp=()=>{const r=svg.getBoundingClientRect(),[x,y]=P[tgt];return [r.left+(x+120)/240*r.width,r.top+(y+110)/200*r.height];};
   bar({main:{l:'Yıldıza dokun',dis:true,on:()=>{}}});}
});
W.moon={html:()=>`<div class="mrow8">${MOONP.map(([d,n],i)=>`<div><svg viewBox="-24 -24 48 48">${moonDisk(d,20,'w'+i)}</svg><span>${esc(n.replace(' (azalan)',''))}</span></div>`).join('')}</div>`,bind:()=>{}};
HERO.sky={html:()=>`<div class="hsky"><svg viewBox="-60 -60 120 120" width="120" height="120">${moonDisk(10.5,52,'h')}</svg></div>`,bind:()=>{}};
