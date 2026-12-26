/* ── Yelken (top-down dinghy) ───────────────────────────────────────────────
     yksail  real-time water view, wind always from the top (north). Boat model: speed polar by
             true wind angle × sail efficiency by angle of attack on the APPARENT wind (boat speed
             pulls it forward), luffing when eased too far, stalling when over-trimmed; heel from
             apparent wind² (capsize past 40°), gusts (dark water, then 8.5 m/s for 5 s); in the
             no-go zone (<30°) the boat stops and drifts back, rudder needs speed; a gybe with the
             boom out past 35° is a crash gybe. Tiller is real: push it left, the bow goes right.
             s.task trim (heading locked, hold ≥92% of best speed 3 s) | reach (s.m marks in order)
             | mob (stop beside s.p: <7 m, <0.8 m/s). s.h0 heading, s.p0 start, s.sh0 sheet, s.v0,
             s.gust, s.cg (crash gybe fails), s.auto (sheet trims itself), s.T time limit.
     ykpic   picture question: s.mode 'rule' two boats s.B[{x,y,h,k}] → which gives way (computed);
             s.mode 'name' one boat heading s.h → point of sail name among s.o (indices of YKNAMES).
     bot: s._auto() runs ykSim (the reference helmsman) and passes when it succeeds.          */
/*YKCORE*/
const YKD=Math.PI/180,YKP={W:5,gW:8.5,k:13,cap:40,mr:10};
function ykWrap(a){return((a+180)%360+360)%360-180;}
function ykPolar(twa){twa=Math.abs(twa);const T=[[0,0],[32,0],[38,0.18],[45,0.5],[55,0.6],[90,0.72],[110,0.75],[135,0.68],[160,0.58],[180,0.52]];for(let i=1;i<T.length;i++)if(twa<=T[i][0]){const[a0,v0]=T[i-1],[a1,v1]=T[i];return v0+(v1-v0)*(twa-a0)/(a1-a0);}return 0.52;}
function ykAs(ab){return ab<=108?18:ab-90;}
function ykEff(al,ab){const as=ykAs(ab);if(al<=as)return Math.pow(Math.max(0,(al-3)/(as-3)),0.7);return Math.max(0.35,Math.exp(-Math.pow((al-as)/24,2)));}
function ykIdeal(ab){return Math.max(0,Math.min(90,ab-ykAs(ab)));}
function ykGust(t,s){if(!s.gust)return{g:0,warn:0};const P=s.gp||16,t0=s.g0||6;if(t<t0-3)return{g:0,warn:0};const ph=((t-t0)%P+P)%P;if(t>=t0&&ph<5)return{g:Math.min(1,ph/0.7,(5-ph)/0.7),warn:0};return{g:0,warn:ph>P-3?1:0};}
function ykNew(s){return{x:(s.p0||[0,0])[0],y:(s.p0||[0,0])[1],h:s.h0??90,v:s.v0??2,sh:s.sh0??30,b:Math.min(s.sh0??30,88),til:0,heel:0,t:0,W:YKP.W,side:0,ev:'',al:0,ab:90,twa:0};}
function ykApp(c,wd){const tE=-c.W*Math.sin(wd*YKD),tN=-c.W*Math.cos(wd*YKD),bE=c.v*Math.sin(c.h*YKD),bN=c.v*Math.cos(c.h*YKD),aE=tE-bE,aN=tN-bN;return{beta:ykWrap(Math.atan2(-aE,-aN)/YKD-c.h),spd:Math.hypot(aE,aN)};}
function ykStep(c,dt,s){const wd=s.wd||0,gu=ykGust(c.t,s);c.W=YKP.W+(s.gw||YKP.gW-YKP.W)*gu.g;c.gw=gu.warn;c.gg=gu.g;c.ev='';
  const twa=ykWrap(wd-c.h),ap=ykApp(c,wd),ab=Math.abs(ap.beta),sd=Math.sign(ap.beta);c.twa=twa;c.ab=ab;c.beta=ap.beta;c.aw=ap.spd;
  if(c.side===0)c.side=sd||1;else if(sd&&sd!==c.side&&ab>3){c.ev=ab>100?(c.b>35?'crash':'gybe'):'tack';c.side=sd;}
  const bt=Math.min(c.sh,ab);c.b+=Math.max(-150*dt,Math.min(150*dt,bt-c.b));
  const al=Math.max(0,ab-c.b),as=ykAs(ab),eff=ykEff(al,ab);c.al=al;c.as=as;c.eff=eff;
  const sc=ab<25?0:ab<=60?1:ab>=150?0.05:1-(ab-60)/90*0.95,pw=al>as?1+(al-as)/40:eff;
  const ht=22*Math.pow(ap.spd/7,2)*sc*pw;c.heel+=(ht-c.heel)*Math.min(1,dt/0.6);
  let vt=Math.abs(twa)<30?-0.25:c.W*ykPolar(twa)*eff;if(c.heel>25)vt*=Math.max(0.3,1-(c.heel-25)/30);
  c.v+=(vt-c.v)*(vt>c.v?1/4:1/5)*dt;
  let w=-c.til*YKP.k*Math.max(0.35,Math.abs(c.v))*(c.v<-0.05?-1:1);if(Math.abs(twa)<30&&Math.abs(c.v)<0.6)w+=-(Math.sign(twa)||1)*4;
  c.h=ykWrap(c.h+w*dt);c.x+=c.v*Math.sin(c.h*YKD)*dt;c.y+=c.v*Math.cos(c.h*YKD)*dt;c.t+=dt;return c;}
function ykTk(){return{i:0,hold:0,tacks:0,gybes:0,msg:''};}
function ykTrack(tk,c,dt,s){tk.msg='';if(c.heel>YKP.cap)return'cap';if(c.ev==='crash'){if(s.cg)return'crash';}if(c.ev==='tack')tk.tacks++;if(c.ev==='gybe'||c.ev==='crash')tk.gybes++;
  if(Math.hypot(c.x,c.y)>(s.wall||600))return'far';
  if(s.task==='trim'){const vb=c.W*ykPolar(s.h0??90);if(c.v>=0.92*vb)tk.hold+=dt;else tk.hold=0;return tk.hold>=3?'ok':'';}
  if(s.task==='mob'){const d=Math.hypot(c.x-s.p[0],c.y-s.p[1]);if(d<7&&Math.abs(c.v)<0.8)return'ok';if(d<7&&c.v>1.4)tk.msg='fast';return'';}
  const m=s.m[tk.i];if(Math.hypot(c.x-m[0],c.y-m[1])<YKP.mr){tk.i++;if(tk.i>=s.m.length)return'ok';}return'';}
/* reference helmsman; o.dumb: direct | noease | loose | nostop */
function ykBot(c,s,st,o){o=o||{};const wd=s.wd||0,ap=ykApp(c,wd),ab=Math.abs(ap.beta);let sh=ykIdeal(ab);
  if(s.task==='trim'){c.sh=o.fixed?(s.sh0??30):sh;c.til=0;return;}
  let P,stop=0;if(s.task==='mob'){const side=st.ms||(st.ms=Math.sign(ykWrap(Math.atan2(c.x-s.p[0],c.y-s.p[1])/YKD-wd))||1),ha=wd+side*62,A=[s.p[0]-34*Math.sin(ha*YKD),s.p[1]-34*Math.cos(ha*YKD)];
    if(!st.ph&&Math.hypot(c.x-A[0],c.y-A[1])<9)st.ph=1;P=st.ph||o.dumb==='direct'?s.p:A;const d=Math.hypot(c.x-s.p[0],c.y-s.p[1]);if((st.ph||o.dumb==='direct')&&o.dumb!=='nostop'&&d<Math.max(5,c.v*5.2+2))stop=1;}
  else P=s.m[st.tk.i];
  const B=Math.atan2(P[0]-c.x,P[1]-c.y)/YKD,rel=ykWrap(B-wd),hs=Math.sign(ykWrap(c.h-wd))||1;let tgt=B;
  if(o.dumb!=='direct'){if(Math.abs(rel)<46)tgt=wd+hs*46;else if(Math.abs(rel)>168)tgt=wd+hs*166;}
  if(o.dumb!=='loose'&&Math.abs(ykWrap(c.h-wd))>130&&Math.sign(ykWrap(tgt-wd))!==hs&&Math.abs(ykWrap(tgt-wd))>100){c.sh=10;if(c.b>18){tgt=c.h;}}
  else c.sh=sh;
  if(stop)c.sh=90;
  if(s.gust&&o.dumb!=='noease'&&c.heel>24)c.sh=Math.min(90,c.sh+(c.heel-24)*4);
  const err=ykWrap(tgt-c.h),wv=Math.max(-36,Math.min(36,err*1.5));c.til=Math.max(-1,Math.min(1,-wv/(YKP.k*Math.max(0.35,Math.abs(c.v)))));}
function ykSim(s,o){const c=ykNew(s),tk=ykTk(),st={tk},dt=1/30;for(let i=0;i<(s.T||90)/dt;i++){ykBot(c,s,st,o);ykStep(c,dt,s);const r=ykTrack(tk,c,dt,s);if(r==='ok')return{ok:1,t:+c.t.toFixed(1),tacks:tk.tacks,gybes:tk.gybes};if(r)return{ok:0,why:r,t:+c.t.toFixed(1)};}return{ok:0,why:'time',x:Math.round(c.x),y:Math.round(c.y),i:tk.i};}
/* right of way: boats [{h,x,y,k:'sail'|'motor'}], wind from wd. returns index that gives way */
function ykGive(B,wd){wd=wd||0;const[a,b]=B;if((a.k==='motor')!==(b.k==='motor'))return a.k==='motor'?0:1;
  const ta=Math.sign(ykWrap(wd-a.h)),tb=Math.sign(ykWrap(wd-b.h));if(ta!==tb)return ta<0?0:1;
  const up=p=>p.x*Math.sin(wd*YKD)+p.y*Math.cos(wd*YKD);return up(a)>up(b)?0:1;}
function ykName(twa){twa=Math.abs(twa);return twa<40?0:twa<55?1:twa<80?2:twa<110?3:twa<160?4:5;}
const YKNAMES=['Kör nokta','Orsa','Dar apaz','Apaz','Geniş apaz','Pupa'];
/*YKCORE-END*/
let YKSID=0;
const YKTIP={cap:['Devrildin','Ani rüzgârda yelken fazla güç üretti. Koyu su gelince iskotayı laçka et: yelken biraz titresin, tekne doğrulur.'],crash:['Kontrolsüz kavança','Bumba bütün açıklığıyla öbür yana savruldu. Önce iskotayı çek (bumba ortaya gelsin), sonra dön, sonra laçka et.'],far:['Çok açıldın','Şamandıraya dön: ekranın kenarındaki ok yönü gösteriyor.']};
function ykBoatPath(g,L,B){g.beginPath();g.moveTo(0,-L/2);g.bezierCurveTo(B*0.62,-L*0.28,B/2,L*0.2,B*0.42,L/2);g.lineTo(-B*0.42,L/2);g.bezierCurveTo(-B/2,L*0.2,-B*0.62,-L*0.28,0,-L/2);g.closePath();}
function ykCoach(s,c,tk,auto){const tw=Math.abs(c.twa);
  if(c.heel>30)return 'Çok yattı: iskotayı laçka et.';
  if(c.gw&&c.t>3)return 'Koyu su geliyor: ani rüzgâr! İskotayı laçka etmeye hazır ol.';
  if(tw<38&&c.v<1.5)return 'Kör noktadasın: rüzgâra bu kadar dar gidilmez. Yekeyle pruvayı rüzgârdan uzaklaştır.';
  if(!auto&&c.al<c.as-6)return 'Yelken titriyor: iskotayı biraz çek.';
  if(!auto&&c.al>c.as+12)return 'Yelken fazla çekili: iskotayı laçka et, titremeye başlayınca biraz geri çek.';
  const m=s.task==='mob'?s.p:s.task==='reach'?s.m[tk.i]:null;if(m){const dx=m[0]-c.x,dy=m[1]-c.y,br=Math.atan2(dx,dy)/YKD,tbr=Math.abs(ykWrap((s.wd||0)-br)),d=ykWrap(br-c.h);
    if(tbr<40&&Math.hypot(dx,dy)>20)return 'Hedef rüzgâr üstünde: dümdüz gidemezsin. Orsa git, hedef yanına gelince tramola at.';
    if(Math.abs(d)>20)return d>0?'Hedef sağında: yekeyi sola it.':'Hedef solunda: yekeyi sağa it.';}
  return 'Güzel: yelken dolu, rotadasın.';}
R.yksail=function(s){const id=++YKSID,lock=s.task==='trim',auto=!!s.auto;let c,tk,run=false,raf=0,last=0,acc=0,done=false,tries=0,note='',noteT=-9,til=0,shIn=s.sh0??30,shK=0,wake=[],wt=0;
  const reset=()=>{c=ykNew(s);ykStep(c,0,s);tk=ykTk();wake=[];note='';shIn=s.sh0??30;if($('yksh'))$('yksh').value=shIn;};
  const goalTxt=lock?'En hızlı iskota ayarını bul ve 3 saniye tut':s.task==='mob'?'Kazazedenin yanında dur (7 m içinde, neredeyse durmuş)':s.m.length>1?`${s.m.length} şamandırayı sırayla dolaş`:'Şamandıraya ulaş';
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="ykwrap"><canvas id="ykc" width="680" height="600"></canvas>
    <div class="ykhud"><b id="ykv">0</b><small>knot</small><em id="ykts"></em></div>
    <div class="ykdial"><svg viewBox="-50 -50 100 100"><circle r="40" class="ykdc"/><path d="M0 0 L${-40*Math.sin(40*YKD)} ${-40*Math.cos(40*YKD)} A40 40 0 0 1 ${40*Math.sin(40*YKD)} ${-40*Math.cos(40*YKD)}Z" class="ykng"/><path d="M0 -49 L-5 -41 L5 -41Z" fill="#fff"/><g id="ykdn"><path d="M0 -30 L6 -14 L6 22 L-6 22 L-6 -14Z" class="ykdb"/></g></svg><small id="ykpn"></small></div>
    <div class="ykheel"><svg viewBox="-50 -48 100 52"><path d="M-40 0 A40 40 0 0 1 40 0" class="ykha"/><path d="M${-40*Math.sin(30*YKD)} ${-40*Math.cos(30*YKD)} A40 40 0 0 0 ${-40*Math.sin(40*YKD)} ${-40*Math.cos(40*YKD)}" class="ykhr"/><path d="M${40*Math.sin(30*YKD)} ${-40*Math.cos(30*YKD)} A40 40 0 0 1 ${40*Math.sin(40*YKD)} ${-40*Math.cos(40*YKD)}" class="ykhr"/><line id="ykhn" x1="0" y1="0" x2="0" y2="-38" class="ykhd"/></svg><small>yatma <b id="ykhl">0°</b></small></div>
    <div class="ykgoal"><span>${esc(goalTxt)}</span><i><u id="ykp"></u></i></div><div class="yknote" id="ykn"></div></div><p class="dfcoach" id="ykco">${lock?'Başla’ya bas. Rota sabit, yalnız iskotayı oynat.':auto?'Başla’ya bas. İskota kendi ayarlanıyor, sen yekeyi tut.':'Başla’ya bas. Yekeyle dön, iskotayla güç ver.'}</p>
    <div class="ykctl">${lock?'':`<div class="ykpad" id="ykpad"><svg viewBox="-60 -50 120 70"><line x1="-56" y1="12" x2="56" y2="12" class="yktr"/><g id="yktl"><line x1="0" y1="12" x2="0" y2="-40" class="yktb"/><circle cx="0" cy="-40" r="6" class="yktk"/><line x1="0" y1="12" x2="0" y2="26" class="ykrd"/></g></svg><span>yeke · ittiğin yönün <b>tersine</b> döner</span></div>`}
    ${auto?'':`<label class="yksh"><small>iskota</small><span>çek</span><input type="range" id="yksh" min="0" max="90" step="1" value="${shIn}"><span>laçka</span></label>`}</div>`;
  reset();const cv=$('ykc'),g=cv.getContext('2d');
  const draw=()=>{const W=cv.width,H=cv.height,k=4.2,X=x=>W/2+(x-c.x)*k,Y=y=>H/2-(y-c.y)*k;
    g.fillStyle='#1d6b93';g.fillRect(0,0,W,H);
    if(c.gg>0){g.fillStyle=`rgba(8,28,58,${0.32*c.gg})`;g.fillRect(0,0,W,H);}
    else if(s.gust){const P=s.gp||16,t0=s.g0||6,ph=((c.t-t0)%P+P)%P,pr=c.t<t0?(c.t-(t0-3))/3:(ph-(P-3))/3;if(pr>0&&pr<=1){const gr=g.createLinearGradient(0,0,0,H*pr);gr.addColorStop(0,'rgba(8,28,58,.35)');gr.addColorStop(1,'rgba(8,28,58,0)');g.fillStyle=gr;g.fillRect(0,0,W,H*pr);}}
    g.strokeStyle='rgba(255,255,255,.16)';g.lineWidth=2;const cs=24,ox=Math.floor((c.x-W/2/k)/cs),oy=Math.floor((c.y-H/2/k)/cs);
    for(let i=ox;i<ox+W/k/cs+2;i++)for(let j=oy;j<oy+H/k/cs+2;j++){const r=Math.sin(i*12.9898+j*78.233)*43758.5453,f=r-Math.floor(r),wx=i*cs+f*cs,wy=j*cs+((f*7)%1)*cs;g.beginPath();g.arc(X(wx),Y(wy),7,Math.PI*1.15,Math.PI*1.85);g.stroke();}
    g.strokeStyle='rgba(255,255,255,.28)';g.lineWidth=1.5;const sp=c.W*k*1.6,off=(c.t*sp)%120;for(let i=0;i<7;i++)for(let j=-1;j<6;j++){const sx=((i*97+j*41)%W),sy=(j*120+off+i*37)%(H+120)-60;g.beginPath();g.moveTo(sx,sy);g.lineTo(sx,sy+18);g.stroke();}
    g.fillStyle='rgba(255,255,255,.5)';for(const w of wake){g.globalAlpha=Math.max(0,1-(c.t-w[2])/6)*0.6;g.beginPath();g.arc(X(w[0]),Y(w[1]),2.5,0,7);g.fill();}g.globalAlpha=1;
    const tgt=s.task==='mob'?[s.p]:s.task==='reach'?s.m:[];
    tgt.forEach((m,i)=>{const px=X(m[0]),py=Y(m[1]),nx=s.task==='mob'||i===tk.i,dn=s.task==='reach'&&i<tk.i;
      if(px<-10||px>W+10||py<-10||py>H+10){if(!nx)return;const a=Math.atan2(py-H/2,px-W/2),ex=W/2+Math.cos(a)*(W/2-26),ey=H/2+Math.sin(a)*(H/2-26);g.save();g.translate(Math.max(20,Math.min(W-20,ex)),Math.max(62,Math.min(H-20,ey)));g.rotate(a);g.fillStyle='#ffb020';g.beginPath();g.moveTo(16,0);g.lineTo(-8,-11);g.lineTo(-8,11);g.fill();g.restore();return;}
      if(s.task==='mob'){g.strokeStyle='#ff4a3a';g.lineWidth=7;g.beginPath();g.arc(px,py,11,0,7);g.stroke();g.fillStyle='#f3c9a0';g.beginPath();g.arc(px,py,5,0,7);g.fill();g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=1.5;g.setLineDash([5,5]);g.beginPath();g.arc(px,py,7*k,0,7);g.stroke();g.setLineDash([]);return;}
      if(nx){g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=1.5;g.setLineDash([5,5]);g.beginPath();g.arc(px,py,YKP.mr*k,0,7);g.stroke();g.setLineDash([]);}
      g.fillStyle=dn?'#8a9aa6':'#ff8a1a';g.beginPath();g.arc(px,py,13,0,7);g.fill();g.fillStyle=dn?'#fff':'#2a1400';g.font='bold 20px system-ui';g.textAlign='center';g.textBaseline='middle';g.fillText(i+1,px,py+1);});
    g.save();g.translate(W/2,H/2);g.rotate(c.h*YKD);g.scale(2.3,2.3);const L=50,Bm=20;
    g.fillStyle='rgba(0,0,0,.18)';g.save();g.translate(3,4);ykBoatPath(g,L,Bm);g.fill();g.restore();
    g.fillStyle='#f4f1ea';ykBoatPath(g,L,Bm);g.fill();g.strokeStyle='#5b6670';g.lineWidth=1.5;g.stroke();
    g.fillStyle='#cbb894';g.fillRect(-6,4,12,16);
    const sd=c.side||1,bl=30,my=-9,bx=-sd*Math.sin(c.b*YKD)*bl,by=my+Math.cos(c.b*YKD)*bl,fl=c.al<c.as-6,ov=c.al>c.as+12;
    let px=-(by-my)/bl,py=bx/bl;if(px*sd>0){px=-px;py=-py;}const bul=fl?4*Math.sin(c.t*38):6+6*c.eff;
    g.strokeStyle=ov?'#ffd0c8':'#fff';g.fillStyle=ov?'rgba(255,215,205,.9)':'rgba(255,255,255,.92)';g.lineWidth=2.5;g.beginPath();g.moveTo(0,my);g.quadraticCurveTo(bx/2+px*bul*2,(my+by)/2+py*bul*2,bx,by);g.lineTo(0,my);g.fill();
    g.strokeStyle='#33393f';g.lineWidth=3;g.beginPath();g.moveTo(0,my);g.lineTo(bx,by);g.stroke();
    g.strokeStyle='#8a6d3b';g.lineWidth=2.5;const ta=c.til*35*YKD;g.beginPath();g.moveTo(0,L/2-2);g.lineTo(Math.sin(ta)*-16*-1,L/2-2-Math.cos(ta)*16);g.stroke();
    g.fillStyle='#33393f';g.beginPath();g.arc(0,my,3.2,0,7);g.fill();
    const fb=c.beta*YKD;g.strokeStyle='#ffd84a';g.fillStyle='#ffd84a';g.lineWidth=2.5;const wx=-Math.sin(fb)*14,wy=Math.cos(fb)*14;g.beginPath();g.moveTo(-wx*0.3,my-wy*0.3);g.lineTo(wx,my+wy);g.stroke();g.beginPath();g.arc(-wx*0.3,my-wy*0.3,2.5,0,7);g.fill();
    g.restore();
    g.fillStyle='rgba(255,255,255,.9)';g.font='bold 20px system-ui';g.textAlign='left';g.textBaseline='alphabetic';g.fillText('rüzgâr',W/2-38,24);g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.moveTo(W/2+34,8);g.lineTo(W/2+34,30);g.stroke();g.beginPath();g.moveTo(W/2+27,24);g.lineTo(W/2+34,34);g.lineTo(W/2+41,24);g.stroke();
    $('ykv').textContent=(Math.max(0,c.v)*1.944).toFixed(1);$('ykdn').setAttribute('transform',`rotate(${c.h})`);$('ykpn').textContent=YKNAMES[ykName(c.twa)];
    $('ykts').textContent=auto?'':c.al<c.as-6?'yelken titriyor':c.al>c.as+12?'fazla çekili':'yelken dolu';$('ykts').className=!auto&&(c.al<c.as-6||c.al>c.as+12)?'bad':'';
    $('ykhn').setAttribute('transform',`rotate(${-Math.min(50,c.heel)*(c.side||1)})`);$('ykhl').textContent=Math.round(c.heel)+'°';
    const pr=lock?tk.hold/3:s.task==='mob'?0:tk.i/s.m.length;$('ykp').style.width=Math.min(100,pr*100)+'%';$('ykn').textContent=note;
    const tl=$('yktl');if(tl)tl.setAttribute('transform',`rotate(${til*35} 0 12)`);};
  const stop=()=>{run=false;cancelAnimationFrame(raf);};
  const win=()=>{if(done)return;done=true;stop();tries++;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=25;hit(tries===1);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});};
  const fail=r=>{stop();tries++;if(tries===1)cur.tot++;cur.combo=0;buzz();const T=YKTIP[r]||['Süre doldu',s.tip||'Tekrar dene.'];bar({fb:{ok:false,t:T[0],x:T[1]},alt:{l:'Şimdilik geç',on:pass},main:{l:'Tekrar dene',on:()=>{reset();draw();go();}}});};
  const frame=ts=>{if(YKSID!==id||!document.body.contains(cv)){stop();return;}if(!run)return;const dt0=Math.min(0.05,(ts-(last||ts))/1000);last=ts;acc+=dt0;
    while(acc>=1/60){acc-=1/60;if(shK){shIn=Math.max(0,Math.min(90,shIn+shK*40/60));if($('yksh'))$('yksh').value=shIn;}
      c.sh=auto?ykIdeal(c.ab||90):shIn;c.til=lock?0:til;ykStep(c,1/60,s);if(c.t-wt>0.25){wt=c.t;const a=c.h*YKD;wake.push([c.x-Math.sin(a)*5,c.y-Math.cos(a)*5,c.t]);if(wake.length>40)wake.shift();}
      const r=ykTrack(tk,c,1/60,s);if(c.ev==='crash'&&!s.cg){note='Kontrolsüz kavança! Bumba savruldu. Dönmeden önce iskotayı çek.';noteT=c.t;}
      if(c.ev==='tack'&&c.t-noteT>2){note='Tramola!';noteT=c.t;}
      if(r==='ok'){draw();win();return;}if(r){draw();fail(r);return;}if(c.t>(s.T||90)){draw();fail('time');return;}}
    if(c.t-noteT>2.5){note='';if(Math.abs(c.twa)<35&&c.v<1.2){note='Kör noktadasın: rüzgâra bu kadar dar gidilmez. Dümeni bir yana it.';noteT=c.t;}else if(tk.msg==='fast'){note='Çok hızlısın: iskotayı tamamen laçka et, yelken boşalsın.';noteT=c.t;}else if(c.heel>32){note='Çok yattı! İskotayı laçka et.';noteT=c.t-1.8;}else if(c.gw&&c.t>3){note='Koyu su geliyor: ani rüzgâr!';noteT=c.t-1.2;}}
    if(c.t-(tk.coT||0)>0.4){tk.coT=c.t;$('ykco').textContent=ykCoach(s,c,tk,auto);}draw();raf=requestAnimationFrame(frame);};
  const go=()=>{const ld=stage.querySelector('.lead');if(ld)ld.remove();done=false;run=true;last=0;acc=0;bar({main:{l:'Baştan başlat',on:()=>{reset();draw();}},alt:{l:'Şimdilik geç',on:()=>{stop();pass();}}});raf=requestAnimationFrame(frame);};
  const sl=$('yksh');if(sl)sl.oninput=()=>{shIn=+sl.value;};
  const pd=$('ykpad');if(pd){const setT=e=>{const r=pd.getBoundingClientRect();til=Math.max(-1,Math.min(1,((e.clientX-r.left)/r.width*2-1)*1.25));};
    pd.onpointerdown=e=>{e.preventDefault();pd.setPointerCapture(e.pointerId);setT(e);};pd.onpointermove=e=>{if(pd.hasPointerCapture(e.pointerId))setT(e);};pd.onpointerup=pd.onpointercancel=()=>{til=0;};}
  const K={ArrowLeft:0,ArrowRight:0};const kd=e=>{if(YKSID!==id){document.removeEventListener('keydown',kd);document.removeEventListener('keyup',ku);return;}if(e.key in K&&!lock){K[e.key]=1;til=K.ArrowRight-K.ArrowLeft;e.preventDefault();}if(!auto&&(e.key==='ArrowUp'||e.key==='ArrowDown')){shK=e.key==='ArrowUp'?-1:1;e.preventDefault();}};
  const ku=e=>{if(e.key in K){K[e.key]=0;til=K.ArrowRight-K.ArrowLeft;}if(e.key==='ArrowUp'||e.key==='ArrowDown')shK=0;};document.addEventListener('keydown',kd);document.addEventListener('keyup',ku);
  s._auto=()=>{stop();const r=ykSim(s);if(r.ok)win();else fail(r.why);};
  draw();bar({main:{l:'Başla',on:go},alt:{l:'Şimdilik geç',on:pass}});};
function ykBoatSvg(b,wd,lab,sel){const twa=ykWrap((wd||0)-b.h),sd=Math.sign(twa)||1,bo=b.k==="motor"?0:Math.max(28,ykIdeal(Math.abs(twa)*0.82)),bx=-sd*Math.sin(bo*YKD)*16,by=-4+Math.cos(bo*YKD)*16;
  const hull='M0 -18 C8 -10 7 8 6 16 L-6 16 C-7 8 -8 -10 0 -18Z';
  return`<g transform="translate(${b.x} ${-b.y}) rotate(${b.h}) scale(1.7)"><path d="${hull}" class="ykph${b.k==='motor'?' m':''}"/>${b.k==='motor'?'<rect x="-4" y="-2" width="8" height="9" rx="2" class="ykpm"/>':`<path d="M0 -4 Q${bx/2-sd*5} ${(by-4)/2} ${bx} ${by} Z" class="ykps"/><line x1="0" y1="-4" x2="${bx}" y2="${by}" class="ykpb"/>`}</g>${lab?`<text x="${b.x+(b.lx??26)}" y="${-b.y+(b.ly??-26)}" class="ykpl">${lab}</text>`:''}`;}
R.ykpic=function(s){let opts,ans,svg;const wind=`<g class="ykpw"><path d="M-70 -92 v18 M-77 -80 l7 9 l7 -9 M0 -92 v18 M-7 -80 l7 9 l7 -9 M70 -92 v18 M63 -80 l7 9 l7 -9"/><text x="0" y="-98">rüzgâr</text></g>`;
  if(s.mode==='rule'){ans=ykGive(s.B,0);opts=['A yol verir','B yol verir'];svg=s.B.map((b,i)=>ykBoatSvg(b,0,'AB'[i])).join('');}
  else{const n=ykName(ykWrap(0-s.h));opts=s.o.map(i=>YKNAMES[i]);ans=s.o.indexOf(n);svg=`<path d="M0 0 L${-60*Math.sin(40*YKD)} ${-60*Math.cos(40*YKD)} A60 60 0 0 1 ${60*Math.sin(40*YKD)} ${-60*Math.cos(40*YKD)}Z" class="ykpng"/>`+ykBoatSvg({x:0,y:0,h:s.h},0,'');}
  s._ans=ans;choice(opts,ans,s.ex,`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="ykpic"><svg viewBox="-120 -110 240 200">${wind}${svg}</svg></div>`);};
HERO.yelken={html:()=>`<div class="hyk"><svg viewBox="0 0 220 100"><path d="M0 78 Q30 72 60 78 T120 78 T180 78 T240 78 V100 H0Z" fill="#2c7fb0"/><path d="M96 74 L150 74 L142 84 L104 84Z" fill="#f4f1ea"/><path d="M122 70 L122 12 Q146 40 150 70Z" fill="#fff"/><path d="M118 70 L118 22 Q104 48 98 70Z" fill="#f4f1ea"/><line x1="120" y1="10" x2="120" y2="74" stroke="#33393f" stroke-width="2.5"/><path d="M20 22 h40 M28 34 h44 M16 46 h36" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".7"/></svg></div>`,bind:()=>{}};
/* figures for explanation cards: s.w = 'ykfig', s.fig */
const ykT=(x,y,t,c,a,sz)=>`<text x="${x}" y="${y}" fill="${c||'#fff'}" font-size="${sz||12}" font-weight="800" text-anchor="${a||'middle'}">${t}</text>`;
const ykA=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),h=9;return `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${c}" stroke-width="${w||3.5}" fill="none" stroke-linecap="round"/><path d="M${x2} ${y2} L${x2-h*Math.cos(a-0.45)} ${y2-h*Math.sin(a-0.45)} L${x2-h*Math.cos(a+0.45)} ${y2-h*Math.sin(a+0.45)}Z" fill="${c}"/>`;};
const ykHull=(x,y,r,sc,o={})=>{const sd=o.sd||1,b=o.boom??30,bx=-sd*Math.sin(b*YKD)*16,by=-4+Math.cos(b*YKD)*16;return `<g transform="translate(${x} ${y}) rotate(${r}) scale(${sc})"><path d="M0 -18 C8 -10 7 8 6 16 L-6 16 C-7 8 -8 -10 0 -18Z" fill="#f4f1ea" stroke="#5b6670" stroke-width="1"/>${o.nosail?'':`<path d="M0 -4 Q${bx/2-sd*(o.flap?1:5)} ${(by-4)/2} ${bx} ${by} Z" fill="${o.sc||'rgba(255,255,255,.95)'}" stroke="#9aa"/><line x1="0" y1="-4" x2="${bx}" y2="${by}" stroke="#33393f" stroke-width="1.6"/>`}${o.tiller!=null?`<line x1="0" y1="16" x2="${Math.sin(o.tiller*YKD)*9}" y2="${16-Math.cos(o.tiller*YKD)*9}" stroke="#8a6d3b" stroke-width="1.8"/>`:''}<circle cy="-4" r="1.4" fill="#33393f"/></g>`;};
const ykWind=(x,y)=>`${ykT(x-8,y+16,'rüzgâr','#fff','end',11)}${ykA(x,y,x,y+24,'#fff',3)}`;
const YKFIG={
 parts:()=>`<rect width="300" height="190" fill="#1d6b93"/>${ykHull(150,95,0,4.4,{boom:25,tiller:0})}${ykT(150,14,'pruva (ön)')}${ykT(150,186,'pupa (arka)')}${ykT(56,90,'iskele','#ffd0c8')}${ykT(56,104,'(sol)','#ffd0c8')}${ykT(246,98,'sancak','#c8ffd0')}${ykT(246,112,'(sağ)','#c8ffd0')}${ykA(76,140,120,134,'#ffe48a',2)}${ykT(72,144,'bumba','#ffe48a','end')}${ykA(102,170,145,160,'#ffe48a',2)}${ykT(98,172,'yeke','#ffe48a','end')}${ykA(98,60,138,70,'#ffe48a',2)}${ykT(94,62,'direk','#ffe48a','end')}`,
 tiller:()=>`<rect width="300" height="170" fill="#1d6b93"/>${ykHull(150,92,-25,3.6,{nosail:1,tiller:30})}${ykA(170,140,205,140,'#ffe48a',4)}${ykT(232,132,'yekeyi sağa it','#ffe48a')}${ykA(116,40,84,22,'#9fd0ff',4)}${ykT(124,26,'pruva sola döner','#9fd0ff','start')}${ykT(150,164,'yeke, ittiğin yönün tersine çevirir','#fff')}`,
 trim:()=>`<rect width="300" height="150" fill="#1d6b93"/>${ykWind(150,8)}${[[55,'laçka fazla','titrer','#ffb3a6',{boom:75,flap:1}],[150,'doğru','dolu','#c8ffd0',{boom:42}],[245,'fazla çekili','boğulur','#ffb3a6',{boom:8}]].map(([x,t,s,c,o])=>ykHull(x,92,90,2.4,{...o,sd:-1})+ykT(x,132,t,c)+ykT(x,146,s,'#fff','middle',11)).join('')}`,
 angles:()=>{const R=90,cx=150,cy=105,sec=[[0,45,'kör nokta','#d9322a'],[45,58,'orsa','#2f9a3a'],[58,80,'dar apaz','#3fa65a'],[80,110,'apaz','#58b46e'],[110,160,'geniş apaz','#6fbf80'],[160,180,'pupa','#8fcf9b']];
   const P=(a,r)=>[cx+Math.sin(a*YKD)*r,cy-Math.cos(a*YKD)*r];
   return `<rect width="300" height="222" fill="#1d6b93"/>${sec.map(([a,b,t,c])=>[1,-1].map(sd=>{const[x1,y1]=P(sd*a,R),[x2,y2]=P(sd*b,R);return `<path d="M${cx} ${cy} L${x1} ${y1} A${R} ${R} 0 0 ${sd>0?1:0} ${x2} ${y2}Z" fill="${c}" opacity=".8" stroke="#1d6b93"/>`;}).join('')+(()=>{if(a===0)return ykT(cx,cy-R+34,t,'#fff','middle',11);const m=(a+b)/2,[x,y]=P(m,R+12);return ykT(x-(m>150?8:0),y+4,t,'#fff',m>150?'end':'start',11);})()).join('')}${ykHull(cx,cy,0,1.6,{nosail:1})}${ykT(40,16,'rüzgâr ↓','#fff','middle',11)}`;},
 apparent:()=>`<rect width="300" height="170" fill="#1d6b93"/>${ykHull(70,110,0,2.2,{nosail:1})}${ykA(240,40,150,40,'#fff')}${ykT(195,30,'gerçek rüzgâr')}${ykA(150,40,150,120,'#9fd0ff')}${ykT(110,86,'senin hızın (ters)','#9fd0ff','end',11)}${ykA(240,40,150,120,'#ffd84a',4)}${ykT(215,100,'görünür rüzgâr','#ffd84a','start',11)}${ykT(150,160,'hızlandıkça sarı ok öne gelir','#fff')}`,
 tack:()=>`<rect width="300" height="200" fill="#1d6b93"/>${ykWind(270,10)}<circle cx="150" cy="22" r="8" fill="#ff8a1a"/><path d="M150 172 L100 122 L180 42 L162 24" stroke="#ffe48a" stroke-width="3" stroke-dasharray="7 6" fill="none"/>${ykHull(150,172,-45,1.4,{sd:1,boom:20})}${ykT(94,126,'tramola','#fff','end')}${ykT(188,46,'tramola','#fff','start')}${ykT(10,20,'rüzgâra 45° zikzak','#fff','start',11)}`,
 gybe:()=>`<rect width="300" height="170" fill="#1d6b93"/>${ykWind(70,10)}${ykHull(150,95,180,3.4,{boom:85,sd:-1})}<path d="M90 110 A62 62 0 0 0 210 110" stroke="#ff6a5a" stroke-width="4" fill="none" stroke-dasharray="6 5"/>${ykA(200,118,212,108,'#ff6a5a')}${ykT(150,164,'bumba bütün genişliğiyle öbür yana savrulur','#ffd0c8')}`,
 gust:()=>`<rect width="300" height="170" fill="#1d6b93"/><ellipse cx="80" cy="50" rx="70" ry="34" fill="rgba(8,28,58,.45)"/>${ykT(80,54,'koyu su','#fff')}${ykA(130,70,185,100,'#fff')}${ykHull(220,110,40,2.2,{boom:40})}${ykT(220,160,'birkaç saniye önceden görünür','#fff')}`,
 force:()=>`<rect width="300" height="150" fill="#1d6b93"/>${[[10,1],[15,2.25],[20,4]].map(([w,f],i)=>`<rect x="${100}" y="${22+i*40}" width="${f*40}" height="22" rx="5" fill="${i?'#ff8a6a':'#9fd0ff'}"/>${ykT(92,38+i*40,w+' knot','#fff','end')}${ykT(108+f*40,38+i*40,'× '+String(f).replace('.',','),'#fff','start')}`).join('')}${ykT(150,146,'rüzgâr 2 katı → kuvvet 4 katı','#ffe48a')}`,
 row:()=>`<rect width="300" height="170" fill="#1d6b93"/>${ykWind(150,8)}${ykHull(80,110,45,2.4,{sd:-1,boom:40})}${ykHull(220,110,-45,2.4,{sd:1,boom:40})}${ykT(80,160,'iskele kontra: yol verir','#ffd0c8')}${ykT(220,160,'sancak kontra: yol hakkı','#c8ffd0')}`,
 mob:()=>`<rect width="300" height="180" fill="#1d6b93"/>${ykWind(270,10)}<circle cx="150" cy="60" r="10" fill="none" stroke="#ff4a3a" stroke-width="5"/><circle cx="150" cy="60" r="4" fill="#f3c9a0"/>${ykT(150,40,'kazazede','#fff')}<path d="M60 150 Q120 120 138 74" stroke="#ffe48a" stroke-width="3" stroke-dasharray="7 6" fill="none"/>${ykHull(60,150,-60,1.8,{sd:1,boom:60})}${ykT(150,172,'rüzgâr altından, dar apazla yaklaş; son metrede iskotayı bırak','#fff','middle',10.5)}`,
 tour:()=>`<rect width="300" height="200" rx="10" fill="#1d6b93"/>${ykT(26,30,'4.9','#fff','start',18)}<rect x="22" y="38" width="66" height="14" rx="7" fill="#b54a3a"/>${ykT(55,49,'fazla çekili','#fff','middle',9)}${ykWind(150,10)}${ykHull(150,110,90,2.6,{boom:40})}<circle cx="262" cy="40" r="24" fill="#2a4a63" stroke="#fff"/><path d="M262 40 L254 18 A24 24 0 0 1 270 18Z" fill="#c0392b"/><path d="M232 96 A26 26 0 0 1 284 96" stroke="#ddd" stroke-width="5" fill="none"/>
   <rect x="0" y="206" width="170" height="44" rx="10" fill="#efe7dc"/><line x1="85" y1="236" x2="85" y2="212" stroke="#8a6d3b" stroke-width="4"/><rect x="178" y="206" width="122" height="44" rx="10" fill="#efe7dc"/><line x1="190" y1="228" x2="288" y2="228" stroke="#999" stroke-width="4"/><circle cx="230" cy="228" r="8" fill="#2457d6"/>
   ${[[48,62,1],[262,74,2],[258,116,3],[150,76,4],[30,214,5],[288,212,6]].map(([x,y,n])=>`<circle cx="${x}" cy="${y}" r="11" fill="#d9322a" stroke="#fff" stroke-width="2"/>${ykT(x,y+4,n)}`).join('')}`,
 course:()=>`<rect width="300" height="200" fill="#1d6b93"/>${ykWind(70,10)}${[[130,34,1],[250,34,2],[250,172,3]].map(([x,y,n])=>`<circle cx="${x}" cy="${y}" r="10" fill="#ff8a1a"/>${ykT(x,y+4,n)}`).join('')}<path d="M130 190 L95 155 L160 90 L132 46 M142 34 L238 34 M250 46 L250 160" stroke="#ffe48a" stroke-width="2.5" stroke-dasharray="6 5" fill="none"/>${ykT(88,150,'orsa, tramola','#fff','end',11)}${ykT(190,54,'apaz','#fff','middle',11)}${ykT(242,112,'rüzgâr altı, kavança','#fff','end',11)}`};
const YKTOUR=['Hız (knot) ve yelken durumu: titriyor, dolu ya da fazla çekili','Pusula: kırmızı dilim kör nokta, ok teknenin yönü','Yatma göstergesi: 40°’yi geçerse devrilirsin','Sarı ok (direkte): teknede hissedilen rüzgâr','Yeke: parmağınla sağa sola sürükle','İskota: sola çek, sağa laçka et'];
W.ykfig={top:true,html:s=>`<svg viewBox="0 0 300 ${{tour:250,parts:190,angles:222,tack:200,course:200,mob:180,trim:150,force:150}[s.fig]||170}" class="dffig">${YKFIG[s.fig]()}</svg>${s.fig==='tour'?`<ol class="dftour">${YKTOUR.map(x=>`<li>${x}</li>`).join('')}</ol>`:''}`,bind:()=>{}};
/* tekne: a dinghy from above, wind from the top of the stage. yon heading in degrees (0 = into the wind); the boom goes to the lee side by itself.
   ayar 0 right | 1 eased, flapping | -1 pulled in too far; ip 1 tell-tales; motor 1; dum tiller angle; hiz wake */
ACT.tekne=(x,a)=>{const h=a.yon??90,K=a.T||0,tw=ykWrap(-h),ab=Math.abs(tw),sd=Math.sign(tw)||1,id=Math.max(ab<30?6:12,ykIdeal(ab*0.86)),fl=(a.ayar||0)>0||ab<38,bo=(a.ayar||0)>0?Math.min(88,id+28):(a.ayar||0)<0?Math.max(6,id-34):id;x.save();x.rotate(h*YKD);if(a.hiz)for(let i=0;i<5;i++){const u=(K*0.9+i/5)%1;aE(x,`rgba(255,255,255,${0.55*(1-u)})`,(i%2?4:-4)*(1+u),44+u*46,3+u*3);}
  x.fillStyle='rgba(0,0,0,.18)';x.save();x.translate(3,4);ykBoatPath(x,86,34);x.fill();x.restore();x.fillStyle=a.c||'#f4f1ea';ykBoatPath(x,86,34);x.fill();x.strokeStyle='#5b6670';x.lineWidth=2;x.stroke();
  if(a.motor)aR(x,-9,-8,18,26,4,'#5b6670');else{aR(x,-10,6,20,28,4,'#cbb894');const L=52,my=-15,g=bo*YKD,bx=-sd*Math.sin(g)*L,by=my+Math.cos(g)*L;let px=-(by-my)/L,py=bx/L;if(px*sd>0){px=-px;py=-py;}const bul=fl?6*Math.sin(K*30):15;x.fillStyle=(a.ayar||0)<0?'#ffd9cf':'#ffffff';x.strokeStyle='#aeb9c2';x.lineWidth=1.5;x.beginPath();x.moveTo(0,my);x.quadraticCurveTo(bx/2+px*bul*1.7,(my+by)/2+py*bul*1.7,bx,by);x.lineTo(0,my);x.fill();x.stroke();aL(x,'#33393f',4,[[0,my],[bx,by]]);aE(x,'#33393f',0,my,4);
    if(a.ip)for(const [s,c] of [[1,'#2f9a3a'],[-1,'#c8372d']]){const X=bx*0.3+px*bul*(s>0?1.5:-0.2),Y=my+(by-my)*0.3+py*bul*(s>0?1.5:-0.2),w=(fl&&s<0)||((a.ayar||0)<0&&s>0)?Math.sin(K*16+s)*9:0;aL(x,c,3,[[X,Y],[X+bx/L*16+px*w,Y+(by-my)/L*16+py*w]]);}}
  const d=(a.dum||0)*YKD;aL(x,'#8a6d3b',4,[[0,40],[Math.sin(d)*22,40-Math.cos(d)*22]]);aL(x,'#33393f',5,[[0,42],[-Math.sin(d)*12,42+Math.cos(d)*12]]);x.restore();if(a.t)aT(x,a.t,0,66,a.z1||15,a.tc||'#ffffff');};
/* deniz: water with the wind arrow; koyu 1 a dark gust coming down */
ACT.deniz=(x,a)=>{const K=a.T||0;aR(x,-240,-145,480,290,0,'#1f6f99');for(let i=0;i<34;i++){const X=(i*137)%480-240,Y=((i*89+K*14)%300)-150;x.strokeStyle='rgba(255,255,255,.16)';x.lineWidth=2;x.beginPath();x.arc(X,Y,8,3.6,5.8);x.stroke();}if(a.koyu){const y=a.koyu*110-140;x.fillStyle='rgba(8,30,60,.42)';x.beginPath();x.ellipse(0,y,230,64,0,0,7);x.fill();}if(a.ruz!==0){const X=a.rx??-195;aL(x,'#fff',5,[[X,-128],[X,-92]]);aP(x,'#fff',[[X-10,-96],[X+10,-96],[X,-78]]);aT(x,'rüzgâr',X,-60,14,'#fff');}};
/* yandan: the same boat from the side */
ACT.yandan=(x,a)=>{const p=a.par||'';const c=(k,n)=>p===k?'#ffb300':n;aR(x,-240,18,480,140,0,'#8cc3dd');aP(x,c('salma','#7a6a4a'),[[-14,30],[16,30],[10,84],[-6,84]]);aP(x,c('dumen','#7a6a4a'),[[84,8],[98,8],[100,62],[86,62]]);aP(x,'#f4f1ea',[[-112,-6],[96,-6],[88,30],[-86,30]]);aL(x,'#5b6670',2.5,[[-112,-6],[96,-6],[88,30],[-86,30],[-112,-6]]);aL(x,c('direk','#33393f'),6,[[-30,-6],[-30,-136]]);if(a.flok){aP(x,c('flok','#ffffff'),[[-36,-126],[-108,-12],[-38,-20]]);aL(x,'#aeb9c2',2,[[-36,-126],[-108,-12],[-38,-20]]);}if(a.cam){aP(x,c('yelken','#ffffff'),[[-26,-98],[56,-32],[-26,-32]]);aL(x,'#aeb9c2',2,[[-26,-98],[56,-32]]);aL(x,'#d9d2c0',10,[[-22,-29],[66,-29]]);}else{aP(x,c('yelken','#ffffff'),[[-26,-132],[74,-26],[-26,-26]]);aL(x,'#aeb9c2',2,[[-26,-132],[74,-26]]);}if(p==='mandar')aL(x,'#ffb300',5,[[-26,-132],[-36,-138],[-37,-8]]);aL(x,c('bumba','#33393f'),6,[[-30,-22],[78,-22]]);aL(x,c('iskota','#c8372d'),3.5,[[60,-20],[44,-2]]);aL(x,c('yeke','#8a6d3b'),5,[[90,-8],[48,-14]]);};
