// Öğrenme motoru. Ekrandan bağımsızdır; araclar/test.mjs bunu dener.
import {sira,sinavIsi,acikSinav,hedefOnar,SURELER} from './hedef.js';
import {denemeOnar} from './deneme.js';
import {sorumOnar,sorumVakti} from './sorum.js';
import {dersOnar} from './ders.js';
import {ekOnar,sonHafta} from './ek.js';
import {hamleOnar} from './hamle.js';
export const GUN=864e5;
export const gunNo=t=>{const d=new Date(t);return Math.floor((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()))/GUN)};
export const gunAd=t=>{const d=new Date(t);return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};
export const bos=()=>({v:1,ad:'',ilgi:'',neden:'',dakika:10,yazili:false,basla:0,islenen:{},konu:{},aktif:'',gunler:{},gordum:{},coz:{},hafta:[],tuzak:[],deneme:[],hedef:{sinav:'lgs',puan:0},sinavlar:[],sinavYarim:null,denemeYarim:null,optik:{},sonuclar:[],gorulen:{},sorum:[],izle:{},hamle:{},odak:{bas:0,tur:'',gun:{}},iz:{},yarim:null,ayar:{tema:'',ses:false,yazi:1,gunGizle:false,sureGizli:false,turGizli:false,dersHiz:1,dersSes:true}});
// Bir konunun yolu. Süreler dakika.
export const ADIMLAR=[
 {id:'yoklama',ad:'Yoklama',alt:'Nerede olduğunu görelim',dk:5},
 {id:'hap',ad:'Hap bilgi',alt:'Kısa kısa, balonlarla',dk:4},
 {id:'kagit',ad:'Kâğıtta izle',alt:'Çözüm satır satır yazılır',dk:4},
 {id:'b1',ad:'1. basamak: Anla',alt:'Neyin nesi olduğunu kavra',dk:4},
 {id:'b2',ad:'2. basamak: Kuralı kullan',alt:'Elin alışsın',dk:4},
 {id:'b3',ad:'3. basamak: Hayata bağla',alt:'Hikâyenin içinden bul',dk:5},
 {id:'hata',ad:'Hatayı bul',alt:'Yanlış satırı sen yakala',dk:3},
 {id:'soy',ad:'Soruyu soy',alt:'Gereksizi at, özü kalsın',dk:3},
 {id:'b4',ad:'4. basamak: Sınav seviyesi',alt:'Artık hazırsın',dk:7}];
export const adimNo=id=>ADIMLAR.findIndex(a=>a.id===id);
const yeniKonu=()=>({asama:'calis',adim:0,sorular:{},ilk:null,yedi:null,yirmibir:null,tarih:0,sonra:0});
export const konuDurum=(d,id)=>d.konu[id]||null;
export function konuBasla(d,id,t){if(!d.konu[id]){d.konu[id]=yeniKonu();d.konu[id].tarih=t}d.aktif=id;return d.konu[id]}
// Yoklama bitti: 4+ doğru ise konu bekletilip 7. gün yoklanır; değilse ilk kırılan basamağa göre yol açılır.
export function yoklamaBitti(d,id,sonuc,t){if(d.konu[id]?.ilk)return 'tekrar';const k=konuBasla(d,id,t);k.ilk={d:sonuc.filter(x=>x.dogru).length,n:5,t};
  if(k.ilk.d>=4){k.asama='bekle7';k.sonra=t+7*GUN;k.adim=ADIMLAR.length;if(d.aktif===id)d.aktif='';return 'biliyor'}
  k.adim=1;if(sonuc.some(x=>x.basamak===1&&!x.dogru)){k.anlat??={i:0,iste:1};return 'temel'}return 'orta'}
// "Baştan anlat": parça parça ilerler, kaldığı parçayı saklar. Zorunlu adım değildir.
export const anlatGerek=(k,z)=>!!(z?.anlat&&k?.asama==='calis'&&k.anlat&&(k.anlat.iste||k.anlat.i>0)&&!k.anlat.bitti);
export function anlatParca(d,id,i,n,zor,t){const k=d.konu[id]||konuBasla(d,id,t);const a=k.anlat??={i:0};a.i=i;a.zor=(a.zor||[]).filter(x=>x!==i-1);if(zor)a.zor.push(i-1);if(i>=n){a.bitti=t;a.i=0;if(k.asama!=='calis'&&d.aktif===id)d.aktif=''}return a}
export function adimBitti(d,id,adimId,t){const k=d.konu[id];const n=adimNo(adimId);if(n>=k.adim)k.adim=n+1;
  if(k.adim>=ADIMLAR.length&&k.asama==='calis'){k.asama='bekle7';k.sonra=t+7*GUN;if(d.aktif===id)d.aktif=''}return k}
// 7. ve 21. gün kanıtı. 5'te 4 geçer.
export function kanitBitti(d,id,sonuc,t){const k=d.konu[id];const p={d:sonuc.filter(x=>x.dogru).length,n:5,t};k.zor=0;
  if(k.asama==='bekle7'){k.yedi=p;if(p.d>=4){k.asama='bekle21';k.sonra=t+14*GUN;return 'gecti7'}}
  else{k.yirmibir=p;if(p.d>=4){k.asama='kapandi';k.kapanis=t;k.sonra=0;return 'kapandi'}}
  const kirik=Math.min(...sonuc.filter(x=>!x.dogru).map(x=>x.basamak));k.asama='calis';k.adim=adimNo('b'+Math.max(1,kirik));k.sonra=0;return 'acildi'}
export const vakti=(d,t)=>Object.entries(d.konu).filter(([,k])=>(k.asama==='bekle7'||k.asama==='bekle21')&&gunNo(k.sonra)<=gunNo(t)).sort((a,b)=>a[1].sonra-b[1].sonra).map(([id])=>id);
// Basamak: 3 sorudan 2 doğru geçer. Dönüş: devam | gecti | in
export function basamakDurum(sonuc,toplam=3){const d=sonuc.filter(x=>x.dogru).length,y=sonuc.length-d;if(d>=2)return 'gecti';if(sonuc.length>=toplam||y>=2)return 'in';return 'devam'}
// Tuzak defteri: yanlış soru 1, 3, 7 gün sonra geri gelir; üst üste iki kez çözülünce çıkar.
export function tuzakEkle(d,q,konu,secilen,t,sebep){let x=d.tuzak.find(z=>z.q===q);if(!x){x={q,konu,t,kez:0};d.tuzak.push(x)}Object.assign(x,{secilen,sebep:sebep||x.sebep||'',ok:0,sonra:t+GUN,kez:x.kez+1,bitti:0});return x}
export function tuzakTekrar(d,q,dogru,t){const x=d.tuzak.find(z=>z.q===q);if(!x)return null;if(dogru){if(x.sonOk===gunNo(t))return x;x.sonOk=gunNo(t);x.ok++;x.sonra=t+(x.ok===1?3:7)*GUN;if(x.ok>=2)x.bitti=t}else{x.ok=0;x.kez++;x.sonra=t+GUN}return x}
export const tuzakVakti=(d,t)=>d.tuzak.filter(x=>!x.bitti&&gunNo(x.sonra)<=gunNo(t)).sort((a,b)=>a.sonra-b.sonra);
// Sıradaki konu: denemede takılınan konular öne geçer, eksik ön koşul varsa önce o gelir, dersler dönüşümlü gider.
export function oner(d,konular){
  const {liste:aday,puan}=sira(d,konular);if(!aday.length)return null;const ilk=aday[0];for(const o of ilk.onkosul||[]){const y=aday.find(k=>k.id===o);if(y)return {...y,neden:`${ilk.ad} için önce bu lazım.`}}
  return {...ilk,neden:puan[ilk.id]?acikSinav(d).some(x=>x.konular.includes(ilk.id))?'Sınavda burada takılmıştın.':'Denemede burada takılmıştın.':''};
}
export const sureDk=d=>d.yazili?5:d.dakika;
// Bugünün planı: önce kanıtı gelenler, sonra birkaç tuzak, sonra aktif konunun sıradaki adımları.
export function plan(d,konular,t){
  const hedef=sureDk(d),is=[];let dk=0;const v=vakti(d,t);
  if(v.length){is.push({tur:'kanit',konu:v[0],dk:5});dk+=5}
  const si=!d.yazili&&sinavIsi(d,konular,t);if(si&&dk<hedef){is.push(si);dk+=si.dk}
  const tz=tuzakVakti(d,t),ta=Math.min(acikSinav(d).length&&hedef>=10?6:3,tz.length);if(ta&&(dk<hedef)){const x=ta>3?5:2;is.push({tur:'tuzak',adet:ta,dk:x});dk+=x}
  const sv=Math.min(3,sorumVakti(d,t).length);if(sv&&dk<hedef){is.push({tur:'sorum',adet:sv,dk:sv*2});dk+=sv*2}
  let id=d.aktif&&d.konu[d.aktif]?.asama==='calis'?d.aktif:Object.keys(d.konu).find(k=>d.konu[k].asama==='calis');let neden='';
  // Son hafta yeni konu açılmaz: bitmiş konulardan, en çok yanlış yapılandan karışık soru gelir.
  const sh=sonHafta(d,t);if(!id&&!sh){const o=oner(d,konular);if(o){id=o.id;neden=o.neden}}
  const A=d.konu[d.aktif]?.anlat;if(A&&A.i>0&&!A.bitti&&konular.find(k=>k.id===d.aktif)?.anlat)id=d.aktif;
  if(id&&(id===d.aktif&&A?.i>0&&!A.bitti||anlatGerek(d.konu[id],konular.find(k=>k.id===id)))){if(dk<hedef||!is.length)is.push({tur:'anlat',konu:id,dk:6});return is}
  if(id){let n=d.konu[id]?.adim||0;while(n<ADIMLAR.length&&(dk<hedef||!is.some(x=>x.tur==='adim'))){if(is.some(x=>x.tur==='adim')&&dk+ADIMLAR[n].dk>hedef+2)break;if(dk>=hedef&&is.length)break;is.push({tur:'adim',konu:id,adim:ADIMLAR[n].id,dk:ADIMLAR[n].dk,neden});neden='';dk+=ADIMLAR[n].dk;n++;if(n===1)break}}
  if(!id&&sh&&dk<hedef){const y={};d.tuzak.forEach(x=>{if(!x.bitti)y[x.konu]=(y[x.konu]||0)+1});const l=Object.keys(d.konu).filter(k=>konular.some(z=>z.id===k)).sort((a,b)=>(y[b]||0)-(y[a]||0));if(l.length)is.push({tur:'soru',konu:l[gunNo(t)%Math.min(3,l.length)],dk:10,neden:'Son hafta: yeni konu yok, tekrar var.'});return is}
  const ac=acikSinav(d)[0];if(!id&&ac&&ac.konular.length&&dk<hedef&&!is.some(x=>x.tur==='sinav'))is.push({tur:'soru',konu:ac.konular[gunNo(t)%ac.konular.length],dk:10,neden:'Tekrar sınavına hazırlık.'});
  return is}
// Basamak iki turda da geçilemedi: bir alt basamağa dönülür. 1. basamakta hap bilgiye, anlatımı varsa oraya.
export function basamakKaldi(d,id,b,anlatVar){const k=d.konu[id];if(k.asama!=='calis')return b;k.kaldi=(k.kaldi||0)+1;k.adim=b>1?adimNo('b'+(b-1)):adimNo('hap');if(b===1&&anlatVar)k.anlat={i:0,zor:k.anlat?.zor||[],iste:1};return b-1}
export function islendi(d,t,dk,soru=0){const g=d.gunler[gunAd(t)]??={dk:0,soru:0};g.dk+=dk;g.soru+=soru;return g}
export const haftaBasi=t=>{const x=new Date(t);x.setHours(12,0,0,0);x.setDate(x.getDate()-((x.getDay()+6)%7));return +x};
export const haftaGunleri=(d,t)=>Array.from({length:7},(_,i)=>{const x=haftaBasi(t)+i*GUN;return {t:x,ad:gunAd(x),is:!!(d.gunler[gunAd(x)]?.dk||d.gunler[gunAd(x)]?.soru||d.odak?.gun?.[gunAd(x)])}});
export const net=(d,y)=>Math.round((d-y/3)*100)/100;
// Veliye giden özet. Net, yanlış sayısı ve kaçan gün YAZILMAZ.
const AILE=['Bu akşam 20 dakika televizyonun sesini kısın, çalışma saatini birlikte seçin.','“Bugün en çok neye takıldın?” diye sorun, cevabı düzeltmeden dinleyin.','Bir akşam çayını onun masasına götürün; soru sormadan bırakın.','Sizin vazgeçmeyip başardığınız bir işi anlatın. Ders çıkarmadan.','Uyku saatini birlikte konuşun. Dinlenen kafa daha iyi öğrenir.','Hafta sonu bir saat dışarı çıkın. O saat ders konuşmayın.','“Bana şu konuyu anlatsana” deyin. Anlatan daha iyi öğrenir.','Bu hafta kimseyle kıyaslamayın; yalnız geçen haftaki haliyle konuşun.'];
export function veliOzet(d,konular,t){const ad=d.ad||'Çocuğunuz',bas=haftaBasi(t);const h=haftaGunleri(d,t).filter(x=>x.is).length;const adi=id=>konular.find(k=>k.id===id)?.ad;const s=[];
  s.push(d.ayar.gunGizle?`${ad} çalışmasını sürdürüyor.`:h?`${ad} bu hafta ${h} gün çalıştı.`:`${ad} bu haftaya yeni başlıyor.`);
  for(const [id,k] of Object.entries(d.konu)){if(k.kapanis>=bas)s.push(`“${adi(id)}” konusunu kapattı: üç hafta sonra yeni sorularla da çözdü.`);else if(k.yedi?.t>=bas&&k.asama==='bekle21')s.push(`“${adi(id)}” iyiye gidiyor: bir hafta sonra yeni sorularla yeniden çözdü.`)}
  const c=Object.keys(d.konu).find(k=>d.konu[k].asama==='calis');if(c)s.push(`Şu an “${adi(c)}” üzerinde çalışıyor.`);
  const no=Math.floor(gunNo(t)/7);return {metin:s.join(' '),aile:AILE[no%AILE.length],soyleme:'“Netin kaç oldu?”',soyle:h?'“Emek verdiğini görüyorum.”':'“Ne zaman başlamak istersen yanındayım.”'}}

// Haftalık görüşme kâğıdı. Bunu çocuk kendi isteğiyle, seçtiği kişiye gönderir.
export function gorusmeOzet(d,konular,t,h){const ad=d.ad||'Öğrenci',adi=id=>konular.find(k=>k.id===id)?.ad||id,son=t-7*GUN,s=[`${ad}, haftalık görüşme kâğıdı`];
  const g=Array.from({length:7},(_,i)=>d.gunler[gunAd(t-i*GUN)]).filter(x=>x&&(x.dk||x.soru));s.push(`Son 7 günde ${g.length} gün çalıştı, ${g.reduce((a,x)=>a+(x.soru||0),0)} soru çözdü.`);
  const c=Object.entries(d.konu).filter(([,k])=>k.asama==='calis').map(([i])=>adi(i));if(c.length)s.push(`Üzerinde çalıştığı: ${c.join(', ')}.`);
  const say={};d.tuzak.filter(x=>!x.bitti&&x.t>=son).forEach(x=>say[x.konu]=(say[x.konu]||0)+1);const z=Object.entries(say).sort((a,b)=>b[1]-a[1]).slice(0,3).map(([i])=>adi(i));if(z.length)s.push(`En çok takıldığı: ${z.join(', ')}.`);
  if(h.iyi)s.push(`İyi giden: ${h.iyi}`);if(h.engel)s.push(`Zorlayan: ${h.engel}`);if(h.plan)s.push(`Gelecek hafta planı: ${h.plan}`);return s.join('\n')}
export function haftaYaz(d,t,h){const b=haftaBasi(t);d.hafta=d.hafta.filter(x=>haftaBasi(x.t)!==b);d.hafta.push({t,iyi:h.iyi,engel:h.engel,plan:h.plan});d.hafta=d.hafta.slice(-30);return d.hafta.at(-1)}
// Kanıt soruları: önce hiç görülmemişler (önce bu yoklamanınkiler), yetmezse en eski görülenler. {sorular, yeni}
export function kanitSec(sorular,gorulen,rol){const p=q=>q.rol===rol?0:q.rol==='calis'||q.rol==='yoklama'?1:q.rol==='havuz'?1.5:2,istenen=rol==='kanit7'?[2,2,3,3,4]:[2,3,3,4,4];
  const taze=sorular.filter(q=>!gorulen[q.id]&&!q.gerek&&(q.rol===rol||q.basamak>1)).sort((a,b)=>p(a)-p(b)),eski=sorular.filter(q=>gorulen[q.id]&&q.basamak>1).sort((a,b)=>gorulen[a.id].t-gorulen[b.id].t),sec=[];
  for(const havuz of [taze,eski])for(const kati of [true,false])for(const b of istenen){if(sec.length>=5)break;const eksik=istenen.filter(x=>x===b).length-sec.filter(q=>q.basamak===b).length;const q=havuz.find(q=>!sec.includes(q)&&(kati?q.basamak===b&&eksik>0:true));if(q)sec.push(q)}
  return {sorular:sec.sort((x,y)=>x.basamak-y.basamak),yeni:sec.filter(q=>!gorulen[q.id]).length}}
// Basamağın 3 sorusu: önce hiç görülmemiş basamak soruları, sonra havuzdan görülmemişler, en son az görülenler. `at`: bu turda sorulanlar.
export function basamakSec(sorular,b,gorulen,{at=[],n=3,r=Math.random}={}){const p=q=>gorulen[q.id]?2+gorulen[q.id]:q.rol==='calis'?0:1;
  return sorular.filter(q=>q.basamak===b&&(q.rol==='calis'||q.rol==='havuz'&&!q.gerek)&&!at.includes(q.id)).map(q=>({q,s:p(q)+r()*.9})).sort((x,y)=>x.s-y.s).slice(0,n).map(x=>x.q)}
// Kaydı okurken bozuk parçaları ayıklar; hiç okunamıyorsa null döner.
export function onar(x){const b=bos();if(!x||typeof x!=='object'||Array.isArray(x)||x.v!==1)return null;const nes=o=>o&&typeof o==='object'&&!Array.isArray(o),say=n=>Number.isFinite(n);
  for(const k in b)if(k!=='yarim'&&typeof x[k]===typeof b[k]&&x[k]!==null&&Array.isArray(x[k])===Array.isArray(b[k]))b[k]=x[k];
  b.ayar={...bos().ayar,...b.ayar};if(!SURELER.includes(b.dakika))b.dakika=10;if(!say(b.basla))b.basla=0;
  const ASAMA=['calis','bekle7','bekle21','kapandi'],puan=p=>nes(p)&&say(p.d)&&say(p.n)&&say(p.t)?p:null,konu={};
  for(const [i,k] of Object.entries(b.konu))if(nes(k)&&ASAMA.includes(k.asama)){const adim=say(k.adim)?Math.max(0,Math.min(ADIMLAR.length,k.adim)):0;konu[i]={...k,anlat:nes(k.anlat)&&say(k.anlat.i)?{...k.anlat,zor:Array.isArray(k.anlat.zor)?k.anlat.zor.filter(say):[]}:undefined,adim,sorular:nes(k.sorular)?Object.fromEntries(Object.entries(k.sorular).filter(([,q])=>nes(q)&&say(q.t))):{},ilk:puan(k.ilk),yedi:puan(k.yedi),yirmibir:puan(k.yirmibir),tarih:say(k.tarih)?k.tarih:0,sonra:say(k.sonra)?k.sonra:0};if(k.asama==='calis'&&adim>=ADIMLAR.length)konu[i].adim=ADIMLAR.length-1}b.konu=konu;
  b.hafta=b.hafta.filter(h=>nes(h)&&say(h.t)&&['iyi','engel','plan'].every(a=>typeof h[a]==='string'));b.gordum=Object.fromEntries(Object.entries(b.gordum).filter(([,n])=>say(n)));b.coz=Object.fromEntries(Object.entries(b.coz).filter(([,n])=>n===0||n===1));b.tuzak=b.tuzak.filter(t=>nes(t)&&typeof t.q==='string'&&typeof t.konu==='string'&&say(t.sonra)&&say(t.t));b.deneme=b.deneme.filter(t=>nes(t)&&say(t.t)&&nes(t.ders)&&Array.isArray(t.konular)&&Object.values(t.ders).every(v=>nes(v)&&say(v.d)&&say(v.y)));b.gunler=Object.fromEntries(Object.entries(b.gunler).filter(([,g])=>nes(g)&&say(g.dk)));
  hedefOnar(b);denemeOnar(b);sorumOnar(b);dersOnar(b);ekOnar(b);hamleOnar(b);
  if(nes(x.yarim)&&nes(x.yarim.is)&&say(x.yarim.t))b.yarim=x.yarim;return b}
// Şıkların ekrandaki sırası: karışık gelir; "Yalnız I, I ve II" ya da "I. cümle, II. cümle" gibi numaralı şıklar sınavdaki gibi küçükten büyüğe dizilir.
export function sikSira(q,karistir){const R={I:1,II:2,III:3,IV:4,V:5,VI:6},a=(q.sik||[]).map(s=>{const m=String(s).replace(/[*_\u2060\u200b]/g,'').replace(/\u00a0/g,' ').trim().match(/^(?:Yalnız |Only )?([IV]+(?:(?:, | ve | and )[IV]+)*)(?=$|[ .])/);return m&&m[1].split(/, | ve | and /).map(x=>R[x]||9)}),d=a.map((_,i)=>i);
  if(a.some(x=>!x)||new Set(a.map(String)).size<a.length)return karistir(d);return d.sort((x,y)=>a[x].length-a[y].length||a[x].findIndex((v,i)=>v!==a[y][i])>=0&&(i=>a[x][i]-a[y][i])(a[x].findIndex((v,i)=>v!==a[y][i])))}
