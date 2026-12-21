/* ── camera simulator v2 ───────────────────────────────────────────────────
   A scene is a stack of drawn layers, each at a real distance. The photo is made with
   real optics and exposure:
     · blur of each layer = the circle of confusion for the lens focal length, sensor size,
       f-number and focus distance (thin-lens formula), so f/16 is sharp and a phone's small
       sensor gives almost no background blur;
     · focal length and camera distance set each layer's size (longer lens from farther back
       = bigger background, "compression");
     · shutter time smears moving layers (or the background when panning), hand shake grows
       with focal length and shrinks with stabilisation, a tripod removes it;
     · exposure in linear light (highlights clip), grain grows with ISO;
     · the meter can be fooled: auto modes expose for the scene average (sc.mk) or for a tapped
       layer (L.mk), and exposure compensation shifts it.
   Steps:
     fosh   a brief to shoot: s.scene, s.body ff|apsc|phone, s.mode M|A|S|P, s.ctl controls,
            s.set initial state, s.goal goals, s.sol a solving state (bot: s._auto()).
     fopick a contact sheet: s.shots (states) of one scene, pick the one that fits s.q (answer s.a).
     fodx   one finished photo s.set with a loupe; say what went wrong (choice s.o / s.a).
   W.cam is a free playground (info card), HERO.cam the course art.                          */
const CF=[1.4,1.8,2.8,4,5.6,8,11,16,22],
  CS=[1/4000,1/2000,1/1000,1/500,1/250,1/125,1/60,1/30,1/15,1/8,1/4,1/2,1,2,4,8,15,30],
  CI=[100,200,400,800,1600,3200,6400,12800],FLS=[24,35,50,85,135,200],
  CC=[-3,-8/3,-7/3,-2,-5/3,-4/3,-1,-2/3,-1/3,0,1/3,2/3,1,4/3,5/3,2,7/3,8/3,3];
const BODY={ff:{w:36,nm:'Tam kare'},apsc:{w:23.5,nm:'APS-C'},phone:{w:9.8,nm:'Telefon',N:1.8,fl:26}};
const sLab=t=>t>=1?fmtN(t)+' sn':'1/'+Math.round(1/t),fLab=f=>'f/'+fmtN(f),cLab=v=>{const r=Math.round(v*3);return r===0?'0':(r>0?'+':'−')+(Math.abs(r)%3===0?Math.abs(r)/3:fmtN(Math.round(Math.abs(v)*10)/10));};
const parseS=v=>typeof v==='number'?v:String(v).includes('/')?1/+String(v).split('/')[1]:+v;
const near=(arr,v)=>arr.reduce((b,x,i)=>Math.abs(Math.log2(x/v))<Math.abs(Math.log2(arr[b]/v))?i:b,0);
const nearL=(arr,v)=>arr.reduce((b,x,i)=>Math.abs(x-v)<Math.abs(arr[b]-v)?i:b,0);
const CW=480,CH=320,OX=CW*0.7,OY=CH*0.7;
function rng(seed){let s=seed>>>0||1;return()=>{s^=s<<13;s>>>=0;s^=s>>17;s^=s<<5;s>>>=0;return s/4294967296;};}
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w||CW;c.height=h||CH;return c;};
let FILT=null;
function hasFilter(){if(FILT!==null)return FILT;try{const c=mk(9,1),x=c.getContext('2d');x.filter='blur(2px)';x.fillStyle='#fff';x.fillRect(4,0,1,1);FILT=x.getImageData(1,0,1,1).data[3]>0;}catch(e){FILT=false;}return FILT;}
/* draw src onto ctx blurred like a lens disc of diameter dia px */
function blurDraw(ctx,src,dia){
  if(dia<1.2){ctx.drawImage(src,0,0);return;}
  if(hasFilter()){ctx.filter=`blur(${(dia*0.3).toFixed(2)}px)`;ctx.drawImage(src,0,0);ctx.filter='none';return;}
  const k=Math.max(1.5,dia*0.45),t=mk(Math.ceil(CW/k),Math.ceil(CH/k)),tx=t.getContext('2d');tx.imageSmoothingQuality='high';
  tx.drawImage(src,0,0,t.width,t.height);ctx.imageSmoothingQuality='high';ctx.drawImage(t,0,0,CW,CH);}
/* average copies of a layer along a path: a true time average */
function smear(ctx,src,dx,dy){
  const len=Math.hypot(dx,dy),k=Math.max(1,Math.min(48,Math.ceil(len/1.2)+1));
  if(k===1){ctx.drawImage(src,0,0);return;}
  const t=mk(),tx=t.getContext('2d');tx.globalCompositeOperation='lighter';tx.globalAlpha=1/k;
  for(let i=0;i<k;i++){const u=i/(k-1)-0.5;tx.drawImage(src,dx*u,dy*u);}
  ctx.drawImage(t,0,0);}

/* painting helpers (world = the 480×320 frame plus a margin of half a frame on each side) */
const X0=-OX,X1=CW+OX,Y0=-OY,Y1=CH+OY;
function sky(x,top,bot,h){const g=x.createLinearGradient(0,Y0,0,h);g.addColorStop(0,top);g.addColorStop(1,bot);x.fillStyle=g;x.fillRect(X0,Y0,X1-X0,h-Y0);}
function blob(x,cx,cy,r,col){x.fillStyle=col;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();}
function leaf(x,R,cx,cy,s,col){x.fillStyle=col;x.beginPath();const a=R()*7;x.ellipse(cx,cy,s,s*0.45,a,0,7);x.fill();x.strokeStyle='rgba(0,0,0,.18)';x.lineWidth=0.8;x.beginPath();x.moveTo(cx-Math.cos(a)*s,cy-Math.sin(a)*s);x.lineTo(cx+Math.cos(a)*s,cy+Math.sin(a)*s);x.stroke();}
function tree(x,R,cx,base,h,dark){x.fillStyle=dark?'#3b2a1c':'#5a3d26';x.fillRect(cx-h*0.04,base-h*0.45,h*0.08,h*0.45);
  const cols=dark?['#244d2a','#2c5a31','#1d4224','#356a3a']:['#3f8a3a','#4f9c43','#357a33','#62a94e'];
  for(let i=0;i<Math.round(h*0.9);i++){const a=R()*7,r=R();leaf(x,R,cx+Math.cos(a)*r*h*0.32,base-h*0.66+Math.sin(a)*r*h*0.3,2+h*0.03,cols[i%4]);}}
function ground(x,y,c1,c2){const g=x.createLinearGradient(0,y,0,Y1);g.addColorStop(0,c1);g.addColorStop(1,c2);x.fillStyle=g;x.fillRect(X0,y,X1-X0,Y1-y);}
/* head-and-shoulders person, centre cx, chin at cy, scale k (1 = face 64 px tall) */
function bust(x,cx,cy,k,o){o=o||{};const sk=o.skin||'#e2ad88',hr=o.hair||'#3a2416';
  x.fillStyle=o.shirt||'#2f4f8f';x.beginPath();x.ellipse(cx,cy+120*k,118*k,92*k,0,Math.PI,0);x.lineTo(cx+118*k,Y1);x.lineTo(cx-118*k,Y1);x.fill();
  x.fillStyle=o.shirt2||'#26437a';x.beginPath();x.moveTo(cx-26*k,cy+34*k);x.lineTo(cx,cy+70*k);x.lineTo(cx+26*k,cy+34*k);x.fill();
  x.fillStyle=sk;x.fillRect(cx-17*k,cy-8*k,34*k,44*k);
  x.fillStyle=hr;x.beginPath();x.ellipse(cx,cy-52*k,50*k,58*k,0,0,7);x.fill();
  if(o.long){x.beginPath();x.moveTo(cx-50*k,cy-50*k);x.quadraticCurveTo(cx-66*k,cy+40*k,cx-40*k,cy+70*k);x.lineTo(cx+40*k,cy+70*k);x.quadraticCurveTo(cx+66*k,cy+40*k,cx+50*k,cy-50*k);x.fill();}
  x.fillStyle=sk;x.beginPath();x.ellipse(cx,cy-38*k,38*k,48*k,0,0,7);x.fill();
  x.fillStyle=hr;x.beginPath();x.ellipse(cx-8*k,cy-80*k,44*k,20*k,-0.25,0,7);x.fill();
  if(o.strands){const R=rng(5);x.strokeStyle=hr;x.lineWidth=1.1*Math.max(0.8,k);x.lineCap='round';
    x.globalAlpha=0.7;for(let i=0;i<22;i++){const a=-Math.PI*(0.12+R()*0.76),r0=50*k,r1=r0+(5+R()*13)*k,bx=cx+Math.cos(a)*r0*0.95,by=cy-52*k+Math.sin(a)*r0*1.1;
      x.beginPath();x.moveTo(bx,by);x.quadraticCurveTo(cx+Math.cos(a+0.2)*r1*0.9,cy-52*k+Math.sin(a+0.2)*r1,cx+Math.cos(a+0.1)*r1,cy-52*k+Math.sin(a+0.1)*r1*1.15);x.stroke();}x.globalAlpha=1;}
  blob(x,cx-14*k,cy-40*k,3.6*k,'#2a1a10');blob(x,cx+14*k,cy-40*k,3.6*k,'#2a1a10');
  blob(x,cx-13*k,cy-41.5*k,1.1*k,'#fff');blob(x,cx+15*k,cy-41.5*k,1.1*k,'#fff');
  x.strokeStyle='#5a3424';x.lineWidth=2.2*k;x.lineCap='round';x.beginPath();x.moveTo(cx-21*k,cy-50*k);x.lineTo(cx-8*k,cy-52*k);x.moveTo(cx+8*k,cy-52*k);x.lineTo(cx+21*k,cy-50*k);x.stroke();
  x.strokeStyle='rgba(120,60,40,.5)';x.lineWidth=2*k;x.beginPath();x.moveTo(cx,cy-36*k);x.lineTo(cx-3*k,cy-22*k);x.lineTo(cx+2*k,cy-20*k);x.stroke();
  x.strokeStyle='#a5503e';x.lineWidth=3*k;x.beginPath();x.arc(cx,cy-18*k,10*k,0.35,2.8);x.stroke();
  if(o.glasses){x.strokeStyle='#1d1d1d';x.lineWidth=2*k;x.strokeRect(cx-27*k,cy-48*k,22*k,15*k);x.strokeRect(cx+5*k,cy-48*k,22*k,15*k);x.beginPath();x.moveTo(cx-5*k,cy-43*k);x.lineTo(cx+5*k,cy-43*k);x.stroke();}}
/* standing or walking full figure, feet at (cx,base), height h */
function figure(x,cx,base,h,o){o=o||{};const sh=o.shirt||'#3a4a6a',lg=o.legs||'#2b2b38',sw=o.step||0;x.lineCap='round';
  const hip=[cx,base-h*0.47],nk=[cx,base-h*0.8];
  x.strokeStyle=lg;x.lineWidth=h*0.075;for(const d of [sw,-sw]){x.beginPath();x.moveTo(...hip);x.lineTo(cx+d*h*0.1,base-h*0.24);x.lineTo(cx+d*h*0.18,base);x.stroke();}
  x.strokeStyle=sh;x.lineWidth=h*0.16;x.beginPath();x.moveTo(...hip);x.lineTo(...nk);x.stroke();
  x.strokeStyle=o.skin||'#d9a27c';x.lineWidth=h*0.05;for(const d of [sw,-sw]){x.beginPath();x.moveTo(nk[0],nk[1]+h*0.03);x.lineTo(cx-d*h*0.12,base-h*0.5);x.stroke();}
  blob(x,cx,base-h*0.89,h*0.075,o.skin||'#d9a27c');x.fillStyle=o.hat||o.hair||'#2a1a12';x.beginPath();x.arc(cx,base-h*0.9,h*0.075,Math.PI,0);x.fill();
  if(o.hat){x.fillRect(cx-h*0.1,base-h*0.905,h*0.2,h*0.02);x.fillRect(cx-h*0.06,base-h*0.99,h*0.12,h*0.09);}}
function runner(x,cx,base,h,shirt){const hd=h*0.11;x.lineCap='round';x.strokeStyle='#2b2b38';x.lineWidth=h*0.075;
  const hip=[cx,base-h*0.47],sh=[cx+h*0.06,base-h*0.78];
  const leg=(a,b)=>{x.beginPath();x.moveTo(...hip);x.lineTo(hip[0]+a*h,base-h*0.24);x.lineTo(hip[0]+b*h,base);x.stroke();};leg(0.2,0.12);leg(-0.12,-0.3);
  x.strokeStyle='#e7b48f';x.lineWidth=h*0.055;const arm=(a,b)=>{x.beginPath();x.moveTo(...sh);x.lineTo(sh[0]+a*h,sh[1]+h*0.16);x.lineTo(sh[0]+b*h,sh[1]+h*0.05);x.stroke();};arm(-0.16,-0.24);arm(0.14,0.25);
  x.strokeStyle=shirt;x.lineWidth=h*0.15;x.beginPath();x.moveTo(...hip);x.lineTo(...sh);x.stroke();
  x.fillStyle='#fff';x.font=`900 ${h*0.07}px sans-serif`;x.textAlign='center';x.fillText('27',hip[0]+h*0.03,base-h*0.6);
  blob(x,sh[0]+h*0.03,sh[1]-hd*1.25,hd,'#e7b48f');x.fillStyle='#3a2416';x.beginPath();x.arc(sh[0]+h*0.02,sh[1]-hd*1.45,hd*0.95,Math.PI,0);x.fill();}
function bldg(x,R,bx,top,w,base,c,win){x.fillStyle=c;x.fillRect(bx,top,w,base-top);for(let wy=top+10;wy<base-14;wy+=18)for(let wx=bx+7;wx<bx+w-10;wx+=15){x.fillStyle=win||'#3d4b5c';x.fillRect(wx,wy,7,10);}
  x.fillStyle='rgba(0,0,0,.18)';x.fillRect(bx,top,w,4);}

/* scenes. ev: light on the subject (EV at ISO 100). p0: subject distance at 50 mm. hy: horizon row.
   layer: {id, nm (Turkish name, accusative in nma), z: metres behind the subject (−: in front; gap:true → s.gap),
   d: draw(ctx,R), v: speed m/s (subject motion), ppm: px per metre at the reference, mk: meter bias here,
   pts: [[x,y,r,col]] bright points that turn into bokeh discs} */
const SCN={
 kafe:{name:'Kafede arkadaşın',ev:7,p0:1.5,hy:150,mk:0,layers:[
   {id:'duvar',nm:'arka plan',nma:'arka planı',z:4,d:(x,R)=>{x.fillStyle='#5b3d30';x.fillRect(X0,Y0,X1-X0,Y1-Y0);
     for(let i=0;i<14;i++){x.fillStyle=i%2?'#664536':'#523629';x.fillRect(X0+i*70,Y0,70,Y1-Y0);}
     x.fillStyle='#cfe3f2';x.fillRect(330,20,170,150);x.strokeStyle='#2b1d16';x.lineWidth=8;x.strokeRect(330,20,170,150);x.beginPath();x.moveTo(415,20);x.lineTo(415,170);x.stroke();
     for(const sy of [70,130]){x.fillStyle='#3b2618';x.fillRect(-60,sy,300,8);for(let bx=-50;bx<230;bx+=16+R()*10){x.fillStyle=['#2f6b3c','#8a2c22','#c7a24a','#e7e2d6'][(R()*4)|0];const bh=18+R()*22;x.fillRect(bx,sy-bh,9,bh);}}},
     pts:(()=>{const a=[];for(let i=0;i<22;i++){const t=i/21;a.push([-80+t*640,8+Math.sin(t*9)*10+t*14,2.2,'#ffd88a']);}return a;})(),mk:0.3},
   {id:'kisi',nm:'arkadaşın',nma:'arkadaşına',z:0,d:x=>bust(x,250,178,0.95,{shirt:'#7a3b5e',shirt2:'#64304d',hair:'#2a1a10',long:true,strands:true}),mk:0},
   {id:'bardak',nm:'öndeki fincan',nma:'fincana',z:-0.9,d:x=>{x.fillStyle='#8a5a3a';x.fillRect(X0,262,X1-X0,Y1-262);x.fillStyle='#6f4630';x.fillRect(X0,262,X1-X0,5);
     x.fillStyle='#f4efe6';x.beginPath();x.ellipse(96,300,70,14,0,0,7);x.fill();x.fillStyle='#ffffff';x.beginPath();x.moveTo(52,232);x.lineTo(140,232);x.lineTo(130,292);x.quadraticCurveTo(96,304,62,292);x.closePath();x.fill();
     x.strokeStyle='#ffffff';x.lineWidth=9;x.beginPath();x.arc(146,258,15,-1.2,1.3);x.stroke();x.fillStyle='#4a2c1a';x.beginPath();x.ellipse(96,234,42,8,0,0,7);x.fill();
     x.fillStyle='#c79a6a';x.beginPath();x.ellipse(98,233,20,4,0.2,0,7);x.fill();x.fillStyle='#2f6b3c';x.font='900 18px sans-serif';x.textAlign='center';x.fillText('KAFE',96,272);},mk:0.6}]},
 kafes:{name:'Tel örgünün ardında papağan',ev:12,p0:4,f0:135,hy:160,mk:0,layers:[
   {id:'yaprak',nm:'arkadaki yapraklar',nma:'yapraklara',z:4,d:(x,R)=>{x.fillStyle='#24461f';x.fillRect(X0,Y0,X1-X0,Y1-Y0);
     for(let i=0;i<900;i++)leaf(x,R,X0+R()*(X1-X0),Y0+R()*(Y1-Y0),5+R()*9,['#2d5a26','#3f7a33','#5a9a40','#1f4a1f','#78b04a'][i%5]);},
     pts:(()=>{const R=rng(31),a=[];for(let i=0;i<30;i++)a.push([R()*CW,R()*CH*0.8,1.6,['#fff6c8','#ffffff'][i%2]]);return a;})(),mk:0.2},
   {id:'papagan',nm:'papağan',nma:'papağana',z:0,d:x=>{x.strokeStyle='#5a3d26';x.lineWidth=14;x.lineCap='round';x.beginPath();x.moveTo(X0,262);x.quadraticCurveTo(240,236,X1,250);x.stroke();
     const cx=240,cy=150;x.fillStyle='#1e8a3a';x.beginPath();x.moveTo(cx-20,cy+80);x.lineTo(cx-6,cy+190);x.lineTo(cx+12,cy+80);x.fill();
     x.fillStyle='#d8342a';x.beginPath();x.ellipse(cx,cy+40,44,72,0.08,0,7);x.fill();x.fillStyle='#2c6fd1';x.beginPath();x.ellipse(cx+22,cy+52,26,60,0.25,0,7);x.fill();
     x.fillStyle='#f2c230';x.beginPath();x.ellipse(cx+24,cy+30,16,30,0.25,0,7);x.fill();
     x.fillStyle='#e4402f';x.beginPath();x.arc(cx-6,cy-30,36,0,7);x.fill();x.fillStyle='#f4efe6';x.beginPath();x.ellipse(cx-22,cy-30,14,18,0,0,7);x.fill();
     blob(x,cx-22,cy-32,6,'#151515');blob(x,cx-24,cy-34,1.8,'#fff');x.fillStyle='#2a2a2a';x.beginPath();x.moveTo(cx-40,cy-22);x.quadraticCurveTo(cx-64,cy-12,cx-48,cy+10);x.quadraticCurveTo(cx-46,cy-6,cx-30,cy-8);x.fill();
     x.fillStyle='#d9d4c0';x.beginPath();x.moveTo(cx-40,cy-24);x.quadraticCurveTo(cx-66,cy-18,cx-56,cy+6);x.quadraticCurveTo(cx-54,cy-12,cx-36,cy-10);x.fill();
     x.strokeStyle='#555';x.lineWidth=5;for(const fx of [-14,14]){x.beginPath();x.moveTo(cx+fx,cy+104);x.lineTo(cx+fx,cy+96+20);x.stroke();}},mk:0},
   {id:'tel',nm:'tel örgü',nma:'tel örgüye',z:-3.7,d:x=>{x.strokeStyle='#b9bcc0';x.lineWidth=2.2;const g=34;
     for(let i=-30;i<40;i++){x.beginPath();x.moveTo(X0+i*g,Y0);x.lineTo(X0+i*g+(Y1-Y0),Y1);x.stroke();x.beginPath();x.moveTo(X0+i*g,Y0);x.lineTo(X0+i*g-(Y1-Y0),Y1);x.stroke();}},mk:0}]},
 kosu:{name:'Parkta koşucu',ev:15,p0:9,hy:178,mk:0,layers:[
   {id:'park',nm:'arka plandaki park',nma:'parka',z:18,d:(x,R)=>{sky(x,'#4f8fdc','#cfe6ff',178);for(let i=0;i<31;i++)tree(x,R,X0+i*38+R()*20,182,60+R()*45);ground(x,176,'#7fb85a','#6aa64a');},mk:0},
   {id:'yol',nm:'yol',nma:'yola',z:0,d:x=>{x.fillStyle='#d9c39a';x.beginPath();x.moveTo(X0,236);x.lineTo(X1,226);x.lineTo(X1,300);x.lineTo(X0,306);x.fill();
     x.strokeStyle='#c4ad83';x.lineWidth=2;for(let i=0;i<30;i++){x.beginPath();x.moveTo(X0+i*36,240);x.lineTo(X0+i*36+8,300);x.stroke();}},mk:0},
   {id:'kosucu',nm:'koşucu',nma:'koşucuya',z:0,v:5,ppm:95,d:x=>runner(x,240,290,168,'#e0342b'),mk:0}]},
 selale:{name:'Ormanda şelale',ev:10,p0:12,hy:120,mk:0,water:520,layers:[
   {id:'orman',nm:'orman',nma:'ormana',z:20,d:(x,R)=>{sky(x,'#9fb3ad','#c9d6cf',110);for(let i=0;i<23;i++)tree(x,R,X0+i*52+R()*20,140,90+R()*50,1);x.fillStyle='#2e3a33';x.fillRect(X0,124,X1-X0,Y1-124);},mk:0},
   {id:'kaya',nm:'kayalar',nma:'kayalara',z:0,d:(x,R)=>{const rk=(cx,cy,rx,ry,c)=>{x.fillStyle=c;x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,7);x.fill();};
     for(let i=0;i<11;i++){rk(86+R()*40-20,CH*(0.22+i*0.08),80+R()*30,32,['#4a4f4a','#5b605a','#3e5a3a'][i%3]);rk(CW-86+R()*40-20,CH*(0.22+i*0.08),80+R()*30,32,['#4a4f4a','#5b605a','#3e5a3a'][i%3]);}
     x.fillStyle='#35505a';x.fillRect(X0,268,X1-X0,Y1-268);rk(240,276,96,14,'#8fb0b8');},mk:0}],
   streak:(x,t,R)=>{x.lineCap='round';for(let i=0;i<260;i++){const sx=200+R()*80,sy=70+R()*200,len=Math.max(1.5,Math.min(CH,520*t));
     x.globalAlpha=Math.max(0.12,Math.min(0.9,5/len));x.strokeStyle='#f4fbff';x.lineWidth=1.6+R()*1.6;x.beginPath();x.moveTo(sx,sy-len/2);x.lineTo(sx+R()*2-1,sy+len/2);x.stroke();}x.globalAlpha=1;}},
 muze:{name:'Müzede heykel',ev:6,p0:4,hy:200,mk:0,layers:[
   {id:'salon',nm:'salon',nma:'salona',z:8,d:(x,R)=>{x.fillStyle='#3c342c';x.fillRect(X0,Y0,X1-X0,Y1-Y0);for(let i=0;i<10;i++){const cx=X0+40+i*110;x.fillStyle='#5c5247';x.fillRect(cx,0,34,250);x.fillStyle='#6d6255';x.fillRect(cx-8,0,50,16);x.fillRect(cx-8,236,50,14);}
     x.fillStyle='#2b2620';x.fillRect(X0,250,X1-X0,Y1-250);for(let i=0;i<5;i++){const g=x.createRadialGradient(X0+100+i*230,30,2,X0+100+i*230,30,60);g.addColorStop(0,'rgba(255,226,170,.9)');g.addColorStop(1,'rgba(255,226,170,0)');x.fillStyle=g;x.fillRect(X0+40+i*230,-30,120,120);}},mk:0.4},
   {id:'heykel',nm:'heykel',nma:'heykele',z:0,d:x=>{x.fillStyle='#8a8074';x.fillRect(190,236,100,70);x.fillStyle='#9d9387';x.fillRect(184,230,112,10);
     x.fillStyle='#d8d0c2';x.beginPath();x.ellipse(240,74,26,32,0,0,7);x.fill();x.fillRect(228,100,24,20);x.beginPath();x.moveTo(196,120);x.lineTo(284,120);x.lineTo(270,232);x.lineTo(210,232);x.fill();
     x.strokeStyle='#b9b0a2';x.lineWidth=2;for(let i=0;i<7;i++){x.beginPath();x.moveTo(212+i*10,140);x.lineTo(216+i*9,228);x.stroke();}
     x.fillStyle='#b9b0a2';blob(x,230,72,3,'#a69d8f');blob(x,250,72,3,'#a69d8f');x.fillRect(236,84,8,3);
     x.fillStyle='#2a2620';x.font='700 11px sans-serif';x.textAlign='center';x.fillText('M.Ö. 2. YÜZYIL',240,276);},mk:-0.2}]},
 meydan:{name:'Bulvarda kalabalık',ev:14,p0:16,hy:200,mk:0,layers:[
   {id:'bina',nm:'binalar',nma:'binalara',z:30,d:(x,R)=>{sky(x,'#8fb6e0','#e3eef8',120);for(let i=0;i<14;i++){const w=70+R()*40,h=110+R()*80;bldg(x,R,X0+i*82,236-h,w,236,['#c9b79a','#d8c8aa','#b9a585','#cdb391'][i%4],'#5a6a7c');}},mk:0},
   {id:'yol',nm:'kaldırım',nma:'kaldırıma',z:0,d:(x,R)=>{ground(x,236,'#b6ab9a','#9c917f');x.strokeStyle='#8e8473';x.lineWidth=1.5;for(let i=0;i<40;i++){x.beginPath();x.moveTo(X0+i*30,236);x.lineTo(X0+i*30-60,Y1);x.stroke();}
     figure(x,348,286,92,{shirt:'#3d3d3d',hat:'#2a2a2a'});x.fillStyle='#5a3d26';x.fillRect(316,268,28,18);figure(x,316,286,60,{shirt:'#6b4b2a',legs:'#3a2a1a'});},mk:0}],
   walkers:[[60,270,96,-1.3,'#2f4f8f'],[150,282,100,1.5,'#8a2c22'],[210,262,88,1.2,'#3a5a3a'],[420,276,96,-1.4,'#6a4a7a'],[470,290,104,1.6,'#a0602a'],[20,296,108,1.4,'#444'],[260,300,110,-1.5,'#7a3b3b']],wppm:58},
 kar:{name:'Karda siyah köpek',ev:16,p0:6,hy:150,mk:-1.7,layers:[
   {id:'tepe',nm:'karlı tepeler',nma:'tepelere',z:60,d:(x,R)=>{sky(x,'#9ec4ea','#eef5fc',185);x.fillStyle='#f3f6fa';x.beginPath();x.moveTo(X0,170);for(let i=0;i<=12;i++)x.lineTo(X0+i*(X1-X0)/12,120+R()*40);x.lineTo(X1,180);x.lineTo(X1,Y1);x.lineTo(X0,Y1);x.fill();
     for(let i=0;i<12;i++){const tx=X0+R()*(X1-X0);x.fillStyle='#4d5d52';x.beginPath();x.moveTo(tx,150);x.lineTo(tx-9,176);x.lineTo(tx+9,176);x.fill();}},mk:-1.9},
   {id:'kar',nm:'kar',nma:'kara',z:0,d:x=>{ground(x,190,'#f7f9fc','#e8eef6');x.fillStyle='rgba(150,170,200,.25)';for(let i=0;i<12;i++){x.beginPath();x.ellipse(X0+i*90,240+(i%3)*20,60,6,0,0,7);x.fill();}},mk:-2},
   {id:'kopek',nm:'köpek',nma:'köpeğe',z:0,d:x=>{const cx=240,cy=232;x.fillStyle='#16130f';x.beginPath();x.ellipse(cx,cy,64,26,0,0,7);x.fill();x.strokeStyle='#16130f';x.lineWidth=13;x.lineCap='round';
     for(const [a,b] of [[-44,-50],[-28,-22],[30,28],[46,54]]){x.beginPath();x.moveTo(cx+a,cy+12);x.lineTo(cx+b,cy+50);x.stroke();}
     x.beginPath();x.moveTo(cx-60,cy-8);x.quadraticCurveTo(cx-90,cy-30,cx-84,cy-52);x.stroke();blob(x,cx+72,cy-22,24,'#16130f');x.beginPath();x.ellipse(cx+94,cy-16,16,10,0.2,0,7);x.fill();
     x.fillStyle='#0c0a08';x.beginPath();x.ellipse(cx+62,cy-36,9,17,-0.5,0,7);x.fill();blob(x,cx+80,cy-28,3,'#6b5a3a');blob(x,cx+106,cy-18,4,'#000');
     x.fillStyle='#c8322a';x.fillRect(cx+52,cy-12,8,20);x.fillStyle='rgba(255,255,255,.12)';x.beginPath();x.ellipse(cx-10,cy-14,40,6,0,0,7);x.fill();},mk:2.1}]},
 ters:{name:'Gün batımında portre',ev:10,p0:1.1,f0:26,hy:190,mk:-2.2,layers:[
   {id:'gok',nm:'gökyüzü',nma:'gökyüzüne',z:400,d:(x,R)=>{sky(x,'#f6b25a','#fde7b0',200);const g=x.createRadialGradient(330,150,4,330,150,90);g.addColorStop(0,'#fffef5');g.addColorStop(0.25,'#fff3c4');g.addColorStop(1,'rgba(255,220,150,0)');x.fillStyle=g;x.fillRect(200,40,260,240);
     x.fillStyle='#e0a070';x.fillRect(X0,196,X1-X0,10);x.fillStyle='#7a5a7a';x.fillRect(X0,204,X1-X0,Y1-204);x.fillStyle='#ffe9b0';for(let i=0;i<30;i++)x.fillRect(X0+R()*(X1-X0),208+R()*20,20+R()*30,1.5);},mk:-3.6},
   {id:'kisi',nm:'arkadaşın',nma:'arkadaşına',z:0,d:x=>{bust(x,190,196,1,{shirt:'#2a3240',shirt2:'#1f2630',skin:'#b4825f',hair:'#24160c',long:true,strands:true});},mk:0}]},
 gece:{name:'Gece trafiği',ev:5,p0:20,hy:200,mk:0,layers:[
   {id:'sehir',nm:'binalar',nma:'binalara',z:40,d:(x,R)=>{sky(x,'#0b1430','#25305a',198);for(let i=0;i<20;i++){const w=40+R()*30,h=80+R()*140,bx=X0+i*60+R()*10;x.fillStyle=['#161b2c','#1c2236','#12172a'][i%3];x.fillRect(bx,198-h,w,h);
     for(let wy=198-h+8;wy<192;wy+=12)for(let wx=bx+5;wx<bx+w-6;wx+=10)if(R()<0.45){x.fillStyle=R()<0.7?'#ffd27a':'#bfe0ff';x.fillRect(wx,wy,5,6);}}},mk:-1},
   {id:'yol',nm:'yol',nma:'yola',z:0,d:x=>{x.fillStyle='#1b1d24';x.fillRect(X0,198,X1-X0,Y1-198);x.fillStyle='#d9d4c0';for(let i=0;i<22;i++)x.fillRect(X0+i*52,252,26,3);
     for(const lx of [72,264,440]){x.fillStyle='#2a2d36';x.fillRect(lx,96,4,106);const g=x.createRadialGradient(lx+2,96,1,lx+2,96,26);g.addColorStop(0,'#fff1c4');g.addColorStop(1,'rgba(255,200,120,0)');x.fillStyle=g;x.fillRect(lx-26,70,56,56);}},mk:0}],
   streak:(x,t,R)=>{x.lineCap='round';x.globalCompositeOperation='lighter';
     const lane=(y,v,c,n)=>{for(let i=0;i<n;i++){const sx=R()*CW*1.4-CW*0.2,len=Math.max(0.5,Math.abs(v)*t);
       for(const dy of [0,7])for(const [lw,al] of [[9,0.22],[3,0.95]]){x.strokeStyle=c;x.lineWidth=lw;x.globalAlpha=al;x.beginPath();x.moveTo(sx-len/2,y+dy);x.lineTo(sx+len/2+0.01,y+dy);x.stroke();}}};
     lane(275,-280,'#fffbe8',4);lane(230,260,'#ff3a2a',4);x.globalAlpha=1;x.globalCompositeOperation='source-over';}},
 portre:{name:'Parkta portre',ev:12,p0:1.3,hy:160,mk:0,layers:[
   {id:'cali',nm:'arkadaki çalılar',nma:'çalılara',z:6,gap:true,d:(x,R)=>{x.fillStyle='#2a4a22';x.fillRect(X0,Y0,X1-X0,Y1-Y0);
     for(let i=0;i<1400;i++)leaf(x,R,X0+R()*(X1-X0),Y0+R()*(Y1-Y0),4+R()*7,['#2d5a26','#3f7a33','#5a9a40','#1f4a1f','#88b850','#4a7a2a'][i%6]);
     x.fillStyle='#6a5a3c';x.fillRect(372,Y0,10,Y1-Y0);x.fillStyle='#7a6848';x.fillRect(60,Y0,7,Y1-Y0);},
     pts:(()=>{const R=rng(77),a=[];for(let i=0;i<34;i++)a.push([R()*CW,R()*CH*0.85,1.6+R(),['#fff6c8','#ffe49a','#ffffff'][i%3]]);return a;})(),mk:0},
   {id:'kisi',nm:'yüz',nma:'yüze',z:0,d:x=>bust(x,220,196,1,{shirt:'#d9d2c4',shirt2:'#c2b9a8',hair:'#5a3420',long:true,strands:true}),mk:0}]},
 kule:{name:'Tepede portre, arkada kule',ev:14,p0:1.3,hy:200,mk:0,layers:[
   {id:'kule',nm:'kule',nma:'kuleye',z:400,d:(x,R)=>{sky(x,'#6fa6e2','#dbeaff',210);x.fillStyle='#93a7bd';x.beginPath();x.moveTo(X0,214);for(let i=0;i<=10;i++)x.lineTo(X0+i*(X1-X0)/10,196+R()*18);x.lineTo(X1,Y1);x.lineTo(X0,Y1);x.fill();
     for(let i=0;i<44;i++){const bx=X0+i*27,h=8+R()*14;x.fillStyle=['#c9b6a0','#b8a28a','#d9c9b4'][i%3];x.fillRect(bx,212-h,22,h+20);}
     const tx=318;x.fillStyle='#b9a68c';x.fillRect(tx-12,124,24,90);x.fillStyle='#a38f75';x.fillRect(tx-15,150,30,4);x.fillRect(tx-15,180,30,4);x.fillStyle='#8a6248';x.beginPath();x.moveTo(tx-15,126);x.lineTo(tx,96);x.lineTo(tx+15,126);x.fill();
     x.fillStyle='#5a6a7c';for(let i=0;i<3;i++)x.fillRect(tx-6+i*5,132,3,8);},mk:0},
   {id:'tepe',nm:'tepe',nma:'tepeye',z:0,d:x=>{ground(x,262,'#7a9a4a','#5f7f38');},mk:0},
   {id:'kisi',nm:'yüz',nma:'yüze',z:0,d:x=>bust(x,170,206,0.95,{shirt:'#c0392b',shirt2:'#a5301f',hair:'#2a1a10'}),mk:0}]}
};
const SCACHE={};
function sceneLayers(id){if(SCACHE[id])return SCACHE[id];const sc=SCN[id];const ks=Object.keys(SCACHE);if(ks.length>=2)delete SCACHE[ks[0]];
  return (SCACHE[id]=sc.layers.map((L,i)=>{const c=mk(CW+2*OX,CH+2*OY),x=c.getContext('2d');x.translate(OX,OY);L.d(x,rng(97+i*31+id.length*7));return c;}));}

/* camera state: dial indices plus switches; s.set gives real values */
function camState(s){const v=s.set||{},b=BODY[s.body||'ff'];
  return {body:s.body||'ff',f:near(CF,b.N||v.f||5.6),s:near(CS,parseS(v.s||'1/125')),iso:near(CI,v.iso||100),fl:nearL(FLS,b.fl||v.fl||50),
    p:v.p||null,gap:v.gap??null,comp:nearL(CC,v.comp||0),fo:v.fo||null,mt:v.mt||null,tri:!!v.tri,stab:!!v.stab,pan:!!v.pan,nd:!!v.nd,pm:!!v.pm,fd:v.fd??null,nz:v.nz??null,shk:v.shk??null,fill:v.fill||0,
    mode:s.mode||'M',frame:s.frame!==false,ev:s.ev??null};}
/* the camera's automation (meter) fills what the mode leaves to it */
function camSolve(sc,st,s){const b=BODY[st.body],o={N:b.N||CF[st.f],t:CS[st.s],iso:CI[st.iso],fl:b.fl||FLS[st.fl],comp:CC[st.comp]};
  o.p=st.p||sc.p0*o.fl/(sc.f0||50);
  const lay=st.mt?sc.layers.find(L=>L.id===st.mt):null,bias=lay?(lay.mk||0):(sc.mk||0);o.bias=bias;
  const scev=(st.ev??sc.ev)-(st.nd?10:0),target=scev-bias-o.comp; // EV the camera aims for
  const fit=()=>Math.log2(o.N*o.N/o.t)-Math.log2(o.iso/100);
  if(st.mode==='A'){o.t=CS[near(CS,o.N*o.N/2**(target+Math.log2(o.iso/100)))];}
  else if(st.mode==='S'){o.N=CF[near(CF,Math.sqrt(o.t*2**(target+Math.log2(o.iso/100))))];}
  else if(st.mode==='ISO'){o.iso=CI[near(CI,100*2**(Math.log2(o.N*o.N/o.t)-target))];}
  else if(st.mode==='P'){const slow=st.tri?1:1/15;o.iso=100;o.t=o.N*o.N/2**target;
    if(o.t>1/60){o.t=1/60;o.iso=100*2**(Math.log2(o.N*o.N/o.t)-target);if(o.iso>1600){o.iso=1600;o.t=Math.min(slow,o.N*o.N/2**(target+4));if(o.t>=slow)o.iso=Math.min(3200,100*2**(Math.log2(o.N*o.N/o.t)-target));}}
    o.t=CS[near(CS,Math.max(1/4000,o.t))];o.iso=CI[near(CI,Math.max(100,Math.min(3200,o.iso)))];}
  o.err=scev-fit();return o;}
const layZ=(L,st,s)=>L.gap&&st.gap!=null?st.gap:L.z;
/* lens disc diameter in px for an object d metres away when focused at fd metres */
function blurPx(o,st,fd,d){const w=BODY[st.body].w,fm=o.fl*w/36,sF=fd*1000,dd=d*1000;if(sF<=fm*1.01)return 0;return fm*fm/(o.N*(sF-fm))*Math.abs(dd-sF)/dd*CW/w;}
function camMetrics(sc,o,st){const fo=st.fo?sc.layers.find(L=>L.id===st.fo):sc.layers.find(L=>L.z===0&&L.v)||sc.layers.find(L=>L.z===0);
  const fd=st.fd!=null?st.fd:o.p+layZ(fo,st);o.fd=fd;const m={err:o.err,iso:o.iso,N:o.N,t:o.t,fl:o.fl,fo:fo.id,bl:{},mv:{},sc:{}};
  const subj=sc.layers.find(L=>L.v);const subjPx=subj?subj.v*subj.ppm*(o.fl/(sc.f0||50))*(sc.p0/o.p)*o.t:0;
  sc.layers.forEach(L=>{const z=layZ(L,st),d=Math.max(0.2,o.p+z);m.sc[L.id]=(o.fl/(sc.f0||50))*(sc.p0+L.z)/d;m.bl[L.id]=blurPx(o,st,fd,d);
    m.mv[L.id]=st.pan?(L===subj?subjPx*0.04:subjPx):(L.v?L.v*L.ppm*m.sc[L.id]*o.t:0);});
  m.move=subj?m.mv[subj.id]:0;m.mvm=subj?(st.pan?subj.v*o.t*0.04:subj.v*o.t):0;m.bgmv=subj&&st.pan?subjPx:0;
  m.shake=st.tri?0:Math.max(0,120*o.t*(o.fl/50)/(st.stab?16:st.body==='phone'?4:1))*(st.pan?0.3:1);if(st.shk!=null)m.shake=st.shk;
  m.water=sc.water?sc.water*o.t:0;m.trail=sc.streak&&!sc.water?270*o.t:0;
  m.walk=sc.walkers?Math.min(...sc.walkers.map(w=>Math.abs(w[3])*sc.wppm*o.t)):0;
  m.maxbl=Math.max(...Object.values(m.bl));return m;}
/* render the photo into canvas cv; returns {o,m,H,clip} */
function camRender(cv,id,st){const sc=SCN[id];const o=camSolve(sc,st),m=camMetrics(sc,o,st),ls=sceneLayers(id);
  const fr=mk(),x=fr.getContext('2d'),cx=CW/2,cy=sc.hy;let subjMask=null;
  const place=(L,i)=>{const t=mk(),tx=t.getContext('2d'),k=m.sc[L.id];tx.setTransform(k,0,0,k,cx*(1-k),cy*(1-k));tx.drawImage(ls[i],-OX,-OY);return t;};let fillM=null;
  sc.layers.forEach((L,i)=>{const t=place(L,i),b=st.pm?0:m.bl[L.id],mv=m.mv[L.id];
    if(st.fill&&L.id==='kisi')fillM=t;
    if(st.pm&&L.z===0&&L.id!=='yol'&&L.id!=='tepe'&&L.id!=='kar')subjMask=t;
    if(mv>0.6){const u=mk();blurDraw(u.getContext('2d'),t,b);smear(x,u,(st.pan&&!L.v?-1:1)*mv,0);}else blurDraw(x,t,b);
    if(L.pts){const k=m.sc[L.id];x.save();x.globalCompositeOperation='lighter';
      for(const [px,py,r,c] of L.pts){const X=cx+(px-cx)*k,Y=cy+(py-cy)*k,R0=r*Math.max(0.6,k),Rd=Math.max(R0,b/2),a=Math.max(0.16*Math.min(1,(22/Rd)**2),Math.min(1,(R0/Rd)**2*1.6));
        x.globalAlpha=a*0.85;x.fillStyle=c;if(mv>0.6){x.fillRect(X-mv/2,Y-Rd*0.6,mv,Rd*1.2);}else{x.beginPath();x.arc(X,Y,Rd,0,7);x.fill();if(Rd>4){x.globalAlpha=a*0.5;x.strokeStyle=c;x.lineWidth=1.2;x.stroke();}}}
      x.restore();}});
  if(sc.walkers){const k=m.sc[sc.layers[sc.layers.length-1].id];sc.walkers.forEach(([wx,wy,h,v,c],j)=>{const len=Math.abs(v)*sc.wppm*k*o.t,n=Math.max(1,Math.min(90,Math.ceil(len/2)));x.save();x.globalAlpha=1/n;
      for(let i=0;i<n;i++){const u=n===1?0:i/(n-1)-0.5,X=cx+(wx-cx)*k+Math.sign(v)*len*u;if(X<-60||X>CW+60)continue;figure(x,X,cy+(wy-cy)*k,h*k,{shirt:c,step:((j+i)%2?0.6:-0.6)});}x.restore();});}
  if(sc.streak)sc.streak(x,o.t,rng(7));
  let out=fr;
  if(st.pm&&subjMask){const bg=mk(),bx=bg.getContext('2d');blurDraw(bx,fr,26);
    const ms=mk(),mx=ms.getContext('2d');blurDraw(mx,subjMask,9);const md=mx.getImageData(0,0,CW,CH);for(let p=3;p<md.data.length;p+=4)md.data[p]=md.data[p]>150?255:0;mx.putImageData(md,0,0);
    const sh=mk(),sx=sh.getContext('2d');sx.drawImage(fr,0,0);sx.globalCompositeOperation='destination-in';sx.drawImage(ms,0,0);bx.drawImage(sh,0,0);out=bg;}
  if(m.shake>0.6){const sh=mk();smear(sh.getContext('2d'),out,m.shake*0.8,m.shake*0.6);out=sh;}
  const c2=cv.getContext('2d');c2.drawImage(out,0,0,cv.width,cv.height);
  const img=c2.getImageData(0,0,cv.width,cv.height),d=img.data,g=2**o.err,lut=new Uint8ClampedArray(256);
  const lut2=new Uint8ClampedArray(256),g2=g*2**(st.fill||0);for(let v=0;v<256;v++){const lin=(v/255)**2.2;lut[v]=255*Math.min(1,lin*g)**(1/2.2);lut2[v]=255*Math.min(1,lin*g2)**(1/2.2);}
  const fm=fillM&&cv.width===CW?fillM.getContext('2d').getImageData(0,0,CW,CH).data:null;
  const sig=1.1*Math.sqrt(o.iso/100)*(o.err<0?1+(-o.err)*0.15:1)*(st.nz??1),R=rng(1234),H=new Array(64).fill(0);let clip=0;
  for(let p=0;p<d.length;p+=4){const n=(R()+R()+R()-1.5)*sig*1.6,cn=sig>5?(R()-0.5)*sig:0;
    if(fm&&fm[p+3]>8){const a=fm[p+3]/255,b=1-a;d[p]=lut[d[p]]*b+lut2[d[p]]*a+n+cn;d[p+1]=lut[d[p+1]]*b+lut2[d[p+1]]*a+n;d[p+2]=lut[d[p+2]]*b+lut2[d[p+2]]*a+n-cn;}
    else{d[p]=lut[d[p]]+n+cn;d[p+1]=lut[d[p+1]]+n;d[p+2]=lut[d[p+2]]+n-cn;}
    const Y=d[p]*0.3+d[p+1]*0.59+d[p+2]*0.11;if(Y>=250)clip++;H[Math.min(63,(Y/4)|0)]++;}
  c2.putImageData(img,0,0);return {o,m,H,clip:clip/(d.length/4)};}
/* blinkies: stripe the blown-out parts red */
function camBlink(cv){const x=cv.getContext('2d'),im=x.getImageData(0,0,cv.width,cv.height),d=im.data,w=cv.width;
  for(let p=0;p<d.length;p+=4){if(d[p]>=252&&d[p+1]>=252&&d[p+2]>=250){const i=p/4,xx=i%w,yy=(i/w)|0;if(((xx+yy)>>2)%2===0){d[p]=230;d[p+1]=40;d[p+2]=40;}}}x.putImageData(im,0,0);}
function camFocusAt(id,st,px,py){const sc=SCN[id],o=camSolve(sc,st),m=camMetrics(sc,o,st),ls=sceneLayers(id),cx=CW/2,cy=sc.hy;
  for(let i=sc.layers.length-1;i>=0;i--){const L=sc.layers[i],k=m.sc[L.id],wx=(px-cx)/k+cx+OX,wy=(py-cy)/k+cy+OY;
    if(wx<0||wy<0||wx>=CW+2*OX||wy>=CH+2*OY)continue;const a=ls[i].getContext('2d').getImageData(wx|0,wy|0,1,1).data[3];if(a>100)return L.id;}
  return sc.layers[0].id;}

/* goals: test + teacher's note in real-world terms */
const GN={exp:'Doğru pozlama',focus:'Doğru yer net',freeze:'Hareketi dondur',pan:'Konu net, arka plan akıyor',silk:'İpeksi su',trail:'Işık izleri',bokeh:'Arka plan flu',deep:'Önden arkaya net',clean:'Temiz görüntü (az gren)',steady:'Titremesiz',empty:'Kalabalık silinsin'};
const layNm=(sc,id)=>(sc.layers.find(L=>L.id===id)||{}).nm||id,layNma=(sc,id)=>(sc.layers.find(L=>L.id===id)||{}).nma||id;
const GOAL={
 exp:{ok:(m,s)=>Math.abs(m.err)<=(s.tol||0.6),yes:'Pozlama yerinde.',no:(m,s)=>{if(s.hist)return m.err>0?'Beyazlar patladı: histogram sağ kenara dayanmış. Telafiyi azalt.':'Kare fazla karanlık: histogram beyaz kenarından çok uzak. Telafiyi artır.';const d=fmtN(Math.round(Math.abs(m.err)*3)/3>=1?Math.round(Math.abs(m.err)*10)/10:Math.round(Math.abs(m.err)*10)/10);
   return s.mode==='P'||s.mode==='A'||s.mode==='S'?(m.err>0?`Fotoğraf ${d} durak fazla parlak. Parlaklığı (pozlama telafisini) eksiye çek.`:`Fotoğraf ${d} durak fazla karanlık. Makine sahnenin ortalamasına göre ölçtü; parlaklığı (pozlama telafisini) artıya çek.`)
   :(m.err>0?`Fotoğraf yaklaşık ${d} durak fazla parlak. Daha az ışık al: enstantaneyi hızlandır, diyaframı kıs ya da ISO’yu düşür.`:`Fotoğraf yaklaşık ${d} durak fazla karanlık. Daha çok ışık al: enstantaneyi yavaşlat, diyaframı aç ya da ISO’yu yükselt.`);}},
 focus:{ok:(m,s)=>m.bl[s.target]<=Math.max(2.4,m.bl[m.fo]+0.5),yes:'Netlik tam yerinde.',no:(m,s,sc)=>`Makine ${layNma(sc,m.fo)} netledi; ${layNm(sc,s.target)} bulanık kaldı. Netlemek istediğin yere dokun.`},
 freeze:{ok:m=>m.move<=2.6,yes:'Hareket donmuş, konu keskin.',no:(m,s,sc)=>`${sLab(m.t)} boyunca ${layNm(sc,(sc.layers.find(L=>L.v)||{}).id)} yaklaşık ${fmtN(Math.round(m.mvm*100))} cm yol aldı ve iz bıraktı. Enstantaneyi hızlandır.`},
 pan:{ok:m=>m.move<=3&&m.bgmv>=12,yes:'Konu keskin, arka plan hız çizgilerine döndü.',no:m=>m.bgmv<12?`${sLab(m.t)} çok kısa: arka plan da dondu, hız hissi yok. Kaydırarak çekimde 1/30 civarına yavaşla.`:'Konu da bulanık.'},
 silk:{ok:m=>m.water>=30,yes:'Su ipek gibi akıyor.',no:m=>`${sLab(m.t)} çok kısa: damlalar havada donmuş. İpeksi su için en az 1/8 sn gerekir.`},
 trail:{ok:m=>m.trail>=150,yes:'Farlar ışık çizgisine dönüştü.',no:m=>`${sLab(m.t)} içinde arabalar ancak birkaç metre ilerledi. Uzun ışık izleri için birkaç saniyelik pozlama gerekir.`},
 bokeh:{ok:(m,s,sc)=>m.bl[s.bg||sc.layers[0].id]>=(s.minBl||9),yes:'Arka plan eriyip yumuşadı, konu öne çıktı.',no:(m,s,sc)=>`Arka plan hâlâ fazla seçilebiliyor ve dikkat dağıtıyor.${s.why?' '+s.why:''}`},
 deep:{ok:m=>m.maxbl<=3.2,yes:'Önden arkaya her şey net.',no:(m,s,sc)=>{const w=Object.entries(m.bl).sort((a,b)=>b[1]-a[1])[0][0];return `${fLab(m.N)} ile alan derinliği yetmedi: ${layNm(sc,w)} bulanık. f sayısını büyüt.`;}},
 clean:{ok:(m,s)=>m.iso<=(s.isoMax||800),yes:'Gren düşük, görüntü temiz.',no:(m,s)=>`ISO ${m.iso} fazla yüksek, fotoğraf karıncalı. ISO’yu en fazla ${s.isoMax||800} tut.`},
 steady:{ok:m=>m.shake<=2.2,yes:'Titreme yok.',no:m=>`${sLab(m.t)} bu lensle elde tutulamaz: titreme tüm kareyi bulanıklaştırdı. Kural: en az 1/${m.fl} (odak uzaklığı kadar). Ya hızlan ya sabitle.`},
 size:{ok:(m,s)=>m.sc[s.bg]>=s.szr[0]&&m.sc[s.bg]<=s.szr[1],yes:'Arka plan istediğin boyda.',no:(m,s,sc)=>m.sc[s.bg]<s.szr[0]?`${layNm(sc,s.bg)[0].toLocaleUpperCase('tr')+layNm(sc,s.bg).slice(1)} fazla küçük kaldı.`:`${layNm(sc,s.bg)[0].toLocaleUpperCase('tr')+layNm(sc,s.bg).slice(1)} fazla büyük: kadraja başka bir şey sığmıyor.`},
 empty:{ok:m=>m.walk>=420,yes:'Yürüyenler silindi; sadece duranlar kaldı.',no:m=>`${sLab(m.t)} yetmedi: yürüyenler hâlâ görünüyor. Saniyelerce, hatta dakikalarca pozlama gerekir.`}};
const camCheck=(s,m)=>{const sc=SCN[s.scene];return (s.goal||[]).map(k=>{const ok=GOAL[k].ok(m,s,sc);return {k,ok,t:ok?GOAL[k].yes:GOAL[k].no(m,s,sc)};});};

/* UI */
let CAMID=0;
function camUI(s,pre){const sc=SCN[s.scene],st=camState(s),ctl=s.ctl||[],ph=st.body==='phone';
  const dial=(k,lab)=>{const auto=st.mode===({s:'A',f:'S',iso:'ISO'})[k]||(st.mode==='P'&&k!=='comp'),arr={s:CS,f:CF,iso:CI,fl:FLS,comp:CC,p:s.pv||[],gap:s.gv||[]}[k];
    return `<div class="dial${auto?' auto':''}"><label for="cd${pre}${k}">${lab}</label><input type="range" id="cd${pre}${k}" min="0" max="${arr.length-1}" step="1"${auto?' disabled':''}><output id="co${pre}${k}"></output></div>`;};
  const lab={s:'Enstantane',f:'Diyafram',iso:'ISO',fl:'Lens',comp:ph?'Parlaklık ☀':'Telafi ±',p:'Uzaklık',gap:'Arka plan'};
  const tg=(k,l)=>ctl.includes(k)?`<button class="toggle tri" id="tg${pre}${k}" aria-pressed="${!!st[k]}">${l}</button>`:'';
  return `<figure class="cam${ph?' phone':''}"><div class="lcd"><canvas id="cv${pre}" width="${CW}" height="${CH}" aria-label="${esc(sc.name)}"></canvas><div class="afbox" id="af${pre}"></div><div class="flash" id="fl${pre}"></div>
    <div class="readout" id="ro${pre}"></div><div class="lexp" id="lx${pre}"></div></div>
    ${s.meter===false||st.mode!=='M'?'':`<div class="meter" aria-hidden="true"><span>−3</span><span>−2</span><span>−1</span><span>0</span><span>+1</span><span>+2</span><span>+3</span><i id="mt${pre}"></i></div>`}
    ${s.hist?`<canvas class="hist" id="hs${pre}" width="256" height="56" aria-label="Histogram"></canvas><div class="hlab"><span>siyah</span><span>beyaz</span></div>`:''}
    ${ctl.includes('focus')?`<p class="tapnote">${ph?'Ekrana dokun: telefon oraya netler ve ışığı oraya göre ölçer.':'Ekrana dokun: makine oraya netler.'}</p>`:''}
    <div class="dials">${['s','f','iso','fl','p','gap','comp'].filter(k=>ctl.includes(k)).map(k=>dial(k,lab[k])).join('')}</div>
    <div class="tgs">${tg('tri','Sehpa')}${tg('stab','Sabitleme')}${tg('pan','Kaydırarak takip')}${tg('nd','ND filtre (10 durak)')}${tg('pm','Portre modu')}${tg('blink','Patlama uyarısı')}</div>
    <div class="strip" id="sp${pre}"></div></figure>`;}
function camBind(s,pre,onChange){const st=camState(s),cv=$('cv'+pre),sc=SCN[s.scene],ctl=s.ctl||[];let last=null,q=0,blink=false;
  const arrs={s:CS,f:CF,iso:CI,fl:FLS,comp:CC,p:s.pv||[],gap:s.gv||[]},labs={s:sLab,f:fLab,iso:String,fl:v=>v+' mm',comp:cLab,p:v=>fmtN(v)+' m',gap:v=>fmtN(v)+' m'};
  if(s.pv)st.pi=nearL(s.pv,st.p||sc.p0);if(s.gv)st.gi=nearL(s.gv,st.gap??(sc.layers.find(L=>L.gap)||{}).z);
  const sync=()=>{if(s.pv)st.p=s.pv[st.pi];if(s.gv)st.gap=s.gv[st.gi];};
  const draw=()=>{q=0;sync();last=camRender(cv,s.scene,st);const o=last.o;if(blink)camBlink(cv);
    for(const k of ['s','f','iso','fl','comp','p','gap']){const el=$('cd'+pre+k);if(!el)continue;const i=k==='p'?st.pi:k==='gap'?st.gi:k==='s'?near(CS,o.t):k==='f'?near(CF,o.N):k==='iso'?near(CI,o.iso):st[k];el.value=i;
      const out=$('co'+pre+k);if(out)out.textContent=labs[k](arrs[k][i])+((st.mode==='A'&&k==='s')||(st.mode==='S'&&k==='f')||(st.mode==='ISO'&&k==='iso')||(st.mode==='P'&&k!=='comp')?' A':'');}
    $('ro'+pre).innerHTML=st.body==='phone'?`<span>${sLab(o.t)}</span><span>ISO ${o.iso}</span>${o.comp?`<span>☀ ${cLab(o.comp)}</span>`:''}${st.pm?'<span>Portre</span>':''}`
      :`<span>${sLab(o.t)}</span><span>${fLab(o.N)}</span><span>ISO ${o.iso}</span>${ctl.includes('fl')?`<span>${o.fl} mm</span>`:''}${o.comp?`<span>${cLab(o.comp)}</span>`:''}${st.tri?'<span>Sehpa</span>':''}${st.nd?'<span>ND</span>':''}`;
    if(s.ro){const t={s:sLab(o.t),f:fLab(o.N),iso:'ISO '+o.iso,fl:o.fl+' mm'};$('ro'+pre).innerHTML=s.ro.map(k=>`<span>${t[k]}</span>`).join('');}
    const mt=$('mt'+pre);if(mt){const e=Math.max(-3.4,Math.min(3.4,o.err+(s.mbias?o.bias:0)));mt.style.left=`calc(${(e+3.5)/7*100}% - 2px)`;mt.classList.toggle('off',Math.abs(e)>3.2);}
    const hs=$('hs'+pre);if(hs){const hx=hs.getContext('2d'),mx=Math.max(...last.H.slice(1,63))||1;hx.clearRect(0,0,256,56);
      last.H.forEach((n,i)=>{const h=Math.min(56,n/mx*52);hx.fillStyle=(i===63&&n>CW*CH*0.01)||(i===0&&n>CW*CH*0.01)?'#e0342b':getComputedStyle(hs).color;hx.fillRect(i*4,56-h,4,h);});}
    const af=$('af'+pre);if(af&&st.afp){af.style.left=st.afp[0]/CW*100+'%';af.style.top=st.afp[1]/CH*100+'%';af.classList.add('on');}
    if(onChange)onChange(last,st);};
  const req=()=>{if(!q)q=requestAnimationFrame(draw);};
  for(const k of ['s','f','iso','fl','comp','p','gap']){const el=$('cd'+pre+k);if(el)el.addEventListener('input',()=>{const v=+el.value;
    if(k==='p')st.pi=v;else if(k==='gap')st.gi=v;else st[k]=v;if(k==='fl'&&st.frame&&!s.pv)st.p=null;req();});}
  for(const k of ['tri','stab','pan','nd','pm'])on('tg'+pre+k,()=>{st[k]=!st[k];$('tg'+pre+k).setAttribute('aria-pressed',st[k]);req();});
  on('tg'+pre+'blink',()=>{blink=!blink;$('tg'+pre+'blink').setAttribute('aria-pressed',blink);req();});
  if(ctl.includes('focus'))cv.addEventListener('pointerdown',e=>{const r=cv.getBoundingClientRect(),px=(e.clientX-r.left)/r.width*CW,py=(e.clientY-r.top)/r.height*CH;
    const id=camFocusAt(s.scene,st,px,py);st.fo=id;st.afp=[px,py];if(st.body==='phone'||s.tapMeter)st.mt=id;const af=$('af'+pre);if(af){af.classList.remove('on');void af.offsetWidth;}if(navigator.vibrate)try{navigator.vibrate(8)}catch(e){}req();});
  draw();
  return {st,get last(){return last},redraw:draw,shoot(done){const alive=++CAMID,f=$('fl'+pre),t=last?last.o.t:1/125,lx=$('lx'+pre);
    const click=(v)=>{if(SOUND&&A()){nz(ac.currentTime+0.005,2500,0.25*v,0.03,ac.destination);nz(ac.currentTime+0.05,1800,0.2*v,0.04,ac.destination);}};
    if(navigator.vibrate)try{navigator.vibrate(t>=0.5?[12]:[10,30,10])}catch(e){}
    click(1);const wait=t>=0.5?Math.min(2200,400+t*120):0;
    if(wait){lx.innerHTML=`<i style="animation-duration:${wait}ms"></i><b>${sLab(t)}</b>`;lx.classList.add('on');}
    setTimeout(()=>{if(alive!==CAMID)return;lx.classList.remove('on');if(wait)click(0.8);f.classList.remove('go');void f.offsetWidth;f.classList.add('go');draw();
      const sp=$('sp'+pre);if(sp){const th=mk(120,80);th.getContext('2d').drawImage(cv,0,0,120,80);const im=new Image();im.src=th.toDataURL('image/jpeg',0.7);im.alt='';sp.prepend(im);while(sp.children.length>5)sp.lastChild.remove();}
      done&&done(last);},wait);}};}

const camHead=s=>`${s.kicker?`<p class="kicker">${esc(s.kicker)}</p>`:''}<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>`;
Object.assign(R,{
 fosh(s){let tries=0,passed=false,busy=false;
   stage.innerHTML=camHead(s)+`<ul class="goals" id="gl">${s.goal.map(k=>`<li data-k="${k}">${esc((s.gl&&s.gl[k])||GN[k])}</li>`).join('')}</ul>`+camUI(s,'')+`<p class="note" id="hn"></p>`;
   const cam=camBind(s,'',()=>{if(!passed&&!busy)$('gl').querySelectorAll('li').forEach(li=>li.className='');});
   const judge=r=>{busy=false;const res=camCheck(s,r.m),ok=res.every(x=>x.ok);tries++;if(tries===1){cur.tot++;if(ok)cur.ok++;}
     $('gl').querySelectorAll('li').forEach((li,i)=>li.className=res[i].ok?'ok':'no');
     if(ok){if(!passed){passed=true;cur.xp+=20;cur.done++;upd();ding(1);}
       bar({fb:{ok:true,t:pick(['Harika kare!','Tam istediğin gibi!','İşte fotoğraf bu!']),x:res.map(x=>x.t).join(' ')+(s.ex?' '+fmt(s.ex):'')},main:{l:'Devam',on:next}});return;}
     buzz();if(tries>=2&&s.hint)$('hn').innerHTML='<b>İpucu:</b> '+fmt(s.hint);
     bar({fb:{ok:false,t:'Bir daha çek',x:res.filter(x=>!x.ok).map(x=>x.t).join(' ')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Tekrar çek',on:shoot}});};
   const shoot=()=>{if(busy)return;busy=true;bar({main:{l:'Çekiliyor…',dis:true,on:()=>{}}});cam.shoot(judge);};
   s._auto=()=>{const sol=s.sol,st=cam.st;if(sol.s)st.s=near(CS,parseS(sol.s));if(sol.f)st.f=near(CF,sol.f);if(sol.iso)st.iso=near(CI,sol.iso);if(sol.fl){st.fl=nearL(FLS,sol.fl);if(st.frame&&!s.pv)st.p=null;}
     if(sol.comp!=null)st.comp=nearL(CC,sol.comp);if(sol.p!=null&&s.pv)st.pi=nearL(s.pv,sol.p);if(sol.gap!=null&&s.gv)st.gi=nearL(s.gv,sol.gap);
     for(const k of ['tri','stab','pan','nd','pm'])if(k in sol)st[k]=!!sol[k];if(sol.fo){st.fo=sol.fo;if(st.body==='phone'||s.tapMeter)st.mt=sol.fo;}
     cam.redraw();judge(cam.last);};
   bar({main:{l:'Deklanşöre bas',on:shoot}});},
 fopick(s){const n=s.shots.length,ord=s.sh===false?idx(n):shuffle(idx(n)),a=ord.indexOf(s.a);s._ans=a;let sel=-1,lock=false;
   stage.innerHTML=`<p class="kicker">${esc(s.kicker||'Kontak baskı')}</p><h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="sheet${n>3?' four':''}">${ord.map((k,i)=>`<button class="shot" data-i="${i}" aria-pressed="false"><canvas id="fp${i}" width="${CW}" height="${CH}"></canvas><span>${'ABCD'[i]}</span>${s.cap?`<em id="fc${i}"></em>`:''}</button>`).join('')}</div><div class="lcd big" id="fpb" hidden><canvas id="fpbc" width="${CW}" height="${CH}"></canvas><div class="readout" id="fpr"></div></div>`;
   const rs=ord.map((k,i)=>{const sh=s.shots[k],st=camState(Object.assign({},s,{set:Object.assign({},s.set||{},sh),mode:sh.mode||s.mode,body:sh.body||s.body}));const r=camRender($('fp'+i),s.scene,st);if(s.cap)$('fc'+i).textContent=sh.cap||`${sLab(r.o.t)} · ${fLab(r.o.N)}`;return r;});
   const bs=[...stage.querySelectorAll('.shot')];
   bs.forEach(b=>b.onclick=()=>{if(lock)return;sel=+b.dataset.i;bs.forEach(x=>x.setAttribute('aria-pressed',x===b));$('fpb').hidden=false;$('fpbc').getContext('2d').drawImage($('fp'+sel),0,0);
     $('fpr').innerHTML=s.cap?`<span>${esc($('fc'+sel).textContent)}</span>`:'';$('main').disabled=false;});
   bar({main:{l:'Kontrol et',dis:true,on:()=>{lock=true;const ok=sel===a;bs[a].classList.add('right');if(!ok)bs[sel].classList.add('wrong');grade(ok,s.ex,'Doğrusu: '+'ABCD'[a]);}}});},
 fodx(s){const {o,a}=shuf(s);
   choice(o,a,s.ex,`<p class="kicker">${esc(s.kicker||'Teşhis')}</p><h2>${esc(s.q)}</h2><figure class="cam still"><div class="lcd" id="dxw"><canvas id="cvq" width="${CW}" height="${CH}"></canvas><div class="loupe" id="lp"><canvas id="lpc" width="150" height="150"></canvas></div><div class="readout" id="roq"></div></div><p class="tapnote">Fotoğrafa dokun: büyüteçle yakından bak.</p></figure>`,
     ()=>{const st=camState(s),r=camRender($('cvq'),s.scene,st);$('roq').innerHTML=s.hide?'':`<span>${sLab(r.o.t)}</span><span>${fLab(r.o.N)}</span><span>ISO ${r.o.iso}</span>`;
       const cv=$('cvq'),lp=$('lp'),lx=$('lpc').getContext('2d');
       const look=e=>{const b=cv.getBoundingClientRect(),px=(e.clientX-b.left)/b.width*CW,py=(e.clientY-b.top)/b.height*CH;lx.imageSmoothingEnabled=false;lx.clearRect(0,0,150,150);lx.drawImage(cv,px-25,py-25,50,50,0,0,150,150);
         lp.style.left=(e.clientX-b.left)/b.width*100+'%';lp.style.top=(e.clientY-b.top)/b.height*100+'%';lp.classList.add('on');};
       cv.addEventListener('pointerdown',e=>{cv.setPointerCapture(e.pointerId);look(e);});cv.addEventListener('pointermove',e=>{if(e.buttons)look(e);});cv.addEventListener('pointerup',()=>lp.classList.remove('on'));});}
});
/* explainer widgets: what the knobs physically do */
/* lens: what the mm number does, seen from above, standing still */
W.fov={html:()=>`<div class="dofw"><canvas id="fvd" width="480" height="170" aria-label="Yukarıdan görünüş: lensin görüş açısı"></canvas>
  <div class="dial"><label for="fvs">Lens</label><input type="range" id="fvs" min="0" max="${FLS.length-1}" step="1" value="0"><output id="fvo"></output></div>
  <div class="lcd"><canvas id="fvp" width="${CW}" height="${CH}"></canvas></div></div>`,
 bind:()=>{const go=()=>{const fl=FLS[+$('fvs').value],x=hi2('fvd'),W=480,H=170,cx=340,cy=H-20,th=Math.atan(18/fl),deg=Math.round(2*th*180/Math.PI);
   x.clearRect(0,0,W,H);x.fillStyle='#f7f3ec';x.fillRect(0,0,W,H);const L=170;
   x.fillStyle='rgba(255,196,60,.3)';x.strokeStyle='rgba(220,150,20,.9)';x.lineWidth=1.5;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx-L*Math.tan(th),cy-L);x.lineTo(cx+L*Math.tan(th),cy-L);x.closePath();x.fill();x.stroke();
   x.fillStyle='#1d1d22';x.fillRect(cx-12,cy,24,12);x.fillStyle='#55555f';x.fillRect(cx-5,cy-6-fl/16,10,6+fl/16);
   x.fillStyle='#c0392b';x.beginPath();x.arc(cx-8,cy-52,7,0,7);x.fill();x.fillStyle='#1d1d22';x.font='700 14px system-ui';x.textAlign='left';x.fillText('arkadaşın',cx+2,cy-48);
   x.fillStyle='#8a7a64';x.fillRect(cx+30,8,8,16);x.fillText('kule, 400 m',cx+44,20);
   x.textAlign='left';x.font='800 20px system-ui';x.fillStyle='#1d1d22';x.fillText(fl+' mm',12,28);x.font='600 15px system-ui';x.fillStyle='#6b645c';x.fillText('görüş açısı '+deg+'°',12,52);
   const tel=fl===24?'telefonda 1× ≈ 26 mm':fl===50?'telefonda 2× ≈ 52 mm':fl===85?'telefonda 3× ≈ 77 mm':'';if(tel)x.fillText(tel,12,76);
   $('fvo').textContent=fl+' mm';camRender($('fvp'),'kule',camState({body:'ff',mode:'A',set:{f:8,iso:100,fl,p:1.3,tri:true}}));};
  $('fvs').oninput=go;go();}};
/* one stop apart: slide the same frame from −2 to +2 */
W.stops={html:()=>`<div class="dofw"><div class="lcd"><canvas id="sto" width="${CW}" height="${CH}"></canvas></div>
  <div class="dial"><label for="sts">Işık</label><input type="range" id="sts" min="0" max="4" step="1" value="2"><output id="stt"></output></div></div>`,
 bind:()=>{const lab=['−2 durak: ¼ ışık','−1 durak: ½ ışık','0: doğru pozlama','+1 durak: 2 kat ışık','+2 durak: 4 kat ışık'];
  const go=()=>{const c=+$('sts').value-2;$('stt').textContent=lab[c+2];camRender($('sto'),'portre',camState({body:'ff',mode:'A',set:{f:2.8,iso:100,fl:85,comp:c}}));};$('sts').oninput=go;go();}};
/* the f-number row, holes drawn to scale */
W.irisrow={html:()=>`<canvas class="irow" id="irw" width="480" height="120" aria-label="Diyafram dizisi: delikler gerçek oranlarında"></canvas>`,
 bind:()=>{const x=hi2('irw'),lt=['1','½','¼','⅛','1/16','1/32','1/64','1/128','1/256'];x.textAlign='center';
  [1.4,2,2.8,4,5.6,8,11,16,22].forEach((N,i)=>{const cx=28+i*53,cy=50,R=23,r=Math.max(1,R*1.4/N);x.fillStyle='#2b2b31';x.beginPath();x.arc(cx,cy,R+2,0,7);x.fill();x.fillStyle='#ffe9a8';x.beginPath();x.arc(cx,cy,r,0,7);x.fill();
   x.fillStyle='#1d1d22';x.font='800 12px system-ui';x.fillText(fLab(N),cx,cy+R+18);x.fillStyle='#6b645c';x.font='600 11px system-ui';x.fillText(lt[i],cx,cy+R+34);x.fillText(i?'':'ışık',cx,12);});}};
W.shot={html:s=>`<div class="shots${s.big?' one':''}">${s.shots.map((x,i)=>`<figure><div class="lcd"><canvas id="wsh${i}" width="${CW}" height="${CH}"></canvas></div><figcaption>${fmt(x.cap||'')}</figcaption></figure>`).join('')}</div>`,
  bind:s=>s.shots.forEach((x,i)=>camRender($('wsh'+i),x.scene||s.scene,camState(Object.assign({scene:x.scene||s.scene},x))))};
W.cam={html:s=>camUI(Object.assign({scene:'portre',ctl:['s','f','iso','focus']},s),'w'),bind:s=>camBind(Object.assign({scene:'portre',ctl:['s','f','iso','focus']},s),'w')};
/* ── explainers 2: every rule card shows its mechanism ── */
const panelBg=(x,W,H)=>{x.clearRect(0,0,W,H);x.fillStyle='#f7f3ec';x.fillRect(0,0,W,H);};
const liveCv=id=>{const c=$(id);return c&&document.body.contains(c)?c:null;};
function smearC(ctx,src,dx,dy){const len=Math.hypot(dx,dy),k=Math.max(1,Math.min(40,Math.ceil(len/1.2)+1));
  if(k===1){ctx.drawImage(src,0,0);return;}const t=mk(src.width,src.height),tx=t.getContext('2d');tx.globalCompositeOperation='lighter';tx.globalAlpha=1/k;
  for(let i=0;i<k;i++){const u=i/(k-1)-0.5;tx.drawImage(src,dx*u,dy*u);}ctx.drawImage(t,0,0);}
const segBtns=(id,items,sel)=>`<div class="dfb" id="${id}">${items.map((l,i)=>`<button class="toggle tri" data-i="${i}" aria-pressed="${i===sel}">${esc(l)}</button>`).join('')}</div>`;
const segBind=(id,fn)=>{const bs=[...document.querySelectorAll('#'+id+' button')];bs.forEach(b=>b.onclick=()=>{bs.forEach(x=>x.setAttribute('aria-pressed',x===b));fn(+b.dataset.i);});};
const dialH=(id,lab,n,v)=>`<div class="dial"><label for="${id}">${lab}</label><input type="range" id="${id}" min="0" max="${n-1}" step="1" value="${v}"><output id="${id}o"></output></div>`;
const meterH=id=>`<div class="meter" aria-hidden="true"><span>−3</span><span>−2</span><span>−1</span><span>0</span><span>+1</span><span>+2</span><span>+3</span><i id="${id}"></i></div>`;
const meterSet=(id,e)=>{const mt=$(id);if(!mt)return;const v=Math.max(-3.4,Math.min(3.4,e));mt.style.left=`calc(${(v+3.5)/7*100}% - 2px)`;mt.classList.toggle('off',Math.abs(e)>3.2);};

const hi2=id=>{const c=$(id),x=c.getContext('2d');if(!c._hi){c._hi=1;c.width*=2;c.height*=2;}x.setTransform(2,0,0,2,0,0);return x;};
/* half press: what the shutter button does */
W.half={html:()=>`<div class="dofw"><canvas id="hbd" width="480" height="120" aria-label="Deklanşörün üç konumu"></canvas>${segBtns('hbm',['Dokun','Yarım bas','Tam bas'],0)}<p class="odt" id="hbt" aria-live="polite"></p><div class="lcd"><canvas id="hbp" width="${CW}" height="${CH}"></canvas></div></div>`,
 bind:()=>{let i=0;const go=()=>{const x=hi2('hbd'),y=[34,48,62][i];panelBg(x,480,120);
   x.fillStyle='#c9c4bb';x.beginPath();x.roundRect(196,y,88,60,10);x.fill();x.fillStyle='#2b2b31';x.fillRect(90,80,300,40);x.fillStyle='#e7b48f';x.beginPath();x.roundRect(222,y-60,36,62,18);x.fill();x.fillStyle='#f6d9c4';x.beginPath();x.roundRect(230,y-20,20,17,7);x.fill();
   x.strokeStyle='#a0522d';x.setLineDash([5,4]);x.lineWidth=1.5;x.beginPath();x.moveTo(150,48);x.lineTo(330,48);x.stroke();x.setLineDash([]);x.font='700 14px system-ui';x.fillStyle='#a0522d';x.textAlign='left';x.fillText('hafif direnç',338,53);
   const c=$('hbp'),q=c.getContext('2d');camRender(c,'kafe',camState({body:'ff',mode:'A',set:Object.assign({f:1.8,iso:800,tri:true},i?{fo:'kisi'}:{fd:0.8})}));
   if(i===1){q.strokeStyle='#3ddc6a';q.lineWidth=4;q.strokeRect(205,92,90,98);}if(i===2){q.strokeStyle='#fff';q.lineWidth=16;q.strokeRect(0,0,CW,CH);}
   $('hbt').innerHTML=['Parmağın düğmenin üstünde. Makine henüz hiçbir şey yapmadı.','Düğmede hafif bir direnç hissedersin. Makine seçtiğin noktaya netler ve yeşil kutu yanar. Parmağını orada tuttukça netlik <b>kilitli</b> kalır; bu sırada <b>kadrajı</b>, yani ekranda görünen alanı kaydırabilirsin.','Direnci geçince fotoğraf çekilir. Tek hamlede sonuna kadar basarsan makinenin nereye netlediğini görecek zamanın olmaz.'][i];};
  segBind('hbm',k=>{i=k;if(i&&navigator.vibrate)try{navigator.vibrate(i===1?8:25)}catch(e){}go();});go();}};

/* how short is short enough: four subjects, one shutter */
const SPD=[{n:'Yürüyen',v:1.4,ppm:90,d:(x,u)=>figure(x,120+u,160,150,{shirt:'#2f4f8f',step:0.6})},
 {n:'Koşucu',v:5,ppm:90,d:(x,u)=>runner(x,118+u,162,150,'#e0342b')},
 {n:'Bisikletli',v:12,ppm:95,d:(x,u)=>cyclist(x,120+u,160)},
 {n:'Kuş (kanat ucu)',v:20,ppm:420,d:(x,u)=>bird(x,120+u,92)}];
function cyclist(x,cx,base){x.lineCap='round';x.lineWidth=4;x.strokeStyle='#2b2b38';const r=30,b1=[cx-48,base-r],b2=[cx+48,base-r];
  for(const w of [b1,b2]){x.beginPath();x.arc(w[0],w[1],r,0,7);x.stroke();x.lineWidth=1;for(let a=0;a<6;a++){x.beginPath();x.moveTo(w[0],w[1]);x.lineTo(w[0]+r*Math.cos(a),w[1]+r*Math.sin(a));x.stroke();}x.lineWidth=4;}
  const bb=[cx-6,base-r+4],st=[cx-14,base-76],hd=[cx+36,base-74];x.strokeStyle='#c0392b';x.lineWidth=5;x.beginPath();x.moveTo(...b1);x.lineTo(...bb);x.lineTo(...st);x.lineTo(...b1);x.moveTo(...bb);x.lineTo(cx+30,base-68);x.lineTo(...st);x.moveTo(cx+30,base-68);x.lineTo(...b2);x.stroke();
  x.strokeStyle='#2b2b38';x.lineWidth=9;x.beginPath();x.moveTo(st[0],st[1]-4);x.lineTo(cx+4,base-50);x.lineTo(bb[0]+4,bb[1]);x.stroke();
  x.strokeStyle='#e0a030';x.lineWidth=13;x.beginPath();x.moveTo(st[0],st[1]-6);x.lineTo(cx+20,base-118);x.stroke();
  x.strokeStyle='#e7b48f';x.lineWidth=6;x.beginPath();x.moveTo(cx+18,base-112);x.lineTo(hd[0],hd[1]);x.stroke();blob(x,cx+30,base-130,10,'#e7b48f');x.fillStyle='#2e86c1';x.beginPath();x.arc(cx+30,base-133,11,Math.PI,0);x.fill();}
function bird(x,cx,cy){x.fillStyle='#4a4f5a';x.beginPath();x.ellipse(cx,cy,44,15,0,0,7);x.fill();blob(x,cx+40,cy-8,12,'#4a4f5a');x.fillStyle='#e0a030';x.beginPath();x.moveTo(cx+50,cy-10);x.lineTo(cx+66,cy-6);x.lineTo(cx+50,cy-3);x.fill();blob(x,cx+43,cy-11,2.4,'#fff');
  x.fillStyle='#3a3f48';x.beginPath();x.moveTo(cx-40,cy);x.lineTo(cx-70,cy-10);x.lineTo(cx-66,cy+8);x.fill();
  x.fillStyle='#5a606c';x.beginPath();x.moveTo(cx-14,cy-6);x.quadraticCurveTo(cx-40,cy-70,cx-74,cy-80);x.quadraticCurveTo(cx-30,cy-44,cx+14,cy-6);x.fill();}

/* 1878: a gallop in twelve frames */
const HLEG=[{hx:-40,ph:0,f:0,far:1},{hx:-40,ph:0.1,f:0,far:0},{hx:38,ph:0.36,f:1,far:1},{hx:38,ph:0.46,f:1,far:0}];
/* side view of a galloping horse facing right; ph = gait phase 0..1 (transverse gallop: hind L, hind R, fore L, fore R, then flight).
   Each leg: stance 30 % of the stride (hoof planted, sweeping back), swing 70 % (lifted and folded, carried forward). */
function horse(x,cx,G,ph,painter){const Lg=74,hy=G-Lg,by=hy-10,a=Lg*0.55,b=Lg*0.55,reach=Lg*0.4,col='#2a211b',far='#5a4a3e';
  const legs=painter?HLEG.map(l=>({l,foot:l.f?[cx+l.hx+Lg*(l.far?0.85:1.0),hy+Lg*(l.far?0.45:0.32)]:[cx+l.hx-Lg*(l.far?0.9:1.02),hy+Lg*(l.far?0.4:0.5)],gr:false}))
   :HLEG.map(l=>{const u=((ph-l.ph)%1+1)%1,st=u<0.3;let fx,fy;if(st){const v=u/0.3;fx=cx+l.hx+reach*(1-2*v);fy=G;}
     else{const v=(u-0.3)/0.7,e=0.5-0.5*Math.cos(Math.PI*v);fx=cx+l.hx-reach+2*reach*e;fy=G-Lg*(l.f?0.42:0.32)*Math.sin(Math.PI*v);}return {l,foot:[fx,fy],gr:st};});
  const leg=(g,c)=>{const h=[cx+g.l.hx,hy],dx=g.foot[0]-h[0],dy=g.foot[1]-h[1],d=Math.min(a+b-0.5,Math.hypot(dx,dy)),th=Math.atan2(dy,dx),al=Math.acos(Math.min(1,(a*a+d*d-b*b)/(2*a*d)))*(g.l.f?-1:1),k=[h[0]+a*Math.cos(th+al),h[1]+a*Math.sin(th+al)];
   const ft=[h[0]+d*Math.cos(th),h[1]+d*Math.sin(th)];x.strokeStyle=c;x.lineCap='round';x.lineWidth=g.l.f?11:14;x.beginPath();x.moveTo(h[0],h[1]-6);x.lineTo(...k);x.stroke();x.lineWidth=6;x.beginPath();x.moveTo(...k);x.lineTo(...ft);x.stroke();
   x.fillStyle=c;x.beginPath();x.ellipse(ft[0]+2,ft[1]-3,6,4,0,0,7);x.fill();};
  legs.filter(g=>g.l.far).forEach(g=>leg(g,far));
  x.fillStyle=col;x.beginPath();x.ellipse(cx,by,60,23,-0.04,0,7);x.fill();
  x.beginPath();x.ellipse(cx-38,by+2,24,22,0,0,7);x.fill();x.beginPath();x.ellipse(cx+40,by+2,22,21,0,0,7);x.fill();
  x.beginPath();x.moveTo(cx+36,by-18);x.quadraticCurveTo(cx+64,by-44,cx+82,by-50);x.lineTo(cx+92,by-36);x.quadraticCurveTo(cx+72,by-18,cx+58,by+8);x.closePath();x.fill();
  x.save();x.translate(cx+96,by-38);x.rotate(0.75);x.beginPath();x.ellipse(8,0,22,9,0,0,7);x.fill();x.restore();
  x.beginPath();x.moveTo(cx+80,by-48);x.lineTo(cx+78,by-62);x.lineTo(cx+88,by-50);x.fill();
  x.strokeStyle=col;x.lineWidth=6;x.lineCap='round';x.beginPath();x.moveTo(cx-56,by-12);x.quadraticCurveTo(cx-80,by-14,cx-96,by+6);x.stroke();x.lineWidth=3;x.beginPath();x.moveTo(cx-58,by-10);x.quadraticCurveTo(cx-86,by-6,cx-98,by+16);x.stroke();
  legs.filter(g=>!g.l.far).forEach(g=>leg(g,col));
  return legs.filter(g=>g.gr).length;}
W.horse={top:false,html:()=>`<div class="dofw"><canvas id="hsb" width="480" height="230" aria-label="Dörtnala koşan at"></canvas>
  <canvas id="hss" width="480" height="128" aria-label="On iki kare, dokunarak seç"></canvas>
  <div class="dfb"><button class="toggle tri" id="hsp">▶ Oynat</button><button class="toggle tri" id="hsr" aria-pressed="false">Ressamların atı</button></div></div>`,
 bind:()=>{let sel=10,painter=false,tm=null;const ph=i=>i/12;
  const big=()=>{const x=hi2('hsb'),W=480,H=230;x.fillStyle='#efe6d2';x.fillRect(0,0,W,H);x.strokeStyle='rgba(90,70,50,.25)';x.lineWidth=1;for(let i=0;i<=24;i++){x.beginPath();x.moveTo(i*20,0);x.lineTo(i*20,H-34);x.stroke();}
   x.fillStyle='#cdbb9c';x.fillRect(0,H-34,W,34);const n=horse(x,230,H-34,ph(sel),painter);x.font='800 14px system-ui';x.textAlign='left';
   x.fillStyle=painter?'#a0522d':n===0?'#2f7d43':'#1d1d22';x.fillText(painter?'Ressamın atı (Géricault, 1821): bacaklar iki yana açık':n===0?`Kare ${sel+1}: dört ayak da havada, karnın altında`:`Kare ${sel+1}: yere basan ayak: ${n}`,12,22);
   if(painter){x.font='600 12px system-ui';x.fillStyle='#6b645c';x.fillText('Muybridge’in 12 karesinin hiçbirinde böyle bir an yok.',12,40);}};
  const strip=()=>{const x=hi2('hss'),W=480,w=80,h=64;x.fillStyle='#f7f3ec';x.fillRect(0,0,W,128);
   for(let i=0;i<12;i++){const c=mk(480,230),cx2=c.getContext('2d');cx2.fillStyle=i===sel&&!painter?'#fff3c4':'#efe6d2';cx2.fillRect(0,0,480,230);cx2.fillStyle='#cdbb9c';cx2.fillRect(0,206,480,24);const n=horse(cx2,230,206,ph(i),false);
    const X=(i%6)*w,Y=((i/6)|0)*h;x.drawImage(c,X+2,Y+2,w-4,h-4);x.strokeStyle=i===sel&&!painter?'#c0392b':'#cbbfae';x.lineWidth=i===sel&&!painter?3:1;x.strokeRect(X+2,Y+2,w-4,h-4);
    x.fillStyle=n===0?'#2f7d43':'#1d1d22';x.font='800 11px system-ui';x.textAlign='left';x.fillText((i+1)+(n===0?' havada':''),X+6,Y+15);}};
  const draw=()=>{big();strip();};
  $('hss').addEventListener('pointerdown',e=>{const r=$('hss').getBoundingClientRect(),i=Math.floor((e.clientX-r.left)/r.width*6)+6*Math.floor((e.clientY-r.top)/r.height*2);sel=Math.max(0,Math.min(11,i));painter=false;$('hsr').setAttribute('aria-pressed','false');draw();});
  on('hsr',()=>{painter=!painter;$('hsr').setAttribute('aria-pressed',painter);draw();});
  on('hsp',()=>{if(tm){clearInterval(tm);tm=null;$('hsp').textContent='▶ Oynat';return;}painter=false;$('hsr').setAttribute('aria-pressed','false');$('hsp').textContent='❚❚ Durdur';
   tm=setInterval(()=>{if(!liveCv('hsb')){clearInterval(tm);return;}sel=(sel+1)%12;big();},110);});
  draw();}};

/* decision order, one step at a time */
const ORD=[{set:{s:'1/30',f:8,iso:100},t:'Başlangıç: ölçer 0, parlaklık doğru. Ama koşucu sürükleniyor.'},
 {set:{s:'1/500',f:8,iso:100},t:'<b>1. Enstantane:</b> hikâye “koşucu keskin” diyor, 1/500. Hareket dondu; bedeli 4 durak ışık.'},
 {set:{s:'1/500',f:2.8,iso:100},t:'<b>2. Diyafram:</b> f/8’den f/2,8’e 3 durak geri geldi. Arka plan da yumuşadı.'},
 {set:{s:'1/500',f:2.8,iso:200},t:'<b>3. ISO:</b> kalan 1 durağı ISO 200 doldurdu. En son ISO, çünkü bedeli gren.'}];
W.order={html:()=>`<div class="dofw"><div class="lcd"><canvas id="odp" width="${CW}" height="${CH}"></canvas><div class="readout" id="odr"></div></div>${meterH('odm')}
  <p class="odt" id="odt"></p><div class="dfb"><button class="toggle tri" id="odb">‹ Geri</button><button class="toggle tri" id="odn">Sonraki adım ›</button></div></div>`,
 bind:()=>{let i=0;const go=()=>{const r=camRender($('odp'),'kosu',camState({body:'ff',ev:11,set:ORD[i].set})),o=r.o;meterSet('odm',o.err);
   $('odr').innerHTML=['s','f','iso'].map((k,j)=>`<span class="${i===j+1?'hot':''}">${k==='s'?sLab(o.t):k==='f'?fLab(o.N):'ISO '+o.iso}</span>`).join('');$('odt').innerHTML=ORD[i].t;
   $('odb').disabled=i===0;$('odn').disabled=i===ORD.length-1;};
  on('odb',()=>{if(i>0)i--;go();});on('odn',()=>{if(i<ORD.length-1)i++;go();});go();}};

/* phone night mode: many short frames, aligned and averaged */
W.stack={html:()=>`<div class="dofw"><div class="lcd"><canvas id="stk" width="${CW}" height="${CH}"></canvas></div>
  ${dialH('stn','Kare',5,0)}<div class="dfb"><button class="toggle tri" id="sta" aria-pressed="true">Hizala</button></div><p class="odt" id="stt"></p></div>`,
 bind:()=>{let al=true;const NS=[1,2,4,8,16];const go=()=>{const n=NS[+$('stn').value];$('stno').textContent=n;
   const base=mk();camRender(base,'gece',camState({body:'ff',ev:-0.4,set:{f:1.8,s:'1/15',iso:6400,nz:1/Math.sqrt(n),tri:true}}));
   const x=$('stk').getContext('2d');if(al||n===1)x.drawImage(base,0,0);else{const R=rng(9);x.globalAlpha=1;x.drawImage(base,0,0);for(let i=1;i<n;i++){x.globalAlpha=1/(i+1);x.drawImage(base,(R()-0.5)*16,(R()-0.5)*12);}x.globalAlpha=1;}
   $('stt').innerHTML=n===1?'Tek kare, 1/15 sn, ISO 6400: karıncalı.':al?`${n} kare hizalanıp ortalandı: gren ${fmtN(Math.round(Math.sqrt(n)*10)/10)} kat azaldı.`:`${n} kare hizalanmadan üst üste kondu: elin kıpırdadığı için her şey çift.`;};
  $('stn').oninput=go;on('sta',()=>{al=!al;$('sta').setAttribute('aria-pressed',al);go();});go();}};

/* ND filter: darker glass, longer exposure, walkers fade */
W.nd={html:()=>`<div class="dofw"><canvas id="ndg" width="480" height="96" aria-label="Lensin önündeki koyu cam"></canvas><div class="lcd"><canvas id="ndp" width="${CW}" height="${CH}"></canvas></div>${dialH('nds','ND',5,0)}</div>`,
 bind:()=>{const K=[0,3,6,8,10],FR=['1','1/8','1/64','1/256','1/1000'];const go=()=>{const i=+$('nds').value,k=K[i],t=CS[near(CS,2**k/64)];$('ndso').textContent=k?k+' durak':'yok';
   const x=hi2('ndg'),W=480,H=96;panelBg(x,W,H);x.fillStyle='#2b2b31';x.beginPath();x.arc(60,48,38,0,7);x.fill();x.fillStyle='#7aa7d8';x.beginPath();x.arc(60,48,28,0,7);x.fill();
   x.fillStyle=`rgba(20,18,16,${1-2**(-k*0.45)})`;x.beginPath();x.arc(60,48,36,0,7);x.fill();x.strokeStyle='#8a8a92';x.lineWidth=3;x.beginPath();x.arc(60,48,36,0,7);x.stroke();
   x.textAlign='left';x.fillStyle='#1d1d22';x.font='800 19px system-ui';x.fillText(k?`Işığın ${FR[i]}’i geçiyor`:'Filtre yok',118,38);x.font='700 16px system-ui';x.fillStyle='#6b645c';x.fillText(`f/16 · ISO 100 · ${sLab(t)}`,118,66);
   camRender($('ndp'),'meydan',camState({body:'ff',ev:14-k,set:{f:16,s:t,iso:100,tri:true}}));};
  $('nds').oninput=go;go();}};

/* the press itself shakes the tripod */
W.timer={html:()=>`<div class="dofw"><canvas id="tmg" width="480" height="130" aria-label="Basıştan sonraki sarsıntı ve pozlama anı"></canvas>
  ${segBtns('tmm',['Elle bas','2 sn zamanlayıcı'],0)}<div class="lcd"><canvas id="tmp" width="${CW}" height="${CH}"></canvas></div></div>`,
 bind:()=>{const A=t=>Math.exp(-t/0.35)*Math.sin(2*Math.PI*9*t),ex=0.5;let t0=0;
  const go=()=>{const x=hi2('tmg'),W=480,H=130,X=t=>30+t/3*(W-44),Y=v=>62-v*40;panelBg(x,W,H);
   x.fillStyle='rgba(255,196,60,.35)';x.fillRect(X(t0),12,X(t0+ex)-X(t0),96);x.fillStyle='#a07010';x.font='800 15px system-ui';x.textAlign='left';x.fillText('perde açık',X(t0)+4,28);
   x.strokeStyle='#ccbfae';x.beginPath();x.moveTo(30,62);x.lineTo(W-12,62);x.stroke();x.strokeStyle='#c0392b';x.lineWidth=2;x.beginPath();for(let t=0;t<=3;t+=0.005)x[t?'lineTo':'moveTo'](X(t),Y(A(t)));x.stroke();
   x.fillStyle='#6b645c';x.font='600 14px system-ui';x.textAlign='center';for(let s=0;s<=3;s++)x.fillText(s+' sn',X(Math.max(0.12,Math.min(2.9,s))),126);x.textAlign='right';x.fillText('makinenin sarsıntısı',W-12,28);
   x.textAlign='left';x.fillStyle='#1d1d22';x.font='800 14px system-ui';x.fillText('▲ bastın',X(0)-6,108);
   let mx=0;for(let t=t0;t<=t0+ex;t+=0.002)mx=Math.max(mx,Math.abs(A(t)));
   camRender($('tmp'),'gece',camState({body:'ff',set:{f:8,s:'1/2',iso:400,tri:true,shk:mx*9}}));};
  segBind('tmm',i=>{t0=i?2:0;go();});go();}};

/* the selfie nose: a 3D face projected from different distances */
const FACE={zy:[7,7],ear:[8.2,12.5],nose:[1.8,2.2],eye:[3.1,4.5],mouth:[2.4,3.6],chin:[9.5,5.5],brow:[8.5,6]};
/* a face seen from D cm, scaled so the cheekbones keep the same width: what a lens does when it keeps the face the same size */
function selfieFace(x,cx,cy,D,hw0){const P=(v,z)=>v/(D+z),k=hw0/P(FACE.zy[0],FACE.zy[1]),px=(v,z)=>P(v,z)*k;
  const hw=hw0,ew=px(...FACE.ear),ch=px(...FACE.chin),bw=px(...FACE.brow);
  x.fillStyle='#d39a76';for(const s of [-1,1]){x.beginPath();x.ellipse(cx+s*(ew-hw*0.12),cy-hw*0.05,hw*0.15,hw*0.3,0,0,7);x.fill();}
  x.fillStyle='#3a2416';x.beginPath();x.ellipse(cx,cy-ch*0.45,hw*1.04,bw*0.9,0,Math.PI,0);x.fill();
  x.fillStyle='#e2ad88';x.beginPath();x.ellipse(cx,cy,hw,ch,0,0,7);x.fill();x.fillStyle='#3a2416';x.beginPath();x.ellipse(cx,cy-ch*0.72,hw*0.98,ch*0.36,0,Math.PI,0);x.fill();
  const eye=px(...FACE.eye),ey=cy-px(2,4.5);for(const s of [-1,1]){blob(x,cx+s*eye,ey,hw*0.07,'#fff');blob(x,cx+s*eye,ey,hw*0.04,'#2a1a10');}
  const nw=px(...FACE.nose),nl=px(4.5,1);x.fillStyle='#c98a66';x.beginPath();x.moveTo(cx-nw*0.35,ey+3);x.lineTo(cx-nw,cy+nl*0.55);x.quadraticCurveTo(cx,cy+nl*0.85,cx+nw,cy+nl*0.55);x.lineTo(cx+nw*0.35,ey+3);x.fill();
  blob(x,cx-nw*0.45,cy+nl*0.58,2,'#8a5a40');blob(x,cx+nw*0.45,cy+nl*0.58,2,'#8a5a40');
  const mw=px(...FACE.mouth);x.strokeStyle='#a5503e';x.lineWidth=3;x.lineCap='round';x.beginPath();x.moveTo(cx-mw,cy+px(5,3.6));x.quadraticCurveTo(cx,cy+px(6.2,3.6),cx+mw,cy+px(5,3.6));x.stroke();}
W.selfie={html:()=>`<div class="dofw"><canvas id="sfc" width="480" height="300" aria-label="Aynı yüz yakından ve uzaktan"></canvas>${dialH('sfd','Uzaklık',5,0)}</div>`,
 bind:()=>{const DS=[30,50,80,120,200];const go=()=>{const D=DS[+$('sfd').value],lab=d=>d<100?d+' cm':fmtN(d/100)+' m';$('sfdo').textContent=lab(D);
   const x=hi2('sfc'),W=480,H=300;panelBg(x,W,H);selfieFace(x,125,120,D,58);selfieFace(x,355,120,200,58);
   x.textAlign='center';x.font='800 16px system-ui';x.fillStyle='#1d1d22';x.fillText(lab(D)+` · ≈ ${Math.round(26*D/30)} mm`,125,214);x.fillStyle='#6b645c';x.fillText('2 m · ≈ 173 mm',355,214);
   /* distances, to scale */
   const y=262,X=d=>28+d*2.05;x.fillStyle='#1d1d22';x.fillRect(8,y-8,18,16);x.strokeStyle='#ccbfae';x.lineWidth=1;x.beginPath();x.moveTo(26,y);x.lineTo(W-8,y);x.stroke();
   x.fillStyle='#e2ad88';x.beginPath();x.ellipse(X(D+10),y,20,15,0,0,7);x.fill();x.fillStyle='#c98a66';x.beginPath();x.arc(X(D)+1,y,3,0,7);x.fill();x.fillStyle='#d39a76';x.fillRect(X(D+12.5)-3,y-19,6,6);x.fillRect(X(D+12.5)-3,y+13,6,6);
   const r=(D+12.5)/D;x.textAlign='left';x.font='800 15px system-ui';x.fillStyle=r>1.2?'#a0522d':'#2f7d43';x.fillText(`kulaklar burundan %${Math.round((r-1)*100)} daha uzak`,12,292);};
  $('sfd').oninput=go;go();}};

/* walk first: step back, lengthen the lens, the face stays, the tower grows */
W.walk={html:()=>`<div class="dofw"><canvas id="wkd" width="480" height="170" aria-label="Yukarıdan: geri çekilip uzun lens"></canvas>${dialH('wks','Geri çekil',4,0)}<div class="lcd"><canvas id="wkp" width="${CW}" height="${CH}"></canvas></div></div>`,
 bind:()=>{const go=()=>{const fl=FLS[+$('wks').value],p=1.3*fl/50,th=Math.atan(18/fl),x=hi2('wkd'),W=480,H=170,fy=34,py=50,cy=fy+p*py,cx=370;$('wkso').textContent=fmtN(Math.round(p*10)/10)+' m';
   panelBg(x,W,H);x.fillStyle='rgba(255,196,60,.3)';x.strokeStyle='rgba(220,150,20,.9)';x.lineWidth=1.5;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx-(cy-6)*Math.tan(th),6);x.lineTo(cx+(cy-6)*Math.tan(th),6);x.closePath();x.fill();x.stroke();
   x.fillStyle='#c0392b';x.beginPath();x.arc(cx,fy,8,0,7);x.fill();x.fillStyle='#1d1d22';x.fillRect(cx-11,cy,22,11);x.fillStyle='#55555f';x.fillRect(cx-4,cy-5-fl/22,8,5+fl/22);
   const bw=Math.round(2*(p+400)*18/fl);x.textAlign='left';x.font='800 16px system-ui';x.fillStyle='#1d1d22';x.fillText(`${fl} mm, ${fmtN(Math.round(p*10)/10)} m geriden`,12,24);
   x.font='600 14px system-ui';x.fillStyle='#6b645c';x.fillText('yüz hep aynı genişlikte',12,46);x.fillStyle='#a0522d';x.font='800 14px system-ui';x.fillText(`kule hizasında görünen: ${bw} m`,12,68);x.fillStyle='#6b645c';x.font='600 14px system-ui';x.fillText('kule 400 m ötede ↑',12,90);
   camRender($('wkp'),'kule',camState({body:'ff',mode:'A',set:{f:22,iso:100,fl,tri:true}}));};
  $('wks').oninput=go;go();}};
/* ── guided explanation: one cutaway camera, one part at a time ──
   anlat: s.story draws the scene for each beat, s.beats[i].b is the sentence, .p the photo(s) it leads to.
   parca: tap the named part on the same camera. cift: two photos, which part was changed? */
const AY=150,LX0=226,STOP=34,SENS=408;
const ez=u=>u<0?0:u>1?1:u*u*(3-2*u);
function anRR(x,a,b,w,h,r,c){x.fillStyle=c;x.beginPath();x.roundRect(a,b,w,h,r);x.fill();}
const LOOK={kafe:['#7a3b5e','#2a1a10',1],portre:['#d9d2c4','#5a3420',1],kule:['#c0392b','#2a1a10',0]};
function anFriend(x,cx,cy,k,who){const [sh,hr,lg]=LOOK[who||'kafe'];x.save();x.translate(cx,cy);x.scale(k,k);x.fillStyle=sh;x.beginPath();x.moveTo(-24,52);x.quadraticCurveTo(-22,20,0,18);x.quadraticCurveTo(22,20,24,52);x.fill();
  blob(x,0,lg?-4:-6,lg?20:16,hr);if(lg)x.fillRect(-20,-4,40,24);x.fillStyle='#e2ad88';x.fillRect(-5,10,10,12);x.beginPath();x.ellipse(0,0,13,16,0,0,7);x.fill();blob(x,-5,-2,1.9,'#2a1a10');blob(x,5,-2,1.9,'#2a1a10');x.strokeStyle='#a5503e';x.lineWidth=1.6;x.beginPath();x.arc(0,5,5,0.4,2.7);x.stroke();x.restore();}
function anBush(x,cx,cy){x.fillStyle='#5a3d26';x.fillRect(cx-3,cy+14,6,26);for(const [a,b,r,c] of [[-11,4,14,'#2f6a2c'],[11,3,14,'#357a33'],[0,-11,16,'#3f8a3a'],[-3,8,13,'#4f9c43']])blob(x,cx+a,cy+b,r,c);}
/* o: open (0 closed body, 1 cut open), lx lens x, h hole half-height, perde 0..1, act active part, lab parts to label */
function anCam(x,o){const lx=o.lx??LX0,h=o.h??26,op=o.open??1,act=o.act,lab=o.lab||[],gl=o.t?0.5+0.5*Math.sin(o.t*4):1;
  anRR(x,362,62,54,26,7,'#23242a');anRR(x,330,70,24,14,4,o.press?'#e0342b':'#8a8a92');
  anRR(x,316,78,126,146,14,'#2b2d35');anRR(x,190,92,132,116,8,'#1f2026');
  if(op>0){x.globalAlpha=op;anRR(x,324,88,104,126,8,'#eef2f6');anRR(x,192,100,136,100,4,'#eef2f6');x.globalAlpha=1;}
  if(op<1){x.globalAlpha=1-op;x.fillStyle='#3a3c46';for(let i=0;i<5;i++)x.fillRect(214+i*16,92,6,116);x.fillStyle='#7fb0de';x.beginPath();x.ellipse(191,AY,7,44,0,0,7);x.fill();x.globalAlpha=1;}
  if(op<=0)return;x.globalAlpha=op;
  const hot=k=>{if(act===k){x.shadowColor='#e07b00';x.shadowBlur=14+10*gl;}},cold=()=>{x.shadowBlur=0;};
  hot('lens');x.fillStyle='#9cc7ee';x.strokeStyle=act==='lens'?'#e07b00':'#3f77ad';x.lineWidth=act==='lens'?3.5:2;x.beginPath();x.moveTo(lx,AY-47);x.quadraticCurveTo(lx+20,AY,lx,AY+47);x.quadraticCurveTo(lx-20,AY,lx,AY-47);x.fill();x.stroke();cold();
  hot('diyafram');x.fillStyle=act==='diyafram'?'#e07b00':'#33353d';x.fillRect(lx+STOP-3,AY-49,6,49-h);x.fillRect(lx+STOP-3,AY+h,6,49-h);cold();
  const pd=(o.perde??0)*46;hot('perde');x.fillStyle=act==='perde'?'#e07b00':'#7a5b46';x.fillRect(388,AY-54,5,Math.max(8,54-pd));x.fillRect(388,AY+Math.min(46,pd),5,Math.max(8,54-pd));cold();
  hot('sensor');x.fillStyle=act==='sensor'?'#e07b00':'#2f7d62';x.fillRect(SENS,AY-50,8,100);cold();
  const L={lens:[lx,'lens',240,lx-14],diyafram:[lx+STOP,'diyafram',262,lx+STOP+6],perde:[390,'perde',240,374],sensor:[SENS+4,'sensör',262,SENS+8]};
  for(const k of lab){const [px,t,ty,tx]=L[k],a=k===act;x.strokeStyle=a?'#c86400':'#a89a86';x.lineWidth=1.5;x.beginPath();x.moveTo(px,AY+54);x.lineTo(tx,ty-14);x.stroke();x.font=(a?'900 19':'700 15')+'px system-ui';x.textAlign='center';x.fillStyle=a?'#b85a00':'#6b645c';x.fillText(t,tx,ty);}
  x.globalAlpha=1;}
/* light from P passes the lens and the hole and meets di behind the lens; drawn up to x=lim. Returns blob radius on the sensor */
function anRays(x,P,o){const lx=o.lx??LX0,h=o.h??26,di=P.di,yi=(AY-P.y)*di/(lx-P.x),e=STOP/di,end=o.end??SENS,lim=o.lim??999;
  const at=ys=>Math.max(-46,Math.min(46,(ys-yi*e)/(1-e))),yS=y=>y+(yi-y)*(end-lx)/di;
  x.save();x.beginPath();x.rect(0,0,lim,300);x.clip();
  if(o.blocked)for(const s of [-1,1])for(const f of [0.62,0.95]){const ys=s*32*f;if(Math.abs(ys)<=h+1)continue;const y=at(ys);x.strokeStyle='#a9a196';x.setLineDash([4,4]);x.lineWidth=1.4;x.beginPath();x.moveTo(P.x,P.y);x.lineTo(lx,AY+y);x.lineTo(lx+STOP,AY+ys);x.stroke();x.setLineDash([]);}
  const a=at(-h),b=at(h);x.fillStyle=P.c;x.globalAlpha=0.2;const cross=lx+di;x.beginPath();x.moveTo(P.x,P.y);x.lineTo(lx,AY+a);
  if(cross<end-0.5){x.lineTo(cross,AY+yi);x.lineTo(end,AY+yS(b));x.lineTo(end,AY+yS(a));x.lineTo(cross,AY+yi);}else{x.lineTo(end,AY+yS(a));x.lineTo(end,AY+yS(b));}
  x.lineTo(lx,AY+b);x.fill();x.globalAlpha=1;x.strokeStyle=P.c;x.lineWidth=1.8;for(const k of [-1,-0.5,0,0.5,1]){const y=at(h*k);x.beginPath();x.moveTo(P.x,P.y);x.lineTo(lx,AY+y);x.lineTo(end,AY+yS(y));x.stroke();}
  x.restore();blob(x,P.x,P.y,4.5,P.c);return {r:Math.abs(yS(a)-yS(b))/2,y:AY+(yS(a)+yS(b))/2};}
/* loupe on the sensor */
function anLoupe(x,cx,cy,q,c,t,u){if(u<=0)return;x.globalAlpha=u;x.strokeStyle='#1d1d22';x.lineWidth=1.5;x.beginPath();x.moveTo(SENS+4,q.y);x.lineTo(cx,cy);x.stroke();blob(x,cx,cy,32,'#fff');x.lineWidth=3;x.beginPath();x.arc(cx,cy,32,0,7);x.stroke();const R=Math.max(3.5,Math.min(27,q.r*2.6));x.globalAlpha=u*(R<6?1:0.65);blob(x,cx,cy,R,c);x.globalAlpha=u;x.font='900 16px system-ui';x.textAlign='right';x.fillStyle=R<6?'#2f7d43':'#a0522d';x.fillText(t||(R<6?'sensörde: nokta':'sensörde: leke'),cx-42,cy<150?34:cy+14);x.globalAlpha=1;}
function anIris(x,cx,cy,R,r){blob(x,cx,cy,R,'#23242a');for(let i=0;i<7;i++){const a=i*2*Math.PI/7,b=a+2*Math.PI/7;x.fillStyle=i%2?'#4a4d58':'#3a3c46';x.beginPath();x.moveTo(cx+r*Math.cos(a),cy+r*Math.sin(a));x.lineTo(cx+(R-3)*Math.cos(a+0.5),cy+(R-3)*Math.sin(a+0.5));x.arc(cx,cy,R-3,a+0.5,b+0.5);x.lineTo(cx+r*Math.cos(b),cy+r*Math.sin(b));x.fill();}
  x.fillStyle='#ffe9a8';x.beginPath();for(let i=0;i<7;i++){const a=i*2*Math.PI/7;x.lineTo(cx+r*Math.cos(a),cy+r*Math.sin(a));}x.fill();}
function anEye(x,cx,cy,r){x.save();x.beginPath();x.moveTo(cx-46,cy);x.quadraticCurveTo(cx,cy-46,cx+46,cy);x.quadraticCurveTo(cx,cy+46,cx-46,cy);x.fillStyle='#fff';x.fill();x.clip();blob(x,cx,cy,22,'#6b8f4e');blob(x,cx,cy,r,'#111');blob(x,cx-6,cy-7,3,'#fff');x.restore();x.strokeStyle='#5a3424';x.lineWidth=2.5;x.beginPath();x.moveTo(cx-46,cy);x.quadraticCurveTo(cx,cy-46,cx+46,cy);x.quadraticCurveTo(cx,cy+46,cx-46,cy);x.stroke();}
const EYE={x:108,y:168,c:'#2b6cb0',di:182},BUS={x:30,y:112,c:'#d9730d',di:150};
const ALL4=['lens','diyafram','perde','sensor'];
const STORY={
 makine(x,i,u,t){const parts=[[],['lens'],['lens','diyafram'],['lens','diyafram','perde'],ALL4,ALL4][i]||ALL4,act=[null,'lens','diyafram','perde','sensor',null][i];
  if(i===2){const w=0.5+0.5*Math.sin(t*1.5),r=6+w*22;anIris(x,70,78,44,r);x.font='800 15px system-ui';x.textAlign='center';x.fillStyle='#1d1d22';x.fillText('önden diyafram',84,142);anEye(x,70,196,5+w*11);x.fillText('göz bebeği',72,248);anCam(x,{act,lab:parts,h:5+w*27,t});return;}
  anFriend(x,96,150,1.55);
  if(i===0){anCam(x,{open:u<0.55?0:ez((u-0.55)/0.45)});return;}
  if(i===1){anCam(x,{act,lab:parts,t});for(const y of [118,150,182])anRays(x,{x:96,y:150,c:'#e0a100',di:182},{h:30,lim:96+u*330,end:386});return;}
  if(i===3){const c=t%2.4,p=c<0.8?0:c<1.0?(c-0.8)/0.2:c<1.6?1:c<1.8?1-(c-1.6)/0.2:0;anCam(x,{act,lab:parts,perde:p,press:c>0.7&&c<1.1,t});return;}
  if(i===4){anCam(x,{act,lab:parts,perde:0,t});return;}
  const c=u*5,p=c<1?0:c<1.4?(c-1)/0.4:c<3.4?1:c<3.8?1-(c-3.4)/0.4:0;anCam(x,{lab:c>3.8?[]:parts,perde:p,press:c>0.6&&c<1.4,act:c>1.8&&c<3.6?'sensor':null,t});if(c<3.6)anRays(x,{x:96,y:150,c:'#e0a100',di:182},{h:26,lim:p<=0?387:p<1?389:c<2.2?389+(c-1.4)*30:999});
  if(c>3.8){const k=ez((c-3.8)/0.9);x.save();x.translate(400+(250-400)*k,150+(172-150)*k);x.scale(0.3+1.2*k,0.3+1.2*k);x.shadowColor='rgba(0,0,0,.4)';x.shadowBlur=12;anRR(x,-62,-56,124,122,4,'#fff');x.shadowBlur=0;x.fillStyle='#efe4cf';x.fillRect(-54,-48,108,92);x.beginPath();x.rect(-54,-48,108,92);x.clip();anFriend(x,0,-8,1.1);x.restore();}},
 ayar(x,i,u,t){const w=0.5-0.5*Math.cos(t*1.6);
  if(i===0){anFriend(x,66,150,1.4);x.fillStyle='#fff';x.strokeStyle='#6b4a32';x.lineWidth=3;x.beginPath();x.rect(126,186,30,28);x.fill();x.stroke();x.beginPath();x.arc(160,200,7,-1.4,1.4);x.stroke();}
  else if(i===1){anTower(x,30,228,120);anFriend(x,112,150,1.5,'kule');}else x.drawImage(runSprite().r,4,58,176,176);
  if(i===0){const lx=LX0+w*24;anCam(x,{act:'lens',lab:['lens'],lx,t});x.strokeStyle='#e07b00';x.lineWidth=3;x.beginPath();x.moveTo(212,76);x.lineTo(268,76);x.stroke();x.fillStyle='#e07b00';for(const [a,d] of [[212,-1],[268,1]]){x.beginPath();x.moveTo(a+d*10,76);x.lineTo(a,69);x.lineTo(a,83);x.fill();}}
  else if(i===1)anCam(x,{act:'diyafram',lab:['diyafram'],h:4+w*28,t});
  else{const L=t%4,p=L<0.5?0:L<0.6?(L-0.5)*10:L<0.7?1:L<0.8?1-(L-0.7)*10:L<1.8?0:L<1.9?(L-1.8)*10:L<3.4?1:L<3.5?1-(L-3.4)*10:0;anCam(x,{act:'perde',lab:['perde'],perde:p,t});x.font='900 18px system-ui';x.textAlign='center';x.fillStyle='#b85a00';x.fillText(L<1.2?'kısa':'uzun',390,50);}},
 net(x,i,u,t){anBush(x,30,112);anFriend(x,108,170,1.3,'portre');
  const lx=i===5?LX0+ez(u*1.6)*32:LX0,o={lx,h:30,perde:1};anCam(x,Object.assign({lab:i===5?['lens','sensor']:i>0?['lens','sensor']:[],act:i===5?'lens':null,t},o));
  if(i===0){x.font='800 15px system-ui';x.textAlign='center';x.fillStyle='#1d1d22';x.fillText('yakında',108,262);x.fillText('uzakta',36,78);return;}
  const P1=Object.assign({},EYE,{di:182}),P2=Object.assign({},BUS,{di:150});
  if(i===1){anRays(x,P1,Object.assign({lim:108+ez(u)*320},o));return;}
  if(i===2){const q=anRays(x,P1,o);anLoupe(x,440,42,q,P1.c,null,ez(u*2));return;}
  if(i===3){anRays(x,P2,Object.assign({lim:30+ez(u)*400},o));return;}
  if(i===4){const q=anRays(x,P2,o);anLoupe(x,440,42,q,P2.c,null,ez(u*2));return;}
  const a=anRays(x,P2,o),b=anRays(x,P1,o);anLoupe(x,440,42,a,P2.c,null,1);anLoupe(x,352,255,b,P1.c,null,ez(u*2-0.8));},
 delik(x,i,u,t){anBush(x,30,112);anFriend(x,108,170,1.3,'portre');const big=30,sm=5,h=i===0||i===1?big:i===2?big+(sm-big)*ez(u*1.3):sm,o={h,perde:1};
  anCam(x,Object.assign({act:i===2||i===0?'diyafram':null,lab:['diyafram','sensor'],t},o));
  if(i===4){const q=anRays(x,EYE,Object.assign({blocked:true},o));anLoupe(x,440,42,q,EYE.c,null,1);return;}
  if(i===5){x.font='800 15px system-ui';anRays(x,BUS,Object.assign({blocked:true},o));anRays(x,EYE,Object.assign({blocked:true},o));return;}
  if(i>0){const q=anRays(x,BUS,Object.assign({blocked:i>=2},o));anLoupe(x,440,42,q,BUS.c,null,i===1?ez(u*2-0.6):1);}},
 fsayi(x,i,u){const N=[1,2,4,16][i],k=ez(u*1.5),L=230,x0=16,d=L/N,cx=364,cy=140;x.font='800 17px system-ui';x.textAlign='left';x.fillStyle='#1d1d22';x.fillText('50 mm',x0,104);x.fillStyle='#ddd3c2';x.fillRect(x0,114,L,38);
  x.fillStyle='#e07b00';if(i)x.fillRect(x0,114,d,38);x.strokeStyle='#f7f3ec';x.lineWidth=2;for(let j=1;j<N;j++){x.globalAlpha=k;x.beginPath();x.moveTo(x0+j*d,112);x.lineTo(x0+j*d,154);x.stroke();}x.globalAlpha=1;
  blob(x,cx,cy,100,'#23242a');if(i){const p=[1,1,2,4][i],r=(L/p+(L/N-L/p)*k)/2;anIris(x,cx,cy,100,Math.min(96,r));x.strokeStyle='#e07b00';x.lineWidth=4;x.beginPath();x.moveTo(cx-d/2,cy);x.lineTo(cx+d/2,cy);x.stroke();x.fillStyle='#b85a00';x.font='900 20px system-ui';x.fillText(`50 ÷ ${N} = ${fmtN(Math.round(500/N)/10)} mm`,x0,188);x.textAlign='center';x.fillText('f/'+N,cx,272);}
  else{blob(x,cx,cy,92,'#9cc7ee');x.fillStyle='#6b645c';x.textAlign='center';x.font='800 15px system-ui';x.fillText('lensin önden görünüşü',cx,268);}}
};
const DUR={makine:[1.8,1.6,1,1,1,5],ayar:[1,1,1],net:[1,1.6,1,1.6,1,1.8],delik:[1,1,2.2,1,1,1],fsayi:[1,1,1,1]};
const shotsH=(p,pre)=>`<div class="shots${p.length===1?' one':''}">${p.map((q,j)=>`<figure><div class="lcd"><canvas id="${pre}${j}" width="${CW}" height="${CH}"></canvas></div>${q.cap?`<figcaption>${esc(q.cap)}</figcaption>`:''}</figure>`).join('')}</div>`;
const shotsR=(p,pre)=>p.forEach((q,j)=>camRender($(pre+j),q.scene,camState(q)));
/* ── stories for lessons 4–6 ── */
const anT=(x,s,a,b,o)=>{o=o||{};x.font=`${o.w||800} ${o.z||16}px system-ui`;x.textAlign=o.al||'center';x.fillStyle=o.c||'#1d1d22';x.fillText(s,a,b);};
const anMix=(a,b,u)=>a+(b-a)*u,HOT='#b85a00',OKC='#2f7d43',DIM='#6b645c';
function anMini(x,cx,cy,len){anRR(x,cx,cy-19,44,38,6,'#2b2d35');anRR(x,cx+10,cy-27,20,10,3,'#23242a');anRR(x,cx-len,cy-13,len+2,26,3,'#1f2026');x.fillStyle='#9cc7ee';x.beginPath();x.ellipse(cx-len,cy,4,12,0,0,7);x.fill();}
function anTower(x,cx,base,h){x.fillStyle='#b9a68c';x.fillRect(cx-h*0.11,base-h*0.78,h*0.22,h*0.78);x.fillStyle='#8a6248';x.beginPath();x.moveTo(cx-h*0.15,base-h*0.76);x.lineTo(cx,base-h);x.lineTo(cx+h*0.15,base-h*0.76);x.fill();}
function anGap(x,a,b,y,s,c){if(b-a<16)return;x.strokeStyle=c;x.fillStyle=c;x.lineWidth=2;x.beginPath();x.moveTo(a+6,y);x.lineTo(b-6,y);x.stroke();for(const [p,d] of [[a,1],[b,-1]]){x.beginPath();x.moveTo(p,y);x.lineTo(p+d*9,y-5);x.lineTo(p+d*9,y+5);x.fill();}anT(x,s,(a+b)/2,y+20,{c,z:15});}
/* two panels: the world, and the sensor behind the curtain; r0/t0 = where runner/trees were when the curtain opened */
const RUNC={};
function runSprite(){if(!RUNC.r){const c=mk(200,200);runner(c.getContext('2d'),100,190,150,'#e0342b');RUNC.r=c;const t=mk(600,200),y=t.getContext('2d'),R=rng(4);for(let i=0;i<9;i++)tree(y,R,20+i*68,150,84);RUNC.t=t;}return RUNC;}
function anPark(x,a,w,off,tr,o){o=o||{};const S=runSprite();x.save();x.beginPath();x.rect(a,46,w,186);x.clip();x.fillStyle=o.dark?'#1d1d22':'#bcd9f5';x.fillRect(a,46,w,186);
  if(!o.dark){x.fillStyle='#7fb85a';x.fillRect(a,168,w,64);x.fillStyle='#d9c39a';x.fillRect(a,196,w,26);
   const put=(img,X,Y,W,H,from,to)=>{const n=Math.max(1,Math.min(26,Math.ceil(Math.abs(to-from)/2)+1));if(n===1){x.drawImage(img,X+to,Y,W,H);return;}const q=mk(480,290),y=q.getContext('2d');y.globalCompositeOperation='lighter';y.globalAlpha=1/n;for(let i=0;i<n;i++)y.drawImage(img,X+from+(to-from)*i/(n-1),Y,W,H);x.drawImage(q,0,0);};
   put(S.t,a-150,46,600,200,o.t0??tr,tr);put(S.r,a+w/2-75,72,150,150,o.r0??off,off);}
  x.restore();x.strokeStyle='#1d1d22';x.lineWidth=3;x.strokeRect(a,46,w,186);}
function anCurtain(x,a,w,p){const h=93*(1-p);x.fillStyle='#7a5b46';x.fillRect(a+1,47,w-2,h);x.fillRect(a+1,231-h,w-2,h);x.strokeStyle='#5d4434';x.lineWidth=1;for(let i=1;i<6;i++){x.beginPath();x.moveTo(a+i*w/6,47);x.lineTo(a+i*w/6,47+h);x.moveTo(a+i*w/6,231-h);x.lineTo(a+i*w/6,231);x.stroke();}}
function anBucket(x,cx,base,lv,o){o=o||{};const w=54,W=70,h=104,l=Math.min(1.02,lv),y=base-h*0.8*l;
  if(l>0.01){const ww=anMix(w,W,(base-y)/h);x.fillStyle=o.c||'#f5b82e';x.beginPath();x.moveTo(cx-w,base);x.lineTo(cx-ww,y);x.lineTo(cx+ww,y);x.lineTo(cx+w,base);x.fill();}
  if(o.dots){const R=rng(5);x.fillStyle='rgba(60,40,10,.75)';for(let i=0;i<o.dots;i++)x.fillRect(cx-50+R()*97,base-4-R()*Math.max(0,base-y-8),3,3);}
  if(lv>1.02){x.fillStyle='#f5b82e';for(const s of [-1,1]){x.beginPath();x.moveTo(cx+s*66,base-92);x.lineTo(cx+s*82,base-90);x.lineTo(cx+s*74,base);x.lineTo(cx+s*56,base);x.fill();}x.beginPath();x.ellipse(cx,base-90,72,8,0,0,7);x.fill();x.beginPath();x.ellipse(cx,base+4,98,7,0,0,7);x.fill();}
  x.strokeStyle='#4a4f5a';x.lineWidth=4;x.beginPath();x.moveTo(cx-W-2,base-h);x.lineTo(cx-w,base);x.lineTo(cx+w,base);x.lineTo(cx+W+2,base-h);x.stroke();
  x.strokeStyle=OKC;x.lineWidth=2.5;x.setLineDash([7,5]);x.beginPath();x.moveTo(cx-W-8,base-h*0.8);x.lineTo(cx+W+8,base-h*0.8);x.stroke();x.setLineDash([]);}
function anTap(x,cx,y,w,flow,base,lv){x.fillStyle='#8a8f9a';x.fillRect(cx-w/2-7,y,w+14,26);x.fillRect(cx-34,y-16,68,18);if(flow){x.fillStyle='#f5b82e';x.fillRect(cx-w/2,y+26,w,Math.max(0,base-83*Math.min(1,lv)-y-26));}}
function anBar(x,cx,B,h,s){x.fillStyle='#f5b82e';x.fillRect(cx-38,B-h,76,h);x.strokeStyle='#4a4f5a';x.lineWidth=2;x.strokeRect(cx-38,B-h,76,h);anT(x,s,cx,B+24);}
/* bush x, friend x, camera x, long lens 0/1 */
const ARK=[[70,112,346,1],[70,230,434,1],[70,230,374,1],[70,230,434,1]];
Object.assign(STORY,{
 arka(x,i,u){const a=ARK[Math.max(0,i-1)],b=ARK[i],k=ez(u*1.3),[bx,fx,cx]=[0,1,2].map(j=>anMix(a[j],b[j],k)),ln=i===3?ez(u*2.4-1.2):1;
  x.fillStyle='#8fae6a';x.fillRect(0,226,480,4);x.save();x.translate(bx,158);x.scale(1.7,1.7);anBush(x,0,0);x.restore();anFriend(x,fx,152,1.42,'portre');anMini(x,cx,150,14+ln*36);
  const hot=(j,s)=>i===j?[s,HOT]:['','#c9bfae'];anGap(x,bx+32,fx-30,246,...hot(1,'uzaklaştı'));anGap(x,fx+32,cx-16-ln*36,246,...hot(2,'yaklaştın'));if(i===3)anT(x,ln<0.5?'50 mm':'85 mm',cx-4,104,{c:HOT,z:18});},
 perde(x,i,u,t){const L=14,R0=252,W=214;
  if(i===4){const k=ez((u-0.4)*2);anT(x,'1 saniye',240,70,{z:20});x.fillStyle='#ddd3c2';x.fillRect(30,90,420,52);x.globalAlpha=k;x.fillStyle='#e07b00';x.fillRect(30,90,14,52);x.strokeStyle='#f7f3ec';x.lineWidth=2;for(let j=1;j<30;j++){x.beginPath();x.moveTo(30+j*14,88);x.lineTo(30+j*14,144);x.stroke();}
    anT(x,'30 parçaya böl, birini al:',30,182,{al:'left',z:17});anT(x,'1/30 saniye',30,214,{al:'left',z:24,c:HOT});anT(x,'1/1000 ise bin parçadan biri: çok daha kısa',30,250,{al:'left',z:16,c:DIM});x.globalAlpha=1;return;}
  const run=i===0?((t*46)%150)-75:i===1?-4+u*8:i===2?-20+u*40:20;anT(x,'dışarısı',L+W/2,34);anT(x,'sensör',R0+W/2,34);anPark(x,L,W,run,0);
  if(i===0){anPark(x,R0,W,0,0,{dark:1});anCurtain(x,R0,W,0);}
  else if(i===1){anPark(x,R0,W,0,0);if(u<0.3)anCurtain(x,R0,W,u/0.3);}
  else{anPark(x,R0,W,run,0,{r0:-20});if(i===2&&u<0.06)anCurtain(x,R0,W,u/0.06);}
  anT(x,['perde kapalı','açıldı ve hemen kapandı',u<1?'perde açık, koşucu ilerliyor…':'perde kapandı: iz kaldı','ağaçlar kıpırdamadı: keskin'][i],240,264,{c:i===3?OKC:HOT,z:18});},
 pan(x,i,u){const L=14,R0=252,W=214,d=-32+u*64;anT(x,'dışarısı',L+W/2,34);anT(x,'sensör',R0+W/2,34);anPark(x,L,W,d,0);
  x.strokeStyle='#e07b00';x.lineWidth=4;x.strokeRect(L+W/2-46+(i?d:0),68,92,156);
  if(i===0)anPark(x,R0,W,d,0,{r0:-32});else anPark(x,R0,W,0,-d,{r0:0,t0:32});
  anT(x,i?'makine koşucuyla birlikte dönüyor':'makine sabit, koşucu geçip gidiyor',240,264,{c:HOT,z:18});},
 hiz(x,i){const t=[1/125,1/500,1/1000,1/2000][i];SPD.forEach((o,j)=>{const ok=o.v*t*100<=1.25,src=mk(240,176),s=mk(240,176);o.d(src.getContext('2d'),0);smearC(s.getContext('2d'),src,o.v*o.ppm*t,0);
   const X=(j%2)*240+4,Y=((j/2)|0)*145+2;x.save();x.beginPath();x.rect(X,Y,232,140);x.clip();x.fillStyle=j===3?'#cfe3f2':'#e9e1d3';x.fillRect(X,Y,232,140);x.drawImage(s,X+36,Y+10,176,129);x.restore();
   anT(x,(ok?'✓ ':'✗ ')+['yürüyen','koşucu','bisikletli','kuş'][j],X+8,Y+21,{al:'left',c:ok?OKC:'#a0522d',z:17});});},
 kova(x,i,u){const B=236,two=(a,b)=>{anT(x,a,120,268,{z:15});anT(x,b,360,268,{z:15});};
  if(i===0){const lv=ez(u);anTap(x,240,46,20,u<1,B,lv);anBucket(x,240,B,lv);anT(x,'ışık',300,64,{al:'left',c:'#a07010'});anT(x,'kova = sensör',240,268);anT(x,'doğru',330,158,{al:'left',c:OKC});return;}
  if(i===1){const k=ez(u);anBucket(x,120,B,0.25*k);anBucket(x,360,B,k<0.8?k*1.25:1.3);two('az ışık: karanlık','fazla ışık: beyaz');return;}
  if(i===2){const a=Math.min(1,u*2.4),b=u*0.5;anTap(x,120,46,34,a<1,B,a);anTap(x,360,46,8,u<1,B,b);anBucket(x,120,B,a);anBucket(x,360,B,b);two('büyük delik','küçük delik, aynı süre');return;}
  if(i===3){const s=Math.min(0.35,u);anTap(x,120,46,18,u<0.35,B,s);anTap(x,360,46,18,u<1,B,u);anBucket(x,120,B,s);anBucket(x,360,B,u);two('kısa süre açık','uzun süre açık');return;}
  if(i===4){const a=Math.min(1,u*4);anTap(x,120,46,36,a<1,B,a);anTap(x,360,46,9,u<1,B,u);anBucket(x,120,B,a);anBucket(x,360,B,u);two('büyük delik, kısa süre','küçük delik, uzun süre');return;}
  const k=ez(u*1.3);anBucket(x,110,B,0.3,{dots:12});anBucket(x,370,B,anMix(0.3,1,k),{dots:Math.round(anMix(12,170,k)),c:'#f3c65a'});anT(x,'→',240,196,{z:34,c:HOT});anT(x,'ISO',240,160,{z:20,c:HOT});two('toplanan ışık','çoğaltılmış hali');},
 durak(x,i,u){const k=ez(u*1.4),B=226;
  if(i===0){anBar(x,240,B,60,'doğru ışık');return;}
  if(i===1){anBar(x,90,B,30*k,'yarısı');anBar(x,240,B,60,'doğru ışık');anBar(x,390,B,120*k,'iki katı');anT(x,'−1 durak',90,B+48,{c:HOT,z:18});anT(x,'+1 durak',390,B+48,{c:HOT,z:18});return;}
  if(i===2){[['Enstantane','1/500','1/250'],['Diyafram','f/4','f/2,8'],['ISO','200','400']].forEach(([n,a,b],j)=>{const y=62+j*84;anT(x,n,16,y+6,{al:'left',z:17});anT(x,a,190,y+6,{z:20});anT(x,'→',250,y+7,{z:24,c:HOT});anT(x,b,312,y+6,{z:20});x.globalAlpha=k;anT(x,'2 kat ışık',420,y+6,{z:17,c:OKC});x.globalAlpha=1;});return;}
  anT(x,'Enstantane',120,40,{z:17});anT(x,'1/500 → 1/1000',120,66,{z:18,c:HOT});anT(x,'Diyafram',360,40,{z:17});anT(x,'f/4 → f/2,8',360,66,{z:18,c:HOT});
  x.save();x.translate(240,150);x.rotate(-0.16*Math.sin(Math.min(1,u*1.2)*Math.PI));x.fillStyle='#4a4f5a';x.fillRect(-168,-4,336,8);anRR(x,-168,-46,100,42,8,'#e8c9b0');anRR(x,68,-46,100,42,8,'#cfe6cf');anT(x,'−1 durak',-118,-19);anT(x,'+1 durak',118,-19);x.restore();
  x.fillStyle='#4a4f5a';x.beginPath();x.moveTo(240,152);x.lineTo(214,212);x.lineTo(266,212);x.fill();anT(x,'parlaklık aynı',240,250,{z:20,c:OKC});}
});
Object.assign(DUR,{arka:[1,1.6,1.6,2.4],perde:[1,1.4,3,1,2],pan:[2.4,2.4],hiz:[1,1,1,1],kova:[2,1.6,2.2,2.4,2.4,1.6],durak:[1,1.2,1.2,1.6]});
/* ── stories: focus limit, zoom, and where the controls are ── */
function anCup(x,cx,base,k){x.save();x.translate(cx,base);x.scale(k,k);x.fillStyle='#fff';x.strokeStyle='#6b4a32';x.lineWidth=3;x.beginPath();x.rect(-17,-32,34,32);x.fill();x.stroke();x.beginPath();x.arc(21,-17,8,-1.4,1.4);x.stroke();x.fillStyle='#6b4a32';x.fillRect(-15,-30,30,5);x.restore();}
function anPhoneBack(x,a,b){anRR(x,a,b,120,250,20,'#2b2d35');anRR(x,a+12,b+12,72,116,18,'#3d404b');for(const y of [44,96]){blob(x,a+48,b+y,19,'#15161a');blob(x,a+48,b+y,12,'#3f77ad');blob(x,a+44,b+y-4,3,'#cfe6ff');}}
function anArrow(x,a,b,y,c){x.strokeStyle=c;x.fillStyle=c;x.lineWidth=2.5;x.beginPath();x.moveTo(a,y);x.lineTo(b,y);x.stroke();for(const [p,d] of [[a,1],[b,-1]]){x.beginPath();x.moveTo(p,y);x.lineTo(p+d*9,y-5);x.lineTo(p+d*9,y+5);x.fill();}}
/* the camera from above: mode dial (rot = which letter is at the mark), finger wheel, back screen */
const DIAL=['AUTO','P','A','S','M'];
function anTop(x,rot,wh,o){
  anRR(x,150,206,90,74,8,'#1f2026');x.fillStyle='#7fb0de';x.fillRect(158,274,74,8);anRR(x,16,96,316,118,18,'#2b2d35');anRR(x,150,84,90,60,10,'#23242a');
  x.save();x.translate(86,152);if(o.dial){x.shadowColor='#e07b00';x.shadowBlur=18;}blob(x,0,0,50,'#4a4d58');x.shadowBlur=0;blob(x,0,0,45,'#17181d');
  DIAL.forEach((l,k)=>{const a=(k-rot)*0.92;x.save();x.rotate(a);x.fillStyle=Math.abs(k-rot)<0.4?'#ffb84d':'#e8e6e0';x.font=`900 ${l.length>1?12:21}px system-ui`;x.textAlign='center';x.fillText(l,0,-22);x.restore();});x.restore();
  x.fillStyle='#fff';x.beginPath();x.moveTo(86,100);x.lineTo(79,88);x.lineTo(93,88);x.fill();
  if(o.wheel){x.shadowColor='#e07b00';x.shadowBlur=18;}anRR(x,262,106,54,22,6,o.wheel?'#e07b00':'#6a6d78');x.shadowBlur=0;x.save();x.beginPath();x.rect(264,106,50,22);x.clip();x.strokeStyle='#1d1d22';x.lineWidth=2.5;for(let i=-2;i<9;i++){const X=264+i*8+((wh*20)%8);x.beginPath();x.moveTo(X,106);x.lineTo(X,128);x.stroke();}x.restore();
  blob(x,289,158,15,'#8a8a92');
  const L=(s,a,b,c,d,h)=>{x.strokeStyle=h?HOT:'#a89a86';x.lineWidth=1.5;x.beginPath();x.moveTo(c,d);x.lineTo(a,b+4);x.stroke();anT(x,s,a,b,{z:h?17:14,c:h?HOT:DIM});};
  L('mod kadranı',74,60,84,86,o.dial);L('tekerlek',290,60,289,104,o.wheel);}
function anScreen(x,f,s,hf,hs){anRR(x,350,96,118,74,8,'#17181d');x.font='800 21px ui-monospace,Consolas,monospace';x.textAlign='center';x.fillStyle=hf?'#ffb84d':'#e8e6e0';x.fillText(f,409,126);x.fillStyle=hs?'#ffb84d':'#e8e6e0';x.fillText(s,409,156);anT(x,'ekran',409,86,{z:14,c:DIM});}
const AST=[[2.8,'1/2000'],[5.6,'1/500'],[11,'1/125'],[22,'1/30']];
/* sensor fixed, lens d px in front of it: the lines through the lens centre are the edges of the picture */
function anZoom(x,mm){const S=436,d=mm*1.41,lx=S-d,cy=140,hs=25.4,X=14,Y=hs*(lx-X)/d;x.fillStyle='rgba(255,196,60,.3)';x.beginPath();x.moveTo(lx,cy);x.lineTo(X,cy-Y);x.lineTo(X,cy+Y);x.fill();
  x.fillStyle='#8fae6a';x.fillRect(0,214,300,4);anTower(x,48,214,118);anFriend(x,150,150,1.2,'kule');x.fillStyle='rgba(255,196,60,.35)';x.beginPath();x.moveTo(lx,cy);x.lineTo(S,cy-hs);x.lineTo(S,cy+hs);x.fill();
  x.strokeStyle='#dc9614';x.lineWidth=2.5;for(const s of [-1,1]){x.beginPath();x.moveTo(S,cy+s*hs);x.lineTo(X,cy-s*Y);x.stroke();}
  x.fillStyle='#9cc7ee';x.strokeStyle='#3f77ad';x.lineWidth=2;x.beginPath();x.moveTo(lx,cy-34);x.quadraticCurveTo(lx+13,cy,lx,cy+34);x.quadraticCurveTo(lx-13,cy,lx,cy-34);x.fill();x.stroke();x.fillStyle='#2f7d62';x.fillRect(S,cy-hs,9,hs*2);
  anT(x,'lens',lx+8,cy-44,{z:15,al:'right'});anT(x,'sensör',S,cy-44,{z:15});anArrow(x,lx,S,cy+52,HOT);anT(x,Math.round(mm)+' mm',(lx+S)/2,cy+78,{z:21,c:HOT});}
Object.assign(STORY,{
 yakin(x,i,u,t){const k=ez(u*1.4),cx=i===0?96:i===1?anMix(96,168,k):anMix(168,96,k),lx=i===0?LX0:i===1?anMix(LX0,210,k):anMix(210,LX0,k),di=i===0?182:i===1?anMix(182,262,k):anMix(262,182,k),P={x:cx,y:158,c:'#d9730d',di:Math.max(di,SENS-lx+(i===1?k*52:0))};
  anCup(x,cx,186,1.35);const o={lx,h:30,perde:1};anCam(x,Object.assign({lab:['lens','sensor'],act:i===1?'lens':null,t},o));if(i!==1&&(i===0||u>=0.72))P.di=SENS-lx;const q=anRays(x,P,o);if(i===0||u>0.6)anLoupe(x,440,42,q,P.c,null,1);
  if(i===1&&u>0.6)anT(x,'daha öne gidemiyor',178,80,{c:HOT,z:17});if(i===2&&u>0.6)anT(x,'biraz geri + 2×',104,80,{c:OKC,z:17});},
 mm(x,i,u,t){
  if(i===0){anRR(x,176,14,128,262,20,'#1f2026');x.fillStyle='#bcd9f5';x.fillRect(184,34,112,170);const z=anMix(1,2.6,ez(u*2-0.8));x.save();x.beginPath();x.rect(184,34,112,170);x.clip();x.fillStyle='#7a9a4a';x.fillRect(184,150+(z-1)*14,112,80);anTower(x,anMix(262,268,z-1),154+(z-1)*16,30*z);anFriend(x,anMix(228,212,(z-1)/1.6),146+(z-1)*16,0.62*z,'kule');x.restore();
    for(const [l,a,on1] of [['1×',222,z<1.3],['3×',258,z>=1.3]]){blob(x,a,226,15,on1?'#ffb84d':'#4a4d58');anT(x,l,a,231,{z:14,c:on1?'#1d1d22':'#fff'});}blob(x,240,258,9,'#fff');if(u>0.25&&u<0.55){x.globalAlpha=.6;blob(x,258,226,22,'#fff');x.globalAlpha=1;}return;}
  if(i===1){anZoom(x,24);return;}
  if(i===2){anZoom(x,anMix(24,85,ez(u*1.2)));return;}
  if(i===3){blob(x,118,140,104,'#23242a');blob(x,118,140,66,'#3f77ad');blob(x,118,140,52,'#9cc7ee');x.save();x.translate(118,140);'50 mm'.split('').forEach((c,j)=>{x.save();x.rotate((j-2)*0.19);anT(x,c,0,-78,{z:18,c:'#fff'});x.restore();});x.restore();anT(x,'lensin önü',118,270,{z:15,c:DIM});
    anRR(x,280,78,176,124,10,'#23242a');anRR(x,306,70,92,140,8,'#3a3c46');x.save();x.beginPath();x.rect(306,70,92,140);x.clip();const r=Math.sin(t*0.9)*44;['24','35','50','70'].forEach((n,j)=>anT(x,n,352,146+(j-1.5)*42+r,{z:20,c:'#fff'}));x.restore();x.strokeStyle='#ffb84d';x.lineWidth=4;x.beginPath();x.moveTo(400,140);x.lineTo(436,140);x.stroke();anT(x,'zoom halkası',352,236,{z:15,c:DIM});return;}
  anPhoneBack(x,120,20);for(const [a,b,y] of [['1×','≈ 26 mm',64],['3×','≈ 77 mm',116]]){x.strokeStyle='#a89a86';x.lineWidth=1.5;x.beginPath();x.moveTo(190,y);x.lineTo(264,y);x.stroke();anT(x,a,272,y+7,{al:'left',z:22,c:HOT});anT(x,b,312,y+7,{al:'left',z:19});}},
 kadran(x,i,u,t){const rot=i===0?0:i===1?2*ez(u*1.5):2;
  if(i===4){anRR(x,176,14,128,262,20,'#1f2026');x.fillStyle='#2f5a2a';x.fillRect(184,34,112,170);x.save();x.beginPath();x.rect(184,34,112,170);x.clip();for(let j=0;j<16;j++){x.globalAlpha=.5;blob(x,190+(j*37)%104,44+(j*53)%150,8+j%5,j%2?'#5a9a40':'#88b850');}x.globalAlpha=1;anFriend(x,240,140,1.25,'portre');x.restore();anT(x,'PORTRE',240,222,{z:13,c:'#ffb84d'});x.strokeStyle='#fff';x.lineWidth=2;x.beginPath();x.moveTo(194,240);x.lineTo(286,240);x.stroke();blob(x,240+Math.sin(t*1.4)*36,240,7,'#ffb84d');anT(x,'f/1,4',194,262,{z:12,c:'#fff',al:'left'});anT(x,'f/16',286,262,{z:12,c:'#fff',al:'right'});return;}
  const j=i<2?0:Math.floor(t/1.1)%6,q=AST[j>3?6-j:j];anTop(x,rot,i>=2?t*0.35:0,{dial:i<2,wheel:i>=2});
  if(i>=2){anScreen(x,fLab(q[0]),i===3?q[1]:'',i===2,i===3);if(i===3)anT(x,'perde süresi (sn)',409,186,{z:14,c:HOT});anIris(x,409,240,i===3?38:42,Math.max(2,(i===3?33:36)*1.6/q[0]));}},
 kadranS(x,i,u,t){const L=['1/1000','1/250','1/60','1/15'],j=i?Math.floor(t/1.1)%6:0,s=L[j>3?6-j:j];
  if(i===2){anRR(x,176,14,128,262,20,'#1f2026');x.fillStyle='#bcd9f5';x.fillRect(184,34,112,140);x.save();x.beginPath();x.rect(184,34,112,140);x.clip();x.fillStyle='#7fb85a';x.fillRect(184,130,112,60);x.drawImage(runSprite().r,186,58,108,108);x.restore();anT(x,'PRO',240,194,{z:15,c:'#ffb84d'});[['ISO','200'],['S','1/500'],['WB','oto']].forEach(([a,b],k)=>{const X=202+k*38,h=k===1;if(h)anRR(x,X-19,204,38,44,8,'#ffb84d');anT(x,a,X,222,{z:13,c:h?'#1d1d22':'#bbb'});anT(x,b,X,240,{z:12,c:h?'#1d1d22':'#fff'});});return;}
  anTop(x,i?3:2+ez(u*1.5),i?t*0.35:0,{dial:!i,wheel:!!i});if(i)anScreen(x,s,'f: oto',true,false);}
});
Object.assign(DUR,{yakin:[1,1.8,1.6],mm:[3,1,2.2,1,1],kadran:[1,1.6,1,1,1],kadranS:[1.6,1,1]});
Object.assign(R,{
 anlat(s){let i=0,t0=0;const n=s.beats.length,still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="${esc(s.h)}: makinenin kesiti"></canvas></div><div class="and" aria-hidden="true">${s.beats.map(()=>'<i></i>').join('')}</div><p class="ant" id="ant" aria-live="polite"></p><div id="anp"></div>`;
  /* the first frame's timestamp can be earlier than t0 (it is the frame start), so time is clamped at 0; the next frame is booked before drawing */
  const loop=now=>{if(!$('anc'))return;if(!still)raf=requestAnimationFrame(loop);const el=Math.max(0,(now-t0)/1000),x=hi2('anc');panelBg(x,480,290);STORY[s.story](x,i,still?1:Math.min(1,el/DUR[s.story][i]),still?0.9:el);};
  const show=()=>{cancelAnimationFrame(raf);const b=s.beats[i];t0=performance.now();$('ant').innerHTML=fmt(b.b);stage.querySelectorAll('.and i').forEach((e,k)=>e.className=k<=i?'on':'');
   $('anp').innerHTML=b.p?shotsH(b.p,'anq'):'';if(b.p)shotsR(b.p,'anq');raf=requestAnimationFrame(loop);
   bar({alt:i?{l:'Geri',on:()=>{i--;show();}}:null,main:{l:i<n-1?'İleri':'Devam',on:()=>{if(i<n-1){i++;show();}else pass();}}});};
  s._auto=()=>{i=n-1;show();};show();},
 parca(s){const Q=shuffle([['sensor','Işığı kaydeden yüzey hangisi?'],['diyafram','Büyüyüp küçülen delik hangisi?'],['perde','Deklanşöre basınca kısa süre açılan kapı hangisi?'],['lens','Işığı toplayan cam hangisi?']]),NM={lens:'lens',diyafram:'diyafram',perde:'perde',sensor:'sensör'},hit={lens:[190,246],diyafram:[247,300],perde:[360,399],sensor:[400,440]};let k=0,miss=0,done=[];
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="ant" id="pcq" aria-live="polite"></p><div class="dofw"><canvas id="pcc" width="480" height="290" aria-label="Makinenin kesiti: parçaya dokun"></canvas></div><p class="note" id="pcn"></p>`;
  const draw=()=>{const x=hi2('pcc');panelBg(x,480,290);anFriend(x,96,150,1.55);anCam(x,{lab:done,h:20});$('pcq').innerHTML=k<4?`<b>${Q[k][1]}</b> Çizimde dokun.`:'Dört parçayı da tanıdın.';};
  const ans=p=>{if(k>=4)return;const ok=p===Q[k][0];if(ok){done.push(p);k++;$('pcn').textContent='';ding(1);}else{miss++;buzz();$('pcn').textContent=`Orası ${NM[p]}.`;}draw();
   if(k>=4){cur.tot++;if(!miss)cur.ok++;cur.xp+=15;cur.done++;upd();bar({fb:{ok:true,t:miss?'Tamam!':'Hepsi ilk seferde!',x:'Bundan sonra bir ayarı değiştirdiğinde makinenin içinde neyin kıpırdadığını biliyorsun.'},main:{l:'Devam',on:next}});}};
  $('pcc').onpointerdown=e=>{const b=$('pcc').getBoundingClientRect(),X=(e.clientX-b.left)/b.width*480,Y=(e.clientY-b.top)/b.height*290;if(Y<80||Y>228)return;for(const p in hit)if(X>=hit[p][0]&&X<=hit[p][1])return ans(p);};
  s._auto=()=>{while(k<4)ans(Q[k][0]);};bar({main:{l:'Devam',dis:true,on:()=>{}}});draw();},
 cift(s){choice(s.o,s.a,s.ex,`<h2>${esc(s.q)}</h2>${shotsH(s.p,'cfq')}`,()=>shotsR(s.p,'cfq'));}
});
HERO.cam={html:()=>`<div class="hcam"><canvas id="cvh" width="${CW}" height="${CH}"></canvas></div>`,bind:()=>camRender($('cvh'),'portre',camState({body:'ff',set:{f:1.8,s:'1/500',iso:100,fl:85}}))};
