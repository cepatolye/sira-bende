// "İlk hamle" antrenmanının kuralları. Veri icerik/hamle-<konu>.json'dadır (araclar/hamle.py yazar), ekran hamle-ekran.js'dedir.
// Öğrenci soruyu çözmez; ne istendiğini, işe yarayan sözleri ve ilk hamleyi bulur.
import {bicim} from './bicim.js';
export const KONU=['uslu','mantik'];// hazır konular
export const TUR=5;
export const ADIM=[['Ne istiyor?','isteneni bulma'],['Ne işe yarar?','işe yarayan sözü ayırma'],['İlk hamlen ne?','ilk hamleyi seçme']];
export const NEDEN={
  o:['Yanlış okudun','Bir sözü atladın ya da isteneni karıştırdın.','Şıkları açmadan önce, istenen şeyi kendi sözünle bir kez söyle. Bulduğun sayıda durma: “Bu mu isteniyordu?”'],
  y:['Yolu kuramadın','Bildiklerini soruya bağlayan ilk adım eksik kaldı.','En çok “İlk hamle” antrenmanı işe yarar. Her gün 5 soru yeter.'],
  i:['İşlemde kaydın','Yol doğruydu, sayı kaydı.','Kâğıtta satır atlama. Her satırda yalnız bir işlem yap.'],
  b:['Kural eksik','Kuralın kendisi karışmış.','Konunun hap bilgisine ve “Soruyu tanı” kartlarına bak, sonra yeniden dene.'],
  x:['Boş bıraktın','Bu sorularda bir şık seçmedin.','Boş geçmeden önce ilk hamleyi ara: ne istiyor, ne işe yarar?']};
const PUAN=/^[01][01-][01]$/;
export const kayit=(d,k)=>d.hamle[k]||(d.hamle[k]={s:{}});
export const calisilan=(d,k,v)=>v.soru.filter(q=>d.hamle[k]?.s[q.id]).length;
const say=p=>[...p].filter(c=>c==='1').length-[...p].filter(c=>c==='0').length;
// Tur: önce dosyadaki sırayla hiç görülmeyenler, sonra en çok kaçırılanlar.
export function turSec(d,k,v,n=TUR){const s=d.hamle[k]?.s||{};return v.soru.map((q,i)=>({q,i})).sort((a,b)=>!!s[a.q.id]-!!s[b.q.id]||(s[a.q.id]&&s[b.q.id]?say(s[a.q.id])-say(s[b.q.id]):0)||a.i-b.i).slice(0,n).map(x=>x.q)}
export function turOzet(l){return ADIM.map((_,i)=>{const x=l.map(p=>p[i]).filter(c=>c!=='-');return {d:x.filter(c=>c==='1').length,n:x.length}})}
export const enZayif=o=>{const l=o.map((x,i)=>({i,r:x.n?x.d/x.n:1})).sort((a,b)=>a.r-b.r);return l[0].r<1?l[0].i:-1};
export const turu=(v,q,c)=>c==null||c===''?'x':'oyib'.includes(v.neden[q]?.[c]||'?')?v.neden[q][c]:null;
// Karne: tuzak defterinde bu konudan duran yanlışlar, türüne göre.
export function karne(d,k,v){const o={};let n=0;for(const x of d.tuzak){if(x.konu!==k||!v.neden[x.q])continue;const t=turu(v,x.q,x.secilen);if(!t)continue;o[t]=(o[t]||0)+1;n++}return {n,l:Object.entries(o).sort((a,b)=>b[1]-a[1])}}
export function hamleOnar(b){const nes=o=>o&&typeof o==='object'&&!Array.isArray(o),p=x=>nes(x)&&Number.isInteger(x.d)&&Number.isInteger(x.n)&&Number.isFinite(x.t)?{d:x.d,n:x.n,t:x.t}:undefined,h={};
  for(const [k,x] of Object.entries(b.hamle))if(nes(x)){h[k]={s:nes(x.s)?Object.fromEntries(Object.entries(x.s).filter(([,y])=>typeof y==='string'&&PUAN.test(y))):{}};for(const a of ['once','sonra']){const y=p(x[a]);if(y)h[k][a]=y}}b.hamle=h;return b}
// Denetim: sözler soruda aynen geçmeli, ölçü ve antrenman soruları ayrı olmalı.
const sade=s=>bicim(s||'').replace(/<[^>]+>/g,'').replace(/[\u2060\u200b]/g,'').replace(/\s+/g,' ');
export function hamleHata(v,sorular){const h=[],m=new Map(sorular.map(q=>[q.id,q])),gor=new Set();
  for(const [i,x] of Object.entries(v.hamle)){if(!x.ad||!x.gor||!x.yap||[x.o,x.sn].some(o=>!o?.soru||!(o.satir?.length>1)||!o.sonuc))h.push(`hamle ${i}: eksik`);else if(/[<>]\w|[—–]/.test(JSON.stringify(x)))h.push(`hamle ${i}: HTML ya da uzun çizgi`)}
  for(const x of v.soru){const E=t=>h.push(`${x.id}: ${t}`),q=m.get(x.id);if(!q){E('soru yok');continue}const t=sade(q.metin)+' \n '+sade(q.kok);
    if(gor.has(x.id))E('iki kez');gor.add(x.id);if(x.ne?.length!==3||new Set(x.ne).size!==3)E('ne: 3 ayrı seçenek');
    for(const s of [...x.g,...x.s])if(!t.includes(sade(s)))E(`soruda yok: ${s}`);if(x.g.length?!(x.s.length&&x.gn):x.s.length)E('söz seçme eksik');
    if(new Set([x.h,...x.o]).size!==3||[x.h,...x.o].some(i=>!v.hamle[i]))E('hamle');if(!x.hn)E('hn yok');for(const y of [...x.ne,x.gn||'',x.hn])if(/[<>]\w|[—–]/.test(y))E('HTML ya da uzun çizgi');if(x.hn.split(/\s+/).length>40)E('hn uzun')}
  for(const i of [...v.once,...v.sonra]){if(gor.has(i))h.push(i+': iki yerde');gor.add(i);const q=m.get(i);if(!q)h.push(i+': yok');else if(!/-h\d|-(0[6-9]|1[0-7])$/.test(i)||q.basamak<3||!q.sik)h.push(i+': ölçüye uymaz')}
  if(v.once.length!==v.sonra.length)h.push('ölçüler eşit değil');
  for(const q of sorular)if(q.sik){const n=v.neden[q.id];if(!n||n.length!==4||n.indexOf('.')!==q.dogru||[...n].filter(c=>c==='.').length!==1||/[^oyib.]/.test(n))h.push(`${q.id}: neden etiketi ${n}`)}
  for(const i in v.neden)if(!m.get(i)?.sik)h.push(i+': etiketi var, şıklı sorusu yok');return h}
