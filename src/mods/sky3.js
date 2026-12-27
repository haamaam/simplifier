/* ── sky, second half ──
     gktel    choose an eyepiece: s.tur [{b,foto,ad,aci (degrees across),min (least useful power),D (mm),F (mm),ep:[mm…],ex}]
     gkyor    fire from 400 km up and watch: s.tur [{b,is:'daire'|'uzak'|'kac',ex}]
     gkomur   a star's life from its mass: s.tur [{b,lo,hi,ex}] the mass range that answers
     gkgel    tides through a month of Moon days: s.tur [{b,is:'buyuk'|'kucuk',ex}]
   actors: gkgelc (bulges), gkgnom (sundial), gkmesafe (row of discs)                              */
/*GK3CORE*/
/* view through the eyepiece: 50° apparent field */
const tlBak=(t,e)=>{const b=t.F/e,tav=t.D*2,alan=50/b;return{b,alan,sig:t.aci<=alan*0.98,net:b<=tav,yet:b>=t.min,tav};};
const tlOk=(t,e)=>{const q=tlBak(t,e);return q.sig&&q.net&&q.yet;};
const YRR=6371,YRM=398600,YR0=6771;
/* speed at 400 km, level with the ground → what becomes of it */
function yrSon(v){const E=v*v/2-YRM/YR0;if(E>=0)return{t:'kac',ap:Infinity,pe:YR0-YRR};const a=-YRM/(2*E),h=2*a-YR0,hi=Math.max(YR0,h),lo=Math.min(YR0,h);return{t:lo<YRR+90?'dus':hi/lo<1.06?'daire':'oval',ap:hi-YRR,pe:lo-YRR,sure:2*Math.PI*Math.sqrt(a*a*a/YRM)/60};}
const yrOk=(is,v)=>{const s=yrSon(v);return is==='daire'?s.t==='daire':is==='uzak'?s.t==='oval'&&Math.abs(s.ap-35800)<6000:s.t==='kac';};
/* main-sequence star from its mass in suns */
function omYildiz(m){const L=m<0.43?0.23*Math.pow(m,2.3):m<2?Math.pow(m,4):1.4*Math.pow(m,3.5);return{L,omur:10*m/L,sic:5780*Math.pow(m,m<1?0.36:0.55),r:Math.pow(m,m<1?0.8:0.6),son:m<8?'beyaz cüce':m<20?'nötron yıldızı':'kara delik'};}
const gelBoy=g=>4.2+1.9*Math.cos(4*Math.PI*g/29.53);
/*GK3CORE-END*/
const gkTurlu=(s,kur)=>{let i=0;const son=()=>i===s.tur.length-1;const git=()=>kur(s.tur[i],i,{bitti:(t,tries,ok,x)=>{cur.tot++;if(tries===1)cur.ok++;if(son()){cur.done++;cur.xp+=25;}hit(tries===1);upd();bar({fb:{ok:true,t:ok,x:fmt(x||t.ex)},main:{l:son()?'Devam':'Sıradaki',on:son()?next:()=>{i++;git();}}});}});s._auto=()=>{for(;;){s._coz();if(son())break;i++;git();}};git();};
const gkBas=(s,t,i)=>`<p class="kicker">${i+1} / ${s.tur.length}</p><h2>${esc(s.h)}</h2><p class="lead">${fmt(t.b)}</p>`;

R.gktel=s=>gkTurlu(s,(t,i,o)=>{let e=null,tries=0,bit=false;imgGet(t.foto);const N=v=>String(Math.round(v*100)/100).replace('.',',');
  stage.innerHTML=gkBas(s,t,i)+nkCiz(250,`Teleskoptan ${t.ad}`)+`<p class="elf">Ayna ${t.D} mm · odak ${t.F} mm · en çok ×${t.D*2}</p><div class="dfb">${t.ep.map(q=>`<button class="toggle" data-e="${q}" aria-pressed="false">${q} mm</button>`).join('')}</div>`+nkKutu([['tl1','Büyütme'],['tl2','Görünen alan']]);
  const yz=()=>{if(!e){nkYaz('tl1','–');nkYaz('tl2','–');return;}const q=tlBak(t,e);nkYaz('tl1','×'+Math.round(q.b));nkYaz('tl2',N(q.alan)+'°');};
  const kur=()=>bar({main:{l:e?'Bununla bakarım':'Göz merceği seç',dis:!e,on:bak}});
  stage.querySelectorAll('.dfb button').forEach(b=>b.onclick=()=>{if(bit)return;e=+b.dataset.e;stage.querySelectorAll('.dfb button').forEach(q=>q.setAttribute('aria-pressed',q===b));yz();kur();});
  const bak=()=>{if(bit)return;tries++;const q=tlBak(t,e);if(tlOk(t,e)){bit=true;return o.bitti(t,tries,`${t.ad}, ×${Math.round(q.b)}`);}nkYanlis(tries,!q.sig?'Alana sığmıyor':!q.net?'Boş büyütme':'Çok küçük kaldı',!q.sig?`${t.ad} gökte ${N(t.aci)} derece yer tutar, görünen alan ${N(q.alan)} derece. **Uzun** odaklı merceği dene.`:!q.net?`Bu aynanın sınırı ×${q.tav}. Üstünde görüntü yalnız büyür, **bulanır ve kararır**.`:'Ayrıntıyı görmek için daha **kısa** odaklı mercek gerekir.',kur);};
  nkDongu((dt,x,T)=>{aR(x,0,0,480,250,0,'#0b0d14');x.save();x.beginPath();x.arc(240,125,116,0,7);x.clip();aR(x,0,0,480,250,0,'#10131f');const R=rng(31);for(let k=0;k<40;k++)aE(x,'rgba(255,255,255,.6)',130+R()*220,10+R()*230,R()*1.4+0.3);const I=imgGet(t.foto);if(e&&I){const q=tlBak(t,e),w=t.aci/q.alan*232*(t.kat||1),tit=Math.sin(T*2.3)*Math.min(5,q.b/60);x.globalCompositeOperation='lighter';x.globalAlpha=q.net?1:0.55;if(!q.net)x.filter=`blur(${Math.min(7,1+(q.b/q.tav-1)*7).toFixed(1)}px)`;x.drawImage(I,240-w/2+tit,125-w*I.height/I.width/2,w,w*I.height/I.width);x.filter='none';x.globalAlpha=1;x.globalCompositeOperation='source-over';}x.restore();x.strokeStyle='#3a4052';x.lineWidth=6;x.beginPath();x.arc(240,125,119,0,7);x.stroke();if(!e)aT(x,'mercek takılı değil',240,130,18,'#b9c7e6');});
  yz();kur();s._coz=()=>{e=t.ep.find(q=>tlOk(t,q));if(!bit)bak();};});

R.gkyor=s=>gkTurlu(s,(t,i,o)=>{let v=i?8.5:6,tries=0,bit=false,P=null,iz=[],q=null,vur=false,ST=0;const N=k=>k.toFixed(2).replace('.',',');
  stage.innerHTML=gkBas(s,t,i)+nkCiz(270,'Dünya ve fırlatılan top')+ttKay('yrv','Yan hız (saniyede kilometre)',4,12,0.05,v,N)+nkKutu([['yr1','En yakın'],['yr2','En uzak'],['yr3','Bir tur']]);
  const bos=()=>{nkYaz('yr1','–');nkYaz('yr2','–');nkYaz('yr3','–');};const kur=()=>bar({main:{l:'Fırlat',on:at}});
  ttOn('yrv',k=>{if(bit||P)return;v=k;$('yrvo').textContent=N(v);iz=[];q=null;bos();});
  const at=()=>{if(bit)return;P={x:0,y:YR0,u:v,w:0};iz=[];ST=0;q=yrSon(v);bar({main:{l:'Uçuyor',dis:true,on:()=>{}}});};
  const son=()=>{P=null;tries++;const km=k=>k===Infinity?'dönmez':Math.round(k).toLocaleString('tr-TR')+' km';nkYaz('yr1',q.t==='dus'?'yere':km(q.pe));nkYaz('yr2',km(q.ap));nkYaz('yr3',q.t==='kac'||q.t==='dus'?'–':q.sure>200?(q.sure/60).toFixed(1).replace('.',',')+' saat':Math.round(q.sure)+' dk');
    if(yrOk(t.is,v)){bit=true;return o.bitti(t,tries,q.t==='kac'?'Dünya’dan kurtuldu':'Yörüngede');}
    nkYanlis(tries,{dus:'Yere çarptı',daire:'Yuvarlak yörünge',oval:'Oval yörünge',kac:'Geri dönmedi'}[q.t],q.t==='dus'?'Dünya’nın yüzeyi, topun düşüşünden **daha yavaş** kıvrıldı. Hızı artır.':t.is==='daire'?'Yolun öbür ucu çok yüksek. Biraz **yavaşlat**.':t.is==='uzak'?(q.t==='kac'||q.ap>35800?'Çok ileri gitti. **Kıl payı** azalt.':'Öteki uç hâlâ alçak. Hızı **artır**.'):'Hâlâ geri dönüyor. Kaçış hızına biraz daha var.',kur);};
  nkDongu((dt,x)=>{aR(x,0,0,480,270,0,'#0d1326');const R=rng(8);for(let k=0;k<60;k++)aE(x,'rgba(255,255,255,.55)',R()*480,R()*270,R()*1.2+0.2);const uz=t.is==='daire'?17000:t.is==='uzak'?62000:62000,K=250/uz,cx=240,cy=t.is==='daire'?135:46;
    if(P){const n=t.is==='daire'?4:26;for(let k=0;k<n&&P;k++){const h=8,r=Math.hypot(P.x,P.y),g=-YRM/(r*r*r);P.u+=g*P.x*h;P.w+=g*P.y*h;P.x+=P.u*h;P.y+=P.w*h;ST+=h;const r2=Math.hypot(P.x,P.y);if(k%3===0)iz.push([cx+P.x*K,cy-P.y*K]);if(r2<YRR||r2>90000||(q.sure&&ST>q.sure*60*1.02)){son();break;}}}
    if(iz.length>1)aL(x,'#ffd257',2.5,iz);aE(x,'#2c6bd1',cx,cy,YRR*K);aE(x,'#4f8f5a',cx-YRR*K*0.25,cy-YRR*K*0.2,YRR*K*0.4,YRR*K*0.25);if(t.is==='uzak'){x.setLineDash([5,6]);x.strokeStyle='#7fd0a0';x.lineWidth=1.8;x.beginPath();x.arc(cx,cy,42164*K,0,7);x.stroke();x.setLineDash([]);aT(x,'36.000 km',cx+4,cy+42164*K-8,14,'#7fd0a0');}
    const L=iz[iz.length-1]||[cx,cy-YR0*K];aE(x,'#fff',L[0],L[1],5);if(!P&&!iz.length){aL(x,'#ff9a8a',3,[[L[0]+6,L[1]],[L[0]+6+v*5,L[1]]]);aP(x,'#ff9a8a',[[L[0]+14+v*5,L[1]],[L[0]+4+v*5,L[1]-5],[L[0]+4+v*5,L[1]+5]]);}});
  bos();kur();s._coz=()=>{for(let k=4;k<=12;k+=0.05)if(yrOk(t.is,k)){v=k;break;}q=yrSon(v);if(!bit)son();};});

R.gkomur=s=>gkTurlu(s,(t,i,o)=>{let k=0,tries=0,bit=false;const m=()=>Math.pow(10,k/100),N=v=>v<10?v.toFixed(v<1?2:1).replace('.',','):String(Math.round(v)),M=()=>'×'+N(m());
  stage.innerHTML=gkBas(s,t,i)+nkCiz(210,'Yıldızın boyu ve rengi')+ttKay('omk','Doğduğu ağırlık (Güneş = 1)',-90,160,1,k,()=>M())+nkKutu([['om1','Parlaklık'],['om2','Ömür'],['om3','Sonu']]);
  const om=v=>v>=1000?'bin milyar yıl +':v>=1?N(v)+' milyar yıl':N(v*1000)+' milyon yıl';const yz=()=>{const y=omYildiz(m());$('omko').textContent=M();nkYaz('om1','×'+(y.L>=1000?Math.round(y.L/1000)+' bin':N(y.L)));nkYaz('om2',om(y.omur));nkYaz('om3',y.son);};
  ttOn('omk',v=>{if(bit)return;k=v;yz();});const kur=()=>bar({main:{l:'Bu yıldız',on:()=>{if(bit)return;tries++;const w=m();if(w>=t.lo&&w<=t.hi){bit=true;return o.bitti(t,tries,`${N(w)} Güneş ağırlığında`);}nkYanlis(tries,w<t.lo?'Hafif kaldı':'Fazla ağır',w<t.lo?t.az:t.cok,kur);}}});
  nkDongu((dt,x,T)=>{aR(x,0,0,480,210,0,'#0b0f1e');const R=rng(5);for(let j=0;j<50;j++)aE(x,'rgba(255,255,255,.5)',R()*480,R()*210,R()+0.3);const y=omYildiz(m()),c=y.sic<3700?'#ff8a5a':y.sic<5200?'#ffb870':y.sic<6300?'#ffe9a8':y.sic<9000?'#f4f6ff':'#a8c6ff',r=Math.max(9,Math.min(92,26*y.r));x.globalAlpha=0.22;aE(x,c,170,105,r*1.5+Math.sin(T*2)*2);x.globalAlpha=0.35;aE(x,c,170,105,r*1.22);x.globalAlpha=1;aE(x,c,170,105,r);aE(x,'#ffe9a8',390,105,26);aT(x,'Güneş',390,152,15,'#b9c7e6');aT(x,Math.round(y.sic/100)*100>=10000?`${Math.round(y.sic/1000)} bin derece`:`${(Math.round(y.sic/100)*100).toLocaleString('tr-TR')} derece`,390,196,15,'#ffe9a8');});
  yz();kur();s._coz=()=>{k=Math.log10((t.lo+t.hi)/2)*100;tries++;bit=true;o.bitti(t,tries,'Çözüldü');};});

R.gkgel=s=>gkTurlu(s,(t,i,o)=>{let g=i?2:4,tries=0,bit=false;
  stage.innerHTML=gkBas(s,t,i)+nkCiz(250,'Ay, Güneş ve bir günlük deniz çizgisi')+ttKay('glg','Ay’ın günü',0,29,0.5,g,v=>v.toFixed(1).replace('.',','))+nkKutu([['gl1','Ay'],['gl2','En yüksek ile en alçak farkı']]);
  const yz=()=>{nkYaz('gl1',phName(g));nkYaz('gl2',gelBoy(g).toFixed(1).replace('.',',')+' m');};ttOn('glg',v=>{if(bit)return;g=v;$('glgo').textContent=v.toFixed(1).replace('.',',');yz();});
  const ok=()=>t.is==='buyuk'?gelBoy(g)>=5.8:gelBoy(g)<=2.6;const kur=()=>bar({main:{l:'O gün giderim',on:()=>{if(bit)return;tries++;if(ok()){bit=true;return o.bitti(t,tries,`${phName(g)}: ${gelBoy(g).toFixed(1).replace('.',',')} metre`);}nkYanlis(tries,'Daha iyisi var',t.is==='buyuk'?'Ay ile Güneş aynı **çizgide** olsun: çekişleri birleşir.':'Ay, Güneş’in çekişine **dik** dursun: birbirlerini zayıflatırlar.',kur);}}});
  nkDongu((dt,x,T)=>{aR(x,0,0,480,250,0,'#0d1326');const cx=150,cy=78,a=Math.PI-(g/29.53)*2*Math.PI,b=gelBoy(g);/* sun on the left */aE(x,'rgba(255,217,138,.25)',0,cy,60);aE(x,'#ffd98a',0,cy,36);x.save();x.translate(cx,cy);const ek=t=>{x.save();x.rotate(t);};ek(-a);x.fillStyle='#5fa0dc';x.beginPath();x.ellipse(0,0,30+(b-2.3)*3.2,29,0,0,7);x.fill();x.restore();aE(x,'#4f8f5a',0,0,24);const mx=Math.cos(a)*64,my=-Math.sin(a)*64;x.setLineDash([3,5]);x.strokeStyle='rgba(255,255,255,.3)';x.lineWidth=1.5;x.beginPath();x.arc(0,0,64,0,7);x.stroke();x.setLineDash([]);aE(x,'#d8d2bd',mx,my,10);x.restore();aT(x,'Ay',cx+mx+(mx<0?-22:22),cy+my+5,14,'#fff');
    x.save();x.translate(400,78);aE(x,'#39404f',0,0,34);const p=g/29.53,c=Math.cos(2*Math.PI*p),wx=p<0.5;x.fillStyle='#fffbe8';x.beginPath();x.arc(0,0,34,-Math.PI/2,Math.PI/2,!wx);x.ellipse(0,0,Math.abs(c)*34,34,0,Math.PI/2,-Math.PI/2,wx?c>0:c<0);x.fill();x.restore();aT(x,'o gece görünen',400,134,14,'#b9c7e6');
    aR(x,20,156,440,84,6,'#132038');aL(x,'rgba(255,255,255,.25)',1,[[20,198],[460,198]]);aL(x,'#7fc0ee',4,Array.from({length:89},(_,k)=>[20+k*5,198-Math.sin(k/88*Math.PI*4+0.6)*b*6]));aT(x,'bir gün: iki kabarma, iki çekilme',240,152,14,'#b9c7e6');});
  yz();kur();s._coz=()=>{g=t.is==='buyuk'?14.8:7.4;tries++;bit=true;o.bitti(t,tries,'Çözüldü');};});

/* water pulled toward and away from the Moon; a.gm Moon direction in degrees (0 right), a.gs 1 Sun shown on the left */
ACT.gkgelc=(x,a)=>{const m=(a.gm??0)*Math.PI/180,k=a.kab??20;if(a.gs){aE(x,'rgba(255,217,138,.25)',-240,0,64);aE(x,'#ffd98a',-240,0,40);}x.save();x.rotate(-m);x.fillStyle='#5fa0dc';x.beginPath();x.ellipse(0,0,48+k,47,0,0,7);x.fill();x.restore();aE(x,'#4f8f5a',0,0,40);aT(x,'Dünya',0,6,15,'#fff');const X=Math.cos(m)*150,Y=-Math.sin(m)*Math.min(104,150);aE(x,'#d8d2bd',X,Y,17);aT(x,'Ay',X,Y+34,15,'#fff');};
/* flat sundial seen from above; a.sa hour of the Sun (12 = noon), north is up */
ACT.gkgnom=(x,a)=>{const s=a.sa??12;aE(x,'#efe6cf',0,20,112,84);x.strokeStyle='#8a7a55';x.lineWidth=3;x.beginPath();x.ellipse(0,20,112,84,0,0,7);x.stroke();const yon=h=>Math.atan(Math.sin(41*Math.PI/180)*Math.tan((h-12)*15*Math.PI/180));for(let h=7;h<=17;h++){const q=yon(h);aL(x,'#8a7a55',2,[[Math.sin(q)*62,20-Math.cos(q)*46+30],[Math.sin(q)*92,20-Math.cos(q)*68+30]]);aT(x,String(h),Math.sin(q)*104,20-Math.cos(q)*76+35,15,'#4a3f28');}const q=yon(s);aL(x,'rgba(30,30,50,.6)',7,[[0,50],[Math.sin(q)*78,50-Math.cos(q)*58]]);aP(x,'#b8702e',[[-4,52],[4,52],[2,-2],[-2,-2]]);aT(x,'kuzey ↑',0,-74,15,'#4a463e');};
