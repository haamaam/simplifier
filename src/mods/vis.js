/* ── vis (VS): ready-made pictures for explanation cards ──────────────────────
     Every info card gets a picture (teaching scheme v2, note #8). s.w = 'vis', s.v = {type, …}:
     flow      items [{e, t, s?}]           steps joined by arrows (s: small note under the step)
     compare   l / r {e, t, items[], tone}  two sides; tone good | bad | plain
     timeline  items [{y, t, e?}]           years down a line
     scale     min, max, unit, zones [{a, b, t, tone}], mark?, markT?   a ruler with coloured ranges
     bars      items [{t, v, tone?}], unit, max?                       horizontal bars with values
     split     items [{t, v, tone?}], unit?                            one bar split into shares
     formula   parts [{t, s?}] joined by ops [] (e.g. ['×', '=']); res? {t, s}
     icons     items [{e, t, s?}]           a grid of labelled pictures
     big       e, t, s?                     one large picture with a caption
     hist      items [heights 0–100], tone?, t?  a photo histogram (left black, right white)
     steps     items [{t, s?}]              numbered list with big numbers (for procedures)
   tones colour things: good green, bad orange-red, warn yellow, plain grey, key the theme colour.   */
const VST={good:'#2f9a3a',bad:'#c9581a',warn:'#d9a93a',plain:'#8a8f96',key:'var(--red)',blue:'#2f6fd0'};
const vsT=t=>VST[t]||VST.key;
const vsTx=t=>fmt(String(t??''));
const VSR={
 flow:v=>`<div class="vsflow${v.items.length>3?' vert':''}">${v.items.map((x,i)=>`${i?`<span class="vsar">${v.items.length>3?'↓':'→'}</span>`:''}<div class="vsfi">${x.e?`<span class="vse">${x.e}</span>`:''}<b>${vsTx(x.t)}</b>${x.s?`<small>${vsTx(x.s)}</small>`:''}</div>`).join('')}</div>`,
 compare:v=>`<div class="vscmp">${['l','r'].map(k=>{const x=v[k];return `<div class="vscs" style="--c:${vsT(x.tone||'plain')}">${x.e?`<span class="vse">${x.e}</span>`:''}<b>${vsTx(x.t)}</b>${(x.items||[]).length?`<ul>${x.items.map(i=>`<li>${vsTx(i)}</li>`).join('')}</ul>`:''}</div>`;}).join(`<span class="vsvs">${v.mid||'vs'}</span>`)}</div>`,
 timeline:v=>`<div class="vstl">${v.items.map(x=>`<div class="vsti"><span class="vsy">${esc(x.y)}</span><i></i><span class="vstt">${x.e?x.e+' ':''}${vsTx(x.t)}</span></div>`).join('')}</div>`,
 scale:v=>{const P=x=>(x-v.min)/(v.max-v.min)*100;
   return `<div class="vssc"><div class="vsbar">${v.zones.map(z=>`<div class="vsz" style="left:${P(z.a)}%;width:${P(z.b)-P(z.a)}%;background:${vsT(z.tone)}"><span>${vsTx(z.t)}</span></div>`).join('')}${v.mark!=null?`<div class="vsmk" style="left:${P(v.mark)}%"><b>${vsTx(v.markT||v.mark)}</b></div>`:''}</div>
     <div class="vsax"><span>${fmtN(v.min)} ${esc(v.unit||'')}</span>${(v.ticks||[...new Set(v.zones.flatMap(z=>[z.a,z.b]))].filter(x=>x>v.min&&x<v.max)).map(t=>`<span style="left:${P(t)}%">${fmtN(t)}</span>`).join('')}<span>${fmtN(v.max)} ${esc(v.unit||'')}</span></div></div>`;},
 bars:v=>{const mx=v.max||Math.max(...v.items.map(x=>x.v));return `<div class="vsbars">${v.items.map(x=>`<div class="vsbr"><span>${vsTx(x.t)}</span><div><i style="width:${Math.max(2,x.v/mx*100)}%;background:${vsT(x.tone)}"></i></div><b>${x.l??fmtN(x.v)+(v.unit?' '+esc(v.unit):'')}</b></div>`).join('')}</div>`;},
 split:v=>{const T=v.items.reduce((a,x)=>a+x.v,0);return `<div class="vssp"><div class="vsspb">${v.items.map(x=>`<i style="width:${x.v/T*100}%;background:${vsT(x.tone)}"></i>`).join('')}</div><div class="vsspl">${v.items.map(x=>`<span><i style="background:${vsT(x.tone)}"></i>${vsTx(x.t)} <b>${x.l??fmtN(x.v)+(v.unit?' '+esc(v.unit):'')}</b></span>`).join('')}</div></div>`;},
 formula:v=>`<div class="vsfm">${v.parts.map((p,i)=>`${i?`<span class="vsop">${esc((v.ops||[])[i-1]||'×')}</span>`:''}<div class="vsfp"><b>${vsTx(p.t)}</b>${p.s?`<small>${vsTx(p.s)}</small>`:''}</div>`).join('')}${v.res?`<span class="vsop">=</span><div class="vsfp vsres"><b>${vsTx(v.res.t)}</b>${v.res.s?`<small>${vsTx(v.res.s)}</small>`:''}</div>`:''}</div>`,
 icons:v=>`<div class="vsic" style="--n:${Math.min(4,v.items.length)}">${v.items.map(x=>`<div><span class="vse">${x.e}</span><b>${vsTx(x.t)}</b>${x.s?`<small>${vsTx(x.s)}</small>`:''}</div>`).join('')}</div>`,
 big:v=>`<div class="vsbig"><span>${v.e}</span><b>${vsTx(v.t)}</b>${v.s?`<small>${vsTx(v.s)}</small>`:''}</div>`,
 hist:v=>`<div class="vshi"><div class="vshb">${v.items.map(h=>`<i style="height:${Math.max(2,h)}%;background:${vsT(v.tone)}"></i>`).join('')}</div><div class="vsax"><span>siyah</span><span>beyaz</span></div>${v.t?`<b>${vsTx(v.t)}</b>`:''}</div>`,
 steps:v=>`<ol class="vsst">${v.items.map(x=>`<li><b>${vsTx(x.t)}</b>${x.s?`<small>${vsTx(x.s)}</small>`:''}</li>`).join('')}</ol>`};
const VSTYPES=Object.keys(VSR);
W.vis={top:true,html:s=>`<div class="vs">${(VSR[s.v&&s.v.type]||(()=>''))(s.v||{})}</div>`,bind:()=>{}};
