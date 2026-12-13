/* ── Drift (top-down car physics) ──────────────────────────────────────────
     drift  real-time pad with a cone. Bicycle model with Pacejka-like tyres, rear-wheel drive,
            friction circle on the rear axle (throttle eats lateral grip), weight transfer, handbrake.
            Front grip is 0.85× so the car understeers at the limit unless provoked.
            s.task: grip (one lap round the cone within s.R m, never |β|>s.bmax) | kick (slide past
            s.b1° then straighten without spinning) | hold (s.need s in a 15–60° drift) | circle
            (s.laps full turns of the car while drifting) | trans (drift one way, then the other).
            s.hb shows the handbrake; s.side 1 left / -1 right; s.v0 start speed m/s; s.T time limit.
            s.mu grip (wet pad 0.75 default).
     controls: steer pad (drag, self-centres), GAS and EL FRENİ held; keyboard ← → ↑ space.
     bot: s._auto() runs dfSim (the reference driver) and passes when it succeeds.          */
/*DFCORE*/
const DFP={m:1200,Iz:1600,a:1.15,b:1.35,h:0.5,mu:0.75,Bp:9,Bf:7,Br:12,kf:0.85,Cp:1.6,Fmax:6200,P:140000,dmax:0.65,g:9.81};
function dfNew(o){return Object.assign({x:0,y:0,psi:0,vx:8,vy:0,r:0,d:0,ax:0,t:0,thr:0,hb:0,steer:0,brk:0},o||{});}
function dfTire(al,Fz,mu,B){return -mu*Fz*Math.sin(DFP.Cp*Math.atan((B||DFP.Bp)*al));}
function dfStep(c,dt){const P=DFP,L=P.a+P.b,mu=c.mu||P.mu;
  const dTarget=c.steer*P.dmax;c.d+=Math.max(-3*dt,Math.min(3*dt,dTarget-c.d));
  const Fzf=Math.max(500,P.m*P.g*P.b/L-P.m*c.ax*P.h/L),Fzr=Math.max(500,P.m*P.g*P.a/L+P.m*c.ax*P.h/L);
  const vx=Math.max(Math.abs(c.vx),1)*Math.sign(c.vx||1);
  const af=Math.atan2(c.vy+P.a*c.r,Math.abs(vx))-c.d*Math.sign(vx),ar=Math.atan2(c.vy-P.b*c.r,Math.abs(vx));
  let Fyf=dfTire(af,Fzf,mu*DFP.kf,DFP.Bf),Fxf=-(c.brk||0)*0.6*mu*Fzf*Math.sign(c.vx);
  const fl=Math.hypot(Fxf,Fyf),lim=mu*DFP.kf*Fzf;if(fl>lim){Fxf*=lim/fl;Fyf*=lim/fl;}
  let Fxr=c.hb?-Math.sign(c.vx)*mu*Fzr*3:Math.min(P.Fmax,P.P/Math.max(3,Math.abs(c.vx)))*c.thr-(c.brk||0)*0.4*mu*Fzr*Math.sign(c.vx);
  let Fyr=c.hb?-mu*Fzr*0.5*Math.sign(ar)*Math.min(1,Math.abs(ar)*8):dfTire(ar,Fzr,mu,DFP.Br);
  const lr=mu*Fzr,tot=Math.hypot(Fxr,Fyr);c.spin=0;if(tot>lr){const k=lr*0.93/tot;Fxr*=k;Fyr*=k;c.spin=1;}
  const drag=0.4*c.vx*Math.abs(c.vx)+0.015*P.m*P.g*Math.sign(c.vx);
  const ax=(Fxr+Fxf*Math.cos(c.d)-Fyf*Math.sin(c.d)-drag)/P.m,ay=(Fyr+Fyf*Math.cos(c.d)+Fxf*Math.sin(c.d))/P.m;
  c.vx+=(ax+c.vy*c.r)*dt;c.vy+=(ay-c.vx*c.r)*dt;c.r+=((P.a*(Fyf*Math.cos(c.d)+Fxf*Math.sin(c.d))-P.b*Fyr)/P.Iz)*dt;
  if(Math.abs(c.vx)<0.3&&c.thr===0){c.vx*=0.9;c.vy*=0.9;c.r*=0.9;}
  c.ax=ax;c.x+=(c.vx*Math.cos(c.psi)-c.vy*Math.sin(c.psi))*dt;c.y+=(c.vx*Math.sin(c.psi)+c.vy*Math.cos(c.psi))*dt;c.psi+=c.r*dt;c.t+=dt;
  c.slipR=Math.abs(ar);c.slipF=Math.abs(af);return c;}
function dfBeta(c){return Math.atan2(c.vy,Math.max(0.5,Math.abs(c.vx)))*180/Math.PI;}
function dfSpeed(c){return Math.hypot(c.vx,c.vy);}

/* task tracker: s.task grip|kick|hold|circle|trans; returns '' running, 'ok', or a fail reason */
function dfTk(){return{hold:0,ang:0,pa:null,kick:0,calm:0,yaw:0,side:0,phase:0,msg:''};}
function dfTrack(tk,c,dt,s){const b=dfBeta(c),ab=Math.abs(b),v=dfSpeed(c),cx=s.cx||0,cy=s.cy||0,dist=Math.hypot(c.x-cx,c.y-cy);
  if(dist>(s.wall||90))return'wall';
  const drifting=ab>=15&&ab<=60&&v>4;tk.msg='';
  if(ab>95&&v>2&&s.task!=='grip'){tk.hold=0;tk.yaw=0;tk.phase=0;tk.spun=(tk.spun||0)+1;return s.task==='kick'?'spinx':'spin';}
  if(s.task==='grip'){if(ab>(s.bmax||8))return b<0?'over':'over';const a=Math.atan2(c.y-cy,c.x-cx);if(tk.pa!=null){let d=a-tk.pa;if(d>Math.PI)d-=2*Math.PI;if(d<-Math.PI)d+=2*Math.PI;if(dist<=(s.R||30))tk.ang+=d;else tk.msg='far';}tk.pa=a;
    if(c.slipF>0.14&&v>6)tk.msg='under';return Math.abs(tk.ang)>=2*Math.PI?'ok':'';}
  if(s.task==='kick'){if(ab>=(s.b1||25))tk.kick=1;if(tk.kick&&ab<6&&Math.abs(c.r)<0.7&&v>3)tk.calm+=dt;else tk.calm=0;return tk.calm>=0.5?'ok':'';}
  if(s.task==='hold'){if(drifting)tk.hold+=dt;return tk.hold>=(s.need||4)?'ok':'';}
  if(s.task==='circle'){if(drifting)tk.yaw+=c.r*dt;return Math.abs(tk.yaw)>=2*Math.PI*(s.laps||1)?'ok':'';}
  if(s.task==='trans'){const sd=Math.sign(b);if(drifting){if(tk.phase===0){tk.side=sd;tk.hold+=dt;if(tk.hold>=1.2)tk.phase=1;}else if(tk.phase===1&&sd===-tk.side){tk.phase=2;tk.hold=0;}else if(tk.phase===2&&sd===-tk.side){tk.hold+=dt;if(tk.hold>=1.2)return'ok';}}
    else if(tk.phase===0)tk.hold=0;return'';}
  return'';}
/* reference driver used by validate and the test bot */
function dfBot(c,s,st){const b=dfBeta(c),P=DFP,side=st.side||1,bt=st.bt||32;
  if(s.task==='grip'){const cx=s.cx||0,cy=s.cy||0,dx=c.x-cx,dy=c.y-cy,dist=Math.hypot(dx,dy),R=(s.R||30)*0.7;
    const hd=Math.atan2(dy,dx)+Math.PI/2*side,err=Math.atan2(Math.sin(hd-c.psi),Math.cos(hd-c.psi))+side*(dist-R)*0.03;c.steer=Math.max(-1,Math.min(1,err*2.5));c.thr=dfSpeed(c)<9?0.35:0.1;c.hb=0;return;}
  if(s.task==='kick'){if(!st.k&&Math.abs(b)<(s.b1||25)+3){c.steer=side;c.thr=1;c.hb=s.hb&&c.t<0.6?1:0;return;}st.k=1;c.hb=0;c.thr=0.15;const fa=Math.atan2(c.vy+P.a*c.r,Math.max(1,c.vx));c.steer=Math.max(-1,Math.min(1,fa/P.dmax*0.8));return;}
  if(s.task==='trans'&&!st.sw&&st.tk&&st.tk.phase===1){st.sw=1;st.side=side*-1;st.tin=c.t;}
  const sd=st.side||1;if(!st.go&&Math.abs(b)<bt*0.6&&!(st.tin&&c.t-st.tin>0.6)){c.steer=sd;c.thr=1;c.hb=0;if(st.tin&&c.t-st.tin<0.6){c.thr=0.2;c.steer=sd;}return;}st.go=1;if(st.tin&&!st.g2){st.g2=1;}
  const fa=Math.atan2(c.vy+P.a*c.r,Math.max(1,c.vx));c.steer=Math.max(-1,Math.min(1,fa/P.dmax+0.04*(b+sd*bt)));c.thr=Math.max(0,Math.min(1,0.4+0.02*(bt-Math.abs(b))));c.hb=0;}
function dfSim(s,T){const c=dfNew({vx:s.v0||10,x:s.x0??0,y:s.y0??-(s.side||1)*(s.R?s.R*0.7:20),psi:s.psi0??0});const tk=dfTk(),st={side:s.side||1,tk},dt=1/120;
  for(let i=0;i<(T||s.T||30)/dt;i++){dfBot(c,s,st);dfStep(c,dt);const r=dfTrack(tk,c,dt,s);if(r==='ok')return{ok:1,t:c.t};if(r&&r!=='spin'&&r!=='')return{ok:0,why:r,t:c.t};}return{ok:0,why:'time',tk};}
/*DFCORE-END*/
let DFSID=0;
const DFTIP={wall:['Pistten çıktın','Kayarken gazı bırakmak ve direksiyonu kaydığın yöne çevirmek aracı toplar.'],over:['Arka kaydı','Bu turda tutuşta kalmalısın: virajda gaz yumuşak, direksiyon sakin.'],spinx:['Fırıldak','Arka kayınca direksiyonu kaydığı yöne çevir (karşı direksiyon) ve gazı azalt.'],time:['Süre doldu','Gaz ile açıyı, direksiyon ile yönü ayarla. Açı büyürse gaz kes, küçülürse gaz ver.']};
R.drift=function(s){const id=++DFSID,side=s.side||1;let c,tk,run=false,raf=0,marks=[],steerIn=0,gas=0,hb=0,last=0,acc=0,done=false,tries=0,note='',noteT=0;
  const reset=()=>{c=dfNew({vx:s.v0||10,x:s.x0??0,y:s.y0??-side*(s.R?s.R*0.7:20),psi:s.psi0??0,mu:s.mu});tk=dfTk();marks=[];note='';};reset();
  const goalTxt={grip:`Koninin çevresinde bir tur, ${s.R||30} m içinde, kaymadan`,kick:`Arkayı ${s.b1||25}°’den fazla kaydır, sonra düzelt`,hold:`${s.need||4} saniye drift (15–60°)`,circle:`Drift ederek ${s.laps||1} tam tur dön`,trans:'Bir yöne drift, sonra öbür yöne geçiş'}[s.task];
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="dfwrap"><canvas id="dfc" width="680" height="560"></canvas>
    <div class="dfhud"><span id="dfv">0</span><small>km/sa</small></div><div class="dfbeta"><svg viewBox="-50 -46 100 52"><path d="M-40 0 A40 40 0 0 1 40 0" class="dfarc"/><path id="dfok" class="dfokb"/><line id="dfnd" x1="0" y1="0" x2="0" y2="-38" class="dfnd"/></svg><b id="dfb">0°</b><small>drift açısı</small></div>
    <div class="dfgoal"><span>${esc(goalTxt)}</span><i><u id="dfp"></u></i></div><div class="dfnote" id="dfn"></div></div>
    <div class="dfctl"><div class="dfst" id="dfst"><i id="dfsk"></i><span>◀ direksiyon ▶</span></div>${s.hb?`<button class="dfhb" id="dfhb">EL<br>FRENİ</button>`:''}<button class="dfgas" id="dfgas">GAZ</button></div>`;
  const cv=$('dfc'),g=cv.getContext('2d');
  const arc=(a0,a1)=>{const p=a=>[Math.sin(a*Math.PI/180)*40,-Math.cos(a*Math.PI/180)*40];const[x0,y0]=p(a0),[x1,y1]=p(a1);return`M${x0} ${y0} A40 40 0 0 1 ${x1} ${y1}`;};
  $('dfok').setAttribute('d',s.task==='grip'?arc(-(s.bmax||8),s.bmax||8):arc(15,60)+' '+arc(-60,-15));
  const draw=()=>{const W=cv.width,H=cv.height,k=11,cx=s.cx||0,cy=s.cy||0;g.fillStyle='#4a4d52';g.fillRect(0,0,W,H);
    const X=x=>W/2+(x-c.x)*k*2/2*1,Y=y=>H/2-(y-c.y)*k;
    g.strokeStyle='rgba(255,255,255,.07)';g.lineWidth=2;const gx=Math.floor((c.x-50)/10)*10,gy=Math.floor((c.y-50)/10)*10;for(let i=0;i<12;i++){g.beginPath();g.moveTo(X(gx+i*10),0);g.lineTo(X(gx+i*10),H);g.stroke();g.beginPath();g.moveTo(0,Y(gy+i*10));g.lineTo(W,Y(gy+i*10));g.stroke();}
    g.strokeStyle='rgba(255,255,255,.35)';g.setLineDash([12,12]);g.beginPath();g.arc(X(cx),Y(cy),(s.R||20)*k,0,7);g.stroke();g.setLineDash([]);
    g.strokeStyle='#c0392b';g.lineWidth=6;g.beginPath();g.arc(X(cx),Y(cy),(s.wall||90)*k,0,7);g.stroke();
    g.fillStyle='rgba(20,20,20,.55)';for(const m of marks)g.fillRect(X(m[0])-2,Y(m[1])-2,4,4);
    g.fillStyle='#ff7a1a';g.beginPath();g.moveTo(X(cx),Y(cy)-14);g.lineTo(X(cx)-9,Y(cy)+8);g.lineTo(X(cx)+9,Y(cy)+8);g.fill();g.fillStyle='#fff';g.fillRect(X(cx)-5,Y(cy)-3,10,3);
    g.save();g.translate(W/2,H/2);
    const vw=Math.atan2(c.vx*Math.sin(c.psi)+c.vy*Math.cos(c.psi),c.vx*Math.cos(c.psi)-c.vy*Math.sin(c.psi)),sp=dfSpeed(c);
    if(sp>1){g.strokeStyle='#5ab0ff';g.lineWidth=4;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(vw)*(30+sp*3),-Math.sin(vw)*(30+sp*3));g.stroke();}
    g.rotate(-c.psi);const Lc=4.4*k,Wc=1.85*k;
    g.fillStyle='#111';[[1.2,0.8],[1.2,-0.8],[-1.3,0.8],[-1.3,-0.8]].forEach(([wx,wy],i)=>{g.save();g.translate(wx*k,-wy*k);if(i<2)g.rotate(-c.d);g.fillRect(-0.35*k,-0.13*k,0.7*k,0.26*k);g.restore();});
    g.fillStyle='#e8c22c';g.fillRect(-Lc/2,-Wc/2,Lc,Wc);g.fillStyle='#2b3a4a';g.fillRect(Lc*0.08,-Wc/2+3,Lc*0.2,Wc-6);g.fillRect(-Lc*0.32,-Wc/2+4,Lc*0.14,Wc-8);g.fillStyle='#fff8c0';g.fillRect(Lc/2-4,-Wc/2+2,4,5);g.fillRect(Lc/2-4,Wc/2-7,4,5);
    g.restore();
    const b=dfBeta(c);$('dfv').textContent=Math.round(sp*3.6);$('dfb').textContent=Math.round(Math.abs(b))+'°';$('dfnd').setAttribute('transform',`rotate(${Math.max(-90,Math.min(90,-b))})`);
    const pr=s.task==='grip'?Math.abs(tk.ang)/(2*Math.PI):s.task==='kick'?(tk.kick?0.5+tk.calm:Math.min(0.5,Math.abs(b)/(s.b1||25)/2)):s.task==='hold'?tk.hold/(s.need||4):s.task==='circle'?Math.abs(tk.yaw)/(2*Math.PI*(s.laps||1)):(tk.phase===0?tk.hold/1.2/3:tk.phase===1?0.4:0.5+tk.hold/1.2/2);
    $('dfp').style.width=Math.min(100,pr*100)+'%';$('dfn').textContent=note;};
  const stop=()=>{run=false;cancelAnimationFrame(raf);};
  const win=()=>{if(done)return;done=true;stop();tries++;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=25;hit(tries===1);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  const fail=r=>{stop();tries++;if(tries===1)cur.tot++;cur.combo=0;buzz();const T=DFTIP[r]||DFTIP.time;bar({fb:{ok:false,t:T[0],x:T[1]},alt:{l:'Şimdilik geç',on:pass},main:{l:'Tekrar dene',on:()=>{reset();draw();go();}}});};
  const frame=ts=>{if(DFSID!==id||!document.body.contains(cv)){stop();return;}if(!run)return;const dt0=Math.min(0.05,(ts-(last||ts))/1000);last=ts;acc+=dt0;
    while(acc>=1/120){acc-=1/120;c.steer=steerIn;c.thr=gas;c.hb=hb;dfStep(c,1/120);
      if((c.spin||c.hb||c.slipR>0.12)&&dfSpeed(c)>2){const ca=Math.cos(c.psi),sa=Math.sin(c.psi);for(const w of[0.8,-0.8])marks.push([c.x-1.3*ca-w*sa,c.y-1.3*sa+w*ca]);if(marks.length>2400)marks.splice(0,2);}
      const r=dfTrack(tk,c,1/120,s);if(r==='ok'){draw();win();return;}if(r==='spin'){note='Fırıldak! Sayaç sıfırlandı: gazı kes, toparla.';noteT=c.t;}else if(r){draw();fail(r);return;}
      if(c.t>(s.T||40)){draw();fail('time');return;}}
    if(tk.msg==='under'&&c.t-noteT>1.5){note='Ön kayıyor: araç dönmüyor, düz gidiyor. Yavaşla.';noteT=c.t;}if(tk.msg==='far'&&c.t-noteT>1.5){note='Koniden uzaklaştın: çemberin içine dön.';noteT=c.t;}if(c.t-noteT>2.5)note='';
    draw();raf=requestAnimationFrame(frame);};
  const go=()=>{done=false;run=true;last=0;acc=0;bar({main:{l:'Baştan başlat',on:()=>{reset();draw();}},alt:{l:'Şimdilik geç',on:()=>{stop();pass();}}});raf=requestAnimationFrame(frame);};
  const hold=(el,set)=>{if(!el)return;el.onpointerdown=e=>{e.preventDefault();el.setPointerCapture(e.pointerId);set(1);el.classList.add('on');};const up=()=>{set(0);el.classList.remove('on');};el.onpointerup=up;el.onpointercancel=up;el.oncontextmenu=e=>e.preventDefault();};
  hold($('dfgas'),v=>gas=v);hold($('dfhb'),v=>hb=v);
  const st=$('dfst'),setS=e=>{const r=st.getBoundingClientRect();steerIn=Math.max(-1,Math.min(1,-((e.clientX-r.left)/r.width*2-1)*1.15));$('dfsk').style.left=(50-steerIn*45)+'%';};
  st.onpointerdown=e=>{e.preventDefault();st.setPointerCapture(e.pointerId);setS(e);};st.onpointermove=e=>{if(st.hasPointerCapture(e.pointerId))setS(e);};st.onpointerup=st.onpointercancel=()=>{steerIn=0;$('dfsk').style.left='50%';};
  const K={ArrowLeft:0,ArrowRight:0};const kd=e=>{if(DFSID!==id){document.removeEventListener('keydown',kd);document.removeEventListener('keyup',ku);return;}if(e.key in K){K[e.key]=1;steerIn=K.ArrowLeft-K.ArrowRight;e.preventDefault();}if(e.key==='ArrowUp'){gas=1;e.preventDefault();}if(e.key===' '&&s.hb){hb=1;e.preventDefault();}};
  const ku=e=>{if(e.key in K){K[e.key]=0;steerIn=K.ArrowLeft-K.ArrowRight;}if(e.key==='ArrowUp')gas=0;if(e.key===' ')hb=0;};document.addEventListener('keydown',kd);document.addEventListener('keyup',ku);
  s._auto=()=>{stop();const r=dfSim(s);if(r.ok)win();else fail(r.why);};
  draw();bar({main:{l:'Başla',on:go},alt:{l:'Şimdilik geç',on:pass}});};
HERO.drift={html:()=>`<div class="hdf"><svg viewBox="0 0 220 90"><path d="M20 70 Q90 80 120 50 T200 20" class="hdfm"/><path d="M28 78 Q96 88 126 58 T206 28" class="hdfm"/><g transform="translate(160 32) rotate(-55)"><rect x="-22" y="-9" width="44" height="18" rx="3" fill="#e8c22c"/><rect x="2" y="-7" width="9" height="14" fill="#2b3a4a"/></g><path d="M160 32 l34 -2" class="hdfv"/></svg></div>`,bind:()=>{}};
