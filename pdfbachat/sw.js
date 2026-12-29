// Built by _src/build.mjs. Pages and scripts: network first, saved copy when offline. Engines and fonts: saved copy first.
const C="pdfbachat-ee6245e4",VEN="pdfbachat-engines-1",B="/pdfbachat/";
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(["","tools.json","assets/all.css?v=ee6245e4","assets/app.js?v=ee6245e4","assets/size.js?v=ee6245e4","assets/strong.js?v=ee6245e4","assets/tool.js","assets/lib/core.js","assets/lib/langs.js","assets/lib/ui.js","assets/lib/awake.js","assets/lib/stop.js","assets/lib/unsaved.js","assets/lib/time-left.js","assets/lib/fix.js","assets/home.js","assets/tasks.js","assets/lib/steps.js","assets/fonts/gabarito-latin-wght-normal.woff2","assets/favicon.svg"].map(u=>B+u))))});
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith("pdfbachat-")&&x!==C&&x!==VEN).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const r=e.request,u=new URL(r.url);if(r.method!=="GET"||u.origin!==location.origin||!u.pathname.startsWith(B))return;
const ven=/\/assets\/(vendor|fonts)\//.test(u.pathname),put=(n,x)=>{if(x.ok&&x.status===200){const k=x.clone();e.waitUntil(caches.open(n).then(c=>c.put(r,k)))}return x};
if(ven)e.respondWith(caches.match(r).then(h=>h||fetch(r).then(x=>put(VEN,x))));
else e.respondWith(fetch(r).then(x=>put(C,x)).catch(()=>caches.match(r,{ignoreSearch:true}).then(h=>h||(r.mode==="navigate"?caches.match(B):Response.error()))))});
