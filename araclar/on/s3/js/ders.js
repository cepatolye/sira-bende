// Oynatılan ders: verinin dili, süre hesabı ve denetim. Ekrandan bağımsızdır; araclar/test.mjs ve denetle.mjs kullanır.
// Ders bir JSON dosyasıdır (icerik/ders-<konu>.json); yeni ders için kod yazılmaz. Biçimi belgeler/ICERIK-KURALLARI.md'dedir.
import {duz} from './bicim.js';
export const EN=320,BOY=230;
export const RENKLER=['yazi','mavi','kirmizi','yesil','turuncu','soluk','sari','acikmavi','acikyesil','acikturuncu','acikkirmizi','beyaz','yok'];
export const ISLER={yaz:1,ciz:1,vurgula:1,soluklastir:1,canlandir:1,tasi:1,renklendir:1,sil:1,temizle:1};
const n=x=>Math.round(x*100)/100;
// Şekil tanımını yola çevirir: böylece her çizgi aynı şekilde, ucundan başlayarak çizilir.
export function yol(s){if(typeof s==='string')return s;const [t,a,b,c,d,e]=s;
  if(t==='daire')return `M${n(a+c)} ${n(b)}A${c} ${c} 0 1 1 ${n(a-c)} ${n(b)}A${c} ${c} 0 1 1 ${n(a+c)} ${n(b)}Z`;
  if(t==='dik'){const r=Math.min(e||0,c/2,d/2);return r?`M${n(a+r)} ${b}H${n(a+c-r)}Q${n(a+c)} ${b} ${n(a+c)} ${n(b+r)}V${n(b+d-r)}Q${n(a+c)} ${n(b+d)} ${n(a+c-r)} ${n(b+d)}H${n(a+r)}Q${a} ${n(b+d)} ${a} ${n(b+d-r)}V${n(b+r)}Q${a} ${b} ${n(a+r)} ${b}Z`:`M${a} ${b}H${n(a+c)}V${n(b+d)}H${a}Z`}
  if(t==='cizgi')return `M${a} ${b}L${c} ${d}`;
  if(t==='ok'){const u=Math.atan2(d-b,c-a),w=8;return `M${a} ${b}L${c} ${d}M${n(c-w*Math.cos(u-.5))} ${n(d-w*Math.sin(u-.5))}L${c} ${d}L${n(c-w*Math.cos(u+.5))} ${n(d-w*Math.sin(u+.5))}`}
  if(t==='dilim'){const f=x=>[n(a+c*Math.cos((x-90)*Math.PI/180)),n(b+c*Math.sin((x-90)*Math.PI/180))],[x1,y1]=f(d),[x2,y2]=f(e);return `M${a} ${b}L${x1} ${y1}A${c} ${c} 0 ${e-d>180?1:0} 1 ${x2} ${y2}Z`}
  return ''}
export const kimler=x=>String(x??'').split(' ').filter(Boolean);
/* ---------- süre ---------- */
// Bir işin çizim süresi (saniye): uzun yazı uzun sürer, hepsi arka arkaya gelir.
export const isSure=([t,,...a])=>t==='yaz'?Math.min(1.6,.35+duz(a[2]).length*.045):t==='ciz'?.6:t==='temizle'||t==='sil'?.15:.35;
export const cizimSure=ad=>(ad.yap||[]).reduce((t,i)=>t+isSure(i),0);
export const okuma=ad=>ad.oku||duz(ad.de);
export const kelimeSay=s=>String(s).trim().split(/\s+/).filter(Boolean).length;
// Sessizken bir adımın ekranda kalma süresi: 13 yaşındaki okurun hem yazıyı okuyup hem şekle bakabileceği kadar.
export const adimSure=ad=>Math.max(2.6,2+kelimeSay(duz(ad.de))*.55,cizimSure(ad)+.8);
export const dersSure=d=>d.sahne.reduce((t,s)=>t+s.adim.reduce((a,x)=>a+adimSure(x),0)+(s.soru?12:0),0);
/* ---------- denetim ---------- */
export function dersDenet(d,konular){const h=[],E=m=>h.push(`${d?.konu||'?'}: ${m}`);if(!konular.some(k=>k.id===d?.konu))E('konu yok');if(!d.ad)E('ad yok');if(!(d.sahne?.length>=2))return E('en az 2 sahne'),h;
  const metin=(s,y)=>{if(typeof s!=='string'||!s.trim())return E(y+' boş');for(const t of ['**','==','__','!!'])if(s.split(t).length%2===0)E(`${y}: kapanmayan ${t}`);if((s.match(/\{/g)||[]).length!==(s.match(/\}/g)||[]).length)E(y+': süslü parantez');if(/<|\\frac|\$/.test(s.replace(/ < /g,'')))E(y+': HTML/LaTeX');if(/[\u{1F300}-\u{1FAFF}]/u.test(s))E(y+': emoji')};
  const oynat=(l,yer)=>{const v=new Set();l.forEach((a,i)=>{const Y=`${yer} ${i+1}. adım`;metin(a.de,Y);if(kelimeSay(duz(a.de))>26)E(`${Y}: altyazı uzun (${kelimeSay(duz(a.de))})`);
      if(/[√^{}×÷]|\d\s*[−-]\s*\d/.test(okuma(a)))E(Y+': sesli okumada sembol kaldı: '+okuma(a));
      for(const [t,k,...p] of a.yap||[]){if(!ISLER[t]){E(`${Y}: bilinmeyen iş ${t}`);continue}
        if(t==='temizle'){v.clear();continue}
        if(t==='yaz'||t==='ciz'){if(v.has(k))E(`${Y}: ${k} zaten var`);v.add(k);const o=p[t==='yaz'?3:1]||{};if([o.r,o.d].some(r=>r&&!RENKLER.includes(r)))E(`${Y}: ${k} renk`);if(t==='yaz'){metin(p[2],`${Y} ${k}`);if(!(p[0]>=0&&p[0]<=EN&&p[1]>=8&&p[1]<=(d.boy||BOY)-6))E(`${Y}: ${k} tuval dışında`)}else{const y=yol(p[0]);if(!y||/NaN|undefined/.test(y))E(`${Y}: ${k} şekil`)}}
        else for(const x of kimler(k)){if(!v.has(x))E(`${Y}: ${x} yok`);if(t==='sil')v.delete(x);if(t==='tasi'&&!p.every(Number.isFinite))E(`${Y}: taşı`);if(t==='renklendir'&&!p.filter(Boolean).every(r=>RENKLER.includes(r)))E(`${Y}: renk ${p}`)}}})};
  const sor=(q,y)=>{if(!q)return E(y+' yok');metin(q.kok,y);if(q.sik?.length!==3||new Set(q.sik).size!==3)E(y+': 3 farklı şık');q.sik?.forEach(s=>metin(s,y+' şık'));if(!(q.dogru>=0&&q.dogru<3))E(y+': doğru');if(q.neden?.length!==3||q.neden[q.dogru]!==null||q.neden.some((n,i)=>i!==q.dogru&&!n))E(y+': neden');q.neden?.filter(Boolean).forEach(s=>metin(s,y+' neden'));metin(q.evet,y+' evet')};
  let ara=0;d.sahne.forEach((s,i)=>{const Y=`${i+1}. sahne`;metin(s.baslik,Y);if(!(s.adim?.length>=2))return E(Y+': adım az');oynat(s.adim,Y);ara+=s.adim.reduce((a,x)=>a+adimSure(x),0);if(s.soru){if(ara<45||ara>110)E(`${Y}: soruya kadar ${Math.round(ara)} saniye (60-90 olmalı)`);ara=0;sor(s.soru,Y+' soru');sor(s.soru2,Y+' 2. soru');if(!(s.yine?.length>=2))E(Y+': yine yok');else oynat(s.yine,Y+' yine')}});
  if(ara>75)E(`son sorudan sonra ${Math.round(ara)} saniye`);if(d.sahne.filter(s=>s.soru).length<2)E('en az 2 soru');return h}
export function dersOnar(b){const say=Number.isFinite;b.izle=Object.fromEntries(Object.entries(b.izle).filter(([,x])=>x&&typeof x==='object'&&Number.isInteger(x.s)&&x.s>=0).map(([k,x])=>[k,{s:x.s,bitti:say(x.bitti)?x.bitti:0,kez:say(x.kez)?x.kez:0,t:say(x.t)?x.t:0}]));return b}
