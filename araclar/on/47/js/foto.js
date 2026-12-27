// Soru defterindeki fotoğraflar: yalnız bu telefonda, IndexedDB'de durur. Hiçbir yere gönderilmez.
// Fotoğraf her zaman yeniden çizilip JPEG yapılır; konum, tarih, telefon modeli gibi gizli bilgiler bu sırada kaybolur.
import {olcekle} from './sorum.js';
const AMBAR='foto';
export const doluMu=e=>e?.name==='QuotaExceededError'||e?.inner?.name==='QuotaExceededError';
export function fotoDepo(ad){let vt=null;
  const ac=()=>vt??=new Promise((r,k)=>{if(!('indexedDB'in globalThis))return k(new Error('IndexedDB yok'));const i=indexedDB.open(ad,1);i.onupgradeneeded=()=>i.result.createObjectStore(AMBAR);i.onsuccess=()=>{i.result.onversionchange=()=>{i.result.close();vt=null};r(i.result)};i.onerror=()=>{vt=null;k(i.error)};i.onblocked=()=>{vt=null;k(new Error('depo meşgul'))}});
  const is=async(kip,f)=>{const v=await ac();return new Promise((r,k)=>{const t=v.transaction(AMBAR,kip),s=f(t.objectStore(AMBAR));t.oncomplete=()=>r(s?.result);t.onerror=t.onabort=()=>k(t.error||s?.error||new Error('depo'))})};
  return {koy:(id,b)=>is('readwrite',s=>s.put(b,+id)),al:id=>is('readonly',s=>s.get(+id)),sil:id=>is('readwrite',s=>s.delete(+id)),bosalt:()=>is('readwrite',s=>s.clear()),
    anahtarlar:()=>is('readonly',s=>s.getAllKeys()),async boyut(){let n=0;for(const b of await is('readonly',s=>s.getAll())||[])n+=b?.size||0;return n}}}
const tuval=(g,y)=>{const c=document.createElement('canvas');c.width=g;c.height=y;return c};
const resimAc=dosya=>new Promise((r,k)=>{const u=URL.createObjectURL(dosya),i=new Image();i.onload=()=>{URL.revokeObjectURL(u);r(i)};i.onerror=()=>{URL.revokeObjectURL(u);k(new Error('resim açılamadı'))};i.src=u});
// Telefonun çektiği büyük fotoğrafı çalışma boyuna indirir; yönünü tarayıcı düzeltir.
export async function fotoAc(dosya,en=2600){const r=await resimAc(dosya),[g,y]=olcekle(r.naturalWidth,r.naturalHeight,en),c=tuval(g,y);const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,g,y);x.drawImage(r,0,0,g,y);return c}
export function dondur(c){const n=tuval(c.height,c.width),x=n.getContext('2d');x.translate(n.width,0);x.rotate(Math.PI/2);x.drawImage(c,0,0);return n}
// kare: [sol, üst, sağ, alt], 0-1 arası
export function kirp(c,[a,b,s,t]){const g=Math.max(1,Math.round((s-a)*c.width)),y=Math.max(1,Math.round((t-b)*c.height)),[G,Y]=olcekle(g,y),n=tuval(G,Y);n.getContext('2d').drawImage(c,a*c.width,b*c.height,g,y,0,0,G,Y);return n}
export const jpeg=(c,k=.82)=>new Promise((r,h)=>c.toBlob(b=>b?r(b):h(new Error('JPEG olmadı')),'image/jpeg',k));
export const veriUrl=b=>new Promise((r,k)=>{const f=new FileReader();f.onload=()=>r(f.result);f.onerror=()=>k(f.error);f.readAsDataURL(b)});
export function veriBlob(u){const [bas,ic]=u.split(','),s=atob(ic),a=new Uint8Array(s.length);for(let i=0;i<s.length;i++)a[i]=s.charCodeAt(i);return new Blob([a],{type:bas.slice(5).split(';')[0]})}
// Kırpma çerçevesi: köşelerden çekilir, içinden taşınır; klavyeyle ok tuşları da çalışır.
export function kirpici(el,c){const k=[0,0,1,1],EN=.08;el.innerHTML='<div class="kirp"><div class="kirpcerceve"><button class="kose" data-k="0,1" aria-label="Sol üst köşe"></button><button class="kose" data-k="2,1" aria-label="Sağ üst köşe"></button><button class="kose" data-k="0,3" aria-label="Sol alt köşe"></button><button class="kose" data-k="2,3" aria-label="Sağ alt köşe"></button></div></div>';
  const kap=el.firstChild,cer=kap.firstChild;c.className='kirptuval';kap.prepend(c);const ciz=()=>{cer.style.left=k[0]*100+'%';cer.style.top=k[1]*100+'%';cer.style.right=(1-k[2])*100+'%';cer.style.bottom=(1-k[3])*100+'%'};
  const oyna=(i,v)=>{k[i]=i<2?Math.max(0,Math.min(k[i+2]-EN,v)):Math.min(1,Math.max(k[i-2]+EN,v))};
  let s=null;kap.onpointerdown=e=>{const h=e.target.closest('.kose');if(!h&&!e.target.closest('.kirpcerceve'))return;e.preventDefault();kap.setPointerCapture(e.pointerId);s={h:h?h.dataset.k.split(',').map(Number):null,x:e.clientX,y:e.clientY,k:[...k]}};
  kap.onpointermove=e=>{if(!s)return;const r=kap.getBoundingClientRect(),dx=(e.clientX-s.x)/r.width,dy=(e.clientY-s.y)/r.height;if(s.h){oyna(s.h[0],s.k[s.h[0]]+dx);oyna(s.h[1],s.k[s.h[1]]+dy)}else{const g=s.k[2]-s.k[0],y=s.k[3]-s.k[1];k[0]=Math.max(0,Math.min(1-g,s.k[0]+dx));k[2]=k[0]+g;k[1]=Math.max(0,Math.min(1-y,s.k[1]+dy));k[3]=k[1]+y}ciz()};
  kap.onpointerup=kap.onpointercancel=()=>s=null;
  cer.querySelectorAll('.kose').forEach(h=>h.onkeydown=e=>{const [a,b]=h.dataset.k.split(',').map(Number),d={ArrowLeft:[a,-.02],ArrowRight:[a,.02],ArrowUp:[b,-.02],ArrowDown:[b,.02]}[e.key];if(!d)return;e.preventDefault();oyna(d[0],k[d[0]]+d[1]);ciz()});ciz();
  return {kare:()=>[...k],sifirla(){k.splice(0,4,0,0,1,1);ciz()}}}
