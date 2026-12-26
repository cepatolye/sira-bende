// Ek işlevlerin kuralları: odak sayacı, sınava kadar plan, iki tur, netteki değişim, deneme öğrencisi raporu. Ekrandan bağımsızdır.
import {GUN,gunNo,gunAd,haftaBasi,net} from './motor.js';
import {sinavi,kalanGun} from './hedef.js';
const say=Number.isFinite,nes=o=>!!o&&typeof o==='object'&&!Array.isArray(o);
/* ---------- odak sayacı ---------- */
export const ODAK={calis:25,mola:5};
export const odakBasla=(d,tur,t)=>{d.odak.bas=t;d.odak.tur=tur;return d.odak};
// Gerçek saatle ölçülür: ekran kapansa da süre işler.
export function odakDurum(d,t){const o=d.odak;if(!o.bas||!ODAK[o.tur])return null;const top=ODAK[o.tur]*60,g=Math.max(0,Math.floor((t-o.bas)/1000));return {tur:o.tur,top,gecen:Math.min(top,g),kalan:Math.max(0,top-g),dk:Math.min(ODAK[o.tur],Math.floor(g/60)),bitti:g>=top}}
// Sayacı kapatır. Çalışma dakikası başladığı güne yazılır; yarıda bırakılan da sayılır, mola sayılmaz.
export function odakBitir(d,t){const x=odakDurum(d,t),dk=x?.tur==='calis'?x.dk:0;if(dk){const g=gunAd(d.odak.bas);d.odak.gun[g]=(d.odak.gun[g]||0)+dk}d.odak.bas=0;d.odak.tur='';return dk}
export const odakHafta=(d,t)=>Array.from({length:7},(_,i)=>d.odak.gun[gunAd(haftaBasi(t)+i*GUN)]||0).reduce((a,b)=>a+b,0);
/* ---------- sınava kadar plan ---------- */
export const DENEME_HAFTA=8;
export const sonHafta=(d,t)=>{const g=kalanGun(d,t);return g!=null&&g<=7};
// Hafta hafta: önce konu, son 8 haftada haftada bir tam deneme, son 7 günde yeni konu yok.
export function takvim(d,t){const g=kalanGun(d,t);if(g==null)return [];const s=+new Date(...sinavi(d).tarih,12),l=[];
  for(let b=haftaBasi(t);b<=s;b+=7*GUN){const x=haftaBasi(b),son=x+6*GUN,sonra=Math.ceil((s-x)/(7*GUN)),yap=d.deneme.filter(z=>!z.tekrar&&z.t>=x-GUN/2&&z.t<son+GUN/2&&Object.keys(z.ders).length>=6).length;
    l.push({bas:x,son:Math.min(son,s),kalan:sonra,tur:sonra<=1?'son':sonra<=DENEME_HAFTA+1?'deneme':'konu',bu:x===haftaBasi(t),yapildi:yap})}
  return l}
export const buHaftaDeneme=(d,t)=>{const h=takvim(d,t)[0];return !!h&&h.tur==='deneme'&&!h.yapildi};
/* ---------- iki tur ---------- */
// Birinci tur, son soruya gelindiğinde biter. O an boş ya da "sonra bak" olanlar ikinci turun işidir.
export function turBitir(o,t){if(o.t1||!o.bas)return;const l=o.q.map((_,i)=>i).filter(i=>o.c[i]==null||o.im[i]),h=o.dk*60/o.q.length;o.t1={sn:Math.round((t-o.bas)/1000),kalan:l,don:[],uzun:o.sn.filter(x=>x>h*2).length}}
export const turDon=(o,i)=>{if(o.t1&&o.t1.kalan.includes(i)&&!o.t1.don.includes(i))o.t1.don.push(i)};
// Sonuçta gösterilecek özet. dogru(i): o sorunun cevabı doğru mu.
export const turOzet=(o,dogru)=>o.t1?{sn:o.t1.sn,kalan:o.t1.kalan.length,don:o.t1.don.length,kazan:o.t1.kalan.filter(i=>o.t1.don.includes(i)&&dogru(i)).length,uzun:o.t1.uzun}:null;
export function turYorum(z,dk){if(!z)return null;const d=Math.max(1,Math.round(z.sn/60)),k=Math.max(0,dk-d);
  if(!z.kalan)return {uydu:true,m:`Bütün soruları ilk turda bitirdin (${d} dakika). Dönülecek soru kalmadı.`};
  if(!z.don)return {uydu:false,m:`İlk turda ${z.kalan} soruyu boş ya da işaretli bıraktın ama geri dönmedin. ${k>=2?`Önünde ${k} dakika vardı.`:'Süre ilk turda bitti.'} Gelecek sefer takıldığını daha erken atla.`};
  return {uydu:true,m:`İlk turu ${d} dakikada bitirdin, ${z.kalan} soruyu sona bıraktın, ${z.don} tanesine döndün.${z.kazan?` Dönüşte ${z.kazan} soru kazandın.`:''}`}}
/* ---------- netteki değişim ---------- */
const DE={matematik:'Matematikte',turkce:'Türkçede',fen:'Fende',inkilap:'İnkılapta',din:'Dinde',ingilizce:'İngilizcede'};
// Aynı dersin son iki denemesi arasındaki en büyük artış. 1 netin altındaki artış söylenmez; artış yoksa övgü de yok.
export function degisim(d){let en=null;for(const x of Object.keys(DE)){const l=d.deneme.filter(z=>!z.tekrar&&z.ders?.[x]).slice(-2).map(z=>net(z.ders[x].d,z.ders[x].y));if(l.length<2)continue;const f=Math.round((l[1]-l[0])*10)/10;if(f>=1&&(!en||f>en.fark))en={ders:x,fark:f,once:l[0],son:l[1]}}
  return en&&{...en,metin:`${DE[en.ders]} son iki denemede +${String(en.fark).replace('.',',')} net.`}}
export function sonDeneme(d){const x=d.deneme.filter(z=>Object.keys(z.ders).length>=6).at(-1);return x?{t:x.t,ad:x.ad,net:Math.round(Object.values(x.ders).reduce((a,v)=>a+v.d-v.y/3,0)*10)/10}:null}
/* ---------- deneme öğrencisi raporu ---------- */
// Uygulama kapanırken hangi ekranda olduğu sayılır; yalnız telefonda durur, öğrenci göndermedikçe gitmez.
export function izBirak(d,ekran){if(!ekran)return;d.iz[ekran]=(d.iz[ekran]||0)+1;const l=Object.entries(d.iz);if(l.length>40)d.iz=Object.fromEntries(l.sort((a,b)=>b[1]-a[1]).slice(0,40))}
export function rapor(d,konular,surum,t){const ad=i=>konular.find(k=>k.id===i)?.ad||i,g=Object.values(d.gunler),s=[`Sıra Bende deneme raporu, sürüm ${surum}`];
  s.push(`${g.filter(x=>x.dk||x.soru).length} gün kullandı, ${g.reduce((a,x)=>a+(x.soru||0),0)} soru çözdü.`);
  const kn=Object.entries(d.konu).map(([i,k])=>({i,k,p:(k.kaldi||0)*2+(k.anlat?.zor?.length||0)+(k.zor||0)})).filter(x=>x.p).sort((a,b)=>b.p-a.p).slice(0,5);
  s.push('Takıldığı konular: '+(kn.length?kn.map(({i,k})=>`${ad(i)}${k.kaldi?` (basamakta ${k.kaldi} kez kaldı)`:k.anlat?.zor?.length?` (${k.anlat.zor.length} parça zor geldi)`:''}`).join(', '):'yok')+'.');
  const iz=Object.entries(d.iz).sort((a,b)=>b[1]-a[1]).slice(0,5);s.push('En çok bıraktığı ekranlar: '+(iz.length?iz.map(([a,n])=>`${a} (${n})`).join(', '):'kayıt yok')+'.');
  const yl=d.tuzak.filter(x=>x.kez>1).sort((a,b)=>b.kez-a.kez).slice(0,8);s.push('Birden çok kez yanlış yaptığı sorular: '+(yl.length?yl.map(x=>`${x.q} (${x.kez})`).join(', '):'yok')+'.');
  return s.join('\n')}
export function ekOnar(b){const o=b.odak;b.odak={bas:say(o.bas)&&ODAK[o.tur]?o.bas:0,tur:ODAK[o.tur]?o.tur:'',gun:nes(o.gun)?Object.fromEntries(Object.entries(o.gun).filter(([,v])=>say(v)&&v>0)):{}};if(!b.odak.bas)b.odak.tur='';b.iz=Object.fromEntries(Object.entries(b.iz).filter(([,v])=>say(v)));return b}
export {gunNo};
