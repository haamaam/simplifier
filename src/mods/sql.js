/* ── SQL query builder ─────────────────────────────────────────────────────
     sql  build a query by tapping; the SQL text and the result table update live. Pass when the
          result equals that of s.sol (same columns, same rows; order only counts with s.ordered).
          s.from the table (or s.tables to choose), s.allow which clauses show:
          where, order, limit, group, agg, join. s.start an optional starting query.
          Query object: {sel:['ad','COUNT(*)','SUM(tutar)'…] ([] = *), from, join:{t,a,b},
          where:[[col,op,val]…], group, order:[col,'ASC'|'DESC'], limit}.
     sqlq read-only: shows SQL text and its result hidden; options s.o / s.a (mcq).
     bot: s._set(s.sol) then the main button.                                                     */
/*QLCORE*/
const QLDB={
 musteriler:{c:['id','ad','sehir','yas'],r:[[1,'Ayşe','Ankara',34],[2,'Mehmet','İzmir',41],[3,'Zeynep','İstanbul',28],[4,'Can','Ankara',23],[5,'Elif','Bursa',37],[6,'Burak','İstanbul',45],[7,'Deniz','İzmir',31],[8,'Selin','Ankara',29],[9,'Emre','İstanbul',52],[10,'Ece','İstanbul',26],[11,'Kerem','İstanbul',33],[12,'Derya','Ankara',48]]},
 urunler:{c:['id','ad','kategori','fiyat'],r:[[1,'Kulaklık','Elektronik',1200],[2,'Klavye','Elektronik',850],[3,'Termos','Mutfak',420],[4,'Cezve','Mutfak',300],[5,'Sırt çantası','Giyim',950],[6,'Mont','Giyim',2400],[7,'Şarj aleti','Elektronik',350],[8,'Tava','Mutfak',780],[9,'Bere','Giyim',180],[10,'Hoparlör','Elektronik',1600]]},
 siparisler:{c:['id','musteri_id','urun_id','adet','tutar','tarih'],r:[[1,1,1,1,1200,'2026-09-02'],[2,3,4,2,600,'2026-09-05'],[3,2,6,1,2400,'2026-09-11'],[4,1,3,1,420,'2026-09-18'],[5,6,10,1,1600,'2026-10-01'],[6,9,2,1,850,'2026-10-03'],[7,4,9,3,540,'2026-10-09'],[8,3,8,1,780,'2026-10-14'],[9,12,6,1,2400,'2026-10-20'],[10,7,7,2,700,'2026-10-22'],[11,5,5,1,950,'2026-11-02'],[12,11,1,1,1200,'2026-11-06'],[13,1,7,1,350,'2026-11-10'],[14,8,3,2,840,'2026-11-15'],[15,6,9,1,180,'2026-11-21'],[16,3,10,1,1600,'2026-11-28']]}};
const QLAGG=/^(COUNT|SUM|AVG|MIN|MAX)\((\*|[\w.]+)\)$/;
function qlRows(db,q){const T=db[q.from],qual=!!q.join;let rows=T.r.map(r=>{const o={};T.c.forEach((c,i)=>{o[qual?q.from+'.'+c:c]=r[i];});return o;});
  if(q.join){const U=db[q.join.t],B=U.r.map(r=>{const o={};U.c.forEach((c,i)=>{o[q.join.t+'.'+c]=r[i];});return o;});const out=[];for(const a of rows)for(const b of B)if(a[q.join.a]===b[q.join.b])out.push({...a,...b});rows=out;}
  return rows;}
function qlCols(db,q){const T=db[q.from];let c=T.c.map(x=>q.join?q.from+'.'+x:x);if(q.join)c=c.concat(db[q.join.t].c.map(x=>q.join.t+'.'+x));return c;}
function qlCmp(a,op,b){if(typeof a==='number')b=+b;switch(op){case'=':return a===b;case'!=':return a!==b;case'>':return a>b;case'<':return a<b;case'>=':return a>=b;case'<=':return a<=b;}return false;}
function qlRun(db,q){let rows=qlRows(db,q).filter(r=>(q.where||[]).every(([c,op,v])=>qlCmp(r[c],op,v)));const sel=q.sel&&q.sel.length?q.sel:qlCols(db,q);
  const agg=sel.some(x=>QLAGG.test(x));let out;
  if(q.group||agg){const G=new Map();for(const r of rows){const k=q.group?r[q.group]:'';if(!G.has(k))G.set(k,[]);G.get(k).push(r);}if(!q.group&&!G.size)G.set('',[]);
    out=[...G.values()].map(g=>{const o={};for(const x of sel){const m=x.match(QLAGG);if(!m){o[x]=g[0]?g[0][x]:null;continue;}const vs=m[2]==='*'?g:g.map(r=>r[m[2]]);
      o[x]=m[1]==='COUNT'?vs.length:!vs.length?null:m[1]==='SUM'?vs.reduce((a,b)=>a+b,0):m[1]==='AVG'?Math.round(vs.reduce((a,b)=>a+b,0)/vs.length*100)/100:m[1]==='MIN'?vs.reduce((a,b)=>a<b?a:b):vs.reduce((a,b)=>a>b?a:b);}return o;});
    if(q.order){const [c,d]=q.order;out.sort((a,b)=>(a[c]<b[c]?-1:a[c]>b[c]?1:0)*(d==='DESC'?-1:1));}}
  else{if(q.order){const [c,d]=q.order;rows=[...rows].sort((a,b)=>(a[c]<b[c]?-1:a[c]>b[c]?1:0)*(d==='DESC'?-1:1));}out=rows.map(r=>{const o={};for(const x of sel)o[x]=r[x];return o;});}
  if(q.limit)out=out.slice(0,q.limit);return{cols:sel,rows:out.map(o=>sel.map(x=>o[x]))};}
function qlSame(A,B,ordered){if(A.cols.length!==B.cols.length||A.rows.length!==B.rows.length)return false;const ix=B.cols.map(c=>A.cols.indexOf(c));if(ix.some(i=>i<0))return false;
  const ka=A.rows.map(r=>JSON.stringify(ix.map(i=>r[i]))),kb=B.rows.map(r=>JSON.stringify(r));if(ordered)return ka.every((k,i)=>k===kb[i]);return JSON.stringify([...ka].sort())===JSON.stringify([...kb].sort());}
function qlText(q){const v=x=>typeof x==='number'||/^-?\d+(\.\d+)?$/.test(String(x))?x:`'${x}'`;let t=`SELECT ${q.sel&&q.sel.length?q.sel.join(', '):'*'}\nFROM ${q.from}`;
  if(q.join)t+=`\nJOIN ${q.join.t} ON ${q.join.a} = ${q.join.b}`;if(q.where&&q.where.length)t+='\nWHERE '+q.where.map(([c,o,x])=>`${c} ${o} ${v(x)}`).join(' AND ');
  if(q.group)t+=`\nGROUP BY ${q.group}`;if(q.order)t+=`\nORDER BY ${q.order[0]}${q.order[1]==='DESC'?' DESC':''}`;if(q.limit)t+=`\nLIMIT ${q.limit}`;return t+';';}
/*QLCORE-END*/
let QLSID=0;
const qlCell=v=>v==null?'<i>NULL</i>':typeof v==='number'?fmtN(v):esc(v);
const qlTable=(R,max)=>`<div class="qltw"><table class="qlt"><thead><tr>${R.cols.map(c=>`<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${R.rows.slice(0,max||50).map(r=>`<tr>${r.map(v=>`<td>${qlCell(v)}</td>`).join('')}</tr>`).join('')}</tbody></table></div><p class="qln">${R.rows.length} satır</p>`;
R.sql=function(s){const id=++QLSID,al=new Set(s.allow||[]),tables=s.tables||[s.from];
  let q=JSON.parse(JSON.stringify(s.start||{sel:[],from:s.from||tables[0]}));q.where=q.where||[];
  const want=qlRun(QLDB,s.sol);let tries=0,won=false;
  stage.innerHTML=`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<pre class="qlsql" id="qlsql"></pre><div class="qlb" id="qlb"></div><div id="qlres"></div>`;
  const cols=()=>qlCols(QLDB,q);
  const opt=(vals,cur,lab)=>`${lab?`<option value="">${lab}</option>`:''}${vals.map(v=>`<option value="${esc(String(v))}"${String(v)===String(cur)?' selected':''}>${esc(String(v))}</option>`).join('')}`;
  const distinct=c=>{const rs=qlRows(QLDB,q);return[...new Set(rs.map(r=>r[c]))].sort((a,b)=>a<b?-1:a>b?1:0);};
  const draw=()=>{if(QLSID!==id)return;const C=cols(),num=c=>typeof qlRows(QLDB,q)[0]?.[c]==='number';
    const aggs=al.has('agg')?['COUNT(*)',...C.filter(num).flatMap(c=>['SUM','AVG','MIN','MAX'].map(f=>`${f}(${c})`))]:[];
    let h=`<div class="qlsec"><b>SELECT</b><div class="qlchips">${C.map(c=>`<button class="qlc${q.sel.includes(c)?' on':''}" data-s="${esc(c)}">${esc(c)}</button>`).join('')}<button class="qlc${!q.sel.length?' on':''}" data-s="*">* hepsi</button></div>
      ${aggs.length?`<div class="qlrow"><select id="qlagg">${opt(aggs,'','+ hesap ekle (COUNT, SUM, AVG…)')}</select></div><div class="qlchips">${q.sel.filter(x=>QLAGG.test(x)).map(x=>`<button class="qlc on agg" data-s="${esc(x)}">${esc(x)} ✕</button>`).join('')}</div>`:''}</div>`;
    h+=`<div class="qlsec"><b>FROM</b>${tables.length>1?`<select id="qlfrom">${opt(tables,q.from)}</select>`:`<span class="qlfix">${esc(q.from)}</span>`}</div>`;
    if(al.has('join')){const others=Object.keys(QLDB).filter(t=>t!==q.from);h+=`<div class="qlsec"><b>JOIN</b><select id="qljt">${opt(others,q.join?.t,'— yok —')}</select>${q.join?`<div class="qlrow"><span>ON</span><select id="qlja">${opt(QLDB[q.from].c.map(c=>q.from+'.'+c),q.join.a)}</select><span>=</span><select id="qljb">${opt(QLDB[q.join.t].c.map(c=>q.join.t+'.'+c),q.join.b)}</select></div>`:''}</div>`;}
    if(al.has('where')){h+=`<div class="qlsec"><b>WHERE</b>${q.where.map(([c,o,v],i)=>`<div class="qlrow">${i?'<span>AND</span>':''}<select data-w="${i}" data-k="0">${opt(C,c)}</select><select data-w="${i}" data-k="1">${opt(['=','!=','>','<','>=','<='],o)}</select>${num(c)?`<input type="number" inputmode="numeric" data-w="${i}" data-k="2" value="${esc(String(v))}">`:`<select data-w="${i}" data-k="2">${opt(distinct(c),v)}</select>`}<button class="qlx" data-wx="${i}">✕</button></div>`).join('')}<button class="qladd" id="qlwadd">+ koşul</button></div>`;}
    if(al.has('group'))h+=`<div class="qlsec"><b>GROUP BY</b><select id="qlg">${opt(C,q.group,'— yok —')}</select></div>`;
    if(al.has('order')){const oc=q.group||q.sel.some(x=>QLAGG.test(x))?q.sel:C;h+=`<div class="qlsec"><b>ORDER BY</b><select id="qlo">${opt(oc,q.order?.[0],'— yok —')}</select>${q.order?`<button class="qlc on" id="qlod">${q.order[1]==='DESC'?'DESC (büyükten küçüğe)':'ASC (küçükten büyüğe)'}</button>`:''}</div>`;}
    if(al.has('limit'))h+=`<div class="qlsec"><b>LIMIT</b><select id="qll">${opt([1,2,3,5,10],q.limit,'— yok —')}</select></div>`;
    $('qlb').innerHTML=h;$('qlsql').textContent=qlText(q);
    let R=null;try{R=qlRun(QLDB,q);}catch(e){}
    $('qlres').innerHTML=R?qlTable(R,30):'';bind();};
  const bind=()=>{const B=$('qlb');
    B.querySelectorAll('[data-s]').forEach(b=>b.onclick=()=>{const c=b.dataset.s;if(c==='*')q.sel=[];else q.sel=q.sel.includes(c)?q.sel.filter(x=>x!==c):[...q.sel,c];if(q.order&&!q.sel.includes(q.order[0])&&(q.group||q.sel.some(x=>QLAGG.test(x))))q.order=null;draw();});
    const on=(i,f)=>{const e=$(i);if(e)e.onchange=()=>{f(e.value);draw();};};
    on('qlagg',v=>{if(v&&!q.sel.includes(v))q.sel=[...q.sel,v];});
    on('qlfrom',v=>{q={sel:[],from:v,where:[]};});
    on('qljt',v=>{q.sel=[];q.where=[];q.group=null;q.order=null;q.join=v?{t:v,a:q.from+'.id',b:v+'.id'}:null;});
    on('qlja',v=>{q.join.a=v;});on('qljb',v=>{q.join.b=v;});
    on('qlg',v=>{q.group=v||null;});on('qll',v=>{q.limit=v?+v:null;});
    on('qlo',v=>{q.order=v?[v,q.order?.[1]||'ASC']:null;});
    if($('qlod'))$('qlod').onclick=()=>{q.order[1]=q.order[1]==='DESC'?'ASC':'DESC';draw();};
    if($('qlwadd'))$('qlwadd').onclick=()=>{const c=cols()[1]||cols()[0],v=distinct(c)[0];q.where.push([c,'=',v]);draw();};
    B.querySelectorAll('[data-wx]').forEach(b=>b.onclick=()=>{q.where.splice(+b.dataset.wx,1);draw();});
    B.querySelectorAll('[data-w]').forEach(e=>{const i=+e.dataset.w,k=+e.dataset.k;const f=()=>{const w=q.where[i];if(k===0){w[0]=e.value;w[2]=distinct(e.value)[0];}else if(k===1)w[1]=e.value;else w[2]=e.type==='number'?+e.value:e.value;draw();};
      if(e.tagName==='INPUT')e.onchange=f;else e.onchange=f;});};
  const run=()=>{if(won)return;let R;try{R=qlRun(QLDB,q);}catch(e){R=null;}tries++;
    if(R&&qlSame(R,want,s.ordered)){won=true;if(tries===1){cur.tot++;cur.ok++;}cur.done++;cur.xp+=20;hit(tries===1);upd();bar({fb:{ok:true,t:tries===1?cheer():'Doğru sonuç',x:fmt(s.ex||'')},main:{l:'Devam',on:next}});return;}
    if(tries===1)cur.tot++;cur.combo=0;buzz();
    const why=!R?'Sorgu çalışmadı.':R.cols.length!==want.cols.length||want.cols.some(c=>!R.cols.includes(c))?`Sütunlar farklı. İstenen: ${want.cols.join(', ')}.`:R.rows.length!==want.rows.length?`${R.rows.length} satır geldi, ${want.rows.length} satır olmalı.`:s.ordered?'Satırlar doğru ama sıra farklı.':'Satırların içeriği farklı.';
    bar({fb:{ok:false,t:'Sonuç tutmadı',x:why+(tries>=2&&s.hint?' '+fmt('İpucu: '+s.hint):'')},alt:tries>=3?{l:'Şimdilik geç',on:pass}:null,main:{l:'Düzelt',on:()=>bar({main:{l:'Çalıştır',on:run}})}});};
  s._set=o=>{q=JSON.parse(JSON.stringify(o));q.where=q.where||[];q.sel=q.sel||[];draw();};
  draw();bar({main:{l:'Çalıştır',on:run}});};

R.sqlq=function(s){const {o,a}=shuf(s);const R0=qlRun(QLDB,s.sql);
  choice(o,a,s.ex,`<h2>${esc(s.q)}</h2>${s.b?`<p class="lead">${fmt(s.b)}</p>`:''}<pre class="qlsql">${esc(qlText(s.sql))}</pre>${s.show?qlTable(R0,12):''}`);};

HERO.sql={html:()=>`<pre class="hql">SELECT sehir, COUNT(*)\nFROM musteriler\nGROUP BY sehir;</pre>`,bind:()=>{}};
