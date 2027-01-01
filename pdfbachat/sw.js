// Built by _src/build.mjs. Each version of the site has a store of its own, and only files with the right fingerprint go in, so old and new parts never mix. Engines and fonts have one store for all versions.
// Pages: network first, saved copy when nothing answers. Scripts and styles: from the store of the version the page belongs to. The third store holds notes: which tools were made ready, and which open page has another version than this one.
const V="e464ac65",NO=295,DAY="2027-01-01",C="pdfbachat-"+V,VEN="pdfbachat-engines-1",NOTE="pdfbachat-engines-0",B="/pdfbachat/",LIST="12899585c6ae",HEX=/^pdfbachat-([0-9a-f]{8})$/;
const isVen=p=>/^assets\/(vendor|fonts)\//.test(p),at=(n,p)=>caches.match(B+p,{cacheName:n,ignoreVary:true}),json=async(n,p,d)=>{try{const r=await at(n,p);return r?await r.json():d}catch{return d}};
const put=async(n,p,b,t)=>(await caches.open(n)).put(B+p,new Response(b,{headers:{"content-type":t||"","content-length":String(b.byteLength)}}));
const hash=async b=>[...new Uint8Array(await crypto.subtle.digest("SHA-256",b))].slice(0,6).map(x=>x.toString(16).padStart(2,"0")).join("");
const verOf=t=>/app\.js\?v=([0-9a-f]{8})/.exec(t)?.[1],right=async(b,h)=>h?await hash(b)===h:verOf(new TextDecoder().decode(b))===V;
// Gives up when no answer has begun after a while: some networks say nothing at all.
const net=(r,o={},ms=20000)=>{const a=new AbortController,t=setTimeout(()=>a.abort(),ms);return fetch(r,{...o,signal:a.signal}).finally(()=>clearTimeout(t))};
async function got(p,h){for(const cache of["default","reload"]){const x=await net(B+p+(h&&/^assets\/(all\.css|app\.js|size\.js|strong\.js|lib\/(?:(?:stamps|simple|fold|ink|works|words|table)\.css|(?:fold|ink|works|words|table)\.js))$/.test(p)?"?v="+V:""),{cache});if(!x.ok)throw new Error(p+" "+x.status);const b=await x.arrayBuffer();if(await right(b,h))return[b,x.headers.get("content-type")]}throw new Error(p+" is of another version")}
let M;const list=()=>M||=(async()=>{let m=await json(C,"offline.json");if(!m){const[b,t]=await got("offline.json",LIST);await put(C,"offline.json",b,t);m=JSON.parse(new TextDecoder().decode(b))}m.by=new Map(m.files.map(f=>[f[0],f[1]]));return m})().catch(e=>{M=null;throw e});
/* Which page has which version. A page that is not listed has this one. */
let T;const tabs=()=>T||=json(NOTE,"offline-tabs",{}),keep=t=>put(NOTE,"offline-tabs",new TextEncoder().encode(JSON.stringify(t)),"application/json").catch(()=>{}); // with no room left the note stays in memory, and the page still opens
const young=new Map,mark=async(id,v)=>{if(!id)return;young.set(id,Date.now());const t=await tabs();if((t[id]||V)===v)return;if(v===V)delete t[id];else t[id]=v;await keep(t)};
/* A new version: its own parts, and those of every tool that was made ready, are fetched before the old ones go. If one is missing, the old version stays whole and in charge. */
self.addEventListener("install",e=>e.waitUntil((async()=>{
const m=await list(),want=new Map,add=(p,h)=>want.set(p,h);for(const i of m.core)add(m.files[i][0],m.files[i][1]);
if(await caches.has(NOTE))for(const r of await(await caches.open(NOTE)).keys()){if(!r.url.includes("/offline-ready/"))continue;const n=await json(NOTE,new URL(r.url).pathname.slice(B.length)),t=n&&m.tools[n.id];if(!t)continue;
for(const i of[...m.base,...m.pdf,...t.parts])add(m.files[i][0],m.files[i][1]);for(const p of n.more)if(m.by.has(p))add(p,m.by.get(p));add(n.page,"")}
const olds=(await caches.keys()).filter(k=>HEX.test(k)&&k!==C),OWN=["assets/lib/stamps.css","assets/lib/simple.css","assets/lib/fold.css","assets/lib/ink.css","assets/lib/works.css","assets/lib/words.css","assets/lib/table.css","assets/lib/simple.js","assets/lib/fold.js","assets/lib/ink.js","assets/lib/works.js","assets/lib/words.js","assets/lib/table.js"];for(const own of OWN)for(const o of olds)if(m.by.has(own)&&await at(o,own))add(own,m.by.get(own)); // a theme in a file of its own goes along if it was used
const q=[...want];
await Promise.all(Array.from({length:6},async()=>{while(q.length){const[p,h]=q.shift(),n=isVen(p)?VEN:C,had=await at(n,p);if(had&&(n===C||await hash(await had.arrayBuffer())===h))continue;let ok=false;
if(h&&n===C)for(const o of olds){const r=await at(o,p);if(!r)continue;const b=await r.arrayBuffer();if(await hash(b)===h){await put(C,p,b,r.headers.get("content-type"));ok=true;break}}
if(!ok){const x=await got(p,h).catch(e=>{if(!h&&e.message===p+" 404")return;q.length=0;throw e});if(x)await put(n,p,...x)} /* a page that is gone must not hold up every later version */}}));
self.skipWaiting()})()));
/* Pages that are still open keep the store of their version. */
async function sweep(all){const t=await tabs(),live=new Set((await self.clients.matchAll({type:"window",includeUncontrolled:true})).map(w=>w.id)),n=Object.keys(t).length;for(const id in t)if(!live.has(id)&&!(Date.now()-young.get(id)<60000))delete t[id];if(Object.keys(t).length<n)await keep(t);const use=new Set(Object.values(t)),was=await json(NOTE,"offline-versions",[]);for(const k of await caches.keys()){const v=HEX.exec(k)?.[1];if(v&&v!==V&&!use.has(v)&&(all||was.includes(v)))await caches.delete(k)}}
self.addEventListener("activate",e=>e.waitUntil((async()=>{
const was=await json(NOTE,"offline-versions",[]),old=was.filter(v=>v!==V).at(-1),any=(await caches.keys()).some(k=>HEX.test(k)&&k!==C),t=await tabs(),live=await self.clients.matchAll({type:"window",includeUncontrolled:true}),n={};
for(const w of live){const v=t[w.id]||(old||(any?"net":V));if(v!==V)n[w.id]=v}T=n;await keep(n);
await put(NOTE,"offline-versions",new TextEncoder().encode(JSON.stringify([...was.filter(v=>v!==V),V].slice(-6))),"application/json").catch(()=>{});
for(const k of await caches.keys())if(/^pdfbachat-engines-\d+$/.test(k)&&k!==VEN&&k!==NOTE)await caches.delete(k);
const m=await list().catch(()=>0);if(m&&await caches.has(VEN)){const c=await caches.open(VEN);for(const r of await c.keys()){const h=m.by.get(new URL(r.url).pathname.slice(B.length));if(h&&await hash(await(await c.match(r)).arrayBuffer())!==h)await c.delete(r)}}
await sweep(true);await self.clients.claim()})()));
self.addEventListener("message",e=>{const d=e.data||{};if(d.v)e.waitUntil(mark(e.source?.id,d.v).then(async()=>{const p=new URL(e.source.url).pathname.slice(B.length).replace(/index\.html$/,"");if(d.v===V&&!await at(C,p)){const[b,t]=await got(p,"");await put(C,p,b,t)}}).catch(()=>{}));if(d.ask&&e.ports[0]){e.ports[0].postMessage(d.ask===2?{v:V,no:NO}:V);if(d.take)self.clients.claim().catch(()=>{})}});
async function page(e,p){
// "no-cache": asks the site if the page is still the newest. Its answers may be ten minutes old otherwise, and an old start page stood beside new tools.
const saved=await at(C,p),seen=async r=>{if(!r.ok||!/html/.test(r.headers.get("content-type")||""))return r;const b=await r.clone().arrayBuffer(),v=verOf(new TextDecoder().decode(b));if(v)await mark(e.resultingClientId,v);if(v===V)e.waitUntil(put(C,p,b,r.headers.get("content-type")));return r},x=fetch(e.request,{cache:"no-cache"}).then(seen);
try{return await(saved?Promise.race([x,new Promise((_,no)=>setTimeout(()=>no(new Error("slow")),6000))]):x)}catch{x.catch(()=>{});if(!saved)try{return await seen(await fetch(e.request,{cache:"only-if-cached",mode:"same-origin"}))}catch{}await mark(e.resultingClientId,V);return saved||await at(C,"")||Response.error()}}
async function part(e,p,v){
const id=e.clientId,own=v||(id&&(await tabs())[id])||V;
if(own!==V)return(own!=="net"&&await at("pdfbachat-"+own,p))||net(e.request,{cache:"no-cache"}); // the browser may still hold the file of another version
const h=await at(C,p);if(h)return h;let m;try{m=await list()}catch{return net(e.request)}
const f=m.by.get(p),r=await net(e.request);if(!f||!r.ok)return r;const b=await r.clone().arrayBuffer();if(await right(b,f)){e.waitUntil(put(C,p,b,r.headers.get("content-type")));return r}
return got(p,f).then(([b,t])=>{e.waitUntil(put(C,p,b,t));return new Response(b,{headers:{"content-type":t||""}})},()=>r)}
/* An engine or a font is kept only when it has the right fingerprint. A sign-in page of a network can answer with 200 in its place, and a kept one would stop the tools for good. */
const wary=new Set;async function engine(e,p){const h=await at(VEN,p);if(h)return h;const again=wary.has(p),x=await net(e.request,again?{cache:"reload"}:{});if(x.status!==200)return x;
if(/text\/html/.test(x.headers.get("content-type")||"")){wary.add(p);if(again)return Response.error();const y=await net(e.request,{cache:"reload"});if(y.status!==200||/text\/html/.test(y.headers.get("content-type")||""))return Response.error();return store(e,p,y)}return store(e,p,x)}
function store(e,p,x){const k=x.clone();e.waitUntil((async()=>{const m=await list(),want=m.by.get(p),b=await k.arrayBuffer();if(want&&await hash(b)!==want){wary.add(p);return}wary.delete(p);await put(VEN,p,b,x.headers.get("content-type"))})().catch(()=>{}));return x}
self.addEventListener("fetch",e=>{const r=e.request,u=new URL(r.url);if(r.method!=="GET"||u.origin!==location.origin||!u.pathname.startsWith(B)||r.headers.has("x-part"))return;
const p=u.pathname.slice(B.length).replace(/(^|\/)index\.html$/,"$1");
if(r.mode==="navigate"){e.respondWith(page(e,p));e.waitUntil(sweep())}
else if(isVen(p))e.respondWith(engine(e,p));
else e.respondWith(part(e,p,/^[0-9a-f]{8}$/.test(u.searchParams.get("v")||"")?u.searchParams.get("v"):""))});
