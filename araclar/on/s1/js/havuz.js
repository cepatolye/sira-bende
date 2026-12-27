// Soru çözme alanının kuralları: hangi soru çözülebilir, kaçı çözüldü, seri nasıl seçilir. Ekranı havuz-ekran.js'dedir.
// Yoklama soruları konuya başlayınca, 7. ve 21. gün soruları konu kapanınca açılır; önceden görülürse o yoklamalar bir şey ölçmez.
export const rolu=id=>{const m=/-(h?)(\d+)$/.exec(id);if(!m)return '';const n=+m[2];return m[1]?'havuz':n<=5?'yoklama':n<=17?'calis':n<=22?'kanit7':'kanit21'};
export const konusu=id=>id.replace(/-h?\d+$/,'');
export const acikMi=(rol,k,yonetici=false)=>yonetici||rol==='calis'||rol==='havuz'||rol==='yoklama'&&!!k?.ilk||rol.startsWith('kanit')&&k?.asama==='kapandi';
// Son cevap doğru muydu: 1, 0; hiç çözülmediyse undefined. 2.3 ve öncesinin kaydında yalnız konu içindeki cevaplar var.
export const sonCevap=(d,id)=>{const x=d.konu[konusu(id)]?.sorular?.[id];return d.coz[id]??(x?+!!x.d:undefined)};
export const DUZEY=[['hepsi','Karışık',()=>true],['isinma','Isınma',q=>q.basamak<=2],['orta','Orta',q=>q.basamak===3],['sinav','Sınav düzeyi',q=>q.basamak>=4]];
export const HANGI=[['yeni','Çözmediklerim'],['yanlis','Yanlış yaptıklarım'],['hepsi','Hepsi']];
export const ADET=[5,10,20,40];
const hangi=(d,ne)=>q=>ne==='hepsi'||(ne==='yanlis'?sonCevap(d,q.id)===0:!d.gordum[q.id]);
export const acikSorular=(sorular,d,konu,yonetici)=>sorular.filter(q=>acikMi(q.rol,d.konu[konu],yonetici)&&(yonetici||(q.gerek||[]).every(g=>d.konu[g]?.ilk||d.konu[g]?.asama==='kapandi')));
export const suz=(l,d,duzey,ne)=>{const f=DUZEY.find(x=>x[0]===duzey)[2];return l.filter(q=>f(q)&&hangi(d,ne)(q))};
// Az görülen önce gelir; seçilen seri ısınmadan sınav düzeyine doğru sıralanır.
export function sec(l,d,adet,r=Math.random){return l.map(q=>({q,s:(d.gordum[q.id]||0)+r()*.9})).sort((a,b)=>a.s-b.s).slice(0,adet).map(x=>x.q).sort((a,b)=>a.basamak-b.basamak)}
// sayi: icerik/soru-sayisi.json, {konu:[çalışma ve havuz, yoklama, kanıt]}. Konu dosyası inmeden sayı yazabilmek için.
export function ozet(d,sayi,yonetici=false){const o={};for(const i in sayi){const [a,y,k]=sayi[i],z=d.konu[i];o[i]={n:a+(acikMi('yoklama',z,yonetici)?y:0)+(acikMi('kanit7',z,yonetici)?k:0),coz:0,dogru:0}}
  for(const id in d.gordum){const i=konusu(id),x=o[i];if(!x||!acikMi(rolu(id),d.konu[i],yonetici))continue;x.coz++;if(sonCevap(d,id)===1)x.dogru++}
  for(const i in o)o[i].coz=Math.min(o[i].coz,o[i].n);return o}
export const topla=(o,ids)=>ids.reduce((a,i)=>o[i]?{n:a.n+o[i].n,coz:a.coz+o[i].coz,dogru:a.dogru+o[i].dogru}:a,{n:0,coz:0,dogru:0});
