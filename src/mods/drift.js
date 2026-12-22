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
/* rescue task: the rear is pushed out once at 1.2 s */
function dfIce(c,s,tk){if(s.task==='kurtar'&&!tk.it&&c.t>1.2){tk.it=1;c.r+=1.25*(s.side||1);c.vy-=1.6*(s.side||1);}}
function dfTrack(tk,c,dt,s){const b=dfBeta(c),ab=Math.abs(b),v=dfSpeed(c),cx=s.cx||0,cy=s.cy||0,dist=Math.hypot(c.x-cx,c.y-cy);
  if(dist>(s.wall||90))return'wall';
  const drifting=ab>=15&&ab<=60&&v>4;tk.msg='';
  if(ab>95&&v>2&&s.task!=='grip'){tk.hold=0;tk.yaw=0;tk.phase=0;tk.spun=(tk.spun||0)+1;return s.task==='kick'?'spinx':'spin';}
  if(s.task==='kurtar'){if(ab>75)return'spinx';if(Math.abs(c.y)>(s.yol||4.2))return'yol';if(tk.it){if(ab>=9)tk.kick=1;if(ab<5&&Math.abs(c.r)<0.35)tk.calm+=dt;else tk.calm=0;return tk.calm>=1.1?'ok':'';}return'';}
  if(s.task==='grip'){if(ab>(s.bmax||8))return b<0?'over':'over';const a=Math.atan2(c.y-cy,c.x-cx);if(tk.pa!=null){let d=a-tk.pa;if(d>Math.PI)d-=2*Math.PI;if(d<-Math.PI)d+=2*Math.PI;if(dist<=(s.R||30))tk.ang+=d;else tk.msg='far';}tk.pa=a;
    if(c.slipF>0.14&&v>6)tk.msg='under';return Math.abs(tk.ang)>=2*Math.PI?'ok':'';}
  if(s.task==='kick'){if(ab>=(s.b1||25))tk.kick=1;if(tk.kick&&ab<6&&Math.abs(c.r)<0.7&&v>3)tk.calm+=dt;else tk.calm=0;return tk.calm>=0.5?'ok':'';}
  if(s.task==='hold'){if(drifting)tk.hold+=dt;return tk.hold>=(s.need||4)?'ok':'';}
  if(s.task==='circle'){if(drifting)tk.yaw+=c.r*dt;return Math.abs(tk.yaw)>=2*Math.PI*(s.laps||1)?'ok':'';}
  if(s.task==='trans'){const sd=Math.sign(b);if(drifting){if(tk.phase===0){tk.side=sd;tk.hold+=dt;if(tk.hold>=1.2)tk.phase=1;}else if(tk.phase===1&&sd===-tk.side){tk.phase=2;tk.hold=0;}else if(tk.phase===2&&sd===-tk.side){tk.hold+=dt;if(tk.hold>=1.2)return'ok';}}
    else if(tk.phase===0)tk.hold=0;return'';}
  return'';}
function dfCoach(s,c,tk){const b=Math.abs(dfBeta(c)),v=dfSpeed(c)*3.6,dist=Math.hypot(c.x-(s.cx||0),c.y-(s.cy||0));
  if(s.task==='kurtar')return !tk.it?'Düz git. Birazdan arka kayacak…':b>7?'Direksiyonu arkanın kaydığı yana çevir!':'Toparlandı: direksiyonu hemen ortaya getir.';
  if(v<8)return 'Gaza bas, hızlan.';
  if(s.task==='grip'){if(b>5)return 'Arka kaymaya başladı: gazı bırak.';if(dist>(s.R||30)*0.9)return 'Çemberin kenarındasın: direksiyonu koniye doğru çevir.';if(tk.msg==='under')return 'Ön kayıyor, araç dönmüyor: gazı bırak, direksiyonu daha fazla çevirme.';if(dist<(s.R||30)*0.3)return 'Koniye çok yakınsın: direksiyonu biraz aç.';return 'İyi gidiyorsun: gaza hafif bas, koni yanında kalsın.';}
  if(s.task==='kick'){if(!tk.kick)return b<8?(s.hb?'Direksiyonu çevir, EL FRENİ’ne kısa bas.':'Direksiyonu çevir ve gaza bas: arka kaysın.'):'Arka kayıyor… açı '+(s.b1||25)+'°’yi geçsin.';return b>6?'Şimdi karşı direksiyon: direksiyonu kaydığın yöne çevir, gazı azalt.':'Düzeldi: direksiyonu ortala, sakin git.';}
  if(b<15)return 'Açı az: direksiyonu çevirip gaz ver, arka kaysın.';if(b>50)return 'Açı çok büyük: gazı azalt, karşı direksiyonu artır.';
  if(s.task==='trans'&&tk.phase===1)return 'Şimdi geç: gazı kısa kes, direksiyonu öbür yana çevir, yeniden gaz.';
  return 'Tut! Açıyı gazla ayarla, direksiyon karşıda.';}
/* reference driver used by validate and the test bot */
function dfBot(c,s,st){const b=dfBeta(c),P=DFP,side=st.side||1,bt=st.bt||32;
  if(s.task==='grip'){const cx=s.cx||0,cy=s.cy||0,dx=c.x-cx,dy=c.y-cy,dist=Math.hypot(dx,dy),R=(s.R||30)*0.7;
    const hd=Math.atan2(dy,dx)+Math.PI/2*side,err=Math.atan2(Math.sin(hd-c.psi),Math.cos(hd-c.psi))+side*(dist-R)*0.03;c.steer=Math.max(-1,Math.min(1,err*2.5));c.thr=dfSpeed(c)<9?0.35:0.1;c.hb=0;return;}
  if(s.task==='kurtar'){const fa=Math.atan2(c.vy+P.a*c.r,Math.max(1,c.vx)),hd=Math.atan2(Math.sin(c.psi),Math.cos(c.psi));c.steer=Math.max(-1,Math.min(1,(fa*1.0-hd*0.55-c.y*0.05-c.r*0.12)/P.dmax));c.thr=0.05;c.hb=0;return;}
  if(s.task==='kick'){if(!st.k&&Math.abs(b)<(s.b1||25)+3){c.steer=side;c.thr=1;c.hb=s.hb&&c.t<0.6?1:0;return;}st.k=1;c.hb=0;c.thr=0.15;const fa=Math.atan2(c.vy+P.a*c.r,Math.max(1,c.vx));c.steer=Math.max(-1,Math.min(1,fa/P.dmax*0.8));return;}
  if(s.task==='trans'&&!st.sw&&st.tk&&st.tk.phase===1){st.sw=1;st.side=side*-1;st.tin=c.t;}
  const sd=st.side||1;if(!st.go&&Math.abs(b)<bt*0.6&&!(st.tin&&c.t-st.tin>0.6)){c.steer=sd;c.thr=1;c.hb=0;if(st.tin&&c.t-st.tin<0.6){c.thr=0.2;c.steer=sd;}return;}st.go=1;if(st.tin&&!st.g2){st.g2=1;}
  const fa=Math.atan2(c.vy+P.a*c.r,Math.max(1,c.vx));c.steer=Math.max(-1,Math.min(1,fa/P.dmax+0.04*(b+sd*bt)));c.thr=Math.max(0,Math.min(1,0.4+0.02*(bt-Math.abs(b))));c.hb=0;}
function dfSim(s,T){const c=dfNew({vx:s.v0||10,x:s.x0??0,y:s.y0??-(s.side||1)*(s.R?s.R*0.7:20),psi:s.psi0??0,mu:s.mu});const tk=dfTk(),st={side:s.side||1,tk},dt=1/120;
  for(let i=0;i<(T||s.T||30)/dt;i++){dfBot(c,s,st);dfIce(c,s,tk);dfStep(c,dt);const r=dfTrack(tk,c,dt,s);if(r==='ok')return{ok:1,t:c.t};if(r&&r!=='spin'&&r!=='')return{ok:0,why:r,t:c.t};}return{ok:0,why:'time',tk};}
/*DFCORE-END*/
let DFSID=0;
const DFTIP={yol:['Yoldan çıktın','Direksiyonu geç ya da az çevirdin. Arka hangi yana kayıyorsa direksiyonu hemen o yana çevir, araç doğrulunca ortala.'],wall:['Pistten çıktın','Kayarken gazı bırakmak ve direksiyonu kaydığın yöne çevirmek aracı toplar.'],over:['Arka kaydı','Bu turda tutuşta kalmalısın: virajda gaz yumuşak, direksiyon sakin.'],spinx:['Fırıldak','Arka kayınca direksiyonu kaydığı yöne çevir (karşı direksiyon) ve gazı azalt.'],time:['Süre doldu','Gaz ile açıyı, direksiyon ile yönü ayarla. Açı büyürse gaz kes, küçülürse gaz ver.']};
R.drift=function(s){const id=++DFSID,side=s.side||1;let c,tk,run=false,raf=0,marks=[],steerIn=0,gas=0,hb=0,last=0,acc=0,done=false,tries=0,note='',noteT=0;
  const reset=()=>{c=dfNew({vx:s.v0||10,x:s.x0??0,y:s.y0??-side*(s.R?s.R*0.7:20),psi:s.psi0??0,mu:s.mu});tk=dfTk();marks=[];note='';};reset();
  const goalTxt={grip:`Koninin çevresinde bir tur, ${s.R||30} m içinde, kaymadan`,kick:`Arkayı ${s.b1||25} dereceden fazla kaydır, sonra düzelt`,hold:`${s.need||4} saniye drift (15–60°)`,circle:`Drift ederek ${s.laps||1} tam tur dön`,trans:'Bir yöne drift, sonra öbür yöne geçiş',kurtar:'Kayınca toparla, yolda kal'}[s.task];
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="dfwrap"><canvas id="dfc" width="680" height="560"></canvas>
    <div class="dfhud"><span id="dfv">0</span><small>km/sa</small></div><div class="dfbeta"><svg viewBox="-50 -46 100 52"><path d="M-40 0 A40 40 0 0 1 40 0" class="dfarc"/><path id="dfok" class="dfokb"/><line id="dfnd" x1="0" y1="0" x2="0" y2="-38" class="dfnd"/></svg><b id="dfb">0°</b><small>drift açısı</small></div>
    <div class="dfgoal"><span>${esc(goalTxt)}</span><i><u id="dfp"></u></i></div><div class="dfnote" id="dfn"></div></div><p class="dfcoach" id="dfco">Başla’ya bas, sonra direksiyon ve gazla sür.</p>
    <div class="dfctl"><div class="dfst" id="dfst"><i id="dfsk"></i><span>◀ direksiyon ▶</span></div>${s.hb?`<button class="dfhb" id="dfhb">EL<br>FRENİ</button>`:''}<button class="dfgas" id="dfgas">GAZ</button></div>`;
  const cv=$('dfc'),g=cv.getContext('2d');
  const arc=(a0,a1)=>{const p=a=>[Math.sin(a*Math.PI/180)*40,-Math.cos(a*Math.PI/180)*40];const[x0,y0]=p(a0),[x1,y1]=p(a1);return`M${x0} ${y0} A40 40 0 0 1 ${x1} ${y1}`;};
  $('dfok').setAttribute('d',s.task==='grip'?arc(-(s.bmax||8),s.bmax||8):arc(15,60)+' '+arc(-60,-15));
  const draw=()=>{const W=cv.width,H=cv.height,k=s.task==='kurtar'?13:9,cx=s.cx||0,cy=s.cy||0;g.fillStyle=s.task==='kurtar'?'#8fa3b1':'#4a4d52';g.fillRect(0,0,W,H);if(s.task==='kurtar'){g.fillStyle='#5d666d';g.fillRect(0,H/2+(c.y-4.5)*k*1,W,9*k);g.fillStyle='#f4f7f9';for(let q=-3;q<8;q++){const lx=(q*12-((c.x%12)+12)%12)*k;g.fillRect(lx,H/2+c.y*k-2,5*k,4);}}
    const X=x=>W/2+(x-c.x)*k,Y=y=>H/2-(y-c.y)*k;
    g.strokeStyle='rgba(255,255,255,.07)';g.lineWidth=2;const gx=Math.floor((c.x-50)/10)*10,gy=Math.floor((c.y-50)/10)*10;for(let i=0;i<12;i++){g.beginPath();g.moveTo(X(gx+i*10),0);g.lineTo(X(gx+i*10),H);g.stroke();g.beginPath();g.moveTo(0,Y(gy+i*10));g.lineTo(W,Y(gy+i*10));g.stroke();}
    if(s.task!=='kurtar'){g.strokeStyle='rgba(255,255,255,.35)';g.setLineDash([12,12]);g.beginPath();g.arc(X(cx),Y(cy),(s.R||20)*k,0,7);g.stroke();g.setLineDash([]);
    g.strokeStyle='#c0392b';g.lineWidth=6;g.beginPath();g.arc(X(cx),Y(cy),(s.wall||90)*k,0,7);g.stroke();}
    g.fillStyle='rgba(20,20,20,.55)';for(const m of marks)g.fillRect(X(m[0])-2,Y(m[1])-2,4,4);
    if(s.task!=='kurtar'){g.fillStyle='#ff7a1a';g.beginPath();g.moveTo(X(cx),Y(cy)-14);g.lineTo(X(cx)-9,Y(cy)+8);g.lineTo(X(cx)+9,Y(cy)+8);g.fill();g.fillStyle='#fff';g.fillRect(X(cx)-5,Y(cy)-3,10,3);
    {const qx=X(cx),qy=Y(cy);if(qx<0||qx>W||qy<0||qy>H){const a=Math.atan2(qy-H/2,qx-W/2),ex=W/2+Math.cos(a)*(W/2-28),ey=H/2+Math.sin(a)*(H/2-28);g.save();g.translate(ex,ey);g.rotate(a);g.fillStyle='#ff7a1a';g.beginPath();g.moveTo(16,0);g.lineTo(-10,-11);g.lineTo(-10,11);g.fill();g.restore();}}}
    g.save();g.translate(W/2,H/2);
    const vw=Math.atan2(c.vx*Math.sin(c.psi)+c.vy*Math.cos(c.psi),c.vx*Math.cos(c.psi)-c.vy*Math.sin(c.psi)),sp=dfSpeed(c);
    if(sp>1){g.strokeStyle='#5ab0ff';g.lineWidth=4;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(vw)*(30+sp*3),-Math.sin(vw)*(30+sp*3));g.stroke();}
    g.rotate(-c.psi);const cs=26/k*1.0;g.scale(cs,cs);const Lc=4.4*k,Wc=1.85*k;
    g.fillStyle='#111';[[1.2,0.8],[1.2,-0.8],[-1.3,0.8],[-1.3,-0.8]].forEach(([wx,wy],i)=>{g.save();g.translate(wx*k,-wy*k);if(i<2)g.rotate(-c.d);g.fillRect(-0.35*k,-0.13*k,0.7*k,0.26*k);g.restore();});
    g.fillStyle='#e8c22c';g.fillRect(-Lc/2,-Wc/2,Lc,Wc);g.fillStyle='#2b3a4a';g.fillRect(Lc*0.08,-Wc/2+3,Lc*0.2,Wc-6);g.fillRect(-Lc*0.32,-Wc/2+4,Lc*0.14,Wc-8);g.fillStyle='#fff8c0';g.fillRect(Lc/2-4,-Wc/2+2,4,5);g.fillRect(Lc/2-4,Wc/2-7,4,5);
    g.restore();
    const b=dfBeta(c);$('dfv').textContent=Math.round(sp*3.6);$('dfb').textContent=Math.round(Math.abs(b))+'°';$('dfnd').setAttribute('transform',`rotate(${Math.max(-90,Math.min(90,-b))})`);
    const pr=s.task==='kurtar'?(tk.it?0.3+tk.calm/1.1*0.7:0.1):s.task==='grip'?Math.abs(tk.ang)/(2*Math.PI):s.task==='kick'?(tk.kick?0.5+tk.calm:Math.min(0.5,Math.abs(b)/(s.b1||25)/2)):s.task==='hold'?tk.hold/(s.need||4):s.task==='circle'?Math.abs(tk.yaw)/(2*Math.PI*(s.laps||1)):(tk.phase===0?tk.hold/1.2/3:tk.phase===1?0.4:0.5+tk.hold/1.2/2);
    $('dfp').style.width=Math.min(100,pr*100)+'%';$('dfn').textContent=note;};
  const stop=()=>{run=false;cancelAnimationFrame(raf);};
  const win=()=>{if(done)return;done=true;stop();tries++;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=25;hit(tries===1);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  const fail=r=>{stop();tries++;if(tries===1)cur.tot++;cur.combo=0;buzz();const T=DFTIP[r]||DFTIP.time;bar({fb:{ok:false,t:T[0],x:T[1]},alt:{l:'Şimdilik geç',on:pass},main:{l:'Tekrar dene',on:()=>{reset();draw();go();}}});};
  const frame=ts=>{if(DFSID!==id||!document.body.contains(cv)){stop();return;}if(!run)return;const dt0=Math.min(0.05,(ts-(last||ts))/1000);last=ts;acc+=dt0*(s.hiz||1);
    while(acc>=1/120){acc-=1/120;c.steer=steerIn;c.thr=gas;c.hb=hb;dfIce(c,s,tk);dfStep(c,1/120);
      if((c.spin||c.hb||c.slipR>0.12)&&dfSpeed(c)>2){const ca=Math.cos(c.psi),sa=Math.sin(c.psi);for(const w of[0.8,-0.8])marks.push([c.x-1.3*ca-w*sa,c.y-1.3*sa+w*ca]);if(marks.length>2400)marks.splice(0,2);}
      const r=dfTrack(tk,c,1/120,s);if(r==='ok'){draw();win();return;}if(r==='spin'){note='Fırıldak! Sayaç sıfırlandı: gazı kes, toparla.';noteT=c.t;}else if(r){draw();fail(r);return;}
      if(c.t>(s.T||40)){draw();fail('time');return;}}
    if(tk.msg==='under'&&c.t-noteT>1.5){note='Ön kayıyor: araç dönmüyor, düz gidiyor. Yavaşla.';noteT=c.t;}if(tk.msg==='far'&&c.t-noteT>1.5){note='Koniden uzaklaştın: çemberin içine dön.';noteT=c.t;}if(c.t-noteT>2.5)note='';
    if(c.t-(tk.coT||0)>0.4){tk.coT=c.t;$('dfco').textContent=dfCoach(s,c,tk);}draw();raf=requestAnimationFrame(frame);};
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
/* figures for the explanation cards (s.w = dffig, s.fig picks the picture; dfgrip = draggable friction circle) */
const dfCar=(x,y,rot,o={})=>{const fw=o.fw||0,c=o.c||'#e8c22c',lk=o.lock;
  const wh=(wx,wy,a,red)=>`<g transform="translate(${wx} ${wy}) rotate(${a})"><rect x="-6" y="-2.6" width="12" height="5.2" rx="1" fill="${red?'#d33':'#111'}"/></g>`;
  return `<g transform="translate(${x} ${y}) rotate(${rot})">${wh(14,-11,fw)}${wh(14,11,fw)}${wh(-15,-11,0,lk)}${wh(-15,11,0,lk)}<rect x="-24" y="-10" width="48" height="20" rx="4" fill="${c}"/><rect x="3" y="-8" width="9" height="16" rx="1.5" fill="#2b3a4a"/><rect x="-17" y="-7" width="6" height="14" rx="1" fill="#2b3a4a"/>${o.w?`<circle cx="15" cy="0" r="${o.w[0]}" fill="#c9581a" opacity=".55"/><circle cx="-15" cy="0" r="${o.w[1]}" fill="#c9581a" opacity=".55"/>`:''}</g>`;};
const dfAr=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),h=9;return `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${c}" stroke-width="${w||4}" fill="none" stroke-linecap="round"/><path d="M${x2} ${y2} L${x2-h*Math.cos(a-0.45)} ${y2-h*Math.sin(a-0.45)} L${x2-h*Math.cos(a+0.45)} ${y2-h*Math.sin(a+0.45)}Z" fill="${c}"/>`;};
const dfT=(x,y,t,c,a)=>`<text x="${x}" y="${y}" fill="${c||'#fff'}" font-size="12" font-weight="800" text-anchor="${a||'middle'}">${t}</text>`;
const dfArc=(cx,cy,r,x1,y1,x2,y2,c)=>{const a1=Math.atan2(y1-cy,x1-cx),a2=Math.atan2(y2-cy,x2-cx);return `<path d="M${cx+r*Math.cos(a1)} ${cy+r*Math.sin(a1)} A${r} ${r} 0 0 1 ${cx+r*Math.cos(a2)} ${cy+r*Math.sin(a2)}" stroke="${c}" stroke-width="3" fill="none"/>`;};
const DFFIG={
 under:()=>`<path d="M20 150 Q40 40 160 30 L300 30" stroke="#666" stroke-width="46" fill="none"/><path d="M20 150 Q40 40 160 30 L300 30" stroke="#2f9a3a" stroke-width="3" stroke-dasharray="7 6" fill="none"/>${dfCar(50,100,-60,{fw:-25})}${dfAr(62,80,96,22,'#e05a3a')}${dfT(104,22,'araç buraya gidiyor','#ff9a7a','start')}${dfT(200,66,'istenen yol','#7fdc8a')}`,
 over:()=>`<path d="M20 150 Q40 40 160 30 L300 30" stroke="#666" stroke-width="46" fill="none"/>${dfCar(70,66,-20,{fw:-10})}${dfAr(80,60,130,34,'#5ab0ff')}<path d="M44 92 q-16 -6 -14 -26" stroke="#e05a3a" stroke-width="4" fill="none"/>${dfAr(30,70,31,62,'#e05a3a',4)}${dfT(30,120,'arka dışa kayar','#ff9a7a','start')}${dfT(176,60,'gidilen yön','#9fd0ff')}`,
 counter:()=>`<rect x="0" y="0" width="300" height="160" fill="#555"/>${dfCar(130,92,-40,{fw:40})}${dfAr(150,78,240,60,'#5ab0ff')}${dfAr(160,60,200,22,'#ccc',3)}${dfT(290,84,'gidilen yön','#9fd0ff','end')}${dfT(196,16,'burnun baktığı yön','#ddd','end')}${dfT(150,148,'ön tekerlekler gidilen yöne bakıyor','#ffe48a')}`,
 angle:()=>`<rect x="0" y="0" width="300" height="160" fill="#555"/>${dfCar(110,95,-40)}${dfAr(128,80,200,20,'#ccc',3)}${dfAr(128,80,240,74,'#5ab0ff')}${dfArc(128,80,62,200,20,240,74,'#ffe48a')}${dfT(232,52,'drift açısı','#ffe48a','start')}${dfT(204,16,'burun','#ddd','start')}${dfT(244,92,'gidiş','#9fd0ff','start')}`,
 weight:()=>`<rect x="0" y="0" width="300" height="160" fill="#555"/>${dfCar(150,80,0,{w:[14,5],c:'#e8c22c'})}${dfAr(110,128,190,128,'#e05a3a')}${dfT(150,150,'fren: ağırlık öne biner','#ff9a7a')}${dfT(205,50,'ön: daha çok tutar','#fff','start')}${dfT(95,50,'arka: hafifler','#fff','end')}`,
 hb:()=>`<rect x="0" y="0" width="300" height="160" fill="#555"/>${dfCar(150,90,-25,{lk:1})}<path d="M118 112 q-26 -4 -30 -34" stroke="#e05a3a" stroke-width="4" fill="none"/>${dfAr(90,86,88,76,'#e05a3a')}${dfT(150,150,'kilitli arka tekerlekler yana tutunamaz','#ff9a7a')}${dfT(60,40,'arka savrulur','#ff9a7a')}`,
 gas:()=>`<rect x="0" y="0" width="300" height="160" fill="#555"/>${dfCar(80,90,-15)}${dfAr(96,86,150,72,'#5ab0ff',3)}${dfT(80,140,'az gaz: küçük açı','#fff')}${dfCar(220,90,-55)}${dfAr(232,74,290,72,'#5ab0ff',3)}${dfT(220,140,'çok gaz: büyük açı','#fff')}`,
 trans:()=>`<rect x="0" y="0" width="300" height="160" fill="#555"/><path d="M20 130 C90 130 90 30 150 80 S220 30 290 30" stroke="#2f9a3a" stroke-width="3" stroke-dasharray="7 6" fill="none"/>${dfCar(70,112,-80)}${dfCar(220,50,30)}${dfT(70,154,'sola drift','#fff')}${dfT(220,92,'sağa drift','#fff')}${dfT(150,24,'gazı kısa kes, ağırlık öne savrulsun','#ffe48a')}`,
 esp:()=>`<rect x="0" y="0" width="300" height="160" fill="#555"/>${dfCar(150,80,-15)}<circle cx="122" cy="96" r="13" fill="none" stroke="#ffe48a" stroke-width="3"/>${dfT(70,134,'tek tekere fren','#ffe48a')}${dfT(220,134,'motor gücü kısılır','#ffe48a')}${dfT(150,26,'ESP kaymayı algılar','#fff')}`,
 diff:()=>`<rect x="0" y="0" width="300" height="160" fill="#555"/><rect x="40" y="40" width="70" height="80" fill="#cfe8ff" opacity=".55"/>${dfT(75,36,'buz','#cfe8ff')}<rect x="80" y="74" width="140" height="8" fill="#888"/><rect x="128" y="66" width="44" height="24" rx="4" fill="#aaa"/>${dfT(150,106,'diferansiyel','#fff')}<rect x="66" y="56" width="22" height="44" rx="4" fill="#111"/><rect x="212" y="56" width="22" height="44" rx="4" fill="#111"/><path d="M60 50 a16 16 0 1 1 -2 6" stroke="#e05a3a" stroke-width="3" fill="none"/>${dfT(77,138,'boşa dönüyor','#ff9a7a')}${dfT(223,138,'duruyor','#fff')}`,
 tour:()=>`<rect x="0" y="0" width="300" height="200" rx="10" fill="#4a4d52"/><circle cx="150" cy="90" r="62" stroke="rgba(255,255,255,.45)" stroke-dasharray="6 6" fill="none"/><path d="M150 82 l-6 12 h12z" fill="#ff7a1a"/>${dfCar(150,140,0)}${dfAr(176,140,214,140,'#5ab0ff',3)}${dfT(16,26,'29','#fff','start')}<path d="M232 30 A26 26 0 0 1 284 30" stroke="#999" stroke-width="5" fill="none"/><path d="M252 10 A26 26 0 0 1 264 10" stroke="#2f9a3a" stroke-width="5" fill="none"/>
   <rect x="0" y="206" width="190" height="44" rx="10" fill="#efe7dc"/><circle cx="95" cy="226" r="11" stroke="#555" stroke-width="3" fill="none"/><rect x="198" y="206" width="102" height="44" rx="10" fill="#2f9a3a"/>${dfT(249,233,'GAZ','#fff')}
   ${[[30,40,1],[258,58,2],[222,128,3],[150,50,4],[60,214,5],[284,214,6]].map(([x,y,n])=>`<circle cx="${x}" cy="${y}" r="11" fill="#d9322a" stroke="#fff" stroke-width="2"/>${dfT(x,y+4,n)}`).join('')}`};
const DFTOUR=['Hız','Drift açısı: ibre yeşil bölgedeyse doğru','Mavi çizgi: aracın gerçekte gittiği yön','Koni ve kesik çizgili çember: görev alanı','Direksiyon: parmağını sağa sola kaydır','GAZ: basılı tuttukça gaz'];
W.dffig={top:true,html:s=>`<svg viewBox="0 0 300 ${s.fig==='tour'?250:160}" class="dffig">${DFFIG[s.fig]()}</svg>${s.fig==='tour'?`<ol class="dftour">${DFTOUR.map(t=>`<li>${t}</li>`).join('')}</ol>`:''}`,bind:()=>{}};
W.dfgrip={top:true,html:()=>`<div class="dfgw wdrag"><svg viewBox="-112 -112 224 224" id="dfgs"><circle r="80" class="dfgc"/><line x1="-100" x2="100" y1="0" y2="0" class="dfga"/><line y1="-100" y2="100" x1="0" x2="0" class="dfga"/>
  <text y="-90" class="dfgt">gaz</text><text y="102" class="dfgt">fren</text><text x="-104" y="-6" class="dfgt" style="text-anchor:start">sola</text><text x="104" y="-6" class="dfgt" style="text-anchor:end">sağa</text><circle id="dfgd" r="11" cx="0" cy="-40"/></svg><p id="dfgm" class="dfgm"></p></div>`,
  bind:()=>{const sv=$('dfgs'),d=$('dfgd');const set=(x,y)=>{d.setAttribute('cx',x);d.setAttribute('cy',y);const r=Math.hypot(x,y),out=r>80;d.setAttribute('class',out?'bad':'');
    const what=[y<-15?'gaz':y>15?'fren':'',Math.abs(x)>15?'direksiyon':''].filter(Boolean).join(' + ')||'boşta';
    $('dfgm').innerHTML=out?`<b class="dfgx">${what}: sınır aşıldı, lastik kayıyor!</b>`:`<b>${what}</b>: lastik tutunuyor (gücün %${Math.round(r/80*100)}’i kullanılıyor)`;};
    const mv=e=>{const p=sv.createSVGPoint();p.x=e.clientX;p.y=e.clientY;const q=p.matrixTransform(sv.getScreenCTM().inverse());set(Math.max(-105,Math.min(105,q.x)),Math.max(-105,Math.min(105,q.y)));};
    sv.onpointerdown=e=>{e.preventDefault();sv.setPointerCapture(e.pointerId);mv(e);};sv.onpointermove=e=>{if(sv.hasPointerCapture(e.pointerId))mv(e);};set(0,-40);}};

/* car seen from above for the guided pages; r = body angle (0 = facing right), fw = front wheels relative to the body, duman smoke at the rear, kil locked rear wheels, guc 'on'|'arka' driven axle */
ACT.oto=(x,a)=>{const w=(X,Y,g,c)=>{x.save();x.translate(X,Y);x.rotate(g*Math.PI/180);aR(x,-10,-4,20,8,2,c);x.restore();},T=a.T||0;
  if(a.duman)for(let i=0;i<5;i++){const u=(T*0.8+i/5)%1;x.save();x.globalAlpha=(a.O??1)*(1-u)*0.5;aE(x,'#cfd4d8',-34-u*34,(i%2?14:-14)+Math.sin(i*9)*8,8+u*16);x.restore();}
  w(24,-18,a.fw||0,a.guc==='on'?'#e0342b':'#1d1d22');w(24,18,a.fw||0,a.guc==='on'?'#e0342b':'#1d1d22');w(-25,-18,0,a.kil||a.guc==='arka'?'#e0342b':'#1d1d22');w(-25,18,0,a.kil||a.guc==='arka'?'#e0342b':'#1d1d22');
  aR(x,-42,-17,84,34,9,a.c||'#e8b92c');aR(x,4,-13,14,26,4,'#2b3a4a');aR(x,-31,-11,9,22,3,'#2b3a4a');aR(x,-20,-13,22,26,4,'rgba(255,255,255,.22)');aR(x,37,-15,5,8,2,'#fff8c0');aR(x,37,7,5,8,2,'#fff8c0');
  if(a.on1){aE(x,'rgba(224,52,43,.45)',24,0,8+a.on1*3);}if(a.ark1){aE(x,'rgba(224,52,43,.45)',-25,0,8+a.ark1*3);}if(a.t){x.save();x.rotate(-(a.r||0)*Math.PI/180);aT(x,a.t,0,52,15,a.tc||'#fff');x.restore();}};
ACT.viraj=(x,a)=>{x.strokeStyle='#8a8f94';x.lineWidth=96;x.beginPath();x.moveTo(-40,300);x.quadraticCurveTo(40,60,500,70);x.stroke();x.strokeStyle='#fff';x.lineWidth=3;x.setLineDash([16,12]);x.beginPath();x.moveTo(-40,300);x.quadraticCurveTo(40,60,500,70);x.stroke();x.setLineDash([]);};
ACT.duzyol=(x,a)=>{aR(x,-20,-52,520,104,0,a.c||'#8a8f94');for(let i=0;i<9;i++)aR(x,i*60,-2,34,4,0,'#fff');};
ACT.pay=(x,a)=>{const W=a.w||320,k=[['fren / gaz',a.g||0,'#c0392b'],['dönüş',a.d||0,'#2e6fb5']];x.strokeStyle='#1d1d22';x.lineWidth=3;aR(x,-W/2,-22,W,44,6,'#fff');let X=-W/2;for(const [t,v,c] of k){const q=W*v/100;if(q>1){aR(x,X,-22,q,44,0,c);if(q>54)aT(x,t,X+q/2,6,15,'#fff');}X+=q;}x.strokeRect(-W/2,-22,W,44);};
