// Denetimlerin ortak parçaları: şekil kuralları, cevabın kodla hesaplanması, benzer soru araması.
import vm from 'node:vm';
const ETIKET=new Set(['svg','g','path','line','polyline','polygon','rect','circle','ellipse','text','tspan']);
const SINIF=new Set(['s-soluk','s-yari','s-bos','s-hale','s-kalin','s-ince','s-hale2','s-ince2','s-yuzey','s-cizgisiz','c-cizgi','c-ince','c-dolu','c-dolu2','c-dolu3','c-yazi','c-vurgu']);
export const kelime=s=>String(s||'').trim().split(/\s+/).filter(Boolean).length;
export function svgHata(s){const h=[];if(!/^<svg viewBox='0 0 320 \d+'>/.test(s))h.push("svg \"<svg viewBox='0 0 320 N'>\" ile başlamalı");
  for(const m of s.matchAll(/<\/?([a-zA-Z]+)/g))if(!ETIKET.has(m[1]))h.push('yasak etiket '+m[1]);
  if(/<[^>]*\s(style|fill|stroke|href|on\w+)\s*=/.test(s))h.push('yasak öznitelik');
  for(const m of s.matchAll(/class='([^']*)'/g))for(const c of m[1].split(' '))if(!SINIF.has(c))h.push('yasak sınıf '+c);
  for(const t of ['g','text','svg'])if((s.match(new RegExp('<'+t+'[ >]','g'))||[]).length!==(s.match(new RegExp('</'+t+'>','g'))||[]).length)h.push('kapanmayan '+t);return h}
// Matematik sorusunun `kontrol` ifadesini çalıştırır, sonucu ve (şıksızsa) cevabı karşılaştırır.
export function kontrolHata(s){if(!s.kontrol)return ['kontrol yok'];const h=[];if(/^[\s\d.\-'"]+$/.test(s.kontrol.ifade))h.push('kontrol düz sayı');
  try{const eb=(a,b)=>b?eb(b,a%b):Math.abs(a);const v=vm.runInNewContext('('+s.kontrol.ifade+')',{Math,ebob:eb,ekok:(a,b)=>a*b/eb(a,b),asalMi:n=>{if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true},aralik:(a,b)=>Array.from({length:b-a+1},(_, i)=>a+i)},{timeout:500});
    const b=s.kontrol.sonuc;const es=typeof b==='number'?Math.abs(v-b)<1e-9*Math.max(1,Math.abs(b)):typeof b==='object'?JSON.stringify(v)===JSON.stringify(b):v===b;if(!es)h.push(`kontrol ${JSON.stringify(v)} ≠ ${JSON.stringify(b)}`);
    if(!s.sik&&Number(s.cevap)!==Number(b))h.push('cevap ≠ kontrol')}catch(e){h.push('kontrol çalışmadı: '+e.message)}return h}
// Benzer soru: sayılar atılır, ardışık dört sözcüklük parçaların ne kadarı ortak diye bakılır (0-1).
const parca=q=>{const w=`${q.metin||''} ${q.kok||''} ${(q.sik||[]).join(' ')}`.toLocaleLowerCase('tr').replace(/[0-9]+([.,][0-9]+)?/g,'#').replace(/[^\p{L}#\s]/gu,' ').split(/\s+/).filter(Boolean),p=new Set();for(let i=0;i+4<=w.length;i++){const x=w.slice(i,i+4);if(x.filter(y=>y!=='#').length>=3)p.add(x.join(' '))}return p};
export function benzerler(yeni,eski,esik=.4){const P=eski.map(q=>[q,parca(q)]),dizin=new Map();P.forEach(([,p],i)=>p.forEach(x=>{if(!dizin.has(x))dizin.set(x,[]);dizin.get(x).push(i)}));const h=[];
  for(const q of yeni){const p=parca(q);if(p.size<8)continue;const say=new Map();p.forEach(x=>(dizin.get(x)||[]).forEach(i=>say.set(i,(say.get(i)||0)+1)));
    for(const [i,n] of say){const [e,ep]=P[i];if(e.id===q.id||ep.size<8)continue;const o=n/Math.min(p.size,ep.size);if(o>=esik)h.push([q.id,e.id,Math.round(o*100)/100])}}
  return h.sort((a,b)=>b[2]-a[2])}
