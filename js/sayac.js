// Adsız kullanım sayısı: hangi uygulama, ders ya da oyun açıldı, hangi soru yanlış yapıldı. Ad, yazılan cevap, not, net, fotoğraf GİTMEZ.
// Çerez ve dış kod yok: yalnız GoatCounter'ın 1 piksellik adresi çağrılır (cepatolye.goatcounter.com). İnternet yoksa sırada bekler.
// Yalnız yayındaki adreste çalışır; geliştirici ekranında, otomatik denemede ve kapatılınca susar.
let sus=()=>false;export const susma=f=>{sus=f};
const AD="sira-bende",K=AD+".sayac",U="https://cepatolye.goatcounter.com/count",EN=60,gordu=new Set();let d={kapali:0,q:[]},mesgul=0;
try{const x=JSON.parse(localStorage.getItem(K));if(x&&Array.isArray(x.q))d=x}catch(e){}
const sakla=()=>{try{localStorage.setItem(K,JSON.stringify(d))}catch(e){}},uygun=()=>!d.kapali&&location.hostname==="cepatolye.github.io"&&!navigator.webdriver&&!(sus());
const akit=()=>{if(mesgul||!d.q.length||navigator.onLine===false||!uygun())return;mesgul=1;const [p,t]=d.q[0],i=new Image(),son=ok=>{i.onload=i.onerror=null;if(ok){d.q.shift();sakla()}setTimeout(()=>{mesgul=0;if(ok)akit()},ok?700:30000)};
 i.referrerPolicy="no-referrer";i.onload=()=>son(1);i.onerror=()=>son(0);i.src=U+"?p="+encodeURIComponent(p)+"&t="+encodeURIComponent(t)+(p[0]==="/"?"":"&e=true")+"&rnd="+Math.random().toString(36).slice(2)};
const ekle=(p,t)=>{const g=new Date().toDateString()+p;if(!uygun()||gordu.has(g))return;gordu.add(g);d.q.push([p,t]);d.q=d.q.slice(-EN);sakla();akit()};
export const yaz=(yol,ad)=>ekle(AD+"/"+yol,String(ad||yol).slice(0,80)),acik=()=>!d.kapali,ayarla=a=>{d={kapali:a?0:1,q:[]};sakla()};
setTimeout(()=>{ekle("/"+AD,"Açılış");if(globalThis.matchMedia?.("(display-mode: standalone)")?.matches)yaz("kurulu","Telefona kurulu açılış")},1500);addEventListener("online",akit);
