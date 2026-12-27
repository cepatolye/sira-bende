// Ders oynatıcısı: tam ekran kareli defter. Yazılar yazılıyormuş gibi gelir, şekil adım adım çizilir, telefon Türkçe okur.
// Ders kendi akar; ara ara durup soru sorar. Bilinmeyen yer başka türlü anlatılır. Verinin dili ders.js'dedir.
import * as X from './ders.js';
import {bicim as B,duz,kacis as K} from './bicim.js';
const NS='http://www.w3.org/2000/svg',RENK={yazi:'--yazi',mavi:'--mavi',kirmizi:'--kirmizi',yesil:'--yesil',turuncu:'--turuncu',soluk:'--soluk',sari:'--fosfor',acikmavi:'--maviac',acikyesil:'--yesilac',acikturuncu:'--turuncuac',acikkirmizi:'--kirmiziac',beyaz:'--yuzey'};
const renk=r=>!r||r==='yok'?'none':`var(${RENK[r]})`;
export const hareketsiz=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
/* ---------- tuval ---------- */
export function tuvalKur(el,boy=X.BOY){el.innerHTML=`<div class="tuval" style="aspect-ratio:${X.EN}/${boy}"><svg viewBox="0 0 ${X.EN} ${boy}" aria-hidden="true"></svg><div class="tyazi"></div><svg class="tust" viewBox="0 0 ${X.EN} ${boy}" aria-hidden="true"></svg></div>`;
  const kap=el.firstChild,[alt,ust]=kap.querySelectorAll('svg'),yz=kap.querySelector('.tyazi'),v=new Map(),olc=()=>kap.style.setProperty('--o',kap.clientWidth/X.EN+'px');olc();const g=new ResizeObserver(olc);g.observe(kap);
  const kutu=o=>{if(o.tur==='ciz'){const b=o.el.getBBox();return [b.x+o.x,b.y+o.y,b.width,b.height]}const r=o.el.firstChild.getBoundingClientRect(),k=kap.getBoundingClientRect(),s=X.EN/k.width;return [(r.left-k.left)*s,(r.top-k.top)*s,r.width*s,r.height*s]};
  // Elle çizilmiş gibi duran altı çizgi ya da çember
  const vurgu=(o,tip)=>{const [x,y,w,h]=kutu(o),p=document.createElementNS(NS,'path');p.setAttribute('d',tip==='cember'?`M${x+w*.15} ${y-3}C${x+w*.7} ${y-9} ${x+w+17} ${y+h*.1} ${x+w+12} ${y+h*.6}C${x+w+6} ${y+h+9} ${x+w*.2} ${y+h+9} ${x-6} ${y+h*.7}C${x-12} ${y+h*.2} ${x+w*.1} ${y-7} ${x+w*.45} ${y-6}`:`M${x-2} ${y+h+1}C${x+w*.3} ${y+h+4} ${x+w*.6} ${y+h-1} ${x+w+3} ${y+h+2}`);p.setAttribute('pathLength',1);p.setAttribute('class','tvurgu');ust.append(p);(o.ek??=[]).push(p);return p};
  const canlandir=(p,s,t)=>{p.classList.add('ciziliyor');p.style.setProperty('--s',s+'s');p.style.setProperty('--t',t+'s')};
  const yerles=o=>{o.el.style.translate=o.tur==='ciz'?`${o.x}px ${o.y}px`:`calc(${o.x}*var(--o)) calc(${o.y}*var(--o))`;(o.ek||[]).forEach(e=>e.style.translate=`${o.x-(e.bx||0)}px ${o.y-(e.by||0)}px`)};
  // is: tek iş. t: başlama gecikmesi, h: hız, can: canlandırılsın mı
  const yap=(is,t=0,h=1,can=true)=>{const [ne,k,...p]=is,s=X.isSure(is)/h;t/=h;
    if(ne==='temizle'){alt.innerHTML=yz.innerHTML=ust.innerHTML='';v.clear();return}
    if(ne==='yaz'){const [x,y,m,a={}]=p,e=document.createElement('span');e.className='ty '+(a.f==='duz'?'tduz':'');e.style.cssText=`left:${x/X.EN*100}%;top:${y/boy*100}%;font-size:calc(${a.b||24}*var(--o));color:${renk(a.r||'yazi')}`;e.dataset.h=a.h||'sol';if(a.en){e.style.width=`calc(${a.en}*var(--o))`;e.style.whiteSpace='pre-wrap'}e.innerHTML=`<span>${B(m)}</span>`;yz.append(e);v.set(k,{el:e,tur:'yaz',x:0,y:0});if(can){e.classList.add('yaziliyor');e.style.setProperty('--s',s+'s');e.style.setProperty('--t',t+'s')}return}
    if(ne==='ciz'){const [q,a={}]=p,e=document.createElementNS(NS,'path');e.setAttribute('d',X.yol(q));e.style.stroke=renk(a.r||(a.d?'yok':'yazi'));e.style.fill=renk(a.d);e.style.strokeWidth=a.k||2.2;if(a.kesik)e.style.strokeDasharray='6 5';else e.setAttribute('pathLength',1);e.setAttribute('class',a.kesik?'tkesik':'tciz');(a.ust?ust:alt).append(e);v.set(k,{el:e,tur:'ciz',x:0,y:0});if(can)canlandir(e,s,t);return}
    for(const kim of X.kimler(k)){const o=v.get(kim);if(!o)continue;const st=[o.el,...(o.ek||[])].map(e=>e.style);if(can)st.forEach(z=>{z.transitionDelay=t+'s';z.transitionDuration=s+'s'});else st.forEach(z=>z.transition='none');
      if(ne==='vurgula'){const e=vurgu(o,p[0]);e.bx=o.x;e.by=o.y;if(can)canlandir(e,s,t)}
      else if(ne==='soluklastir')st.forEach(z=>z.opacity=.22);else if(ne==='canlandir')st.forEach(z=>z.opacity=1);
      else if(ne==='tasi'){o.x+=p[0];o.y+=p[1];yerles(o)}
      else if(ne==='renklendir'){if(o.tur==='yaz')o.el.style.color=renk(p[0]);else{if(p[0])o.el.style.stroke=renk(p[0]);if(p[1])o.el.style.fill=renk(p[1])}}
      else if(ne==='sil'){[o.el,...(o.ek||[])].forEach(e=>e.remove());v.delete(kim)}}};
  return {yap,adim(a,h,can){let t=0;for(const i of a.yap||[]){yap(i,t,h,can);t+=X.isSure(i)}},kutular:()=>[...v].map(([k,o])=>({k,tur:o.tur,op:+(o.el.style.opacity||1),kutu:kutu(o)})),dur:x=>kap.classList.toggle('dur',x),kapat:()=>g.disconnect()}}
/* ---------- ses ---------- */
// Türkçe ses arar; bazı telefonlar listeyi geç verir. Dönüş: ses ya da null.
const sesler=()=>'speechSynthesis'in globalThis?speechSynthesis.getVoices().filter(s=>/^tr\b|^tr[-_]/i.test(s.lang)):[];
export const sesBul=()=>new Promise(r=>{const sec=()=>{const l=sesler();return l.find(s=>s.localService)||l[0]||null};const s=sec();if(s||!('speechSynthesis'in globalThis))return r(s);let b=0;const bit=()=>{if(b++)return;speechSynthesis.removeEventListener?.('voiceschanged',bak);r(sec())},bak=()=>{if(sec())bit()};speechSynthesis.addEventListener?.('voiceschanged',bak);setTimeout(bit,1500)});
const S={oynat:'<path d="M8 5l11 7-11 7z" fill="currentColor"/>',dur:'<path d="M8 5v14M16 5v14" stroke-width="4"/>',geri:'<path d="M15 5l-7 7 7 7"/>',ileri:'<path d="M9 5l7 7-7 7"/>',bas:'<path d="M5 12a7 7 0 1 0 2.500-5.300M5 4v4h4"/>',ses:'<path d="M4 10v4h3l5 4V6L7 10zM16 9a4 4 0 0 1 0 6M18.500 6.500a8 8 0 0 1 0 11"/>',sessiz:'<path d="M4 10v4h3l5 4V6L7 10zM16 9.500l5 5M21 9.500l-5 5"/>'};
const sim=x=>`<svg class="sim" viewBox="0 0 24 24" aria-hidden="true">${S[x]}</svg>`;

export default function dersEkran(u){
  const {$,$$,ana,koy,dg,bag,git,yaz,simdi,kon,DERS,M,soyle}=u,D=u.D,E={},olay={};const HIZ=[.75,1,1.5];let P=null;
  const kapat=()=>{if(!P)return;clearTimeout(P.z);P.no++;if('speechSynthesis'in window)speechSynthesis.cancel();P.kilit?.release?.().catch(()=>{});P.T?.kapat();P=null};addEventListener('hashchange',kapat);
  const liste=()=>u.dersListe();
  const durumAd=k=>{const z=D().izle[k];return z?.bitti?'İzledin. İstersen yeniden aç.':z?.s?'Yarım kaldı, kaldığın yerden sürer.':''};
  E.dersler=()=>{const L=liste();koy(`<h1>Ders izle</h1><p>Kısa, sesli dersler. Defter kendi yazar, kendi çizer; arada durup sana sorar. İnternet gerekmez.</p>${u.dersler().filter(d=>u.konular().some(k=>k.ders===d&&L[k.id])).map(d=>`<section class="yigin"><h2>${DERS[d]}</h2>${u.liste(u.konular().filter(k=>k.ders===d&&L[k.id]).map(k=>({h:'izle/'+k.id,s:'oynat',dz:d,ad:K(L[k.id].ad),alt:`${L[k.id].dk} dakika. ${durumAd(k.id)||K(k.ad)}`})))}</section>`).join('')}`)};
  // Konu sayfasındaki satır
  const satir=id=>{const x=liste()[id],z=D().izle[id];return x&&{h:'izle/'+id,s:'oynat',dz:kon(id).ders,ad:z?.s&&!z.bitti?'Dersi kaldığın yerden izle':'Dersi izle',alt:`${x.dk} dakika, sesli ve altyazılı${z?.bitti?'. İzledin':''}`}};

  // Kısa video: sessiz ve altyazılı, pakette yoktur. Boyutu yazılır, dokunmadan inmez.
  const vb=v=>`${v.sn} saniye, ${String(v.mb).replace('.',',')} MB`,videoSatir=id=>{const v=liste()[id]?.video;return v&&{h:'video/'+id,s:'video',dz:kon(id).ders,ad:'Kısa video',alt:`${vb(v)}, internet ister`}};
  E.video=id=>{const v=liste()[id]?.video;if(!v)return git(kon(id)?'konu/'+id:'konular');koy(`<h1>${K(v.ad)}</h1><p>Sessiz ve altyazılı. Telefonuna kaydolmaz, izledikçe internetten gelir.</p><div class="videokap" id="vk"><img src="../../../video/${id}.jpg" alt="Videonun kapağı: ${K(v.ad)}" width="720" height="1280"><button class="dg" id="vac">${sim('oynat')}Videoyu aç (${String(v.mb).replace('.',',')} MB)</button></div><p id="vd" class="soluk" role="status">${v.sn} saniye.</p>${u.liste(satir(id))}`,{dz:kon(id).ders});
    $('#vac').onclick=()=>{const e=document.createElement('video');Object.assign(e,{controls:true,playsInline:true,muted:true,src:`../../../video/${id}.mp4`,poster:`../../../video/${id}.jpg`,width:720,height:1280});e.setAttribute('aria-label',v.ad+', altyazılı video');e.onerror=()=>{$('#vd').textContent='Video açılamadı. İnternetini kontrol et; aynı bölüm aşağıdaki derste internetsiz de var.'};e.onended=()=>{$('#vd').textContent='Bitti. Sırada ders var, ya da konunun sorularına geç.'};$('#vk').replaceChildren(e);e.play?.().catch(()=>{});M.islendi(D(),simdi(),1);yaz()}};

  E.izle=async id=>{kapat();const z=kon(id);if(!z||!liste()[id])return git('dersler');const L=await u.al(`icerik/ders-${id}.json`),eski=D().izle[id];if(location.hash.split('/')[2]!==id)return;
    const a=D().ayar;P={id,L,i:eski&&!eski.bitti?Math.min(eski.s,L.sahne.length-1):0,j:0,yine:false,oynuyor:false,no:0,hiz:HIZ.includes(a.dersHiz)?a.dersHiz:1,ses:undefined,sesli:a.dersSes!==false,top:L.sahne.map(s=>s.adim.length),bas:simdi()};
    u.oturum({is:{dk:0},izle:1,t:simdi()});
    koy(`<h1 class="gizli">${K(L.ad)}</h1><div id="tv"></div><div class="akis" id="akis"><p class="altyazi" id="ay">${P.i?'Kaldığın yerden sürecek.':'Hazır olunca başlat. Kâğıdın kalemin yanında olsun.'}</p></div>
    <div class="kumanda altta" id="km"><div class="izcubuk" id="ic" role="slider" tabindex="0" aria-label="Dersin neresindesin" aria-valuemin="0" aria-valuemax="100"></div><div class="kdug"><button class="kd" id="kbas" aria-label="Baştan">${sim('bas')}</button><button class="kd" id="kger" aria-label="Geri">${sim('geri')}</button><button class="kd ana" id="koy" aria-label="Oynat">${sim('oynat')}</button><button class="kd" id="kil" aria-label="İleri">${sim('ileri')}</button><button class="kd yz" id="khz" aria-label="Hız"></button></div><button class="dg sade" id="kses"></button></div>`,{ders:true,ust:`<button class="kapat" data-e="izCik" aria-label="Dersten çık">×</button><p class="izad"><b>${K(L.ad)}</b><span id="isah"></span></p>`});
    P.T=X&&tuvalKur($('#tv'),L.boy);P.el=ana.firstElementChild;cubuk();hizYaz();sesYaz();ilkResim();
    $('#koy').onclick=()=>P.oynuyor?dur():oyna();$('#kger').onclick=()=>gec(-1);$('#kil').onclick=()=>gec(1);$('#kbas').onclick=()=>{atla(0,0);oyna()};
    $('#khz').onclick=()=>{P.hiz=HIZ[(HIZ.indexOf(P.hiz)+1)%HIZ.length];D().ayar.dersHiz=P.hiz;yaz();hizYaz();if(P.oynuyor)oynatAdim(false)};
    $('#kses').onclick=()=>{if(!P.ses)return;P.sesli=!P.sesli;D().ayar.dersSes=P.sesli;yaz();sesYaz();if(P.oynuyor)oynatAdim(false)};
    const ben=P;sesBul().then(s=>{if(P!==ben)return;P.ses=s;sesYaz()})};
  const hizYaz=()=>{const e=$('#khz');e.textContent=String(P.hiz).replace('.',',')+'×';e.setAttribute('aria-label',`Hız ${String(P.hiz).replace('.',',')}. Değiştirmek için dokun.`)};
  const sesYaz=()=>{const e=$('#kses');if(!e)return;e.disabled=!P.ses;e.innerHTML=P.ses===undefined?'Ses aranıyor…':!P.ses?`${sim('sessiz')}Türkçe ses yok, altyazıyla oynar`:P.sesli?`${sim('ses')}Ses açık`:`${sim('sessiz')}Ses kapalı`;if(P.ses)e.setAttribute('aria-pressed',P.sesli)};
  const sahne=()=>P.L.sahne[P.i],adimlar=()=>P.yine?sahne().yine:sahne().adim;
  const cubuk=()=>{const c=$('#ic');if(!c)return;c.innerHTML=P.L.sahne.map((s,k)=>`<i data-k="${k}" style="flex:${P.top[k]}"><b></b>${s.soru?'<u></u>':''}</i>`).join('');
    const yer=x=>{const r=c.getBoundingClientRect(),o=Math.max(0,Math.min(.999,(x-r.left)/r.width))*P.top.reduce((a,b)=>a+b,0);let t=0;for(let k=0;k<P.top.length;k++){if(o<t+P.top[k])return [k,Math.floor(o-t)];t+=P.top[k]}return [0,0]};
    c.onclick=e=>{const o=P.oynuyor;atla(...yer(e.clientX));if(o)oyna()};c.onkeydown=e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();gec(d)}}};
  const ilerle=()=>{$$('#ic i').forEach((e,k)=>$('b',e).style.width=(k<P.i||k===P.i&&(P.yine||P.sor)?100:k===P.i?(P.j+1)/P.top[k]*100:0)+'%');const t=P.top.slice(0,P.i).reduce((a,b)=>a+b,0)+P.j,n=P.top.reduce((a,b)=>a+b,0);$('#ic').setAttribute('aria-valuenow',Math.round(t/n*100));$('#ic').setAttribute('aria-valuetext',`${P.i+1}. bölüm: ${sahne().baslik}`);$('#isah').textContent=`${P.i+1}/${P.L.sahne.length} · ${duz(sahne().baslik)}`};
  const altyazi=a=>{$('#akis').innerHTML=`<p class="altyazi" id="ay">${B(a.de)}</p>`;$('#km').hidden=false};
  // Tuvali o ana kadarki hâline getirir (canlandırmadan)
  const kurSahne=j=>{P.T.yap(['temizle']);const l=adimlar();for(let k=0;k<j;k++)P.T.adim(l[k],1,false)};
  // Başlamadan önce boş defter değil, ilk bölümün başlığı görünür.
  const ilkResim=()=>{P.T.yap(['temizle']);P.T.yap(['yaz','bas',160,(P.L.boy||X.BOY)/2-14,P.L.ad,{h:'orta',b:26,r:'mavi',en:270}],0,1,false);P.T.yap(['yaz','alt',160,(P.L.boy||X.BOY)/2+36,sahne().baslik,{h:'orta',b:17,r:'soluk',en:270}],0,1,false);P.ilk=true;ilerle()};
  const dugme=()=>{const b=$('#koy');if(b){b.innerHTML=sim(P.oynuyor?'dur':'oynat');b.setAttribute('aria-label',P.oynuyor?'Duraklat':'Oynat')}P.T.dur(!P.oynuyor&&!P.sor)};
  function dur(){if(!P)return;P.oynuyor=false;P.no++;clearTimeout(P.z);if('speechSynthesis'in window)speechSynthesis.cancel();P.kilit?.release?.().catch(()=>{});P.kilit=null;dugme()}
  function oyna(){if(P.bitti){P.bitti=false;atla(0,0)}P.oynuyor=true;navigator.wakeLock?.request('screen').then(k=>{P?P.kilit=k:k.release()}).catch(()=>{});if(P.ilk){P.ilk=false;P.T.yap(['temizle'])}dugme();oynatAdim(!P.cizildi)}
  // Metni söyler ya da okuma süresi kadar bekler; bitince `son` bir kez çağrılır.
  function soyleyip(metin,sure,son){const no=++P.no,bit=()=>{if(P&&P.no===no&&P.oynuyor){P.no++;clearTimeout(P.z);son()}};clearTimeout(P.z);if('speechSynthesis'in window)speechSynthesis.cancel();
    if(P.ses&&P.sesli){const s=new SpeechSynthesisUtterance(metin);s.lang='tr-TR';s.voice=P.ses;s.rate=P.hiz*.97;const b=simdi(),enaz=sure.ciz/P.hiz*1000;s.onend=()=>{if(P?.no===no)P.z=setTimeout(bit,Math.max(280,enaz-(simdi()-b)))};s.onerror=e=>{if(P?.no===no&&!['canceled','interrupted'].includes(e.error))P.z=setTimeout(bit,sure.oku/P.hiz*1000)};speechSynthesis.speak(s);P.z=setTimeout(bit,(sure.oku*2.4+4)/P.hiz*1000)}
    else P.z=setTimeout(bit,sure.oku/P.hiz*1000)}
  function oynatAdim(can){const a=adimlar()[P.j];if(!a)return bolumSonu();P.sor=null;altyazi(a);if(can){P.T.adim(a,P.hiz,!hareketsiz());P.cizildi=true}ilerle();soyleyip(X.okuma(a),{oku:X.adimSure(a),ciz:X.cizimSure(a)+.3},()=>{P.j++;P.cizildi=false;P.j<adimlar().length?oynatAdim(true):bolumSonu()})}
  function bolumSonu(){const s=sahne();if(P.yine)return soru(s.soru2,true);if(s.soru)return soru(s.soru,false);sonraki()}
  function sonraki(){P.yine=false;P.sor=null;if(P.i>=P.L.sahne.length-1)return bitir();P.i++;P.j=0;P.cizildi=false;const z=D().izle[P.id]??={s:0,bitti:0,kez:0,t:0};if(!z.bitti||P.i)z.s=P.i;z.t=simdi();if(z.bitti)z.s=0;yaz();P.T.yap(['temizle']);P.oynuyor?oynatAdim(true):(altyazi(adimlar()[0]),ilerle())}
  function soru(Q,ikinci){P.sor=Q;P.no++;clearTimeout(P.z);ilerle();const sira=u.karistir([0,1,2]),A=$('#akis');$('#km').hidden=true;A.innerHTML=`<h2 class="kokcumle">${B(Q.kok)}</h2><div class="siklar">${sira.map(x=>`<div class="sik" data-i="${x}"><button>${B(Q.sik[x])}</button></div>`).join('')}</div><div class="cevapla" role="status"></div><div class="arac"><button class="dg sade" id="ig">Soruyu geç</button><button class="dg sade" data-e="hataBildir:ders-${P.id}-${P.i+1}">Bu derste hata var</button></div>`;
    $('#ig').onclick=()=>{devam();ikinci||P.yine?sonraki():sonraki()};if(P.ses&&P.sesli&&P.oynuyor){speechSynthesis.cancel();const s=new SpeechSynthesisUtterance(duz(Q.okuKok||Q.kok));s.lang='tr-TR';s.voice=P.ses;s.rate=P.hiz*.97;speechSynthesis.speak(s)}
    const ben=P,devam=()=>{P.sor=null;P.oynuyor=true;dugme()};let kilit=0;$$('.sik',A).forEach(e=>$('button',e).onclick=()=>{if(kilit++||P!==ben)return;const x=+e.dataset.i,ok=x===Q.dogru,g=$('.cevapla',A);M.islendi(D(),simdi(),0,1);yaz();$('#ig')?.remove();e.classList.add(ok?'dogru':'yanlis');if(ok)navigator.vibrate?.(12);if(!ok&&ikinci)$(`.sik[data-i="${Q.dogru}"]`,A).classList.add('dogru');
      const m=ok?Q.evet:ikinci?`${Q.neden[x]} Doğrusu: ${Q.sik[Q.dogru]}.`:`${Q.neden[x]} Bir de şöyle bakalım.`;g.innerHTML=`<div class="donut ${ok?'iyi':'olmadi'}"><p>${B(m)}</p></div><button class="dg" id="is">${ok||ikinci?'Sürdür':'Başka türlü anlat'}</button>`;g.scrollIntoView({block:'nearest',behavior:hareketsiz()?'auto':'smooth'});
      const git2=()=>{if(P!==ben||!$('#is'))return;P.sor=null;if(ok||ikinci)return sonraki();P.yine=true;P.j=0;P.cizildi=false;P.T.yap(['temizle']);oynatAdim(true)};devam();P.oynuyor=true;$('#is').onclick=()=>{P.no++;clearTimeout(P.z);git2()};soyleyip(duz(m),{oku:X.kelimeSay(duz(m))*.42+2,ciz:0},git2)})}
  function gec(d){const o=P.oynuyor;if(P.ilk){P.ilk=false}if(P.sor){P.sor=null;if(d>0){P.oynuyor=true;return sonraki()}return atla(P.i,P.top[P.i]-1,o)}if(d>0){if(P.j>=adimlar().length-1){if(P.yine){return sonraki()}P.j++;P.cizildi=true;return bolumSonu()}P.j++}else if(P.j>0)P.j--;else if(P.yine)P.yine=false,P.j=P.top[P.i]-1;else if(P.i>0){P.i--;P.j=P.top[P.i]-1}goster(o)}
  function atla(i,j,o=false){P.yine=false;P.sor=null;P.bitti=false;P.ilk=false;P.i=i;P.j=j;goster(o)}
  function goster(o){P.no++;clearTimeout(P.z);kurSahne(P.j);const a=adimlar()[P.j];P.T.adim(a,P.hiz,o&&!hareketsiz());P.cizildi=true;altyazi(a);ilerle();P.oynuyor=o;dugme();if(o)oynatAdim(false);else if('speechSynthesis'in window)speechSynthesis.cancel()}
  function bitir(){P.oynuyor=false;P.bitti=true;P.no++;P.kilit?.release?.().catch(()=>{});const z=D().izle[P.id]??={s:0,bitti:0,kez:0,t:0};z.bitti=simdi();z.kez++;z.s=0;z.t=simdi();M.islendi(D(),simdi(),Math.max(1,Math.min(20,Math.round((simdi()-P.bas)/6e4))));yaz();soyle('Ders bitti');const k=D().konu[P.id],id=P.id;
    $('#km').hidden=true;$('#akis').innerHTML=`<h2>Ders bitti</h2><p>Şimdi sıra elinde. ${k?.asama==='calis'?'Konunun kaldığın basamağından sürdür.':'Beş soruyla dene, oturmuş mu gör.'}</p><div class="sira">${k?.asama==='calis'?bag('Konuya geç','konu/'+id):dg('5 soruyla dene','benzer:'+id)}<button class="dg iki" id="yb">Baştan izle</button></div>`;$$('#ic b').forEach(b=>b.style.width='100%');$('#yb').onclick=()=>{P.bas=simdi();atla(0,0,true)}}
  document.addEventListener('visibilitychange',()=>{if(document.hidden&&P?.oynuyor&&!P.sor)dur()});
  Object.assign(olay,{izCik(){const id=P?.id;kapat();u.oturum(null);git(id?'konu/'+id:'dersler')}});
  return {E,olay,satir,videoSatir,kapat,oynatici:()=>P}}
