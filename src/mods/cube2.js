/* ── Rubik cube, second part: a cube you turn with a finger, real scrambles and a coach ──
     kpcoz    solve from a state to s.hedef. State: s.kur (moves on a solved cube) or s.tohum (a real 22-move scramble) with
              s.asama = level already reached (KPAD index; the solver plays up to there). s.koc:0 no coach, s.cip algorithm
              chips, s.sure:1 shows the time. s.serbest:1 begins with entering the colours of one's own cube
     kpkarar  recognise a case: s.tur [{kur|tohum+asama, q, o:[[label, moves, reaction]…]}], first option right; the chosen
              moves are played on the cube
     kpev     find the home of a piece: s.tur [{tohum, p:'WG'}]
   stage actor kup: n moves on a solved cube (sf = JSON state as in kpKur), oy moves played in a loop, hl pieces 'WG YGO',
   yaw, pit, w size, harf:1 letters, gri merkez|kenar|kose|ust|arti|alt = grey out everything else                     */
/*KPCORE*/
const KPAD=['Papatya','Beyaz artı','Alt katman','Orta katman','Sarı artı','Sarı kenarlar','Köşe yerleri','Köşe yönleri'];
const KPH=['papatya','cross','f1','f2','ycross','yedges','ycornpos','solved'];
const kpKop=S=>S.map(t=>({p:[...t.p],n:[...t.n],c:t.c}));
const kpUyg=(S,m)=>rkDo(kpKop(S),m);
/* a repeatable scramble from a number: 22 moves, no wasted turns */
function kpKar(t){let a=(t*2654435761)>>>0;const R=()=>{a=(Math.imul(a,1664525)+1013904223)>>>0;return a/4294967296;};for(let i=0;i<5;i++)R();
  const F='RLUDFB',K={R:0,L:0,U:1,D:1,F:2,B:2},o=[];let s1='',s2='';
  while(o.length<22){const f=F[Math.floor(R()*6)];if(f===s1||(f===s2&&K[f]===K[s1]))continue;s2=s1;s1=f;o.push(f+['',"'",'2'][Math.floor(R()*3)]);}return o.join(' ');}
function kpPar(S){const m={};for(const t of S){const k=rkK(t.p);(m[k]=m[k]||[]).push(t);}return Object.values(m);}
const kpAd=a=>a.map(t=>t.c).sort().join('');
const kpNorm=s=>s.split('').sort().join('');
function kpMer(S){const c={};for(const t of S)if(t.p.filter(v=>v).length===1)c[t.c]=t.n;return c;}
const kpEs=(a,b)=>a[0]===b[0]&&a[1]===b[1]&&a[2]===b[2];
const kpTam=(a,M)=>a.every(t=>kpEs(t.n,M[t.c]));
/* white edge fine for now: in the daisy (white up) or already home */
const kpIyi=(a,M)=>a.find(t=>t.c==='W').n[1]===1||kpTam(a,M);
function kpHedef(S,g){if(g!=='papatya')return rkGoal(S,g);const M=kpMer(S);return kpPar(S).filter(a=>a.length===2&&a.some(t=>t.c==='W')).every(a=>kpIyi(a,M));}
const KPY=['','y','y2',"y'"],KPU=['','U','U2',"U'"];
/* how many stages are done; from the yellow edges on the top layer may be turned */
function kpSev(S){for(let i=KPH.length-1;i>=0;i--){const g=KPH[i];if(i>=5){for(const u of KPU)if(kpHedef(kpUyg(S,u),g))return i+1;}else if(kpHedef(S,g))return i+1;}return 0;}
const kpBir=(...a)=>a.filter(Boolean).join(' ');
const kpBey=a=>a.some(t=>t.c==='W'),kpSar=a=>a.some(t=>t.c==='Y');
function kpPapat(S){let en=null;
  for(const y of KPY){const Q=kpUyg(S,y),M=kpMer(Q),E=kpPar(Q).filter(a=>a.length===2&&kpBey(a)),say=X=>X.filter(a=>kpIyi(a,M)).length,n0=say(E);
    const ara=(X,d,son,yol)=>{if(d===0)return say(X)>n0?yol:null;for(const f of ['F','R','U']){if(f===son)continue;for(const q of ['',"'",'2']){const Z=X.map(kpKop);Z.forEach(z=>rkDo(z,f+q));const r=ara(Z,d-1,f,[...yol,f+q]);if(r)return r;}}return null;};
    for(let d=1;d<=(en?en.n-1:6);d++){const r=ara(E,d,'',[]);if(r){en={n:d,h:kpBir(y,r.join(' ')),r};break;}}}
  if(!en)return null;
  const Q=kpUyg(S,en.h),M=kpMer(Q),M0=kpMer(S),hz=kpPar(S).filter(a=>a.length===2&&kpBey(a)&&!kpIyi(a,M0)).map(kpAd),yeni=kpPar(Q).find(a=>hz.includes(kpAd(a))&&kpIyi(a,M));
  return {no:0,ad:'Papatya',hl:[kpAd(yeni)],hamle:en.h,neden:en.r.length===1?en.r[0][1]==='2'?'Bu kenarın beyazı aşağı bakıyor: bulunduğu yüzü **iki kez** çevir, beyaz yukarı bakarak çıkar.':'Bu beyaz kenar tek hamle uzakta: beyazın **olmadığı** yüzü çevir, beyaz yukarı bakarak sarının yanına çıkar.':en.r[0][0]==='U'?'Önce **U** ile üstte boş yer aç ki çıkmış beyazlar bozulmasın. Sonra kenarı yukarı çıkar.':'Bu kenarın beyazı ters yöne bakıyor. Önce orta katmana al, oradan beyazı yukarı bakacak biçimde çıkar.'};}
const KPA={kose:"R U R' U'",sag:"U R U' R' U' F' U F",sol:"U' L' U L U F U' F'",arti:"F R U R' U' F'",kenar:"R U R' U R U2 R' U",yer:"U R U' L' U R' U' L",yon:"R' D' R D"};
/* sum of the centre directions of a piece's colours = the place where it belongs */
const kpEvi=(a,M)=>[0,1,2].map(i=>a.reduce((s,t)=>s+M[t.c][i],0));
const kpYer=(X,p)=>kpPar(X).find(b=>kpEs(b[0].p,p));
/* corner twisting also works in the middle of the stage, when the bottom looks broken */
function kpYon(S,ilk){const iyi=a=>a.some(t=>t.c==='Y'&&t.n[1]===1),k=X=>kpYer(X,[1,1,1]);
  for(const u of KPU){let X=kpUyg(S,u);if(iyi(k(X)))continue;let n=0;const ad=kpAd(k(X));while(n<6&&!iyi(k(X))){X=kpUyg(X,KPA.yon);n++;}
    return {no:7,ad:'Köşe yönleri',hl:[ad],hamle:kpBir(u,...Array(n).fill(KPA.yon)),neden:`${u?'Küpü döndürme; yalnız **U** ile sıradaki dönük köşeyi sağ öne al. ':'Sağ öndeki köşenin sarısı yukarı bakmıyor. '}**R’ D’ R D**, sarı yukarı bakana kadar: burada ${n} kez.${ilk?' Alt katman bozulacak, sonunda düzelir.':''}`};}
  const u=KPU.find(q=>kpHedef(kpUyg(S,q),'solved'));return u?{no:7,ad:'Köşe yönleri',hl:[],hamle:u,neden:'Bütün sarılar yukarıda. Üst katmanı hizala, bitti.'}:null;}
/* the next piece of advice from a stable state: {no, ad, hl, hamle, neden} */
function kpSira(S){const L=kpSev(S);if(L===0)return kpPapat(S);
  if(L===1){for(const u of KPU)for(const y of KPY){const Q=kpUyg(S,kpBir(u,y)),m=kpMer(Q),a=kpYer(Q,[0,1,1]);
      if(kpBey(a)&&a.some(t=>t.c==='W'&&t.n[1]===1)&&a.some(t=>t.c!=='W'&&kpEs(t.n,m[t.c])))return {no:1,ad:'Beyaz artı',hl:[kpAd(a)],hamle:kpBir(u,y,'F2'),neden:(u?'**U** ile üstü çevir: kenarın yan rengi kendi merkezinin üstüne gelsin. ':'Kenarın yan rengi merkeziyle aynı. ')+(y?'Küpü döndürüp o yüzü öne al. ':'')+'**F2** beyazı aşağı indirir.'};}
    return null;}
  if(L===2){let en=null;
    for(const y of KPY)for(const u of KPU){const Q=kpUyg(S,kpBir(y,u)),m=kpMer(Q),a=kpYer(Q,[1,1,1]);if(!kpBey(a))continue;const h=kpEvi(a,m);if(h[0]!==1||h[2]!==1)continue;
      const n=(y?1:0)+(u?1:0);if(en&&n>=en.n)continue;let k=0,X=Q;while(k<6&&!kpTam(kpPar(X).find(b=>kpAd(b)===kpAd(a)),m)){X=kpUyg(X,KPA.kose);k++;}en={n,a,k,h:kpBir(y,u,...Array(k).fill(KPA.kose)),on:!!(y||u)};}
    if(en)return {no:2,ad:'Alt katman',hl:[kpAd(en.a)],hamle:en.h,neden:(en.on?'Köşenin beyaz dışındaki iki rengine bak ve onu o iki merkezin arasına, **sağ öne** getir. ':'Köşe, yuvasının tam üstünde. ')+`Sonra **R U R’ U’**, köşe oturana kadar: burada ${en.k} kez.`};
    for(const y of KPY){const Q=kpUyg(S,y),a=kpYer(Q,[1,-1,1]);if(kpBey(a)&&!kpTam(a,kpMer(Q)))return {no:2,ad:'Alt katman',hl:[kpAd(a)],hamle:kpBir(y,KPA.kose),neden:'Üstte beyaz köşe kalmadı; bu köşe altta ama yanlış oturmuş. **R U R’ U’** ile bir kez üste çıkar, sonra yeniden yerleştir.'};}
    return null;}
  if(L===3){let en=null;
    for(const y of KPY)for(const u of KPU){const Q=kpUyg(S,kpBir(y,u)),m=kpMer(Q),a=kpYer(Q,[0,1,1]);if(kpSar(a))continue;const o=a.find(t=>t.n[2]===1),t=a.find(q=>q.n[1]===1);if(m[o.c][2]!==1)continue;
      const n=(y?1:0)+(u?1:0),sg=m[t.c][0]===1;if(!en||n<en.n)en={n,a,sg,h:kpBir(y,u,sg?KPA.sag:KPA.sol),on:!!(y||u)};}
    if(en)return {no:3,ad:'Orta katman',hl:[kpAd(en.a)],hamle:en.h,neden:(en.on?'Kenarın yan rengini kendi merkeziyle eşle ve öne al: ters bir T çıkar. ':'Yan renk eşleşmiş. ')+`Üst rengi **${en.sg?'sağdaki':'soldaki'}** merkezle aynı, o yöne girecek.`};
    for(const y of KPY){const Q=kpUyg(S,y),a=kpYer(Q,[1,0,1]);if(!kpTam(a,kpMer(Q)))return {no:3,ad:'Orta katman',hl:[kpAd(a)],hamle:kpBir(y,KPA.sag),neden:'Üstteki kenarların hepsinde sarı var; aradığın kenar ortada yanlış oturmuş. Sağa giden diziyi bir kez yap, üste çıksın.'};}
    return null;}
  if(L===4){const ust=X=>kpPar(X).filter(b=>b.length===2&&b.some(t=>t.c==='Y'&&t.n[1]===1)).map(b=>b[0].p),Z=ust(S);
    if(Z.length<2)return {no:4,ad:'Sarı artı',hl:[],hamle:KPA.arti,neden:'Yalnız orta sarı: **nokta**. Tutuş fark etmez, bir kez yap; şekil değişir.'};
    const cz=Z[0][0]===-Z[1][0]&&Z[0][2]===-Z[1][2];
    for(const u of KPU){const q=ust(kpUyg(S,u));if(cz?q.every(p=>p[2]===0):q.some(p=>p[2]===-1)&&q.some(p=>p[0]===-1))return {no:4,ad:'Sarı artı',hl:[],hamle:kpBir(u,KPA.arti),neden:cz?`**Çizgi**. ${u?'Önce **U** ile yatay yap: soldan sağa uzansın. ':'Yatay duruyor. '}Bir kez yetecek.`:`**L** şekli. ${u?'Önce **U** ile kollarını arkaya ve sola getir. ':'Kolları arkada ve solda. '}Bir kez yap, çizgi olur.`};}
    return null;}
  if(L===5){const es=X=>{const m=kpMer(X);return kpPar(X).filter(b=>b.length===2&&kpSar(b)&&kpTam(b,m)).map(b=>b[0].p);};
    for(const u of KPU)for(const y of KPY){const q=es(kpUyg(S,kpBir(u,y)));if(q.length===2&&q.some(p=>p[2]===-1)&&q.some(p=>p[0]===1))return {no:5,ad:'Sarı kenarlar',hl:[],hamle:kpBir(u,y,KPA.kenar),neden:`${u?'**U** ile çevir, iki kenar merkezine uysun. ':'İki kenar merkezine uyuyor. '}${y?'Küpü döndür: uyanlar **arkada ve sağda** dursun. ':'Uyanlar arkada ve sağda. '}Dizi öteki ikisini değiştirir.`};}
    for(const u of KPU)if(es(kpUyg(S,u)).length===2)return {no:5,ad:'Sarı kenarlar',hl:[],hamle:kpBir(u,KPA.kenar),neden:'Uyan iki kenar **karşılıklı**. Diziyi bir kez yap; sonra uyanlar yan yana gelecek.'};
    return null;}
  if(L===6){const hz=KPU.find(u=>kpHedef(kpUyg(S,u),'yedges'));if(hz)return {no:6,ad:'Köşe yerleri',hl:[],hamle:hz,neden:'Önce üst katmanı hizala: kenarlar merkezlerine uysun.'};
    for(const y of KPY){const Q=kpUyg(S,y),a=kpYer(Q,[1,1,1]);if(kpEs(kpEvi(a,kpMer(Q)),[1,1,1]))return {no:6,ad:'Köşe yerleri',hl:[kpAd(a)],hamle:kpBir(y,KPA.yer),neden:`İşaretli köşe **doğru yerde**: üç rengi de çevresindeki merkezlerde var. ${y?'Küpü döndürüp onu sağ öne al. ':''}Dizi öteki üçünün yerini değiştirir.`};}
    return {no:6,ad:'Köşe yerleri',hl:[],hamle:KPA.yer,neden:'Hiçbir köşe yerinde değil. Diziyi bir kez yap; sonra biri yerine oturur.'};}
  if(L===7)return kpYon(S,true);
  const u=KPU.find(q=>kpHedef(kpUyg(S,q),'solved'));return u?{no:7,ad:'Köşe yönleri',hl:[],hamle:u,neden:'Yalnız üst katman kaymış.'}:null;}
/* solve up to level kac: {plan, S}, or null when the state cannot be solved (taken apart and put back wrong) */
function kpCozum(S,kac){const o=[];let X=kpKop(S);
  for(let i=0;i<70;i++){const L=kpSev(X);if(L>=kac&&(L<5||kpHedef(X,KPH[L-1])))return {plan:o,S:X};
    if(L>=kac&&L<8){const u=KPU.find(q=>kpHedef(kpUyg(X,q),KPH[L-1]));o.push({no:L-1,ad:KPAD[L-1],hl:[],hamle:u,neden:'Üst katmanı hizala.'});X=kpUyg(X,u);continue;}
    let p=kpSira(X);if(!p||!p.hamle)return null;
    if(L===7){for(let g=0;g<9&&p&&p.hamle;g++){o.push(p);X=kpUyg(X,p.hamle);if(kpHedef(X,'solved'))return {plan:o,S:X};p=kpYon(X);}return null;}
    o.push(p);X=kpUyg(X,p.hamle);}
  return null;}
function kpKur(q){let S=rkNew();if(q.tohum!=null){S=rkDo(S,kpKar(q.tohum));if(q.asama){const r=kpCozum(S,q.asama);if(!r)return null;S=r.S;}}if(q.kur)rkDo(S,q.kur);return S;}
/*KPCORE-END*/
const kpHm=t=>rkParse(t).map(m=>m.t),kpTr=m=>m.replace("'",'’');
const KPD=9;
/* drawing: slight perspective from distance KPD, yaw and pitch in degrees; o.mv = {f, a} a layer at an angle; returns the sticker polygons for touching */
function kpCiz(x,S,X0,Y0,k,yaw,pit,o){o=o||{};const g=Math.PI/180,cy=Math.cos(yaw*g),sy=Math.sin(yaw*g),cp=Math.cos(pit*g),sp=Math.sin(pit*g),V=v=>{const a=v[0]*cy-v[2]*sy,b=v[0]*sy+v[2]*cy;return [a,v[1]*cp-b*sp,v[1]*sp+b*cp];};
  const u3=v=>Math.max(0,Math.min(0.34,0.1-0.16*v[1]+0.12*(v[0]>0?v[0]:0)));let ax=-1,ly=0,an=0;if(o.mv){[ax,ly]=RKM[o.mv.f];an=o.mv.a;}
  const ca=Math.cos(an),sa=Math.sin(an),D=(v,m)=>{if(!m)return v;const [p,q,r]=v;return ax===0?[p,q*ca-r*sa,q*sa+r*ca]:ax===1?[p*ca+r*sa,q,-p*sa+r*ca]:[p*ca-q*sa,p*sa+q*ca,r];};
  const cub={};for(const t of S){const id=rkK(t.p);(cub[id]=cub[id]||{p:t.p,s:[]}).s.push(t);}
  const eks=ax<0?0:V([0,1,2].map(i=>i===ax?1:0))[2];
  /* slabs along the turning axis go back to front, then the pieces inside a slab */
  const L=Object.values(cub).map(c=>{const m=ax>=0&&(!ly||c.p[ax]===ly),z=V(D(c.p,m))[2];return {c,m,z:ax>=0&&ly&&m?z+ly*(eks>0?1:-1)*20:z};}).sort((a,b)=>a.z-b.z),out=[];
  for(const {c,m} of L){const hl=o.hl&&o.hl.length&&o.hl.includes(kpAd(c.s));
    for(let i=0;i<3;i++)for(const s of [-1,1]){const n=[0,0,0];n[i]=s;{const N=V(D(n,m)),O=V(D(c.p.map((v,j)=>v+n[j]*0.5),m));if(N[2]*KPD-(N[0]*O[0]+N[1]*O[1]+N[2]*O[2])<=0.01)continue;}
      const u=[0,1,2].filter(j=>j!==i),kos=r=>[[-r,-r],[r,-r],[r,r],[-r,r]].map(([p,q])=>{const v=[...c.p];v[i]+=s*0.5;v[u[0]]+=p;v[u[1]]+=q;const w=V(D(v,m)),e=(KPD-0.6)/(KPD-w[2]);return [X0+w[0]*k*e,Y0-w[1]*k*e];});
      aP(x,'#18181c',kos(0.505));const st=c.s.find(t=>kpEs(t.n,n));if(!st)continue;const q=kos(0.43);aP(x,o.gri&&o.gri(st,c)?'#74757d':RKC[st.c],q);
      const gol=u3(V(D(n,m)));if(gol>0.01)aP(x,`rgba(0,0,30,${gol})`,q);if(hl){x.strokeStyle='#ff2fb3';x.lineWidth=Math.max(3,k*0.12);x.lineJoin='round';x.beginPath();kos(0.4).forEach(([a,b],j)=>x[j?'lineTo':'moveTo'](a,b));x.closePath();x.stroke();}
      if(o.harf&&c.s.length===1){const M=q.reduce((a,b)=>[a[0]+b[0]/4,a[1]+b[1]/4],[0,0]);aT(x,i===0?(s>0?'R':'L'):i===1?(s>0?'U':'D'):s>0?'F':'B',M[0],M[1]+k*0.24,k*0.68,'rgba(20,20,24,.72)');}
      out.push({q,p:[...c.p],n});}}
  return out;}
const kpAci=t=>{const m=rkParse(t)[0];return -Math.PI/2*RKM[m.f][2]*(m.q===3?-1:m.q);};
const KPOYN={},KPGRI={merkez:(t,c)=>c.s.length!==1,kenar:(t,c)=>c.s.length!==2,kose:(t,c)=>c.s.length!==3,ust:(t,c)=>!(t.c==='Y'&&t.n[1]===1&&c.s.length<3),arti:(t,c)=>!(c.s.length===1||(c.s.length===2&&c.s.some(q=>q.c==='W'))),alt:(t,c)=>!(c.s.length===1||c.s.some(q=>q.c==='W')),iki:(t,c)=>c.s.length>1&&c.s.some(q=>q.c==='Y')};
ACT.kup=(x,a)=>{const id=[a.n,a.oy,a.sf].join('|');let K=KPOYN[id];if(!K){const L=[rkDo(a.sf?kpKur(JSON.parse(a.sf)):rkNew(),a.n||'')],H=kpHm(a.oy||'');for(const t of H)L.push(kpUyg(L[L.length-1],t));K=KPOYN[id]={L,H};}
  let S=K.L[0],mv=null;const n=K.H.length;
  if(n){const hz=a.hiz1||0.75,T=(a.T||0)%(n*hz+2.4),i=Math.floor((T-0.5)/hz);if(!a.T||i>=n)S=K.L[a.T||a.son?n:0];else if(T>=0.5){const u=Math.min(1,((T-0.5)/hz-i)*1.35);S=K.L[i];mv={f:rkParse(K.H[i])[0].f,a:kpAci(K.H[i])*ez(u)};aT(x,kpTr(K.H[i]),a.hx??0,a.hy??-104,26,'#b85a00');}}
  kpCiz(x,S,0,0,a.w||34,(a.yaw??35)+(a.sal?Math.sin((a.T||0)*0.9)*a.sal:0),a.pit??27,{mv,hl:a.hl?a.hl.split(' ').map(kpNorm):[],harf:a.harf,gri:KPGRI[a.gri]});if(a.t)aT(x,a.t,0,a.ty??112,16);};
/* the turnable cube: drag a sticker to turn its layer, drag beside the cube to look around */
function kpTahta(C,S,o){const W=+C.getAttribute('width'),H=+C.getAttribute('height'),q=[];let yaw=35,pit=27,hy=35,hp=27,mv=null,poly=[],hl=o.hl||[],ac=null,kir=true;
  const still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  const T={S,get mesgul(){return !!mv||q.length>0;},hl(h){hl=h||[];kir=true;},kur(X){T.S=X;q.length=0;mv=null;kir=true;},cevir(t,f){q.push([t,f]);},bak(){const ark=hp>0;hy=ark?215:35;hp=ark?-27:27;kir=true;return ark;},on(){hy=35;hp=27;kir=true;}};
  const lp=now=>{if(!document.body.contains(C))return;raf=requestAnimationFrame(lp);
    if(!mv&&q.length){const [t,f]=q.shift();mv={t,f,s:now,d:still?1:o.yavas?430:q.length>2?170:240,a:kpAci(t),y:rkParse(t)[0].f};}
    if(Math.abs(hy-yaw)>0.3||Math.abs(hp-pit)>0.3){yaw+=(hy-yaw)*0.18;pit+=(hp-pit)*0.18;kir=true;}
    let m=null;if(mv){kir=true;const u=Math.min(1,Math.max(0,(now-mv.s)/mv.d));if(u>=1){rkDo(T.S,mv.t);const f=mv.f;mv=null;if(SOUND&&A())tok();if(f)f();if(!document.body.contains(C))return;}else m={f:mv.y,a:mv.a*ez(u)};}
    if(!kir)return;kir=false;const x=hi2(C.id);x.clearRect(0,0,W,H);poly=kpCiz(x,T.S,W/2,H/2+2,o.k||42,yaw,pit,{mv:m,hl,harf:o.harf!==0});};
  const nok=e=>{const r=C.getBoundingClientRect();return [(e.clientX-r.left)*W/r.width,(e.clientY-r.top)*H/r.height];},ic=(p,Q)=>{let s=false;for(let i=0,j=3;i<4;j=i++){const [a,b]=Q[i],[c,d]=Q[j];if((b>p[1])!==(d>p[1])&&p[0]<(c-a)*(p[1]-b)/(d-b)+a)s=!s;}return s;};
  const bul=p=>{for(let i=poly.length-1;i>=0;i--)if(ic(p,poly[i].q))return poly[i];return null;};
  T._nokta=(p,n)=>{const h=poly.find(z=>kpEs(z.p,p)&&kpEs(z.n,n));if(!h)return null;const r=C.getBoundingClientRect(),m=h.q.reduce((a,b)=>[a[0]+b[0]/4,a[1]+b[1]/4],[0,0]);return [r.left+m[0]*r.width/W,r.top+m[1]*r.height/H];};
  C.style.touchAction='none';
  C.onpointerdown=e=>{const p=nok(e);ac={p,h:bul(p),y:hy,t:hp};try{C.setPointerCapture(e.pointerId);}catch(err){}};
  C.onpointermove=e=>{if(!ac)return;const p=nok(e),dx=p[0]-ac.p[0],dy=p[1]-ac.p[1];
    if(!ac.h){hy=ac.y-dx*0.5;hp=Math.max(-70,Math.min(70,ac.t+dy*0.4));kir=true;return;}
    if(o.dokun||Math.hypot(dx,dy)<16||T.mesgul||(o.kilit&&o.kilit()))return;
    const {p:c,n}=ac.h,g=Math.PI/180,V=v=>{const a=v[0]*Math.cos(yaw*g)-v[2]*Math.sin(yaw*g),b=v[0]*Math.sin(yaw*g)+v[2]*Math.cos(yaw*g);return [a,-(v[1]*Math.cos(pit*g)-b*Math.sin(pit*g))];};let en=null;
    for(let i=0;i<3;i++)if(!n[i])for(const s of [-1,1]){const d=[0,0,0];d[i]=s;const w=V(d),u=(w[0]*dx+w[1]*dy)/Math.hypot(...w);if(!en||u>en.u)en={u,d};}
    ac=null;const d=en.d,om=[n[1]*d[2]-n[2]*d[1],n[2]*d[0]-n[0]*d[2],n[0]*d[1]-n[1]*d[0]],a=om.findIndex(v=>v),l=c[a],f=l===0?(a===1?'y':null):['U','D','R','L','F','B'].find(k=>RKM[k][0]===a&&RKM[k][1]===l);
    if(!f){if(o.orta)o.orta();return;}o.hamle(f+(om[a]===-RKM[f][2]?'':"'"));};
  C.onpointerup=()=>{const h=ac&&ac.h;ac=null;if(h&&o.dokun)o.dokun(h);};C.onpointercancel=()=>{ac=null;};
  raf=requestAnimationFrame(lp);return T;}
const kpCip=(L,n)=>L.map((m,i)=>`<b class="${i<n?'gec':i===n?'sim':''}">${esc(kpTr(m))}</b>`).join('');
const kpArka=T=>{$('kpb').onclick=()=>{$('kpb').textContent=T.bak()?'Öne dön':'Arkasına bak';};};
R.kpcoz=function(s){s._bit=0;cancelAnimationFrame(raf);if(s.serbest&&!s._S)return kpGir(s);
  const S0=s._S?kpKop(s._S):kpKur(s),hd=s.hedef||'solved',hdN=KPH.indexOf(hd),koc=s.koc!==0,cip=s.cip?kpHm(s.cip):null,b0=kpSev(S0),pad=['R','L','U','D','F','B','y'];
  let hist=[],mx,cp,plan=null,pi=0,won=false,t0=0,ip=0,T;
  stage.innerHTML=`<h2>${esc(s.h)}</h2><p class="lead" id="kpl">${fmt(s.b)}</p>${hdN>=0&&(hdN<7||s.tohum!=null||s._S)?'<div class="kpr" id="kpr"></div>':''}<div class="kpw"><canvas id="kpc" width="330" height="236" role="img" aria-label="Çevrilebilen küp"></canvas><button class="kpb" id="kpb">Arkasına bak</button>${koc?'<button class="kpb kpi" id="kpi">İpucu</button>':''}<span class="kpn" id="kpn"></span></div>
    <div class="kpk" id="kpk" aria-live="polite"></div><div class="rkpad">${pad.map(a=>`<button class="rkb" data-m="${a}">${a}</button>`).join('')}${pad.map(a=>`<button class="rkb pr" data-m="${a}'">${a}’</button>`).join('')}</div>
    <div class="rkx"><button class="btn ghost" id="kpg">↶ Geri al</button><button class="btn ghost" id="kps">Baştan</button></div>`;
  const ser=()=>{if(!$('kpr'))return;const L=kpSev(T.S);$('kpr').innerHTML=KPAD.slice(0,hdN+1).map((a,i)=>`<i class="${i<L?'on':i===L?'sim':''}"></i>`).join('')+`<small>${L>hdN?'Hizala':KPAD[L]}</small>`;};
  const yazK=t=>{$('kpk').innerHTML=t;},say=()=>{$('kpn').textContent=hist.length?`${hist.length} hamle`:'';};
  const cipYaz=()=>{$('kpl').style.display=plan||hist.length>3?'none':'';if(plan){yazK(`<p>${fmt(plan.neden)}</p><div class="rkal">${kpCip(plan.L,pi)}<button class="kpgo" id="kpgo">▶ Göster</button></div>`);$('kpgo').onclick=()=>{if(T.mesgul||won||!plan)return;for(const m of plan.L.slice(pi))T.cevir(m,()=>ek(m));};}else yazK(cip&&!won?`<div class="rkal">${kpCip(cip,-1)}</div>`:'');};
  const bitP=()=>{plan=null;T.hl([]);};
  const ek=m=>{if(won)return;if(!t0)t0=performance.now();hist.push(m);say();const L=kpSev(T.S);if(L>=mx){mx=L;cp={S:kpKop(T.S),n:hist.length};}ser();
    if(plan){const b=plan.L[pi];if(b===m)pi++;else if(b[1]==='2'&&m[0]===b[0])plan.L[pi]=m;else bitP();if(plan&&pi>=plan.L.length)bitP();cipYaz();}
    if(kpHedef(T.S,hd)&&(!s.min||hist.length>=s.min))bit();};
  const bit=()=>{won=true;bitP();T.kur(T.S);T.on();yazK('');stage.querySelectorAll('.rkb,.rkx .btn,.kpi').forEach(b=>b.disabled=true);const sn=Math.round((performance.now()-t0)/1000);if($('kpr'))stage.querySelectorAll('.kpr i').forEach(i=>i.className='on'),$('kpr').querySelector('small').textContent='Tamam';
    ktBit(s,true,`Oldu: ${hist.length} hamle${s.sure?` · ${Math.floor(sn/60)}:${String(sn%60).padStart(2,'0')}`:''}${ip?` · ${ip} ipucu`:''}`,'');};
  const oyna=m=>{if(won||T.mesgul)return;s._son=m;T.cevir(m,()=>ek(m));};
  const ipucu=()=>{if(won||T.mesgul)return;if(plan)return cipYaz();ip++;const L=kpSev(T.S),ara=hist.slice(cp.n);let p=null;
    if(L>=mx)p=kpSira(T.S);else if(mx===7&&/^((U['2]?|R' D' R D) ?)*$/.test(ara.join(' ')))p=kpYon(T.S);
    if(!p||!p.hamle){yazK(`<p>Bir dizinin ortasındasın: daha önce bitirdiğin bir katman şu an <b>dağınık</b>. Diziyi tamamla ya da ${ara.length} hamle geri dön.</p><div class="rkal"><button class="kpgo" id="kpgd">↶ Sağlam hâle dön</button></div>`);$('kpgd').onclick=()=>{T.kur(kpKop(cp.S));hist.length=cp.n;say();ser();cipYaz();};return;}
    plan={neden:p.neden,L:kpHm(p.hamle)};pi=0;T.hl(p.hl);cipYaz();};
  T=kpTahta($('kpc'),kpKop(S0),{hamle:oyna,k:44,kilit:()=>won,orta:()=>yazK('<p>Ortadaki dilim tek başına dönmez; kenardaki dilimlerden tut.</p>')});
  const bas=()=>{T.kur(kpKop(S0));hist=[];bitP();mx=b0;cp={S:kpKop(S0),n:0};t0=0;ip=0;say();ser();cipYaz();};
  stage.querySelectorAll('.rkb').forEach(b=>b.onclick=()=>oyna(b.dataset.m));
  $('kpg').onclick=()=>{if(won||T.mesgul||!hist.length)return;const m=hist.pop();bitP();cipYaz();T.cevir(rkInv(m),()=>{say();ser();if(cp.n>hist.length){mx=kpSev(T.S);cp={S:kpKop(T.S),n:hist.length};}});};
  $('kps').onclick=()=>{if(!won&&!T.mesgul)bas();};if($('kpi'))$('kpi').onclick=ipucu;kpArka(T);
  bar({main:{l:'Küpü çevir',dis:true,on:()=>{}},alt:{l:'Şimdilik geç',on:pass}});bas();s._T=T;
  s._auto=()=>{const r=kpCozum(T.S,hdN+1);T.kur(r&&kpHedef(r.S,hd)?r.S:rkNew());t0=performance.now();bit();};};
/* entering the colours of a real cube, one face at a time: [face, how to hold it, row/column → position] */
const KPYZ=[['F','Yeşil ortalı yüz sana baksın, sarı ortalı yüz yukarıda olsun.',(r,c)=>[c-1,1-r,1]],['R','Küpü döndür: **sağdaki** yüz öne gelsin, turuncu ortalı. Sarı hâlâ yukarıda.',(r,c)=>[1,1-r,1-c]],['B','Aynı yöne bir kez daha döndür: mavi ortalı yüz.',(r,c)=>[1-c,1-r,-1]],['L','Bir kez daha: kırmızı ortalı yüz.',(r,c)=>[-1,1-r,c-1]],['U','Yeşili yeniden öne al, küpü kendine doğru eğ: **sarı** sana baksın, yeşil altta kalsın.',(r,c)=>[c-1,1,r-1]],['D','Yeşili yine öne al, bu kez geriye yatır: **beyaz** sana baksın, yeşil üstte kalsın.',(r,c)=>[c-1,-1,1-r]]];
const KPRA={W:'beyaz',Y:'sarı',G:'yeşil',B:'mavi',O:'turuncu',R:'kırmızı'},KPYN=[[0,0,1],[1,0,0],[0,0,-1],[-1,0,0],[0,1,0],[0,-1,0]];
function kpGir(s){let f=0,ren='W';const MZ='GOBRYW',A0=KPYZ.map((_,k)=>Array.from({length:9},(_,i)=>i===4?MZ[k]:null));let yS=null;
  const yap=()=>KPYZ.flatMap(([,,g],i)=>A0[i].map((c,j)=>({p:g(Math.floor(j/3),j%3),n:[...KPYN[i]],c})));
  const denet=()=>{const say={};A0.flat().forEach(c=>say[c]=(say[c]||0)+1);const y9=Object.keys(KPRA).find(c=>(say[c]||0)!==9);if(y9)return `${KPRA[y9][0].toLocaleUpperCase('tr')+KPRA[y9].slice(1)} renkte ${say[y9]||0} kare var; dokuz olmalı.`;
    const S=yap(),ist=new Set(kpPar(rkNew()).map(kpAd)),g=new Set();for(const a of kpPar(S)){const k=kpAd(a);if(!ist.has(k)||g.has(k))return `${a.map(t=>KPRA[t.c]).join('-')} ${a.length===2?'kenarı':'köşesi'} ${g.has(k)?'iki tane görünüyor':'hiçbir küpte yoktur'}. O parçaya bir daha bak.`;g.add(k);}
    yS=S;return kpCozum(S,8)?'':'Renkler tutarlı ama bu küp <b>çözülemez</b>. Ya bir parçanın renkleri yer değiştirdi ya da küp bir ara sökülüp yanlış takılmış.';};
  const go=S=>{s._S=S;R.kpcoz(s);s._S=null;};
  const show=m=>{cancelAnimationFrame(raf);stage.innerHTML=`<p class="kicker">Yüz ${f+1} / 6</p><h2>${esc(s.h)}</h2><p class="lead">${fmt(KPYZ[f][1])}</p><div class="kpq">${A0[f].map((c,i)=>`<button data-i="${i}"${i===4?' disabled':''} style="background:${c?RKC[c]:'#d5d2ca'}" aria-label="${c?KPRA[c]:'boş'}"></button>`).join('')}</div><div class="kpp">${Object.keys(KPRA).map(c=>`<button data-c="${c}" aria-pressed="${c===ren}" style="background:${RKC[c]}" aria-label="${KPRA[c]}"></button>`).join('')}</div><p class="note" aria-live="polite">${m||'Önce renk seç, sonra o renkteki karelere dokun.'}</p><div class="ktz"><button id="kpo">Küpüm yok, karışık bir küp ver</button></div>`;
    stage.querySelectorAll('.kpp button').forEach(b=>b.onclick=()=>{ren=b.dataset.c;show();});stage.querySelectorAll('.kpq button').forEach(b=>b.onclick=()=>{A0[f][+b.dataset.i]=ren;show();});
    $('kpo').onclick=()=>go(rkDo(rkNew(),kpKar(1+Math.floor(Math.random()*1e6))));
    bar({alt:f?{l:'Önceki yüz',on:()=>{f--;show();}}:{l:'Şimdilik geç',on:pass},main:{l:f<5?'Sıradaki yüz':'Çözmeye başla',dis:!A0[f].every(Boolean),on:()=>{if(f<5){f++;show();return;}const e=denet();if(e)show(e);else go(yS);}}});};
  s._gir=X=>{KPYZ.forEach(([,,g],i)=>{for(let j=0;j<9;j++)A0[i][j]=X.find(t=>kpEs(t.n,KPYN[i])&&kpEs(t.p,g(Math.floor(j/3),j%3))).c;});f=5;const e=denet();show(e);return e;};
  s._auto=()=>{$('kpo').click();s._auto();};show();}
R.kpkarar=function(s){s._bit=0;let i=0,yan=0;const show=()=>{cancelAnimationFrame(raf);const d=s.tur[i],ix=shuffle(idx(d.o.length)),son=i===s.tur.length-1;
    stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length}</p><h2>${esc(s.h)}</h2><div class="kpw"><canvas id="kpc" width="330" height="206" role="img" aria-label="Küp"></canvas><button class="kpb" id="kpb">Arkasına bak</button></div><p class="ant" style="min-height:0">${fmt(d.q)}</p><div class="opts">${ix.map(k=>`<button class="opt" data-k="${k}">${esc(d.o[k][0])}</button>`).join('')}</div>`;
    const T=kpTahta($('kpc'),kpKur(d),{hamle:()=>{},kilit:()=>true,k:38,yavas:1,hl:(d.hl||'').split(' ').filter(Boolean).map(kpNorm)});kpArka(T);bar({main:{l:'Seç',dis:true,on:()=>{}}});
    const sec=k=>{const o=d.o[k],ok=k===0,B=[...stage.querySelectorAll('.opt')];T.on();B.forEach(b=>b.disabled=true);B.find(b=>+b.dataset.k===k).classList.add(ok?'right':'wrong');
      const bitti=()=>{if(!ok){yan++;buzz();bar({fb:{ok:false,n:1,t:'Bak, ne oldu',x:fmt(o[2])},main:{l:'Yeniden dene',on:show}});}else if(son)ktBit(s,yan<2,'Doğru',fmt(o[2]||''));else{ding(1);bar({fb:{ok:true,t:'Doğru',x:fmt(o[2]||'')},main:{l:'Sıradaki',on:()=>{i++;show();}}});}};
      const H=kpHm(o[1]||'');if(!H.length)return bitti();bar({main:{l:'İzle…',dis:true,on:()=>{}}});H.forEach((m,j)=>T.cevir(m,j===H.length-1?bitti:null));};
    stage.querySelectorAll('.opt').forEach(b=>b.onclick=()=>sec(+b.dataset.k));};
  s._auto=()=>{ktBit(s,true,'Tamam','');};show();};
R.kpev=function(s){s._bit=0;let i=0,yan=0;const show=()=>{cancelAnimationFrame(raf);const d=s.tur[i],S=kpKur(d),ad=kpNorm(d.p),M=kpMer(S),ev=[0,1,2].map(k=>ad.split('').reduce((a,c)=>a+M[c][k],0)),renk=d.p.split('').map(c=>KPRA[c]).join('-'),tur=ad.length===2?'kenar':'köşe';let bit=false;
    stage.innerHTML=`<p class="kicker">${i+1} / ${s.tur.length}</p>${ktBasla(s)}<div class="kpw"><canvas id="kpc" width="330" height="250" role="img" aria-label="Küp"></canvas><button class="kpb" id="kpb">Arkasına bak</button></div><p class="ant" id="kpt" style="min-height:0" aria-live="polite">Pembe çerçeveli parça <b>${renk}</b> ${tur}. Evi neresi?</p>`;
    const T=kpTahta($('kpc'),S,{hamle:()=>{},k:46,hl:[ad],dokun:h=>{if(bit)return;const n=h.p.filter(v=>v).length;
      if(kpEs(h.p,ev)){bit=true;T.hl([kpAd(kpYer(S,ev))]);const t='Evi burası: '+d.p.split('').map(c=>KPRA[c]).join(', ')+(ad.length===2?' merkezlerin arası':' merkezlerin buluştuğu köşe');if(i===s.tur.length-1)ktBit(s,yan<3,t,'');else{ding(1);bar({fb:{ok:true,t,x:''},main:{l:'Sıradaki',on:()=>{i++;show();}}});}}
      else{yan++;buzz();$('kpt').innerHTML=n!==ad.length?`Orası bir ${n===1?'merkez':n===2?'kenar':'köşe'} yeri; bu parça bir <b>${tur}</b>.`:`Oradaki merkezler: ${Object.keys(M).filter(c=>M[c].some((v,k)=>v&&v===h.p[k])).map(c=>KPRA[c]).join(', ')}. Parçan <b>${renk}</b>.`;}}});
    kpArka(T);bar({main:{l:'Küpe dokun',dis:true,on:()=>{}}});s._T=T;s._ev=ev;};
  s._auto=()=>{ktBit(s,true,'Tamam','');};show();};
