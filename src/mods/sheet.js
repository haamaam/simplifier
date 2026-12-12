/* ── spreadsheet ───────────────────────────────────────────────────────────
     sheet  a small grid (s.grid: rows of raw strings from A1; '=…' is a formula). The learner
            fills the cells in s.want ({cell: expected value}) with formulas (s.typed:true allows
            plain values). Turkish function names and ';' between arguments, decimal comma.
            s.fill: shows "Aşağı doldur" (copies the selected formula down, relative refs shift).
            s.fx: function chips to offer. s.sol {cell: formula} is the reference solution
            (validate.mjs evaluates it with the same core and compares with s.want).
     bot: s._set(sol) writes the solution formulas.                                        */
/*SHCORE*/
const SHFN={TOPLA:'SUM',SUM:'SUM',ORTALAMA:'AVG',AVERAGE:'AVG',MAK:'MAX',MAX:'MAX','MİN':'MIN',MIN:'MIN','EĞER':'IF',IF:'IF','EĞERSAY':'CIF',COUNTIF:'CIF',ETOPLA:'SIF',SUMIF:'SIF',YUVARLA:'ROUND',ROUND:'ROUND','DÜŞEYARA':'VLK',VLOOKUP:'VLK','BAĞ_DEĞ_SAY':'CNT',COUNT:'CNT'};
const shErr=c=>({err:c});
const shCol=c=>c.charCodeAt(0)-65,shAddr=(c,r)=>String.fromCharCode(65+c)+r;
function shParseRef(t){const m=/^\$?([A-Z])\$?(\d+)$/.exec(t);return m?[shCol(m[1]),+m[2]]:null;}
function shNum(v){if(typeof v==='number')return v;if(v===''||v==null)return 0;if(typeof v==='boolean')return v?1:0;const n=shLit(v);if(typeof n==='number')return n;throw shErr('#DEĞER!');}
function shLit(raw){const s=String(raw).trim();if(s==='')return '';if(/^-?\d+([.,]\d+)?%?$/.test(s)){let n=parseFloat(s.replace(',','.'));if(s.endsWith('%'))n/=100;return n;}return s;}
function shTok(f){const T=[],re=/\s*(?:(\d+(?:[.,]\d+)?)|("(?:[^"]*)")|(\$?[A-Z]\$?\d+)|([A-ZÇĞİÖŞÜ_]+)\s*\(|(DOĞRU|YANLIŞ|TRUE|FALSE)|(<=|>=|<>|[-+*/^&=<>():;%]))/y;let m,i=0;
  while(i<f.length){re.lastIndex=i;m=re.exec(f);if(!m||m.index!==i){if(/^\s*$/.test(f.slice(i)))break;throw shErr('#AD?');}
    if(m[1])T.push({n:parseFloat(m[1].replace(',','.'))});else if(m[2])T.push({s:m[2].slice(1,-1)});else if(m[3])T.push({r:m[3]});else if(m[4])T.push({f:m[4].toLocaleUpperCase('tr-TR')});else if(m[5])T.push({b:/DOĞRU|TRUE/.test(m[5])});else T.push({o:m[6]});i=re.lastIndex;}
  return T;}
/* evaluate a formula body (without '='); get(addr) returns a cell value */
function shEval(f,get){const T=shTok(f);let p=0;const pk=()=>T[p],eat=o=>{if(T[p]&&T[p].o===o){p++;return true;}return false;};
  const cmp=(a,b)=>typeof a==='string'||typeof b==='string'?String(a).toLocaleLowerCase('tr-TR').localeCompare(String(b).toLocaleLowerCase('tr-TR')):shNum(a)-shNum(b);
  const E=()=>{let a=C();for(;;){const o=pk()&&pk().o;if(['=','<>','<','>','<=','>='].includes(o)){p++;const b=C(),d=cmp(a,b);a=o==='='?d===0:o==='<>'?d!==0:o==='<'?d<0:o==='>'?d>0:o==='<='?d<=0:d>=0;}else return a;}};
  const C=()=>{let a=Ad();while(eat('&'))a=String(sc(a))+String(sc(Ad()));return a;};
  const Ad=()=>{let a=M();for(;;){if(eat('+'))a=shNum(a)+shNum(M());else if(eat('-'))a=shNum(a)-shNum(M());else return a;}};
  const M=()=>{let a=Pw();for(;;){if(eat('*'))a=shNum(a)*shNum(Pw());else if(eat('/')){const b=shNum(Pw());if(b===0)throw shErr('#SAYI/0!');a=shNum(a)/b;}else return a;}};
  const Pw=()=>{let a=U();while(eat('^'))a=Math.pow(shNum(a),shNum(U()));return a;};
  const U=()=>{if(eat('%'))return shNum(U())/100;if(eat('-'))return -shNum(U());if(eat('+'))return shNum(U());let a=Pr();if(eat('%'))a=shNum(a)/100;return a;};
  const sc=v=>{if(v&&v.rg)throw shErr('#DEĞER!');return v===true?'DOĞRU':v===false?'YANLIŞ':typeof v==='number'?shFmt(v):v;};
  const Pr=()=>{const t=T[p++];if(!t)throw shErr('#AD?');
    if('n' in t)return t.n;if('s' in t)return t.s;if('b' in t)return t.b;
    if(t.r){const a=shParseRef(t.r);if(eat(':')){const u=T[p++];const b=u&&u.r&&shParseRef(u.r);if(!b)throw shErr('#BAŞV!');const rg=[];
        for(let r=Math.min(a[1],b[1]);r<=Math.max(a[1],b[1]);r++){const row=[];for(let c=Math.min(a[0],b[0]);c<=Math.max(a[0],b[0]);c++)row.push(shAddr(c,r));rg.push(row);}return {rg};}
      return get(shAddr(a[0],a[1]));}
    if(t.f){const fn=SHFN[t.f];if(!fn)throw shErr('#AD?');const A=[];if(!eat(')')){do A.push(E());while(eat(';'));if(!eat(')'))throw shErr('#AD?');}return call(fn,A);}
    if(t.o==='('){const v=E();if(!eat(')'))throw shErr('#AD?');return v;}
    throw shErr('#AD?');};
  const flat=A=>{const o=[];for(const a of A){if(a&&a.rg){for(const row of a.rg)for(const c of row){const v=get(c);if(typeof v==='number')o.push(v);}}else o.push(shNum(a));}return o;};
  const crit=(v,c)=>{if(typeof c==='number')return typeof v==='number'?v===c:String(v)===String(c);const m=/^(<=|>=|<>|<|>|=)?(.*)$/.exec(String(c));const op=m[1]||'=',x=shLit(m[2]);
    if(typeof x==='number'){if(typeof v!=='number')return op==='<>';const d=v-x;return op==='='?d===0:op==='<>'?d!==0:op==='<'?d<0:op==='>'?d>0:op==='<='?d<=0:d>=0;}
    const eq=String(v).toLocaleLowerCase('tr-TR')===String(x).toLocaleLowerCase('tr-TR');return op==='<>'?!eq:op==='='?eq:false;};
  const cells=a=>{if(!a||!a.rg)throw shErr('#DEĞER!');return a.rg;};
  const call=(fn,A)=>{switch(fn){
    case 'SUM':return flat(A).reduce((x,y)=>x+y,0);
    case 'AVG':{const v=flat(A);if(!v.length)throw shErr('#SAYI/0!');return v.reduce((x,y)=>x+y,0)/v.length;}
    case 'MAX':{const v=flat(A);return v.length?Math.max(...v):0;}
    case 'MIN':{const v=flat(A);return v.length?Math.min(...v):0;}
    case 'CNT':return flat(A).length;
    case 'IF':{if(A.length<2)throw shErr('#AD?');const c=A[0];return (typeof c==='boolean'?c:shNum(c)!==0)?A[1]:(A.length>2?A[2]:false);}
    case 'ROUND':{const k=Math.pow(10,shNum(A[1]||0));return Math.round(shNum(A[0])*k+1e-9*Math.sign(shNum(A[0])))/k;}
    case 'CIF':{let n=0;for(const row of cells(A[0]))for(const c of row)if(crit(get(c),A[1]))n++;return n;}
    case 'SIF':{const r=cells(A[0]),s=A[2]?cells(A[2]):r;let t=0;r.forEach((row,i)=>row.forEach((c,j)=>{if(crit(get(c),A[1])){const v=get(s[i][j]);if(typeof v==='number')t+=v;}}));return t;}
    case 'VLK':{const rg=cells(A[1]),col=shNum(A[2]),exact=A.length>=4&&(A[3]===false||shNum(A[3])===0);if(col<1||col>rg[0].length)throw shErr('#BAŞV!');
      if(exact){for(const row of rg){const k=get(row[0]);if(k!==''&&cmp(k,A[0])===0)return get(row[col-1]);}throw shErr('#YOK');}
      let hit=null;for(const row of rg){const k=get(row[0]);if(k!==''&&cmp(k,A[0])<=0)hit=row;else break;}if(!hit)throw shErr('#YOK');return get(hit[col-1]);}}
    throw shErr('#AD?');};
  const v=E();if(p<T.length)throw shErr('#AD?');return v&&v.rg?(()=>{throw shErr('#DEĞER!');})():v;}
function shFmt(v){if(typeof v!=='number')return v;if(!isFinite(v))return '#SAYI!';return (Math.round(v*100)/100).toLocaleString('tr-TR',{maximumFractionDigits:2});}
/* a whole sheet: raw map → value getter with cycle detection */
function shBook(raw){const memo={},busy={};const get=a=>{if(a in memo)return memo[a];if(busy[a])throw shErr('#DÖNGÜ');const r=raw[a]==null?'':String(raw[a]);let v;
    if(r.startsWith('=')){busy[a]=true;try{v=shEval(r.slice(1),get);}catch(e){v=e&&e.err?e:shErr('#AD?');}busy[a]=false;}else v=shLit(r);
    if(v&&v.err&&!(a in memo)){memo[a]=v;throw v;}memo[a]=v;return v;};
  return a=>{try{return get(a);}catch(e){return e&&e.err?e:shErr('#AD?');}};}
/* copy a formula from one cell to another: refs without $ move by the offset */
function shShift(f,dc,dr){let out='',q=false;for(let i=0;i<f.length;){const ch=f[i];if(ch==='"'){q=!q;out+=ch;i++;continue;}
    if(!q){const m=/^(\$?)([A-Z])(\$?)(\d+)/.exec(f.slice(i));if(m&&!/[A-ZÇĞİÖŞÜ_]/.test(f[i-1]||'')){const c=m[1]?m[2]:String.fromCharCode(m[2].charCodeAt(0)+dc),r=m[3]?m[4]:String(+m[4]+dr);out+=m[1]+c+m[3]+r;i+=m[0].length;continue;}}
    out+=ch;i++;}return out;}
function shRaw(grid){const raw={};grid.forEach((row,r)=>row.forEach((v,c)=>{if(v!==''&&v!=null)raw[shAddr(c,r+1)]=String(v);}));return raw;}
function shSame(v,w){if(v&&v.err)return false;if(typeof w==='number')return typeof v==='number'&&Math.abs(v-w)<0.006;if(typeof w==='boolean')return v===w;return String(v).toLocaleLowerCase('tr-TR')===String(w).toLocaleLowerCase('tr-TR');}
/*SHCORE-END*/
let SHSID=0;
R.sheet=function(s){const id=++SHSID,grid=s.grid,nr=grid.length,nc=Math.max(...grid.map(r=>r.length)),want=s.want||{},edit=new Set(Object.keys(want).concat(s.edit||[]));
  const raw=shRaw(grid);let sel=Object.keys(want)[0]||'A1',tries=0,caret=null,editing=false;s._ans=s.sol;
  const fx=s.fx||[];
  stage.innerHTML=`<h2>${esc(s.h||'Tablo')}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<div class="shw"><div class="shbar"><b id="shn">${sel}</b><input id="shf" autocomplete="off" autocapitalize="characters" spellcheck="false" enterkeyhint="done"><button class="shok" id="shok" aria-label="Onayla">✓</button></div>
    <div class="shkeys">${['=','+','-','*','/','(',')',';',':','$'].map(k=>`<button data-k="${k}">${k==='*'?'×':k==='/'?'÷':k}</button>`).join('')}${fx.map(k=>`<button class="fx" data-k="${k}(">${k}</button>`).join('')}</div>
    <div class="shg" id="shg" style="grid-template-columns:22px repeat(${nc},minmax(0,1fr))"></div>${s.fill?`<button class="btn ghost shfill" id="shfill">Aşağı doldur ↓</button>`:''}<p class="hfcue" id="shm"></p></div>`;
  const inp=$('shf');
  const draw=()=>{const val=shBook(raw);let h='<div class="shh"></div>'+Array.from({length:nc},(_,c)=>`<div class="shh">${String.fromCharCode(65+c)}</div>`).join('');
    for(let r=1;r<=nr;r++){h+=`<div class="shh">${r}</div>`;for(let c=0;c<nc;c++){const a=shAddr(c,r),v=val(a),rw=raw[a]||'',isE=edit.has(a);
      h+=`<button class="shc${isE?' ed':''}${a===sel?' sel':''}${rw.startsWith('=')?' fo':''}${v&&v.err?' er':''}${typeof v==='number'?' nu':''}${r===1&&!isE?' hd':''}" data-a="${a}">${esc(v&&v.err?v.err:String(shFmt(v)))}</button>`;}}
    $('shg').innerHTML=h;
    $('shg').querySelectorAll('.shc').forEach(b=>b.onclick=()=>{const a=b.dataset.a;
      if(editing&&inp.value.startsWith('=')&&a!==sel){ins(a);return;}
      commit();sel=a;caret=null;load();});
    if(s.fill)$('shfill').disabled=!(edit.has(sel)&&(raw[sel]||'').startsWith('='));};
  const load=()=>{$('shn').textContent=sel;inp.value=raw[sel]||'';inp.readOnly=!edit.has(sel);inp.placeholder=edit.has(sel)?'= ile başlayan formül yaz':'Bu hücre veri';draw();};
  const ins=t=>{if(!edit.has(sel))return;const v=inp.value,i=caret==null?v.length:caret;inp.value=v.slice(0,i)+t+v.slice(i);caret=i+t.length;inp.focus();try{inp.setSelectionRange(caret,caret);}catch(e){}};
  /* formulas are stored upper-case, except text inside quotes */
  const commit=()=>{editing=false;if(!edit.has(sel))return;const v=inp.value.trim();
    if(!v)delete raw[sel];else if(v.startsWith('=')){let o='',q=false;for(const ch of v){if(ch==='"')q=!q;o+=q||ch==='"'?ch:ch.toLocaleUpperCase('tr-TR');}raw[sel]=o;}else raw[sel]=v;
    caret=null;draw();};
  const keep=()=>{caret=inp.selectionStart;if(edit.has(sel))editing=true;};['keyup','click','select','input'].forEach(e=>inp.addEventListener(e,keep));
  inp.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter'){e.preventDefault();commit();inp.blur();}});
  $('shok').onclick=()=>{commit();};
  stage.querySelectorAll('.shkeys button').forEach(b=>b.onclick=()=>{if(!edit.has(sel))return;editing=true;if(b.dataset.k==='='&&!inp.value){inp.value='=';caret=1;inp.focus();return;}ins(b.dataset.k);});
  if(s.fill)$('shfill').onclick=()=>{commit();const f=raw[sel];if(!f||!f.startsWith('='))return;const c=shCol(sel[0]),r0=+sel.slice(1);let n=0;
    for(let r=r0+1;r<=nr;r++){const a=shAddr(c,r);if(!edit.has(a))break;raw[a]=shShift(f,0,r-r0);n++;}
    $('shm').textContent=n?`${sel} formülü ${n} hücreye kopyalandı. Bir hücreye dokunup formülüne bak.`:'Aşağıda doldurulacak hücre yok.';draw();};
  s._set=sol=>{for(const [a,f] of Object.entries(sol))raw[a]=f;load();};
  const check=()=>{commit();const val=shBook(raw);tries++;let bad='';
    for(const [a,w] of Object.entries(want)){const r=raw[a]||'',v=val(a);
      if(!r){bad=`${a} boş.`;break;}
      if(!s.typed&&!r.startsWith('=')){bad=`${a}: sonucu elle yazmışsın. Formülle hesaplat ki veriler değişince kendisi güncellensin.`;break;}
      if(v&&v.err){bad=`${a}: ${v.err} hatası.`+(SHERR[v.err]?' '+SHERR[v.err]:'');break;}
      if(!shSame(v,w)){bad=`${a}: ${shFmt(w)} çıkmalıydı, ${shFmt(v)} çıktı.`;break;}}
    if(!bad){if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(true);upd();bar({fb:{ok:true,t:cheer(),x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();bar({fb:{ok:false,t:'Henüz değil',x:esc(bad)+(tries>=2&&s.hint?' '+fmt(s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Kontrol et',on:check}});};
  bar({main:{l:'Kontrol et',on:check}});load();};
const SHERR={'#SAYI/0!':'Bir sayıyı sıfıra (ya da boş hücreye) bölüyorsun.','#AD?':'Formülde tanınmayan bir şey var: fonksiyon adını ya da tırnakları kontrol et.','#DEĞER!':'Sayı beklenen yerde yazı var.','#BAŞV!':'Geçersiz bir hücre ya da sütun numarası.','#YOK':'Aranan değer tabloda bulunamadı.','#DÖNGÜ':'Formül kendi hücresine bakıyor.'};
HERO.sheet={html:()=>`<div class="hsh"><div class="hshf"><b>C4</b> =TOPLA(C2:C3)</div><div class="hshg">${[['','A','B','C'],['1','Ürün','Adet','Tutar'],['2','Süt','2','70'],['3','Ekmek','3','45'],['4','','Toplam','115']].map((r,i)=>r.map((c,j)=>`<span class="${i===0||j===0?'h':''}${i===4&&j===3?' s':''}">${c}</span>`).join('')).join('')}</div></div>`,bind:()=>{}};
