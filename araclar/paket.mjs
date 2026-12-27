// Yeni sürüm kurulunca açık sayfalara haber verir; haberi bilmeyen eski sayfayı kendisi yeniler.
// sw.js dosyasını üretir: dosya listesi (her dosyanın özetiyle) + içerikten hesaplanan sürüm. İçerik ya da kod değişince çalıştır.
// Güncellemede yalnız değişen dosya iner: eski paketin listesinde özeti aynı olan dosya eski paketten kopyalanır, bulunamazsa indirilir.
import fs from 'node:fs';import crypto from 'node:crypto';import {pathToFileURL} from 'node:url';import {sayiYaz} from './sayi.mjs';
export const kurucu=()=>`const Lm=new Map(L);
async function eskiPaket(){for(const k of (await caches.keys()).filter(x=>x.startsWith('sira-bende-')&&x!==AD).reverse()){const c=await caches.open(k),m=await c.match('paket-listesi');if(m)try{return [c,new Map(await m.json())]}catch{}}return [null,new Map()]}
async function kur(){const c=await caches.open(AD),[e,el]=await eskiPaket(),sira=[...Lm];
  const bir=async([u,h])=>{const v=e&&el.get(u)===h&&await e.match(u);if(v)return c.put(u,v);const r=await fetch(new Request(u,{cache:'reload'}));if(!r.ok)throw new Error(u);return c.put(u,r)};
  await Promise.all(Array.from({length:8},async()=>{while(sira.length)await bir(sira.shift())}));
  await c.put('paket-listesi',new Response(JSON.stringify(L)))}`;
export function paket(){sayiYaz();
  const l=['index.html','stil.css','manifest.webmanifest','ikon.svg','ikon-192.png','ikon-512.png',...['js','font','icerik'].flatMap(d=>fs.readdirSync(d).map(f=>d+'/'+f))].sort();
  const oz=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex').slice(0,10),L=[['./',oz('index.html')],...l.map(f=>[f,oz(f)])],s=crypto.createHash('sha256').update(JSON.stringify(L)).digest('hex').slice(0,10);
  fs.writeFileSync('sw.js',`// Bu dosya araclar/paket.mjs ile üretilir.
const AD='sira-bende-${s}',L=${JSON.stringify(L)};
${kurucu()}
self.addEventListener('install',e=>e.waitUntil(kur().then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('sira-bende-')&&x!==AD).map(x=>caches.delete(x)))).then(()=>self.clients.claim()).then(()=>self.clients.matchAll({type:'window'})).then(l=>Promise.all(l.map(c=>new Promise(r=>{const k=new MessageChannel();let ok=0;setTimeout(()=>{if(!ok)c.navigate(c.url).catch(()=>{});r()},1500);k.port1.onmessage=()=>{ok=1;r()};c.postMessage({yeniSurum:1},[k.port2])}))))));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||/\\/(araclar|video)\\//.test(u.pathname))return;e.respondWith(caches.open(AD).then(async c=>await c.match(e.request,{ignoreSearch:true})||(e.request.mode==='navigate'&&await c.match('./'))||fetch(e.request)))});
`);
  return `sw.js: ${s} ${l.length} dosya, ${(l.reduce((a,f)=>a+fs.statSync(f).size,0)/1048576).toFixed(2)} MB`}
if(import.meta.url===pathToFileURL(process.argv[1]||'').href)console.log(paket());
