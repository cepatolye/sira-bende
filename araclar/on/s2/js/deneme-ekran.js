// Deneme ekranları: seçim, sınav, ızgara, optik form, mola, sonuç. Kurallar deneme.js'dedir; burada yalnız çizim ve düğmeler var.
import * as S from './deneme.js';
import {kokBicim} from './bicim.js';
import * as X from './ek.js';
const BAYRAK='<svg class="bayrak" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 21V4M6 4h12l-3 4.500 3 4.500H6"/></svg>';
export const sureAd=sn=>{sn=Math.round(sn);if(sn<60)return `${sn} sn`;const d=sn/60|0,s=sn%60;return s?`${d} dk ${s} sn`:`${d} dk`};
const kalanAd=sn=>sn<=60?'1 dakikadan az':`${Math.ceil(sn/60)} dk`;

export default function denemeEkran(u){
  const {$,$$,ana,K,B,M,Z,koy,dg,bag,git,yaz,simdi,kon,konuAl,soruBul,denemeAl,DERS,DN,tarih,soyle,ond,simge,liste}=u,D=u.D,Y=()=>u.yapi();
  const dersAd=d=>Y().oturum.flatMap(o=>o.ders).find(x=>x[0]===d)?.[1]||DERS[d];
  const E={},olay={};let R=null;

  /* ---------- seçim ekranı ---------- */
  // Yarım kalan deneme: adı, durumu ve düğmesi. Deneme ve Bugün ekranları kendi biçiminde çizer.
  const yarimBilgi=()=>{const y=D().denemeYarim;if(!y)return null;const t=simdi(),h=S.ilerlet(y,t),o=y.ot[y.o],s=S.sayim(o);
    return {ad:y.ad,hal:h==='bitti'?'bitti':'sürüyor',dugme:h==='bitti'?'Sonucu gör':h==='mola'?'Devam et':'Denemeye dön',
      m:h==='soru'?`${o.ad?o.ad+' oturum: ':''}${s.dolu}/${s.n} cevaplı, <strong>${kalanAd(S.kalan(o,t))}</strong> kaldı. Süre işliyor.`:h==='mola'?`${y.ot[y.o-1].ad} oturum bitti. ${o.ad} oturum seni bekliyor.`:'Süre doldu. Cevapların saklandı, sonucun hazır.'}};
  const yarimKutu=()=>{const y=yarimBilgi();return y?`<section class="kutu yigin denemekutu"><h2>${K(y.ad)}: ${y.hal}</h2><p>${y.m}</p>${dg(y.dugme,'dDon')}</section>`:''};
  let hD='matematik',hK=new Set();
  E.denemeler=async()=>{const L=await Promise.all((Y().denemeler||[]).map(id=>denemeAl(id).catch(()=>null))),d=D();
    const konular=()=>u.konular().filter(k=>k.ders===hD);
    koy(`<h1>Deneme</h1>${yarimKutu()}${u.optikKutu(L)}
    ${L.some(Boolean)?`<section class="yigin"><h2>Tam deneme</h2><p>Altı ders, iki oturum. Sıra, soru sayısı ve süre gerçek sınavdaki gibi.</p>${liste(L.filter(Boolean).map(x=>({h:'tam/'+x.id,s:'sinav',ad:K(x.ad),alt:d.gorulen[x.id]?'Çözdün. Yeniden çözersen “tekrar” sayılır.':'90 soru, 75 + 80 dakika'})))}</section>`:''}
    <section class="yigin"><h2>Ders denemesi</h2><p>Tek ders, sınavdaki soru sayısı ve süreyle. İpucu yok, sonuç en sonda.</p>
    <div class="ayraclar" id="dders" role="group" aria-label="Ders seç">${Object.keys(Y().dersDk).map(x=>`<button data-d="${x}" data-dz="${x}" aria-pressed="${hD===x}">${simge(x)}<span>${DERS[x]}</span></button>`).join('')}</div>
    <div id="dbilgi"></div><p class="hata" id="uyari" role="alert"></p><button class="dg" id="dbas">Denemeyi başlat</button>
    <details><summary>Nasıl işliyor?</summary><div><ul class="duz"><li>Süre başlatınca işler, telefonu kapatsan da durmaz. Dönünce kaldığın sorudan sürersin.</li><li>İstediğin soruya geçer, cevabını değiştirir, boş bırakırsın.</li><li>Takıldığını “Sonra bak” ile işaretle, sonunda dön.</li><li>3 yanlış 1 doğruyu götürür.</li></ul></div></details></section>
    <section class="yigin"><h2>Kısa tur ve plan</h2>${liste({h:'prova',s:'karisik',ad:'10 karışık soru',alt:'Süre baskısı olmadan, iki turda'},{h:'plan',s:'plan',ad:'Deneme takvimim',alt:X.buHaftaDeneme(d,simdi())?'Bu hafta bir tam deneme var':'Sınava kadar hafta hafta'},{h:'deneme',s:'yazi',ad:'Başka bir denemenin sonucunu gir',alt:'Okuldaki ya da kitaptaki deneme'})}</section>
    ${d.sonuclar.length?`<section class="yigin"><h2>Sonuçlarım</h2>${liste([...d.sonuclar].reverse().slice(0,10).map(r=>{const n=S.toplamNet(S.dersTablo(r));return {h:'sonuc/'+r.t,s:r.tur==='ders'?r.ders:'sinav',dz:r.tur==='ders'?r.ders:'',ad:K(r.ad)+(r.tekrar&&r.tur==='tam'?' (tekrar)':''),alt:`${tarih(r.t)}, ${r.s.length} soru`,sag:`<b>${ond(n)}</b> net`}}))}</section>`:''}
    ${gelisimHtml()}${u.denemeKayit()}
    <section class="yigin"><h2>Gerçek sınav kitapçığı</h2><p>Çıkmış sınavı görmeden sınava girme. Çok konu bitirdiğinde bir kitapçığı aç, süre tutarak kâğıtta çöz, sonucunu buraya gir.</p>${u.kitapcik()}${bag('Sonucumu gir','deneme','iki')}</section>`);
    const ciz=()=>{const n=DN[hD],dk=Y().dersDk[hD],sk=Z.sinavKonulari(D(),u.konular(),hD);
      $('#dbilgi').innerHTML=`<div class="yigin"><p><strong>${n} soru, ${dk} dakika.</strong> ${hK.size?'Sorular yalnız seçtiğin konulardan gelir. Konu seçilen deneme geçme sınavı sayılmaz.':sk.kapi?`Bitirdiğin konulardan sorarız. Geçme çizgin <strong>${Z.gecmeSayisi(D(),n)} doğru</strong>; geçemezsen yeni konu açılmaz.`:`Bu derste ${Z.KAPI_KONU} konu bitirene kadar yalnız yerini görmek içindir.`}</p>
      <details ${hK.size?'open':''}><summary>Konu seç (istersen)</summary><div><div class="cipler">${konular().map(k=>`<button class="cip" data-k="${k.id}" aria-pressed="${hK.has(k.id)}">${K(k.ad)}</button>`).join('')}</div><p class="soluk">Az konu seçersen soru da süre de azalabilir.</p></div></details></div>`;
      $$('#dbilgi .cip',ana).forEach(c=>c.onclick=()=>{const k=c.dataset.k;hK.has(k)?hK.delete(k):hK.add(k);const y=scrollY;ciz();window.scrollTo(0,y);$(`#dbilgi [data-k="${k}"]`)?.focus({preventScroll:true})})};
    $$('#dders button',ana).forEach(c=>c.onclick=()=>{hD=c.dataset.d;hK=new Set();$$('#dders button',ana).forEach(z=>z.setAttribute('aria-pressed',z===c));$('#uyari').textContent='';ciz()});ciz();
    $('#dbas').onclick=()=>dersBasla(hD,{secili:[...hK]})};
  const mesgul=()=>{if(!D().denemeYarim)return false;if(location.hash==='#/denemeler'){const x=$('#uyari');if(x)x.textContent='Önce yarım kalan denemeni bitir ya da bırak.';$('.denemekutu')?.scrollIntoView({block:'center'})}else git('denemeler');return true};

  /* ---------- başlatma ---------- */
  // Denemeden önce tek ekran: iki tur taktiği. Bir kez "biliyorum" denirse atlanır.
  const taktik=(ad,basla)=>{if(D().ayar.turGizli)return basla();koy(`<h1>İki turda çöz</h1><ol class="turlar"><li><b>Birinci tur: yapabildiklerini al</b><p>Soruyu oku. Bir dakikada yolu göremediysen “Sonra bak”a dokun, geç. Hiçbir soruyla inatlaşma.</p></li><li><b>İkinci tur: işaretlediklerine dön</b><p>Üstteki “Sorular” düğmesi boş ve işaretli soruları gösterir. Kalan süreyi onlara ver.</p></li></ol><p>Her soru aynı puanı getirir; kolayı sona bırakıp süresiz kalma. Sonuçta iki turu yapıp yapmadığını da göreceksin.</p><label class="konu onay"><input type="checkbox" id="tg"><span>Bunu biliyorum, bir daha gösterme</span></label><div class="sira altta"><button class="dg" id="tk">Süreyi başlat</button>${bag('Şimdi değil','denemeler','iki')}</div>`,{ders:true,ust:`<a class="kapat" href="#/denemeler" aria-label="Vazgeç">×</a><p class="izad"><b>${K(ad)}</b><span>Süre henüz başlamadı</span></p>`});$('#tk').onclick=()=>{if($('#tg').checked)D().ayar.turGizli=true;basla()}};
  async function dersBasla(ders,{secili=[],odak=[]}={}){if(mesgul())return;const d=D(),sk=secili.length?{kapi:false,ids:secili}:Z.sinavKonulari(d,u.konular(),ders,odak);let ids=sk.ids;if(!ids.length)ids=u.konular().filter(k=>k.ders===ders).map(k=>k.id);
    const havuz=await Promise.all(ids.map(async i=>{try{return (await konuAl(i)).sorular.filter(q=>q.sik&&(q.rol==='calis'||q.rol==='havuz')&&q.basamak>=3&&(u.yonetici||(q.gerek||[]).every(g=>d.konu[g]?.ilk||d.konu[g]?.asama==='kapandi'))).map(q=>({id:q.id,konu:i,ders,basamak:q.basamak,dogru:q.dogru}))}catch{return []}}));
    const l=S.dersSec(havuz,DN[ders],{odak,gordum:d.gordum});if(!l.length)return koy(`<h1>Soru bulunamadı</h1><p>İnternetin yoksa bu ders henüz telefona inmemiş olabilir.</p>${bag('Geri dön','denemeler')}`);
    taktik(`${DERS[ders]} denemesi`,()=>{d.denemeYarim=S.denemeKur({tur:'ders',ad:`${DERS[ders]} denemesi`,ders,kapi:sk.kapi,secmeli:!!secili.length,ot:[S.oturumKur({id:ders,ad:'',dk:Math.ceil(l.length*Y().dersDk[ders]/DN[ders]),sorular:l,sr:S.dagit(l)})]},simdi());yaz();git('sinav')})}
  E.tam=async id=>{if(!(Y().denemeler||[]).includes(id))return git('denemeler');const x=await denemeAl(id),g=D().gorulen[id];
    koy(`<h1>${K(x.ad)}</h1><p>Gerçek sınavdaki düzen: altı ders, iki oturum, 90 soru.</p>
    ${Y().oturum.map((o,i)=>`<section class="kutu yigin"><h2>${i+1}. oturum: ${K(o.ad)}, ${o.dk} dakika</h2><ul class="duz">${o.ders.map(([,a,n])=>`<li>${K(a)}: ${n} soru</li>`).join('')}</ul></section>`).join('')}
    <ul class="duz"><li>Arada mola var. İkinci oturumun süresi sen başlatınca işler.</li><li>Biten oturuma geri dönülmez.</li><li>Süre gerçek saatle işler; uygulamayı kapatsan da durmaz.</li><li>Sonucu iki oturum bitince görürsün.</li></ul>
    ${g?`<p class="ipucu">Bu denemeyi ${tarih(g)} günü gördün. Sonucun “tekrar” diye yazılır, gelişim grafiğine girmez.</p>`:'<p>Önünde kesintisiz 75 dakika var mı? Kâğıdını, kalemini al, telefonu sessize çek.</p>'}
    <p class="hata" id="uyari" role="alert"></p><div class="sira"><button class="dg" id="tb">1. oturumu başlat</button>${bag('Şimdi değil','denemeler','iki')}</div>
    <section class="kutu yigin"><h2>Kâğıtta da çözebilirsin</h2><p>Kitapçığı yazdır, süreni tutarak çöz, sonra cevaplarını buraya işle. Sonuç ekranda çözmüşsün gibi çıkar.</p><div class="sira">${bag('Kitapçığı yazdır','kitapcik/'+id,'iki')}${bag('Optik formu doldur','optik/'+id,'iki')}</div></section>`);
    $('#tb').onclick=()=>{if(mesgul())return;taktik(x.ad,()=>{D().denemeYarim=S.tamKur(x,Y(),!!g,simdi());yaz();git('sinav')})}};
  // Yanlış ve boşlardan yeni deneme: dersler yine karışmaz, süre soru başına hedefle aynıdır.
  const YANLIS_EN=20;
  const yanlisKalan=r=>S.yanlislar(r).filter(x=>{const z=D().tuzak.find(t=>t.q===x.id);return !z||!z.bitti&&!z.ok});
  async function yanlisBasla(r){if(mesgul())return;const s=[],hepsi=yanlisKalan(r).slice(0,YANLIS_EN);for(const x of hepsi){const q=await soruBul(x.id,x.konu).catch(()=>null);if(q?.sik)s.push({...x,dogru:q.dogru})}if(!s.length)return git('denemeler');
    const sn=s.reduce((a,x)=>a+Y().dersDk[x.ders]*60/DN[x.ders],0);D().denemeYarim=S.denemeKur({tur:'yanlis',ad:'Yanlışlarımdan deneme',ders:r.ders,tekrar:true,ot:[S.oturumKur({id:'yanlis',ad:'',dk:Math.max(3,Math.ceil(sn/60)),sorular:s,sr:S.dagit(s)})]},simdi());yaz();git('sinav')}

  /* ---------- sınav ---------- */
  const olc=()=>{if(!R?.acik)return;const o=R.o,t=Math.min(simdi(),o.bas+o.dk*6e4);o.sn[R.acik.i]+=Math.max(0,t-R.acik.t)/1000;R.acik.t=simdi()};
  const birak=()=>{olc();if(R){clearInterval(R.saat);R=null;yaz()}};
  E.sinav=async()=>{const y=D().denemeYarim;if(!y)return git('denemeler');const h=S.ilerlet(y,simdi());yaz();if(h==='bitti')return bitir();if(h==='mola')return mola();
    const o=y.ot[y.o],m=new Map();for(const [id,k] of o.q)m.set(id,await soruBul(id,k).catch(()=>null));
    // Güncellemede kalkmış bir soru varsa sınavı bozmasın diye çıkarılır.
    const yok=o.q.map(([id],i)=>m.get(id)?-1:i).filter(i=>i>=0).reverse();if(yok.length===o.q.length)return koy(`<h1>Sorular açılamadı</h1><p>Bağlantını kontrol et. Cevapların duruyor.</p>${dg('Yeniden dene','dDon')}`);
    for(const i of yok)for(const a of ['q','sr','c','im','el','sn'])o[a].splice(i,1);if(y.i>=o.q.length)y.i=0;
    if(D().denemeYarim!==y||location.hash!=='#/sinav')return;const nesne={is:{dk:0},deneme:1,t:simdi()};u.oturum(nesne);if(R)clearInterval(R.saat);R={y,o,m,nesne,acik:null,uy:''};R.saat=setInterval(tik,1000);soru(y.i)};
  function tik(){if(!R)return;if(u.oturum()!==R.nesne)return birak();if(!$('#dsure'))return;const t=simdi(),k=S.kalan(R.o,t);
    if(k<=0){birak();soyle('Süre doldu, oturum kapandı.');return E.sinav()}
    saatYaz();const e=S.uyari(R.o,t,Y().uyariDk);if(e){R.uy=e===1?'Son 1 dakika. Cevapların kaydedildi.':`Son ${e} dakika. Boşlarına ve işaretlediklerine bir bak.`;uyariYaz();soyle(R.uy);yaz()}}
  const saatYaz=()=>{const b=$('#dsure');if(!b)return;const g=D().ayar.sureGizli,k=S.kalan(R.o,simdi());b.innerHTML=g?'Süreyi göster':k<=60?'<b>Son 1 dk</b>':`<b>${kalanAd(k)}</b> kaldı`;b.setAttribute('aria-label',g?'Kalan süreyi göster':`${kalanAd(k)} kaldı. Gizlemek için dokun.`)};
  const uyariYaz=()=>{const e=$('#duyari');if(e){e.textContent=R.uy;e.hidden=!R.uy}};
  const ust=()=>{const s=S.sayim(R.o);return `<button class="kapat" data-e="dCik" aria-label="Denemeden çık">×</button><button class="dsure" id="dsure" data-e="dSure"></button><span class="bosluk"></span><button class="zor" data-e="dIzgara">Sorular <b id="dsay">${s.dolu}/${s.n}</b></button>`};
  const ekran=html=>{koy(`<p class="duyari" id="duyari" role="status" hidden></p>${html}`,{ders:true,ust:ust()});saatYaz();uyariYaz()};
  const blok=()=>{const g=[];R.o.q.forEach(([,,d],i)=>{if(g.at(-1)?.ders!==d)g.push({ders:d,ilk:i,n:0});g.at(-1).n++});return g};
  const yeri=i=>{const g=blok().findLast(g=>g.ilk<=i);return {...g,no:i-g.ilk+1}};
  // Son soru görüldükten sonra başka yere gidilince birinci tur biter.
  const tur=()=>{const o=R.o;if(!o.t1&&o.sn.at(-1)>0){X.turBitir(o,simdi());yaz()}};
  function soru(i){olc();const {y,o,m}=R,n=o.q.length;if(i!==n-1)tur();X.turDon(o,i);y.i=i;R.acik={i,t:simdi()};yaz();const q=m.get(o.q[i][0]),b=yeri(i),son=i===n-1;
    ekran(`<div class="dbas"><p><b>${K(dersAd(b.ders))}</b><span>${b.no}. soru <span class="soluk">/ ${b.n}</span></span></p><button class="dimle" id="im" aria-pressed="${!!o.im[i]}">${BAYRAK}Sonra bak</button></div>
    ${q.metin?u.metinHtml(q.metin):''}${q.sekil?`<div class="sekil">${q.sekil}</div>`:''}<h1 class="kokcumle">${kokBicim(q.kok)}</h1>
    <div class="siklar harfli">${o.sr[i].map((x,h)=>`<div class="sik ${o.c[i]===x?'sec':''} ${o.el[i]>>x&1?'elendi':''}" data-i="${x}"><button aria-pressed="${o.c[i]===x}"><span class="harf">${S.HARF[h]}</span><span class="sikic">${u.sikIc(q,x)}</span></button><button class="ele" aria-label="${S.HARF[h]} şıkkını ${o.el[i]>>x&1?'geri al':'ele'}">${o.el[i]>>x&1?'Geri al':'Ele'}</button></div>`).join('')}</div>
    <div class="arac"><button class="dg sade" id="sil" ${o.c[i]==null?'hidden':''}>Cevabı sil</button><button class="dg sade" id="kr">Karalama kâğıdı</button>${u.sesVar()?'<button class="dg sade" id="ok">Sesli oku</button>':''}<button class="dg sade" data-e="hataBildir:${K(q.id)}">Bu soruda hata var</button></div><div id="karala"></div>
    <div class="sira altta"><button class="dg iki" id="onc" ${i?'':'disabled'}>Önceki</button><button class="dg" id="snr">${son?'Son kontrol':'Sonraki'}</button></div>`);
    u.aracBagla(q);
    const ciz=()=>{$$('.sik',ana).forEach(s=>{const x=+s.dataset.i,e=o.el[i]>>x&1,c=o.c[i]===x,[a,z]=$$('button',s);s.classList.toggle('sec',c);s.classList.toggle('elendi',!!e);a.setAttribute('aria-pressed',c);z.textContent=e?'Geri al':'Ele'});$('#sil').hidden=o.c[i]==null;$('#dsay').textContent=`${S.sayim(o).dolu}/${n}`};
    const isle=f=>()=>{if(S.kalan(o,simdi())<=0)return tik();f();olc();yaz();ciz()};
    $$('.sik',ana).forEach(s=>{const x=+s.dataset.i,[a,z]=$$('button',s);a.onclick=isle(()=>{o.el[i]&=~(1<<x);o.c[i]=x});z.onclick=isle(()=>{o.el[i]^=1<<x;if(o.el[i]>>x&1&&o.c[i]===x)o.c[i]=null})});
    $('#sil').onclick=isle(()=>{o.c[i]=null});$('#im').onclick=()=>{o.im[i]=o.im[i]?0:1;$('#im').setAttribute('aria-pressed',!!o.im[i]);yaz()};
    $('#onc').onclick=()=>{R.uy='';soru(i-1)};$('#snr').onclick=()=>{R.uy='';son?kontrol():soru(i+1)}}
  // Izgara: boş, dolu ve "sonra bak" hem renkle hem simgeyle ayrılır.
  const kutucuk=(o,i,no)=>{const d=o.c[i]!=null,f=o.im[i];return `<button class="${d?'dolu':'bos'} ${f?'imli':''}" data-g="${i}" ${R.y.i===i?'aria-current="true"':''} aria-label="${no}. soru, ${d?'dolu':'boş'}${f?', sonra bak':''}"><b>${no}</b><i aria-hidden="true">${d?'●':'○'}</i>${f?BAYRAK:''}</button>`};
  function izgara(){olc();tur();R.acik=null;const {o,y}=R;ekran(`<h1>Sorular</h1><p class="lejant"><span>○ boş</span><span>● dolu</span><span>${BAYRAK} sonra bak</span></p>
    ${blok().map(g=>`<section class="yigin"><h2>${K(dersAd(g.ders))}</h2><div class="izgara">${Array.from({length:g.n},(_,k)=>kutucuk(o,g.ilk+k,k+1)).join('')}</div></section>`).join('')}
    <div class="sira altta"><button class="dg" id="don">Soruya dön</button><button class="dg iki" id="kon">Son kontrol</button></div>`);
    $$('[data-g]',ana).forEach(b=>b.onclick=()=>soru(+b.dataset.g));$('#don').onclick=()=>soru(y.i);$('#kon').onclick=kontrol}
  // Son kontrol: gerçek sınavdaki optik form gibi. Satıra dokununca o soruya gider.
  const optikSatir=(o,i,no)=>{const h=o.c[i]==null?-1:o.sr[i].indexOf(o.c[i]);return `<button class="osatir ${h<0?'bos':''}" data-g="${i}" aria-label="${no}. soru: ${h<0?'boş':S.HARF[h]}${o.im[i]?', sonra bak':''}"><b>${no}</b>${S.HARF.map((x,k)=>`<i class="${k===h?'dolu':''}" aria-hidden="true">${x}</i>`).join('')}${o.im[i]?BAYRAK:'<span class="bayrak"></span>'}</button>`};
  function kontrol(){olc();tur();R.acik=null;const {o,y}=R,s=S.sayim(o),cok=y.ot.length>1;ekran(`<h1>Son kontrol</h1><p>${s.dolu} dolu, ${s.bos} boş${s.im?`, ${s.im} “sonra bak”`:''}. Bir satıra dokunursan o soruya gidersin.</p>
    ${blok().map(g=>`<section class="optik"><h2>${K(dersAd(g.ders))}</h2><div class="osutun" style="--r:${Math.ceil(g.n/2)}">${Array.from({length:g.n},(_,k)=>optikSatir(o,g.ilk+k,k+1)).join('')}</div></section>`).join('')}
    ${s.bos?'<p class="ipucu">3 yanlış 1 doğruyu götürür. İki şıkka indirdiysen işaretlemek kazandırır; hiç fikrin yoksa boş bırakabilirsin.</p>':''}<div id="emin"></div>
    <div class="sira altta"><button class="dg iki" id="don">Sorulara dön</button><button class="dg" id="bit">${cok?'Oturumu bitir':'Denemeyi bitir'}</button></div>`);
    $$('[data-g]',ana).forEach(b=>b.onclick=()=>soru(+b.dataset.g));$('#don').onclick=()=>soru(y.i);
    $('#bit').onclick=()=>{if($('#emin').innerHTML)return;$('#emin').innerHTML=`<div class="kutu yigin"><p><strong>${kalanAd(S.kalan(o,simdi()))} süren var.</strong> Bitirince ${cok?'bu oturuma':'bu denemeye'} geri dönemezsin.</p><div class="sira"><button class="dg" id="evet">Evet, bitir</button><button class="dg iki" id="hayir">Vazgeç</button></div></div>`;$('#emin').scrollIntoView({block:'center'});$('#evet').focus();
      $('#evet').onclick=()=>{birak();S.oturumBitir(y,simdi());yaz();E.sinav()};$('#hayir').onclick=()=>{$('#emin').innerHTML='';$('#bit').focus()}}}
  function mola(){const y=D().denemeYarim,once=y.ot[y.o-1],o=y.ot[y.o],b=[];o.q.forEach(([,,d])=>{b.find(x=>x[0]===d)?b.find(x=>x[0]===d)[1]++:b.push([d,1])});
    koy(`<h1>${once.doldu?`Süre doldu, ${once.ad.toLocaleLowerCase('tr')} oturum kapandı`:`${K(once.ad)} oturum bitti`}</h1><p>Cevapların saklandı. Sonucu iki oturum da bitince göreceksin.</p><p>Şimdi mola: su iç, biraz dolaş, gözünü dinlendir.</p>
    <section class="kutu yigin"><h2>Sırada ${K(o.ad)} oturum var</h2><p>${o.dk} dakika. ${b.map(([d,n])=>`${K(dersAd(d))} ${n} soru`).join(', ')}. Süre sen başlatınca işler.</p></section><div class="sira"><button class="dg" id="mb">${K(o.ad)} oturumu başlat</button>${bag('Sonra devam ederim','bugun','iki')}</div><div class="arac">${dg('Denemeyi bırak','dBirak','sade sil')}</div>`,{ders:true,ust:'<span class="marka">Mola</span>'});u.oturum(null);
    $('#mb').onclick=()=>{S.oturumBasla(y,simdi());yaz();E.sinav()}}
  addEventListener('pagehide',()=>{if(R){olc();yaz()}});document.addEventListener('visibilitychange',()=>{if(!R)return;if(document.hidden){olc();yaz();R.gizli=R.acik?.i;R.acik=null}else{if(R.gizli!=null&&$('#im'))R.acik={i:R.gizli,t:simdi()};R.gizli=null;tik()}});

  /* ---------- bitiş: kayıt ---------- */
  // Ekranda biten deneme de kâğıttan işlenen de buradan geçer: aynı cevap aynı sonucu verir.
  async function denemeKaydet(y,hazir){const d=D(),m=new Map();for(const o of y.ot)for(const [id,k] of o.q)if(!m.has(id))m.set(id,await soruBul(id,k));if(hazir()===false)return null;
    const r=S.sonucYap(y,id=>m.get(id));if(!r.s.length){yaz();return null}
    if(y.kapi){const k=Z.sinavBitti(d,{ders:y.ders,tur:'sinav'},r.s.map(x=>({q:x[0],konu:x[1],dogru:!!x[4]})),simdi());if(k)r.kapi={gecti:!!k.gecti,gecer:k.gecer,dogru:k.dogru,ilk:k.ilk}}
    for(const x of r.s){const q=m.get(x[0]);u.kayitSoru(q,x[1],!!x[4],x[3],x[5],0);if(!x[4])M.tuzakEkle(d,x[0],x[1],x[3],simdi());else if(y.tur==='yanlis'){M.tuzakTekrar(d,x[0],true,simdi())}}
    M.islendi(d,r.t,Math.max(1,Math.round(r.ot.reduce((a,o)=>a+o.sn,0)/60)));S.sonucKaydet(d,r);yaz();return r}
  async function bitir(){const d=D(),y=d.denemeYarim;let baska=false;const r=await denemeKaydet(y,()=>{if(d.denemeYarim!==y){baska=true;return false}d.denemeYarim=null});if(baska)return;r?location.replace('#/sonuc/'+r.t):git('denemeler')}

  /* ---------- sonuç ---------- */
  const SIMGE={yesil:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 13l5 5L19 7"/></svg>',sari:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg>',kirmizi:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v9M12 18.500v.5"/></svg>'},RENKAD={yesil:'oturmuş',sari:'az kaldı',kirmizi:'çalışılacak'};
  const neden=x=>`“${K(kon(x.konu)?.ad||x.konu)}” konusunda, ${x.kacan} soru kaçtı`;
  const hedefCumle=r=>{const h=S.hedefDurum(D(),r),k=h.konu;if(!k)return '<p><strong>Kaçan soru yok.</strong></p>';if(h.eksik==null)return `<p><strong>En hızlı kazanç ${neden(k)}.</strong>${h.hedef?'':' Hedef puan seçersen kaç net eksik olduğunu da söyleriz.'}</p>`;
    const n=r.tur==='ders'?`${h.hedef} puan için ${DERS[r.ders]} dersinde`:`${h.hedef} puan için yaklaşık`;
    return `<p><strong>${h.eksik?`${n} ${ond(h.eksik)} net eksik; en hızlı kazanç ${neden(k)}.`:`${r.tur==='ders'?`${h.hedef} puanın istediği nete ulaştın`:`${h.hedef} puan hedefindesin`}; sıradaki kazanç ${neden(k)}.`}</strong></p>`};
  const tablo=l=>`<table class="dn sonuctablo"><thead><tr><th>Ders</th><th>Doğru</th><th>Yanlış</th><th>Boş</th><th>Net</th></tr></thead><tbody>${l.map(x=>`<tr><td>${DERS[x.ders]}</td><td>${x.d}</td><td>${x.y}</td><td>${x.b}</td><td><strong>${ond(x.net)}</strong></td></tr>`).join('')}${l.length>1?`<tr class="top"><td>Toplam</td><td>${l.reduce((a,x)=>a+x.d,0)}</td><td>${l.reduce((a,x)=>a+x.y,0)}</td><td>${l.reduce((a,x)=>a+x.b,0)}</td><td><strong>${ond(S.toplamNet(l))}</strong></td></tr>`:''}</tbody></table>`;
  const harita=(r,l)=>{const k=S.konuTablo(r);return `<section class="yigin"><h2>Konu haritası</h2><p>“Tekrar sına” o konudan ipucusuz kısa bir tur açar.</p><p class="lejant">${['yesil','sari','kirmizi'].map(x=>`<span class="hk ${x}">${SIMGE[x]}${RENKAD[x]}</span>`).join('')}</p>
    ${l.map(d=>`${l.length>1?`<h3>${DERS[d.ders]}</h3>`:''}<div class="harita">${k.filter(x=>x.ders===d.ders).sort((a,b)=>a.d/a.n-b.d/b.n).map(x=>`<div class="hsatir ${x.renk}"><span class="hk ${x.renk}">${SIMGE[x.renk]}</span><a href="#/konu/${x.konu}">${K(kon(x.konu)?.ad||x.konu)}</a><span class="hsay">${x.d}/${x.n}<span class="gizli"> doğru, ${RENKAD[x.renk]}</span></span>${x.renk==='yesil'?'':`<button class="dg sade" data-e="dSina:${x.konu}" aria-label="${K(kon(x.konu)?.ad||'')} konusundan tekrar sına">Tekrar sına</button>`}</div>`).join('')}</div>`).join('')}</section>`};
  // İki tur: taktiğin tutulup tutulmadığı, ölçülen süre ve dönülen soru sayısıyla yazılır.
  const turBolum=r=>{const l=r.ot.filter(o=>o.tur).map(o=>({ad:o.ad,...X.turYorum(o.tur,o.dk)}));return l.length?`<section class="yigin"><h2>İki tur yaptın mı?</h2>${l.map(x=>`<p class="turson"><span class="hk ${x.uydu?'yesil':'sari'}">${SIMGE[x.uydu?'yesil':'sari']}</span><span>${x.ad?`<strong>${K(x.ad)}:</strong> `:''}${x.m}</span></p>`).join('')}</section>`:''};
  // Gerçek veriye dayanan söz: yalnız bu deneme bir artış getirdiyse yazılır.
  const artis=r=>{if(r.tur!=='tam'||r.tekrar||D().deneme.at(-1)?.t!==r.t)return '';const f=X.degisim(D());return f?`<p class="el artis">${f.metin}</p>`:''};
  const yerAd=(r,x)=>`${DERS[x.ders]} ${S.dersNo(r,x.i)}. soru`;
  const sureBolum=r=>{const z=S.sureOzet(r);if(!z.ort)return '';return `<section class="yigin"><h2>Süren nereye gitti?</h2><p>Soru başına ortalama <strong>${sureAd(z.ort)}</strong>. Sınavda soru başına ${sureAd(z.hedef)} düşüyor.</p><h3>En çok zaman alan ${z.uzun.length} soru</h3><ul class="duz">${z.uzun.map(x=>`<li>${yerAd(r,x)}: ${sureAd(x.sn)}, ${x.dogru?'doğru':x.bos?'boş':'yanlış'}</li>`).join('')}</ul>${z.uzunYanlis.length?`<div class="ipucu"><p>${z.uzunYanlis.map(x=>`<strong>${yerAd(r,x)}:</strong> ${Math.round(x.sn/60)} dakika verdin, yanlış çıktı.`).join('<br>')}</p><p>Böyle soruyu ikinci tura bırak.</p></div>`:''}</section>`};
  E.sonuc=async t=>{const d=D(),r=d.sonuclar.find(x=>x.t===+t);if(!r)return git('denemeler');const l=S.dersTablo(r),yn=S.yanlislar(r).length,kl=yanlisKalan(r),tam=r.tur==='tam',kp=r.kapi,ac=kp&&!kp.gecti&&Z.acikSinav(d).find(x=>x.ders===r.ders&&x.tur==='sinav');
    const bas=kp?(kp.gecti?(kp.ilk?'Sınavı geçtin':'Bu sefer geçtin'):'Sınavı geçemedin'):r.tur==='yanlis'?`${r.s.length} yanlışından ${r.s.length-yn} tanesini çözdün`:`${r.ad}: ${ond(S.toplamNet(l))} net`;
    koy(`<h1>${K(bas)}</h1><p class="soluk">${tarih(r.t)}${r.kagit?' · Kâğıttan işlendi':''}${r.tekrar&&tam?' · <strong>Tekrar</strong>: soruları daha önce gördün, bu sonuç gelişim grafiğine girmez.':''}</p>
    ${kp?`<p>${r.s.length} sorudan ${kp.dogru} doğru yaptın. Geçme çizgisi ${kp.gecer}.${kp.gecti?' Yol açık, sıradaki konuya geçebilirsin.':''}</p>`:''}${ac?u.sinavKutu(ac,1):''}
    ${artis(r)}${tablo(l)}${r.ot.some(o=>o.doldu)?`<p class="soluk">${tam?r.ot.filter(o=>o.doldu).map(o=>o.ad).join(' ve ')+' oturumda':'Bu denemede'} süre doldu.</p>`:''}
    ${tam?u.puanKutu(S.dersNet(r)):''}${r.tur==='yanlis'?'':hedefCumle(r)}${d.hedef.puan||r.tur==='yanlis'?'':bag('Hedef puanımı seç','hedef','iki')}
    <section class="yigin">${yn?`<p>${yn} yanlış ve boş soru tuzak defterinde. Birkaçı her gün önüne gelir.</p>${kl.length?dg(`Yanlışlarımdan deneme yap (${Math.min(YANLIS_EN,kl.length)} soru)`,`dYanlis:${r.t}`):''}`:'<p>Tuzak defterine giden soru yok.</p>'}</section>
    ${turBolum(r)}${harita(r,l)}${sureBolum(r)}
    ${tam?gelisimHtml():r.tur==='ders'?gelisimDers(r.ders):''}
    <section class="yigin"><h2>Soru soru bak</h2>${l.map(x=>`<details data-ds="${x.ders}"><summary>${DERS[x.ders]} <span class="soluk kucuk">${x.n-x.d?`${x.n-x.d} soru üzerinden geçelim`:'hepsi doğru'}</span></summary><div></div></details>`).join('')}</section>
    <div class="sira">${bag('Bugüne dön','bugun')}${bag('Denemeler','denemeler','iki')}</div>`);
    $$('[data-ds]',ana).forEach(e=>e.ontoggle=async()=>{const k=$('div',e);if(!e.open||k.innerHTML)return;k.innerHTML='<p class="soluk">Açılıyor…</p>';const L=[];for(const [id,konu,ds,c,ok] of r.s)if(ds===e.dataset.ds){const q=await soruBul(id,konu).catch(()=>null);if(q)L.push({q,dogru:!!ok,cevap:c})}k.innerHTML=u.ozetListe(L)||'<p>Bu sorular artık yok.</p>'})};

  /* ---------- gelişim grafiği: ders başına küçük çizgi ---------- */
  function cizgi(ad,p,enc,hedef){const w=300,h=92,sol=8,sag=52,us=14,al=18,x=i=>sol+(p.length>1?i*(w-sol-sag)/(p.length-1):0),y=v=>us+(1-Math.max(0,v)/enc)*(h-us-al),s=p.at(-1);
    return `<figure class="gelis"><figcaption><b>${ad}</b> <span class="soluk">${enc} soru</span></figcaption><svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${ad} netleri: ${p.map(z=>ond(z.net)).join(', ')}${hedef!=null?`. Hedef ${hedef}`:''}"><line class="g-taban" x1="${sol}" x2="${w-sag+6}" y1="${y(0)}" y2="${y(0)}"/>${hedef!=null?`<line class="g-hedef" x1="${sol}" x2="${w-sag+6}" y1="${y(hedef)}" y2="${y(hedef)}"/>${Math.abs(y(hedef)-y(s.net))>13?`<text class="g-yazi" x="${w-sag+10}" y="${y(hedef)+4}">hedef ${hedef}</text>`:''}`:''}${p.length>1?`<polyline class="g-cizgi" points="${p.map((z,i)=>`${x(i).toFixed(1)},${y(z.net).toFixed(1)}`).join(' ')}"/>`:''}${p.map((z,i)=>`<circle class="g-nokta" cx="${x(i).toFixed(1)}" cy="${y(z.net).toFixed(1)}" r="4.500"><title>${tarih(z.t)}: ${ond(z.net)} net</title></circle>`).join('')}<text class="g-son" x="${(x(p.length-1)+9).toFixed(1)}" y="${(y(s.net)+5).toFixed(1)}">${ond(s.net)}</text><text class="g-yazi" x="${sol}" y="${h-3}">${tarih(p[0].t)}</text>${p.length>1?`<text class="g-yazi" text-anchor="end" x="${w-sag+6}" y="${h-3}">${tarih(s.t)}</text>`:''}</svg></figure>`}
  const sayilar=l=>`<details><summary>Sayıları gör</summary><div>${l.map(([a,p])=>`<p><strong>${a}:</strong> ${p.map(z=>`${tarih(z.t)} ${ond(z.net)}`).join(', ')}</p>`).join('')}</div></details>`;
  const hedefi=x=>D().hedef.puan?Z.gerekenNet(D().hedef.puan).ders.find(z=>z.ders===x)?.net:null;
  function gelisimHtml(){const l=Object.keys(DERS).map(x=>[x,S.gelisim(D(),x).slice(-10)]).filter(x=>x[1].length);if(!l.some(x=>x[1].length>1))return '';
    return `<section class="yigin"><h2>Denemeden denemeye netin</h2><p class="soluk">Her nokta bir deneme.${D().hedef.puan?` Kesik çizgi ${D().hedef.puan} puan için gereken net.`:''} Denemelerin zorluğu birbirini tutmaz; tek noktaya değil gidişe bak.</p><div class="gelisler">${l.map(([x,p])=>cizgi(DERS[x],p,DN[x],hedefi(x))).join('')}</div>${sayilar(l.map(([x,p])=>[DERS[x],p]))}</section>`}
  function gelisimDers(x){const p=S.dersGelisim(D(),x).slice(-10);return p.length>1?`<section class="yigin"><h2>${DERS[x]} denemelerin</h2><div class="gelisler">${cizgi(DERS[x],p,DN[x],hedefi(x))}</div>${sayilar([[DERS[x],p]])}</section>`:''}

  /* ---------- düğmeler ---------- */
  Object.assign(olay,{
    dDon(){location.hash==='#/sinav'?E.sinav():git('sinav')},dSure(){D().ayar.sureGizli=!D().ayar.sureGizli;yaz();saatYaz()},dIzgara(){if(R){R.uy='';izgara()}},
    dCik(){if($('.cikis'))return;const v=document.createElement('div');v.className='cikis kutu yigin';v.innerHTML=`<p><strong>Süre işlemeye devam eder.</strong> Cevapların saklı; süre dolmadan dönersen kaldığın sorudan sürersin.</p><div class="sira">${dg('Kalayım','kal')}${dg('Çık','bugunluk','iki')}</div><div class="arac">${dg('Zorlanıyorum','zorAc','sade')}${dg('Denemeyi bırak','dBirak','sade sil')}</div>`;ana.prepend(v);window.scrollTo(0,0);$('.dg',v).focus()},
    dBirak(){let v=$('.cikis');if(!v){v=document.createElement('div');v.className='cikis kutu yigin';ana.prepend(v);window.scrollTo(0,0)}v.innerHTML=`<p><strong>Bu denemedeki cevapların silinir, sonuç çıkmaz.</strong>${R?' Bunun yerine “Son kontrol”den bitirip çözdüklerinin sonucunu görebilirsin.':''}</p><div class="sira">${dg('Vazgeç','kal')}${dg('Evet, bırak','dSil','iki sil')}</div>`;$('.dg',v).focus()},
    dSil(){if(R){clearInterval(R.saat);R=null}S.denemeBirak(D(),simdi());yaz();git('denemeler')},
    dYanlis(t){const r=D().sonuclar.find(x=>x.t===+t);if(r)yanlisBasla(r)},dSina(k){u.provaBasla(kon(k).ders,k)}});
  return {E,olay,dersBasla,yarimBilgi,denemeKaydet}}
