/* ── Türk İşaret Dili (TID) ──
   A signer with two jointed 3-D hands. Every sign follows the Ministry of Education dictionary (words and photo compared), none is invented.
   World units: x right for the viewer (= signer's LEFT), y up, z towards the viewer; shoulders at y 0.
   One hand: "shape anchor x,y,z U N": anchor w wrist | b thumb tip | i index tip | o middle tip | s little tip | m palm ; U finger direction, N palm direction,
   letters U up D down S viewer's left G viewer's right O to the viewer I to the signer, repeated letters weigh more ("UUG").
   One sign: k:["right / left", …] key poses ; t repeats ; yz face ; sn seconds per pose */
/*TIDCORE*/
const TIDS={ /* [index, middle, ring, little] each [knuckle, middle joint, tip joint] degrees ; sp spread ; b thumb */
  duz:{f:[[2,3,2],[2,3,2],[2,3,2],[2,3,2]],sp:1,b:'yan'},
  acik:{f:[[4,6,4],[2,6,4],[3,6,4],[6,6,4]],sp:15,b:'acik'},
  yumruk:{f:[[88,98,55],[88,98,55],[88,98,55],[88,98,55]],sp:0,b:'kapa'},
  bas:{f:[[88,98,55],[88,98,55],[88,98,55],[88,98,55]],sp:0,b:'dik'},
  isa:{f:[[2,3,2],[88,98,55],[88,98,55],[88,98,55]],sp:0,b:'kapa'},
  kanca:{f:[[15,85,45],[88,98,55],[88,98,55],[88,98,55]],sp:0,b:'kapa'},
  v:{f:[[2,3,2],[2,3,2],[88,98,55],[88,98,55]],sp:23,b:'avuc'},
  vk:{f:[[20,65,35],[20,65,35],[88,98,55],[88,98,55]],sp:15,b:'yari'},
  iki:{f:[[2,3,2],[2,3,2],[88,98,55],[88,98,55]],sp:1,b:'avuc'},
  uc:{f:[[2,3,2],[2,3,2],[88,98,55],[88,98,55]],sp:16,b:'acik'},
  dort:{f:[[2,3,2],[2,3,2],[2,3,2],[3,3,2]],sp:13,b:'avuc'},
  ue:{f:[[2,3,2],[2,3,2],[2,3,2],[88,98,55]],sp:13,b:'avuc'},
  serce:{f:[[88,98,55],[88,98,55],[88,98,55],[2,3,2]],sp:0,b:'kapa'},
  boynuz:{f:[[2,3,2],[88,98,55],[88,98,55],[2,3,2]],sp:4,b:'kapa'},
  l:{f:[[2,3,2],[88,98,55],[88,98,55],[88,98,55]],sp:0,b:'acik'},
  c:{f:[[-10,42,42],[88,98,55],[88,98,55],[88,98,55]],sp:0,b:'c'},
  o:{f:[[48,62,38],[16,16,10],[9,12,8],[4,8,6]],sp:11,b:'uc'},
  oy:{f:[[48,62,38],[88,98,55],[88,98,55],[88,98,55]],sp:0,b:'uc'},
  t:{f:[[62,78,30],[84,98,55],[88,98,55],[88,98,55]],sp:0,b:'uc'},
  top:{f:[[62,28,14],[60,30,16],[62,28,14],[66,22,10]],sp:-7,b:'uc2'},
  pence:{f:[[22,52,34],[20,54,34],[22,52,34],[26,48,30]],sp:13,b:'c'},
  kase:{f:[[18,26,16],[18,28,16],[18,26,16],[20,24,16]],sp:9,b:'acik'},
  egik:{f:[[80,6,4],[80,6,4],[80,6,4],[80,6,4]],sp:1,b:'yan'},
  orta:{f:[[4,6,4],[58,14,8],[4,6,4],[6,6,4]],sp:13,b:'acik'},
  kiv:{f:[[60,88,40],[62,88,40],[64,88,40],[66,88,40]],sp:0,b:'c'},
  cu:{f:[[38,42,8],[88,98,55],[88,98,55],[88,98,55]],sp:0,b:'cu'},
  oa:{f:[[22,40,26],[12,14,10],[8,12,8],[4,8,6]],sp:12,b:'c'},
  es:{f:[[4,6,4],[6,8,4],[60,50,22],[14,14,8]],sp:13,b:'uc3'},
  p:{f:[[2,3,2],[62,52,20],[88,98,55],[88,98,55]],sp:0,b:'avuc'}};
const TIDY={U:[0,1,0],D:[0,-1,0],S:[-1,0,0],G:[1,0,0],O:[0,0,1],I:[0,0,-1]};
const tidA=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],tidC=(a,k)=>[a[0]*k,a[1]*k,a[2]*k],tidN=a=>{const d=Math.hypot(...a)||1;return[a[0]/d,a[1]/d,a[2]/d];},tidD=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],tidX=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const tidYon=s=>tidN([...s].reduce((v,c)=>tidA(v,TIDY[c]),[0,0,0]));
const TIDK=1.12,TIDTB=[11.5,3.8,-3.9,-11.2],TIDUB=[36,37.5,35.5,31],TIDL=[[16,10,8],[18,11,8.5],[16,10.5,8],[12.5,8,7]];
/* hand in its own frame (t thumb side, u fingers, n palm side): 4 fingers of 4 points, thumb of 3 */
function tidYerel(S){const F=S.f.map((q,i)=>{const sp=S.sp*[1,.33,-.33,-1][i]*Math.PI/180,P=[[TIDTB[i],TIDUB[i],0]];let a=0;q.forEach((g,j)=>{a+=g*Math.PI/180;const c=Math.cos(a)*TIDL[i][j],n=Math.sin(a)*TIDL[i][j],p=P[j];P.push([p[0]+c*Math.sin(sp),p[1]+c*Math.cos(sp),p[2]+n]);});return P;});
  return{F,B:tidBasp(S.b,F)};}
function tidBasp(b,F){const Z=[12,8,4],i=F[0][3],o=F[1][3];if(b==='acik')return[Z,[27,17,6],[44,27,7]];if(b==='dik')return[Z,[28,20,7],[47,25,6]];if(b==='yari')return[Z,[23,18,12],[23,33,21]];if(b==='cu')return[Z,[18,10,15],[14,19,32]];if(b==='yan')return[Z,[21,23,5],[19,42,3]];if(b==='avuc')return[Z,[13,20,14],[-3,26,17]];if(b==='c')return[Z,[19,12,24],[14,20,48]];if(b==='uc')return[Z,[21,(8+i[1])/2-3,(4+i[2])/2+7],[i[0]+2,i[1]-3,i[2]+2]];if(b==='uc3'){const r=F[2][3];return[Z,[16,(8+r[1])/2-4,(4+r[2])/2+6],[r[0]+4,r[1]-3,r[2]+1]];}if(b==='uc2')return[Z,[19,(8+o[1])/2-4,(4+o[2])/2+5],[o[0]+4,o[1]-4,o[2]+1]];return[Z,[20,21,16],[3,29,26]];}
/* parse once */
function tidEl(s){const[q,a,p,u,n]=s.trim().split(/\s+/),S=TIDS[q];if(!S)throw Error('el şekli yok: '+q);const L=tidYerel(S);return{q,a,p:p.split(',').map(Number),u:tidYon(u),n:tidYon(n),...L};}
/* world: wrist position and axes from anchor ; q -1 right hand (viewer's left) , 1 left hand */
function tidKur(e,q){const u=e.u,n=tidN(tidA(e.n,tidC(u,-tidD(e.n,u)))),t=tidC(tidX(u,n),q<0?1:-1),A={w:[0,0,0],b:e.B[2],i:e.F[0][3],o:e.F[1][3],s:e.F[3][3],m:[0,20,5],y:[0,20,-5]}[e.a]||[0,0,0];const D=v=>tidC(tidA(tidA(tidC(t,v[0]),tidC(u,v[1])),tidC(n,v[2])),TIDK),W=tidA(e.p,tidC(D(A),-1)),g=v=>tidA(W,D(v));return{W,u,n,t,F:e.F.map(f=>f.map(g)),B:e.B.map(g),g};}
const tidLer=(a,b,k)=>a.map((v,i)=>Array.isArray(v)?tidLer(v,b[i],k):v+(b[i]-v)*k);
/* mix two hands: in world space at the wrist */
function tidKar(A,B,k){const m={u:tidN(tidLer(A.u,B.u,k)),n:tidLer(A.n,B.n,k),F:tidLer(A.F,B.F,k),B:tidLer(A.B,B.B,k),a:'w',p:tidLer(A.p,B.p,k)};if(Math.hypot(...m.n)<.15)m.n=tidA(m.n,[0,.3,0]);return m;}
const TIDDIN={'-1':'duz w -66,-128,12 DDO G','1':'duz w 66,-128,12 DDO S'};
const tidHaz={};
function tidSon(ad){if(tidHaz[ad])return tidHaz[ad];const s=TID[ad];if(!s)throw Error('işaret yok: '+ad);const ay=h=>{const p=h.trim().split(/\s+/),m=t=>t.replace(/[SG]/g,c=>c==='S'?'G':'S'),v=p[2].split(',');return[p[0],p[1],[-v[0],v[1],v[2]].join(','),m(p[3]),m(p[4])].join(' ');};const K=s.k.map(z=>z.split('/').map((h,i,al)=>{if(h.trim()==='=')h=ay(al[0]);const q=i?1:-1,e=tidEl((h||'').trim()||TIDDIN[q]),w=tidKur(e,q);return{...e,a:'w',p:w.W,dur:!(h||'').trim(),ank:e.a};}));K.forEach(k=>{if(k.length<2){const e=tidEl(TIDDIN[1]);k.push({...e,a:'w',p:e.p,dur:true});}});return tidHaz[ad]={K,t:s.t||1,sn:s.sn||.5,yz:s.yz||{},s};}
/* pose at second z ; each sign: rise .45, poses, hold .55 */
function tidSure(ad){const H=tidSon(ad);return .45+Math.max(0,H.K.length*H.t-1)*H.sn+.75;}
function tidAn(ad,z,once){const H=tidSon(ad),N=H.K.length*H.t;let p=(z-.45)/H.sn;const e=v=>v*v*(3-2*v);if(p<0){const A=once||[tidEl(TIDDIN[-1]),tidEl(TIDDIN[1])],k=e(Math.max(0,z/.45));return[0,1].map(i=>tidKar(A[i],H.K[0][i],k));}p=Math.min(p,N-1);const i=Math.floor(p),k=e(Math.min(1,(p-i)*1.25)),a=H.K[i%H.K.length],b=H.K[Math.min(i+1,N-1)%H.K.length];return[0,1].map(j=>tidKar(a[j],b[j],k));}


/*TIDCORE-END*/

/* drawing: everything goes into one depth-sorted list */
const TIDEG=.27;/* camera slightly above, contacts on the face stay in place */
const TIDT='#e0a988',TIDKON='#8a4f36',TIDKZ='#c98a68';
function tidIns(x,a){const yaw=(a.yaw||0)*Math.PI/180,cy=Math.cos(yaw),sy=Math.sin(yaw),ay=a.ayna?-1:1,P=p=>{const z=-p[0]*sy+p[2]*cy;return[(p[0]*cy+p[2]*sy)*ay,-p[1]*.96+(z-34)*TIDEG,z];},L=[],T=a.ten||TIDT,U=a.ust||'#24344f',el=a.eller,yz=a.yz||{};
  const cz=(pts,w,c,k,zo)=>{const q=pts.map(P);L.push({z:Math.max(...q.map(v=>v[2]))*.5+q.reduce((s,v)=>s+v[2],0)/q.length*.5+(zo||0),d:()=>{x.lineCap='round';x.lineJoin='round';for(const [W,C] of [[w+3.2,k],[w,c]]){x.strokeStyle=C;x.lineWidth=W;x.beginPath();q.forEach((v,i)=>i?x.lineTo(v[0],v[1]):x.moveTo(v[0],v[1]));x.stroke();}x.lineCap='butt';}});};
  const gen=(rx,rz)=>Math.hypot(rx*cy,rz*sy);
  /* torso */
  {const w0=gen(52,21),w1=gen(41,23),z0=0;L.push({z:z0,d:()=>{x.fillStyle=U;x.beginPath();x.moveTo(-w0,14);x.quadraticCurveTo(-w0+4,-6,-w0*.42,-13);x.lineTo(w0*.42,-13);x.quadraticCurveTo(w0-4,-6,w0,14);x.lineTo(w1,170);x.lineTo(-w1,170);x.closePath();x.fill();const nk=P([0,8,8]);x.fillStyle=TIDKZ;x.beginPath();x.ellipse(nk[0],-11,gen(17,15),9,0,0,7);x.fill();}});
    cz([[0,-2,1],[0,24,3]],25,TIDKZ,'rgba(0,0,0,0)',2);}
  /* head */
  L.push({z:6,d:()=>tidBas(x,yaw*180/Math.PI*ay,yz,a)});
  [-1,1].forEach((q,i)=>{const h=tidKur(el[i],q),S=[q*50,-4,2],W=h.W,dv=tidA(W,tidC(S,-1)),d=Math.min(Math.hypot(...dv),127),L1=66,L2=63,b=tidN(dv);const W2=tidA(S,tidC(b,Math.min(d,L1+L2-1)));const as=Math.max(0,-h.u[1]);let pol=[q*(.55+as*1.6),-1+as*1.25,-.25-as*.3];pol=tidN(tidA(pol,tidC(b,-tidD(pol,b))));const c=(L1*L1+d*d-L2*L2)/(2*d),r=Math.sqrt(Math.max(0,L1*L1-c*c)),E=tidA(tidA(S,tidC(b,c)),tidC(pol,r));
    cz([S,E],27,U,'#121b2c',-3);const ucu=tidA(E,tidC(tidA(W,tidC(E,-1)),.86));cz([E,ucu],23,U,'#121b2c');cz([ucu,tidA(W,tidC(h.u,5))],15.5,T,TIDKON,.5);
    /* palm */
    const Pz=tidN([-sy*-1,0,cy]),av=tidD(h.n,[sy,TIDEG,cy])>0,g=h.g,q4=[[-12,2,0],[13,3,0],[14,20,0],[14,35,0],[4,37.5,0],[-4,35.5,0],[-13,31,0],[-14,16,0]].map(v=>P(g(v))),zP=P(g([0,20,0]))[2];
    L.push({z:zP,d:()=>{x.lineJoin='round';for(const [w,c] of [[10.5,TIDKON],[7.4,T]]){x.strokeStyle=c;x.fillStyle=c;x.lineWidth=w;x.beginPath();q4.forEach((v,k)=>k?x.lineTo(v[0],v[1]):x.moveTo(v[0],v[1]));x.closePath();x.stroke();x.fill();}
      if(av){x.strokeStyle='rgba(138,79,54,.5)';x.lineWidth=1.3;for(const C of [[[11,27],[0,25],[-9,30]],[[12,21],[2,17],[-10,17]],[[8,24],[2,14],[4,5]]]){x.beginPath();C.map(v=>P(g([v[0],v[1],6]))).forEach((v,k,A)=>k===1?x.quadraticCurveTo(v[0],v[1],A[2][0],A[2][1]):k===0?x.moveTo(v[0],v[1]):0);x.stroke();}}
      else{x.strokeStyle='rgba(138,79,54,.4)';x.lineWidth=1.3;for(let k=0;k<4;k++){const A=P(g([TIDTB[k],TIDUB[k]-3,-5])),B=P(g([TIDTB[k]*.7,TIDUB[k]-14,-5]));x.beginPath();x.moveTo(A[0],A[1]);x.lineTo(B[0],B[1]);x.stroke();}}}});
    const tirnak=(A,B,arka)=>{const m=P(tidA(tidC(A,.25),tidC(B,.75))),b0=P(A),b1=P(B),on=tidD(arka,[sy,TIDEG,cy]);if(on>.15)L.push({z:m[2]+7,d:()=>{const r=Math.atan2(b1[1]-b0[1],b1[0]-b0[0]);x.fillStyle='#f6d6c4';x.beginPath();x.ellipse(m[0],m[1],3.7,2.9*Math.min(1,on+.2),r,0,7);x.fill();}});};
    h.F.forEach((f,k)=>{const w=[10.2,10.6,10,8.8][k];/* two parts, so a curled finger sorts correctly against the palm */
      const q=f.map(P),z1=(q[0][2]+q[1][2])/2,z2=(q[1][2]+q[3][2])/2;if(Math.abs(z1-z2)<6)cz(f,w,T,TIDKON,1);else{cz([f[0],f[1]],w,T,TIDKON);cz([f[1],f[2],f[3]],w,T,TIDKON);}
      const v=tidN(tidA(f[3],tidC(f[2],-1))),yan=h.t;tirnak(f[2],f[3],tidC(tidN(tidX(v,yan)),q<0?-1:1));});
    cz(h.B,11.4,T,TIDKON,1.5);tirnak(h.B[1],h.B[2],tidN(tidA(tidC(h.t,.75),tidC(h.n,-.5))));});
  L.sort((a,b)=>a.z-b.z);L.forEach(q=>q.d());}
/* head centred on the neck axis ; yz {bas nod forward + / back − (−1…1), sal turn, kas brows, ag mouth open, gul smile, goz} */
function tidBas(x,yaw,y,a){const n=y.bas||0,Y=-64+n*5,R=33,H=a.sac||'#3a261c',T=a.ten||TIDT,g=(yaw+(y.sal||0))*Math.PI/180,f=(d,v)=>[Math.sin(d*Math.PI/180+g)*R,Y+v+n*7,Math.cos(d*Math.PI/180+g)];x.save();
  x.fillStyle=H;x.beginPath();x.ellipse(-Math.sin(g)*5,Y-6,37,42,0,0,7);x.fill();if(a.kad)for(const q of [-1,1]){const X=q*34-Math.sin(g)*(q<0?14:20);x.beginPath();x.moveTo(X-q*4,Y-24);x.bezierCurveTo(X+q*10,Y-6,X+q*12,Y+36,X+q*9,Y+66);x.quadraticCurveTo(X-q*1,Y+76,X-q*7,Y+62);x.bezierCurveTo(X-q*3,Y+34,X-q*5,Y+10,X-q*4,Y-24);x.fill();}
  x.fillStyle=T;x.strokeStyle=TIDKON;x.lineWidth=1.4;x.beginPath();x.ellipse(Math.sin(g)*4,Y+2,32,39,0,0,7);x.fill();x.stroke();
  for(const q of [-1,1]){const e=f(q*92,3);if(e[2]>-.35){x.fillStyle=T;x.beginPath();x.ellipse(e[0],e[1],5,9,0,0,7);x.fill();x.stroke();}}
  x.save();x.beginPath();x.ellipse(Math.sin(g)*4,Y+2,32.5,39.5,0,0,7);x.clip();x.fillStyle=H;x.beginPath();x.ellipse(-Math.sin(g)*4,Y-37+n*9,36,20,0,0,7);x.fill();x.restore();
  for(const q of [-1,1]){const e=f(q*25,-4);if(e[2]<.12)continue;const w=6.6*Math.max(.35,e[2]),h=4.6*(y.goz??1);x.fillStyle='#fff';x.beginPath();x.ellipse(e[0],e[1],w,h,0,0,7);x.fill();x.fillStyle='#2b1c14';x.beginPath();x.ellipse(e[0]+Math.sin(g)*1.6,e[1],w*.52,Math.min(3.4,h),0,0,7);x.fill();const b=f(q*25,-13-(y.kas||0)*5),c=y.kas<0?.9:0;x.strokeStyle=H;x.lineWidth=2.7;x.lineCap='round';x.beginPath();x.moveTo(b[0]-w*1.15,b[1]+(q<0?0:c)+0);x.lineTo(b[0]+w*1.15,b[1]+(q<0?c:0));x.stroke();}
  const b1=f(0,-2),b2=f(4,9),b3=f(-3,10);x.strokeStyle=TIDKZ;x.lineWidth=2.2;x.beginPath();x.moveTo(b1[0],b1[1]);x.lineTo(b2[0]+Math.sin(g)*4,b2[1]);x.lineTo(b3[0],b3[1]);x.stroke();
  const m=f(0,20),w=10*Math.max(.4,m[2]);if(y.ag){x.fillStyle='#6b2a24';x.beginPath();x.ellipse(m[0],m[1]+1,w*.7,2+y.ag*5,0,0,7);x.fill();}else{x.strokeStyle=a.kad?'#b8324a':'#a04c40';x.lineWidth=a.kad?3.6:2.8;x.beginPath();x.moveTo(m[0]-w,m[1]-(y.gul||0)*2);x.quadraticCurveTo(m[0],m[1]+(y.gul||.1)*6,m[0]+w,m[1]-(y.gul||0)*2);x.stroke();}
  x.lineCap='butt';x.restore();}
/* path of the hand that moves, dotted with an arrow head */
function tidYol(x,ad,yaw,ayna,r){const H=tidSon(ad),cy=Math.cos((yaw||0)*Math.PI/180),sy=Math.sin((yaw||0)*Math.PI/180);if(H.K.length<2)return;[0,1].forEach(i=>{if(H.K[0][i].dur)return;const pt=H.K.map(k=>{const e=k[i],w=tidKur(e,i?1:-1),v=w.g([0,24,0]);return[(v[0]*cy+v[2]*sy)*(ayna?-1:1),-v[1]*.96+(-v[0]*sy+v[2]*cy-34)*TIDEG];});let d=0;pt.forEach((p,k)=>{if(k)d+=Math.hypot(p[0]-pt[k-1][0],p[1]-pt[k-1][1]);});if(d<14)return;x.save();x.strokeStyle=x.fillStyle=r||'#c8372d';x.lineWidth=4;x.lineCap='round';x.setLineDash([1,8]);x.beginPath();pt.forEach((p,k)=>k?x.lineTo(...p):x.moveTo(...p));x.stroke();x.setLineDash([]);const n=pt.length,A=pt[n-2],B=pt[n-1],g=Math.atan2(B[1]-A[1],B[0]-A[0]);x.translate(...B);x.rotate(g);x.beginPath();x.moveTo(11,0);x.lineTo(-5,-8);x.lineTo(-5,8);x.fill();x.restore();});}
/* the signer: origin = shoulder line ; {ad, T, yaw, ayna, yol, yz} without time shows the last pose with its path */
function tidCiz(x,a){const H=tidSon(a.ad),z=a.T||0,D=tidSure(a.ad)+.35,t=z?z%D:D;tidIns(x,{...a,eller:tidAn(a.ad,t),yz:{...H.yz,...(a.yz||{})}});if(a.yol!==0&&(!z||t>.45))tidYol(x,a.ad,a.yaw,a.ayna);}
ACT.tid=(x,a)=>{const k=a.boy||1;x.save();x.scale(k,k);tidCiz(x,a);x.restore();};

/*TIDDIC*/
/* ── dictionary ── l label ; "=" left hand mirrors the right one */
const TID={
  /* letters */
  A:{k:['isa i 34,-38,58 G I / v w 12,14,44 D I']},
  B:{k:['oy i -3,-54,58 G UUI / =']},
  C:{k:['c w -62,6,36 UG GO']},
  'Ç':{k:['isa i 2,-14,54 U O / c b 4,-12,50 US SO']},
  D:{k:['c i 4,30,52 UG GO / isa i 12,38,46 U O']},
  E:{k:['isa i -4,10,50 U O / ue m 8,14,58 S O']},
  F:{k:['isa i 20,-46,54 G I / l w 26,10,44 D I']},
  G:{k:['c i 8,34,50 UG GO / c i -8,30,44 US SO']},
  'Ğ':{k:['c i 0,34,50 UG GO / c i -16,30,44 US SO','c i 16,34,50 UG GO / c i 0,30,44 US SO'],t:2,sn:.28},
  H:{k:['isa i 32,-36,56 G I / boynuz w 14,14,44 D I']},
  I:{k:['isa w -36,-16,38 U O','isa w -36,-16,62 U O']},
  'İ':{k:['oy i 4,22,54 GU D / isa i 8,2,46 U O','l b 4,22,54 GU D / isa i 8,2,46 U O'],t:2,sn:.26},
  J:{k:['isa i 10,28,56 G I / l w 24,-44,46 U O','isa i 6,-4,56 G I / l w 24,-44,46 U O','isa i -20,-14,56 G I / l w 24,-44,46 U O']},
  K:{k:['iki o 18,-10,54 GGU I / iki w 30,-50,44 U O']},
  L:{k:['l w -34,-50,38 U O','l w -34,-50,60 U O']},
  M:{k:['v i -1,-64,50 D I / =']},
  N:{k:['isa i -2,-64,52 DDG I / v i 2,-64,48 D I']},
  O:{k:['o w -44,-30,42 U GO']},
  'Ö':{k:['oy w -40,18,50 G D / o w 24,-66,42 U SO','l w -40,18,50 G D / o w 24,-66,42 U SO'],t:2,sn:.26},
  P:{k:['p w -34,-14,42 DG I']},
  R:{k:['p w -8,24,46 D I / isa i 6,-22,54 S I']},
  S:{k:['c b 2,2,52 UG GO / c i 0,0,48 US SO']},
  'Ş':{k:['c b 2,2,52 UG GO / c i 0,0,48 US SO','oy b 2,2,52 UG GO / c i 0,0,48 US SO'],t:2,sn:.28},
  T:{k:['isa i 28,16,50 G I / isa i 13,10,46 U O']},
  U:{k:['cu w -34,-34,44 GGU U']},
  'Ü':{k:['cu w -34,-60,44 GGU U / oy w 40,16,48 S D','cu w -34,-60,44 GGU U / l w 40,16,48 S D'],t:2,sn:.26},
  V:{k:['v w -48,-34,42 U O']},
  Y:{k:['isa i 16,-12,62 UUUG I / v w 20,-40,42 U O']},
  Z:{k:['isa i 34,-22,54 G I / v i -26,24,48 S I']},
  /* numbers */
  '0':{k:['o w -44,-10,42 U GO']},'1':{k:['isa w -44,-40,40 U O','isa w -44,-24,44 U O']},'2':{k:['v w -46,-24,40 U O','v w -46,-24,54 U O']},'3':{k:['uc w -46,-30,42 U O']},'4':{k:['dort w -46,-14,42 U O']},
  '5':{k:['acik w -46,-16,40 U O','acik w -46,-16,58 U O']},'6':{k:['bas w -46,-30,46 G I']},'7':{k:['iki w -44,-26,42 U I','iki w -44,-10,42 U I'],t:2,sn:.3},'8':{k:['vk w -52,-8,40 OU D','vk w -52,-10,44 OD DI'],sn:.4},'9':{k:['kanca w -40,-20,40 U G','kanca w -40,-22,46 UUO G'],sn:.4},
  '10':{k:['isa w -30,-34,44 UUG O','isa w -30,-34,44 UUS O'],t:2,sn:.26},'20':{k:['v w -30,-34,44 UUG O','v w -30,-34,44 UUS O'],t:2,sn:.26},
  /* greeting */
  merhaba:{l:'Merhaba',yz:{gul:.8},k:['duz o -20,90,30 GU ID','duz o -38,98,48 GU ID']},
  tesekkur:{l:'Teşekkür ederim',yz:{gul:.6},k:['o b 0,8,48 UG I','o b 0,8,28 UG I']},
  ozur:{l:'Özür dilerim',yz:{kas:.6},k:['duz m -26,-10,46 U G / =','duz m -6,-10,46 U G / =']},
  gunaydin:{l:'Günaydın',yz:{gul:.8},k:['oy w -34,-34,34 OG I','l w -30,-28,56 OG I']},
  hosgeldin:{l:'Hoş geldin',yz:{gul:.9},k:['isa i 30,-40,56 G I / boynuz w 12,8,44 D I','isa i 30,-40,56 G I / boynuz w 12,8,44 D I','duz w -30,-34,46 SO U / duz w 30,-30,46 SO U','duz w -50,-34,52 SO U / duz w 10,-30,52 SO U']},
  nasilsin:{l:'Nasılsın?',yz:{kas:-.4},k:['acik w -58,-44,42 GO D','acik w -50,-36,48 GO U']},
  memnun:{l:'Memnun oldum',yz:{gul:.9},k:['orta o -32,-78,44 G I / =','orta o -32,-78,28 G I / ='],t:2,sn:.32},
  iyi:{l:'İyi',yz:{gul:.5},k:['top w -46,-22,42 U I','top w -46,-40,42 U I'],t:2,sn:.32},
  isim:{l:'İsim',k:['kanca i -4,-18,60 GO I / duz w 26,-52,46 UO S','kanca i 12,-18,56 GO I / duz w 26,-52,46 UO S'],t:2,sn:.3},
  tanismak:{l:'Tanışmak',yz:{gul:.6},k:['duz m -4,-24,52 G I / duz m 4,-26,44 S I','duz m -4,-38,52 G I / duz m 4,-40,44 S I'],t:2,sn:.3},
  /* pronouns, questions, answers */
  ben:{l:'Ben',k:['duz m 0,-26,50 GGU I','duz m 0,-26,31 GGU I']},
  sen:{l:'Sen',k:['isa w -18,-26,32 OOOG D','isa w -14,-22,56 OOOG D']},
  siz:{l:'Siz',k:['isa w 0,-18,44 OG D','isa w -14,-20,54 O D','isa w -34,-20,44 OS D']},
  biz:{l:'Biz',k:['duz m -12,-26,32 GGU I','duz m -22,-36,66 GO D','duz m 26,-30,58 G D']},
  evet:{l:'Evet',yz:{bas:.4},k:['duz w -46,-34,42 SO U / =','duz w -46,-48,42 SO U / =']},
  hayir:{l:'Hayır',yz:{kas:-.3},k:['isa w 8,-26,46 U O','isa w -38,-26,46 U O']},
  var:{l:'Var',k:['/ duz w 40,-38,70 S D','/ duz w 40,-38,46 S D'],t:2,sn:.32},
  yok:{l:'Yok',yz:{bas:-.5},k:['duz o 6,44,46 GGU D','duz o 14,20,72 GO D','duz o 22,-14,78 GO D']},
  degil:{l:'Değil',yz:{bas:-.6},k:['duz w -40,-42,44 OD D / =','duz w -46,-14,48 U O / =']},
  istemek:{l:'İstemek',k:['duz w -34,-18,44 G D','duz w -34,-34,44 G D'],t:2,sn:.32},
  ne:{l:'Ne?',yz:{kas:-.55},k:['o b -2,-16,50 G I / =','o b -30,-16,50 G I / =','acik w -52,-30,44 SO U / =']},
  nerede:{l:'Nerede?',yz:{kas:-.55},k:['c w -46,-10,44 OOOG G / =','c w -46,-48,44 OOOG G / =']},
  kim:{l:'Kim?',yz:{kas:-.55},k:['oa w -50,24,40 UG GI','o w -50,24,40 UG GI'],t:2,sn:.32},
  nasil:{l:'Nasıl?',yz:{kas:-.55},k:['acik w -48,-44,42 GO D / =','acik w -48,-34,48 SO U / =']},
  neden:{l:'Neden?',yz:{kas:-.55},k:['duz w -40,-34,54 G I / duz w 40,-52,44 S U','duz w -18,-34,54 G I / duz w 40,-52,44 S U'],t:2,sn:.32},
  kac:{l:'Kaç?',yz:{kas:-.55},k:['v o -4,20,42 GU I','vk o -6,18,42 GU I','v o -22,16,44 GU I','yumruk w -50,-6,42 U I','acik w -52,-4,42 U I'],sn:.36},
  /* talking */
  sagir:{l:'Sağır',k:['isa i -11,44,40 UG GI','isa i -36,60,16 UG GI']},
  duymak:{l:'Duymak',k:['isa i -52,58,22 UUG GI','isa i -37,60,12 UUG GI'],t:2,sn:.32},
  konusmak:{l:'Konuşmak',k:['v i 6,46,46 G DI','vk i 4,42,46 G DI'],t:2,sn:.26},
  isaret:{l:'İşaret dili',k:['acik w -24,-62,50 U G / acik w 26,-42,50 U S','acik w -24,-52,60 U G / acik w 26,-52,40 U S','acik w -24,-42,50 U G / acik w 26,-62,50 U S','acik w -24,-52,40 U G / acik w 26,-52,60 U S'],t:2,sn:.24},
  yavas:{l:'Yavaş',k:['duz m -4,-30,60 GO D / duz w 40,-46,44 SO D','duz m 22,-30,52 GO D / duz w 40,-46,44 SO D'],t:2,sn:.55},
  tekrar:{l:'Tekrar',k:['bas b -46,4,22 U G / bas b 10,-20,48 S I','bas b 8,-16,52 UG O / bas b 10,-20,48 S I']},
  yazmak:{l:'Yazmak',k:['oy w -20,-26,54 G D','oy w -12,-34,54 G D','oy w -6,-26,54 G D','oy w 2,-34,54 G D'],sn:.26},
  ogrenmek:{l:'Öğrenmek',k:['kase w -8,-30,58 U I / kase w 36,-10,50 U I','top w -8,-34,48 U I / top w 36,-14,42 U I'],t:2,sn:.34},
  anlamak:{l:'Anlamak',k:['pence o -34,84,24 UG GI','top o -48,78,36 UG GI']},
  bilmek:{l:'Bilmek',k:['acik b 0,24,60 U G','acik b 0,26,42 U G']},
  beklemek:{l:'Beklemek',k:['pence o 0,60,66 U I','pence o 0,60,50 U I']},
  /* family */
  anne:{l:'Anne',k:['pence o -24,-16,34 GU I','pence o -4,-10,52 GU I','pence o 18,-16,34 GU I']},
  baba:{l:'Baba',k:['oy i -21,52,36 U GI','t i -21,49,36 U GI'],t:2,sn:.24},
  abla:{l:'Abla',k:['vk i -12,32,40 UG I','vk i -20,42,44 UG I','vk i -22,52,34 UG I'],sn:.36},
  abi:{l:'Abi',k:['bas b 0,27,40 G I','bas b 0,2,54 G I','bas b 6,14,68 G I'],sn:.36},
  kardes:{l:'Kardeş',k:['serce s -5,14,50 U I / serce s 5,26,50 U I','serce s -5,26,50 U I / serce s 5,14,50 U I'],t:2,sn:.28},
  cocuk:{l:'Çocuk',k:['duz o -60,-84,26 GO D','duz o -46,-88,18 GO D'],t:2,sn:.32},
  es:{l:'Eş',k:['/ acik w 44,-14,44 U SI','/ es w 44,-14,44 U SI']},
  kadin:{l:'Kadın',k:['iki i -3,24,58 UG I','iki i -3,26,42 UG I']},
  erkek:{l:'Erkek',k:['bas b 0,20,58 G I','bas b 0,26,40 G I']},
  dede:{l:'Dede',k:['duz m -2,26,46 G I','kase m -2,24,46 G I'],t:2,sn:.26},
  nine:{l:'Nine',k:['egik o -30,38,26 U G','egik o -40,46,28 U G','egik o -31,54,24 U G','egik o -40,62,26 U G','egik o -31,70,20 U G'],sn:.26},
  aile:{l:'Aile',k:['kiv w -6,-22,54 U I / kiv w 6,-44,46 S U','kiv w -4,-34,50 U I / kiv w 6,-44,46 S U'],t:2,sn:.3},
  arkadas:{l:'Arkadaş',yz:{gul:.4},k:['duz m -4,-26,50 G D / duz m 4,-60,50 S U','duz m -4,-38,50 G D / duz m 4,-46,50 S U'],t:2,sn:.28},
  sevmek:{l:'Sevmek',yz:{gul:.8},k:['duz m 28,-2,34 UG I','duz m -14,-54,34 UG I']},
  evlenmek:{l:'Evlenmek',yz:{gul:.6},k:['bas b 0,-32,52 G O / bas b 6,-62,50 S I','bas b 4,-50,52 G O / bas b 6,-54,50 S I']},
  /* daily */
  ev:{l:'Ev',k:['duz o -1,16,46 UG DS / =']},
  is:{l:'İş',k:['yumruk w -34,-30,46 U I / =','yumruk w -40,-26,46 US I / =','yumruk w -36,-22,46 U I / =','yumruk w -28,-26,46 UG I / ='],t:2,sn:.2},
  okul:{l:'Okul',k:['duz m -2,40,60 UUG I','duz m -2,40,45 UUG I'],t:2,sn:.3},
  su:{l:'Su',k:['bas b 0,34,60 G I','bas b 0,43,40 G I']},
  cay:{l:'Çay',k:['oy i 12,-4,58 GD I / kiv w 36,-40,48 S I','oy i 20,-4,50 GD I / kiv w 36,-40,48 S I','oy i 12,-4,42 GD I / kiv w 36,-40,48 S I','oy i 4,-4,50 GD I / kiv w 36,-40,48 S I'],t:2,sn:.2},
  ekmek:{l:'Ekmek',k:['duz m 2,-34,40 OU G / duz w 42,-58,46 S U','duz m 2,-34,60 OU G / duz w 42,-58,46 S U'],t:2,sn:.26},
  yemek:{l:'Yemek',k:['top o 0,32,64 UUI I','top o 0,42,42 UUI I'],t:2,sn:.34},
  kahve:{l:'Kahve',k:['o b 2,-26,52 G DI / duz w 40,-46,44 S U','o b 2,0,52 G DI / duz w 40,-46,44 S U'],t:2,sn:.42},
  tuvalet:{l:'Tuvalet',k:['vk o -52,22,30 SI D','vk o -48,10,18 SI D'],t:2,sn:.3},
  para:{l:'Para',k:['oy w -40,-34,44 U GI','t w -40,-34,44 U GI'],t:3,sn:.2},
  /* emergency */
  yardim:{l:'Yardım',yz:{kas:.7},k:['duz w -48,-54,56 GO GI / duz m -10,-14,32 SU I','duz w -8,-54,50 GO GI / duz m -10,-14,32 SU I']},
  hasta:{l:'Hasta / hastane',k:['oa b 10,-52,44 G D / duz w 26,-46,44 S D']},
  doktor:{l:'Doktor',k:['top o 24,-20,32 GU I','top o -16,-20,32 GU I']},
  polis:{l:'Polis',k:['v o 28,8,60 G D / isa w 18,-40,46 U I','v o 28,-10,60 G D / isa w 18,-40,46 U I'],t:2,sn:.3},
  ilac:{l:'İlaç',k:['o b 0,34,60 UG I','o b 0,43,40 UG I']},
  eczane:{l:'Eczane',k:['o b 0,34,60 UG I','o b 0,43,40 UG I','c w -46,-4,44 OOOG G / =','c w -46,-44,44 OOOG G / =']},
  kaza:{l:'Kaza',yz:{kas:.8,ag:.4},k:['yumruk w -56,-28,46 GU I / =','yumruk w -30,-28,46 GU I / ='],t:2,sn:.32},
  yangin:{l:'Yangın',yz:{kas:.8,ag:.4},k:['kase w -40,-56,46 UO UI / kase w 40,-28,46 UO UI','kase w -40,-28,46 UO UI / kase w 40,-56,46 UO UI'],t:2,sn:.32},
  tehlike:{l:'Tehlike',yz:{kas:.7},k:['vk w 8,-24,58 GU I / yumruk w -2,-50,46 SU I','vk w 4,-40,54 GU I / yumruk w -2,-50,46 SU I'],t:2,sn:.3},
  dur:{l:'Dur',yz:{kas:-.4},k:['duz w -40,-14,40 U O','duz w -40,-14,66 U O']},
  basagrisi:{l:'Başım ağrıyor',yz:{kas:.7,goz:.6},k:['duz m -30,88,20 UUG GI','duz m -30,88,20 UUG GI','serce w -50,-14,44 U I','serce w -38,-14,44 U I','serce w -50,-14,44 U I','serce w -38,-14,44 U I'],sn:.32},
  /* time, feeling, verbs */
  dun:{l:'Dün',k:['isa w -50,-6,34 U I','isa w -50,0,26 UI D']},
  simdi:{l:'Şimdi',k:['o w -44,-16,44 OD D / =','o w -44,-34,44 OD D / ='],t:2,sn:.32},
  yarin:{l:'Yarın',k:['bas w -46,8,20 G DI','bas w -44,14,42 G I','bas w -42,0,62 G UI']},
  sonra:{l:'Sonra',k:['duz w -50,26,10 U O','duz w -48,20,40 UO OD','duz w -46,-20,60 O D']},
  once:{l:'Önce',k:['duz w -52,2,48 U I','duz w -52,6,16 U I']},
  gece:{l:'Gece',yz:{goz:.5},k:['acik m -44,62,52 UG I / acik m 44,62,46 US I','acik m -8,66,54 UG I / acik m 8,66,46 US I']},
  saat:{l:'Saat',k:['isa i 26,-20,62 GD I / yumruk w 24,-44,48 S I','isa i 28,-34,56 GD I / yumruk w 24,-44,48 S I'],t:2,sn:.3},
  gelmek:{l:'Gelmek',k:['duz w -44,44,36 OG D','egik w -44,46,36 OG D'],t:2,sn:.32},
  cok:{l:'Çok',k:['kase w -50,-4,42 U I','top w -50,-4,42 U I'],t:2,sn:.3},
  mutlu:{l:'Mutlu',yz:{gul:1},k:['o b -3,30,48 GU I / =','o b -26,34,46 GU I / =']},
  uzgun:{l:'Üzülmek',yz:{gul:-.8,kas:.7},k:['kase w -14,-72,44 GU UI','yumruk w -14,-30,42 GU I']},
};

/*TIDDIC-END*/
/* ── steps ──
   tiddeste  study cards: s.l [{ad, b}]                      (slow, from the side, mirrored)
   tidtani   what was signed: s.tur [{b, c:'ad' or [ad…], yz, o:[right, …], ex}]  options are sign names or plain text
   tidharf   read finger spelling: s.tur [{b, s:'ELİF', faz:'KM', ex}]
   tidkur    make the sign: s.tur [{b, ad, sek:[…], yer:[[name, dx, dy]…], har:[[name, tam|son|ters]…], ip:[3 hints], es:{'s,y,h':'ad'}, ex}]  first ones are right
   tidcumle  order the signs, choose the face: s.tur [{b, kel:[…], yz:duz|soru|ne|yok, ex}]
   tidayna   copy in front of the phone camera: s.l [ad…]    nothing is stored or sent */
/*TIDGAME*/
const TIDYZ={duz:['Yüz sakin',{}],soru:['Kaş kalkık, öne eğil',{kas:1,bas:.9}],ne:['Kaşlar aşağıda',{kas:-.8,bas:.3}],yok:['Baş geriye',{bas:-1,kas:.3}]};
/* the learner's own mix: shape, place and movement of the moving hand */
function tidDegis(ad,q,dx,dy,md){const s=TID[ad],tek=h=>{const p=h.trim().split(/\s+/);if(p.length<5)return h;const v=p[2].split(',').map(Number);return[q||p[0],p[1],[v[0]+dx,v[1]+dy,v[2]].join(','),p[3],p[4]].join(' ');};let k=s.k.map(z=>{const e=z.split('/');e[0]=tek(e[0]);return e.join('/');});if(md==='son')k=[k[k.length-1]];if(md==='ters')k=k.slice().reverse();return{...s,k,t:md==='son'?1:s.t};}
const tidKurBak=c=>['s','y','h'].filter((_,i)=>c[i]!==0)[0]||'';
const tidCumBak=(t,S,y)=>S.length!==t.kel.length?'eksik':S.some((w,i)=>w!==t.kel[i])?'sira':y!==t.yz?'yuz':'';
/*TIDGAME-END*/
const tidAd=a=>(TID[a]&&(TID[a].l||a))||a;
/* a list of signs one after another: which one, at which second, from which pose */
function tidDizi(L,z,ara){let i=0,once=null;for(;i<L.length;i++){const d=tidSure(L[i])+(ara||0);if(z<d||i===L.length-1)break;z-=d;const H=tidSon(L[i]);once=H.K[H.K.length-1];}return{ad:L[i],i,z,once,son:z>=tidSure(L[i])};}
const tidTop=(L,ara)=>L.reduce((s,a)=>s+tidSure(a)+(ara||0),0);
/* signer on the 480-wide canvas */
function tidSahne(x,h,o){aR(x,0,0,480,h,0,'#d8e2ea');aR(x,0,h-26,480,26,0,'#b9c7d2');const k=(h-20)/248;x.save();x.beginPath();x.rect(0,0,480,h);x.clip();x.translate(o.x||240,118*k+8);x.scale(k,k);tidIns(x,{yaw:o.yaw||0,ayna:o.ayna,kad:o.kad,sac:o.sac,ust:o.ust,ten:o.ten,eller:o.eller,yz:o.yz});if(o.yol)tidYol(x,o.yol,o.yaw,o.ayna);x.restore();if(o.t)bdeEt(x,o.t,o.x||240,h-22,'#fff');}
const tidDur=()=>[tidEl(TIDDIN[-1]),tidEl(TIDDIN[1])];
const tidTus=(id,l)=>`<button class="toggle" id="${id}" aria-pressed="false" style="margin:0;justify-content:center">${l}</button>`;
const tidElif={kad:1,sac:'#4a2d20',ust:'#7a3b5e'};

R.tiddeste=s=>{let i=0,z=0,yv=false,yn=0,ay=false,yaw=0;const n=s.l.length,g=new Set([0]);
  const yz=()=>{const q=s.l[i];z=0;g.add(i);$('isk').textContent=`${i+1} / ${n}`;$('isb').innerHTML=fmt(q.b);$('isa').textContent=tidAd(q.ad);bar({alt:i?{l:'Önceki',on:()=>{i--;yz();}}:null,main:{l:i<n-1?'Yaptım, sıradaki':'Hepsini yaptım',on:()=>{if(i<n-1){i++;yz();}else{cur.done++;cur.xp+=10;upd();next();}}}});};
  stage.innerHTML=`<p class="kicker" id="isk"></p><h2 id="isa" style="margin-bottom:6px"></h2>`+nkCiz(330,'İşareti yapan kişi')+`<div style="display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:8px;margin:8px 0">${tidTus('is1','Yavaş')}${tidTus('is2','Yandan')}${tidTus('is3','Ayna')}</div><p class="lead" id="isb"></p>`;
  const tg=(id,f)=>$(id).onclick=()=>{const v=f();$(id).setAttribute('aria-pressed',v);z=0;};tg('is1',()=>yv=!yv);tg('is2',()=>{yn=yn?0:48;return!!yn;});tg('is3',()=>ay=!ay);
  nkDongu(dt=>{const x=hi2('nkc'),q=s.l[i],D=tidSure(q.ad)+.5;z+=dt*(yv?.45:1);yaw+=(yn-yaw)*Math.min(1,dt*7);if(z>D)z=0;const H=tidSon(q.ad);panelBg(x,480,165);tidSahne(x,330,{eller:tidAn(q.ad,z),yz:H.yz,yaw,ayna:ay,yol:z>.45?q.ad:0,...(s.kisi||{})});});
  yz();s._auto=()=>{i=n-1;yz();};};

R.tidtani=s=>gkTurlu(s,(t,i,o)=>{const L=[].concat(t.c);let z=0,tries=0,bit=false,y=[],go=null,yv=false,oy=true;const Q=t.o.map((_,k)=>k).sort(()=>Math.random()-.5);
  stage.innerHTML=gkBas(s,t,i)+nkCiz(290,'İşareti yapan kişi')+`<div style="display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:8px;margin:8px 0">${tidTus('it1','Yeniden')}${tidTus('it2','Yavaş')}</div><div class="opts" id="ito" style="display:grid;grid-template-columns:1fr 1fr;gap:8px"></div>`;
  const yz=()=>{$('ito').innerHTML=Q.map(k=>`<button class="opt" data-k="${k}" ${y.includes(k)?'disabled':''}>${fmt(tidAd(t.o[k]))}</button>`).join('');$('ito').querySelectorAll('button').forEach(b=>b.onclick=()=>s._f(+b.dataset.k));bar({main:{l:'Ne dedi?',dis:true}});};
  $('it1').onclick=()=>{z=0;oy=true;go=null;};$('it2').onclick=()=>{yv=!yv;$('it2').setAttribute('aria-pressed',yv);z=0;oy=true;};
  s._f=k=>{if(bit)return;tries++;if(k===0){bit=true;return o.bitti(t,tries,'Doğru okudun');}y.push(k);const w=t.o[k],v=TID[w];if(v){go=w;z=0;oy=true;}nkYanlis(tries,v?`${tidAd(w)} böyle yapılırdı`:'Bu değildi',v?'Şimdi ekranda **senin seçtiğin** işaret var. Tekrar deneyince asıl işareti yeniden göreceksin.':t.ip||'Bir kez daha **yavaş** izle.',()=>{go=null;z=0;oy=true;yz();});};
  nkDongu((dt,x)=>{const A=go?[go]:L,D=tidTop(A);z+=dt*(yv?.5:1);if(z>D+1.1)z=0;const q=tidDizi(A,z),H=tidSon(q.ad);tidSahne(x,290,{eller:tidAn(q.ad,q.z,q.once),yz:{...H.yz,...(go?{}:t.yz?TIDYZ[t.yz][1]:{})},t:go?tidAd(go):'',...(t.kisi||tidElif)});});yz();s._coz=()=>{if(!bit){bit=true;tries++;o.bitti(t,tries,'Çözüldü');}};});

R.tidharf=s=>gkTurlu(s,(t,i,o)=>{const L=[...t.s];let z=0,yv=false,tries=0,bit=false,Y=[],go=null;const K=[...new Set([...L,...(t.faz||'')])].sort((a,b)=>a.localeCompare(b,'tr'));
  stage.innerHTML=gkBas(s,t,i)+nkCiz(264,'Harf harf yazan kişi')+`<div style="display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:8px;margin:8px 0">${tidTus('ih1','Yeniden')}${tidTus('ih2','Yavaş')}${tidTus('ih3','Sil')}</div><p id="ihy" style="font:800 28px Nunito,system-ui;letter-spacing:8px;text-align:center;margin:4px 0;min-height:36px"></p><div id="ihk" style="display:flex;flex-wrap:wrap;gap:6px;justify-content:center"></div>`;
  $('ihk').innerHTML=K.map(k=>`<button class="opt" data-k="${k}" style="width:46px;min-height:44px;text-align:center;justify-content:center;padding:0;font-weight:800;font-size:20px">${k}</button>`).join('');
  const yz=()=>{$('ihy').textContent=L.map((_,k)=>Y[k]||'·').join('');bar({main:{l:'Bu kelime',dis:bit||Y.length!==L.length,on:()=>s._b()}});};
  s._y=k=>{if(!bit&&Y.length<L.length){Y.push(k);yz();}};s._b=()=>{if(bit)return;tries++;const e=L.findIndex((c,k)=>c!==Y[k]);if(e<0){bit=true;return o.bitti(t,tries,t.s);}go=L[e];z=0;nkYanlis(tries,`${e+1}. harf farklı`,`Sen **${Y[e]}** yazdın. Ekrandaki harf **${L[e]}**.`,()=>{go=null;z=0;Y=Y.slice(0,e);yz();});};
  $('ihk').querySelectorAll('button').forEach(b=>b.onclick=()=>s._y(b.dataset.k));$('ih1').onclick=()=>{z=0;};$('ih2').onclick=()=>{yv=!yv;$('ih2').setAttribute('aria-pressed',yv);z=0;};$('ih3').onclick=()=>{if(!bit){Y.pop();yz();}};
  nkDongu((dt,x)=>{z+=dt*(yv?.6:1.15);const A=go?[go]:L,D=tidTop(A,.15);if(z>D+1.4)z=0;const q=tidDizi(A,z,.15);tidSahne(x,264,{eller:tidAn(q.ad,q.z,q.once),yz:{},...(t.kisi||tidElif)});aL(x,'#fff',9,[[150,14],[330,14]]);aL(x,'#7a3b5e',9,[[150,14],[150+180*Math.min(1,(go?1:(q.i+Math.min(1,q.z/tidSure(q.ad)))/A.length)),14]]);if(go)bdeEt(x,go,240,242,'#fff');});yz();s._coz=()=>{if(!bit){bit=true;tries++;o.bitti(t,tries,t.s);}};});

const TIDSA={duz:'Düz, bitişik el',acik:'Beş parmak ayrık',yumruk:'Yumruk',bas:'Yalnız başparmak',isa:'Yalnız işaret parmağı',v:'V: iki parmak ayrık',iki:'İki parmak bitişik',o:'Halka: başparmak ve işaret',top:'Bütün uçlar bitişik',c:'C: iki parmak kıvrık',serce:'Yalnız serçe parmak',vk:'İki kıvrık parmak',pence:'Kıvrık, ayrık parmaklar',kanca:'Kıvrık işaret parmağı',l:'L: başparmak ve işaret'};
R.tidkur=s=>gkTurlu(s,(t,i,o)=>{let z=0,tries=0,bit=false,C=[1,1,1].map((v,k)=>[t.sek,t.yer,t.har][k].length>1?1:0);const G=[['Elin şekli',t.sek.map(q=>TIDSA[q]||q)],['Yeri',t.yer.map(q=>q[0])],['Hareketi',t.har.map(q=>q[0])]],Q=G.map(g=>g[1].map((_,k)=>k).sort(()=>Math.random()-.5));
  stage.innerHTML=gkBas(s,t,i)+nkCiz(232,'Senin yaptığın işaret')+G.map(([a,L],g)=>`<p class="note" style="margin:5px 0 2px"><b>${a}</b></p><div style="display:flex;flex-wrap:wrap;gap:6px">${Q[g].map(k=>`<button class="toggle" data-g="${g}" data-k="${k}" style="margin:0;flex:1 1 30%;justify-content:center;min-height:44px;padding:4px 6px;font-size:13.5px;line-height:1.2">${esc(L[k])}</button>`).join('')}</div>`).join('');
  const B=[...stage.querySelectorAll('button[data-g]')],yz=()=>{B.forEach(b=>b.setAttribute('aria-pressed',C[+b.dataset.g]===+b.dataset.k));TID._k=tidDegis(t.ad,t.sek[C[0]],t.yer[C[1]][1],t.yer[C[1]][2],t.har[C[2]][1]);delete tidHaz._k;z=0;bar({main:{l:'İşaretim bu',dis:bit,on:()=>s._b()}});};
  B.forEach(b=>b.onclick=()=>{if(bit)return;C[+b.dataset.g]=+b.dataset.k;yz();});s._b=()=>{if(bit)return;tries++;const e=tidKurBak(C);if(!e){bit=true;return o.bitti(t,tries,tidAd(t.ad));}const b=(t.es||{})[C.join(',')];nkYanlis(tries,b?`Bu “${tidAd(b)}” oldu`:{s:'El şekli başka',y:'Yeri başka',h:'Hareketi başka'}[e],b?'Gerçek bir işaret yaptın, ama **istenen** o değildi.':t.ip['syh'.indexOf(e)],yz);};s._c=v=>{C=v;yz();};
  nkDongu((dt,x)=>{z+=dt*.85;const D=tidSure('_k')+.5;if(z>D)z=0;tidSahne(x,232,{eller:tidAn('_k',z),yz:bit?TID[t.ad].yz:{},yol:z>.45?'_k':0});});yz();s._coz=()=>{if(!bit){bit=true;tries++;o.bitti(t,tries,'Çözüldü');}};});

R.tidcumle=s=>gkTurlu(s,(t,i,o)=>{let S=[],y='',z=-1,tries=0,bit=false;const Q=t.kel.concat(t.faz||[]).map((w,k)=>[w,Math.random()+k*0]).sort((a,b)=>a[1]-b[1]).map(q=>q[0]);if(Q.length>1&&Q.every((w,k)=>w===t.kel[k]))Q.push(Q.shift());
  stage.innerHTML=gkBas(s,t,i)+nkCiz(226,'Senin cümlen')+'<div id="icy" class="card" style="min-height:56px;padding:5px 8px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:6px 0"></div><div id="ick" style="display:flex;flex-wrap:wrap;gap:8px"></div><p class="note" style="margin:6px 0 2px"><b>Yüzün</b></p><div id="icz" style="display:flex;flex-wrap:wrap;gap:6px"></div>';
  const T=(w,a,d)=>`<button class="toggle" ${a}="${w}" ${d?'disabled':''} style="margin:0;min-height:44px;padding:6px 14px;justify-content:center">${esc(tidAd(w))}</button>`;
  const yz=()=>{$('icy').innerHTML=S.length?S.map(w=>T(w,'data-c')).join(''):'<span class="note">İşaretlere sırayla dokun.</span>';$('ick').innerHTML=Q.filter(w=>!S.includes(w)).map(w=>T(w,'data-e')).join('');$('icz').innerHTML=Object.entries(TIDYZ).map(([k,v])=>`<button class="toggle" data-y="${k}" aria-pressed="${y===k}" style="margin:0;flex:1 1 44%;justify-content:center;min-height:44px;font-size:14.5px">${v[0]}</button>`).join('');
    stage.querySelectorAll('[data-e]').forEach(b=>b.onclick=()=>s._e(b.dataset.e));stage.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{if(!bit&&z<0){S=S.filter(w=>w!==b.dataset.c);yz();}});stage.querySelectorAll('[data-y]').forEach(b=>b.onclick=()=>s._z(b.dataset.y));bar({main:{l:'Söyle',dis:bit||z>=0||!S.length||!y,on:()=>s._b()}});};
  s._e=w=>{if(!bit&&z<0){S.push(w);yz();}};s._z=k=>{if(!bit&&z<0){y=k;yz();}};
  s._b=()=>{if(bit||z>=0)return;z=0;tries++;yz();setTimeout(()=>{if(bit)return;z=-1;const e=tidCumBak(t,S,y);if(!e){bit=true;yz();return o.bitti(t,tries,'Anlaşıldı');}nkYanlis(tries,{eksik:'Eksik ya da fazla işaret var',sira:'Sıra karıştı',yuz:'Yüzün başka söylüyor'}[e],{eksik:'Cümlenin istediği işaretler ne fazla ne eksik. '+(t.ipk||''),sira:t.ip||'İş yapan önde, iş **sonda**. Soru ve olumsuzluk en sona.',yuz:'Evet ya da hayır bekleyen soruda kaş **kalkar**; ne, nerede sorusunda **iner**. Olumsuzda baş geriye gider.'}[e],()=>{if(e!=='yuz')S=[];yz();});},tidTop(S)*1000/1.15+300);};
  nkDongu((dt,x)=>{if(z>=0)z+=dt*1.15;const q=z>=0&&S.length?tidDizi(S,z):null;tidSahne(x,226,{eller:q?tidAn(q.ad,q.z,q.once):tidDur(),yz:y?TIDYZ[y][1]:{},t:q?tidAd(q.ad):''});});yz();s._coz=()=>{if(!bit){bit=true;tries++;o.bitti(t,tries,'Çözüldü');}};});

R.tidayna=s=>{let i=0,z=0,st=null;const n=s.l.length,kapat=()=>{if(st){st.getTracks().forEach(t=>t.stop());st=null;}};
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead">${fmt(s.b)}</p>`+nkCiz(270,'İşareti yapan kişi, aynadaki gibi')+`<div id="ivk" hidden style="border-radius:14px;overflow:hidden;background:#111;margin-top:8px"><video id="isv" playsinline muted autoplay style="width:100%;display:block;transform:scaleX(-1);max-height:300px;object-fit:cover"></video></div><div style="display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:8px;margin:8px 0">${tidTus('iva','Ön kamerayı aç')}</div><p class="note" id="ivn">Görüntü yalnız bu ekranda durur. Kaydedilmez, hiçbir yere gönderilmez. Kamera istemezsen aynanın karşısına geç.</p>`;
  const vd=$('isv'),yz=()=>{z=0;bar({alt:i?{l:'Önceki',on:()=>{i--;yz();}}:null,main:{l:i<n-1?`Oldu, sıradaki (${i+1}/${n})`:'Bitirdim',on:()=>{if(i<n-1){i++;yz();}else{kapat();cur.done++;cur.xp+=15;upd();next();}}}});};
  $('iva').onclick=async()=>{if(st){kapat();$('ivk').hidden=true;$('iva').textContent='Ön kamerayı aç';return;}try{const m=await navigator.mediaDevices.getUserMedia({video:{facingMode:'user',width:{ideal:640}},audio:false});if($('isv')!==vd){m.getTracks().forEach(t=>t.stop());return;}st=m;vd.srcObject=m;$('ivk').hidden=false;$('iva').textContent='Kamerayı kapat';const w=setInterval(()=>{if($('isv')!==vd||!st){clearInterval(w);kapat();}},500);}catch(e){$('ivn').textContent='Kamera açılamadı. Sorun değil, bir aynanın karşısında da olur.';}};
  nkDongu((dt,x)=>{const a=s.l[i],D=tidSure(a)+.6;z+=dt*.8;if(z>D)z=0;tidSahne(x,270,{eller:tidAn(a,z),yz:tidSon(a).yz,ayna:1,yol:z>.45?a:0,t:tidAd(a)});});yz();s._auto=()=>{i=n-1;yz();};};

/* scene actors: tidk = framed signer (one sign or a list c), centre 0,0 ; {c, x2.., yaw, ayna, t, kisi:'elif'} */
ACT.tidk=(x,a)=>{const W=a.gen||480,H=a.yuk||290,L=[].concat(a.c||[]),z=a.T||0,k=(H-10)/250;x.save();x.beginPath();x.rect(-W/2,-H/2,W,H);x.clip();x.translate(-W/2,-H/2);aR(x,0,0,W,H,0,a.fon||'#d8e2ea');x.translate(W/2,118*k+6);x.scale(k,k);const p=a.kisi==='elif'?tidElif:a.kisi==='can'?{ust:'#3f7a4c',sac:'#1f1712'}:{};let el=tidDur(),yz={},yol=0;if(L.length){const D=tidTop(L)+.8,q=z?tidDizi(L,z%D):{ad:L[L.length-1],z:99,once:null};el=tidAn(q.ad,q.z,q.once);yz=tidSon(q.ad).yz;yol=a.yol!==0&&q.z>.45?q.ad:0;}tidIns(x,{...p,eller:el,yaw:a.yaw||0,ayna:a.ayna,yz:{...yz,...(a.yz?TIDYZ[a.yz][1]:{}),...(a.yuz||{})}});if(yol)tidYol(x,yol,a.yaw,a.ayna);x.restore();if(a.t)bdeEt(x,a.t,0,H/2-20,'#fff');bdeIsr(x,a.isaret);};

HERO.isaret={html:()=>{const c=document.createElement('canvas');c.width=400;c.height=240;const x=c.getContext('2d');x.fillStyle='#d8e2ea';x.fillRect(0,0,400,240);[['ev',{}],['tesekkur',tidElif],['ozur',{ust:'#3f7a4c',sac:'#1f1712'}]].forEach(([a,p],i)=>{x.save();x.translate(70+i*130,112);x.scale(.82,.82);tidIns(x,{...p,eller:tidAn(a,99),yz:{gul:.8}});x.restore();});return`<div class="hvb"><img src="${c.toDataURL('image/png')}" alt="" style="width:100%;display:block"></div>`;},bind:()=>{}};
