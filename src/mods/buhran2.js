/* ── Great Depression, second half ──
     bhhalka   one person cuts 100, the next cuts a share of what they lost…: s.tur [{b, pay 0–1, is:'tahmin' (guess the total) | 'destek' (smallest support that keeps the total ≤ hedef), hedef, ex}]
     bhyonet   steer a country 1930–36 with interest, budget and gold: s.ex
     bhgumruk  eight years of tariffs against a neighbour who copies you: s.hedef, s.ex
     bhsepet   price index: tap the goods into the till, then say how much prices changed: s.tur [{b, y0, y1, mal [[name, count, p0, p1]], bi unit, ex}]
   actors: bhzincir (falling chain of people), bhkule (stacked trade ring)                                   */
/*BH2CORE*/
const hkTop=(pay,des)=>100/(1-pay*(1-(des||0)));
const hkEn=q=>{for(let d=0;d<=100;d+=5)if(hkTop(q.pay,d/100)<=q.hedef+0.01)return d;return null;};
const BYSOK=[6,6,5,2,0,-1,-1],BYGER=[9,16,23,25,22,20,17];
const byYeni=()=>({y:0,u:4,borc:20,kasa:60,altin:1,fz:3,L:[]});
/* c {f:-1 cut rate|0|1 raise, b:-1 cut budget|0|1 spend, a:1 keep gold|0 leave}; returns note */
function byAdim(D,c){let n='',d=BYSOK[D.y];if(D.altin&&!c.a){D.altin=0;n='Altını bıraktın: para ucuzladı, dışarıya satış canlandı.';}if(D.altin){d+=1.5;D.kasa-=12;if(c.f<0)D.kasa-=22;if(c.f>0)D.kasa+=20;if(D.kasa<=0){D.altin=0;d+=3;n='Kasadaki altın bitti: panikle bırakmak zorunda kaldın.';}}
  if(c.f<0){if(D.fz>0)d+=D.altin?-1:-3;else n=n||'Faiz zaten sıfıra yakın: indirecek yer kalmadı.';D.fz=Math.max(0,D.fz-1);}else if(c.f>0){d+=3;D.fz++;}d+=c.b>0?-3:c.b<0?3:0;D.borc+=c.b>0?12:c.b<0?-5:2;D.u=Math.max(3,Math.min(40,D.u+d));D.L.push(D.u);D.y++;return n;}
const bySon=D=>D.borc>95?'borc':D.y>=7?(D.u<=10?'tamam':'issiz'):'';
const ggKaz=(a,b)=>{const v=10*(1-(a+b)/160);return v*(1+a/60-b/60);};
function ggOyna(f){let b=20,s=0;const A=[];for(let i=0;i<8;i++){const a=f(i,A);s+=ggKaz(a,b);A.push(a);b=a;}return s;}
const spYuz=q=>{const a=q.mal.reduce((t,m)=>t+m[1]*m[2],0),b=q.mal.reduce((t,m)=>t+m[1]*m[3],0);return[a,b,(b/a-1)*100];};
/*BH2CORE-END*/
const bhSay=(v,k)=>v.toLocaleString('tr-TR',{minimumFractionDigits:k||0,maximumFractionDigits:k||0});

R.bhhalka=s=>gkTurlu(s,(t,i,o)=>{let v=t.is==='tahmin'?150:0,tries=0,bit=false,go=-1;const kim=['terzi','fırıncı','kasap','çiftçi','demirci','berber','sütçü','bakkal'];
  stage.innerHTML=gkBas(s,t,i)+nkCiz(220,'Kesinti kişiden kişiye geçiyor')+(t.is==='tahmin'?ttKay('hkv','Kasabada toplam kaç dolar buharlaşır?',100,800,25,v,k=>`${k} $`):ttKay('hkv','Devlet, kaybın ne kadarını karşılasın?',0,100,5,v,k=>`%${k}`)+nkKutu([['hk1','Toplam kayıp'],['hk2','Sınır']]));
  const yz=()=>{if(t.is!=='tahmin'){const q=hkTop(t.pay,v/100);nkYaz('hk1',bhSay(q)+' $',q<=t.hedef+0.01?'iyi':'kotu');nkYaz('hk2',t.hedef+' $');}};
  ttOn('hkv',k=>{if(bit)return;v=k;$('hkvo').textContent=t.is==='tahmin'?`${k} $`:`%${k}`;yz();});
  const kur=()=>bar({main:{l:t.is==='tahmin'?'Tahminim bu':'Bu kadar yeter',on:()=>{if(bit)return;tries++;const top=hkTop(t.pay);if(t.is==='tahmin'){go=0;if(Math.abs(v-top)<=top*0.13){bit=true;return o.bitti(t,tries,`${bhSay(top)} dolar`);}return nkYanlis(tries,v<top?'Daha çok':'Daha az',tries>1?`Topla: 100 + ${bhSay(100*t.pay)} + ${bhSay(100*t.pay**2)} + ${bhSay(100*t.pay**3)} + … gittikçe küçülür ama **bitmez**.`:`Terzi 100 kaybetti, ${bhSay(100*t.pay)} kıstı. Fırıncı ${bhSay(100*t.pay)} kaybetti, ${bhSay(100*t.pay**2)} kıstı… Zinciri çizimde izle, topla.`,kur);}
    const en=hkEn(t);if(v===en){bit=true;return o.bitti(t,tries,`%${en} yeterli`);}nkYanlis(tries,v<en?'Zincir hâlâ uzun':'Gereğinden pahalı',v<en?'Toplam kayıp sınırın üstünde. Desteği artır.':'Sınırın altındasın ama **daha azı** da yeter. Bütçe sınırsız değil.',kur);}}});
  nkDongu((dt,x,T)=>{if(go>=0)go=Math.min(9,go+dt*2.2);const p=t.pay*(1-(t.is==='tahmin'?0:v/100)),n=8;aL(x,'#8a8172',2,[[20,170],[460,170]]);for(let k=0;k<n;k++){const h=100*Math.pow(p,k),X=48+k*55,g=t.is==='tahmin'?(k===0?1:Math.max(0,Math.min(1,go-k+1))):1;aR(x,X-19,170-h*1.25*g,38,h*1.25*g,3,k?'#d9906a':'#b5483a');if(g>0.5)aT(x,bhSay(h),X,164-h*1.25*g,14,'#33353d');aT(x,kim[k],X,190,12.5,'#4a463e');}aT(x,'… ve sonrakiler',420,212,14,'#6b645c');aT(x,'gelir kaybı, dolar',70,16,14,'#6b645c');});
  yz();kur();s._coz=()=>{if(!bit){v=t.is==='tahmin'?hkTop(t.pay):hkEn(t);tries++;bit=true;o.bitti(t,tries,'Çözüldü');}};});

R.bhyonet=s=>{let D=byYeni(),c={f:0,b:0,a:1},tries=1,bit=false,not='';
  const ciz=()=>{const B=(k,L)=>`<div class="dfb">${L.map(([v,n])=>`<button class="toggle" data-k="${k}" data-v="${v}" aria-pressed="${c[k]===v}"${k==='a'&&!D.altin&&v?' disabled':''}>${n}</button>`).join('')}</div>`;
    stage.innerHTML=ktBasla(s)+nkCiz(176,'İşsizlik: sen ve gerçek Amerika')+'<div class="nk4">'+nkKutu([['by1','İşsizlik'],['by2','Borç'],['by3','Altın kasası'],['by4','Yıl']])+`</div><div class="sog"><small>Faiz</small>${B('f',[[-1,'indir'],[0,'aynı'],[1,'yükselt']])}<small>Devlet bütçesi</small>${B('b',[[-1,'kıs'],[0,'aynı'],[1,'harca']])}<small>Altın</small>${B('a',[[1,'tut'],[0,'bırak']])}</div>`+(not?`<p class="elf">${esc(not)}</p>`:'');
    stage.querySelectorAll('.sog button').forEach(b=>b.onclick=()=>{if(bit)return;c[b.dataset.k]=+b.dataset.v;b.parentNode.querySelectorAll('button').forEach(q=>q.setAttribute('aria-pressed',q===b));});
    nkYaz('by1','%'+bhSay(D.u,0),D.u<=10?'iyi':D.u>18?'kotu':'');nkYaz('by2',String(D.borc),D.borc>80?'kotu':'');nkYaz('by3',D.altin?String(Math.max(0,D.kasa)):'bağ yok',D.altin&&D.kasa<25?'kotu':'');nkYaz('by4',String(1930+Math.min(6,D.y)));
    nkDongu((dt,x)=>{const X=k=>60+k*62,Y=u=>150-u*3.4;for(const u of[0,10,20,30]){aL(x,u===10?'#2f9a3a':'#e4dccd',u===10?2:1,[[60,Y(u)],[440,Y(u)]]);aT(x,'%'+u,52,Y(u)+5,13,'#6b645c','right');}for(let k=0;k<7;k++)aT(x,String(1930+k),X(k),168,13,'#4a463e');aL(x,'#a59a88',3,BYGER.map((u,k)=>[X(k),Y(u)]));aT(x,'gerçek ABD',X(3),Y(25)-9,13,'#7a705f');if(D.L.length)aL(x,'#b5483a',4,D.L.map((u,k)=>[X(k),Y(u)]));D.L.forEach((u,k)=>aE(x,'#b5483a',X(k),Y(u),5));});};
  const kur=()=>bar({main:{l:`${1930+D.y} yılını yaşa`,on:gec}});const bas=()=>{D=byYeni();c={f:0,b:0,a:1};not='';ciz();kur();};
  const gec=()=>{if(bit)return;not=byAdim(D,c);if(!D.altin)c.a=0;const r=bySon(D);ciz();if(r==='tamam'){bit=true;return nkPuan(s,true,tries,`1936: işsizlik %${bhSay(D.u)}`);}if(r)return nkYanlis(tries++,r==='borc'?'Kimse borç vermiyor':`1936: işsizlik %${bhSay(D.u)}`,r==='borc'?'Her yıl harcadın, borç dağ oldu. Harcamayı **en kötü yıllara** sakla, para politikasını da kullan.':'Altına bağlıyken faizi indirmek işe yaramaz, kasa boşalır. **Erken** bırakan ülke önce toparlandı.',bas);kur();};
  bas();s._auto=()=>{if(!bit){bit=true;nkPuan(s,true,1,'Çözüldü');}};};

R.bhgumruk=s=>{let A=[],B=[20],top=0,ko=0,tries=1,bit=false;const ad={0:'açık',20:'orta',40:'duvar'};
  const ciz=()=>{const n=A.length;stage.innerHTML=ktBasla(s)+nkCiz(200,'Sekiz yılın gümrükleri ve kazancın')+nkKutu([['gg1','Yıl'],['gg2','Komşunun bu yılki vergisi'],['gg3','Kazancın']]);nkYaz('gg1',`${Math.min(8,n+1)} / 8`);nkYaz('gg2',n<8?`%${B[n]}`:'–',B[n]===40?'kotu':B[n]===0?'iyi':'');nkYaz('gg3',bhSay(top,0)+' / '+s.hedef);
    nkDongu((dt,x)=>{for(let k=0;k<8;k++){const X=34+k*54;aR(x,X-22,20,44,150,4,'#f1eadc');if(k<n){aR(x,X-18,168-A[k]*1.3,16,A[k]*1.3+2,2,'#b5483a');aR(x,X+2,168-B[k]*1.3,16,B[k]*1.3+2,2,'#5b6b8c');const g=ggKaz(A[k],B[k]);aT(x,'+'+bhSay(g,0),X,38,15,g>=9?'#1f5f2e':g<6?'#a3231b':'#4a463e');}aT(x,String(1930+k).slice(2),X,188,13,'#6b645c');}aR(x,330,2,12,12,2,'#b5483a');aT(x,'sen',346,13,13,'#33353d','left');aR(x,384,2,12,12,2,'#5b6b8c');aT(x,'komşu',400,13,13,'#33353d','left');});};
  const kur=()=>{const n=A.length;const d=document.createElement('div');d.className='dfb';d.innerHTML=[0,20,40].map(v=>`<button class="toggle" data-v="${v}">%${v} <small>&nbsp;${ad[v]}</small></button>`).join('');stage.appendChild(d);d.querySelectorAll('button').forEach(b=>b.onclick=()=>sec(+b.dataset.v));bar({main:{l:'Gümrük vergini seç',dis:true,on:()=>{}}});};
  const sec=v=>{if(bit||A.length>=8)return;top+=ggKaz(v,B[A.length]);A.push(v);B.push(v);ciz();if(A.length<8)return kur();if(top>=s.hedef){bit=true;return nkPuan(s,true,tries,`Toplam kazanç ${bhSay(top)}`);}nkYanlis(tries++,`Toplam ${bhSay(top)}, hedef ${s.hedef}`,'Komşu her yıl **senin geçen yılki** vergini koyuyor. Duvar bir yıl kazandırır, sonra ikinizi de kapatır.',bas);};
  const bas=()=>{A=[];B=[20];top=0;ciz();kur();};bas();s._auto=()=>{if(!bit){bit=true;nkPuan(s,true,1,'Çözüldü');}};};

R.bhsepet=s=>gkTurlu(s,(t,i,o)=>{const K=new Set();let v=0,tries=0,bit=false;const [a,b,y]=spYuz(t),bi=t.bi||'$';
  stage.innerHTML=gkBas(s,t,i)+`<div class="spm">${t.mal.map((m,k)=>`<button data-k="${k}"><b>${esc(m[0])}</b><small>${m[1]} × ${bhSay(m[2],m[2]%1?2:0)} → ${bhSay(m[3],m[3]%1?2:0)} ${bi}</small></button>`).join('')}</div>`+nkKutu([['sp1',t.y0],['sp2',t.y1]])+ttKay('spv','Fiyatlar ne kadar değişti?',-60,120,1,0,k=>(k>0?'+':'')+k+'%');
  const yz=()=>{let p=0,q=0;K.forEach(k=>{p+=t.mal[k][1]*t.mal[k][2];q+=t.mal[k][1]*t.mal[k][3];});nkYaz('sp1',bhSay(p,p%1?1:0)+' '+bi);nkYaz('sp2',bhSay(q,q%1?1:0)+' '+bi);};
  const kur=()=>bar({main:{l:K.size<t.mal.length?'Malları kasaya at':'Değişim bu',dis:K.size<t.mal.length,on:()=>{if(bit)return;tries++;if(Math.abs(v-y)<=3){bit=true;return o.bitti(t,tries,`%${bhSay(y)}`);}nkYanlis(tries,'Bir daha böl',`Yeni toplam ÷ eski toplam: ${bhSay(b,b%1?1:0)} ÷ ${bhSay(a,a%1?1:0)}. Birden küçükse fiyatlar **düşmüş**, büyükse artmış.`,kur);}}});
  stage.querySelectorAll('.spm button').forEach(q=>q.onclick=()=>{if(bit)return;K.add(+q.dataset.k);q.classList.add('on');ding(1);yz();kur();});ttOn('spv',k=>{if(bit)return;v=k;$('spvo').textContent=(k>0?'+':'')+k+'%';});
  yz();kur();s._coz=()=>{if(!bit){bit=true;tries++;o.bitti(t,tries,`%${bhSay(y)}`);}};});

/* ── actors ── */
/* a chain of people, each smaller payment than the last; a.n people */
ACT.bhzincir=(x,a)=>{const L=String(a.kim||'').split('|'),n=L.length,g=a.g||92,u=((a.T||0)*0.5)%n;L.forEach((q,i)=>{const X=(i-(n-1)/2)*g;x.save();x.translate(X,70);x.scale(0.62,0.62);ACT.kisi(x,{c:['#6b7f9a','#8a7a5a','#a8604a','#5f7a5a','#5b4a6a'][i%5],T:a.T,yuz:i&&i<=u?'uzgun':''});x.restore();aT(x,q,X,92,14,'#33353d');if(i<n-1){aL(x,'#b8ae9c',3,[[X+24,20],[X+g-24,20]]);aP(x,'#b8ae9c',[[X+g-22,20],[X+g-32,14],[X+g-32,26]]);if(Math.floor(u)===i){const f=u%1;aE(x,'#d4a017',X+24+(g-48)*f,20,11*Math.pow(0.86,i));aT(x,'$',X+24+(g-48)*f,25,13*Math.pow(0.86,i),'#4a3a10');}}});};
/* world trade shrinking year by year, a.v 'year:value|…' */
ACT.bhkule=(x,a)=>{const L=String(a.v).split('|').map(q=>q.split(':')),n=L.length,m=Math.max(...L.map(q=>+q[1])),W=400/n;L.forEach(([y,v],i)=>{const X=-200+W*(i+0.5),h=+v/m*170;aR(x,X-W*0.34,80-h,W*0.68,h,3,i===n-1?'#b5483a':'#8a9aba');aT(x,v,X,72-h,15,'#33353d');aT(x,y,X,100,15,'#4a463e');});};
