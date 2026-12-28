// Çözüm anlatımı: verinin dili, adımların kurulması ve denetim. Ekrandan bağımsızdır; araclar/test.mjs ve denetle.mjs kullanır.
// Anlatımlar icerik/cozum-<konu>.json dosyasındadır (soru kimliği → kayıt). Kaydı olmayan soru, çözüm satırlarından kendiliğinden kurulur.
import {duz} from './bicim.js';
import {canli,canliHata} from './canli.js';
export const cozumDosya=id=>{const m=/^(deneme-\d\d)-/.exec(id);return 'cozum-'+(m?m[1]:String(id).replace(/-h?\d+$/,''))};
// Oynatılacak adımlar: soruyu anla → satır satır çöz → öbür şıkları ele → bir örnek daha.
export function adimlar(q,a){const l=[];
  if(a?.ne||a?.bak?.length)l.push({tur:'bak',de:a.ne||'',bak:a.bak||[]});
  if(a?.adim)a.adim.forEach(x=>l.push({tur:'adim',...x}));else q.cozum.forEach(yaz=>l.push({tur:'adim',yaz}));
  if(q.sik&&q.tuzak)l.push({tur:'ele'});
  if(a?.ornek)l.push({tur:'ornek',...a.ornek});return l}
// i. adımda ekranda hangi şekil, kaç parçası açık? Şekli bir adım getirir (can), sonrakiler k ile sürdürür.
export function sahne(l,i,q){let b=-1;for(let j=i;j>=0;j--)if(l[j].can){b=j;break}if(b<0)return null;const {html,n}=canli(l[b].can,q),surer=l.slice(b+1).findIndex(x=>x.can),son=l.slice(b+1,surer<0?undefined:b+1+surer);let k=l[b].k||(son.some(x=>x.k)?1:n);for(let j=b+1;j<=i;j++)if(l[j].k)k=l[j].k;if(l[i].tur==='ele'||l[i].tur==='ornek')k=n;return {bas:b,html,n,k:Math.min(k,n)}}
export const adimMetni=(x,q)=>x.tur==='ele'?'Öbür şıklar neden olmuyor, bakalım.':x.tur==='ornek'?'Bir örnek daha. '+x.soru:x.de||x.yaz;
/* ---------- denetim ---------- */
const kel=s=>duz(s||'').trim().split(/\s+/).filter(Boolean).length;
const ISARET=[['**'],['=='],['__'],['!!']];
export function cozumHata(q,a){const h=[],E=m=>h.push(`${q.id} anlatım: ${m}`);
  const met=(s,y,n)=>{if(typeof s!=='string'||!s.trim())return E(y+' boş');if(kel(s)>n)E(`${y} uzun (${kel(s)} kelime, en çok ${n})`);for(const [t] of ISARET)if(s.split(t).length%2===0)E(`${y}: kapanmayan ${t}`);if((s.match(/\{/g)||[]).length!==(s.match(/\}/g)||[]).length)E(y+': süslü parantez');if(/<[a-zA-Z/]|\\frac|\\sqrt|\$/.test(s))E(y+': HTML/LaTeX');if(/[\u{1F300}-\u{1FAFF}]|[—–]/u.test(s))E(y+': emoji ya da uzun çizgi');if(/(^|[\s(“])[A-D] (şıkkı|seçeneği)|yukarıdaki şık|doğru cevap [A-D]\b/.test(s))E(y+': şık harfi (şıklar karışır)');if(/dikkatsiz|çok kolay|bunu herkes/i.test(s))E(y+': suçlayan ya da küçümseyen söz')};
  met(a.ne,'ne',26);if(!Array.isArray(a.bak)||a.bak.length>5)E('bak 0-5 parça');const soru=[q.metin,q.kok,...(q.sik||[])].join('\n');(a.bak||[]).forEach(b=>{if(typeof b!=='string'||!soru.includes(b))E(`bak soruda birebir geçmiyor: “${b}”`);else if(kel(b)>22)E('bak parçası uzun: '+b)});
  if(!(a.adim?.length>=2&&a.adim.length<=8))return E('2-8 adım'),h;
  let n=0;a.adim.forEach((x,i)=>{const y=`${i+1}. adım`;met(x.yaz,y+' yaz',18);met(x.de,y+' de',42);for(const k of Object.keys(x))if(!['yaz','de','can','k'].includes(k))E(`${y}: bilinmeyen alan ${k}`);if(x.can){const e=canliHata(x.can,q);e.forEach(m=>E(`${y}: ${m}`));n=e.length?99:canli(x.can,q).n}if(x.k!==undefined&&!(Number.isInteger(x.k)&&x.k>=1&&x.k<=n))E(`${y}: k ${x.k}, şeklin ${n} parçası var`)});
  if(a.ornek){met(a.ornek.soru,'örnek soru',50);if(!(a.ornek.satir?.length>=1&&a.ornek.satir.length<=5))E('örnek 1-5 satır');else a.ornek.satir.forEach(s=>met(s,'örnek satır',24));met(a.ornek.sonuc,'örnek sonuç',18)}else E('örnek yok');
  if(a.akil)met(a.akil,'akıl',24);for(const k of Object.keys(a))if(!['ne','bak','adim','ornek','akil'].includes(k))E('bilinmeyen alan '+k);return h}
