// Soru çöz: dersi ve konuyu seç, düzeyi ve sayıyı seç, art arda çöz. Her sorudan sonra adım adım çözüm açılır.
import * as H from './havuz.js';
export default function havuzEkran(u){
  const {$,$$,ana,K,koy,bag,git,kon,konuAl,liste,simdi,yaz,DERS,M}=u,D=u.D,Y=u.yonetici;
  let S={duzey:'hepsi',ne:'yeni',adet:10,cozum:'hemen'},sonKonu='';
  const sayi=o=>`${o.n} soru${o.coz?`: ${o.coz} çözdün, ${o.dogru} doğru`:''}`;
  const halka=o=>`<span class="hal" aria-hidden="true"><i style="height:${o.n?Math.round(o.coz/o.n*100):0}%"></i></span>`;
  const cubuk=o=>`<div class="cubuk" aria-hidden="true"><i class="kp" style="flex:${o.dogru}"></i><i class="sr" style="flex:${o.coz-o.dogru}"></i><i style="flex:${Math.max(o.n-o.coz,.001)}"></i></div>`;
  const oz=()=>H.ozet(D(),u.sayilar(),Y);
  // Başka ekranlara konan satırlar: dersin ya da konunun kaç sorusu var, kaçı çözüldü.
  const satir=ders=>{const ids=u.konular().filter(k=>!ders||k.ders===ders).map(k=>k.id),t=H.topla(oz(),ids),ad=DERS[ders]||'Altı ders';return t.n&&{h:'havuz',s:'soru',ad:'Soru çöz',alt:t.coz?`${ad}: ${t.coz} çözdün, ${t.n-t.coz} soru daha var`:`${ad}: ${t.n} soru, adım adım çözümlü`}};
  const konuSatir=id=>{const o=oz()[id];return o&&{h:'havuz/'+id,s:'soru',dz:kon(id).ders,ad:'Soru çöz',alt:sayi(o)}};
  const E={};
  E.havuz=async p=>{if(p)return konuSec(p);const ders=u.dersSec(),l=u.konular().filter(k=>k.ders===ders),o=oz(),t=H.topla(o,l.map(k=>k.id)),yl=D().tuzak.filter(x=>!x.bitti).length;
    koy(`<h1>Soru çöz</h1>${u.dersSekme('hvders')}<div class="konuozet"><p><strong>${DERS[ders]}: ${t.n} soru.</strong> ${t.coz?`${t.coz} çözdün, ${t.dogru} doğru.`:'Bir konu seç, istediğin kadar çöz.'}</p>${cubuk(t)}</div>
    <section class="yigin"><h2>Bir konu seç</h2>${liste(l.map(k=>({h:'havuz/'+k.id,ad:K(k.ad),alt:sayi(o[k.id]),on:halka(o[k.id])})))}</section>
    <section class="yigin"><h2>Konuları karıştır</h2>${liste({h:'prova',s:'karisik',ad:'Karışık 10 soru',alt:'Sınavdaki gibi, konu söylemeden'},yl&&{h:'tuzak',s:'tuzak',ad:'Tuzak defteri',alt:`${yl} yanlış sorun bekliyor`})}</section>`,{dz:ders})};
  async function konuSec(id){const z=kon(id);if(!z)return git('havuz');const k=await konuAl(id),d=D(),hepsi=H.acikSorular(k.sorular,d,id,Y),o=oz()[id],n=(dz,ne)=>H.suz(hepsi,d,dz,ne).length;
    if(sonKonu!==id){sonKonu=id;S={...S,duzey:'hepsi',ne:'yeni'}}if(!n('hepsi',S.ne))S.ne='hepsi';
    const cip=(g,i,ad,say)=>`<button class="cip" data-g="${g}" data-v="${i}" aria-pressed="${String(S[g])===String(i)}" ${say===0?'disabled':''}>${ad}${say===undefined?'':` <span class="say">${say}</span>`}</button>`;
    const ciz=()=>{if(!n(S.duzey,S.ne))S.duzey='hepsi';const kac=Math.min(S.adet,n(S.duzey,S.ne));
      koy(`<h1>${K(k.ad)}</h1><div class="konuozet"><p>${sayi(o)}.</p>${cubuk(o)}</div>
      <section class="yigin"><h2>Hangi sorular?</h2><div class="cipler">${H.HANGI.map(([i,a])=>cip('ne',i,a,n('hepsi',i))).join('')}</div></section>
      <section class="yigin"><h2>Düzey</h2><div class="cipler">${H.DUZEY.map(([i,a])=>cip('duzey',i,a,n(i,S.ne))).join('')}</div></section>
      <section class="yigin"><h2>Kaç soru?</h2><div class="cipler">${H.ADET.map(x=>cip('adet',x,x)).join('')}</div></section>
      <section class="yigin"><h2>Çözüm ne zaman açılsın?</h2><div class="cipler">${cip('cozum','hemen','Her sorudan sonra')}${cip('cozum','son','Hepsi bitince')}</div></section>
      <div class="sira altta">${kac?`<button class="dg" id="hb">${kac} soru çöz</button>`:bag('Başka konu seç','havuz')}</div>`,{dz:z.ders});
      $$('.cip',ana).forEach(b=>b.onclick=()=>{const {g,v}=b.dataset,y=window.scrollY;S[g]=g==='adet'?+v:v;ciz();window.scrollTo(0,y);$(`.cip[data-g="${g}"][data-v="${v}"]`,ana)?.focus({preventScroll:true})});
      const b=$('#hb',ana);if(b)b.onclick=()=>basla(id,H.sec(H.suz(hepsi,d,S.duzey,S.ne),d,S.adet))};ciz()}
  const basla=(id,l)=>S.cozum==='son'?u.provaBasla(kon(id).ders,id,null,l.length,l.map(q=>({q,k:id}))):seri(id,l);
  // Seri: her soru bitince kaydedilir, yarıda bırakılsa da çözülenler kalır.
  function seri(id,l){const bas=simdi(),r=[];u.oturum({is:{tur:'havuz',konu:id,dk:0},t:bas});u.calisAc();
    const bir=()=>{const i=r.length;if(i>=l.length)return bitti();u.calisSoru(l[i],id,'Soru çöz',i/l.length,x=>{r.push(x);bir()},`${i+1}/${l.length}`)};
    const bitti=()=>{const d=D(),n=r.filter(x=>x.dogru).length,y=r.filter(x=>!x.dogru).map(x=>x.q);M.islendi(d,simdi(),Math.min(40,Math.max(1,Math.round((simdi()-bas)/6e4))));yaz();const o=oz()[id];
      u.son(`<h1>${l.length} sorudan ${n} doğru</h1><p>${!y.length?'Hepsi doğru. Şimdi bir üst düzeyi dene.':`${n>=l.length*.6?'İyi gidiyor.':'Bu tur neyi çalışacağını gösterdi.'} ${y.length>1?`${y.length} yanlış tuzak defterine girdi, yarın yeniden soracağız.`:'Yanlışın tuzak defterine girdi, yarın yeniden soracağız.'}`}</p><div class="kutu yigin"><p><strong>${K(kon(id).ad)}:</strong> ${sayi(o)}.</p>${cubuk(o)}</div><div class="yigin">${y.length?`<button class="dg tam" id="hy">${y.length>1?`${y.length} yanlışı şimdi yeniden çöz`:'Yanlışını şimdi yeniden çöz'}</button>`:''}<a class="dg tam ${y.length?'iki':''}" href="#/havuz/${id}">Bu konudan biraz daha</a><a class="dg tam iki" href="#/havuz">Başka konuya geç</a></div>`);
      const b=$('#hy',ana);if(b)b.onclick=()=>seri(id,y)};bir()}
  return {E,satir,konuSatir,olay:{hvders(d){u.dersKoy(d);E.havuz()}}}}
