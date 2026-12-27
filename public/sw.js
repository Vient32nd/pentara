// Giữ hình, mô hình, âm thanh trên máy người chơi; mạng chập chờn thì tự tải lại.
const C='pt1',RX=/^\/(art|hero|kit|snd|g)\/.+\.(webp|png|bin)$/,Z=ms=>new Promise(r=>setTimeout(r,ms));
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
async function get(q,e){
  const u=new URL(q.url);u.searchParams.delete('r');const k=u.href;let c=null;
  try{c=await caches.open(C);const h=await c.match(k);if(h)return h}catch(x){}
  let last;
  for(let i=0;i<5;i++){
    try{const r=await fetch(i>1?new Request(k,{cache:'reload'}):k);
      if(r.ok&&!r.redirected&&!/text\/html/.test(r.headers.get('content-type')||'')){if(c){const d=r.clone();e.waitUntil((async()=>{try{await c.delete(k,{ignoreSearch:true});await c.put(k,d)}catch(x){}})())}return r}
      last=r;if(r.status<500&&r.status!==429&&r.status!==408)return r}catch(x){last=null}
    await Z(300*2**i)}
  return last||Response.error();
}
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method==='GET'&&u.origin===location.origin&&RX.test(u.pathname))e.respondWith(get(q,e))});
