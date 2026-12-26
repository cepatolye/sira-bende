// Yönetici görünümü: kim girer, hangi kayda yazar, örnek defterler, soru arama. Ekrandan bağımsızdır; araclar/test.mjs dener.
// Giriş kelimesi depoda yazmaz: yalnız tuzlanmış, yavaş ve kısaltılmış özeti durur. Bu bir güvenlik duvarı değil, kapı aralığıdır:
// öğrenci panele kazara girmesin diye vardır. Panelde öğrenci bilgisi ya da gizli bir şey bulunmaz.
import * as M from './motor.js';
import * as S from './deneme.js';
import {sinavBitti} from './hedef.js';
import {sorumEkle} from './sorum.js';
import {duz} from './bicim.js';
export const AD='Yönetici',DENEME_KELIME='Sınama Defteri';
// Büyük küçük harf, boşluk, İ/I/ı ve şapka farkı girişi bozmaz.
export const sade=s=>String(s??'').normalize('NFD').replace(/[\u0300-\u036f\u200b-\u200d\ufeff]/g,'').replace(/[Iı]/g,'i').toLowerCase().replace(/\s+/g,'');
const OZET={tuz:'f6bedd83cec1879b547190ae',tur:600000,ozet:'7914b'};
export async function ozetle(ad,tuz,tur){const y=new TextEncoder(),k=await crypto.subtle.importKey('raw',y.encode(sade(ad)),'PBKDF2',false,['deriveBits']),b=new Uint8Array(await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:y.encode(tuz),iterations:tur},k,24));return [...b].map(x=>x.toString(16).padStart(2,'0')).join('').slice(0,5)}
// Aynı ad iki kez hesaplanmaz. onizleme: yalnız ?onizleme'de geçen sınama kelimesi.
const bakilan=new Map();
export function yoneticiMi(ad,onizleme=false,o=OZET){const s=sade(ad);if(!s)return Promise.resolve(false);if(onizleme&&s===sade(DENEME_KELIME))return Promise.resolve(true);const a=o.tuz+s;if(!bakilan.has(a))bakilan.set(a,ozetle(s,o.tuz,o.tur).then(x=>x===o.ozet).catch(()=>false));return bakilan.get(a)}
// Öğrencinin kaydı ile yöneticininki ayrı anahtarda, ayrı fotoğraf deposunda durur.
export const kipAnahtari=ogr=>ogr+'-kip',kayitAnahtari=(ogr,y)=>y?ogr+'-yonetici':ogr;

/* ---------- örnek defterler ---------- */
export const DEFTERLER={dolu:['Çalışan öğrenci','35 gündür çalışıyor; denemesi, tekrarı, sonucu var'],ilk:['İlk gün','Yeni başladı, defteri boş'],takildi:['Sınavı geçemedi','Matematik sınavında takıldı, tekrarı bekliyor'],acilis:['İlk açılış','Uygulamayı ilk kez açan öğrencinin gördüğü']};
// Y: sınav yapısı, G: çözülmüş görünecek deneme (yoksa sonuçsuz kurulur)
export function ornek(ne,{Y,G,t}){const {GUN,gunAd,bos}=M,d=bos();if(ne==='acilis')return d;Object.assign(d,{ad:AD,basla:t,dakika:20});if(ne==='ilk')return d;
  Object.assign(d,{basla:t-35*GUN,neden:'Kendi atölyemi kurmak istiyorum.'});d.hedef.puan=450;
  const pu=(a,g)=>({d:a,n:5,t:t-g*GUN}),k=(asama,adim,g,x={})=>({asama,adim,sorular:{},ilk:pu(2,g),yedi:null,yirmibir:null,tarih:t-g*GUN,sonra:0,...x});
  d.konu={uslu:k('kapandi',9,33,{yedi:pu(4,24),yirmibir:pu(5,8),kapanis:t-8*GUN}),sozcuk:k('kapandi',9,31,{yedi:pu(4,22),yirmibir:pu(4,6),kapanis:t-6*GUN}),carpanlar:k('bekle21',9,20,{yedi:pu(5,10),sonra:t+4*GUN}),veri:k('bekle7',9,12,{sonra:t+2*GUN}),dna:k('bekle7',9,9,{sonra:t+3*GUN}),karekoklu:k('calis',4,2)};d.aktif='karekoklu';
  for(const g of [0,1,3,4,6,8,9,11,12,15,16,18,20,22])d.gunler[gunAd(t-g*GUN)]={dk:g?22:0,soru:g?14:0};
  d.hafta=[{t:t-7*GUN,iyi:'Üslü sayılar bitti',engel:'Akşam yorgunluğu',plan:'Yemekten sonra masaya otururum'}];
  const dis=(gun,ad,l)=>d.deneme.push({t:t-gun*GUN,ad,konular:[],ders:Object.fromEntries(['turkce','matematik','fen','inkilap','din','ingilizce'].map((x,n)=>[x,{d:l[n][0],y:l[n][1]}]))});
  dis(30,'Okul denemesi',[[9,6],[4,7],[8,6],[5,3],[7,2],[4,4]]);dis(16,'Kurs denemesi',[[11,6],[6,6],[9,6],[6,3],[8,1],[4,5]]);
  if(G){const Q=new Map(Object.values(G.ders).flat().map(q=>[q.id,q])),y=S.tamKur(G,Y,false,t-2*GUN),DK=6e4;
    y.ot.forEach((o,a)=>o.q.forEach(([id],j)=>{const z=(j*7+a*3+2)%20/20,g=Q.get(id).dogru;o.c[j]=z<.58?g:z<.83?(g+1)%4:null;o.sn[j]=j%17===5?250:40+j*13%90;o.im[j]=+(j%11===4)}));
    S.oturumBitir(y,t-2*GUN+66*DK);S.oturumBasla(y,t-2*GUN+80*DK);S.ilerlet(y,t-2*GUN+400*DK);const r=S.sonucYap(y,i=>Q.get(i));S.sonucKaydet(d,r);
    for(const x of S.yanlislar(r).slice(0,14))d.tuzak.push({q:x.id,konu:x.konu,t:t-2*GUN,sonra:t-GUN,kez:1,ok:0,bitti:0,secilen:null,sebep:'acele'})}
  const a=sorumEkle(d,{tur:'yazi',ders:'turkce',konu:'fiilimsi',metin:'“Gelen gideni aratır.” cümlesinde kaç fiilimsi vardır?',sik:['1','2','3','4'],dogru:1,not:'Gideni fiilimsi mi?'},t-2*GUN);a.sonra=t-1;
  sorumEkle(d,{tur:'kendi',ders:'matematik',konu:'uslu',metin:'Bir bakteri her saat ikiye bölünüyor. 1 bakteri 6 saat sonra kaç olur?',sik:['12','32','64','36'],dogru:2,tuzak:['2 ile 6’yı çarpmış','Bir bölünmeyi saymamış','','6’nın karesini almış']},t-3*GUN);
  if(ne==='takildi'){const c=[];for(let i=0;i<20;i++){const konu=['carpanlar','veri','uslu'][i%3],q=`${konu}-h0${1+(i/3|0)}`,dogru=i%4===0;c.push({q,konu,dogru});if(!dogru)d.tuzak.push({q,konu,t:t-3*GUN,sonra:t-GUN,kez:1,ok:0,bitti:0,secilen:null,sebep:''})}sinavBitti(d,{ders:'matematik',tur:'sinav'},c,t-3*GUN)}
  return d}

/* ---------- sorular ---------- */
export const ROL={yoklama:'Yoklama',calis:'Basamak',kanit7:'7. gün',kanit21:'21. gün',havuz:'Havuz',deneme:'Deneme'};
// Bir konunun soruları hangi kümelerde: [anahtar, adı, süzgeç]
export const KUMELER=[['hepsi','Hepsi',()=>1],['yoklama','Yoklama',q=>q.rol==='yoklama'],...[1,2,3,4].map(b=>['b'+b,`${b}. basamak`,q=>q.rol==='calis'&&q.basamak===b]),['kanit7','7. gün',q=>q.rol==='kanit7'],['kanit21','21. gün',q=>q.rol==='kanit21'],['havuz','Havuz',q=>q.rol==='havuz']];
export const dogruYazi=q=>q.sik?'ABCD'[q.dogru]:String(q.cevap??'');
const duzle=s=>duz(s).toLocaleLowerCase('tr').replace(/\s+/g,' ');
export const soruMetni=q=>[q.id,q.metin,q.kok,...(q.sik||[])].filter(Boolean).map(duzle).join(' ');
// Önce kimliği tutan, sonra bütün kelimeleri geçen sorular. l: [{q,konu}]
export function soruAra(l,aranan){const a=duzle(aranan).trim();if(a.length<2)return [];const k=a.split(' '),kim=new Set(k.map(x=>x.replace(/[^a-z0-9-]/g,''))),id=l.filter(x=>kim.has(x.q.id));if(id.length)return id;return l.filter(x=>{const m=soruMetni(x.q);return k.every(z=>m.includes(z))})}
