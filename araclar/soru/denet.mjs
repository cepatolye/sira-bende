// Bir konunun havuz sorularını ve çözüm anlatımlarını denetler: node araclar/soru/denet.mjs <konu | deneme-NN>
// Hata: düzeltilmesi zorunlu. Not: bakılması gereken (uzun doğru şık, benzer soru, şekilsiz anlatım).
import fs from 'node:fs';import {execFileSync} from 'node:child_process';
import {cozumHata} from '../../js/cozum.js';import {benzerler,kelime} from '../ortak.mjs';
const id=process.argv[2],oku=f=>{try{return JSON.parse(fs.readFileSync(`icerik/${f}.json`,'utf8'))}catch{return null}},deneme=/^deneme-\d\d$/.test(id);let hata=0;const E=m=>{hata++;console.log('HATA',m)},N=m=>console.log('not ',m);
if(!deneme)try{execFileSync('node',['araclar/denetle.mjs',id],{encoding:'utf8',stdio:'pipe'})}catch(e){for(const l of String(e.stdout||e.message).split('\n').filter(l=>l.startsWith(id+':')))E(l)}
const S=deneme?Object.values(oku(id).ders).flat():[...oku(id).sorular,...(oku('havuz-'+id)?.sorular||[])],a=oku('cozum-'+id)?.anlat||{},yeni=S.filter(q=>q.y);
for(const q of S)if(!a[q.id])N(q.id+': anlatımı yok');else cozumHata(q,a[q.id]).forEach(E);
for(const k of Object.keys(a))if(!S.some(q=>q.id===k))E(k+': böyle bir soru yok');
// Anlatım dağılımı
const l=S.filter(q=>a[q.id]),can=l.filter(q=>a[q.id].adim?.some(x=>x.can));if(l.length)console.log(`anlatım ${l.length}/${S.length}, canlı şekilli ${can.length} (${Math.round(can.length/l.length*100)}%), türler: ${Object.entries(can.flatMap(q=>a[q.id].adim.filter(x=>x.can).map(x=>x.can[0])).reduce((o,t)=>(o[t]=(o[t]||0)+1,o),{})).map(x=>x.join(' ')).join(', ')}`);
if(yeni.length){const u=yeni.filter(q=>{const d=q.sik[q.dogru].length,m=Math.max(...q.sik.filter((_,i)=>i!==q.dogru).map(s=>s.length));return d>m*1.12&&d>14});if(u.length>yeni.length*.35)E(`doğru şık ${u.length}/${yeni.length} soruda en uzunu; ipucu verir: ${u.map(q=>q.id.split('-').at(-1)).join(' ')}`);
  const say=[0,0,0,0];yeni.forEach(q=>say[q.dogru]++);const b={};yeni.forEach(q=>b[q.basamak]=(b[q.basamak]||0)+1);console.log(`yeni ${yeni.length} soru, basamak ${JSON.stringify(b)}, yer ${say}, ortalama ${Math.round(yeni.reduce((t,q)=>t+kelime(q.metin)+kelime(q.kok)+q.sik.reduce((x,s)=>x+kelime(s),0),0)/yeni.length)} kelime, şekilli ${yeni.filter(q=>q.sekil||q.sikSekil).length}`);
  for(const [x,y,o] of benzerler(yeni,[...S,...['deneme-01','deneme-02'].flatMap(d=>Object.values(oku(d)?.ders||{}).flat())],.34))(o>=.5?E:N)(`${x} ile ${y} benzer (${o})`);
  for(const q of yeni){if(new Set(q.cozum).size!==q.cozum.length)E(q.id+': çözüm satırı tekrar');const t=[q.metin,q.kok,...q.sik,...q.ipucu,...q.cozum,...q.tuzak.filter(Boolean)].join(' ');if(/[—–]/.test(t))E(q.id+': uzun çizgi');if(/ {2,}/.test(t))N(q.id+': çift boşluk');if(q.basamak===4&&kelime(q.metin)+kelime(q.kok)<14&&!q.sekil)N(q.id+': 4. basamak için çok kısa')}}
console.log(hata?`${hata} HATA`:'temiz');process.exitCode=hata?1:0;
