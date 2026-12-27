// Soru defterim: öğrencinin kendi eklediği (fotoğraf ya da yazı) ve kendi yazdığı sorular.
// Ekrandan bağımsızdır; araclar/test.mjs dener. Fotoğrafın kendisi burada durmaz, foto.js'deki depodadır.
import {GUN,gunNo} from './motor.js';
// Soru 1, 3 ve 7 gün sonra geri gelir. Üçünde de çözülürse kapanır; çözülemezse yarın yeniden gelir.
export const ARALIK=[1,3,7];
export const TUR=['foto','yazi','kendi'];
const kisalt=(s,n)=>String(s??'').trim().slice(0,n);
const temiz=x=>({ders:x.ders,konu:x.konu,metin:kisalt(x.metin,2000),sik:Array.isArray(x.sik)&&x.sik.some(s=>kisalt(s,300))?[0,1,2,3].map(i=>kisalt(x.sik[i],300)):null,
  dogru:[0,1,2,3].includes(x.dogru)?x.dogru:null,not:kisalt(x.not,600),tuzak:Array.isArray(x.tuzak)?[0,1,2,3].map(i=>kisalt(x.tuzak[i],200)):null});
export function sorumEkle(d,x,t){let id=t;while(d.sorum.some(s=>s.id===id))id++;const s={id,t,tur:x.tur,...temiz(x),ok:0,kez:0,sonra:x.tur==='kendi'?0:t+ARALIK[0]*GUN,sonOk:0,bitti:0};d.sorum.push(s);return s}
export const sorumBul=(d,id)=>d.sorum.find(s=>s.id===+id)||null;
export function sorumDegis(d,id,x){const s=sorumBul(d,id);if(s)Object.assign(s,temiz({...s,...x}));return s}
export function sorumSil(d,id){d.sorum=d.sorum.filter(s=>s.id!==+id)}
// Tekrar sonucu. Aynı gün ikinci kez çözmek ilerletmez.
export function sorumTekrar(d,id,dogru,t){const s=sorumBul(d,id);if(!s||s.tur==='kendi')return s;s.kez++;
  if(!dogru){s.ok=0;s.bitti=0;s.sonOk=0;s.sonra=t+ARALIK[0]*GUN;return s}
  if(s.sonOk===gunNo(t))return s;s.sonOk=gunNo(t);s.ok++;if(s.ok>=ARALIK.length){s.bitti=t;s.sonra=0}else s.sonra=t+ARALIK[s.ok]*GUN;return s}
export const sorumVakti=(d,t)=>d.sorum.filter(s=>s.tur!=='kendi'&&!s.bitti&&gunNo(s.sonra)<=gunNo(t)).sort((a,b)=>a.sonra-b.sonra);
// Kendi sorunu yaz: eksikleri söyler. Boş dizi dönerse kart hazırdır.
export function kendiEksik(x){const e=[],sik=(x.sik||[]).map(s=>kisalt(s,300));if(kisalt(x.metin,2000).length<10)e.push('Sorunu yaz.');if(sik.filter(Boolean).length<4)e.push('Dört şıkkı da doldur.');else if(new Set(sik.map(s=>s.toLocaleLowerCase('tr'))).size<4)e.push('Şıklar birbirinden farklı olsun.');
  if(![0,1,2,3].includes(x.dogru))e.push('Doğru şıkkı işaretle.');else if([0,1,2,3].some(i=>i!==x.dogru&&!kisalt(x.tuzak?.[i],200)))e.push('Her yanlış şıkkın tuzağını yaz: onu seçen ne düşünmüş olur?');return e}
// Fotoğraf ölçüsü: uzun kenar en çok `en` olur, küçük fotoğraf büyütülmez.
export const FOTO_EN=1400;
export function olcekle(g,y,en=FOTO_EN){const o=Math.min(1,en/Math.max(g,y));return [Math.max(1,Math.round(g*o)),Math.max(1,Math.round(y*o))]}
/* ---------- yedek ---------- */
const VERI=/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/;
// fotolar: {id: dataURL}. Fotoğrafsız yedekte `foto` alanı hiç yazılmaz.
export const yedekYap=(d,fotolar)=>JSON.stringify(fotolar&&Object.keys(fotolar).length?{...d,foto:fotolar}:d);
// Yedek metnini kayda ve fotoğraflara ayırır. Yalnız defterdeki sorulara ait, gerçekten resim olan fotoğraflar alınır.
export function yedekAc(metin,onar){const x=JSON.parse(metin),f=x&&typeof x.foto==='object'&&x.foto?x.foto:{};if(x)delete x.foto;const d=onar(x);if(!d)return null;
  const fotolar={};for(const s of d.sorum)if(s.tur==='foto'&&typeof f[s.id]==='string'&&VERI.test(f[s.id]))fotolar[s.id]=f[s.id];
  return {d,fotolar,eksik:d.sorum.filter(s=>s.tur==='foto'&&!fotolar[s.id]).map(s=>s.id)}}
export function sorumOnar(b){const say=Number.isFinite,met=s=>typeof s==='string',gor=new Set();
  b.sorum=b.sorum.filter(s=>s&&typeof s==='object'&&say(s.id)&&say(s.t)&&TUR.includes(s.tur)&&met(s.ders)&&met(s.konu)&&!gor.has(s.id)&&gor.add(s.id)).map(s=>({id:s.id,t:s.t,tur:s.tur,...temiz(s),...Object.fromEntries(['ok','kez','sonra','sonOk','bitti'].map(a=>[a,say(s[a])?s[a]:0]))}));return b}
