// Kullanım: node araclar/denetle.mjs [konu-id ...]
import {KONU,hamleHata} from '../js/hamle.js';
import fs from 'node:fs'; import path from 'node:path'; import {fileURLToPath} from 'node:url';
import {kelime,svgHata,kontrolHata} from './ortak.mjs';import {denemeDenet} from './denetle-deneme.mjs';import {cozumHata} from '../js/cozum.js';
const kok=path.join(path.dirname(fileURLToPath(import.meta.url)),'..','icerik');
const liste=JSON.parse(fs.readFileSync(path.join(kok,'konular.json'),'utf8'));
const tum=Object.entries(liste).flatMap(([d,a])=>a.map(k=>({ders:d,id:k[0]})));
const ist=process.argv.slice(2); const secili=ist.length?tum.filter(k=>ist.includes(k.id)):tum;
let hata=0,soru=0; const gorulen=new Set();
const ROL={yoklama:[1,1,2,3,4],calis:[1,1,1,2,2,2,3,3,3,4,4,4],kanit7:[2,2,3,3,4],kanit21:[2,3,3,4,4]};
for(const {ders,id} of secili){
 const E=m=>{hata++;console.log(`${id}: ${m}`)}; const yol=path.join(kok,id+'.json');
 if(!fs.existsSync(yol)){E('dosya yok');continue}
 let k;try{k=JSON.parse(fs.readFileSync(yol,'utf8'))}catch(e){E('JSON bozuk: '+e.message);continue}
 if(k.id!==id||k.ders!==ders)E('id/ders uyuşmuyor');
 for(const a of['ad','soz','nerede'])if(!k[a])E(a+' yok');
 const adet=(a,x,y)=>{const n=(k[a]||[]).length;if(n<x||n>y)E(`${a} sayısı ${n}, ${x}-${y} olmalı`)};
 adet('temel',1,3);adet('hap',4,6);adet('gorsel',1,2);adet('kagit',2,3);adet('hata',3,3);adet('soy',2,2);
 const svg=(s,y)=>svgHata(s).forEach(m=>E(y+': '+m));
 (function gez(o,y){if(typeof o==='string'){if(/svg|sekil/.test(y))return;
   if(!/ifade/.test(y)&&/<[a-zA-Z\/]|\\frac|\\sqrt|\$/.test(o))E(y+': HTML/LaTeX var');
   if(/\b[ABCD] şıkkı|yukarıdaki şık|[\u{1F300}-\u{1FAFF}]/u.test(o))E(y+': şık harfi ya da emoji');
   let d=0;for(const c of o){if(c==='{')d++;if(c==='}')d--;if(d<0)break}if(d&&!/ifade/.test(y))E(y+': süslü parantez dengesiz');
   if((o.match(/__/g)||[]).length%2||(o.match(/\*\*/g)||[]).length%2&&!/ifade/.test(y)||(o.match(/==/g)||[]).length%2&&!/ifade/.test(y))E(y+': işaret çifti kapanmamış')}
  else if(o&&typeof o==='object')for(const[a,b]of Object.entries(o))gez(b,y+'.'+a)})(k,'');
 (k.hap||[]).forEach((h,i)=>{for(const a of['baslik','metin','ornek','tuzak'])if(!h[a])E(`hap[${i}].${a} yok`);if(kelime(h.metin)>42)E(`hap[${i}] uzun`)});
 (k.gorsel||[]).forEach((g,i)=>{svg(g.svg||'',`gorsel[${i}]`);if(!(g.balon?.length>=2&&g.balon.length<=5))E(`gorsel[${i}] balon 2-5`);(g.balon||[]).forEach(b=>{if(!(b.x>=0&&b.x<=100&&b.y>=0&&b.y<=100)||kelime(b.metin)>15)E(`gorsel[${i}] balon`)})});
 (k.kagit||[]).forEach((g,i)=>{if(!g.soru||!g.sonuc||!(g.satir?.length>=3&&g.satir.length<=7))E(`kagit[${i}]`);(g.satir||[]).forEach(s=>{if(!s.yaz||!s.balon||kelime(s.balon)>16)E(`kagit[${i}] satır/balon`)})});
 (k.hata||[]).forEach((h,i)=>{if(!(h.satir?.length>=3)||!(h.yanlis>=0&&h.yanlis<h.satir.length)||!h.neden||!h.dogrusu)E(`hata[${i}]`)});
 (k.soy||[]).forEach((s,i)=>{const n=s.cumle?.length;if(!(n>=4&&n<=8)||!s.asil||!s.cumle.some(c=>c.g)||!s.cumle.some(c=>!c.g))E(`soy[${i}]`)});
 const S=k.sorular||[];soru+=S.length;if(S.length!==27)E('soru sayısı '+S.length);
 for(const[r,b]of Object.entries(ROL)){const v=S.filter(s=>s.rol===r).map(s=>s.basamak).sort().join();if(v!==b.join())E(`${r} basamakları ${v}`)}
 const yer=[0,0,0,0];let sikli=0,kisa=0,kisaYaz=0;
 for(const s of S){const Q=m=>E(`${s.id}: ${m}`);
  if(!s.id||gorulen.has(s.id))Q('id tekrar');gorulen.add(s.id);if(!s.id?.startsWith(id+'-'))Q('id öneki');
  if(!s.kok)Q('kok yok');if(!(s.ipucu?.length===2))Q('2 ipucu');if(!(s.cozum?.length>=1&&s.cozum.length<=6))Q('cozum');if(!(s.sure>=20&&s.sure<=180))Q('sure');
  if(s.sekil)svg(s.sekil,s.id+' sekil');
  if(s.sik){sikli++;if(s.sik.length!==4||new Set(s.sik.map(x=>String(x).trim())).size!==4)Q('4 farklı şık');if(!(s.dogru>=0&&s.dogru<4))Q('dogru');else yer[s.dogru]++;
   if(s.tuzak?.length!==4||s.tuzak[s.dogru]!==null||s.tuzak.some((t,i)=>i!==s.dogru&&!t))Q('tuzak');if(s.sik.some(x=>typeof x!=='string'))Q('şık metin değil');if(s.sik.some(x=>/^(hepsi|hiçbiri)/i.test(x)))Q('hepsi/hiçbiri')}
  else if(!/^-?\d+$/.test(s.cevap||''))Q('sik ya da tam sayı cevap');
  if(s.basamak<3){kisa++;if(!s.sik)kisaYaz++}
  if(ders==='matematik')kontrolHata(s).forEach(Q);
  else if(!s.sik)Q('Türkçe sorusu şıklı olmalı')}
 if(sikli&&Math.max(...yer)>sikli*.42)E('doğru şık yeri dengesiz '+yer);
 if(ders==='matematik'&&kisaYaz<kisa/2)E(`basamak 1-2: ${kisa} sorudan ${kisaYaz} şıksız`);
 // Baştan anlat: icerik/anlat-<id>.json (konular.json'da işaretliyse zorunlu)
 {const ay=path.join(kok,'anlat-'+id+'.json'),var_=fs.existsSync(ay),ist=liste[ders].find(x=>x[0]===id)[3];if(!!ist!==var_)E('anlat dosyası ile konular.json uyuşmuyor');
 if(var_){const L=JSON.parse(fs.readFileSync(ay,'utf8'));if(L.konu!==id)E('anlat konu');const P=L.parca||[];if(P.length<5||P.length>36)E('anlat 5-36 parça');
  const met=(s,y,n)=>{if(!s||kelime(s)>n)E(y+` boş ya da ${n} kelimeden uzun (${kelime(s)})`);if(/<[a-zA-Z\/]/.test(s))E(y+': HTML');for(const t of['__','\\*\\*','=='])if((s.match(new RegExp(t,'g'))||[]).length%2)E(y+': işaret çifti')};
  P.forEach((p,i)=>{const y='anlat '+(i+1);met(p.baslik,y+' başlık',9);if(!(p.adim?.length>=2&&p.adim.length<=8))E(y+' 2-8 adım');if(!(p.yine?.length>=1&&p.yine.length<=3))E(y+' yine 1-3');[...p.adim,...p.yine].forEach((a,j)=>{met(a.yaz,y+' adım '+(j+1),45);if(a.satir){if(a.satir.length<2||a.satir.length>5)E(y+' 2-5 satır');a.satir.forEach(x=>met(x,y+' satır',12))}if(a.sekil)svg(a.sekil,y+' şekil')});if(!p.adim.concat(p.yine).some(a=>a.sekil||a.satir))E(y+': hiç şekil ya da kâğıt örneği yok');
   for(const q of[p.soru,p.soru2]){if(!q){E(y+' soru yok');continue}met(q.kok,y+' kök',30);met(q.evet,y+' evet',22);if(q.sik?.length!==3||new Set(q.sik).size!==3)E(y+' 3 farklı şık');if(q.neden?.length!==3||q.neden[q.dogru]!==null||q.neden.some((z,j)=>j!==q.dogru&&!z))E(y+' neden');if(q.sekil)svg(q.sekil,y+' soru')}})}}
 // Ek havuz: icerik/havuz-<id>.json (varsa)
 const hy=path.join(kok,'havuz-'+id+'.json');
 if(fs.existsSync(hy)){let h;try{h=JSON.parse(fs.readFileSync(hy,'utf8'))}catch(e){E('havuz JSON bozuk: '+e.message);continue}
 if(h.konu!==id)E('havuz konu uyuşmuyor');const S=h.sorular||[];soru+=S.length;const yer=[0,0,0,0];let sikli=0,kisa=0,kisaYaz=0;
 (function gez(o,y){if(typeof o==='string'){if(/sekil/i.test(y))return;if(!/ifade/.test(y)&&/<[a-zA-Z\/]|\\frac|\\sqrt|\$/.test(o))E(y+': HTML/LaTeX var');if(/\b[ABCD] şıkkı|yukarıdaki şık|[\u{1F300}-\u{1FAFF}]/u.test(o))E(y+': şık harfi ya da emoji');if(!/ifade/.test(y))for(const t of['__','\\*\\*','=='])if((o.match(new RegExp(t,'g'))||[]).length%2)E(y+': işaret çifti kapanmamış')}else if(o&&typeof o==='object')for(const[a,b]of Object.entries(o))gez(b,y+'.'+a)})(h,'havuz');
 for(const s of S){const Q=m=>E(`${s.id}: ${m}`);
  if(!s.id||gorulen.has(s.id))Q('id tekrar');gorulen.add(s.id);if(!s.id?.startsWith(id+'-'))Q('id öneki');if(!/-h\d\d$/.test(s.id))Q('id -hNN olmalı');if(![2,3,4].includes(s.basamak))Q('basamak 2-4');if(s.sikSekil){if(s.sikSekil.length!==4)Q('sikSekil 4');s.sikSekil.forEach((x,i)=>svg(x,s.id+' sikSekil'+i))}
  if(!s.kok)Q('kok yok');if(!(s.ipucu?.length===2))Q('2 ipucu');if(!(s.cozum?.length>=1&&s.cozum.length<=6))Q('cozum');if(!(s.sure>=20&&s.sure<=180))Q('sure');
  if(s.sekil)svg(s.sekil,s.id+' sekil');
  if(s.sik){sikli++;if(s.sik.length!==4||new Set(s.sik.map(x=>String(x).trim())).size!==4)Q('4 farklı şık');if(!(s.dogru>=0&&s.dogru<4))Q('dogru');else yer[s.dogru]++;
   if(s.tuzak?.length!==4||s.tuzak[s.dogru]!==null||s.tuzak.some((t,i)=>i!==s.dogru&&!t))Q('tuzak');if(s.sik.some(x=>typeof x!=='string'))Q('şık metin değil');if(s.sik.some(x=>/^(hepsi|hiçbiri)/i.test(x)))Q('hepsi/hiçbiri')}
  else if(!/^-?\d+$/.test(s.cevap||''))Q('sik ya da tam sayı cevap');
  if(s.basamak<3){kisa++;if(!s.sik)kisaYaz++}
  if(ders==='matematik')kontrolHata(s).forEach(Q);
  else if(!s.sik)Q('Türkçe sorusu şıklı olmalı')}
  if(S.length>=8&&Math.max(...yer)>S.length*.42)E('havuz doğru yeri dengesiz '+yer)}

}
// "Soruyu tanı" kartları: icerik/kalip-<ders>.json
let kart=0;for(const ders of Object.keys(liste)){const y=path.join(kok,`kalip-${ders}.json`);if(!fs.existsSync(y)){hata++;console.log('kalip-'+ders+' yok');continue}
 const j=JSON.parse(fs.readFileSync(y,'utf8'));for(const [id] of liste[ders])if((j[id]||[]).length<5){hata++;console.log(`kalip ${id}: en az 5 kart olmalı`)}
 for(const [id,l] of Object.entries(j)){if(!tum.some(k=>k.id===id&&k.ders===ders)){hata++;console.log(`kalip ${id}: konu yok`)}
  l.forEach((c,i)=>{kart++;const E=m=>{hata++;console.log(`kalip ${id} ${i+1}: ${m}`)};for(const a of['gor','yap','kok','cevap','neden'])if(!c[a])E(a+' yok');for(const [a,v] of Object.entries(c)){for(const s of['!!','**','==','__'])if(v.split(s).length%2===0)E(`${a}: ${s} kapanmamış`);if(/[<>]\w|[—–]/.test(v))E(a+': HTML ya da uzun çizgi')}if(!/!!/.test(c.gor+c.kok))E('kırmızı söz yok')})}}
// Deneme dosyaları: sayı, sıra, harf dağılımı, benzer soru. Yayındakiler (sinav-yapisi.json) tam olmalı.
const yapi=JSON.parse(fs.readFileSync(path.join(kok,'sinav-yapisi.json'),'utf8')),dosya=fs.readdirSync(kok).filter(f=>/^deneme-\d\d\.json$/.test(f)).map(f=>f.slice(0,-5));
for(const id of yapi.denemeler)if(!dosya.includes(id)){hata++;console.log(`${id}: yayında yazıyor ama dosyası yok`)}
{const havuz=[];if(dosya.length)for(const {id} of tum)for(const f of [id,'havuz-'+id]){const y=path.join(kok,f+'.json');if(fs.existsSync(y))havuz.push(...JSON.parse(fs.readFileSync(y,'utf8')).sorular)}
 for(const id of dosya){const j=JSON.parse(fs.readFileSync(path.join(kok,id+'.json'),'utf8')),r=denemeDenet(j,yapi,tum,{yayinda:yapi.denemeler.includes(id),havuz});if(j.id!==id)r.hata.push('id dosya adıyla tutmuyor');r.hata.forEach(m=>console.log(`${id}: ${m}`));r.uyari.forEach(m=>console.log(`${id} (not): ${m}`));hata+=r.hata.length;havuz.push(...Object.values(j.ders).flat())}}
// Çözüm anlatımları: icerik/cozum-<konu>.json ve cozum-deneme-NN.json (dosya varsa her kaydı denetlenir)
let anlatim=0;for(const f of [...secili.map(k=>k.id),...(ist.length?[]:dosya)]){const y=path.join(kok,`cozum-${f}.json`);if(!fs.existsSync(y))continue;const j=x=>JSON.parse(fs.readFileSync(path.join(kok,x+'.json'),'utf8')),S=/^deneme-/.test(f)?Object.values(j(f).ders).flat():[...j(f).sorular,...(fs.existsSync(path.join(kok,`havuz-${f}.json`))?j('havuz-'+f).sorular:[])];
 let a;try{a=j('cozum-'+f)}catch(e){hata++;console.log(`cozum-${f}: JSON bozuk ${e.message}`);continue}if(a.konu!==f){hata++;console.log(`cozum-${f}: konu`)}for(const [id,x] of Object.entries(a.anlat)){const q=S.find(z=>z.id===id);anlatim++;if(!q){hata++;console.log(`cozum-${f}: ${id} diye soru yok`);continue}cozumHata(q,x).forEach(m=>{hata++;console.log(`${f}: ${m}`)})}}
// "İlk hamle" antrenmanı: icerik/hamle-<konu>.json
for(const f of KONU.filter(i=>secili.some(k=>k.id===i))){const j=x=>JSON.parse(fs.readFileSync(path.join(kok,x+'.json'),'utf8'));hamleHata(j('hamle-'+f),[...j(f).sorular,...j('havuz-'+f).sorular]).forEach(m=>{hata++;console.log('hamle '+m)})}
console.log(`${kart} kart, ${secili.length} konu, ${soru} soru, ${anlatim} çözüm anlatımı, ${hata} hata`);process.exit(hata?1:0);
