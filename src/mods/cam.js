/* ── camera simulator ──────────────────────────────────────────────────────
   A scene is drawn on a canvas and "photographed" with the physics of exposure:
   scene light vs. aperture/shutter/ISO sets brightness (in linear light, so
   highlights clip), aperture sets background blur, shutter sets motion blur of
   moving things and hand shake, ISO sets grain. Steps:
     cam   a task: reach goals (exp, freeze, silk, trail, bokeh, deep, clean, steady)
     camq  a finished photo: say what went wrong (multiple choice)
     info w:'cam'  a free playground                                            */
const CF=[1.8,2.8,4,5.6,8,11,16,22],
  CS=[1/4000,1/2000,1/1000,1/500,1/250,1/125,1/60,1/30,1/15,1/8,1/4,1/2,1,2,4,8,15,30],
  CI=[100,200,400,800,1600,3200,6400,12800];
const sLab=t=>t>=1?t+' sn':'1/'+Math.round(1/t),fLab=f=>'f/'+f;
const parseS=v=>typeof v==='number'?v:String(v).includes('/')?1/+String(v).split('/')[1]:+v;
const near=(arr,v)=>arr.reduce((b,x,i)=>Math.abs(Math.log2(x/v))<Math.abs(Math.log2(arr[b]/v))?i:b,0);
const CW=480,CH=320;
function rng(seed){let s=seed>>>0||1;return()=>{s^=s<<13;s>>>=0;s^=s>>17;s^=s<<5;s>>>=0;return s/4294967296;};}
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w||CW;c.height=h||CH;return c;};
let FILT=null;
function hasFilter(){if(FILT!==null)return FILT;try{const c=mk(9,1),x=c.getContext('2d');x.filter='blur(2px)';x.fillStyle='#fff';x.fillRect(4,0,1,1);FILT=x.getImageData(1,0,1,1).data[3]>0;}catch(e){FILT=false;}return FILT;}
/* draw src onto ctx blurred by about px pixels (disc radius) */
function blurDraw(ctx,src,px){
  if(px<0.45){ctx.drawImage(src,0,0);return;}
  if(hasFilter()){ctx.filter=`blur(${(px*0.55).toFixed(2)}px)`;ctx.drawImage(src,0,0);ctx.filter='none';return;}
  const k=Math.max(1.5,px*0.8),t=mk(Math.ceil(CW/k),Math.ceil(CH/k)),tx=t.getContext('2d');tx.imageSmoothingQuality='high';
  tx.drawImage(src,0,0,t.width,t.height);ctx.imageSmoothingQuality='high';ctx.drawImage(t,0,0,CW,CH);}
/* average copies of a transparent layer along a path: premultiplied sum, so the result is a true time average */
function smear(ctx,src,dx,dy){
  const len=Math.hypot(dx,dy),k=Math.max(1,Math.min(40,Math.ceil(len/1.2)+1));
  if(k===1){ctx.drawImage(src,0,0);return;}
  const t=mk(),tx=t.getContext('2d');tx.globalCompositeOperation='lighter';tx.globalAlpha=1/k;
  for(let i=0;i<k;i++){const u=i/(k-1)-0.5;tx.drawImage(src,dx*u,dy*u);}
  ctx.drawImage(t,0,0);}

/* scene painting helpers */
function sky(x,top,bot,h){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,top);g.addColorStop(1,bot);x.fillStyle=g;x.fillRect(0,0,CW,h);}
function blob(x,cx,cy,r,col){x.fillStyle=col;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();}
function tree(x,R,cx,base,h,dark){x.fillStyle=dark?'#3b2a1c':'#5a3d26';x.fillRect(cx-3,base-h*0.45,6,h*0.45);
  const cols=dark?['#244d2a','#2c5a31','#1d4224']:['#3f8a3a','#4f9c43','#357a33'];for(let i=0;i<7;i++)blob(x,cx+(R()-0.5)*h*0.5,base-h*0.55-R()*h*0.35,h*(0.16+R()*0.12),cols[i%3]);}
function person(x,cx,base,s,shirt,pose){ // simple runner / standing figure, s = height px
  const hd=s*0.11;x.lineCap='round';x.strokeStyle='#2b2b38';x.lineWidth=s*0.075;
  const hip=[cx,base-s*0.47],sh=[cx+(pose?s*0.06:0),base-s*0.78];
  const leg=(a,b)=>{x.beginPath();x.moveTo(...hip);x.lineTo(hip[0]+a*s,base-s*0.24);x.lineTo(hip[0]+b*s,base);x.stroke();};
  if(pose){leg(0.2,0.12);leg(-0.12,-0.3);}else{leg(0.05,0.07);leg(-0.05,-0.07);}
  x.strokeStyle='#e7b48f';x.lineWidth=s*0.055;const arm=(a,b)=>{x.beginPath();x.moveTo(...sh);x.lineTo(sh[0]+a*s,sh[1]+s*0.16);x.lineTo(sh[0]+b*s,sh[1]+s*0.05);x.stroke();};
  if(pose){arm(-0.16,-0.24);arm(0.14,0.25);}else{arm(-0.08,-0.09);arm(0.08,0.09);}
  x.strokeStyle=shirt;x.lineWidth=s*0.15;x.beginPath();x.moveTo(...hip);x.lineTo(...sh);x.stroke();
  blob(x,sh[0]+(pose?s*0.03:0),sh[1]-hd*1.25,hd,'#e7b48f');x.fillStyle='#3a2416';x.beginPath();x.arc(sh[0]+(pose?s*0.02:0),sh[1]-hd*1.45,hd*0.95,Math.PI,0);x.fill();}

/* scenes: ev = scene light (EV at ISO 100), layers drawn back to front.
   layer: {d:draw(ctx,R), dof: blur px at f/8 (0 = in focus), v:[vx,vy] px/s for a moving subject}
   streak: {d:(ctx,t,R)} drawn after layers for light that moves (water, headlights) */
const SCN={
 kosu:{name:'Parkta koşucu',ev:15,layers:[
   {dof:1.3,d:(x,R)=>{sky(x,'#5ea4ec','#cfe6ff',CH*0.55);for(let i=0;i<14;i++)tree(x,R,i*38+R()*20,CH*0.56,70+R()*40);
     x.fillStyle='#7fb85a';x.fillRect(0,CH*0.55,CW,CH);}},
   {dof:0.25,d:x=>{x.fillStyle='#d9c39a';x.beginPath();x.moveTo(0,CH*0.72);x.lineTo(CW,CH*0.68);x.lineTo(CW,CH*0.86);x.lineTo(0,CH*0.9);x.fill();}},
   {dof:0,v:[760,0],d:x=>person(x,CW*0.5,CH*0.86,CH*0.5,'#e0342b',1)}]},
 portre:{name:'Gölgede portre',ev:12,layers:[
   {dof:2.6,d:(x,R)=>{sky(x,'#2f5a2c','#4b7a3a',CH);for(let i=0;i<60;i++)blob(x,R()*CW,R()*CH,8+R()*26,['#24461f','#3d6e30','#5c8f3c','#77a344'][i%4]);
     for(let i=0;i<26;i++)blob(x,R()*CW,R()*CH*0.75,3+R()*4,['#fff6c8','#ffe49a','#ffffff'][i%3]);x.fillStyle='#6a5a3c';x.fillRect(CW*0.62,CH*0.35,8,CH);}},
   {dof:0,v:[5,0],d:x=>{const cx=CW*0.4;x.fillStyle='#2f4f8f';x.beginPath();x.ellipse(cx,CH*1.02,CW*0.22,CH*0.3,0,0,7);x.fill();
     x.fillStyle='#d9a27c';x.fillRect(cx-16,CH*0.56,32,CH*0.16);x.fillStyle='#3a2416';x.beginPath();x.ellipse(cx,CH*0.4,CH*0.17,CH*0.21,0,0,7);x.fill();
     x.fillStyle='#e7b48f';x.beginPath();x.ellipse(cx+4,CH*0.44,CH*0.13,CH*0.17,0,0,7);x.fill();x.fillStyle='#3a2416';x.beginPath();x.ellipse(cx-6,CH*0.3,CH*0.15,CH*0.08,-0.3,0,7);x.fill();
     blob(x,cx-12,CH*0.43,3.2,'#2a1a10');blob(x,cx+20,CH*0.43,3.2,'#2a1a10');x.strokeStyle='#b5604a';x.lineWidth=3;x.lineCap='round';x.beginPath();x.arc(cx+4,CH*0.5,11,0.4,2.7);x.stroke();}}]},
 selale:{name:'Ormanda şelale',ev:11,tri:true,layers:[
   {dof:0.6,d:(x,R)=>{sky(x,'#9fb3ad','#c9d6cf',CH*0.3);for(let i=0;i<10;i++)tree(x,R,i*52+R()*20,CH*0.42,90+R()*50,1);
     x.fillStyle='#2e3a33';x.fillRect(0,CH*0.38,CW,CH);}},
   {dof:0,d:(x,R)=>{const rk=(cx,cy,rx,ry,c)=>{x.fillStyle=c;x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,7);x.fill();};
     for(let i=0;i<9;i++)rk(CW*0.18+R()*40-20,CH*(0.3+i*0.08),70+R()*30,30,['#4a4f4a','#5b605a','#3e5a3a'][i%3]);
     for(let i=0;i<9;i++)rk(CW*0.82+R()*40-20,CH*(0.3+i*0.08),70+R()*30,30,['#4a4f4a','#5b605a','#3e5a3a'][i%3]);
     x.fillStyle='#35505a';x.fillRect(0,CH*0.84,CW,CH);rk(CW*0.5,CH*0.86,CW*0.2,14,'#8fb0b8');}}],
   streak:(x,t,R)=>{x.lineCap='round';for(let i=0;i<260;i++){const sx=CW*0.42+R()*CW*0.16,sy=CH*0.22+R()*CH*0.62,len=Math.max(1.5,Math.min(CH,520*t));
     x.globalAlpha=Math.max(0.12,Math.min(0.9,5/len));x.strokeStyle='#f4fbff';x.lineWidth=1.6+R()*1.6;x.beginPath();x.moveTo(sx,sy-len/2);x.lineTo(sx+R()*2-1,sy+len/2);x.stroke();}
     x.globalAlpha=1;}},
 gece:{name:'Gece trafiği',ev:5,tri:true,layers:[
   {dof:0.5,d:(x,R)=>{sky(x,'#0b1430','#25305a',CH*0.6);for(let i=0;i<9;i++){const w=40+R()*30,h=80+R()*120,bx=i*56-10+R()*10;x.fillStyle=['#161b2c','#1c2236','#12172a'][i%3];x.fillRect(bx,CH*0.62-h,w,h);
     for(let wy=CH*0.62-h+8;wy<CH*0.6;wy+=12)for(let wx=bx+5;wx<bx+w-6;wx+=10)if(R()<0.45){x.fillStyle=R()<0.7?'#ffd27a':'#bfe0ff';x.fillRect(wx,wy,5,6);}}}},
   {dof:0,d:(x,R)=>{x.fillStyle='#1b1d24';x.fillRect(0,CH*0.62,CW,CH);x.fillStyle='#d9d4c0';for(let i=0;i<10;i++)x.fillRect(i*52,CH*0.79,26,3);
     for(const lx of [CW*0.15,CW*0.55,CW*0.92]){x.fillStyle='#2a2d36';x.fillRect(lx,CH*0.3,4,CH*0.33);const g=x.createRadialGradient(lx+2,CH*0.3,1,lx+2,CH*0.3,26);g.addColorStop(0,'#fff1c4');g.addColorStop(1,'rgba(255,200,120,0)');x.fillStyle=g;x.fillRect(lx-26,CH*0.3-26,56,56);}}}],
   streak:(x,t,R)=>{x.lineCap='round';x.globalCompositeOperation='lighter';
     const lane=(y,v,c,n)=>{for(let i=0;i<n;i++){const sx=R()*CW*1.4-CW*0.2,len=Math.max(0.5,Math.abs(v)*t);
       for(const dy of [0,7])for(const [lw,al] of [[9,0.22],[3,0.95]]){x.strokeStyle=c;x.lineWidth=lw;x.globalAlpha=al;x.beginPath();x.moveTo(sx-len/2,y+dy);x.lineTo(sx+len/2+0.01,y+dy);x.stroke();}}};
     lane(CH*0.86,-280,'#fffbe8',4);lane(CH*0.72,260,'#ff3a2a',4);x.globalAlpha=1;x.globalCompositeOperation='source-over';}},
 salon:{name:'Salonda köpek',ev:7,layers:[
   {dof:0.9,d:(x,R)=>{x.fillStyle='#d8c2a0';x.fillRect(0,0,CW,CH);x.fillStyle='#b9d6ee';x.fillRect(CW*0.62,CH*0.1,CW*0.26,CH*0.36);x.strokeStyle='#f5efe4';x.lineWidth=6;x.strokeRect(CW*0.62,CH*0.1,CW*0.26,CH*0.36);
     x.fillStyle='#7a4f3a';x.fillRect(CW*0.04,CH*0.4,CW*0.42,CH*0.26);x.fillStyle='#8f604a';x.fillRect(CW*0.04,CH*0.32,CW*0.42,CH*0.12);
     const g=x.createRadialGradient(CW*0.53,CH*0.3,2,CW*0.53,CH*0.3,40);g.addColorStop(0,'#fff3cf');g.addColorStop(1,'rgba(255,230,170,0)');x.fillStyle=g;x.fillRect(CW*0.45,CH*0.2,80,80);
     x.fillStyle='#a8743f';x.fillRect(0,CH*0.66,CW,CH);x.strokeStyle='#946535';x.lineWidth=2;for(let i=0;i<8;i++){x.beginPath();x.moveTo(0,CH*0.7+i*14);x.lineTo(CW,CH*0.7+i*14);x.stroke();}}},
   {dof:0,v:[330,0],d:x=>{const cx=CW*0.5,cy=CH*0.74;x.fillStyle='#8a5a2b';x.beginPath();x.ellipse(cx,cy,60,24,0,0,7);x.fill();
     x.strokeStyle='#7a4c22';x.lineWidth=10;x.lineCap='round';for(const [a,b] of [[-40,-60],[-25,-12],[35,20],[48,70]]){x.beginPath();x.moveTo(cx+a,cy+12);x.lineTo(cx+b,cy+44);x.stroke();}
     x.beginPath();x.moveTo(cx-58,cy-6);x.lineTo(cx-84,cy-26);x.stroke();blob(x,cx+66,cy-18,20,'#8a5a2b');x.fillStyle='#5c3a1a';x.beginPath();x.ellipse(cx+58,cy-26,7,15,0.5,0,7);x.fill();
     blob(x,cx+84,cy-14,5,'#2a1a10');blob(x,cx+72,cy-24,3,'#111');}}]},
 manzara:{name:'Dağ manzarası',ev:14,layers:[
   {dof:1.0,d:(x,R)=>{sky(x,'#4f8fdc','#dbeaff',CH*0.5);for(let i=0;i<5;i++){const cx=R()*CW,cy=CH*(0.08+R()*0.2);for(let j=0;j<5;j++)blob(x,cx+j*14-28,cy+(j%2)*5,14+R()*8,'#ffffff');}
     x.fillStyle='#7d8fa8';x.beginPath();x.moveTo(0,CH*0.5);for(let i=0;i<=8;i++)x.lineTo(i*CW/8,CH*(0.22+R()*0.2));x.lineTo(CW,CH*0.55);x.lineTo(0,CH*0.55);x.fill();
     x.fillStyle='#eef3fb';x.beginPath();x.moveTo(CW*0.3,CH*0.26);x.lineTo(CW*0.36,CH*0.2);x.lineTo(CW*0.42,CH*0.27);x.fill();}},
   {dof:0,d:(x,R)=>{x.fillStyle='#5f9a48';x.beginPath();x.moveTo(0,CH*0.62);for(let i=0;i<=6;i++)x.lineTo(i*CW/6,CH*(0.5+R()*0.08));x.lineTo(CW,CH);x.lineTo(0,CH);x.fill();
     for(let i=0;i<8;i++)tree(x,R,CW*0.55+i*26,CH*0.6,40+R()*20,1);x.fillStyle='#3c6fae';x.beginPath();x.ellipse(CW*0.25,CH*0.66,CW*0.2,CH*0.05,0,0,7);x.fill();}},
   {dof:1.6,d:(x,R)=>{x.fillStyle='#4d8a37';x.fillRect(0,CH*0.86,CW,CH);for(let i=0;i<40;i++){const fx=R()*CW,fy=CH*(0.84+R()*0.16);x.strokeStyle='#3d7a2a';x.lineWidth=2;x.beginPath();x.moveTo(fx,fy+16);x.lineTo(fx,fy);x.stroke();
     blob(x,fx,fy,5+R()*3,['#f2c230','#e8505b','#ffffff','#b45fd6'][i%4]);}}}]}
};
const SCACHE={};
function sceneLayers(id){if(SCACHE[id])return SCACHE[id];const sc=SCN[id];
  return (SCACHE[id]=sc.layers.map((L,i)=>{const c=mk(),x=c.getContext('2d');L.d(x,rng(97+i*31+id.length*7));return c;}));}

/* settings → numbers; the camera's own automation fills the 'auto' dial so exposure comes out right if it can */
function camSolve(sc,st){const o={f:CF[st.f],s:CS[st.s],iso:CI[st.iso]};
  const want=k=>{const ev=sc.ev+Math.log2(o.iso/100)-(st.comp||0); // exposure value the camera must match
    if(k==='s'){const t=o.f*o.f/2**ev;st.s=near(CS,t);o.s=CS[st.s];}
    else if(k==='f'){const n=Math.sqrt(o.s*2**ev);st.f=near(CF,n);o.f=CF[st.f];}
    else if(k==='iso'){const i=100*2**(Math.log2(o.f*o.f/o.s)-sc.ev+(st.comp||0));st.iso=near(CI,i);o.iso=CI[st.iso];}};
  for(const k of st.auto||[])want(k);
  o.err=sc.ev-(Math.log2(o.f*o.f/o.s)-Math.log2(o.iso/100)); // >0 too bright, <0 too dark
  return o;}
function camMetrics(sc,o,st){const m={err:o.err,iso:o.iso,f:o.f,s:o.s};
  m.move=Math.max(0,...sc.layers.map(L=>L.v?Math.hypot(...L.v)*o.s:0));
  m.bg=Math.max(0,...sc.layers.map(L=>L.dof*8/o.f));m.near=m.bg;
  m.shake=st.tri?0:Math.max(0,120*o.s);m.water=sc.id==='selale'?520*o.s:0;m.trail=sc.id==='gece'?270*o.s:0;
  return m;}
/* render the photo into canvas cv; returns luminance histogram (64 bins) */
function camRender(cv,id,st){const sc=SCN[id];sc.id=id;const o=camSolve(sc,st),m=camMetrics(sc,o,st),ls=sceneLayers(id);
  const fr=mk(),x=fr.getContext('2d');
  sc.layers.forEach((L,i)=>{const b=L.dof*8/o.f;
    if(L.v){const t=mk(),tx=t.getContext('2d');blurDraw(tx,ls[i],b);smear(x,t,L.v[0]*o.s,L.v[1]*o.s);}else blurDraw(x,ls[i],b);});
  if(sc.streak)sc.streak(x,o.s,rng(7));
  let out=fr;if(m.shake>0.6){out=mk();smear(out.getContext('2d'),fr,m.shake*0.8,m.shake*0.6);}
  const cx=cv.getContext('2d');cx.drawImage(out,0,0,cv.width,cv.height);
  const img=cx.getImageData(0,0,cv.width,cv.height),d=img.data,g=2**o.err,lut=new Uint8ClampedArray(256);
  for(let v=0;v<256;v++){const lin=(v/255)**2.2*g;lut[v]=255*Math.min(1,lin)**(1/2.2);} // clip in linear light, like a sensor
  const sig=1.1*Math.sqrt(o.iso/100)*(o.err<0?1+(-o.err)*0.15:1),R=rng(1234),H=new Array(64).fill(0);
  for(let p=0;p<d.length;p+=4){const n=(R()+R()+R()-1.5)*sig*1.6,cn=sig>5?(R()-0.5)*sig:0;
    d[p]=lut[d[p]]+n+cn;d[p+1]=lut[d[p+1]]+n;d[p+2]=lut[d[p+2]]+n-cn;
    H[Math.min(63,((d[p]*0.3+d[p+1]*0.59+d[p+2]*0.11)/4)|0)]++;}
  cx.putImageData(img,0,0);return {o,m,H};}

/* the camera UI: photo, readout, meter, histogram and the three dials */
function camUI(s,pre){const sc=SCN[s.scene],st=camState(s);
  const dial=(k,lab,arr,fn)=>{const auto=(st.auto||[]).includes(k),lock=(s.lock||[]).includes(k);
    return `<div class="dial${auto?' auto':''}${lock?' lockd':''}"><label for="cd${pre}${k}">${lab}</label><input type="range" id="cd${pre}${k}" min="0" max="${arr.length-1}" step="1" value="${st[k]}"${auto||lock?' disabled':''}><output id="co${pre}${k}"></output></div>`;};
  return `<figure class="cam"><div class="lcd"><canvas id="cv${pre}" width="${CW}" height="${CH}" aria-label="${esc(sc.name)} fotoğrafı"></canvas><div class="flash" id="fl${pre}"></div>
    <div class="readout" id="ro${pre}"></div></div>
    ${s.meter===false?'':`<div class="meter" aria-hidden="true"><span>−3</span><span>−2</span><span>−1</span><span>0</span><span>+1</span><span>+2</span><span>+3</span><i id="mt${pre}"></i></div>`}
    ${s.hist?`<canvas class="hist" id="hs${pre}" width="256" height="56" aria-label="Histogram"></canvas>`:''}
    <div class="dials">${dial('s','Enstantane',CS)}${dial('f','Diyafram',CF)}${dial('iso','ISO',CI)}</div>
    ${sc.tri?`<button class="toggle tri" id="tr${pre}" aria-pressed="${!!st.tri}">Sehpa</button>`:''}
    ${(st.auto||[]).length?`<p class="note mode">Mod <b>${({s:'A (diyafram öncelikli)',f:'S (enstantane öncelikli)',iso:'Otomatik ISO'})[st.auto[0]]}</b>: “A” yazan ayarı makine seçiyor.</p>`:''}</figure>`;}
function camState(s){const v=s.set||{};const st={f:near(CF,v.f||8),s:near(CS,parseS(v.s||'1/125')),iso:near(CI,v.iso||100),tri:!!v.tri,comp:v.comp||0,
  auto:s.mode==='A'?['s']:s.mode==='S'?['f']:s.mode==='ISO'?['iso']:[]};return st;}
function camBind(s,pre,onChange){const st=camState(s),cv=$('cv'+pre);let last=null,q=0;
  const draw=()=>{q=0;last=camRender(cv,s.scene,st);const o=last.o;
    for(const [k,arr,lab] of [['s',CS,sLab],['f',CF,fLab],['iso',CI,String]]){const el=$('cd'+pre+k);if(el)el.value=st[k];const out=$('co'+pre+k);if(out)out.textContent=lab(arr[st[k]])+((st.auto||[]).includes(k)?' A':'');}
    $('ro'+pre).innerHTML=`<span>${sLab(o.s)}</span><span>${fLab(o.f)}</span><span>ISO ${o.iso}</span>${st.tri?'<span>Sehpa</span>':''}`;
    const mt=$('mt'+pre);if(mt){const e=Math.max(-3.4,Math.min(3.4,o.err));mt.style.left=`calc(${(e+3.5)/7*100}% - 2px)`;mt.classList.toggle('off',Math.abs(o.err)>3.2);}
    const hs=$('hs'+pre);if(hs){const hx=hs.getContext('2d'),mx=Math.max(...last.H.slice(1,63))||1;hx.clearRect(0,0,256,56);hx.fillStyle=getComputedStyle(hs).color;
      last.H.forEach((n,i)=>{const h=Math.min(56,n/mx*52);hx.fillRect(i*4,56-h,4,h);});}
    if(onChange)onChange(last,st);};
  const req=()=>{if(!q)q=requestAnimationFrame(draw);};
  for(const k of ['s','f','iso']){const el=$('cd'+pre+k);if(el)el.addEventListener('input',()=>{st[k]=+el.value;req();});}
  on('tr'+pre,()=>{st.tri=!st.tri;$('tr'+pre).setAttribute('aria-pressed',st.tri);req();});
  draw();return {st,get last(){return last},shoot(){const f=$('fl'+pre);f.classList.remove('go');void f.offsetWidth;f.classList.add('go');if(SOUND&&A()){nz(ac.currentTime+0.005,2500,0.25,0.03,ac.destination);nz(ac.currentTime+0.07,1800,0.2,0.04,ac.destination);}draw();return last;}};}

/* the goals a task can ask for, each with a test and a teacher's note when it fails */
const GOAL={
 exp:{ok:m=>Math.abs(m.err)<=0.7,yes:'Pozlama yerinde.',no:m=>m.err>0?`Fotoğraf yaklaşık ${fmtN(Math.round(m.err*10)/10)} durak fazla parlak: ayrıntılar beyaza gömüldü. Daha az ışık al: enstantaneyi hızlandır, diyaframı kıs ya da ISO’yu düşür.`:`Fotoğraf yaklaşık ${fmtN(Math.round(-m.err*10)/10)} durak fazla karanlık. Daha çok ışık al: enstantaneyi yavaşlat, diyaframı aç (küçük f sayısı) ya da ISO’yu yükselt.`},
 freeze:{ok:m=>m.move<=2.2,yes:'Hareket donmuş, konu keskin.',no:m=>`Konu ${sLab(m.s)} boyunca ${Math.round(m.move)} piksel yol aldı ve iz bıraktı. Hareketi dondurmak için enstantaneyi hızlandır.`},
 silk:{ok:m=>m.water>=30,yes:'Su ipek gibi akıyor.',no:m=>`${sLab(m.s)} çok kısa: damlalar havada donmuş. İpeksi su için enstantaneyi en az 1/15’e kadar yavaşlat.`},
 trail:{ok:m=>m.trail>=150,yes:'Farlar ışık çizgisine dönüştü.',no:m=>`${sLab(m.s)} içinde arabalar ancak ${Math.round(m.trail)} piksel ilerledi. Uzun ışık izleri için birkaç saniyelik pozlama gerekir.`},
 bokeh:{ok:m=>m.bg>=5,yes:'Arka plan eriyip yumuşadı, konu öne çıktı.',no:m=>`f/${m.f} ile arka plan hâlâ fazla net ve dikkat dağıtıyor. Diyaframı aç: f sayısını küçült.`},
 deep:{ok:m=>m.near<=1.65,yes:'Ön plandan dağlara kadar her şey net.',no:m=>`f/${m.f} ile alan derinliği sığ: ${m.f<8?'öndeki çiçekler ve uzaktaki dağlar bulanık':'kenarlar yumuşak'}. Diyaframı kıs (f/8–f/11).`},
 clean:{ok:(m,s)=>m.iso<=(s.isoMax||800),yes:'Gren düşük, görüntü temiz.',no:(m,s)=>`ISO ${m.iso} fazla yüksek, fotoğraf karıncalı. ISO’yu en fazla ${s.isoMax||800} tut; ışığı diyafram ya da enstantaneden kazan.`},
 steady:{ok:m=>m.shake<=2.2,yes:'Titreme yok.',no:m=>`${sLab(m.s)} elde tutulamayacak kadar uzun; elinin titremesi tüm kareyi bulanıklaştırdı. Sehpa kullan ya da en az 1/60 seç.`}};
const camCheck=(s,m)=>(s.goal||[]).map(k=>({k,ok:GOAL[k].ok(m,s),t:GOAL[k].ok(m,s)?GOAL[k].yes:GOAL[k].no(m,s)}));

const camHead=s=>`${s.kicker?`<p class="kicker">${esc(s.kicker)}</p>`:''}<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>`;
Object.assign(R,{
 cam(s){let tries=0,passed=false;
   stage.innerHTML=camHead(s)+camUI(s,'')+`${s.goal?`<ul class="goals" id="gl">${s.goal.map(k=>`<li data-k="${k}">${esc(({exp:'Doğru pozlama',freeze:'Hareketi dondur',silk:'İpeksi su',trail:'Işık izleri',bokeh:'Flu arka plan',deep:'Baştan sona net',clean:'Temiz görüntü (az gren)',steady:'Titremesiz'})[k])}</li>`).join('')}</ul>`:''}<p class="note" id="hn"></p>`;
   const cam=camBind(s,'',()=>{if(!passed)$('gl').querySelectorAll('li').forEach(li=>li.className='');});
   const shoot=()=>{const r=cam.shoot(),res=camCheck(s,r.m),ok=res.every(x=>x.ok);tries++;if(tries===1){cur.tot++;if(ok)cur.ok++;}
     $('gl').querySelectorAll('li').forEach((li,i)=>li.className=res[i].ok?'ok':'no');
     if(ok){if(!passed){passed=true;cur.xp+=20;cur.done++;upd();ding(1);}
       bar({fb:{ok:true,t:pick(['Harika kare!','Tam istediğin gibi!','İşte fotoğraf bu!']),x:res.map(x=>x.t).join(' ')+(s.ex?' '+fmt(s.ex):'')},main:{l:'Devam',on:next}});return;}
     buzz();
     if(tries>=2&&s.hint)$('hn').innerHTML='<b>İpucu:</b> '+fmt(s.hint);
     bar({fb:{ok:false,t:'Bir daha çek',x:res.filter(x=>!x.ok).map(x=>x.t).join(' ')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar çek',on:shoot}});};
   bar({main:{l:'Deklanşöre bas',on:shoot}});},
 camq(s){const {o,a}=shuf(s);
   choice(o,a,s.ex,`<p class="kicker">${esc(s.kicker||'Fotoğrafı oku')}</p><h2>${esc(s.q)}</h2><figure class="cam still"><div class="lcd"><canvas id="cvq" width="${CW}" height="${CH}"></canvas><div class="readout" id="roq"></div></div>${s.hist?'<canvas class="hist" id="hsq" width="256" height="56"></canvas>':''}</figure>`,
     ()=>{const st=camState(s),r=camRender($('cvq'),s.scene,st);$('roq').innerHTML=s.hide?'':`<span>${sLab(r.o.s)}</span><span>${fLab(r.o.f)}</span><span>ISO ${r.o.iso}</span>`;
       const hs=$('hsq');if(hs){const hx=hs.getContext('2d'),mx=Math.max(...r.H.slice(1,63))||1;hx.fillStyle=getComputedStyle(hs).color;r.H.forEach((n,i)=>{const h=Math.min(56,n/mx*52);hx.fillRect(i*4,56-h,4,h);});}});}
});
W.cam={html:s=>camUI(s,'w'),bind:s=>camBind(s,'w')};
HERO.cam={html:()=>`<div class="hcam"><canvas id="cvh" width="${CW}" height="${CH}"></canvas></div>`,bind:()=>camRender($('cvh'),'portre',camState({set:{f:1.8,s:'1/250',iso:100}}))};
