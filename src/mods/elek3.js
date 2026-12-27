/* ── electricity, second half ──
     elolc    find the faulty part with a meter: s.tur [{b,el:[{ad,tip:'pil'|'yol'|'yuk',v,r}],ar:{i,t:'kopuk'|'zayif'},ex}]; el[0] is the battery
     eldenge  run the grid for a day: s.saat [{s,t,g,r}] GW, s.komur, s.hmax, s.gmax, s.su, s.gaz (budgets, GW-blocks)
     elpano   find the line that trips the residual-current device: s.tur [{b,hat:[names],ar,en,ex}]
     elgunes  size panel and battery: s.tur [{b,yuk:[[name,Wh]],gun:[sun hours],but,ex}]
   actors: elbobin elzincir eltrafo elhat elpil elvida elkablo eldalga eltran                                       */
/*ELCORE*/
/* loop: part i sits between point i and point i+1 (the last returns to 0) */
function olPot(t){const n=t.el.length,V=t.ar.t==='zayif'?t.el[0].v*0.62:t.ar.i===0?0:t.el[0].v,P=Array(n).fill(0);let R=0,a=0;const k=t.ar.t==='kopuk'?t.ar.i:0;
  if(k>0){for(let j=1;j<n;j++)P[j]=j<=k?V:0;return P;}
  t.el.forEach(e=>{R+=e.r||0;});for(let j=1;j<n;j++){P[j]=V*(1-a/R);a+=t.el[j].r||0;}return P;}
const olVolt=(t,a,b)=>{const P=olPot(t);return P[b]-P[a];};
/* battery taken out: resistance along the parts between two points, never through the battery */
function olBip(t,a,b){const n=t.el.length;let p=a||n,q=b||n;if(p>q)[p,q]=[q,p];let r=0;for(let j=p;j<q;j++){if(t.ar.t==='kopuk'&&t.ar.i===j)return Infinity;r+=t.el[j].r||0;}return r;}
const edArz=(s,q,h,g)=>s.komur+q.g+q.r+h+g;
const edHz=d=>Math.max(47,Math.min(53,50+d*0.12));
/* battery charge over the days, one value an hour; panel W, battery Ah at 12.8 V */
function egSim(t,p,ah){const C=ah*12.8,gun=t.yuk.reduce((a,y)=>a+y[1],0);let S=C;const L=[1];for(const g of t.gun)for(let h=0;h<24;h++){const isik=h>=7&&h<17?Math.sin((h-6.5)/10*Math.PI)/6.39:0,al=p*g*0.75*isik,ver=gun*(h>=18&&h<23?0.12:0.4/19);S=Math.min(C,S+al-ver);if(S<0)S=0;L.push(S/C);}return L;}
const egFiyat=(p,ah)=>p/100*2+ah/50*3;
const egOk=(t,p,ah)=>Math.min(...egSim(t,p,ah))>=0.1&&egFiyat(p,ah)<=t.but;
const EGP=[100,200,400],EGA=[50,100,200];
/*ELCORE-END*/
const elCiz=(x,e,X,Y,dik,on)=>{x.save();x.translate(X,Y);if(dik)x.rotate(Math.PI/2);const d=()=>{if(dik)x.rotate(-Math.PI/2);};
  if(e.tip==='pil'){aR(x,-34,-17,60,34,5,'#33353d');aR(x,8,-17,18,34,4,'#d4a017');aR(x,26,-7,7,14,2,'#8a8f96');aT(x,'−',-22,6,17,'#fff');aT(x,'+',17,6,17,'#33353d');}
  else if(e.tip==='yuk'){if(on)aE(x,'rgba(255,205,70,.55)',0,0,30);aE(x,on?'#fff3b8':'#eeeae0',0,0,18);x.strokeStyle='#555';x.lineWidth=2.5;x.stroke();aL(x,on?'#e08a00':'#888',2.5,[[-10,5],[-4,-7],[0,5],[4,-7],[10,5]]);}
  else if(e.ic==='anahtar'){aR(x,-26,-13,52,26,6,'#f4efe4');x.strokeStyle='#8a8f96';x.lineWidth=2;x.stroke();aE(x,'#33353d',-15,0,4);aE(x,'#33353d',15,0,4);aL(x,'#33353d',4,[[-15,0],[14,-3]]);}
  else if(e.ic==='sigorta'){aR(x,-24,-9,48,18,8,'#e6eef2');x.strokeStyle='#8a8f96';x.lineWidth=2;x.stroke();aL(x,'#8a8f96',2,[[-22,0],[22,0]]);}
  else{aL(x,e.c||'#b5483a',7,[[-30,0],[30,0]]);}
  d();x.restore();};
R.elolc=s=>{let i=0;const show=()=>{const t=s.tur[i],n=t.el.length;let mod='V',uc=[null,null],sira=0,olcum=0,tries=0,bit=false,yz='- - -';
  /* points around the loop */
  const ust=Math.ceil(n/2),alt=n-ust,NP=[];for(let k=0;k<ust;k++)NP.push([60+k*(360/(ust-1)),58]);for(let k=0;k<alt;k++)NP.push([420-(alt===1?180:k*(360/(alt-1))),206]);
  stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length}</p><h2>${esc(s.h)}</h2><p class="lead">${fmt(t.b)}</p>`+nkCiz(262,'Devre ve ölçü aleti')+`<div class="opts elm"><button class="toggle" id="olv" aria-pressed="true">Volt</button><button class="toggle" id="olb" aria-pressed="false">Bip (devamlılık)</button></div><p class="elf" id="olt"></p><div class="dfb elp">${t.el.map((e,k)=>`<button class="toggle" data-k="${k}" aria-pressed="false">${esc(e.ad)}</button>`).join('')}</div>`;
  let sec=null;const yaz=()=>{$('olt').textContent=olcum<2?'İki noktaya dokun: önce siyah uç, sonra kırmızı. Sonra bozuk parçayı seç.':'Bozuk parça hangisi?';};
  const olc=()=>{const [a,b]=uc;if(a===null||b===null){yz='- - -';return;}olcum++;if(mod==='V'){const v=olVolt(t,a,b);yz=v.toFixed(1).replace('.',',')+' V';}else{const r=olBip(t,a,b);yz=r===Infinity?'sessiz':r<5?'BİİP':'sessiz, '+Math.round(r)+' Ω';if(r<5)ding(1);}yaz();dugme();};
  const dugme=()=>bar({main:{l:olcum<2?'Önce ölç':sec===null?'Parçayı seç':'Arıza burada',on:kontrol,dis:olcum<2||sec===null}});
  const kontrol=()=>{if(bit)return;tries++;const son=i===s.tur.length-1;if(sec===t.ar.i){bit=true;cur.tot++;if(tries===1)cur.ok++;if(son){cur.done++;cur.xp+=25;}hit(tries===1);upd();bar({fb:{ok:true,t:t.el[sec].ad,x:fmt(t.ex)},main:{l:son?'Devam':'Sıradaki alet',on:son?next:()=>{i++;show();}}});}
    else{cur.combo=0;buzz();const e=t.el[sec];bar({fb:{ok:false,t:e.ad+' sağlam',x:fmt(e.tip==='pil'?'Pilin iki ucunu voltta ölç: olması gerekeni gösteriyorsa sorun onda değil.':`**Bip**’te ${e.ad.toLocaleLowerCase('tr')} parçasının iki ucuna dokun: ses ya da birkaç ohm varsa yol açık.`)},alt:tries>2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Ölçmeye devam',on:()=>{sec=null;stage.querySelectorAll('.elp button').forEach(q=>q.setAttribute('aria-pressed','false'));yaz();dugme();}}});}};
  const mods=m=>{mod=m;$('olv').setAttribute('aria-pressed',m==='V');$('olb').setAttribute('aria-pressed',m==='B');if(uc[1]!==null)olc();};$('olv').onclick=()=>mods('V');$('olb').onclick=()=>mods('B');
  stage.querySelectorAll('.elp button').forEach(q=>q.onclick=()=>{if(bit)return;sec=+q.dataset.k;stage.querySelectorAll('.elp button').forEach(w=>w.setAttribute('aria-pressed',w===q));dugme();});
  const cv=$('nkc');cv.style.touchAction='manipulation';cv.onclick=e=>{if(bit)return;const r=cv.getBoundingClientRect(),X=(e.clientX-r.left)/r.width*480,Y=(e.clientY-r.top)/r.width*480;let b=0,d=1e9;NP.forEach((p,k)=>{const q=Math.hypot(p[0]-X,p[1]-Y);if(q<d){d=q;b=k;}});if(d>70)return;if(sira===0){uc=[b,null];sira=1;yz='- - -';}else{if(b===uc[0])return;uc[1]=b;sira=0;olc();}};
  nkDongu((dt,x)=>{const P=olPot(t),yan=t.ar.t!=='kopuk'&&mod==='V';for(let k=0;k<n;k++){const a=NP[k],b=NP[(k+1)%n],dik=Math.abs(a[0]-b[0])<5,e=t.el[k],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;if(mod==='B'&&k===0){aL(x,'#c9bfae',4,[a,[a[0]+(b[0]-a[0])*0.2,a[1]+(b[1]-a[1])*0.2]]);aT(x,'pil çıkarıldı',mx,my+(my<130?-10:22),14,'#6b645c');continue;}aL(x,'#5b6270',4,[a,b]);elCiz(x,e,mx,my,dik,e.tip==='yuk'&&yan);aT(x,e.ad,dik?mx+(mx>240?-34:34):mx,dik?my+5:my<130?my-26:my+38,14.5,'#33353d',dik?(mx>240?'right':'left'):'center');}
    NP.forEach((p,k)=>{const c=uc[0]===k?'#1d1d22':uc[1]===k?'#c8372d':null;aE(x,'#fff',p[0],p[1],11);x.strokeStyle=c||'#5b6270';x.lineWidth=c?5:3;x.stroke();if(c)aL(x,c,4,[p,[240+(c==='#1d1d22'?-26:26),146]]);});
    aR(x,166,100,148,62,10,'#f2b83a');aR(x,176,108,128,32,4,'#dfe8d6');aT(x,yz,240,131,yz.length>9?16:21,'#1d1d22');aT(x,mod==='V'?'V ⎓':'bip ♪',240,156,13,'#1d1d22');});
  yaz();dugme();s._coz=()=>{olcum=2;sec=t.ar.i;kontrol();};};s._auto=()=>{for(;;){s._coz();if(i>=s.tur.length-1)break;i++;show();}};show();};

R.eldenge=s=>{let i=0,su=s.su,gaz=s.gaz,h=2,g=6,tries=1,bit=false,gec=[];const N=s.saat.length,F=v=>v.toFixed(1).replace('.',',').replace(',0','');
  stage.innerHTML=ktBasla(s)+nkCiz(204,'Günün talebi ve üretimi')+'<div class="nk4">'+nkKutu([['ed1','Fark'],['ed2','Frekans'],['ed3','Baraj suyu'],['ed4','Gaz hakkı']])+'</div>'+ttKay('edh','Baraj (bin MW)',0,s.hmax,0.5,h,F)+ttKay('edg','Doğal gaz (bin MW)',0,s.gmax,0.5,g,F);
  const fark=()=>edArz(s,s.saat[i],h,g)-s.saat[i].t;
  const yz=()=>{const d=fark(),f=edHz(d),ok=Math.abs(d)<=1;nkYaz('ed1',(d>0?'+':'')+F(d),ok?'iyi':'kotu');nkYaz('ed2',f.toFixed(2).replace('.',',')+' Hz',ok?'iyi':'kotu');nkYaz('ed3',F(su-h),su-h<0?'kotu':'');nkYaz('ed4',F(gaz-g),gaz-g<0?'kotu':'');};
  const ayar=()=>{$('edh').value=h;$('edg').value=g;$('edho').textContent=F(h);$('edgo').textContent=F(g);yz();};
  ttOn('edh',v=>{h=v;$('edho').textContent=F(h);yz();});ttOn('edg',v=>{g=v;$('edgo').textContent=F(g);yz();});
  const bas=()=>{i=0;su=s.su;gaz=s.gaz;h=2;g=6;gec=[];ayar();kur();};
  const kur=()=>bar({main:{l:`Saat ${s.saat[i].s}: bu ayarla geç`,on:gecis}});
  const gecis=()=>{if(bit)return;const d=fark();if(su-h<0)return nkYanlis(tries++,'Barajda bu kadar su yok','Suyu gün içinde harcamışsın. Güneş battığında yük en yükseğe çıkar, gaz tek başına yetmez. Baştan başla ve suyu **akşama sakla**.',bas);if(gaz-g<0)return nkYanlis(tries++,'Günlük gaz hakkın bitti','Gazı öğlen kısmalıydın: o saatte güneş işin çoğunu yapıyor. Baştan dene.',bas);
    if(Math.abs(d)>1)return nkYanlis(tries++,d<0?'Üretim az: frekans düşüyor':'Üretim fazla: frekans çıkıyor',d<0?`Türbinler yükün altında **yavaşlıyor**. ${F(-d)} bin megavat daha gerekli; yoksa bazı mahallelerin elektriği kesilir.`:`Türbinler hızlanıyor. ${F(d)} bin megavat kıs.`,()=>{kur();yz();});
    su-=h;gaz-=g;gec.push([h,g]);i++;if(i>=N){i=N-1;bit=true;return nkPuan(s,true,tries,'Hiçbir mahalle karanlıkta kalmadı');}ayar();kur();};
  nkDongu((dt,x)=>{const X=52,W=404,Y=156,K=2.5,w=W/N;for(let v=0;v<=50;v+=10){aL(x,'#e4dccd',1,[[X,Y-v*K],[X+W,Y-v*K]]);aT(x,String(v),X-8,Y-v*K+5,13,'#6b645c','right');}
    s.saat.forEach((q,k)=>{const L=k<i?gec[k]:k===i?(bit?gec[k]:[h,g]):null,B=X+k*w+7,b=w-14;let y=Y;const kat=(v,c)=>{if(v<=0)return;y-=v*K;aR(x,B,y,b,v*K,0,c);};x.globalAlpha=L?1:0.35;kat(s.komur,'#5b5b63');kat(q.r,'#8fc7d9');kat(q.g,'#f2c53c');if(L){kat(L[0],'#3f7fb5');kat(L[1],'#d07a3a');}x.globalAlpha=1;aL(x,'#c8372d',4,[[B-4,Y-q.t*K],[B+b+4,Y-q.t*K]]);aT(x,q.s,B+b/2,Y+18,14,k===i&&!bit?'#c8372d':'#33353d');});
    aL(x,'#c8372d',4,[[X-34,14],[X-14,14]]);aT(x,'talep',X-9,19,14,'#33353d','left');[['kömür','#5b5b63'],['rüzgâr','#8fc7d9'],['güneş','#f2c53c'],['baraj','#3f7fb5'],['gaz','#d07a3a']].forEach(([t,c],k)=>{aR(x,38+k*88,184,12,12,2,c);aT(x,t,54+k*88,195,14,'#33353d','left');});});
  ayar();kur();s._coz=s._auto=()=>{bit=true;nkPuan(s,true,1,'Çözüldü');};};

R.elpano=s=>{let i=0;const show=()=>{const t=s.tur[i],A=t.hat.map(()=>true);let den=0,tries=0,bit=false,sec=null,log=[],role=false;const son=i===s.tur.length-1;
  const ciz=()=>{stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length}</p><h2>${esc(s.h)}</h2><p class="lead">${fmt(t.b)}</p><div class="elr${role?' ac':''}"><b>Kaçak akım rölesi</b><span>${role?'duruyor':'atık'}</span></div><div class="els">${t.hat.map((h,k)=>`<button data-k="${k}" aria-pressed="${A[k]}"><i></i><small>${esc(h)}</small></button>`).join('')}</div><p class="elf">${den} deneme${log.length?' · son: '+esc(log[log.length-1]):' · hattı açıp kapatmak için dokun'}</p><h3>Suçlu hat</h3><div class="dfb elp">${t.hat.map((h,k)=>`<button class="toggle" data-s="${k}" aria-pressed="${sec===k}">${esc(h)}</button>`).join('')}</div>`;
    stage.querySelectorAll('.els button').forEach(b=>b.onclick=()=>{if(bit)return;A[+b.dataset.k]=!A[+b.dataset.k];role=false;ciz();dug();});stage.querySelectorAll('.elp button').forEach(b=>b.onclick=()=>{if(bit)return;sec=+b.dataset.s;ciz();dug();});};
  const dug=()=>bar({alt:{l:'Röleyi kaldır',on:()=>{den++;const at=A[t.ar],n=A.filter(Boolean).length;role=!at;log.push(`${n} hat açıkken ${at?'attı':'durdu'}`);at?buzz():ding(1);ciz();dug();}},main:{l:sec===null?'Suçluyu seç':'Suçlu bu',on:kontrol,dis:sec===null||!den}});
  const kontrol=()=>{if(bit)return;tries++;if(sec===t.ar){bit=true;const iyi=tries===1&&den<=t.en;cur.tot++;if(iyi)cur.ok++;if(son){cur.done++;cur.xp+=25;}hit(iyi);upd();bar({fb:{ok:true,t:`${t.hat[sec]}, ${den} denemede`,x:(den>t.en?`Yarıya bölerek ${t.en} denemede de bulunurdu. `:'')+fmt(t.ex)},main:{l:son?'Devam':'Sıradaki pano',on:son?next:()=>{i++;show();}}});}else{cur.combo=0;buzz();bar({fb:{ok:false,t:'Bu hat temiz',x:fmt('Yalnız o hattı açık bırakıp röleyi kaldır: duruyorsa kaçak **başka** yerde.')},alt:tries>2?{l:'Şimdilik geç',on:pass}:null,main:{l:'Aramaya devam',on:()=>{sec=null;ciz();dug();}}});}};
  ciz();dug();s._coz=()=>{den=1;sec=t.ar;kontrol();};};s._auto=()=>{for(;;){s._coz();if(i>=s.tur.length-1)break;i++;show();}};show();};

R.elgunes=s=>{let i=0;const show=()=>{const t=s.tur[i],son=i===s.tur.length-1,top=t.yuk.reduce((a,y)=>a+y[1],0);let p=null,a=null,tries=0,bit=false,L=null,ak=0,bek=false;
  stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length}</p><h2>${esc(s.h)}</h2><p class="lead">${fmt(t.b)}</p><p class="elf">Günde: ${t.yuk.map(y=>`${esc(y[0])} ${y[1]}`).join(' + ')} = <b>${top} Wh</b></p>`+nkCiz(170,'Akünün doluluğu')+`<div class="sog"><small>Panel</small><div class="dfb">${EGP.map(v=>`<button class="toggle" data-p="${v}" aria-pressed="false">${v} W</button>`).join('')}</div><small>Akü (12,8 volt)</small><div class="dfb">${EGA.map(v=>`<button class="toggle" data-a="${v}" aria-pressed="false">${v} Ah</button>`).join('')}</div></div>`+nkKutu([['eg1','Maliyet'],['eg2','Bütçe']]);
  const yz=()=>{nkYaz('eg1',p&&a?String(egFiyat(p,a)):'–',p&&a?(egFiyat(p,a)<=t.but?'iyi':'kotu'):'');nkYaz('eg2',String(t.but));};
  const kur=()=>bar({main:{l:p&&a?`${t.gun.length} gün çalıştır`:'Panel ve akü seç',on:basla,dis:!(p&&a)}});
  stage.querySelectorAll('.sog button').forEach(b=>b.onclick=()=>{if(bit)return;if(b.dataset.p)p=+b.dataset.p;else a=+b.dataset.a;b.parentNode.querySelectorAll('button').forEach(q=>q.setAttribute('aria-pressed',q===b));L=null;yz();kur();});
  const bitti=()=>{if(bit)return;tries++;const mn=Math.min(...L),pah=egFiyat(p,a)>t.but;if(mn>=0.1&&!pah){bit=true;cur.tot++;if(tries===1)cur.ok++;if(son){cur.done++;cur.xp+=25;}hit(tries===1);upd();return bar({fb:{ok:true,t:`En düşük nokta %${Math.round(mn*100)}`,x:fmt(t.ex)},main:{l:son?'Devam':'Sıradaki yer',on:son?next:()=>{i++;show();}}});}
    const g=L.findIndex(v=>v<0.1);nkYanlis(tries,pah&&mn>=0.1?'Çalışıyor ama bütçeyi aştın':`${Math.floor(g/24)+1}. gün akü boşaldı`,pah&&mn>=0.1?'Gereğinden büyük bir parça var. Hangisini küçültsen yine yeter?':egSim(t,400,a).every(v=>v>=0.1)?'Panel az topluyor: aynı aküyle daha büyük panel dene.':'Bulutlu günü geçirecek kadar **depo** yok: aküyü büyüt.',()=>{L=null;kur();});};
  const basla=()=>{L=egSim(t,p,a);ak=0;bek=false;bar({main:{l:'Çalışıyor',on:()=>{},dis:true}});};
  nkDongu((dt,x)=>{const X=46,W=414,Y=140,H=112,n=t.gun.length;t.gun.forEach((g,k)=>{aR(x,X+W*k/n,Y-H,W/n,H,0,g>=4?'#fff1b8':g>=2.5?'#eef0e6':'#d9dee4');aT(x,g>=4?'güneşli':g>=2.5?'parçalı':'kapalı',X+W*(k+0.5)/n,Y+20,14,'#4a463e');});aL(x,'#c8372d',2,[[X,Y-H*0.1],[X+W,Y-H*0.1]]);aT(x,'%100',X-6,Y-H+10,13,'#4a463e','right');aT(x,'%10',X-6,Y-H*0.1+5,13,'#c8372d','right');
    if(L){ak=Math.min(L.length,ak+dt*(document.hidden?999:26));const m=Math.max(2,Math.floor(ak));aL(x,'#2f7d43',4,L.slice(0,m).map((v,k)=>[X+W*k/(n*24),Y-H*v]));if(ak>=L.length&&!bek){bek=true;bitti();}}});
  yz();kur();s._coz=()=>{for(const P of EGP)for(const A of EGA)if(!bit&&egOk(t,P,A)){p=P;a=A;L=egSim(t,P,A);bitti();}};};s._auto=()=>{for(;;){s._coz();if(i>=s.tur.length-1)break;i++;show();}};show();};

/* ── actors ── */
/* magnet sliding through a coil; a.hiz 0–2 */
ACT.elbobin=(x,a)=>{const h=a.hiz??1,T=a.T||0,m=Math.sin(T*2.2*h)*70*(h>0?1:0)+(a.dx||0),br=h>0?Math.abs(Math.cos(T*2.2*h))*Math.min(1,h):0;
  aL(x,'#5b6270',4,[[-60,30],[-60,92],[-22,92]]);aL(x,'#5b6270',4,[[60,30],[60,92],[22,92]]);aE(x,`rgba(255,205,70,${br*0.7})`,0,92,34);aE(x,br>0.15?'#fff3b8':'#eeeae0',0,92,18);x.strokeStyle='#555';x.lineWidth=2.5;x.stroke();
  for(let i=0;i<8;i++){x.strokeStyle='#b8702e';x.lineWidth=5;x.beginPath();x.ellipse(-56+i*16,0,8,36,0,Math.PI/2,Math.PI*1.5);x.stroke();}
  aR(x,m-62,-15,62,30,3,'#c8372d');aR(x,m,-15,62,30,3,'#3f7fb5');
  for(let i=0;i<8;i++){x.strokeStyle='#d98a42';x.lineWidth=5;x.beginPath();x.ellipse(-56+i*16,0,8,36,0,-Math.PI/2,Math.PI/2);x.stroke();}for(const [q,X] of[['N',m-40],['S',m+40]]){aE(x,q==='N'?'#c8372d':'#3f7fb5',X,0,11);aT(x,q,X,6,17,'#fff');}if(a.t)aT(x,a.t,0,-58,17);};
/* source → turbine → generator → line; tip buhar|su|ruzgar|gunes */
ACT.elzincir=(x,a)=>{const T=(a.T||0)*2.4,t=a.tip||'buhar';const ok=X=>aL(x,'#8a8172',4,[[X,0],[X+22,0]]);
  if(t==='buhar'){aP(x,'#e2703a',[[-196,44],[-178,8],[-168,26],[-156,0],[-146,26],[-134,12],[-124,44]]);aR(x,-200,-34,84,36,8,'#8a8f96');for(let i=0;i<3;i++)aE(x,'rgba(255,255,255,.85)',-150+i*12+Math.sin(T+i)*3,-48-i*9,9);}
  else if(t==='su'){aP(x,'#8a8f96',[[-200,-56],[-170,-56],[-120,48],[-200,48]]);aR(x,-222,-44,30,92,0,'#3f7fb5');aL(x,'#7fc0e0',8,[[-166,-26],[-128,34],[-112,34]]);}
  else if(t==='ruzgar'){for(let i=0;i<3;i++)aL(x,'#8fb7cc',4,[[-200,-26+i*24],[-150+Math.sin(T+i)*8,-26+i*24]]);}
  else{aR(x,-206,-40,96,64,4,'#22406b');for(let i=1;i<4;i++)aL(x,'#8fb7cc',1.5,[[-206+i*24,-40],[-206+i*24,24]]);aL(x,'#8fb7cc',1.5,[[-206,-8],[-110,-8]]);aE(x,'#f2c53c',-178,-74,16);}
  if(t!=='gunes'){ok(-104);x.save();x.translate(-46,0);x.rotate(T);for(let i=0;i<(t==='ruzgar'?3:8);i++){x.rotate(Math.PI*2/(t==='ruzgar'?3:8));aP(x,'#5b6b8c',[[0,0],[-6,-34],[6,-34]]);}aE(x,'#33353d',0,0,7);x.restore();aL(x,'#5b6270',7,[[-38,0],[14,0]]);aR(x,14,-30,66,60,8,'#b8702e');aR(x,24,-20,46,40,4,'#e9c9a0');aT(x,'G',47,8,24,'#5a3a18');aT(x,'türbin',-46,58,15);aT(x,'jeneratör',47,58,15);}
  else{aL(x,'#5b6270',5,[[-110,0],[14,0]]);aR(x,14,-26,66,52,8,'#3f7f6a');aT(x,'çevirici',47,58,15);}
  aL(x,'#33353d',4,[[80,0],[130,0]]);aL(x,'#5b6270',5,[[150,60],[150,-60]]);aL(x,'#5b6270',4,[[126,-40],[174,-40]]);aL(x,'#33353d',3,[[130,0],[130,-38]]);aL(x,'#33353d',2.5,[[170,-40],[214,-30]]);aT(x,'şebeke',160,78,15);};
/* transformer: number of turns on both sides */
ACT.eltrafo=(x,a)=>{const n=a.n1??4,m=a.n2??10;aR(x,-78,-66,156,132,6,'#8a8f96');aR(x,-44,-34,88,68,2,a.ic||'#f7f2ea');const b=(X,k,c)=>{for(let i=0;i<k;i++){const y=-30+i*(60/Math.max(1,k-1));aL(x,c,Math.min(5,44/k),[[X-22,y],[X+22,y+3]]);}};b(-61,n,'#d98a42');b(61,m,'#c8553d');aL(x,'#5b6270',4,[[-140,-30],[-83,-30]]);aL(x,'#5b6270',4,[[-140,33],[-83,33]]);aL(x,'#5b6270',4,[[83,-30],[140,-30]]);aL(x,'#5b6270',4,[[83,33],[140,33]]);aT(x,a.t1||'',-150,8,17,'#33353d','center');aT(x,a.t2||'',152,8,17,'#33353d','center');};
/* pylons with current dots; a.w line thickness shows the current */
ACT.elhat=(x,a)=>{const T=a.T||0,w=a.w||3;[-150,0,150].forEach(X=>{aL(x,'#6b727c',4,[[X-20,70],[X,-60],[X+20,70]]);aL(x,'#6b727c',3,[[X-13,24],[X+13,24]]);aL(x,'#6b727c',4,[[X-34,-40],[X+34,-40]]);});for(const d of[-34,34]){x.strokeStyle=a.c||'#33353d';x.lineWidth=w;x.beginPath();x.moveTo(-150+d,-38);x.quadraticCurveTo(-75+d,-14,d,-38);x.quadraticCurveTo(75+d,-14,150+d,-38);x.stroke();}if(a.isi)for(let i=0;i<6;i++){const X=-120+i*48;aL(x,'#d9604a',3,[[X,-44],[X+5,-54+Math.sin(T*3+i)*3],[X-3,-64],[X+3,-74]]);}if(a.t)aT(x,a.t,0,98,17);};
ACT.elpil=(x,a)=>{const h=a.h||80,w=a.w||40,c=a.c||'#d4a017';aR(x,-w*0.18,-h/2-7,w*0.36,9,2,'#8a8f96');aR(x,-w/2,-h/2,w,h,6,'#33353d');aR(x,-w/2,-h/2,w,h*0.28,6,c);if(a.dol!==undefined)aR(x,-w/2+6,h/2-6-(h*0.6)*a.dol,w-12,(h*0.6)*a.dol,3,'#5fb36a');if(a.d)aT(x,a.d,0,8,16,'#fff');if(a.t)aT(x,a.t,0,h/2+20,16);};
/* nail wound with wire, battery below; a.on, a.n clips held, a.sar turns */
ACT.elvida=(x,a)=>{const on=a.on??0,n=a.sar??12,k=a.n??0;aP(x,'#8a8f96',[[-116,-7],[92,-7],[116,0],[92,7],[-116,7]]);aR(x,-128,-15,13,30,3,'#8a8f96');for(let i=0;i<n;i++){const X=-86+i*(160/Math.max(12,n));aL(x,'#d98a42',5,[[X,-13],[X+5,13]]);}
  aL(x,'#d98a42',4,[[-86,-12],[-104,60],[-40,60]]);aL(x,'#d98a42',4,[[-86+n*(160/Math.max(12,n)),12],[90,60],[on?34:58,60]]);aR(x,-40,44,66,32,5,'#33353d');aR(x,8,44,18,32,4,'#d4a017');aR(x,26,53,7,14,2,'#8a8f96');if(on)for(let i=0;i<3;i++){x.strokeStyle='rgba(63,127,181,.5)';x.lineWidth=2.5;x.beginPath();x.ellipse(0,0,130+i*16,34+i*16,0,-0.7,0.7);x.stroke();}
  for(let i=0;i<6;i++){const tut=i<k&&on,X=tut?112+(i%2)*10:140+i*9,Y=tut?18+i*15:84;x.strokeStyle='#5b6b8c';x.lineWidth=2.5;x.beginPath();x.ellipse(X,Y,4,9,tut?0.2:1.4,0,7);x.stroke();}if(a.t)aT(x,a.t,0,-34,17);};
/* cable end on, a.v cores '#hex:name|…' */
ACT.elkablo=(x,a)=>{const L=String(a.v).split('|').map(q=>q.split(':')),n=L.length,g=a.ara||104,k=a.kal||12;L.forEach(([c,t,d],i)=>{const X=(i-(n-1)/2)*g;aR(x,X-k-5,-70,2*k+10,104,k,c);if(c.toLowerCase()==='#e8c63a')for(let j=0;j<5;j++)aP(x,'#3f9a4a',[[X-k-5,-54+j*20],[X+k+5,-64+j*20],[X+k+5,-54+j*20],[X-k-5,-44+j*20]]);aR(x,X-k,34,2*k,26,3,'#c98a4a');if(t)aT(x,t,X,82,16);if(d)aT(x,d,X,102,14,'#4a463e');});};
/* voltage against time */
ACT.eldalga=(x,a)=>{const T=a.T||0;aL(x,'#8a8172',2,[[-150,0],[150,0]]);aL(x,'#8a8172',2,[[-150,-60],[-150,60]]);if(a.tip==='dc')aL(x,a.c||'#c8553d',5,[[-150,-36],[150,-36]]);else aL(x,a.c||'#2f76a8',5,Array.from({length:61},(_,i)=>[-150+i*5,-Math.max(-1,Math.min(1,Math.sin(i/60*Math.PI*2*(a.n||2.5)+T*2)*(a.kes||1)))*46]));if(a.t)aT(x,a.t,0,86,18);};
/* transistor as a tap: a small stream opens the big one; a.on */
ACT.eltran=(x,a)=>{const on=a.on??0,T=a.T||0;aL(x,'#3f7fb5',22,[[-150,-20],[-20,-20]]);aL(x,on?'#3f7fb5':'#cfd6dc',22,[[20,-20],[150,-20]]);aR(x,-22,-46,44,52,6,'#33353d');if(on)aL(x,'#3f7fb5',22,[[-22,-20],[22,-20]]);else aR(x,-7,-40,14,40,2,'#c8372d');aL(x,on?'#d98a42':'#d8cdb8',6,[[0,66],[0,8]]);if(on){for(let i=0;i<5;i++)aE(x,'#bfe0f2',-140+((T*70+i*60)%290),-20,4);}aT(x,'büyük akım',-88,-46,15);aT(x,on?'geçiyor':'kapalı',88,-46,15);aT(x,'küçük akım',0,88,15);};
