/* ── Coğrafya (GH): maps of whole countries on the engine of istanbul.js ─────
   C.harita {pro,b0,e0,kx,ky,u,w,h,zum,tr:[paths],il:{plate:[paths]},komsu:{},gol,irmak:{},yol:{},hat:{},kabart relief picture,
             bolge:{key:{ad,renk,il:'16 26',x:lon,y:lat}}, ilad:{plate:[name,lon,lat]}, yazi:[[text,lon,lat,from km,to km,turn,size,kind]]}
   (built by courses/uret/cografya_veri.py; 1 unit = 100 m). All steps of istanbul.js work here: isgez, iskoy, isyol, iskat, isgit, issuz.
     ACT.ghharita  stage map: en, boy, km glide; goster, sec, yol, hat, rota 'lon,lat …', bolge 'hepsi|keys', il 'plates', ilk colour,
                   iladi 1 province names, sinir 1 province borders, irmak 'keys', kabart 0 no relief, yaz 'text@lon,lat|…'
     ACT.ghkesit   the country cut from the Black Sea to the Mediterranean; yagmur 0–1, kaz 0–1 (which part is lit)
     ACT.ghperi    fairy chimneys: kul, lav, asin 0–1; kapi 1 doors
     ACT.ghplaka   a number plate {no,yaz}
     ghil    tap the province.  {h,b,en,boy,km,bolge,tur:[{il,b,ex,plaka}]}
   bot: s._auto() */
let GHV=null;
function ghV(){if(GHV&&GHV.id===C.id)return GHV;const H=C.harita,kap=(L,k)=>{const p=new Path2D();(L||[]).forEach(s=>{const q=isYolla(s);if(k)q.closePath();p.addPath(q);});return p;},her=(O,k)=>Object.fromEntries(Object.entries(O||{}).map(([a,L])=>[a,kap(L,k)]));
  return GHV={id:C.id,tr:kap(H.tr,1),il:her(H.il,1),komsu:her(H.komsu,1),gol:kap(H.gol,1),irmak:her(H.irmak),yol:her(H.yol),hat:her(H.hat)};}
const ghBol=il=>Object.keys(C.harita.bolge||{}).find(k=>isList(C.harita.bolge[k].il).includes(il));
const ghIlBul=q=>{const x=document.createElement('canvas').getContext('2d'),V=ghV();return Object.keys(V.il).find(k=>x.isPointInPath(V.il[k],q.x,q.y))||null;};
function ghCiz(x,v,W,H,o){const V=ghV(),M=C.harita,u=M.u,z=W/(v.g*u),f=o.f||1,al=x.globalAlpha,px=q=>[W/2+(q.x-v.x)*z,H/2+(q.y-v.y)*z];x.save();x.beginPath();x.rect(0,0,W,H);x.clip();x.fillStyle='#bfdbe6';x.fillRect(0,0,W,H);
  x.save();x.translate(W/2,H/2);x.scale(z,z);x.translate(-v.x,-v.y);x.lineJoin=x.lineCap='round';
  for(const k in V.komsu){x.fillStyle='#e7e2d6';x.fill(V.komsu[k]);x.strokeStyle='#bdb5a3';x.lineWidth=1/z;x.stroke(V.komsu[k]);}
  x.fillStyle='#f0e6c6';x.fill(V.tr);const R=o.kabart===0||!M.kabart?null:imgGet(M.kabart);V.bekle=o.kabart!==0&&!!M.kabart&&!R;if(R){x.save();x.clip(V.tr);x.globalAlpha=al*(o.bolge?0.75:1);x.drawImage(R,0,0,M.w,M.h);x.restore();}
  const B0=o.bolge==='hepsi'?Object.keys(M.bolge):isList(o.bolge),ils=isList(o.il);
  for(const k of B0){x.fillStyle=M.bolge[k].renk;x.globalAlpha=al*(o.vur&&o.vur!==k?0.3:0.62);for(const i of isList(M.bolge[k].il))x.fill(V.il[i]);}
  x.globalAlpha=al*0.72;for(const k of ils){x.fillStyle=o.ilk||'#e0662c';x.fill(V.il[k]);}x.globalAlpha=al;
  if(o.boya)for(const k in o.boya){x.globalAlpha=al*0.78;x.fillStyle=o.boya[k];x.fill(V.il[k]);x.globalAlpha=al;}
  if(o.sinir||B0.length||ils.length||o.boya){x.strokeStyle='rgba(255,253,247,.95)';x.lineWidth=1/z;for(const k in V.il)x.stroke(V.il[k]);}
  x.strokeStyle='#6fa9c0';x.lineWidth=(v.g>900?0.9:1.6)/z;for(const k in V.irmak)x.stroke(V.irmak[k]);x.fillStyle='#8fc3d6';x.fill(V.gol);
  for(const k of isList(o.irmak)){x.strokeStyle='#fffdf7';x.lineWidth=6/z;x.stroke(V.irmak[k]);x.strokeStyle='#1f7ea6';x.lineWidth=3.6/z;x.stroke(V.irmak[k]);}
  x.strokeStyle='#7a6a4c';x.lineWidth=1.5/z;x.stroke(V.tr);
  const cz=(p,c,w)=>{x.strokeStyle='rgba(255,253,247,.95)';x.lineWidth=(w+2.6)/z;x.stroke(p);x.strokeStyle=c;x.lineWidth=w/z;x.stroke(p);};
  for(const k of isList(o.yol))cz(V.yol[k],isRenk(k),o.vur&&o.vur!==k?1.8:3.6);for(const k of isList(o.hat))cz(V.hat[k],isRenk(k),o.vur&&o.vur!==k?1.8:3.6);
  const rt=typeof o.rota==='string'?o.rota.split(' ').map(q=>{const [a,b]=q.split(',').map(Number);return isXY(a,b);}):o.rota;
  if(rt){x.strokeStyle='#fff';x.lineWidth=7/z;x.beginPath();rt.forEach((q,i)=>x[i?'lineTo':'moveTo'](q.x,q.y));x.stroke();x.strokeStyle=o.rotac||ISR.m;x.lineWidth=3.6/z;if(o.rotad)x.setLineDash([9/z,7/z]);x.stroke();x.setLineDash([]);}
  x.restore();const B=o.canli?[[W-54,0,W,98],[0,H-18,170,H]]:[];B.W=W;B.H=H;o.once&&o.once(x,px,z,B);
  const P=C.yerler||{},G=isList(o.goster),S=o.sec,nok=(X,Y,r,c)=>{x.fillStyle=c;x.beginPath();x.arc(X,Y,r,0,7);x.fill();x.strokeStyle='#fff';x.lineWidth=1.6;x.stroke();B.push([X-r,Y-r,X+r,Y+r]);};
  for(const id of G)if(id!==S){const [X,Y]=px(P[id]);nok(X,Y,4.6*f,o.renk&&o.renk[id]||ISR.m);}
  if(S&&P[S]){const [X,Y]=px(P[S]);isPin(x,X,Y,8.5*f,ISR.m);B.push([X-9,Y-26,X+9,Y+2]);}
  const et=(id,zor)=>{const [X,Y]=px(P[id]);if(X<-5||X>W+5||Y<-5||Y>H+5)return;const n=P[id].k2||P[id].a,q=13*f,b=id===S,dy=b?-14*f:4.5*f,dx=b?12*f:9*f,D=[[dx,dy,'left'],[-dx,dy,'right'],[0,b?14*f:-9*f,'center'],[0,18*f,'center'],[dx*0.7,-8*f,'left'],[-dx*0.7,-8*f,'right'],[dx*0.7,16*f,'left'],[-dx*0.7,16*f,'right']];for(const [a,c,l] of (P[id].et==='sol'?[D[1],D[0],...D.slice(2)]:D))if(isYaz(x,n,X+a,Y+c,q,b?'#a3231b':ISR.koyu,l,B))return;if(zor)isYaz(x,n,Math.max(50,Math.min(W-50,X)),Y+18*f,q,'#a3231b','center',B,1);};
  for(const q of String(o.yaz||'').split('|').filter(Boolean)){const [t,k]=q.split('@'),[a,b]=k.split(',').map(Number),[X,Y]=px(isXY(a,b));isYaz(x,t,X,Y,14*f,'#6a4a1c','center',B,1);}
  if(!o.adsiz){if(S&&P[S])et(S,1);for(const id of G)if(id!==S)et(id);}
  for(const k of B0){const b=M.bolge[k],[X,Y]=px(isXY(b.x,b.y));if(o.boladi!==0)isYaz(x,b.ad,X,Y,(v.g>900?12:14)*f,'#33291a','center',B);}
  if(o.iladi)for(const k of o.iladi===1?Object.keys(M.ilad):isList(o.iladi)){const [n,a,b]=M.ilad[k],[X,Y]=px(isXY(a,b));isYaz(x,n,X,Y,11*f,'#4a3d28','center',B);}
  if(o.su!==0)for(const [t,a,b,g0,g1,r,q,tur] of M.yazi||[]){if(v.g<g0||v.g>g1)continue;const [X,Y]=px(isXY(a,b)),n=t.split('\n'),s=q*f;x.font=`${tur==='su'?'italic ':''}800 ${s}px Nunito,system-ui`;const k=Math.max(...n.map(m=>x.measureText(m).width))/2,h=n.length*s*0.6;if(r?X<8||X>W-8||Y<k*0.8||Y>H-k*0.8:X<k+3||X>W-k-3||Y<h+3||Y>H-h-(o.canli?14:2))continue;const bx=r?[X-s,Y-k*0.8,X+s,Y+k*0.8]:[X-k,Y-h,X+k,Y+h];if(B.some(c=>bx[0]<c[2]&&bx[2]>c[0]&&bx[1]<c[3]&&bx[3]>c[1]))continue;B.push(bx);x.save();x.translate(X,Y);x.rotate((r||0)*Math.PI/180);x.textAlign='center';x.fillStyle=tur==='su'?'#2f6a82':'#8a8069';n.forEach((m,i)=>x.fillText(m,0,(i-(n.length-1)/2)*s*1.12+s*0.35));x.restore();}
  x.restore();x.globalAlpha=al;return px;}
ACT.ghharita=(x,a)=>{const q=isXY(a.boy??35,a.en??39);x.save();x.translate(-240,-145);ghCiz(x,{x:q.x,y:q.y,g:a.km??1800},480,290,Object.assign({},a,{f:1.18,once:null}));x.restore();};
/* south … north cut: Mediterranean left, Black Sea right */
ACT.ghkesit=(x,a)=>{const T=a.T||0,y=a.yagmur??0,k=a.kaz??0;aR(x,-240,-145,480,290,0,'#dcebf4');aR(x,-240,70,480,75,0,'#6fa9c0');
  const D=[[-190,70],[-168,58],[-140,6],[-118,-46],[-98,-30],[-80,0],[-58,22],[0,18],[56,24],[84,10],[112,-40],[134,-26],[152,40],[168,62],[178,70]];aP(x,'#a98f66',[...D,[178,145],[-190,145]]);aP(x,'#6f9a55',[[112,-40],[134,-26],[152,40],[168,62],[178,70],[160,70],[140,44],[124,-16]]);aP(x,'#93a45c',[[-190,70],[-168,58],[-140,6],[-126,-28],[-128,4],[-152,60]]);aL(x,'#d9c07c',7,[[-76,6],[-58,24],[0,20],[56,26],[80,14]]);
  aP(x,'#fff',[[-128,-23],[-118,-46],[-106,-36],[-112,-28],[-118,-31]]);const bul=(X,Y,s,c)=>{aE(x,c,X-16*s,Y,14*s,10*s);aE(x,c,X,Y-7*s,18*s,14*s);aE(x,c,X+17*s,Y,14*s,10*s);};
  if(y>0){x.save();x.globalAlpha=(a.O??1)*y;const g=Math.sin(T*0.8)*5;bul(180+g,-64,1.15,'#7c8a99');for(let i=0;i<12;i++){const t=(T*1.6+i*0.37)%1;aL(x,'#2f7ca8',2.4,[[142+i*6,-46+t*76],[139+i*6,-36+t*76]]);}bul(-190-g,-62,0.95,'#9aa7b4');for(let i=0;i<6;i++){const t=(T*1.4+i*0.41)%1;aL(x,'#2f7ca8',2.4,[[-212+i*9,-44+t*70],[-214+i*9,-35+t*70]]);}x.restore();}
  if(k>0){x.save();x.globalAlpha=(a.O??1)*k;aE(x,'#f2b13c',0,-84,20);for(let i=0;i<8;i++){const c=i*Math.PI/4+T*0.2;aL(x,'#f2b13c',4,[[Math.cos(c)*26,-84+Math.sin(c)*26],[Math.cos(c)*35,-84+Math.sin(c)*35]]);}x.restore();}
  aT(x,'Akdeniz',-208,106,14,'#fff');aT(x,'Karadeniz',204,106,14,'#fff');aT(x,'Toroslar',-108,-58,15);aT(x,'Kuzey Anadolu\nDağları',86,-74,14);aT(x,'İç Anadolu',0,54,16,'#3a2c14');aT(x,'güney',-222,-126,13,'#5a6a74','left');aT(x,'kuzey',222,-126,13,'#5a6a74','right');};
/* how fairy chimneys form: kul 0–1 ash fills the plain, lav 0–1 hard cap, asin 0–1 water cuts it down */
ACT.ghperi=(x,a)=>{const T=a.T||0,k=a.kul??1,l=a.lav??1,e=a.asin??0,O=a.O??1;aR(x,-240,-145,480,290,0,'#d5e6f0');if(l<1||k<1){for(let i=0;i<5;i++){const u=(T*0.25+i/5)%1;x.save();x.globalAlpha=O*0.6*(1-u);aE(x,'#6b6460',-171+u*70,-82-u*44,10+u*20);x.restore();}}
  aR(x,-240,96,480,49,0,'#a08a62');const top=96-k*116;x.save();x.beginPath();x.rect(-240,-145,480,145+top);x.clip();aP(x,'#8d7a68',[[-262,96],[-205,-30],[-182,-72],[-160,-72],[-138,-28],[-72,96]]);x.restore();const K=[[-128,34],[-52,30],[30,36],[112,30],[186,32]];if(k>0){x.save();x.beginPath();x.moveTo(-240,146);x.lineTo(-240,top);const cut=e*118;let px=-240;for(const [c,w] of K){const h=w*(1-0.5*e),b=w*(1+0.12*e);x.lineTo(c-b-8,top+(e?cut:0));x.lineTo(c-h,top);x.lineTo(c+h,top);x.lineTo(c+b+8,top+(e?cut:0));px=c;}x.lineTo(240,top+(e?cut:0));x.lineTo(240,146);x.closePath();x.fillStyle='#efdfbf';x.fill();x.clip();for(let i=1;i<6;i++)aL(x,'#dcc79e',3,[[-240,top+i*20],[240,top+i*20-4]]);x.restore();}
  if(l>0){x.save();x.globalAlpha=O*l;if(e<0.05)aR(x,-240,top-12,480,14,0,'#5d4a40');else for(const [c,w] of K){const h=w*(1.05-0.35*e);aP(x,'#5d4a40',[[c-h,top+3],[c-h*0.72,top-13],[c+h*0.5,top-15],[c+h,top+3]]);}x.restore();}
  if(e>0.05&&e<0.95)for(let i=0;i<16;i++){const u=(T*1.5+i*0.31)%1;aL(x,'#2f7ca8',2.4,[[-230+i*30,-130+u*80],[-233+i*30,-120+u*80]]);}
  if(a.kapi){for(const [X,Y] of [[-128,40],[30,30],[112,46]]){aR(x,X-7,Y,14,20,6,'#4a3a2c');aR(x,X-5,Y-22,9,9,3,'#4a3a2c');}}if(a.t)aT(x,a.t,60,-104,16);};
ACT.ghplaka=(x,a)=>{aR(x,-130,-32,260,64,8,'#1d1d22');aR(x,-127,-29,254,58,6,'#fff');aR(x,-127,-29,30,58,5,'#1d4fa3');aT(x,'TR',-112,20,15,'#fff');aT(x,`${a.no||'34'} ${a.yaz||'ABC 123'}`,16,14,37,'#1d1d22');};
const ghPlakaH=(no,h)=>`<div class="ghpl" aria-label="Plaka ${no}"><i>TR</i><b>${no} ${h||'KR 418'}</b></div>`;
R.ghil=s=>{let i=0,sec=null,bit=false,tries=0,dog=0;const N=C.harita.ilad,boya={};stage.innerHTML=`<h2 class="anh">${esc(s.h)}</h2><div id="isb"></div>`+isMapH(s.h)+'<p class="ghs" id="ghs" aria-live="polite"></p>';
  const M=isMap('ismc',isBak(s),()=>({sinir:1,kabart:0,bolge:s.bolge,boladi:0,iladi:Object.keys(boya).join(' '),boya:Object.assign({},boya,sec&&!bit?{[sec]:'#2457d6'}:{}),once:null}),w=>{if(bit)return;const k=ghIlBul(w);if(k){sec=k;M.kirli=1;bar({main:{l:'Burası',on:bak}});}});
  const sor=()=>{const t=s.tur[i];bit=false;sec=null;tries=0;M.git(isBak(s));$('isb').innerHTML=`<p class="lead"><span class="kicker">${i+1} / ${s.tur.length}</span><br>${fmt(t.b||`**${N[t.il][0]}** nerede?`)}</p>${t.plaka?ghPlakaH(t.il,t.plaka===1?0:t.plaka):''}`;$('ghs').textContent='';stage.scrollTop=0;bar({main:{l:'Haritada ile dokun',dis:true,on:()=>{}}});};
  const bak=()=>{const t=s.tur[i],ok=[].concat(t.il).includes(sec),sn=i===s.tur.length-1;tries++;if(tries===1){cur.tot++;if(ok){cur.ok++;dog++;}hit(ok);upd();}if(!ok){if(tries>1)buzz();const g=[].concat(t.il)[0],A=isXY(N[sec][1],N[sec][2]),D=isXY(N[g][1],N[g][2]),dx=D.x-A.x,dy=D.y-A.y,yon=(Math.abs(dy)>Math.abs(dx)*0.4?(dy<0?'kuzey':'güney'):'')+(Math.abs(dx)>Math.abs(dy)*0.4?(dx<0?'batı':'doğu'):'');
      return bar({fb:{ok:false,t:`Orası ${N[sec][0]}`,x:fmt(`Aradığın il oradan **${{'kuzeybatı':'kuzeybatıda','kuzeydoğu':'kuzeydoğuda','güneybatı':'güneybatıda','güneydoğu':'güneydoğuda','kuzey':'kuzeyde','güney':'güneyde','batı':'batıda','doğu':'doğuda'}[yon]}**, yaklaşık ${Math.max(10,Math.round(isKmy(A,D)/10)*10)} km.`)},alt:tries>1?{l:'Göster',on:()=>{sec=g;tamam();}}:null,main:{l:'Tekrar dene',on:()=>{sec=null;M.kirli=1;bar({main:{l:'Haritada ile dokun',dis:true,on:()=>{}}});}}});}tamam();};
  const tamam=()=>{const t=s.tur[i],sn=i===s.tur.length-1;bit=true;boya[sec]=tries===1?'#2f8a35':'#d9931e';M.kirli=1;if(sn){cur.done++;cur.xp+=20;upd();}bar({fb:{ok:true,t:N[sec][0],x:fmt(t.ex||'')+(sn?`<br><br>${s.tur.length} ilden <b>${dog}</b> tanesini ilk dokunuşta buldun.`:'')},main:{l:sn?'Devam':'Sıradaki',on:sn?next:()=>{i++;sor();}}});};
  s._auto=()=>{for(;;){sec=[].concat(s.tur[i].il)[0];bak();if(i===s.tur.length-1)break;i++;sor();}};s._il=k=>{sec=k;bak();};sor();};
HERO.turkiye={html:()=>`<div class="hvb"><svg viewBox="0 0 200 120"><rect width="200" height="120" fill="#8fc7d6"/><path d="M8 52 L22 40 L38 44 L52 36 L84 32 L108 38 L132 34 L158 36 L176 44 L192 58 L188 74 L160 78 L134 80 L118 92 L104 84 L78 92 L60 84 L40 88 L20 80 L12 66Z" fill="#f3dfa6" stroke="#fff6dd" stroke-width="2"/><path d="M60 44 L72 38 L84 44 L98 38 L112 44 M52 78 L66 70 L80 78 L92 72" fill="none" stroke="#b98a4c" stroke-width="3" stroke-linejoin="round"/><path d="M150 62 L162 42 L174 62Z" fill="#a9774a"/><path d="M157 51 L162 42 L167 51 L162 49Z" fill="#fff"/><path d="M24 62 Q60 50 92 60 T160 70" fill="none" stroke="#c8372d" stroke-width="2.6" stroke-dasharray="6 4"/><g fill="#c8372d"><path d="M24 62c-7-9-5-15 0-15s7 6 0 15Z"/><path d="M92 60c-7-9-5-15 0-15s7 6 0 15Z"/></g><circle cx="24" cy="52" r="2" fill="#fff"/><circle cx="92" cy="50" r="2" fill="#fff"/></svg></div>`,bind:()=>{}};
