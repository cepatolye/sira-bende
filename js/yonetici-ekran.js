// Yönetici paneli: bütün konu, soru, anlatım, ders ve denemeler tek yerde, kilitsiz. Yalnız yönetici görünümünde yüklenir.
// Panelin kendi kaydı vardır (yonetici.js); buradaki hiçbir düğme öğrencinin kaydına yazmaz.
import * as Y from './yonetici.js';
const PANEL=new Set(['yonetici','yders','ykonu','yanlat','ydeneme','yara','yekranlar']),HARF='ABCD';
export default function yoneticiEkran(u){
  const {$,$$,ana,K,B,KB,M,koy,dg,git,simdi,kon,konuAl,soruBul,denemeAl,DERS,dersler,al,liste,metinHtml,sikIc}=u,D=u.D,E={},olay={};
  Object.assign(u.UST,{yders:['yonetici','Panel'],ydeneme:['yonetici','Panel'],yara:['yonetici','Panel'],yekranlar:['yonetici','Panel'],ykonu:p=>['yders/'+(kon(p)?.ders||'matematik'),DERS[kon(p)?.ders]||'Konular'],yanlat:p=>['ykonu/'+p,kon(p)?.ad||'Konu']});
  /* ---------- üst şerit: hangi görünümde olduğu her ekranda yazar ---------- */
  let son='yonetici';const s=document.createElement('div');s.id='yserit';$('#ust').before(s);
  const panel=r=>PANEL.has(r),serit=r=>{if(panel(r))son=location.hash.slice(2)||'yonetici';s.innerHTML=`<p><b>Yönetici görünümü</b></p>${panel(r)?'<button data-e="yCik">Çık</button>':`<a href="#/${K(son)}">Panele dön</a>`}`};

  /* ---------- panel ---------- */
  const konuSay=d=>u.konular().filter(k=>k.ders===d).length,araKutu=v=>`<div class="yarakutu"><input class="yazi" id="ya" type="search" enterkeyhint="search" autocomplete="off" aria-label="Soru ara" placeholder="Soru kimliği ya da kelime" value="${K(v||'')}"><button class="dg" id="yb">Ara</button></div>`;
  const araBagla=()=>{const g=()=>{const v=$('#ya').value.trim();if(v)git('yara/'+encodeURIComponent(v))};$('#yb').onclick=g;$('#ya').onkeydown=e=>{if(e.key==='Enter')g()}};
  const denemeler=()=>Promise.all((u.yapi().denemeler||[]).map(id=>denemeAl(id).catch(()=>null))).then(l=>l.filter(Boolean)),acikMi=id=>(u.yapi().acik||[]).includes(id);
  E.yonetici=async()=>{const L=await denemeler();koy(`<h1>Yönetici paneli</h1><p>Burada hiçbir şey kilitli değil. Ne yaparsan yap öğrencinin defterine yazılmaz.</p>${araKutu()}
    <section class="yigin"><h2>Konular ve sorular</h2>${liste(dersler().map(d=>({h:'yders/'+d,s:d,dz:d,ad:DERS[d],alt:`${konuSay(d)} konu: anlatım, basamaklar, cevaplı sorular`})))}</section>
    <section class="yigin"><h2>Denemeler</h2>${liste(L.map(x=>({h:'ydeneme/'+x.id,s:'sinav',ad:K(x.ad),alt:`${Object.values(x.ders).flat().length} soru, cevap ve çözümüyle${acikMi(x.id)?'':'. Öğrenci görmez'}`})))}</section>
    <section class="yigin"><h2>Ekranlar</h2>${liste({h:'yekranlar',s:'konular',ad:'Bütün ekranlar',alt:'Uygulamadaki her sayfa tek listede'},{h:'dersler',s:'oynat',ad:'Oynatılan dersler',alt:`${Object.keys(u.dersListe()).length} ders`})}</section>
    <section class="yigin"><h2>Öğrenci gibi gez</h2><p>Bir öğrenci seç, uygulamayı onun gözünden aç. Sekmelerin dolu hâlini böyle görürsün.</p>${liste(Object.entries(Y.DEFTERLER).map(([i,[ad,alt]])=>({e:'yDefter:'+i,s:'insan',ad,alt})))}</section>
    <div class="sira">${dg('Yönetici görünümünden çık','yCik','iki')}</div>`);araBagla()};

  /* ---------- ders ve konu ---------- */
  E.yders=async d=>{if(!DERS[d])return git('yonetici');const l=u.konular().filter(k=>k.ders===d),X=await Promise.all(l.map(k=>konuAl(k.id).catch(()=>null))),DL=u.dersListe(),n=X.reduce((a,x)=>a+(x?.sorular.length||0),0);
    koy(`<h1>${DERS[d]}</h1><p><strong>${l.length} konu, ${n} soru.</strong></p>${liste(l.map((k,i)=>({h:'ykonu/'+k.id,s:d,dz:d,ad:K(k.ad),alt:[X[i]?`${X[i].sorular.length} soru`:'açılamadı',k.anlat&&'anlatım',DL[k.id]&&'sesli ders',DL[k.id]?.video&&'video',X[i]?.kalip.length&&`${X[i].kalip.length} kart`].filter(Boolean).join(' · ')})))}`,{dz:d})};
  let kume='hepsi';
  E.ykonu=async id=>{const z=kon(id);if(!z)return git('yonetici');const k=await konuAl(id),v=u.dersListe()[id],kd=z.ders,S=k.sorular.map(q=>({q,konu:id})),say=f=>S.filter(x=>f(x.q)).length;
    const kl=Y.KUMELER.map(([a,ad,f])=>[a,ad,f,say(f)]).filter(x=>x[3]);if(!kl.some(x=>x[0]===kume))kume='hepsi';
    koy(`<p class="ayrac">${u.simge(kd)}${DERS[kd]}</p><h1>${K(z.ad)}</h1><p>${B(k.soz)}</p>
    <section class="yigin"><h2>Anlatım</h2>${liste({h:'konu/'+id,s:'konular',dz:kd,ad:'Öğrencinin konu sayfası',alt:'Bütün düğmeleri açık'},z.anlat&&{h:'yanlat/'+id,s:'not',dz:kd,ad:'Anlatımın tamamını oku',alt:'Bütün parçalar, soruları ve cevaplarıyla'},z.anlat&&{e:'anlat:'+id,s:'bastan',dz:kd,ad:'Baştan anlat',alt:'Öğrencinin gördüğü gibi, parça parça'},v&&{h:'izle/'+id,s:'oynat',dz:kd,ad:'Sesli ders',alt:`${K(v.ad)}, ${v.dk} dakika`},v?.video&&{h:'video/'+id,s:'video',dz:kd,ad:'Kısa video',alt:K(v.video.ad)},k.kalip.length&&{h:'kalip/'+id,s:'ara',dz:kd,ad:'Soruyu tanı',alt:`${k.kalip.length} kart`})}</section>
    <section class="yigin"><h2>Basamaklar</h2><details><summary>İstediğin adımı aç</summary><div>${liste(M.ADIMLAR.map(a=>({e:`yAdim:${id}:${a.id}`,s:'bastan',dz:kd,ad:a.ad,alt:a.alt})),{e:`yAdim:${id}:kanit7`,s:'saat',dz:kd,ad:'7. gün yoklaması',alt:'Bir hafta sonra gelen 5 soru'},{e:`yAdim:${id}:kanit21`,s:'saat',dz:kd,ad:'21. gün yoklaması',alt:'Üç hafta sonra gelen 5 soru'},{e:'dahaSoru:'+id,s:'karisik',dz:kd,ad:'Karışık 10 soru',alt:'3. ve 4. basamaktan'})}</div></details></section>
    <section class="yigin"><h2>Sorular</h2><div class="cipler" id="yk" role="group" aria-label="Soru kümesi">${kl.map(([a,ad,,n])=>`<button class="cip" data-k="${a}" aria-pressed="${a===kume}">${ad} (${n})</button>`).join('')}</div><div id="yl" class="yigin"></div></section>`,{dz:kd});
    const ciz=()=>soruListe($('#yl'),S.filter(x=>kl.find(y=>y[0]===kume)[2](x.q)));
    $$('#yk .cip',ana).forEach(c=>c.onclick=()=>{kume=c.dataset.k;$$('#yk .cip',ana).forEach(z=>z.setAttribute('aria-pressed',z===c));ciz()});ciz()};

  /* ---------- soru: kök, şıklar, cevap, tuzaklar, ipucu ve çözüm bir arada ---------- */
  const kunye=q=>[q.rol==='calis'||!q.rol?`${q.basamak}. basamak`:`${Y.ROL[q.rol]}, ${q.basamak}. basamak`,q.sekil||q.sikSekil?'şekilli':'','cevap '+K(Y.dogruYazi(q))].filter(Boolean).join(' · ');
  const icerik=({q,konu})=>`${q.metin?metinHtml(q.metin):''}${q.sekil?`<div class="sekil">${q.sekil}</div>`:''}<p class="kokcumle">${KB(q.kok)}</p>${q.sik?`<ol class="duzsik">${q.sik.map((_,i)=>`<li class="${i===q.dogru?'dogru':''}"><b>${HARF[i]}</b><span>${sikIc(q,i)}${i===q.dogru?'<small>Doğru cevap</small>':q.tuzak?.[i]?`<small>Tuzağı: ${B(q.tuzak[i])}</small>`:''}</span></li>`).join('')}</ol>`:`<p>Cevap: <strong>${B(q.cevap)}</strong></p>`}
    ${q.ipucu?.length?`<div class="ipucu"><p><strong>İpuçları</strong></p><ol>${q.ipucu.map(x=>`<li>${B(x)}</li>`).join('')}</ol></div>`:''}<h3>Çözüm</h3><div class="ycoz"><div class="kagit">${q.cozum.map(c=>`<span class="satir">${B(c)}</span>`).join('')}</div></div>
    <div class="arac"><button class="dg sade" data-y="izle">Çözümü öğrenci gibi izle</button>${dg('Soruyu öğrenci gibi çöz',`yCoz:${q.id}:${konu}`,'sade')}</div><p class="soluk kucuk">${q.id} · hedef süre ${q.sure} saniye · ${K(kon(konu)?.ad||'')}</p>`;
  function soruListe(el,l){el.innerHTML=`${l.length>1?'<div class="arac"><button class="dg sade" data-y="hepsi">Hepsini aç</button></div>':''}<div class="ysorular">${l.map(({q},i)=>`<details class="ysoru"><summary><span class="yno">${i+1}</span><span class="yoz"><span class="ykok">${B(String(q.kok).replace(/\n/g,' '))}</span><small>${kunye(q)}</small></span></summary><div></div></details>`).join('')}</div>`;
    const d=$$('.ysoru',el);d.forEach((e,i)=>e.ontoggle=()=>{const k=$('div',e);if(!e.open||k.innerHTML)return;k.innerHTML=icerik(l[i]);$('[data-y=izle]',k).onclick=()=>u.cozumIzle($('.ycoz',k),l[i].q)});
    const h=$('[data-y=hepsi]',el);if(h)h.onclick=()=>{const ac=d.some(e=>!e.open);d.forEach(e=>e.open=ac);h.textContent=ac?'Hepsini kapat':'Hepsini aç'};if(l.length===1)d[0].open=true}

  /* ---------- anlatımın tamamı ---------- */
  const adimHtml=a=>`<p>${B(a.yaz)}</p>${a.sekil?`<div class="sekil">${a.sekil}</div>`:''}${a.satir?`<div class="kagit">${a.satir.map(x=>`<span class="satir">${B(x)}</span>`).join('')}</div>`:''}`;
  const kucukSoru=(q,ad)=>q?`<div class="kutu yigin"><p class="soluk kucuk">${ad}</p><p><strong>${KB(q.kok)}</strong></p>${q.sekil?`<div class="sekil">${q.sekil}</div>`:''}<ol class="duzsik">${q.sik.map((x,i)=>`<li class="${i===q.dogru?'dogru':''}"><b>${HARF[i]}</b><span>${B(x)}<small>${B(i===q.dogru?q.evet:q.neden?.[i]||'')}</small></span></li>`).join('')}</ol></div>`:'';
  E.yanlat=async id=>{const z=kon(id);if(!z?.anlat)return git(z?'ykonu/'+id:'yonetici');const P=(await al(`icerik/anlat-${id}.json`)).parca;
    koy(`<h1>${K(z.ad)}: anlatım</h1><p>${P.length} parça. Öğrenci bunları tek tek açar; burada hepsi alt alta.</p><div class="arac"><button class="dg sade" id="yh">Hepsini aç</button></div><div>${P.map((p,i)=>`${p.bolum&&p.bolum!==P[i-1]?.bolum?`<h2 class="ybolum">${K(p.bolum)}</h2>`:''}<details class="yparca"><summary>${i+1}. ${B(p.baslik)}</summary><div></div></details>`).join('')}</div>`,{dz:z.ders});
    const d=$$('.yparca',ana);d.forEach((e,i)=>e.ontoggle=()=>{const k=$('div',e),p=P[i];if(!e.open||k.innerHTML)return;k.innerHTML=`${p.adim.map(adimHtml).join('')}${kucukSoru(p.soru,'Parçanın sorusu')}${p.yine?.length?`<h3>Yanlış yaparsa başka türlü</h3>${p.yine.map(adimHtml).join('')}`:''}${kucukSoru(p.soru2,'İkinci soru')}<div class="arac">${dg('Öğrenci gibi aç',`anlat:${id}:${i}`,'sade')}</div>`});
    $('#yh').onclick=e=>{const ac=d.some(x=>!x.open);d.forEach(x=>x.open=ac);e.target.textContent=ac?'Hepsini kapat':'Hepsini aç'}};

  /* ---------- deneme ---------- */
  let dDers='turkce';
  E.ydeneme=async id=>{if(!(u.yapi().denemeler||[]).includes(id))return git('yonetici');const x=await denemeAl(id),sira=u.yapi().oturum.flatMap(o=>o.ders).filter(([d])=>x.ders[d]?.length);if(!x.ders[dDers]?.length)dDers=sira[0][0];
    koy(`<h1>${K(x.ad)}</h1>${acikMi(id)?'':'<p class="kutu">Bu deneme hazırlanıyor; öğrenci görmez.</p>'}${liste({h:'tam/'+id,s:'sinav',ad:'Öğrenci gibi çöz',alt:'Süreli, iki oturum'},{h:'kitapcik/'+id,s:'not',ad:'Kitapçık',alt:'A4, yazdırılabilir'},{h:'optik/'+id,s:'yazi',ad:'Optik form',alt:'Kâğıttan cevap işleme'})}
    <section class="yigin"><h2>Sorular</h2><div class="ayraclar" id="yd" role="group" aria-label="Ders seç">${sira.map(([d])=>`<button data-d="${d}" data-dz="${d}" aria-pressed="${dDers===d}">${u.simge(d)}<span>${DERS[d]}</span></button>`).join('')}</div><div id="yl" class="yigin"></div></section>`);
    const ciz=()=>soruListe($('#yl'),x.ders[dDers].map(q=>({q,konu:q.konu})));$$('#yd button',ana).forEach(b=>b.onclick=()=>{dDers=b.dataset.d;$$('#yd button',ana).forEach(z=>z.setAttribute('aria-pressed',z===b));ciz()});ciz()};

  /* ---------- arama ---------- */
  const EN=60;let hepsi=null;
  const hepsiAl=()=>hepsi??=Promise.all([...u.konular().map(k=>konuAl(k.id).then(x=>x.sorular.map(q=>({q,konu:k.id})))),...(u.yapi().denemeler||[]).map(i=>denemeAl(i).then(x=>Object.values(x.ders).flat().map(q=>({q,konu:q.konu}))))].map(p=>p.catch(()=>{hepsi=null;return []}))).then(l=>l.flat());
  E.yara=async p=>{let a='';try{a=decodeURIComponent(p||'')}catch{}koy(`<h1>Soru ara</h1>${araKutu(a)}<p id="ys" role="status">${a?'Bütün sorulara bakılıyor…':'Öğrencinin gönderdiği soru kimliğini ya da sorudan bir iki kelimeyi yaz.'}</p><div id="yl" class="yigin"></div>`);araBagla();if(!a)return;
    const h=location.hash,l=await hepsiAl();if(location.hash!==h)return;const b=Y.soruAra(l,a),m=/\bders-([a-z-]+?)-(\d+)\b/.exec(a),dz=m&&u.dersListe()[m[1]];
    $('#ys').innerHTML=dz?`Bu bir sesli ders: <a href="#/izle/${m[1]}">${K(dz.ad)}</a>, ${m[2]}. bölüm.`:b.length?`${l.length} soruda <strong>${b.length} sonuç</strong>.${b.length>EN?` İlk ${EN} tanesi burada; bir kelime daha ekle.`:''}`:`${l.length} soruda bulunamadı. Daha kısa ya da başka bir kelime dene.`;soruListe($('#yl'),b.slice(0,EN))};

  /* ---------- bütün ekranlar ---------- */
  E.yekranlar=()=>{const d=D(),V=Object.entries(u.dersListe()),vd=V.find(([,x])=>x.video),dn=(u.yapi().denemeler||[])[0],sn=d.sonuclar.at(-1),so=d.sorum.find(x=>x.tur!=='kendi'),g=(ad,s,...l)=>`<section class="yigin"><h2>${ad}</h2>${liste(l.filter(Boolean).map(([h,a,alt])=>({h,s,ad:a,alt:alt||''})))}</section>`;
    koy(`<h1>Bütün ekranlar</h1><p>Hepsi öğrencinin gördüğü gibi açılır. ${sn?'':'Şu anki defter boş; sonuç ve tekrar ekranlarını dolu görmek için panelde “Çalışan öğrenci”yi seç.'}</p>
    ${g('Bugün','bugun',['bugun','Bugün'],['odak','Odak sayacı'],['zor','Zorlanıyorum'],['hos','İlk açılış soruları'])}
    ${g('Konular','konular',['konular','Konular'],['konu/karekoklu','Konu sayfası','Kareköklü ifadeler'],['havuz','Soru çöz'],['havuz/uslu','Soru seçimi','Üslü ifadeler'],['hamle','İlk hamle'],['hamle/uslu','İlk hamle','Üslü ifadeler'],['hamle/mantik','İlk hamle','Sözel mantık'],['dersler','Ders izle'],V[0]&&['izle/'+V[0][0],'Ders oynatıcısı',K(V[0][1].ad)],vd&&['video/'+vd[0],'Kısa video',K(vd[1].video.ad)],['kaliplar','Soruyu tanı'])}
    ${g('Deneme','denemeler',['denemeler','Deneme'],dn&&['tam/'+dn,'Tam deneme girişi'],dn&&['kitapcik/'+dn,'Kitapçığı yazdır'],dn&&['optik/'+dn,'Optik formu doldur'],sn&&['sonuc/'+sn.t,'Deneme sonucu',K(sn.ad)],['prova','10 karışık soru'],['plan','Deneme takvimi'],['deneme','Deneme sonucu gir'])}
    ${g('Defterim','defter',['defter','Defterim'],['tuzak','Tuzak defteri'],['sorular','Soru defterim'],['soruekle','Soru ekle'],so&&['sorum/'+so.id,'Eklenmiş soru'],['soruyaz','Kendi sorunu yaz'],['hap','Hap bilgiler'],['gorusme','Haftalık görüşme'],['onceki','Önce ve şimdi'])}
    ${g('Yolum','yol',['yol','Yolum'],['hedef','Hedefim'],['yol/hayat','Nasıl bir hayat istiyorsun?'],['yol/insanlar','Bu yoldan geçenler'],['yol/liseler','Lise türleri'],['yol/sorular','Aklındaki sorular'],['yol/sinavgunu','Sınav günü'],['veli','Aileme'],['ayar','Ayarlar'],['dusunce','Düşünceni yaz'],['rapor','Deneme raporu'])}`)};

  /* ---------- düğmeler ---------- */
  // Örnek öğrencinin fotoğraflı sorusu: kimsenin defteri değil, burada çizilir.
  const ornekFoto=()=>{const c=document.createElement('canvas');c.width=1200;c.height=700;const x=c.getContext('2d');x.fillStyle='#fbfaf5';x.fillRect(0,0,1200,700);x.fillStyle='#222';x.font='46px serif';['12. Bir kenarı 5√2 cm olan kare biçimindeki','kartonun alanı kaç santimetrekaredir?','','A) 25        B) 50        C) 100        D) 20'].forEach((m,i)=>x.fillText(m,90,160+i*90));return new Promise(r=>c.toBlob(r,'image/jpeg',.8))};
  Object.assign(olay,{
    yCik(){u.kipDegis(0)},hders(d){u.dersKoy(d);git('hap')},
    async yKur(ne){const t=simdi(),Yp=u.yapi(),G=ne==='dolu'||ne==='takildi'?await denemeAl(u.yapi().acik[0]).catch(()=>null):null,d=Y.ornek(ne,{Y:Yp,G,t});await u.fotoDepo().bosalt().catch(()=>{});
      if(d.sorum.length)try{const id=t-3*M.GUN-1;await u.fotoDepo().koy(id,await ornekFoto());d.sorum.push({...d.sorum[0],id,t:id,tur:'foto',ders:'matematik',konu:'karekoklu',metin:'',sik:null,tuzak:null,dogru:1,not:'Kökü nasıl çarpacağımı bulamadım',sonra:t-1})}catch{}
      Object.assign(d.ayar,u.gorunusu());u.oturum(null);u.defterKoy(d)},
    async yDefter(ne){await olay.yKur(ne);git(ne==='acilis'?'hos':'bugun')},
    // Her adım, konuya ilk kez giren öğrencideki gibi baştan açılır.
    yAdim(id,a){const d=D(),t=simdi();d.yarim=null;if(a==='yoklama')delete d.konu[id];else{const k=M.konuBasla(d,id,t);if(a.startsWith('kanit'))Object.assign(k,{asama:a==='kanit7'?'bekle7':'bekle21',adim:M.ADIMLAR.length,sonra:t});else if(k.asama!=='calis')Object.assign(k,{asama:'calis',sonra:0})}u.yaz();u.baslat(a.startsWith('kanit')?{tur:'kanit',konu:id,dk:5}:{tur:'adim',konu:id,adim:a,dk:M.ADIMLAR[M.adimNo(a)].dk})},
    async yCoz(q,k){const s=await soruBul(q,k),don=location.hash.slice(2);if(!s)return;u.oturum({is:{dk:0},t:simdi()});history.pushState(null,'','#/calis');u.calisSoru(s,k,'Öğrenci gibi',0,()=>{u.oturum(null);git(don)},'')}});
  return {E,olay,serit,panel}}
