/* ── sahne: the guided explanation every course uses ─────────────────────────
   Step {t:'anlat', h, beats:[beat, …]}; one tap = one beat = one idea, one or two sentences.
     beat.b   the sentence (≤ 210 characters)
     beat.a   actors on the 480×290 stage, as changes to the previous beat: {id:{k:'kisi',x,y,…}} adds or moves
              (numbers glide), {id:null} removes. beat.yeni:1 clears the stage first.
     beat.g   a real picture (name in courses/gorsel) instead of the stage; z:[x,y,scale] glides to a detail
              (x,y 0–1), m:[[x,y,'label'],…] points at things. Credits come from courses/gorsel/kaynak.json.
     beat.f   'gri' fades the picture to grey
     beat.p   rendered camera photos (Fotoğraf course only)
     s.story  a hand-written drawing from STORY instead of actors
   Actor fields: k kind, x y position, s scale, r rotation (degrees), o opacity, c colour, t text, z layer order,
   an idle motion: salla (sway) | zipla (bounce) | nabiz (pulse) | don (spin); f:{…} where a new actor starts from.
   Kinds are the keys of ACT; a course module may add its own.                                                  */
const IMGS=/*@IMGS*/{};
const imgSrc=n=>(IMGS[n]||{}).u||'';
const SKIN={a:'#e2ad88',b:'#c98a5e',c:'#8a5a3a',d:'#f0c8a8'};
/* no drawn text may come out smaller than about 9 px on a 360 px phone, however far its actor is scaled down */
const azP=(x,z)=>{if(x._kucuk)return z;const t=x.getTransform?x.getTransform():{a:1,b:0},W=x.canvas.width,k=Math.hypot(t.a,t.b)*344/W;return k>0.05?Math.max(z,9/k):z;};
const aT=(x,s,X,Y,z,c,al,w)=>{z=azP(x,z||16);x.font=`${w||800} ${z||16}px Nunito,system-ui`;x.textAlign=al||'center';x.fillStyle=c||'#1d1d22';String(s).split('\n').forEach((l,i)=>x.fillText(l,X,Y+i*(z||16)*1.2));};
const aR=(x,a,b,w,h,r,c)=>{x.fillStyle=c;x.beginPath();x.roundRect(a,b,w,h,r);x.fill();};
const aP=(x,c,p)=>{x.fillStyle=c;x.beginPath();p.forEach(([a,b],i)=>x[i?'lineTo':'moveTo'](a,b));x.closePath();x.fill();};
const aL=(x,c,w,p)=>{x.strokeStyle=c;x.lineWidth=w;x.lineCap='round';x.lineJoin='round';x.beginPath();p.forEach(([a,b],i)=>x[i?'lineTo':'moveTo'](a,b));x.stroke();};
const aE=(x,c,a,b,w,h)=>{x.fillStyle=c;x.beginPath();x.ellipse(a,b,w,h||w,0,0,7);x.fill();};
const aHead=(x,X,Y,c)=>{x.fillStyle=c;};
/* every kind draws around (0,0); people and buildings stand on y=0 */
const ACT={
 yazi:(x,a)=>aT(x,a.t,0,0,a.z1||18,a.c,a.al,a.w1),
 kutu:(x,a)=>{const w=a.w||120,h=a.h||44;aR(x,-w/2,-h/2,w,h,10,a.c||'#fff');x.strokeStyle=a.cc||'#cbbfae';x.lineWidth=2;x.stroke();const L=String(a.t||'').split('\n');let z=a.z1||16;x.font=`800 ${z}px Nunito,system-ui`;const en=Math.max(...L.map(l=>x.measureText(l).width));if(en>w-10)z*=(w-10)/en;L.forEach((l,i)=>aT(x,l,0,(i-(L.length-1)/2)*z*1.2+z*0.35,z,a.tc));},
 ok:(x,a)=>{const X=a.x2-a.x,Y=a.y2-a.y,k=a.k1??1,d=Math.hypot(X,Y)*k,c=a.c||'#b85a00',w=a.w||4;if(d<6)return;const g=Math.atan2(Y,X);x.save();x.rotate(g);if(a.dash)x.setLineDash([9,7]);aL(x,c,w,[[0,0],[d-w*2,0]]);x.setLineDash([]);aP(x,c,[[d,0],[d-w*3.4,-w*2],[d-w*3.4,w*2]]);if(a.iki)aP(x,c,[[0,0],[w*3.4,-w*2],[w*3.4,w*2]]);x.restore();if(a.t)aT(x,a.t,X/2+(a.tx||0),Y/2-9+(a.ty||0),a.z1||15,a.tc||c);},
 cizgi:(x,a)=>{if(a.dash)x.setLineDash([7,6]);aL(x,a.c||'#a89a86',a.w||3,[[0,0],[a.x2-a.x,a.y2-a.y]]);x.setLineDash([]);if(a.t)aT(x,a.t,(a.x2-a.x)/2,(a.y2-a.y)/2-8,a.z1||14,a.c||'#6b645c');},
 daire:(x,a)=>{aE(x,a.c||'#e07b00',0,0,a.w||20);if(a.t)aT(x,a.t,0,(a.z1||16)*0.35,a.z1||16,a.tc||'#fff');},
 halka:(x,a)=>{x.strokeStyle=a.c||'#e07b00';x.lineWidth=a.h||5;x.beginPath();x.arc(0,0,a.w||24,0,7);x.stroke();},
 cubuk:(x,a)=>{const w=a.w||46,h=a.h||0;aR(x,-w/2,-h,w,h,3,a.c||'#e07b00');if(a.d!=null)aT(x,a.d,0,-h-9,a.z1||17,a.tc);if(a.t)aT(x,a.t,0,20,15,'#6b645c');},
 zemin:(x,a)=>aR(x,-480,0,960,a.h||120,0,a.c||'#d9cdb4'),
 fon:(x,a)=>aR(x,-240,-145,480,290,0,a.c||'#e9f1f7'),
 /* a person from head to feet, 110 tall at s=1. o1: sapka|tac|fotr|kasket|migfer|esarp|bere|asci; kad: skirt; yuz: mutlu|uzgun|saskin; el: raised arm */
 kisi:(x,a)=>{const sk=SKIN[a.ten]||SKIN.a,c=a.c||'#3f6fa8',hr=a.sac||'#3a2416',st=a.adim?Math.sin((a.T||0)*7)*9:4,lg=a.pc||'#33353d';if(a.boy==='cocuk')x.scale(0.66,0.66);
   if(a.kad){aP(x,c,[[-9,-62],[9,-62],[19,-18],[-19,-18]]);aL(x,sk,6,[[-6,-18],[-6,-3]]);aL(x,sk,6,[[6,-18],[6,-3]]);aR(x,-11,-4,9,5,2,'#33353d');aR(x,2,-4,9,5,2,'#33353d');}
   else{aL(x,lg,10,[[-2,-44],[-st,-4]]);aL(x,lg,10,[[2,-44],[st,-4]]);aR(x,-st-7,-5,13,6,2,'#1d1d22');aR(x,st-5,-5,13,6,2,'#1d1d22');}
   aR(x,-13,-78,26,38,9,c);if(a.ceket){aP(x,'#fff',[[-5,-78],[5,-78],[0,-62]]);aL(x,'#8a2c22',3,[[0,-75],[0,-62]]);}if(a.onluk)aR(x,-9,-66,18,30,4,'#f4efe6');
   aL(x,c,7,[[-12,-73],[-17,-55],[-14,-42]]);aE(x,sk,-14,-40,4);
   if(a.el){aL(x,c,7,[[12,-73],[21,-84],[25,-98]]);aE(x,sk,26,-101,4);}else{aL(x,c,7,[[12,-73],[17,-55],[14,-42]]);aE(x,sk,14,-40,4);}
   aR(x,-4,-84,8,9,2,sk);if(a.uzun){aE(x,hr,0,-95,16,17);aR(x,-16,-96,32,24,6,hr);aR(x,-7,-87,14,17,4,sk);}else aE(x,hr,0,-98,14,14);aE(x,sk,0,-94,11.5,13);if(a.uzun)aP(x,hr,[[-12,-97],[-9,-107],[3,-110],[12,-104],[12,-97],[4,-103]]);
   aE(x,'#1d1d22',-4,-95,1.5);aE(x,'#1d1d22',4,-95,1.5);x.strokeStyle='#8a4a3a';x.lineWidth=1.6;x.beginPath();if(a.yuz==='uzgun')x.arc(0,-83.5,3.5,3.6,5.8);else if(a.yuz==='saskin')x.arc(0,-87,2.2,0,7);else if(a.yuz==='duz'){x.moveTo(-3,-86.5);x.lineTo(3,-86.5);}else x.arc(0,-90,4,0.5,2.6);x.stroke();
   if(a.sakal)aE(x,hr,0,-84,8,6);
   const H=a.sapka;if(H==='tac'){aR(x,-13,-112,26,9,1,a.sc||'#e0b52c');for(const X of [-13,-4,5])aP(x,a.sc||'#e0b52c',[[X,-111],[X+8,-111],[X+4,-121]]);aE(x,'#c8372d',0,-107,2.5);}else if(H==='fotr'){aR(x,-19,-107,38,4,2,a.sc||'#3a3230');aR(x,-11,-119,22,14,4,a.sc||'#3a3230');}else if(H==='silindir'){aR(x,-17,-107,34,4,2,'#1d1d22');aR(x,-11,-130,22,24,2,'#1d1d22');}else if(H==='kasket'){aE(x,a.sc||'#5a5046',0,-105,14,6);aR(x,2,-104,17,3,1,a.sc||'#5a5046');}else if(H==='migfer'){x.fillStyle=a.sc||'#5a6a4a';x.beginPath();x.arc(0,-100,15,Math.PI,0);x.fill();aR(x,-17,-101,34,4,2,a.sc||'#5a6a4a');}else if(H==='fes'){aP(x,a.sc||'#a8281e',[[-12,-104],[12,-104],[9,-123],[-9,-123]]);aL(x,'#1d1d22',2,[[0,-123],[11,-121],[12,-111]]);}else if(H==='sarik'){aE(x,a.sc||'#f4efe2',0,-108,18,9);aE(x,a.sc||'#fffaf0',0,-114,13,8);aL(x,'#d6cdb8',2,[[-14,-106],[12,-114]]);}else if(H==='kalpak'){aP(x,a.sc||'#3a332c',[[-14,-102],[14,-102],[11,-120],[-11,-120]]);}else if(H==='asci'){aR(x,-10,-112,20,10,2,'#fff');aE(x,'#fff',0,-116,14,8);}else if(H==='esarp'){x.fillStyle=a.sc||'#b0563a';x.beginPath();x.arc(0,-97,15.5,Math.PI*1.08,Math.PI*1.92);x.fill();aR(x,-15.5,-101,5,16,2,a.sc||'#b0563a');aR(x,10.5,-101,5,16,2,a.sc||'#b0563a');}
   if(a.t)aT(x,a.t,0,19,15,a.tc||'#1d1d22');},
 kalabalik:(x,a)=>{const n=Math.round(a.n||12),cs=['#5b6b8c','#8a5a4a','#6a7a4a','#7a5a7a','#4a6a7a'];for(let i=0;i<n;i++){const X=(i-(n-1)/2)*(a.w||17),Y=(i%3)*-5;aR(x,X-7,Y-30,14,30,5,a.c||cs[i%5]);aE(x,i%4?SKIN.a:SKIN.b,X,Y-37,6.5);aE(x,'#3a2416',X,Y-40,6,4);}if(a.t)aT(x,a.t,0,20,15);},
 ev:(x,a)=>{aR(x,-34,-46,68,46,2,a.c||'#d9b98a');aP(x,a.cc||'#a34a32',[[-42,-44],[0,-80],[42,-44]]);aR(x,-8,-26,16,26,2,'#6b4a32');for(const X of [-26,14])aR(x,X,-36,12,12,1,a.isik?'#ffd97a':'#8fb6d6');if(a.t)aT(x,a.t,0,20,15);},
 bina:(x,a)=>{const w=a.w||60,h=a.h||110;aR(x,-w/2,-h,w,h,2,a.c||'#8f9bab');for(let r=0;r<Math.floor((h-16)/20);r++)for(let k=0;k<Math.floor((w-8)/15);k++)aR(x,-w/2+8+k*15,-h+10+r*20,8,11,1,a.isik?'#ffd97a':'#d3e2ee');if(a.t)aT(x,a.t,0,20,15);},
 banka:(x,a)=>{aP(x,a.c||'#cfc4ae',[[-52,-62],[0,-92],[52,-62]]);aR(x,-52,-64,104,8,0,'#b8ab92');for(let i=0;i<5;i++)aR(x,-46+i*21,-56,9,46,1,'#e6dcc8');aR(x,-54,-10,108,10,0,'#b8ab92');aT(x,a.ad||'BANKA',0,-67,12,'#5a4a32');if(a.t)aT(x,a.t,0,20,15);},
 fabrika:(x,a)=>{const c=a.c||'#a8604a';aR(x,-56,-44,112,44,0,c);for(let i=0;i<3;i++)aP(x,c,[[-56+i*37,-44],[-56+i*37,-66],[-19+i*37,-44]]);aR(x,30,-104,15,64,0,'#7a4636');for(let i=0;i<5;i++)aR(x,-48+i*21,-30,11,13,1,a.o1===0?'#4a4038':'#ffd97a');if(a.duman!==0)for(let i=0;i<3;i++){const u=((a.T||0)*0.35+i/3)%1;x.globalAlpha*=1;x.save();x.globalAlpha=(a.O??1)*(1-u)*0.6;aE(x,'#8a8f96',38+u*26,-108-u*44,7+u*12);x.restore();}if(a.t)aT(x,a.t,0,20,15);},
 para:(x,a)=>{const n=Math.max(0,Math.round(a.n??5));for(let i=0;i<n;i++){const col=Math.floor(i/10),y=-(i%10)*6-5,X=col*36-(Math.ceil(n/10)-1)*18;aE(x,'#b8860b',X,y+2.5,16,6);aE(x,'#f2c230',X,y,16,6);}if(a.t)aT(x,a.t,0,20,15);},
 banknot:(x,a)=>{aR(x,-34,-17,68,34,4,a.c||'#7fa878');x.strokeStyle='#4a7048';x.lineWidth=2;x.strokeRect(-29,-12,58,24);aE(x,'#dfeadb',0,0,9);aT(x,a.t||'100',0,5,12,'#33553a');},
 belge:(x,a)=>{const w=a.w||62,h=a.h||80;aR(x,-w/2,-h/2,w,h,4,a.c||'#fffdf6');x.strokeStyle='#cbbfae';x.lineWidth=1.5;x.stroke();const z=a.z1||12,n=a.t?String(a.t).split('\n').length:1,e=n>1?(n-1)*z*1.25+z*0.35:0;if(a.t)aT(x,a.t,0,-h/2+20+(n>1?z*0.35:0),z);for(let i=0;i<4&&-h/2+36+e+i*11<h/2;i++)aR(x,-w/2+9,-h/2+32+e+i*11,w-18-(i%2)*10,3.5,1,'#c9bfae');if(a.muhur)aE(x,'#c0392b',w/2-14,h/2-14,8);},
 gazete:(x,a)=>{const w=a.w||150,h=a.h||104;aR(x,-w/2,-h/2,w,h,2,'#f6efdd');x.strokeStyle='#b8ab92';x.lineWidth=1.5;x.stroke();aT(x,a.ust||'GAZETE',0,-h/2+17,12,'#6b645c');aL(x,'#1d1d22',1.5,[[-w/2+8,-h/2+23],[w/2-8,-h/2+23]]);aT(x,a.t||'',0,-h/2+43,a.z1||17,'#1d1d22');const n=String(a.t||'').split('\n').length;for(let i=0;i<4;i++)for(const X of [-w/2+9,4])aR(x,X,-h/2+38+n*18+i*8,w/2-16,3,1,'#cfc3ab');},
 agac:(x,a)=>{aR(x,-5,-36,10,36,2,'#5a3d26');for(const [X,Y,r] of [[-17,-44,18],[17,-46,18],[0,-66,22],[0,-42,18]])aE(x,a.c||'#4f8a43',X,Y,r);if(a.t)aT(x,a.t,0,20,15);},
 gemi:(x,a)=>{const c=a.c||'#6b4a32';aP(x,c,[[-52,-20],[56,-20],[42,2],[-40,2]]);if(a.yelken!==0){aL(x,'#4a3222',4,[[0,-20],[0,-88]]);aP(x,a.cc||'#f4efe2',[[5,-84],[46,-32],[5,-30]]);aP(x,a.cc||'#e6dfce',[[-5,-78],[-38,-32],[-5,-30]]);}else{aR(x,-24,-44,46,24,2,'#e6dfce');aR(x,-4,-66,13,24,1,'#c0392b');}if(a.t)aT(x,a.t,0,24,15);},
 kamyon:(x,a)=>{aR(x,-50,-42,62,32,3,a.c||'#7a8a5a');aR(x,14,-34,28,24,4,a.cc||'#5a6a42');aR(x,22,-30,15,10,2,'#bcd9f5');for(const X of [-34,-8,28]){aE(x,'#1d1d22',X,-8,9);aE(x,'#8a8f96',X,-8,4);}if(a.t)aT(x,a.t,0,20,15);},
 tren:(x,a)=>{aR(x,-60,-40,74,28,3,a.c||'#8a3a2a');aR(x,16,-52,30,40,3,'#3a3230');aR(x,24,-46,14,12,2,'#bcd9f5');aR(x,-50,-58,12,20,2,'#3a3230');for(const X of [-46,-22,2,28]){aE(x,'#1d1d22',X,-8,8);}if(a.t)aT(x,a.t,0,20,15);},
 ucak:(x,a)=>{aE(x,a.c||'#aab4be',0,0,46,9);aP(x,a.cc||'#8a96a2',[[-6,2],[12,2],[-10,26],[-20,26]]);aP(x,a.cc||'#8a96a2',[[-42,0],[-30,0],[-44,-20],[-52,-20]]);for(let i=0;i<5;i++)aE(x,'#3a5a7a',-18+i*10,-2,2);if(a.t)aT(x,a.t,0,-16,14);},
 cuval:(x,a)=>{aE(x,a.c||'#c9a97a',0,-20,20,21);aR(x,-8,-46,16,9,3,a.c||'#c9a97a');aL(x,'#7a5a32',3,[[-9,-38],[9,-38]]);if(a.t)aT(x,a.t,0,-14,13,'#4a3218');},
 komur:(x,a)=>{const R=rng(3),n=Math.round(a.n||16);for(let i=0;i<n;i++){const row=Math.floor(i/6);aE(x,['#2b2b31','#3a3a42','#1d1d22'][i%3],(i%6-2.5)*13+row*5+R()*4,-6-row*10,9,7);}if(a.t)aT(x,a.t,0,20,15);},
 ekmek:(x,a)=>{aE(x,'#c98a45',0,-14,30,15);aE(x,'#dba45e',0,-18,26,10);for(const X of [-12,0,12])aL(x,'#a86a2c',2.5,[[X-4,-22],[X+4,-13]]);if(a.t)aT(x,a.t,0,20,15);},
 terazi:(x,a)=>{const g=(a.eg||0)*Math.PI/180;aR(x,-26,-6,52,6,2,'#6b5a42');aL(x,'#6b5a42',6,[[0,-6],[0,-94]]);x.save();x.translate(0,-94);x.rotate(g);aL(x,'#8a7452',5,[[-70,0],[70,0]]);x.restore();for(const s of [-1,1]){const X=s*70*Math.cos(g),Y=-94+s*70*Math.sin(g);aL(x,'#8a7452',1.5,[[X,Y],[X-20,Y+36]]);aL(x,'#8a7452',1.5,[[X,Y],[X+20,Y+36]]);x.fillStyle='#c9a24a';x.beginPath();x.ellipse(X,Y+37,25,8,0,0,Math.PI);x.fill();const t=s<0?a.sol:a.sag;if(t)aT(x,t,X,Y+30,14);}},
 saat:(x,a)=>{const w=a.w||34;aE(x,'#33353d',0,0,w+4);aE(x,'#fff',0,0,w);for(let i=0;i<12;i++){const g=i*Math.PI/6;aL(x,'#8a8f96',2,[[Math.sin(g)*w*0.82,-Math.cos(g)*w*0.82],[Math.sin(g)*w*0.93,-Math.cos(g)*w*0.93]]);}const h=a.n||0;for(const [g,l,q] of [[h/12,0.5,4],[h%1,0.75,3]])aL(x,'#1d1d22',q,[[0,0],[Math.sin(g*2*Math.PI)*w*l,-Math.cos(g*2*Math.PI)*w*l]]);if(a.t)aT(x,a.t,0,w+24,15);},
 carpi:(x,a)=>{const w=a.w||22;aL(x,a.c||'#c0392b',8,[[-w,-w],[w,w]]);aL(x,a.c||'#c0392b',8,[[w,-w],[-w,w]]);},
 tik:(x,a)=>{const w=a.w||20;aL(x,a.c||'#2f9a3a',8,[[-w,0],[-w*0.3,w*0.7],[w,-w*0.7]]);},
 balon:(x,a)=>{const L=String(a.t).split('\n'),z=a.z1||15,w=a.w||Math.max(...L.map(l=>l.length))*z*0.53+22,h=L.length*z*1.25+14;aR(x,-w/2,-h,w,h,10,a.c||'#fff');x.strokeStyle='#cbbfae';x.lineWidth=2;x.stroke();const d=(a.uc||0)*w*0.3;aP(x,a.c||'#fff',[[d-8,-2],[d+8,-2],[d+(a.uc||0)*8,12]]);L.forEach((l,i)=>aT(x,l,0,-h+z+5+i*z*1.25,z));},
 resim:(x,a)=>{const I=imgGet(a.n);if(!I)return;const w=a.w||140,h=w*I.height/I.width;x.drawImage(I,-w/2,-h/2,w,h);if(a.cer!==0){x.strokeStyle='#fff';x.lineWidth=4;x.strokeRect(-w/2,-h/2,w,h);}if(a.t)aT(x,a.t,0,h/2+18,14);}
};
const IMGC={};
function imgGet(n){let I=IMGC[n];if(!I){I=IMGC[n]=new Image();I.src=imgSrc(n);}return I.complete&&I.width?I:null;}
const AN={salla:(a,t)=>{a.r=(a.r||0)+Math.sin(t*2.2)*4;},zipla:(a,t)=>{a.y-=Math.abs(Math.sin(t*3.2))*7;},nabiz:(a,t)=>{a.s=(a.s??1)*(1+Math.sin(t*3.6)*0.05);},don:(a,t)=>{a.r=(a.r||0)+t*(a.hiz||60);},titre:(a,t)=>{a.x+=Math.sin(t*41)*1.6;a.y+=Math.cos(t*37)*1.3;}};
/* the full actor list of every beat (each beat only writes its changes) */
function sahneList(beats){let cur={};return beats.map(b=>{if(b.yeni)cur={};const n={};for(const k in cur)n[k]=cur[k];for(const k in b.a||{}){if(b.a[k]===null)delete n[k];else{const {f,...v}=b.a[k];n[k]=Object.assign({},b.a[k].k&&n[k]&&n[k].k!==b.a[k].k?{}:n[k],v);}}cur=n;return n;});}
function sahneDraw(x,L,i,beats,u,t){const now=L[i],prev=i?L[i-1]:{},e=ez(u*1.25),all=[];
  for(const id in now){const b=now[id],p=prev[id]&&prev[id].k===b.k&&!beats[i].yeni?prev[id]:null,st=(beats[i].a&&beats[i].a[id]&&beats[i].a[id].f)||null,from=p||(st?Object.assign({},b,st):null),q=Object.assign({},b);
    if(from)for(const k in b)if(typeof b[k]==='number'&&typeof from[k]==='number')q[k]=from[k]+(b[k]-from[k])*e;
    q.O=(q.o??1)*(p?1:Math.min(1,u*2.2));if(b.k==='ok'&&!p)q.k1=e;q.T=t;all.push(q);}
  for(const id in prev)if(!now[id]&&!beats[i].yeni){const q=Object.assign({},prev[id]);q.O=(q.o??1)*(1-Math.min(1,u*2.5));if(q.O>0.02){q.T=t;all.push(q);}}
  all.sort((a,b)=>(a.z||0)-(b.z||0));
  for(const a of all){if(a.an&&AN[a.an])AN[a.an](a,t);x.save();x.globalAlpha=Math.max(0,Math.min(1,a.O));x.translate(a.x||0,a.y||0);if(a.r)x.rotate(a.r*Math.PI/180);const s=a.s??1;x.scale(a.ters?-s:s,s);try{ACT[a.k](x,a);}catch(err){}x.restore();}}
const credit=n=>{const c=IMGS[n];return c&&c.k?`<small class="krd">${esc(c.k)}</small>`:'';};
/* other ways to tell the same beats: s.bicim
     oku     one long page to scroll, picture after paragraph (b.t = sub-heading)
     kartlar a deck on the table, opened in any order (b.t = name on the card, b.i = small line)
     zaman   a year rail over one picture that changes (b.t = year or date)                                       */
const bcGor=(b,h)=>{if(!b.g)return'';const z=b.z||[0.5,0.5,1],lim=(z[2]-1)/2,sh=p=>Math.max(-lim,Math.min(lim,-z[2]*(p-0.5)))*100;return `<figure class="gfig"><div class="gin" style="transform:translate(${sh(z[0])}%,${sh(z[1])}%) scale(${z[2]})"><img src="${imgSrc(b.g)}" alt="${esc((IMGS[b.g]||{}).a||h)}"${b.f==='gri'?' style="filter:grayscale(1)"':''}>${(b.m||[]).map(([x,y,t])=>`<span class="gm${0.5+z[2]*(x-0.5)+sh(z[0])/100>0.52?' sol':''}" style="left:${x*100}%;top:${y*100}%;transform:scale(${1/z[2]})"><i></i>${t?`<b>${esc(t)}</b>`:''}</span>`).join('')}</div>${credit(b.g)}</figure>`;};
const bcBitir=()=>{pass();};
/* sound of one item: a named sound or a rhythm; a page that has any stops it when it moves on */
const bcSes=(b,S)=>{if(!S.beats.some(q=>q.ses))return;mzDur();const e=$('anp');if(!e)return;e.innerHTML='';if(typeof b.ses==='string'){e.innerHTML='<div class="dfb tnses"><button class="toggle" id="tns">▶ Dinle</button></div>';$('tns').onclick=()=>sesCal(b.ses);}else if(b.ses)mzDugme(e,b.ses);};
const BICIM={
 oku:s=>{const L=sahneList(s.beats);stage.innerHTML=`<article class="oku"><h2>${esc(s.h)}</h2>${s.beats.map((b,k)=>`<section>${b.t?`<h3>${esc(b.t)}</h3>`:''}${b.g?(k&&s.beats[k-1].g===b.g&&!b.m?'':bcGor(b,s.h)):Object.keys(L[k]).length&&(b.a||b.yeni)?`<div class="dofw anw"><canvas id="okc${k}" width="480" height="290" role="img" aria-label="${esc(b.t||s.h)}"></canvas></div>`:''}<p${k?'':' class="ilk"'}>${fmt(b.b)}</p></section>`).join('')}</article>`;const ok0=stage.firstChild;
  const ciz=()=>document.contains(ok0)&&s.beats.forEach((b,k)=>{if(!$('okc'+k))return;const x=hi2('okc'+k);panelBg(x,480,290);sahneDraw(x,[{},L[k]],1,[{},{}],1,0);});ciz();setTimeout(ciz,350);setTimeout(ciz,1400);
  bar({main:{l:'Okudum, devam',on:bcBitir}});},
 kartlar:s0=>{const g0=s0.giris?1:0,L=sahneList(s0.beats).slice(g0),s=Object.assign({},s0,{b:s0.b||(g0?s0.beats[0].b:''),beats:s0.beats.slice(g0)}),G=new Set();s.beats.forEach(b=>b.g&&imgGet(b.g));
  const masa=()=>{cancelAnimationFrame(raf);s0._geri=null;const r=s.beats.length-G.size;stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2><p class="lead">${fmt(s.b||'İstediğinden başla.')}</p><div class="dst">${s.beats.map((b,k)=>`<button data-k="${k}" class="${G.has(k)?'on':''}">${b.g?`<img src="${imgSrc(b.g)}" alt="">`:`<canvas id="dsc${k}" width="480" height="290" aria-hidden="true"></canvas>`}<b>${esc(b.t)}</b>${b.i?`<small>${esc(b.i)}</small>`:''}</button>`).join('')}</div>`;stage.querySelectorAll('.dst button').forEach(b=>b.onclick=()=>ac(+b.dataset.k));const d0=stage.querySelector('.dst'),kc=()=>document.contains(d0)&&s.beats.forEach((b,k)=>{if($('dsc'+k)){const x=hi2('dsc'+k);panelBg(x,480,290);sahneDraw(x,[{},L[k]],1,[{},{}],1,0);}});kc();setTimeout(kc,350);setTimeout(kc,1400);bar({main:{l:r?`${r} kart kaldı`:'Devam',dis:!!r,on:bcBitir}});};
  const ac=k=>{G.add(k);const b=s.beats[k];s0._geri=()=>{masa();return true;};stage.innerHTML=`<p class="kicker">${esc(b.i||s.h)}</p><h2 class="anh">${esc(b.t)}</h2>${b.g?bcGor(b,b.t):''}${b.g&&b.a?`<p class="ant" style="min-height:0">${fmt(b.b)}</p>`:''}${b.a||!b.g?'<div class="dofw anw"><canvas id="anc" width="480" height="290"></canvas></div>':''}${b.g&&b.a?'':`<p class="ant" style="min-height:0">${fmt(b.b)}</p>`}<div id="anp"></div>`;stage.scrollTop=0;bcSes(b,s);
   const cv=$('anc');if(cv){const t0=performance.now(),lp=n=>{if($('anc')!==cv)return;raf=requestAnimationFrame(lp);const e=Math.max(0,(n-t0)/1000),x=hi2('anc');panelBg(x,480,290);sahneDraw(x,[{},L[k]],1,[{},{}],Math.min(1,e/0.7),e);};raf=requestAnimationFrame(lp);}
   const nx=s.beats.findIndex((_,j)=>!G.has(j));bar({alt:{l:'Masaya dön',on:masa},main:nx<0?{l:'Devam',on:bcBitir}:{l:'Sıradaki kart',on:()=>ac(nx)}});};
  s0._auto=()=>{s.beats.forEach((_,k)=>G.add(k));masa();};masa();},
 zaman:s=>{const L=sahneList(s.beats),G=new Set(),n=s.beats.length;let i=0,o=-1,t0=0,vis='';s.beats.forEach(b=>b.g&&imgGet(b.g));const still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2><div class="dofw anw" id="anw"></div><div class="zmr" role="tablist">${s.beats.map((b,k)=>`<button role="tab" data-k="${k}">${esc(b.t)}</button>`).join('')}</div><p class="ant" id="ant" aria-live="polite"></p><div id="anp"></div>`;
  const lp=now=>{const cv=$('anc');if(!cv)return;raf=requestAnimationFrame(lp);const e=Math.max(0,(now-t0)/1000),x=hi2('anc');panelBg(x,480,290);sahneDraw(x,[o<0||s.beats[i].yeni?{}:L[o],L[i]],1,[{},{}],still?1:Math.min(1,e/1.3),still?0:e);};
  const go=k=>{o=G.size?i:-1;i=k;G.add(k);cancelAnimationFrame(raf);const b=s.beats[k];t0=performance.now();if(b.g){$('anw').innerHTML=bcGor(b,s.h);vis='g';}else{if(vis!=='c'){$('anw').innerHTML=`<canvas id="anc" width="480" height="290" role="img" aria-label="${esc(b.t)}"></canvas>`;vis='c';o=-1;}raf=requestAnimationFrame(lp);}
   $('ant').innerHTML=fmt(b.b);bcSes(b,s);stage.querySelectorAll('.zmr button').forEach((q,j)=>{q.setAttribute('aria-selected',j===k);q.classList.toggle('on',G.has(j));if(j===k)q.scrollIntoView({block:'nearest',inline:'center'});});
   bar({alt:k||cur.pos?{l:'Geri',on:()=>geri()}:null,main:{l:k<n-1?s.beats[k+1].t:'Devam',on:()=>k<n-1?go(k+1):pass()}});};
  stage.querySelectorAll('.zmr button').forEach(b=>b.onclick=()=>go(+b.dataset.k));s._geri=()=>{if(!i)return false;go(i-1);return true;};s._auto=()=>{for(let k=0;k<n;k++)G.add(k);go(n-1);};go(cur.sonda?n-1:0);},
/* adim: the picture stays on top, every step is listed under it; giris: the first beat is the lead */
 adim:s=>{const g0=s.giris?1:0,L=sahneList(s.beats),B=s.beats.slice(g0),n=B.length,G=new Set();let i=-1,o=-1,t0=0,vis='',sonK=0;s.beats.forEach(b=>b.g&&imgGet(b.g));const still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2>${g0?`<p class="lead">${fmt(s.beats[0].b)}</p>`:''}<div class="adu"><div class="dofw anw" id="anw"></div><div id="anp"></div></div><ol class="adl">${B.map((b,k)=>`<li><button data-k="${k}" aria-expanded="false"><b>${esc(b.t)}</b>${b.i?`<small>${esc(b.i)}</small>`:''}</button><p>${fmt(b.b)}</p></li>`).join('')}</ol>`;const LI=[...stage.querySelectorAll('.adl li')];
  const lp=now=>{const cv=$('anc');if(!cv)return;raf=requestAnimationFrame(lp);const e=Math.max(0,(now-t0)/1000),x=hi2('anc');panelBg(x,480,290);sahneDraw(x,[o<0||s.beats[sonK].yeni?{}:L[o],L[sonK]],1,[{},{}],still?1:Math.min(1,e/1.1),still?0:e);};
  const res=k=>{o=vis==='c'?sonK:-1;sonK=k;cancelAnimationFrame(raf);const b=s.beats[k];t0=performance.now();if(b.g){$('anw').innerHTML=bcGor(b,s.h);vis='g';}else if(b.a||vis!=='g'||Object.keys(L[k]).length){if(vis!=='c'){$('anw').innerHTML=`<canvas id="anc" width="480" height="290" role="img" aria-label="${esc(b.t||s.h)}"></canvas>`;vis='c';o=-1;}raf=requestAnimationFrame(lp);}};
  const go=k=>{i=k;if(k>=0)G.add(k);res(k<0?0:k+g0);LI.forEach((e,j)=>{e.classList.toggle('on',G.has(j));e.classList.toggle('simdi',j===k);e.firstChild.setAttribute('aria-expanded',G.has(j));});if(k>=0){bcSes(B[k],s);if(G.size>1||g0)LI[k].scrollIntoView({block:'nearest'});}
   let nx=B.findIndex((_,j)=>j>k&&!G.has(j));if(nx<0)nx=B.findIndex((_,j)=>!G.has(j));bar({alt:k>(g0?-1:0)||cur.pos?{l:'Geri',on:()=>geri()}:null,main:nx<0?{l:'Devam',on:bcBitir}:{l:G.size?'Sıradaki adım':'İlk adım',on:()=>go(nx)}});};
  LI.forEach((e,j)=>e.firstChild.onclick=()=>go(j));s._geri=()=>{if(i<=(g0?-1:0))return false;go(i-1);return true;};s._auto=()=>{for(let k=0;k<n;k++)G.add(k);go(n-1);};if(cur.sonda)s._auto();else go(g0?-1:0);},
/* soru: the questions a reader would ask; a tap opens the answer */
 soru:s=>{const g0=s.giris?1:0,L=sahneList(s.beats),B=s.beats.slice(g0),n=B.length,G=new Set();let i=-1;s.beats.forEach(b=>b.g&&imgGet(b.g));
  stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2><p class="lead">${g0?fmt(s.beats[0].b):'Merak ettiğin sorudan başla.'}</p><div class="sorl">${B.map((b,k)=>`<section><button data-k="${k}" aria-expanded="false">${esc(b.t)}</button><div class="src"></div></section>`).join('')}</div>`;const S=[...stage.querySelectorAll('.sorl section')];
  const go=k=>{cancelAnimationFrame(raf);i=k;if(k>=0)G.add(k);S.forEach((e,j)=>{e.classList.toggle('on',G.has(j));e.classList.toggle('acik',j===k);e.firstChild.setAttribute('aria-expanded',j===k);e.lastChild.innerHTML='';});
   if(k>=0){const b=B[k],w=k+g0;S[k].lastChild.innerHTML=`${b.g?bcGor(b,b.t):Object.keys(L[w]).length&&(b.a||b.yeni)?'<div class="dofw anw"><canvas id="anc" width="480" height="290"></canvas></div>':''}<p>${fmt(b.b)}</p><div id="anp"></div>`;const cv=$('anc');if(cv){const t0=performance.now(),lp=now=>{if($('anc')!==cv)return;raf=requestAnimationFrame(lp);const e=Math.max(0,(now-t0)/1000),x=hi2('anc');panelBg(x,480,290);sahneDraw(x,[{},L[w]],1,[{},{}],Math.min(1,e/0.7),e);};raf=requestAnimationFrame(lp);}bcSes(b,s);S[k].scrollIntoView({block:'nearest'});}
   let nx=B.findIndex((_,j)=>j>k&&!G.has(j));if(nx<0)nx=B.findIndex((_,j)=>!G.has(j));bar({alt:cur.pos?{l:'Geri',on:()=>geri()}:null,main:nx<0?{l:'Devam',on:bcBitir}:{l:G.size?'Sıradaki soru':'İlk soruyu aç',on:()=>go(nx)}});};
  S.forEach((e,j)=>e.firstChild.onclick=()=>go(i===j?-1:j));s._geri=()=>{if(i<0)return false;go(-1);return true;};s._auto=()=>{for(let k=0;k<n;k++)G.add(k);go(n-1);};if(cur.sonda)s._auto();else go(-1);}};
/* sohbet: a chat you take part in. s.kisi name, s.ne who they are, s.d [{m:['…'], o:[[your line, their answer, note?, ok 0/1]]}] */
R.sohbet=s=>{let i=0;stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2><div class="shb"><div class="shu"><i>${esc(s.kisi[0])}</i><div><b>${esc(s.kisi)}</b><small>${esc(s.ne||'')}</small></div></div><div class="shm" id="shm" aria-live="polite"></div></div><div class="opts" id="sho"></div>`;const B=$('shm');
  const yaz=(t,c)=>{const e=document.createElement('p');e.className=c;e.innerHTML=fmt(t);B.appendChild(e);requestAnimationFrame(()=>e.scrollIntoView({block:'nearest'}));};
  const tur=()=>{const d=s.d[i];d.m.forEach(t=>yaz(t,'o'));$('sho').innerHTML=d.o.map((o,k)=>`<button class="opt" data-k="${k}">${esc(o[0])}</button>`).join('');requestAnimationFrame(()=>$('sho')&&$('sho').scrollIntoView({block:'end'}));bar({main:{l:'Cevabını seç',dis:true,on:()=>{}}});$('sho').querySelectorAll('.opt').forEach(b=>b.onclick=()=>sec(+b.dataset.k));};
  const sec=k=>{const o=s.d[i].o[k],sn=i===s.d.length-1,pu=s.d[i].o.some(q=>q[3]===0);$('sho').innerHTML='';yaz(o[0],'b');yaz(o[1],'o');if(o[2])yaz(o[2],'n');if(pu){cur.tot++;if(o[3]!==0)cur.ok++;hit(o[3]!==0);}if(sn){cur.done++;cur.xp+=20;}upd();bar({main:{l:sn?'Devam':'Konuşmaya devam',on:sn?next:()=>{i++;tur();}}});};
  s._auto=()=>{for(;;){sec(Math.max(0,s.d[i].o.findIndex(q=>q[3]!==0)));if(i===s.d.length-1)break;i++;tur();}};tur();};
R.anlat=s=>{if(s.bicim&&BICIM[s.bicim])return BICIM[s.bicim](s);let i=cur.sonda?s.beats.length-1:0,t0=0,vis='';const n=s.beats.length,still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,L=s.story?null:sahneList(s.beats);
  s.beats.forEach(b=>{if(b.g)imgGet(b.g);for(const k in b.a||{})if(b.a[k]&&b.a[k].k==='resim')imgGet(b.a[k].n);});
  stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2><div class="dofw anw" id="anw"></div><div class="and" aria-hidden="true">${s.beats.map(()=>'<i></i>').join('')}</div><p class="ant" id="ant" aria-live="polite"></p><div id="anp"></div>`;
  /* the first frame's timestamp can be earlier than t0 (it is the frame start), so time is clamped at 0; the next frame is booked before drawing */
  const loop=now=>{if(!$('anc'))return;if(!still||now-t0<3000)raf=requestAnimationFrame(loop);/* still: pictures drawn inside the scene may load late */const el=Math.max(0,(now-t0)/1000),x=hi2('anc'),d=s.story?DUR[s.story][i]:(s.beats[i].d||0.9),u=still?1:Math.min(1,el/d);panelBg(x,480,290);
    if(s.story)STORY[s.story](x,i,u,still?0.9:el);else sahneDraw(x,L,i,s.beats,u,still?0:el);};
  const show=()=>{cancelAnimationFrame(raf);const b=s.beats[i],W0=$('anw');t0=performance.now();$('ant').innerHTML=fmt(b.b);stage.querySelectorAll('.and i').forEach((e,k)=>e.className=k<=i?'on':'');
   if(b.g){if(vis!==b.g){W0.innerHTML=`<figure class="gfig"><div class="gin" id="gin"><img src="${imgSrc(b.g)}" alt="${esc((IMGS[b.g]||{}).a||s.h)}"><div id="gmk"></div></div>${credit(b.g)}</figure>`;vis=b.g;}
     {const im=$('gin').querySelector('img');im.style.transition='filter 1.2s';im.style.filter=b.f==='gri'?'grayscale(1)':'none';}
     const z=b.z||[0.5,0.5,1],g=$('gin'),lim=(z[2]-1)/2,sh=p=>Math.max(-lim,Math.min(lim,-z[2]*(p-0.5)))*100;requestAnimationFrame(()=>{g.style.transform=`translate(${sh(z[0])}%,${sh(z[1])}%) scale(${z[2]})`;});
     $('gmk').innerHTML=(b.m||[]).map(([x,y,t])=>`<span class="gm${0.5+z[2]*(x-0.5)+sh(z[0])/100>0.52?' sol':''}" style="left:${x*100}%;top:${y*100}%;transform:scale(${1/z[2]})"><i></i>${t?`<b>${esc(t)}</b>`:''}</span>`).join('');}
   else{if(vis!=='c'){W0.innerHTML=`<canvas id="anc" width="480" height="290" role="img" aria-label="${esc(s.h)}"></canvas>`;vis='c';}raf=requestAnimationFrame(loop);}
   $('anp').innerHTML=b.p?shotsH(b.p,'anq'):'';if(b.p)shotsR(b.p,'anq');if(typeof b.ses==='string'){$('anp').innerHTML='<div class="dfb tnses"><button class="toggle" id="tns">▶ Dinle</button></div>';$('tns').onclick=()=>sesCal(b.ses);}else if(b.ses)mzDugme($('anp'),b.ses);if(i&&s.beats[i-1].ses||b.ses)mzDur();
   bar({alt:i||cur.pos?{l:'Geri',on:()=>geri()}:null,main:{l:i<n-1?'İleri':'Devam',on:()=>{if(i<n-1){i++;show();}else pass();}}});};
  s._geri=()=>{if(!i)return false;i--;show();return true;};s._auto=()=>{i=n-1;show();};show();};
/* foto: a row of real frames you can play or tap, with a caption per frame (Muybridge) */
W.kareler={html:s=>`<div class="dofw"><figure class="gfig"><div class="krb"><div id="krb"></div></div>${credit(s.g)}</figure><p class="odt" id="krt" aria-live="polite"></p><div class="krs" id="krs">${s.cap.map((c,i)=>`<button class="krk" data-i="${i}" aria-label="Kare ${i+1}"></button>`).join('')}</div><div class="dfb"><button class="toggle tri" id="kro">▶ Oynat</button></div></div>`,
 bind:s=>{const C=s.col,Rw=Math.ceil(s.cap.length/C),url=`url(${imgSrc(s.g)})`,pos=i=>`${(i%C)/(C-1)*100}% ${((i/C)|0)/(Rw-1)*100}%`,K=[...document.querySelectorAll('.krk')];let i=s.bas||0,tm=null;
  K.forEach((k,j)=>{k.style.backgroundImage=url;k.style.backgroundSize=`${C*100}% ${Rw*100}%`;k.style.backgroundPosition=pos(j);k.style.aspectRatio=s.oran;k.onclick=()=>{stop();i=j;go();};});
  const big=$('krb');big.style.cssText=`background-image:${url};background-size:${C*100}% ${Rw*100}%;aspect-ratio:${s.oran}`;
  const go=()=>{big.style.backgroundPosition=pos(i);K.forEach((k,j)=>k.setAttribute('aria-pressed',j===i));$('krt').innerHTML=`<b>Kare ${i+1}.</b> `+fmt(s.cap[i]);},stop=()=>{clearInterval(tm);tm=null;if($('kro'))$('kro').textContent='▶ Oynat';};
  on('kro',()=>{if(tm)return stop();$('kro').textContent='❚❚ Durdur';tm=setInterval(()=>{if(!$('krb'))return clearInterval(tm);i=(i+1)%(s.son||s.cap.length);go();},130);});go();}};
/* a map whose regions are listed in HARITA[name] = {w,h,r:{id:{p:points,c,n,x,y}}}; a.on = ids shown in colour ('hepsi'), a.ad = show names */
const HARITA={};
ACT.harita=(x,a)=>{const M=HARITA[a.n];if(!M)return;const on=a.on==='hepsi'?Object.keys(M.r):String(a.on||'').split(' ');for(const k in M.r){const r=M.r[k];x.beginPath();r.p.split(' ').forEach((q,i)=>{const [u,v]=q.split(',');x[i?'lineTo':'moveTo'](u-M.w/2,v-M.h/2);});x.closePath();x.fillStyle=on.includes(k)?r.c:'#ddd3c0';x.fill();x.strokeStyle='#fffaf0';x.lineWidth=2/Math.max(1,(a.s||1)*0.7);x.stroke();}
  if(a.ad)for(const k in M.r)if(on.includes(k)&&M.r[k].n)aT(x,M.r[k].n,M.r[k].x-M.w/2,M.r[k].y-M.h/2,a.z1||13,'#fff');};
/* shop: a.n of 6 goods on the front shelf, a.g of 6 hidden behind the curtain (perde 0..1 open) */
ACT.dukkan=(x,a)=>{aR(x,-105,-104,210,104,4,'#efe4cf');aP(x,a.c||'#8a3a2a',[[-112,-104],[112,-104],[100,-128],[-100,-128]]);aT(x,a.ad||'DÜKKÂN',0,-111,14,'#fff');const G=['#c98a45','#7a9a5a','#b0563a','#5b6b8c','#c9a24a','#8a5a7a'];
  for(const Y of [-62,-28])aR(x,-96,Y,96,4,1,'#8a6a45');for(let i=0;i<6;i++)if(i<Math.round(a.n??0)){const X=-88+(i%3)*31,Y=i<3?-82:-48;aR(x,X,Y,22,20,3,G[i]);}
  aR(x,8,-92,90,84,2,'#cfc0a4');for(let i=0;i<6;i++)if(i<Math.round(a.g??0))aR(x,16+(i%3)*27,-80+((i/3)|0)*34,22,24,2,G[i]);const p=a.perde??0;for(let i=0;i<5;i++)aR(x,8+i*18*(1-p),-94,18,88,1,i%2?'#7a4a5a':'#8a5a6a');if(a.t)aT(x,a.t,0,20,15);};
ACT.sigara=(x,a)=>{const n=Math.round(a.n||1);for(let i=0;i<n;i++){const X=(i-(n-1)/2)*11;aR(x,X-4,-34,8,24,1,'#fdfaf2');aR(x,X-4,-12,8,12,1,'#d9963a');}if(a.t)aT(x,a.t,0,20,15);};
ACT.duvar=(x,a)=>{const w=(a.w||200)*(a.k1??1),h=a.h||70;for(let r=0;r<h/14;r++)for(let i=-1;i<w/28;i++){const X=Math.max(0,i*28+(r%2)*14),X2=Math.min(w,i*28+(r%2)*14+26);if(X2>X)aR(x,X-(a.w||200)/2,-14*(r+1),X2-X,12,1,r%2?'#a8a49a':'#b8b4aa');}if(a.t)aT(x,a.t,0,20,15);};
/* takas: barter until the goal is met. s.var {good:n}, s.ist {good:n}, s.mal {good:[emoji,name]}, s.tez [{k:who,al:{},ver:{},not}] */
R.takas=s=>{let H,log,won=false,ad=0;const N=(k,n)=>`<span style="white-space:nowrap">${s.mal[k][0]} ${n} ${s.mal[k][1]}</span>`,L=o=>Object.entries(o).map(([k,n])=>N(k,n)).join(' + ');
  const reset=()=>{H=Object.assign({},s.var);ad=0;log='';};reset();
  const draw=()=>{const met=Object.entries(s.ist).every(([k,n])=>(H[k]||0)>=n);
    stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p><div class="tkb"><div><small>Elindekiler</small><b>${L(Object.fromEntries(Object.entries(H).filter(([,n])=>n>0)))||'hiçbir şey'}</b></div><div class="${met?'ok':''}"><small>Eve götürmen gereken</small><b>${L(s.ist)}</b></div></div>
      <div class="tkl">${s.tez.map((t,i)=>{const can=Object.entries(t.al).every(([k,n])=>(H[k]||0)>=n);return `<button class="tk" data-i="${i}"${can?'':' disabled'}><b>${esc(t.k)}</b><span>${L(t.al)} <i>→</i> ${L(t.ver)}</span></button>`;}).join('')}</div><p class="note" id="tkn">${log}</p>`;
    stage.querySelectorAll('.tk').forEach(b=>b.onclick=()=>{if(won)return;const t=s.tez[+b.dataset.i];for(const k in t.al)H[k]-=t.al[k];for(const k in t.ver)H[k]=(H[k]||0)+t.ver[k];ad++;log=fmt(t.not||'');if(navigator.vibrate)try{navigator.vibrate(10)}catch(e){}draw();});
    if(met&&!won){won=true;cur.tot++;cur.ok++;cur.xp+=20;cur.done++;upd();ding(1);bar({fb:{ok:true,t:`${ad} takasta tamam!`,x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}
    else if(!won){const stuck=!s.tez.some(t=>Object.entries(t.al).every(([k,n])=>(H[k]||0)>=n));bar({fb:stuck?{ok:false,t:'Elinde takas edecek bir şey kalmadı',x:fmt(s.ip||'Baştan başla, başka bir sıra dene.')}:null,alt:{l:'Baştan',on:()=>{reset();draw();}},main:{l:'Takasları dene',dis:true,on:()=>{}}});}};
  s._auto=()=>{reset();for(const i of s.sol){const t=s.tez[i];for(const k in t.al)H[k]-=t.al[k];for(const k in t.ver)H[k]=(H[k]||0)+t.ver[k];ad++;}draw();};draw();};
/* karar: you stand in someone's place. s.d [{b, g?|a?, o:[[label, reaction, next?]]}]; next = index (default: the following one), 'son' ends */
R.karar=s=>{let i=0;const L=sahneList(s.d);s.d.forEach(d=>d.g&&imgGet(d.g));
  const show=()=>{const d=s.d[i];cancelAnimationFrame(raf);
    stage.innerHTML=`<p class="kicker">${s.kim?`Sen: ${esc(s.kim)} · `:''}${esc(d.z||s.k||'Karar senin')}</p><h2 class="anh">${esc(s.h)}</h2>${d.g?`<figure class="gfig"><div class="gin" style="transform:none"><img src="${imgSrc(d.g)}" alt=""></div>${credit(d.g)}</figure>`:Object.keys(L[i]).length?'<div class="dofw anw"><canvas id="anc" width="480" height="290"></canvas></div>':''}<p class="ant" style="min-height:0">${fmt(d.b)}</p><div class="opts">${d.o.map((o,k)=>`<button class="opt" data-k="${k}">${esc(o[0])}</button>`).join('')}</div>`;stage.scrollTop=0;
    if($('anc')){const t0=performance.now(),lp=now=>{if(!$('anc'))return;raf=requestAnimationFrame(lp);const e=Math.max(0,(now-t0)/1000),x=hi2('anc');panelBg(x,480,290);sahneDraw(x,L,i,s.d,Math.min(1,e/0.9),e);};raf=requestAnimationFrame(lp);}
    bar({main:{l:'Seç',dis:true,on:()=>{}}});
    stage.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{const o=d.o[+b.dataset.k];stage.querySelectorAll('.opt').forEach(x=>{x.disabled=true;x.setAttribute('aria-pressed',x===b);});const nx=o[2]===''||o[2]==null?i+1:o[2],end=nx==='son'||nx>=s.d.length;
      if(end){cur.xp+=20;cur.done++;upd();ding(1);}
      bar({fb:{ok:true,n:1,t:o[3]||(end?'Böyle bitti':'Bunun üzerine…'),x:fmt(o[1])+(end&&s.ex?'<br><br>'+fmt(s.ex):'')},main:{l:end?'Devam':'Sonra ne oldu?',on:end?next:()=>{i=nx;show();}}});});};
  s._geri=()=>{if(!i)return false;i--;show();return true;};s._auto=()=>{cur.xp+=20;cur.done++;bar({fb:{ok:true,t:'Tamam'},main:{l:'Devam',on:next}});};show();};
/* dokun: do a job on a drawing. s.a = actors on the stage (as in anlat), s.yer = {key:[x,y,'name',radius?]} the places that can be touched,
   s.d = [{b, a?: changes while waiting, hedef: key, son?: changes after the right touch, ok, yan?:{key:text}}]. The text tells the situation,
   not the action; after two wrong touches the right place is named.                                                                  */
R.dokun=s=>{let i=0,yan=0,wait=false,hl='',L=[],t0=0;cancelAnimationFrame(raf);const D=[];let c=[{a:s.a,b:''}];s.d.forEach(d=>{c.push({a:d.a||{}});D.push(c.length-1);c.push({a:d.son||{}});});L=sahneList(c);let k=0;
  stage.innerHTML=`<p class="kicker" id="dkz"></p><h2>${esc(s.h)}</h2><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="${esc(s.h)}: doğru yere dokun" style="cursor:pointer;touch-action:manipulation"></canvas></div><p class="ant" id="dkt" style="min-height:0"></p><p class="note" id="dkm" aria-live="polite"></p>`;
  const lp=n=>{if(!$('dkt'))return;raf=requestAnimationFrame(lp);const e=Math.max(0,(n-t0)/1000),x=hi2('anc');panelBg(x,480,290);sahneDraw(x,L,k,c,Math.min(1,e/0.8),e);
    const pt=(q,col)=>{const [X,Y,,r]=s.yer[q];x.strokeStyle=col;x.lineWidth=4;x.beginPath();x.arc(X,Y,(r||26)*0.8+Math.sin(e*4)*1.5,0,7);x.stroke();};if(hl)pt(hl,wait?'#2f9a3a':'#c8372d');else if(!wait)for(const q in s.yer){const [X,Y]=s.yer[q];x.globalAlpha=0.55;aE(x,'#fff',X,Y,7);aE(x,'#1d1d22',X,Y,4);x.globalAlpha=1;}};
  const show=()=>{const d=s.d[i];k=D[i];t0=performance.now();hl='';wait=false;$('dkz').textContent=`Adım ${i+1} / ${s.d.length}`;$('dkt').innerHTML=fmt(d.b);$('dkm').textContent='Noktalardan birine dokun.';bar({main:{l:'Çizime dokun',dis:true,on:()=>{}}});};
  const tap=q=>{if(wait)return;const d=s.d[i];if(q!==d.hedef){yan++;hl=q;$('dkm').innerHTML=`<b>${esc(s.yer[q][2])}.</b> `+fmt((d.yan||{})[q]||'Şu an gereken bu değil.')+(yan>1?` Aradığın: <b>${esc(s.yer[d.hedef][2])}</b>.`:'');buzz();return;}
    wait=true;yan=0;hl=q;k=D[i]+1;t0=performance.now();$('dkm').innerHTML='';const son=i===s.d.length-1;ding(1);if(son){cur.tot++;cur.ok++;cur.done++;cur.xp+=20;upd();}
    bar({fb:{ok:true,t:s.yer[q][2],x:fmt(d.ok)+(son&&s.ex?'<br><br>'+fmt(s.ex):'')},main:{l:son?'Devam':'Sonra?',on:son?next:()=>{i++;show();}}});};
  $('anc').onclick=e=>{const r=e.currentTarget.getBoundingClientRect(),X=(e.clientX-r.left)/r.width*480,Y=(e.clientY-r.top)/r.height*290;let b=null,m=1e9;for(const q in s.yer){const [a,d,,w]=s.yer[q],h=Math.hypot(a-X,d-Y);if(h<(w||34)+8&&h<m){m=h;b=q;}}if(b)tap(b);};
  s._auto=()=>{while(i<s.d.length-1){tap(s.d[i].hedef);i++;show();}tap(s.d[i].hedef);};show();raf=requestAnimationFrame(lp);};
/* sounds a course can name: SES.key=(bus,t0)=>seconds */
const SES={};
const sesCal=k=>{if(!A()||!SES[k])return;const b=newBus2();return SES[k](b,ac.currentTime+0.05);};
/* like newBus, but leaves the page's drawing loop running */
function newBus2(){stopLoop();if(bus){try{bus.disconnect()}catch(e){}}bus=ac.createGain();bus.connect(ac.destination);return bus;}
/* tani: look (or listen) and decide, several rounds. s.tur = [{z?, b, a?|g?|ses?, o:[…], d (index of the right one, 0), ex, no?:[why not, per option]}];
   options are shuffled unless s.sabit. The picture stays while the answer is explained; son: actors added after the answer */
R.tani=s=>{let i=0,sec=null;const c=[];s.tur.forEach(q=>{c.push({a:q.a||{},yeni:1});c.push({a:q.son||{}});});const L=sahneList(c);s.tur.forEach(q=>q.g&&imgGet(q.g));
  const show=()=>{const q=s.tur[i],n=q.o.length,D=q.d||0,P=s.sabit?q.o.map((_,k)=>k):shuffle(q.o.map((_,k)=>k));let bitti=false,k=i*2;cancelAnimationFrame(raf);
    stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length}${q.z?' · '+esc(q.z):''}</p><h2 class="anh">${esc(s.h)}</h2>${q.g?`<figure class="gfig${s.kis?' kis':''}"><div class="gin" style="transform:none"><img src="${imgSrc(q.g)}" alt=""></div>${credit(q.g)}</figure>`:Object.keys(L[k]).length?'<div class="dofw anw"><canvas id="anc" width="480" height="290"></canvas></div>':''}<p class="ant" style="min-height:0">${fmt(q.b)}</p>${q.ses?'<div class="dfb tnses"><button class="toggle" id="tns">▶ Dinle</button></div>':''}<div class="opts">${P.map(j=>`<button class="opt" data-k="${j}">${esc(q.o[j])}</button>`).join('')}</div>`;stage.scrollTop=0;
    const cv=$('anc');let t0=performance.now();if(cv){const lp=now=>{if($('anc')!==cv)return;raf=requestAnimationFrame(lp);const e=Math.max(0,(now-t0)/1000),x=hi2('anc');panelBg(x,480,290);sahneDraw(x,L,k,c,Math.min(1,e/0.9),e);};raf=requestAnimationFrame(lp);}
    if(q.ses)$('tns').onclick=()=>sesCal(q.ses);
    bar({main:{l:q.ses?'Dinle ve seç':'Seç',dis:true,on:()=>{}}});
    sec=j=>{if(bitti)return;bitti=true;const ok=j===D,son=i===s.tur.length-1;if(q.son){k=i*2+1;t0=performance.now();}stage.querySelectorAll('.opt').forEach(b=>{b.disabled=true;if(+b.dataset.k===D)b.classList.add('right');else if(+b.dataset.k===j)b.classList.add('wrong');});
      cur.tot++;if(ok)cur.ok++;if(son){cur.done++;cur.xp+=20;}hit(ok);upd();bar({fb:{ok,t:ok?(q.t||'Doğru'):'Doğrusu: '+esc(q.o[D]),x:[!ok&&q.no&&q.no[j],q.ex,son&&s.ex].filter(Boolean).map(fmt).join('<br><br>')},main:{l:son?'Devam':'Sıradaki',on:son?next:()=>{i++;show();}}});};
    stage.querySelectorAll('.opt').forEach(b=>b.onclick=()=>sec(+b.dataset.k));};
  s._auto=()=>sec(s.tur[i].d||0);show();};
/* isle: do a job in the right order. s.a = first drawing, s.is = [{t:'what to do', a: changes after it, ok: what happened, er: why it is too early, g?: group — jobs with the same g may go in any order}] */
R.isle=s=>{let n=0,yan=0,den=0;const c=[{a:s.a||{}}];let yap=[],kal=shuffle(s.is.map((_,k)=>k)),L=sahneList(c),k=0,t0=performance.now(),not='';cancelAnimationFrame(raf);
  stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2><div class="dofw anw"><canvas id="anc" width="480" height="290" role="img" aria-label="${esc(s.h)}"></canvas></div><p class="ant" id="isn" style="min-height:0" aria-live="polite">${fmt(s.b)}</p><div class="opts" id="iso"></div>`;
  const cv=$('anc'),lp=now=>{if($('anc')!==cv)return;raf=requestAnimationFrame(lp);const e=Math.max(0,(now-t0)/1000),x=hi2('anc');panelBg(x,480,290);sahneDraw(x,L,k,c,Math.min(1,e/0.9),e);};raf=requestAnimationFrame(lp);
  const sira=()=>{const ilk=Math.min(...kal);return kal.filter(j=>j===ilk||(s.is[j].g!=null&&s.is[j].g===s.is[ilk].g));};
  const ciz=()=>{const S=sira(),dg=kal.filter(j=>!S.includes(j)).slice(0,Math.max(0,4-S.length));$('iso').innerHTML=kal.filter(j=>S.includes(j)||dg.includes(j)).map(j=>`<button class="opt isb" data-k="${j}">${esc(s.is[j].t)}</button>`).join('');stage.querySelectorAll('.isb').forEach(b=>b.onclick=()=>bas(+b.dataset.k,b));};
  const bas=(j,b)=>{const q=s.is[j];if(!sira().includes(j)){yan++;buzz();if(b)b.classList.add('wrong');$('isn').innerHTML='<b>Henüz değil.</b> '+fmt(q.er||'Önce yapılması gereken bir şey var.')+(yan%3===0?` Sıradaki: <b>${esc(s.is[sira()[0]].t)}</b>.`:'');return;}
    yap.push(j);kal=kal.filter(q=>q!==j);c.push({a:q.a||{}});L=sahneList(c);k=c.length-1;t0=performance.now();ding(1);$('isn').innerHTML=fmt(q.ok||'Tamam.');ciz();bar({main:{l:`${yap.length} / ${s.is.length}`,dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});
    if(!kal.length){cur.tot++;if(yan<2)cur.ok++;cur.done++;cur.xp+=25;upd();bar({fb:{ok:true,t:yan?`${yan} kez erken davrandın`:'Hatasız sıra',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});}};
  s._auto=()=>{while(kal.length)bas(sira()[0]);};ciz();bar({main:{l:'Sıradaki işi seç',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});};
