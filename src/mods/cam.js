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
    p:v.p||null,gap:v.gap??null,comp:nearL(CC,v.comp||0),fo:v.fo||null,mt:v.mt||null,tri:!!v.tri,stab:!!v.stab,pan:!!v.pan,nd:!!v.nd,pm:!!v.pm,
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
  const fd=o.p+layZ(fo,st);o.fd=fd;const m={err:o.err,iso:o.iso,N:o.N,t:o.t,fl:o.fl,fo:fo.id,bl:{},mv:{},sc:{}};
  const subj=sc.layers.find(L=>L.v);const subjPx=subj?subj.v*subj.ppm*(o.fl/(sc.f0||50))*(sc.p0/o.p)*o.t:0;
  sc.layers.forEach(L=>{const z=layZ(L,st),d=Math.max(0.2,o.p+z);m.sc[L.id]=(o.fl/(sc.f0||50))*(sc.p0+L.z)/d;m.bl[L.id]=blurPx(o,st,fd,d);
    m.mv[L.id]=st.pan?(L===subj?subjPx*0.04:subjPx):(L.v?L.v*L.ppm*m.sc[L.id]*o.t:0);});
  m.move=subj?m.mv[subj.id]:0;m.mvm=subj?(st.pan?subj.v*o.t*0.04:subj.v*o.t):0;m.bgmv=subj&&st.pan?subjPx:0;
  m.shake=st.tri?0:Math.max(0,120*o.t*(o.fl/50)/(st.stab?16:st.body==='phone'?4:1))*(st.pan?0.3:1);
  m.water=sc.water?sc.water*o.t:0;m.trail=sc.streak&&!sc.water?270*o.t:0;
  m.walk=sc.walkers?Math.min(...sc.walkers.map(w=>Math.abs(w[3])*sc.wppm*o.t)):0;
  m.maxbl=Math.max(...Object.values(m.bl));return m;}
/* render the photo into canvas cv; returns {o,m,H,clip} */
function camRender(cv,id,st){const sc=SCN[id];const o=camSolve(sc,st),m=camMetrics(sc,o,st),ls=sceneLayers(id);
  const fr=mk(),x=fr.getContext('2d'),cx=CW/2,cy=sc.hy;let subjMask=null;
  const place=(L,i)=>{const t=mk(),tx=t.getContext('2d'),k=m.sc[L.id];tx.setTransform(k,0,0,k,cx*(1-k),cy*(1-k));tx.drawImage(ls[i],-OX,-OY);return t;};
  sc.layers.forEach((L,i)=>{const t=place(L,i),b=st.pm?0:m.bl[L.id],mv=m.mv[L.id];
    if(st.pm&&L.z===0&&L.id!=='yol'&&L.id!=='tepe'&&L.id!=='kar')subjMask=t;
    if(mv>0.6){const u=mk();blurDraw(u.getContext('2d'),t,b);smear(x,u,(st.pan&&!L.v?-1:1)*mv,0);}else blurDraw(x,t,b);
    if(L.pts){const k=m.sc[L.id];x.save();x.globalCompositeOperation='lighter';
      for(const [px,py,r,c] of L.pts){const X=cx+(px-cx)*k,Y=cy+(py-cy)*k,R0=r*Math.max(0.6,k),Rd=Math.max(R0,b/2),a=Math.max(0.16,Math.min(1,(R0/Rd)**2*1.6));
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
  for(let v=0;v<256;v++){const lin=(v/255)**2.2*g;lut[v]=255*Math.min(1,lin)**(1/2.2);}
  const sig=1.1*Math.sqrt(o.iso/100)*(o.err<0?1+(-o.err)*0.15:1),R=rng(1234),H=new Array(64).fill(0);let clip=0;
  for(let p=0;p<d.length;p+=4){const n=(R()+R()+R()-1.5)*sig*1.6,cn=sig>5?(R()-0.5)*sig:0;
    d[p]=lut[d[p]]+n+cn;d[p+1]=lut[d[p+1]]+n;d[p+2]=lut[d[p+2]]+n-cn;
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
/* side view: aperture → light cone → focus point; green band = sharp zone; objects blur as the cone widens */
const DOFS={focus:{scene:'kafe',fl:50,iso:800,objs:[['bardak','Fincan','Fincana'],['kisi','Yüz','Yüze'],['duvar','Raflar','Raflara']],dmax:6.2},
  iris:{scene:'portre',fl:85,iso:100,objs:[['kisi','Yüz','Yüze'],['cali','Çalılar','Çalılara']],dmax:9}};
function glyph(x,id,cx,cy){x.save();if(id==='bardak'){x.fillStyle='#fff';x.strokeStyle='#6b4a32';x.lineWidth=2.5;x.beginPath();x.rect(cx-11,cy+10,22,20);x.fill();x.stroke();x.beginPath();x.arc(cx+13,cy+20,6,-1.4,1.4);x.stroke();x.fillStyle='#6b4a32';x.fillRect(cx-10,cy+11,20,4);x.fillRect(cx-16,cy+30,32,3);}
  else if(id==='kisi'){x.fillStyle='#7a3b5e';x.beginPath();x.moveTo(cx-17,cy+34);x.quadraticCurveTo(cx,cy+4,cx+17,cy+34);x.fill();x.fillStyle='#2a1a10';x.beginPath();x.arc(cx,cy-12,13,0,7);x.fill();x.fillStyle='#e2ad88';x.beginPath();x.arc(cx,cy-9,10,0,7);x.fill();}
  else if(id==='duvar'){x.fillStyle='#4b3526';x.fillRect(cx-14,cy-38,28,72);const cs=['#c0392b','#2e86c1','#d4ac0d','#27ae60'];for(let r=0;r<3;r++)for(let i=0;i<4;i++){x.fillStyle=cs[(i+r)%4];x.fillRect(cx-12+i*6,cy-34+r*24,5,18);}}
  else if(id==='cali'){x.fillStyle='#3f7a35';[[-10,-20,14],[8,-26,13],[0,-6,16],[-12,12,13],[10,14,14],[0,26,12]].forEach(([a,b,r])=>{x.beginPath();x.arc(cx+a,cy+b,r,0,7);x.fill();});}
  x.restore();}
function dofDraw(cv,mode,N,fo){const D=DOFS[mode],sc=SCN[D.scene],x=cv.getContext('2d'),W=cv.width,H=cv.height,yc=82,x0=104;
  const st={body:'ff'},o={fl:D.fl,N},p=sc.p0*D.fl/50,dist=id=>p+sc.layers.find(L=>L.id===id).z,fd=dist(fo),X=d=>x0+(W-30-x0)*Math.sqrt(d/D.dmax);
  x.clearRect(0,0,W,H);x.fillStyle='#f7f3ec';x.fillRect(0,0,W,H);
  /* sharp zone */
  let nr=null,fr=null;for(let d=0.2;d<=D.dmax;d+=0.01){if(blurPx(o,st,fd,d)<=2.4){if(nr==null)nr=d;fr=d;}}
  x.fillStyle='rgba(70,170,90,.22)';x.fillRect(X(nr),8,Math.max(2,X(fr)-X(nr)),H-44);
  x.fillStyle='#2f7d43';x.font='700 12px system-ui';x.textAlign='center';x.fillText('netlik bölgesi',Math.min(W-50,Math.max(X(nr)+40,(X(nr)+X(fr))/2)),20);
  /* aperture: iris seen face-on */
  const R=34,cx=46,r=Math.max(1.6,R*0.9*1.4/N);x.fillStyle='#2b2b31';x.beginPath();x.arc(cx,yc,R+6,0,7);x.fill();
  x.fillStyle='#ffe9a8';x.beginPath();for(let i=0;i<6;i++){const a=i*Math.PI/3+0.3;x[i?'lineTo':'moveTo'](cx+r*Math.cos(a),yc+r*Math.sin(a));}x.closePath();x.fill();
  x.strokeStyle='#55555f';x.lineWidth=1;for(let i=0;i<6;i++){const a=i*Math.PI/3+0.3;x.beginPath();x.moveTo(cx+r*Math.cos(a),yc+r*Math.sin(a));x.lineTo(cx+(R+5)*Math.cos(a+0.9),yc+(R+5)*Math.sin(a+0.9));x.stroke();}
  x.fillStyle='#1d1d22';x.font='800 13px system-ui';x.fillText(fLab(N),cx,yc+R+24);x.font='600 11px system-ui';x.fillStyle='#6b645c';x.fillText('diyafram',cx,yc+R+38);
  /* light cone through the hole, meeting at the focus distance */
  const a=r,xf=X(fd);x.fillStyle='rgba(255,196,60,.28)';x.strokeStyle='rgba(220,150,20,.8)';x.lineWidth=1.5;
  const end=W-6,k=(end-xf)/(xf-x0);x.beginPath();x.moveTo(x0-14,yc-a);x.lineTo(xf,yc);x.lineTo(end,yc+a*k);x.lineTo(end,yc-a*k);x.lineTo(xf,yc);x.lineTo(x0-14,yc+a);x.closePath();x.fill();
  x.beginPath();x.moveTo(x0-14,yc-a);x.lineTo(end,yc+a*k);x.moveTo(x0-14,yc+a);x.lineTo(end,yc-a*k);x.stroke();
  x.strokeStyle='#ccbfae';x.beginPath();x.moveTo(x0-14,H-34);x.lineTo(W-8,H-34);x.stroke();
  /* objects, blurred as much as the photo blurs them */
  const res=[];D.objs.forEach(([id,lab])=>{const d=dist(id),b=blurPx(o,st,fd,d),ok=b<=2.4,gx=X(d);res.push([lab,ok]);
    const g=mk(80,110),gc=g.getContext('2d');gc.translate(40,55);gc.scale(1.25,1.25);glyph(gc,id,0,0);x.save();if(hasFilter())x.filter=`blur(${Math.min(7,b*0.35).toFixed(1)}px)`;x.drawImage(g,gx-40,yc-55);x.restore();
    x.fillStyle=ok?'#2f7d43':'#a0522d';x.font='800 12px system-ui';x.fillText((ok?'✓ ':'')+lab,gx,H-18);x.font='600 11px system-ui';x.fillText(fmtN(Math.round(d*10)/10)+' m',gx,H-5);});
  return res;}
W.dof={html:s=>{const D=DOFS[s.mode||'focus'];return `<div class="dofw"><canvas id="dfd" width="480" height="190" aria-label="Yandan görünüş: diyafram, ışık konisi ve netlik bölgesi"></canvas>
  ${s.mode==='iris'?`<div class="dial"><label for="dfs">Diyafram</label><input type="range" id="dfs" min="0" max="${CF.length-1}" step="1" value="1"><output id="dfo"></output></div>`
   :`<div class="dfb">${'<span class="dfl">Netle:</span>'+D.objs.map(([id,l])=>`<button class="toggle tri" data-id="${id}" aria-pressed="false">${esc(l)}</button>`).join('')}</div>`}
  <div class="lcd"><canvas id="dfp" width="${CW}" height="${CH}"></canvas></div></div>`;},
 bind:s=>{const mode=s.mode||'focus',D=DOFS[mode];let N=1.8,fo=mode==='iris'?'kisi':'bardak';
  const go=()=>{dofDraw($('dfd'),mode,N,fo);camRender($('dfp'),D.scene,camState({body:'ff',mode:'A',set:{f:N,iso:D.iso,fl:D.fl,fo,tri:true}}));
    if($('dfo'))$('dfo').textContent=fLab(N);document.querySelectorAll('.dfb button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.id===fo));};
  const sl=$('dfs');if(sl)sl.oninput=()=>{N=CF[+sl.value];go();};
  document.querySelectorAll('.dfb button').forEach(b=>b.onclick=()=>{fo=b.dataset.id;go();});go();}};
/* lens: what the mm number does, seen from above, standing still */
W.fov={html:()=>`<div class="dofw"><canvas id="fvd" width="480" height="170" aria-label="Yukarıdan görünüş: lensin görüş açısı"></canvas>
  <div class="dial"><label for="fvs">Lens</label><input type="range" id="fvs" min="0" max="${FLS.length-1}" step="1" value="0"><output id="fvo"></output></div>
  <div class="lcd"><canvas id="fvp" width="${CW}" height="${CH}"></canvas></div></div>`,
 bind:()=>{const go=()=>{const fl=FLS[+$('fvs').value],x=$('fvd').getContext('2d'),W=480,H=170,cx=240,cy=H-20,th=Math.atan(18/fl),deg=Math.round(2*th*180/Math.PI);
   x.clearRect(0,0,W,H);x.fillStyle='#f7f3ec';x.fillRect(0,0,W,H);const L=170;
   x.fillStyle='rgba(255,196,60,.3)';x.strokeStyle='rgba(220,150,20,.9)';x.lineWidth=1.5;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx-L*Math.tan(th),cy-L);x.lineTo(cx+L*Math.tan(th),cy-L);x.closePath();x.fill();x.stroke();
   x.fillStyle='#1d1d22';x.fillRect(cx-12,cy,24,12);x.fillStyle='#55555f';x.fillRect(cx-5,cy-6-fl/16,10,6+fl/16);
   x.fillStyle='#c0392b';x.beginPath();x.arc(cx-8,cy-52,7,0,7);x.fill();x.fillStyle='#1d1d22';x.font='700 11px system-ui';x.textAlign='left';x.fillText('arkadaşın',cx+2,cy-48);
   x.fillStyle='#8a7a64';x.fillRect(cx+30,8,8,16);x.fillText('kule, 400 m',cx+44,20);
   x.textAlign='left';x.font='800 13px system-ui';x.fillStyle='#1d1d22';x.fillText(fl+' mm',12,22);x.font='600 12px system-ui';x.fillStyle='#6b645c';x.fillText('görüş açısı '+deg+'°',12,40);
   const tel=fl===24?'telefonun 1× kamerası ≈ 26 mm':fl===85?'telefonun 3× kamerası ≈ 77 mm':'';if(tel)x.fillText(tel,12,58);
   $('fvo').textContent=fl+' mm';camRender($('fvp'),'kule',camState({body:'ff',mode:'A',set:{f:8,iso:100,fl,p:1.3,tri:true}}));};
  $('fvs').oninput=go;go();}};
/* one stop apart: slide the same frame from −2 to +2 */
W.stops={html:()=>`<div class="dofw"><div class="lcd"><canvas id="sto" width="${CW}" height="${CH}"></canvas></div>
  <div class="dial"><label for="sts">Işık</label><input type="range" id="sts" min="0" max="4" step="1" value="2"><output id="stt"></output></div></div>`,
 bind:()=>{const lab=['−2 durak: ¼ ışık','−1 durak: ½ ışık','0: doğru pozlama','+1 durak: 2 kat ışık','+2 durak: 4 kat ışık'];
  const go=()=>{const c=+$('sts').value-2;$('stt').textContent=lab[c+2];camRender($('sto'),'portre',camState({body:'ff',mode:'A',set:{f:2.8,iso:100,fl:85,comp:c}}));};$('sts').oninput=go;go();}};
/* the f-number row, holes drawn to scale */
W.irisrow={html:()=>`<canvas class="irow" id="irw" width="480" height="120" aria-label="Diyafram dizisi: delikler gerçek oranlarında"></canvas>`,
 bind:()=>{const x=$('irw').getContext('2d'),lt=['1','½','¼','⅛','1/16','1/32','1/64','1/128','1/256'];x.textAlign='center';
  [1.4,2,2.8,4,5.6,8,11,16,22].forEach((N,i)=>{const cx=28+i*53,cy=50,R=23,r=Math.max(1,R*1.4/N);x.fillStyle='#2b2b31';x.beginPath();x.arc(cx,cy,R+2,0,7);x.fill();x.fillStyle='#ffe9a8';x.beginPath();x.arc(cx,cy,r,0,7);x.fill();
   x.fillStyle='#1d1d22';x.font='800 12px system-ui';x.fillText(fLab(N),cx,cy+R+18);x.fillStyle='#6b645c';x.font='600 11px system-ui';x.fillText(lt[i],cx,cy+R+34);x.fillText(i?'':'ışık',cx,12);});}};
W.shot={html:s=>`<div class="shots">${s.shots.map((x,i)=>`<figure><div class="lcd"><canvas id="wsh${i}" width="${CW}" height="${CH}"></canvas></div><figcaption>${fmt(x.cap||'')}</figcaption></figure>`).join('')}</div>`,
  bind:s=>s.shots.forEach((x,i)=>camRender($('wsh'+i),x.scene||s.scene,camState(Object.assign({scene:x.scene||s.scene},x))))};
W.cam={html:s=>camUI(Object.assign({scene:'portre',ctl:['s','f','iso','focus']},s),'w'),bind:s=>camBind(Object.assign({scene:'portre',ctl:['s','f','iso','focus']},s),'w')};
HERO.cam={html:()=>`<div class="hcam"><canvas id="cvh" width="${CW}" height="${CH}"></canvas></div>`,bind:()=>camRender($('cvh'),'portre',camState({body:'ff',set:{f:1.8,s:'1/500',iso:100,fl:85}}))};
