// oynat-ders.html'in kodu. d=uslu: hangi ders; boşsa hepsi sessiz, ilki üç hâliyle de oynatılır.
import {KOK,tamam,uyu,W,D,$,$$,kayit,kur,bekle,bas,ac,tasma,eskiKayit,eskiAyni,oynat} from './oynat-ortak.mjs?2';
const p=new URLSearchParams(location.search),{duz,bicim}=await import(KOK+'js/bicim.js');
const al=async f=>{for(const y of [KOK,'../']){const r=await fetch(`${y}icerik/${f}.json`);if(r.ok)return r.json()}};
const liste=Object.keys(await al('dersler')),ids=p.get('d')?p.get('d').split(','):liste;
const T=document.createElement('div'),tara=s=>{T.innerHTML=bicim(s);return T.textContent.replace(/\s/g,'')},yaz=e=>e.textContent.replace(/\s/g,'');
// Zamanı hızlandırır; istenirse sahte Türkçe ses ya da "hareketi azalt" ayarı koyar.
let soylenen=[];const HIZ=60;
const hazirla=({ses,hareketsiz})=>{const w=W(),z=w.setTimeout.bind(w);w.setTimeout=(f,ms,...a)=>z(f,(ms||0)/HIZ,...a);soylenen=[];let n=0;
  const S={getVoices:()=>ses?[{lang:'en-US',name:'x'},{lang:'tr_TR',name:'sahte',localService:true}]:[{lang:'en-US',name:'x'}],cancel(){n++},speaking:false,addEventListener(){},removeEventListener(){},
    speak(u){const no=++n;soylenen.push([u.text,u.rate,u.lang]);z(()=>{if(n===no)u.onend?.({})},Math.max(4,u.text.length*60/HIZ))}};
  Object.defineProperty(w,'speechSynthesis',{value:S,configurable:true});w.SpeechSynthesisUtterance=class{constructor(t){this.text=t}};
  const mm=w.matchMedia.bind(w);w.matchMedia=q=>/reduced-motion/.test(q)?{matches:!!hareketsiz}:mm(q)};
const gir=async(id,a)=>{await ac('dersler',()=>hazirla(a));W().location.hash='#/izle/'+id;await bekle(()=>$('#koy')&&$('.tuval'),'oynatıcı')};
// Dersi oynatır, bütün altyazıları toplar. yanlis: ilk soruyu bilerek yanlış yapar.
async function izle(id,L,yanlis){
  const gor=new Set();let bitti=false,ilk=yanlis,canli=false;
  const oku=()=>{const e=$('#ay');if(e)gor.add(yaz(e));if($('.yaziliyor,.ciziliyor'))canli=true};
  const g=new (W().MutationObserver)(oku);g.observe(D().body,{childList:true,subtree:true,attributes:true});await bas('#koy');oku();
  for(let i=0;i<9000&&!bitti;i++){await uyu(8);if($('#yb')){bitti=true;break}
    if($('.akis .sik')&&!$('.akis .sik.dogru,.akis .sik.yanlis')){
      const k=yaz($('.akis .kokcumle')),q=L.sahne.flatMap(s=>[s.soru,s.soru2]).find(q=>q&&k===tara(q.kok));
      if(!q){tamam(id+': ekrandaki soru bulunamadı',false);break}
      tasma(id+' soru');const x=ilk?(q.dogru+1)%3:q.dogru;ilk=false;await bas(`.akis .sik[data-i="${x}"] button`)}}
  g.disconnect();tamam(id+': ders sonuna kadar kendi aktı',bitti);return {gor,canli}}
const hepsi=(r,L)=>L.sahne.every(s=>s.adim.every(a=>r.gor.has(tara(a.de))));
oynat(async()=>{
  const eski=eskiKayit(['izle','sorum']);delete eski.ayar.dersSes;delete eski.ayar.dersHiz;
  const id=ids[0],L=await al('ders-'+id),adim=L.sahne.flatMap(s=>s.adim).length,ay=()=>yaz($('#ay')),de=(s,a)=>tara(L.sahne[s].adim[a].de);
  kur(eski);await gir(id,{ses:1});await bekle(()=>/Ses açık/.test($('#kses').textContent),'ses');tasma('oynatıcı');
  let r=await izle(id,L,true);tamam(`sesli: ${adim} adımın altyazısı göründü`,hepsi(r,L));
  tamam('sesli: her adım okundu, dil Türkçe',soylenen.length>=adim&&soylenen.every(x=>x[2]==='tr-TR'));
  tamam('okunan metinde işaret yok',!soylenen.some(x=>/[√^{}×÷*=_]/.test(x[0])));tamam('sesli: çizim canlandı',r.canli);
  tamam('yanlış cevapta başka türlü anlattı',L.sahne.some(s=>s.yine?.every(a=>r.gor.has(tara(a.de)))));
  tamam('ders bitti diye yazıldı, eski kayıt yerinde',kayit().izle[id].bitti>0&&eskiAyni(kayit(),eski));
  kur(eski);await gir(id,{});await bekle(()=>/Türkçe ses yok/.test($('#kses').textContent),'ses yok yazısı');
  r=await izle(id,L);tamam('sessiz: altyazıyla sonuna kadar aktı',hepsi(r,L));tamam('sessiz: ses kullanılmadı',!soylenen.length);
  kur(eski);await gir(id,{hareketsiz:1});r=await izle(id,L);tamam('hareketsiz: bütün adımlar geldi',hepsi(r,L));tamam('hareketsiz: hiçbir şey canlanmadı',!r.canli);
  // kumanda
  kur(eski);await gir(id,{});await bas('#koy');await bas('#koy');const a1=ay();await uyu(400);tamam('duraklatınca duruyor',ay()===a1);
  await bas('#kbas');await bas('#koy');tamam('baştan alıyor',ay()===de(0,0));await bas('#kil');await bas('#kil');tamam('ileri: iki adım geçti',ay()===de(0,2));
  await bas('#kger');tamam('geri: bir adım döndü',ay()===de(0,1));
  await bas('#khz');tamam('hız değişti ve saklandı: '+$('#khz').textContent,kayit().ayar.dersHiz===1.5);
  // yarım bırakıp dönme
  const k=kayit();k.izle={[id]:{s:1,bitti:0,kez:0,t:1}};kur(k);await gir(id,{});await bas('#koy');tamam('kaldığı bölümden sürüyor',ay()===de(1,0));
  W().location.hash='#/konu/'+id;await bekle(()=>$('.mr[href*="izle/'+id+'"]'),'konu sayfasında ders satırı');tamam('konu sayfasında ders satırı var',true);
  for(const x of ids.slice(1)){const l=await al('ders-'+x);kur(eski);await gir(x,{});r=await izle(x,l);tamam(x+': bütün adımlar',hepsi(r,l))}
});
