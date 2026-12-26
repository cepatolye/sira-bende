// Hedef puan, kalan süre ve sınav tekrarı. Ekrandan bağımsızdır; araclar/test.mjs dener.
import {GUN,gunNo,net,ADIMLAR,adimNo} from './motor.js';
// Yeni sınav (YKS) buraya eklenir. `kayip`: bütün netler 0 iken 500'den düşen yaklaşık puan.
export const SINAVLAR={lgs:{ad:'LGS',tarih:[2027,5,13],enaz:200,encok:500,kayip:308.5,ders:{matematik:20,turkce:20,fen:20,inkilap:10,din:10,ingilizce:10},
  // [soru, katsayı]
  hepsi:{matematik:[20,4],turkce:[20,4],fen:[20,4],inkilap:[10,1],din:[10,1],ingilizce:[10,1]},
  // Son beş yılda 1 netin yaklaşık getirisi: [bütün netler 0 iken puan, Türkçe, Matematik, Fen, İnkılap, Din, İngilizce].
  // MEB bunu yayımlamaz; açıklanan sonuçlardan geriye hesaplanmış, hemenhesap.com (2022-24) ve matematik.biz (2025-26) değerleridir. Tam net her yıl 500 verir.
  yil:{2022:[200.01,3.92,4.929,3.703,1.752,1.66,1.478],2023:[194.75,4.348,4.253,4.123,1.666,1.899,1.507],2024:[196.62,4.107,4.632,3.889,1.729,1.818,1.531],2025:[178.07,4.53,4.65,4.12,1.94,1.99,1.69],2026:[187.81,4.18,4.98,3.83,1.68,1.93,1.62]}}};
const SIRA=['turkce','matematik','fen','inkilap','din','ingilizce'];
// Altı dersin neti tamsa son beş yılın katsayılarıyla puan: ortalama, en düşük ve en yüksek yıl.
export function yaklasikPuan(ders,s=SINAVLAR.lgs){if(!s.yil||!SIRA.every(k=>ders?.[k]))return null;
  const l=Object.entries(s.yil).map(([y,k])=>[+y,Math.max(100,Math.min(500,SIRA.reduce((a,d,i)=>a+k[i+1]*net(ders[d].d,ders[d].y),k[0])))]),p=l.map(x=>x[1]);
  return {puan:Math.round(p.reduce((a,b)=>a+b,0)/p.length),enaz:Math.round(Math.min(...p)),encok:Math.round(Math.max(...p)),yillar:l.map(([y,v])=>[y,Math.round(v)])}}
export const sinavi=d=>SINAVLAR[d.hedef?.sinav]||SINAVLAR.lgs;
export const TEKRAR_GUN=21;
export const kalanGun=(d,t)=>{const n=gunNo(+new Date(...sinavi(d).tarih,12))-gunNo(t);return n>=0?n:null};
// Resmî puan o yılın ortalamasıyla hesaplanır; bu yalnız kaba bir orandır.
export const hedefOran=d=>{const s=sinavi(d),p=d.hedef?.puan;return p?Math.max(.1,Math.min(1,1-(500-p)/s.kayip)):null};
export const hedefNet=(d,ders)=>{const o=hedefOran(d);return o==null?null:Math.round(o*sinavi(d).ders[ders])};
// Bütün dersler için gereken yaklaşık net. {ders:[{ders,n,net}],toplam,soru}
export function gerekenNet(puan,s=SINAVLAR.lgs){const o=hedefOran({hedef:{puan}}),ders=Object.entries(s.hepsi).map(([d,[n]])=>({ders:d,n,net:Math.round(o*n)}));return {ders,toplam:ders.reduce((a,x)=>a+x.net,0),soru:ders.reduce((a,x)=>a+x.n,0)}}
// Altı dersin de girildiği son denemeden yaklaşık puan; eksik ders varsa null.
export function tahminPuan(d){const s=sinavi(d),x=d.deneme.filter(x=>!x.tekrar&&Object.keys(s.hepsi).every(k=>x.ders?.[k])).at(-1);if(!x)return null;return {...yaklasikPuan(x.ders,s),t:x.t}}
// 1 netin yaklaşık puan karşılığı
export const netPuan=(ders,s=SINAVLAR.lgs)=>{const y=Object.values(s.yil),i=SIRA.indexOf(ders)+1;return y.reduce((a,k)=>a+k[i],0)/y.length};
export const simdiNet=(d,ders)=>{const l=d.deneme.filter(x=>!x.tekrar&&x.ders?.[ders]).slice(-2).map(x=>net(x.ders[ders].d,x.ders[ders].y));return l.length?Math.round(l.reduce((a,b)=>a+b,0)/l.length*10)/10:null};
// Sınavda ağırlığı yüksek olan önce: Türkçede okuma ve anlam, dil bilgisinden çok soru getirir.
const AGIR={sozcuk:3,cumle:3,'ana-dusunce':3,yapi:3,mantik:3,gorsel:3,yazim:2,sanat:1,fiilimsi:1,ogeler:1,cati:1,bozukluk:1};
export const agirlik=id=>AGIR[id]||2;
const HAFIF=new Set(['inkilap','din','ingilizce']);
export const acikSinav=d=>d.sinavlar.filter(x=>!x.gecti);
export function sira(d,konular){
  const acik=acikKonular(d,konular),aday=konular.filter(k=>(acik?acik.has(k.id):d.islenen[k.id]!==false)&&!d.konu[k.id]),p={};
  d.deneme.slice(-4).forEach((x,i,a)=>(x.konular||[]).forEach(k=>p[k]=(p[k]||0)+1+(i===a.length-1?1:0)));acikSinav(d).forEach(x=>x.konular.forEach(k=>p[k]=(p[k]||0)+3));
  const h=!!d.hedef?.puan,son=Object.entries(d.konu).sort((a,b)=>b[1].tarih-a[1].tarih).map(([i])=>konular.find(k=>k.id===i)?.ders);
  // Dersler dönüşümlü gider; hedefe uzaklığı belirgin olan ders iki konu üst üste gelebilir.
  const ac=x=>{const n=simdiNet(d,x),g=hedefNet(d,x);return n==null||g==null?null:g-n},fk=['matematik','turkce','fen'].filter(x=>konular.some(k=>k.ders===x)).map(x=>[x,ac(x)]).filter(x=>x[1]!=null).sort((a,b)=>b[1]-a[1]),zayif=fk.length>1&&fk[0][1]-fk[1][1]>=3?fk[0][0]:'';
  const dur=son[0]&&!(son[0]===zayif&&son[1]!==zayif)?son[0]:'';
  // Matematik, Türkçe ve Fen 4 katsayılıdır: öteki üç dersten bir konu, üç ağır konudan sonra gelir.
  const sonHafif=son.slice(0,3).some(x=>HAFIF.has(x)),uzak=x=>HAFIF.has(x)?(son.length>=3&&!sonHafif?(son.includes(x)?-.2-son.indexOf(x)/1e3:-.5):9):x===zayif&&dur!==x?-1:!dur?0:x===son[0]?2:x===son.find(y=>y!==son[0])?1:0;
  return {puan:p,liste:[...aday].sort((a,b)=>(p[b.id]||0)-(p[a.id]||0)||(uzak(a.ders)-uzak(b.ders))||(h?agirlik(b.id)-agirlik(a.id):0)||konular.indexOf(a)-konular.indexOf(b))}}
// Önümüzdeki n konu: her biri başlanmış sayılarak sıra ilerletilir.
export function siradaki(d,konular,n){const e={...d,konu:{...d.konu}},r=[];let t=Math.max(0,...Object.values(d.konu).map(x=>x.tarih||0));while(r.length<n){const k=sira(e,konular).liste[0];if(!k)break;r.push(k);e.konu[k.id]={asama:'bekle7',tarih:++t}}return r}
const yuk=k=>!k?ADIMLAR.reduce((a,x)=>a+x.dk,0)+10:k.asama==='kapandi'?0:k.asama==='bekle21'?5:k.asama==='bekle7'?10:ADIMLAR.slice(k.adim).reduce((a,x)=>a+x.dk,0)+10;
export const SURELER=[5,10,20,30,45,60];
// Kalan işi kalan güne böler. Hedefe uzak dersin konusuna anlatım ve ek soru payı biner. Haftada bir gün dinlenme, sonda üç hafta genel tekrar, %40 takılma payı.
export function hedefPlan(d,konular,t){const gun=kalanGun(d,t),oran=hedefOran(d);if(gun==null||oran==null)return null;
  const calis=Math.max(5,Math.round((gun-Math.min(TEKRAR_GUN,gun/3))*6/7)),uzak=x=>{const n=simdiNet(d,x),h=hedefNet(d,x);return n==null?.4:Math.max(0,(h-n)/sinavi(d).ders[x])},is=konular.reduce((a,k)=>a+yuk(d.konu[k.id])+(d.konu[k.id]&&d.konu[k.id].asama!=='calis'?0:uzak(k.ders)*100),0),biten=konular.filter(k=>d.konu[k.id]&&d.konu[k.id].asama!=='calis').length;
  const ham=is*1.4/calis+30/7,gunluk=SURELER.slice(1).find(x=>x>=ham)||60;
  const ders=Object.keys(sinavi(d).ders).map(x=>{const n=simdiNet(d,x),h=hedefNet(d,x);return {ders:x,n:sinavi(d).ders[x],simdi:n,hedef:h,ara:n==null||n>=h?null:Math.min(h,Math.max(Math.ceil(n+1),Math.round(n+(h-n)*Math.min(1,28/Math.max(28,gun-7)))))}});
  return {gun,gunluk,dar:ham>60,tekrar:gun<=TEKRAR_GUN,kalanKonu:konular.length-biten,biten,ders}}
// Geçme çizgisi hedefe göre değişir: hedefi yüksek olanın çizgisi de yüksektir.
export const gecmeSayisi=(d,n)=>Math.ceil(n*Math.max(.5,Math.min(.85,hedefOran(d)??.6))-1e-9);
// cevap: [{q,konu,dogru}]. Aynı tür sınav aynı kayda yazılır; tekrarı da orada görünür.
export function sinavBitti(d,{ders,tur,tek=''},cevap,t){const n=cevap.length;if(n<8||tur!=='sinav')return null;
  const key=[ders,tur,tek].join('|'),dogru=cevap.filter(x=>x.dogru).length,gecer=gecmeSayisi(d,n),y={},a={};cevap.forEach(x=>{a[x.konu]=(a[x.konu]||0)+1;if(!x.dogru)y[x.konu]=(y[x.konu]||0)+1});
  let r=acikSinav(d).find(x=>x.key===key);const ilk=!r;if(!r){r={key,ders,tur,tek,gecmis:[]};d.sinavlar.push(r)}
  r.gecmis.push({t,d:dogru,n});r.gecmis=r.gecmis.slice(-10);r.gecer=gecer;r.t=t;r.gecti=dogru>=gecer?t:0;r.yanlis=cevap.filter(x=>!x.dogru).map(x=>({q:x.q,konu:x.konu}));
  r.konular=r.gecti?[]:Object.keys(y).filter(k=>y[k]>=2||y[k]===a[k]).sort((k,l)=>y[l]-y[k]||y[l]/a[l]-y[k]/a[k]).slice(0,3);if(!r.gecti&&!r.konular.length)r.konular=Object.keys(y).sort((k,l)=>y[l]-y[k]).slice(0,3);r.sonra=r.gecti?0:t+2*GUN;
  // Konu bazlı tekrar: takılınan konu 3. basamaktan yeniden açılır. Başlanmamış konu sıranın önüne geçer.
  r.acilan=[];for(const k of r.konular){const z=d.konu[k];if(z&&z.asama!=='calis'){z.asama='calis';z.adim=adimNo('b3');z.sonra=0;r.acilan.push(k)}}
  if(!r.gecti){const c=r.konular.find(k=>d.konu[k]?.asama==='calis');if(c)d.aktif=c}
  d.sinavlar=d.sinavlar.slice(-40);return {...r,dogru,n,ilk}}
// Açık sınav varken yeni konuya geçilmez; yalnız takılınan konular ve onların ön koşulları açılır.
export function acikKonular(d,konular){const l=acikSinav(d);if(!l.length)return null;const s=new Set(l.flatMap(x=>x.konular));for(let b=-1;b!==s.size;){b=s.size;for(const k of konular)if(s.has(k.id))(k.onkosul||[]).forEach(o=>s.add(o))}return s}
export const kilitli=(d,konular,id)=>{const s=acikKonular(d,konular);return !!s&&!s.has(id)&&!d.konu[id]};
// Tekrar sınavı: en az 2 gün sonra ve takılınan konular onarılınca; onarım uzarsa 10. günde yine gelir.
export const tekrarHazir=(d,r,t)=>!r.gecti&&gunNo(r.sonra)<=gunNo(t)&&(r.konular.every(k=>d.konu[k]&&d.konu[k].asama!=='calis')||gunNo(t)-gunNo(r.t)>=10);
// Kapı sınavı yalnız bitirilmiş konulardan sorar; o kadar konu yoksa sınav seviye görmek içindir, kapı olmaz.
export const KAPI_KONU=3;
export function sinavKonulari(d,konular,ders,odak=[]){const l=konular.filter(k=>k.ders===ders),bit=l.filter(k=>odak.includes(k.id)||d.konu[k.id]&&d.konu[k.id].asama!=='calis').map(k=>k.id);return odak.length||bit.length>=KAPI_KONU?{kapi:true,ids:bit}:{kapi:false,ids:l.filter(k=>d.islenen[k.id]!==false).map(k=>k.id)}}
export const sinavDk=r=>({matematik:40,turkce:30,fen:30})[r.ders]||15;
export function sinavIsi(d,konular,t){const r=acikSinav(d).find(x=>tekrarHazir(d,x,t));if(r)return {tur:'sinav',key:r.key,dk:sinavDk(r),neden:'Geçemediğin sınavın tekrarı.'};
  if(!d.hedef?.puan||kalanGun(d,t)==null)return null;const hs=[0,6].includes(new Date(t).getDay()),son=Math.max(0,...d.sinavlar.map(x=>x.t));if(!hs||t-son<6*GUN)return null;
  const say=x=>konular.filter(k=>k.ders===x&&d.konu[k.id]&&d.konu[k.id].asama!=='calis').length,once=d.sinavlar.filter(x=>x.tur==='sinav').slice(-5).map(x=>x.ders),l=Object.keys(sinavi(d).ders).filter(x=>say(x)>=KAPI_KONU&&!acikSinav(d).some(r=>r.key===x+'|sinav|')).sort((a,b)=>once.lastIndexOf(a)-once.lastIndexOf(b));
  return l.length?{tur:'sinav',key:l[0]+'|sinav|',dk:sinavDk({ders:l[0]}),neden:'Hafta sonu sınavı.'}:null}
export function hedefOnar(b){const nes=o=>o&&typeof o==='object'&&!Array.isArray(o),say=Number.isFinite,h=b.hedef;b.hedef={sinav:SINAVLAR[h?.sinav]?h.sinav:'lgs',puan:say(h?.puan)&&h.puan>=200&&h.puan<=500?h.puan:0};
  const y=b.sinavYarim;if(!nes(y)||!Array.isArray(y.q)||!y.q.length||!Array.isArray(y.c)||y.c.length!==y.q.length||!Array.isArray(y.sr)||y.sr.length!==y.q.length||!y.q.every(x=>Array.isArray(x)&&typeof x[0]==='string'&&typeof x[1]==='string'))b.sinavYarim=null;
  b.sinavlar=b.sinavlar.filter(x=>nes(x)&&typeof x.key==='string'&&typeof x.ders==='string'&&typeof x.tur==='string'&&say(x.t)&&say(x.gecer)&&Array.isArray(x.konular)&&Array.isArray(x.yanlis)&&Array.isArray(x.gecmis)&&x.gecmis.length&&x.gecmis.every(g=>nes(g)&&say(g.d)&&say(g.n)&&say(g.t)));return b}
