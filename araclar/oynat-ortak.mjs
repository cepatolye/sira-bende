// Gerçek tarayıcıda oynatma araçlarının ortak parçaları. Uygulama bir çerçevede açılır, düğmelerine basılır.
const P=new URLSearchParams(location.search);export const KOK=P.get('u')?`./${P.get('u')}`:'../',EK=P.get('ek')||globalThis.OYNAT_EK||'',ANAH='sira-bende-onizleme'+(EK?'-'+EK:''),OGR='sira-bende-1',F=document.getElementById('f');
export const {bos,GUN}=await import(KOK+'js/motor.js');
const satir=(t,c)=>{const li=document.createElement('li');li.textContent=t;li.className=c;document.getElementById('liste').append(li)};
export const tamam=(t,ok=true)=>{if(!ok)throw Error(t);satir('tamam: '+t,'')},ayni=(a,b)=>JSON.stringify(a)===JSON.stringify(b),uyu=ms=>new Promise(r=>setTimeout(r,ms));
export const W=()=>F.contentWindow,D=()=>F.contentDocument,$=s=>D().querySelector(s),$$=s=>[...D().querySelectorAll(s)],kayit=()=>JSON.parse(localStorage.getItem(ANAH));
// Uygulama kapanırken kaydını bir kez daha yazar; deneme kaydı bu yüzden çerçeve boşaldıktan sonra konur.
let konacak=null;export const kur=k=>{konacak=JSON.stringify(k)};
export const bekle=async(f,ne)=>{for(let i=0;i<600;i++){try{const x=await f();if(x)return x}catch{}await uyu(20)}throw Error('beklenen gelmedi: '+ne)};
export const bas=async s=>(await bekle(()=>{const e=typeof s==='string'?$(s):s();return e&&!e.disabled&&e},String(s))).click();
export const yazili=t=>()=>$$('button,a.dg').find(b=>b.textContent.trim().startsWith(t)&&b.offsetParent);
export const ac=async(h,once)=>{F.src='about:blank';await uyu(80);if(konacak){localStorage.setItem(ANAH,konacak);konacak=null}F.src=`${KOK}?onizleme${EK?'='+EK:''}#/${h}`;await bekle(()=>$('#ana h1')&&$('#alt').innerHTML,h);once?.()};
export const tasma=ne=>{if(D().documentElement.scrollWidth>W().innerWidth+1)tamam(ne+': yana taşıyor',false)};
export const doldur=(s,v)=>{const e=$(s);e.value=v;e.dispatchEvent(new (W().Event)('input',{bubbles:true}));e.dispatchEvent(new (W().Event)('change',{bubbles:true}))};
export const dosyaVer=(s,dosya)=>{const t=new (W().DataTransfer)();t.items.add(dosya);const e=$(s);e.files=t.files;e.dispatchEvent(new (W().Event)('change',{bubbles:true}))};
// Eski sürümden (1.6) kalma öğrenci kaydı: `sil` listesindeki yeni alanlar yoktur.
export function eskiKayit(sil=[]){const t=Date.now(),e=bos();sil.forEach(a=>delete e[a]);return Object.assign(e,{basla:t-40*GUN,ad:'Eski',dakika:20,neden:'Lise',hedef:{sinav:'lgs',puan:450},hafta:[{t:t-8*GUN,iyi:'a',engel:'b',plan:'c'}],gunler:{'2026-12-01':{dk:20,soru:12}},gordum:{'x-1':2},tuzak:[{q:'uslu-01',konu:'uslu',t:t-GUN,sonra:t+5*GUN,kez:1,ok:0,bitti:0,secilen:null,sebep:''}],
  konu:{uslu:{asama:'kapandi',adim:9,sorular:{},ilk:{d:4,n:5,t:1},yedi:null,yirmibir:null,tarih:t-30*GUN,sonra:0}},deneme:[{t:t-9*GUN,ad:'Okul',ders:{turkce:{d:12,y:4},matematik:{d:7,y:6}},konular:[]}]})}
const oz=k=>[k.ad,k.neden,k.hedef,k.hafta,k.konu.uslu.asama,k.konu.uslu.ilk,k.gunler['2026-12-01'],k.gordum['x-1'],k.deneme[0],k.tuzak[0]];
export const eskiAyni=(k,e)=>ayni(oz(k),oz(e));
export async function oynat(f){const o=localStorage.getItem(OGR);try{await f();tamam('öğrencinin kendi kaydına dokunulmadı',localStorage.getItem(OGR)===o);document.getElementById('durum').textContent='HEPSİ TAMAM'}catch(e){document.getElementById('durum').textContent='TUTMADI';satir('TUTMADI: '+e.message,'kotu')}}
