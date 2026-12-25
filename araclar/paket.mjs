// Yeni sürüm kurulunca açık sayfalara haber verir; haberi bilmeyen eski sayfayı kendisi yeniler.
// sw.js dosyasını üretir: dosya listesi + içerikten hesaplanan sürüm. İçerik ya da kod değişince çalıştır.
import fs from 'node:fs';import crypto from 'node:crypto';
const l=['index.html','stil.css','manifest.webmanifest','ikon.svg','ikon-192.png','ikon-512.png',...['js','font','icerik'].flatMap(d=>fs.readdirSync(d).map(f=>d+'/'+f))].sort();
const h=crypto.createHash('sha256');l.forEach(f=>h.update(f).update(fs.readFileSync(f)));const s=h.digest('hex').slice(0,10);
fs.writeFileSync('sw.js',`// Bu dosya araclar/paket.mjs ile üretilir.
const AD='sira-bende-${s}',L=${JSON.stringify(['./',...l])};
self.addEventListener('install',e=>e.waitUntil(caches.open(AD).then(c=>c.addAll(L.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('sira-bende-')&&x!==AD).map(x=>caches.delete(x)))).then(()=>self.clients.claim()).then(()=>self.clients.matchAll({type:'window'})).then(l=>Promise.all(l.map(c=>new Promise(r=>{const k=new MessageChannel();let ok=0;setTimeout(()=>{if(!ok)c.navigate(c.url).catch(()=>{});r()},1500);k.port1.onmessage=()=>{ok=1;r()};c.postMessage({yeniSurum:1},[k.port2])}))))));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||/\\/(araclar|video)\\//.test(u.pathname))return;e.respondWith(caches.open(AD).then(async c=>await c.match(e.request,{ignoreSearch:true})||(e.request.mode==='navigate'&&await c.match('./'))||fetch(e.request)))});
`);console.log('sw.js:',s,l.length,'dosya,',(l.reduce((a,f)=>a+fs.statSync(f).size,0)/1048576).toFixed(2),'MB');
