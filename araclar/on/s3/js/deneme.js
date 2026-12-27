// Deneme motoru: ders denemesi ve iki oturumlu tam deneme. Ekrandan bağımsızdır; araclar/test.mjs dener.
// Sınavın yapısı icerik/sinav-yapisi.json dosyasından gelir. Süre her zaman gerçek saatle ölçülür:
// oturumun başlangıç anı saklanır, kalan süre her bakışta yeniden hesaplanır.
import {net} from './motor.js';
import {turOzet} from './ek.js';
import {netPuan,gerekenNet,yaklasikPuan,SINAVLAR} from './hedef.js';
const DK=6e4;
export const HARF=['A','B','C','D'];
const karis=(a,r)=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=r()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};

/* ---------- soru ve şık düzeni ---------- */
// n soruluk doğru harf dizisi: harfler eşit dağılır (fark en çok 1), aynı harf art arda en çok 2 kez gelir.
export function harfSirasi(n,r=Math.random){
  for(let deneme=0;deneme<200;deneme++){
    const fazla=karis([0,1,2,3],r).slice(0,n%4),kalan=[0,1,2,3].map(h=>(n/4|0)+(fazla.includes(h)?1:0)),d=[];
    while(d.length<n){
      const uy=[0,1,2,3].filter(h=>kalan[h]&&!(d.at(-1)===h&&d.at(-2)===h));if(!uy.length)break;
      let x=r()*uy.reduce((a,h)=>a+kalan[h],0),sec=uy.at(-1);for(const h of uy){if((x-=kalan[h])<0){sec=h;break}}
      kalan[sec]--;d.push(sec)}
    if(d.length===n)return d}
  return Array.from({length:n},(_,i)=>i%4)}
// Ekrandaki şık sırası: `harf` konumunda doğru şık, öbürleri karışık.
export function sikSirasi(dogru,harf,r=Math.random){const y=karis([0,1,2,3].filter(i=>i!==dogru),r);y.splice(harf,0,dogru);return y}
// Ders denemesine soru seçer. havuz: [[{id,konu,basamak,...}]] her konu bir dizi. Üst basamak ve az görülen önce gelir,
// konular katman katman dağılır; odaktaki (sınavda takılınan) konulardan önce üçer soru alınır.
export function dersSec(havuz,adet,{odak=[],gordum={},r=Math.random}={}){
  const h=karis(havuz.filter(x=>x.length),r).map(l=>karis(l,r).sort((a,b)=>b.basamak-a.basamak||(gordum[a.id]||0)-(gordum[b.id]||0))),on=[],kat=[];
  for(const l of h)if(odak.includes(l[0].konu))on.push(...l.splice(0,3));
  for(let i=0;on.length+kat.flat().length<adet&&h.some(l=>l[i]);i++)kat.push(h.filter(l=>l[i]).map(l=>l[i]));
  const sec=[...on,...kat.flat()].slice(0,adet);
  // Aynı konu art arda gelmesin: her adımda en çok sorusu kalan, bir öncekinden farklı konu alınır.
  const g={};for(const q of karis(sec,r))(g[q.konu]??=[]).push(q);const d=[];
  while(d.length<sec.length){const a=karis(Object.values(g).filter(x=>x.length),r).sort((x,y)=>y.length-x.length),x=a.find(x=>x[0].konu!==d.at(-1)?.konu)||a[0];d.push(x.shift())}
  return d}

/* ---------- oturumlar ---------- */
// sorular: [{id,konu,ders}], sr: her sorunun ekrandaki şık sırası. Tam denemede dosyadaki sıra korunur.
export const oturumKur=({id,ad,dk,sorular,sr})=>{const n=sorular.length,b=v=>Array(n).fill(v);
  return {id,ad,dk,bas:0,son:0,q:sorular.map(q=>[q.id,q.konu,q.ders]),sr:sr||sorular.map(()=>[0,1,2,3]),c:b(null),im:b(0),el:b(0),sn:b(0),uy:[]}};
export const dagit=(sorular,r=Math.random)=>{const h=harfSirasi(sorular.length,r);return sorular.map((q,i)=>sikSirasi(q.dogru,h[i],r))};
export const denemeKur=({tur,kaynak='',ad,ders='',kapi=false,secmeli=false,tekrar=false,ot},t)=>{ot[0].bas=t;return {tur,kaynak,ad,ders,kapi,secmeli,tekrar,t,o:0,i:0,ot}};
// Deneme dosyasından tam deneme: dersler yapıdaki sırayla, oturum oturum gelir.
export const tamKur=(dosya,yapi,tekrar,t)=>denemeKur({tur:'tam',kaynak:dosya.id,ad:dosya.ad,tekrar,ot:yapi.oturum.map(o=>oturumKur({id:o.id,ad:o.ad,dk:o.dk,sorular:o.ders.flatMap(([d])=>dosya.ders[d].map(q=>({id:q.id,konu:q.konu,ders:d})))}))},t);
// Kâğıtta çözülen deneme: cevaplar oturum oturum taslakta birikir, sonuç ekranda çözülenle aynı yoldan çıkar. Süre bilinmez, 0 yazılır.
export const optikKur=(dosya,yapi,t)=>({t,c:yapi.oturum.map(o=>o.ders.flatMap(([d])=>dosya.ders[d].map(()=>null)))});
export function optikTam(f,dosya,yapi,tekrar,t){const y=tamKur(dosya,yapi,tekrar,t);y.kagit=true;y.o=y.ot.length-1;y.ot.forEach((o,i)=>{o.c=[...f.c[i]];o.bas=o.son=t;o.doldu=false});return y}
export const kalan=(o,t)=>Math.max(0,Math.min(o.dk*60,Math.ceil((o.bas+o.dk*DK-t)/1000)));
export const durum=y=>{const o=y.ot[y.o];return o.son?'bitti':o.bas?'soru':'mola'};
const kapat=(y,t,doldu)=>{const o=y.ot[y.o];o.son=t;o.doldu=doldu;if(y.o<y.ot.length-1){y.o++;y.i=0}};
// Süresi dolan oturumu kapatır (uygulama kapalıyken dolduysa da). Dönüş: soru | mola | bitti
export function ilerlet(y,t){const o=y.ot[y.o];if(o.bas&&!o.son&&kalan(o,t)<=0)kapat(y,o.bas+o.dk*DK,true);return durum(y)}
export function oturumBitir(y,t){if(ilerlet(y,t)==='soru')kapat(y,t,false);return durum(y)}
export function oturumBasla(y,t){const o=y.ot[y.o];if(!o.bas){o.bas=t;y.i=0}return durum(y)}
// Son 10 ve son 1 dakika uyarısı. Her eşik bir kez döner; atlanan büyük eşik sonradan gelmez.
export function uyari(o,t,esik=[10,1]){const k=kalan(o,t)/60;for(const e of [...esik].sort((a,b)=>a-b))if(k<=e&&e<o.dk){if(o.uy.includes(e))return 0;o.uy=[...new Set([...o.uy,...esik.filter(x=>x>=e)])];return e}return 0}
export const doluMu=(o,i)=>o.c[i]!=null;
export const sayim=o=>({n:o.q.length,dolu:o.c.filter(x=>x!=null).length,bos:o.c.filter(x=>x==null).length,im:o.im.filter(Boolean).length});

/* ---------- sonuç ---------- */
// bul(id) → soru. Sonuç satırı: [soru, konu, ders, cevap (null: boş), doğru mu, saniye]
export function sonucYap(y,bul){const s=[],ot=y.ot.map(o=>{let n=0;o.q.forEach(([id,konu,ders],i)=>{const q=bul(id);if(!q)return;n++;s.push([id,konu,ders,o.c[i],o.c[i]===q.dogru?1:0,Math.round(o.sn[i])])});const z=y.kagit?null:turOzet(o,i=>o.c[i]!=null&&o.c[i]===bul(o.q[i][0])?.dogru);return {id:o.id,ad:o.ad,dk:o.dk,n,sn:Math.round((o.son-o.bas)/1000),doldu:!!o.doldu,...(z?{tur:z}:{})}});
  return {t:y.ot.at(-1).son,tur:y.tur,kaynak:y.kaynak,ad:y.ad,ders:y.ders,secmeli:y.secmeli,tekrar:y.tekrar,...(y.kagit?{kagit:true}:{}),ot,s}}
const topla=(r,al)=>{const m=new Map();for(const x of r.s){const k=al(x);if(!m.has(k))m.set(k,{konu:x[1],ders:x[2],d:0,y:0,b:0,n:0});const z=m.get(k);z.n++;x[4]?z.d++:x[3]==null?z.b++:z.y++}return [...m.values()]};
export const dersTablo=r=>topla(r,x=>x[2]).map(({ders,d,y,b,n})=>({ders,d,y,b,n,net:net(d,y)}));
export const dersNet=r=>Object.fromEntries(dersTablo(r).map(x=>[x.ders,{d:x.d,y:x.y}]));
export const toplamNet=l=>Math.round(l.reduce((a,x)=>a+x.d-x.y/3,0)*100)/100;
// Konu haritası: %75 ve üstü yeşil, %40'ın altı kırmızı, arası sarı.
export const renk=({d,n})=>d/n>=.75?'yesil':d/n<.4?'kirmizi':'sari';
export const konuTablo=r=>topla(r,x=>x[1]).map(x=>({...x,renk:renk(x)}));
// Kaçan netin yaklaşık puan karşılığı en yüksek olan konu önce gelir.
export const kazanc=r=>konuTablo(r).filter(x=>x.d<x.n).map(x=>({...x,kacan:x.n-x.d,puan:(x.b+x.y*4/3)*netPuan(x.ders)})).sort((a,b)=>b.puan-a.puan||a.d/a.n-b.d/b.n);
// Hedefe göre durum. Puan hesabı hedef.js'dedir; burada yalnız onun sonucu kullanılır.
export function hedefDurum(d,r,sinav=SINAVLAR.lgs){const h=d.hedef?.puan,ilk=kazanc(r)[0]||null;if(!h)return {hedef:0,eksik:null,konu:ilk};const g=gerekenNet(h,sinav),t=dersTablo(r);
  if(r.tur==='tam'){const p=yaklasikPuan(dersNet(r),sinav);if(!p)return {hedef:h,eksik:null,konu:ilk};return {hedef:h,puan:p.puan,eksik:p.puan>=h?0:Math.max(1,Math.round((g.toplam-toplamNet(t))*10)/10),konu:ilk}}
  const x=g.ders.find(x=>x.ders===r.ders);if(r.tur!=='ders'||!x||t[0]?.n!==x.n)return {hedef:h,eksik:null,konu:ilk};
  return {hedef:h,gerek:x.net,eksik:Math.max(0,Math.round((x.net-t[0].net)*10)/10),konu:ilk}}
// Süre: soru başına ortalama, en çok zaman yiyen 3 soru, yanlış çıkan uzun sorular.
export function sureOzet(r){const l=[];let i=0;for(const o of r.ot)for(let k=0;k<o.n;k++,i++)l.push({i,hedef:o.n?o.dk*60/o.n:0,q:r.s[i][0],konu:r.s[i][1],ders:r.s[i][2],bos:r.s[i][3]==null,dogru:!!r.s[i][4],sn:r.s[i][5]});
  const bak=l.filter(x=>x.sn>0),sira=[...bak].sort((a,b)=>b.sn-a.sn);
  return {ort:bak.length?Math.round(bak.reduce((a,x)=>a+x.sn,0)/bak.length):0,hedef:Math.round(r.ot.reduce((a,o)=>a+o.dk*60,0)/Math.max(1,l.length)),uzun:sira.slice(0,3),uzunYanlis:sira.filter(x=>!x.dogru&&!x.bos&&x.sn>=Math.max(120,x.hedef*1.5)).slice(0,3)}}
// Sorunun ders içindeki numarası (gerçek kitapçıktaki gibi her ders 1'den başlar).
export const dersNo=(r,i)=>r.s.slice(0,i+1).filter(x=>x[2]===r.s[i][2]).length;
export const yanlislar=r=>r.s.filter(x=>!x[4]).map(([id,konu,ders])=>({id,konu,ders}));
export const SONUC_SINIR=30;
// Sonucu kaydeder. Tam deneme, dışarıdan girilen denemelerin yanına da yazılır; ikinci kez çözülen "tekrar" olur.
export function sonucKaydet(d,r){d.sonuclar.push(r);d.sonuclar=d.sonuclar.slice(-SONUC_SINIR);
  if(r.tur==='tam'){const konular=kazanc(r).filter(x=>x.renk!=='yesil'&&d.islenen[x.konu]!==false).slice(0,4).map(x=>x.konu);d.deneme.push({t:r.t,ad:r.ad,ders:dersNet(r),konular,sonuc:r.t,...(r.tekrar?{tekrar:true}:{})});d.gorulen[r.kaynak]=r.t}return r}
// Yarıda bırakılan tam denemenin soruları görülmüştür; sonraki çözüm tekrar sayılır.
export function denemeBirak(d,t){const y=d.denemeYarim;if(y?.tur==='tam'&&y.ot.some(o=>o.c.some(x=>x!=null)))d.gorulen[y.kaynak]=t;d.denemeYarim=null}
// Gelişim grafiği: tekrarlar girmez. Ders verilirse ders denemeleri, verilmezse tam denemeler.
export const gelisim=(d,ders)=>d.deneme.filter(x=>!x.tekrar&&x.ders?.[ders]).map(x=>({t:x.t,ad:x.ad,net:net(x.ders[ders].d,x.ders[ders].y)}));
export const dersGelisim=(d,ders)=>d.sonuclar.filter(r=>r.tur==='ders'&&r.ders===ders&&!r.secmeli&&!r.tekrar).map(r=>({t:r.t,ad:r.ad,net:dersTablo(r)[0]?.net??0}));

/* ---------- kayıt ---------- */
const nes=o=>!!o&&typeof o==='object'&&!Array.isArray(o),say=Number.isFinite,met=s=>typeof s==='string';
const uclu=x=>Array.isArray(x)&&x.length===3&&x.every(met),sik=v=>v===null||[0,1,2,3].includes(v),sirali=a=>Array.isArray(a)&&a.length===4&&[...a].sort().join()==='0,1,2,3';
const otSaglam=o=>nes(o)&&say(o.dk)&&o.dk>0&&say(o.bas)&&say(o.son)&&Array.isArray(o.q)&&o.q.length>0&&o.q.every(uclu)&&['sr','c','im','el','sn'].every(a=>Array.isArray(o[a])&&o[a].length===o.q.length)&&o.sr.every(sirali)&&o.c.every(sik)&&o.sn.every(say)&&Array.isArray(o.uy);
export const yarimSaglam=y=>nes(y)&&['tam','ders','yanlis'].includes(y.tur)&&['kaynak','ad','ders'].every(a=>met(y[a]))&&Array.isArray(y.ot)&&y.ot.length>0&&y.ot.every(otSaglam)&&Number.isInteger(y.o)&&!!y.ot[y.o]&&y.ot[0].bas>0;
const optikSaglam=f=>nes(f)&&say(f.t)&&Array.isArray(f.c)&&f.c.length>0&&f.c.every(c=>Array.isArray(c)&&c.every(sik));
const sonucSaglam=r=>nes(r)&&say(r.t)&&['tam','ders','yanlis'].includes(r.tur)&&['kaynak','ad','ders'].every(a=>met(r[a]))&&Array.isArray(r.ot)&&r.ot.every(o=>nes(o)&&say(o.dk)&&say(o.n)&&say(o.sn))&&Array.isArray(r.s)&&r.s.length>0&&r.s.every(x=>Array.isArray(x)&&x.length===6&&x.slice(0,3).every(met)&&sik(x[3])&&say(x[5]))&&r.ot.reduce((a,o)=>a+o.n,0)===r.s.length;
// 1.3'te yarım kalan "Sınav gibi" sınavı ders denemesine çevirir. Eski sınavın saati yalnız ekran açıkken işliyordu;
// geçen süre aynen sayılır, ama en az 5 dakika kalır ki güncelleme kimsenin sınavını kapatmasın.
export function gecis(b,t){const e=b.sinavYarim;if(!e?.sinav)return b;b.sinavYarim=null;if(b.denemeYarim||!e.sr.every(sirali)||!e.c.every(sik)||!met(e.ders))return b;
  const n=e.q.length,dk=Math.max(5,Math.ceil(n*(e.ders==='matematik'?2:1.5))),kal=Math.max(5,dk-(say(e.gecen)?e.gecen/DK:0));
  const o=oturumKur({id:e.ders,ad:'',dk,sr:e.sr,sorular:e.q.map(([id,konu])=>({id,konu,ders:e.ders}))});o.c=[...e.c];
  b.denemeYarim=denemeKur({tur:'ders',ad:'Ders denemesi',ders:e.ders,kapi:!!e.kapi,ot:[o]},t-(dk-kal)*DK);b.denemeYarim.i=Number.isInteger(e.i)&&e.i>=0&&e.i<n?e.i:0;return b}
export function denemeOnar(b,t=Date.now()){if(!yarimSaglam(b.denemeYarim))b.denemeYarim=null;else{const y=b.denemeYarim;if(!(Number.isInteger(y.i)&&y.i>=0&&y.i<y.ot[y.o].q.length))y.i=0}
  b.optik=Object.fromEntries(Object.entries(b.optik).filter(([,f])=>optikSaglam(f)));
  b.sonuclar=b.sonuclar.filter(sonucSaglam);b.gorulen=Object.fromEntries(Object.entries(b.gorulen).filter(([,v])=>say(v)));return gecis(b,t)}
