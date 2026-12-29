// "İlk hamle": soruyu çözmeden önceki üç adımı çalıştırır. Kurallar hamle.js'de, veri icerik/hamle-<konu>.json'dadır.
import * as H from './hamle.js';
import {isaretle} from './cozum-ekran.js';
export default function hamleEkran(u){
  const {$,$$,ana,K,B,KB,koy,bag,git,kon,konuAl,liste,simdi,yaz,DERS,M,al,karistir,metinHtml,sikIc,soyle}=u,D=u.D,Y=u.yonetici,depo=new Map(),E={},olay={};
  const veri=k=>{if(!depo.has(k))depo.set(k,al(`icerik/hamle-${k}.json`).catch(e=>{depo.delete(k);throw e}));return depo.get(k)};
  const satir=(id,konuAd=false)=>H.KONU.includes(id)&&{h:'hamle/'+id,s:'hedef',dz:kon(id).ders,ad:konuAd?K(kon(id).ad):'İlk hamle',alt:konuAd?'Soruya nereden başlanır?':'Çözmeden önce: ne istiyor, nereden başlanır?'};
  const dersSatir=ders=>H.KONU.some(k=>kon(k)?.ders===ders)&&{h:'hamle',s:'hedef',ad:'İlk hamle',alt:'Uzun soruya nereden başlanır?'};
  const kaydir=e=>e.scrollIntoView({block:'nearest',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
  // Hamle kartı: gör, yap, (soru içindeyken) bu soruda, örnek.
  // Sınav kılığındaki örnek: çözümü dokununca açılır.
  const sinav=o=>`<div class="horn hsinav"><b>Sınavda böyle gelir</b><p>${B(o.soru)}</p><button class="sonuc-ac" data-e="hamleAc">Önce sen dene, sonra dokun</button><div class="kagit" hidden>${o.satir.map(x=>`<span class="satir">${B(x)}</span>`).join('')}<span class="hsonuc">${B(o.sonuc)}</span></div></div>`;
  olay.hamleAc=function(){const k=this.nextElementSibling;k.hidden=false;this.remove();k.tabIndex=-1;k.focus({preventScroll:true})};
  const kart=(h,bu='')=>`<div class="hgor"><b>Bunu görürsen</b><p>${B(h.gor)}</p></div><div class="hyap"><b>Bunu yap</b><p>${B(h.yap)}</p></div>${bu?`<div class="hbu"><b>Bu soruda</b><div class="kagit"><span class="satir">${B(bu)}</span></div></div>`:''}<div class="horn"><b>${bu?'Başka bir örnek':'Örnek'}</b><p>${B(h.o.soru)}</p><div class="kagit">${h.o.satir.map(x=>`<span class="satir">${B(x)}</span>`).join('')}<span class="hsonuc">${B(h.o.sonuc)}</span></div></div>${sinav(h.sn)}`;
  /* ---------- karne ---------- */
  const karneHtml=(k,v)=>{const {n,l}=H.karne(D(),k,v);if(!n)return '';const [a]=l[0];
    return `<section class="yigin"><h2>Neden kaçırıyorsun?</h2><p>Bu konudan yanlış ya da boş bıraktığın ${n} soruya baktık.</p><div class="hkarne">${l.map(([t,s])=>`<div><p><b>${H.NEDEN[t][0]}</b><span>${s}</span></p><i aria-hidden="true"><i style="width:${Math.round(s/n*100)}%"></i></i><small>${H.NEDEN[t][1]}</small></div>`).join('')}</div>${n>=3&&l[0][1]>(l[1]?.[1]||0)?`<p class="ipucu"><strong>Önce şunu dene:</strong> ${H.NEDEN[a][2]}</p>`:''}</section>`};
  /* ---------- konu sayfası ---------- */
  E.hamle=async id=>{if(!id)return koy(`<h1>İlk hamle</h1><p>Konuyu biliyorsun ama uzun soruya nereden başlayacağını bulamıyor musun? Burada soruyu çözmeden, yalnız başlamayı çalışırsın.</p>${liste(H.KONU.map(k=>satir(k,true)))}<p class="soluk">Şimdilik iki konuda deneniyor.</p>`);
    if(!H.KONU.includes(id)||!kon(id))return git('hamle');const v=await veri(id),d=D(),h=d.hamle[id]||{s:{}},n=H.calisilan(d,id,v),top=v.soru.length,ol=v.once.length,z=kon(id),bitti=n>=top;
    const ne=!h.once&&!n?'once':!bitti?'tur':!h.once||h.sonra?'tur':'sonra';
    const dg=(e,ad,c='')=>`<button class="dg tam ${c}" data-e="${e}">${ad}</button>`,AD={once:`Önce ölçelim: ${ol} soru`,tur:bitti?'5 soruyu yeniden çalış':n?`Sıradaki ${Math.min(H.TUR,top-n)} soru`:`İlk ${H.TUR} soruya başla`,sonra:`Şimdi yeniden ölçelim: ${ol} soru`};
    const fark=h.once&&h.sonra?h.sonra.d-h.once.d:0;
    koy(`<h1>İlk hamle</h1><p>${K(z.ad)}. Soruyu çözmüyorsun, yalnız üç şeyi buluyorsun: ne istiyor, ne işe yarar, ilk hamle ne?</p>
    ${h.once?`<div class="kutu yigin"><div class="karsi"><div><span class="soluk">Önce</span><p><strong>${h.once.d}/${h.once.n}</strong></p></div><span aria-hidden="true">→</span><div><span class="soluk">Sonra</span><p><strong>${h.sonra?`${h.sonra.d}/${h.sonra.n}`:'?'}</strong></p></div></div><p>${h.sonra?fark>0?`${fark} soru daha çözdün.`:'Sayı artmadı. Aşağıda neden kaçırdığına bak, turları yeniden yap.':`Antrenman bitince, başka ${ol} soruyla yeniden ölçeceğiz.`}</p></div>`:''}
    <div class="yigin">${dg(ne==='tur'?`hamleTur:${id}`:`hamleOlc:${id}:${ne}`,AD[ne],'buyuk')}${ne==='once'?dg('hamleTur:'+id,'Ölçmeden başla','iki'):Y&&ne==='tur'&&!h.sonra?`<button class="dg tam iki" data-e="hamleOlc:${id}:sonra">Yönetici: son ölçüyü aç</button>`:''}</div>
    <p>Antrenman: <strong>${n}/${top}</strong> soru</p><div class="cubuk" aria-hidden="true"><i class="kp" style="flex:${n}"></i><i style="flex:${Math.max(top-n,.001)}"></i></div>
    ${karneHtml(id,v)}
    <section class="yigin"><h2>Bu konunun hamleleri</h2>${Object.values(v.hamle).map(x=>`<details><summary>${B(x.ad)}</summary><div class="yigin">${kart(x)}</div></details>`).join('')}</section>`,{dz:z.ders})};
  /* ---------- tur ---------- */
  olay.hamleTur=async id=>{const v=await veri(id),k=await konuAl(id),l=H.turSec(D(),id,v),bas=simdi(),r=[];u.oturum({is:{tur:'hamle',konu:id,dk:0},t:bas});u.calisAc();
    const bir=()=>{const i=r.length;if(i>=l.length)return bitti();soru(l[i],k.sorular.find(q=>q.id===l[i].id),v,i,l.length,p=>{r.push(p);H.kayit(D(),id).s[l[i].id]=p;yaz();bir()})};
    const bitti=()=>{const o=H.turOzet(r),z=H.enZayif(o),n=H.calisilan(D(),id,v),t=v.soru.length;M.islendi(D(),simdi(),Math.min(30,Math.max(1,Math.round((simdi()-bas)/6e4))));yaz();
      u.son(`<h1>${l.length} soruya başladın</h1><div class="hozet">${H.ADIM.map((a,i)=>o[i].n?`<p><span>${a[0]}</span><strong>${o[i].d}/${o[i].n}</strong></p>`:'').join('')}</div><p>${z<0?'Üç adımı da tutturdun.':`En çok ${H.ADIM[z][1]} adımında kaçırdın. Sıradaki turda önce ona dikkat et.`}</p><div class="yigin">${n<t?`<button class="dg tam" data-e="hamleTur:${id}">5 soru daha</button>`:''}<a class="dg tam ${n<t?'iki':''}" href="#/hamle/${id}">${n<t?'Bugünlük yeter':D().hamle[id].once&&!D().hamle[id].sonra?'Yeniden ölçmeye geç':'Bitir'}</a></div>`)};bir()};
  function soru(x,q,v,i,n,son){const p=['0','-','0'];let bitik=false;
    koy(`<div class="hsoru" id="hs">${q.metin?metinHtml(q.metin):''}${q.sekil?`<div class="sekil">${q.sekil}</div>`:''}<h1 class="kokcumle">${KB(q.kok)}</h1>${q.sik?`<details ${x.h==='ele'?'open':''}><summary>Şıklara bak</summary><div><ol class="hsik" type="A">${q.sik.map((_,j)=>`<li>${q.sikSekil?`<div class="sekil">${sikIc(q,j)}</div>`:sikIc(q,j)}</li>`).join('')}</ol></div></details>`:''}</div><p class="soluk">Çözme. Yalnız başlangıcı bul.</p><div id="ha" class="yigin" aria-live="polite"></div>`,{ders:true,ust:u.ustDers('İlk hamle',i/n,`${i+1}/${n}`)});
    const ha=$('#ha',ana),hs=$('#hs',ana);
    const kutu=(no,ic)=>{const e=document.createElement('section');e.className='hadim';e.innerHTML=`<h2>${H.ADIM[no][0]}</h2>${ic}<div class="hson"></div>`;ha.append(e);if(ha.children.length>1)kaydir(e);return e};
    const isle=(b,ok)=>{b.classList.add(ok?'dogru':'yanlis');b.insertAdjacentHTML('afterbegin',`<span class="hi" aria-hidden="true">${ok?'✓':'✕'}</span>`);b.setAttribute('aria-label',(ok?'Doğru: ':'Yanlış: ')+b.textContent.replace(/^[✓✕]/,''))};
    // Tek seçmeli adım: ilk seçenek doğrudur, ekranda karışık gelir.
    const tek=(no,sec,mesaj,sonra)=>{const e=kutu(no,`<div class="cipler tek">${karistir(sec.map((_,j)=>j)).map(j=>`<button class="cip" data-j="${j}">${B(sec[j])}</button>`).join('')}</div>`);
      $$('.cip',e).forEach(b=>b.onclick=()=>{if(e.dataset.k)return;e.dataset.k=1;const ok=b.dataset.j==='0';p[no]=ok?'1':'0';isle(b,ok);if(!ok)isle($('[data-j="0"]',e),true);$$('.cip',e).forEach(c=>c.disabled=true);$('.hson',e).innerHTML=mesaj(ok);soyle(ok?'Doğru':'Yanlış');sonra()})};
    const bir=()=>tek(0,x.ne,ok=>ok?'':`<p>Aradığın bu değil. Kökteki soru cümlesini bir kez daha oku.</p>`,()=>x.g.length?iki():uc());
    const iki=()=>{const l=karistir([...x.g.map(s=>[s,1]),...x.s.map(s=>[s,0])]),e=kutu(1,`<p>Cevabı değiştiren sözlerin hepsini seç. Süs olanı bırak.</p><div class="cipler">${l.map(([s],j)=>`<button class="cip" data-j="${j}" aria-pressed="false">${B(s)}</button>`).join('')}</div><button class="dg tam iki" data-tamam>Seçtim</button>`),t=$('[data-tamam]',e);
      $$('.cip',e).forEach(b=>b.onclick=()=>b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true'));
      t.onclick=()=>{const c=$$('.cip',e),sec=c.map(b=>b.getAttribute('aria-pressed')==='true');if(!sec.some(Boolean)){$('.hson',e).innerHTML='<p role="alert">En az bir söz seç.</p>';return}
        let ok=true;c.forEach((b,j)=>{const g=!!l[j][1];if(sec[j]!==g)ok=false;b.disabled=true;if(g)b.classList.add('dogru');if(sec[j]||g)b.insertAdjacentHTML('afterbegin',`<span class="hi" aria-hidden="true">${g?sec[j]?'✓':'!':'✕'}</span>`);if(sec[j]&&!g)b.classList.add('yanlis');b.setAttribute('aria-label',`${g?'İşe yarar':'Süs'}${sec[j]?', seçtin':', seçmedin'}: ${b.textContent.replace(/^[✓✕!]/,'')}`)});
        p[1]=ok?'1':'0';t.remove();x.g.forEach(s=>isaretle(hs,s));$('.hson',e).innerHTML=`<p>${l.some((y,j)=>y[1]&&!sec[j])?'“!” işaretli sözü atladın. ':''}${l.some((y,j)=>!y[1]&&sec[j])?'“✕” işaretli söz süs. ':''}${B(x.gn)}</p>`;soyle(ok?'Doğru':'Eksik ya da fazla var');uc()}};
    const uc=()=>tek(2,[x.h,...x.o].map(h=>v.hamle[h].ad),()=>'',()=>{if(bitik)return;bitik=true;const h=v.hamle[x.h],e=document.createElement('section');e.className='kutu yigin hkart';e.innerHTML=`<h2>${B(h.ad)}</h2>${kart(h,x.hn)}<button class="dg tam" data-dev>${i+1<n?'Sıradaki soru':'Turu bitir'}</button><button class="dg tam iki" data-coz>Çözümün tamamını izle</button><div data-yer></div>`;ha.append(e);kaydir(e);let g=0;$('[data-dev]',e).onclick=()=>{if(g++)return;son(p.join(''))};$('[data-coz]',e).onclick=b=>{b.currentTarget.remove();u.cozumIzle($('[data-yer]',e),q)}});
    bir()}
  /* ---------- ölçü ---------- */
  olay.hamleOlc=async(id,ne)=>{const v=await veri(id),k=await konuAl(id),l=v[ne]?.map(i=>k.sorular.find(q=>q.id===i));if(!l||l.some(q=>!q))return git('hamle/'+id);const bas=simdi();u.oturum({is:{tur:'hamle',konu:id,dk:0},t:bas});u.calisAc();
    u.sessizSeri(l,'İlk hamle: ölçü',()=>id,s=>{const h=H.kayit(D(),id),d=s.filter(x=>x.dogru).length,ilk=!h[ne];if(ilk)h[ne]={d,n:s.length,t:simdi()};M.islendi(D(),simdi(),Math.min(40,Math.max(1,Math.round((simdi()-bas)/6e4))));yaz();
      u.son(`<h1>${s.length} sorudan ${d} doğru</h1><p>${ne==='once'?'Bu bir not değil, başlangıç çizgisi. Antrenman bitince başka sorularla yeniden bakacağız.':h.once?d>h.once.d?`İlk ölçüde ${h.once.d} doğrun vardı. Şimdi ${d}.`:`İlk ölçüde ${h.once.d} doğrun vardı. Sayı artmadı; neden kaçırdığına aşağıda bak.`:''}</p>${karneHtml(id,v)}<a class="dg tam" href="#/hamle/${id}">${ne==='once'?'Antrenmana geç':'Bitir'}</a><section class="yigin"><h2>Sorular</h2>${u.ozetListe(s)}</section>`)})};
  return {E,olay,satir,dersSatir}}
