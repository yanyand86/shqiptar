/* Shqip! service worker — cache-first, offline-ready */
const V="shqip-v2";
const CORE=["./","./index.html","./manifest.webmanifest",
 "./icons/icon.svg","./icons/icon-192.png","./icons/icon-512.png",
 "./icons/icon-maskable-512.png","./icons/apple-touch-icon.png"];
self.addEventListener("install",e=>{
 e.waitUntil(caches.open(V).then(c=>Promise.allSettled(CORE.map(u=>c.add(u)))).then(()=>self.skipWaiting()));
});
self.addEventListener("activate",e=>{
 e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
self.addEventListener("fetch",e=>{
 const req=e.request;
 if(req.method!=="GET"||!req.url.startsWith(self.location.origin))return;
 if(req.mode==="navigate"){
  /* network-first for the page itself: updates land without cache bumps */
  e.respondWith(fetch(req).then(res=>{
   if(res&&res.ok){const cp=res.clone();caches.open(V).then(c=>c.put("./index.html",cp));}
   return res;
  }).catch(()=>caches.match("./index.html",{ignoreSearch:true})));
  return;
 }
 e.respondWith(
  caches.match(req,{ignoreSearch:true}).then(hit=>hit||fetch(req).then(res=>{
   if(res&&res.ok){const cp=res.clone();caches.open(V).then(c=>c.put(req,cp));}
   return res;
  }).catch(()=>undefined))
 );
});
