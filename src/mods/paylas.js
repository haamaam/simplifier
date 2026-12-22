/* ── paylas: share only chosen courses ──────────────────────────────────────
     A link like …/simplifier/?kurs=kahve,parfumler opens the app with nothing but those courses (SHR in app.js filters the
     catalogue; notes, feed, search and install are off there). One course: the link opens it directly.
     This hides the rest, it does not lock it: whoever removes the ?kurs= part sees the whole app.               */
const pyUrl=ids=>location.origin+location.pathname+'?kurs='+ids.map(encodeURIComponent).join(',');
function pySend(ids){const url=pyUrl(ids),T=ids.map(i=>(CAT.find(c=>c.id===i)||{}).title),copy=()=>{const ok=()=>pyDone(url,true),no=()=>pyDone(url,false);try{navigator.clipboard.writeText(url).then(ok,no);}catch(e){no();}};
  if(navigator.share)navigator.share({title:T.join(', '),url}).then(nClose,e=>{if(!e||e.name!=='AbortError')copy();});else copy();}
function pyDone(url,ok){nSheet(`<h3>${ok?'Link kopyalandı ✓':'Linki kopyala'}</h3><p class="nctx">Bu linkte yalnız seçtiğin kurslar görünür.</p><input class="pyi" id="pyi" readonly value="${esc(url)}"><div class="nrow"><button class="btn" id="ncl">Tamam</button></div>`);on('ncl',nClose);$('pyi').onclick=e=>e.target.select();}
function pySheet(){const sel=new Set();nSheet(`<h3>Hangi kursları paylaşacaksın?</h3><p class="nctx">Linki açan yalnız bunları görür.</p><div class="pyl">${CAT.map(c=>`<label><input type="checkbox" value="${esc(c.id)}"><span>${esc(c.icon||'')} ${esc(c.title)}</span></label>`).join('')}</div><div class="nrow"><button class="btn ghost" id="ncl">Vazgeç</button><button class="btn" id="pyg" disabled>Linki paylaş</button></div>`);
  $('nsh').querySelectorAll('input').forEach(i=>i.onchange=()=>{i.checked?sel.add(i.value):sel.delete(i.value);$('pyg').disabled=!sel.size;$('pyg').textContent=sel.size?`Linki paylaş (${sel.size})`:'Linki paylaş';});on('ncl',nClose);on('pyg',()=>pySend([...sel]));}
if(SHR){document.documentElement.classList.add('shr');if(CAT.length===1)document.documentElement.classList.add('shr1');const m=document.querySelector('link[rel=manifest]');if(m)m.remove();document.querySelector('.libhero .sub').textContent='Seninle paylaşılan kurslar.';}
else{on('pyall',pySheet);on('pyone',()=>pySend([C.id]));}
