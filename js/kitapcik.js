// Kâğıtta deneme: kitapçığı A4 sayfalara dizip yazdırır, kâğıttaki cevapları optik formdan alır.
// Yazdırmayı tarayıcı yapar, ek kütüphane yoktur. Kitapçıkta cevap, ipucu ve çözüm bulunmaz.
import {bicim as B,kacis as K} from './bicim.js';
import * as S from './deneme.js';

/* ---------- dizgi: ekrandan bağımsız, araclar/test.mjs dener ---------- */
const sade=s=>String(s).replace(/\^\{|√\{|\{\{|\*\*|==|__|!!|[{}|]/g,'');
// Kısa şıklar yan yana (4), orta boylar ikişerli, uzunlar alt alta dizilir.
export const sikDuzen=q=>{if(q.sikSekil)return 2;const n=Math.max(...q.sik.map(x=>sade(x).length));return n<=6?4:n<=17?2:1};
export const soruKagit=(q,no)=>`<article class="ksoru"><b class="kno">${no}.</b><div class="kgov">${q.metin?`<div class="kmetin">${q.metin.split('\n').map(p=>`<p>${B(p)}</p>`).join('')}</div>`:''}${q.sekil?`<div class="sekil">${q.sekil}</div>`:''}<p class="kkok">${B(q.kok)}</p><div class="ksik k${sikDuzen(q)}">${q.sik.map((s,i)=>`<p><b>${S.HARF[i]})</b><span>${q.sikSekil?q.sikSekil[i]:B(s)}</span></p>`).join('')}</div></div></article>`;
// Soruları sırayı bozmadan sütunlara böler: sayfa sayısı en az, sütunlardaki boşluk en eşit olacak biçimde.
// boy: soruların yüksekliği, kap: sütunun yüksekliği, bosluk: her sorunun altında kalması istenen yer.
export function sutunla(boy,kap,bosluk=0){const n=boy.length;if(!(kap>0)){boy=boy.map(()=>1);kap=3;bosluk=0}
  const yer=(i,j)=>{let t=0;for(let k=i;k<j;k++)t+=boy[k]+bosluk;return j-i===1?Math.min(t,Math.max(kap,boy[i])):t},sigar=(i,j)=>j-i===1||yer(i,j)<=kap;
  let c=0;for(let i=0;i<n;c++){let j=i+1;while(j<n&&sigar(i,j+1))j++;i=j}
  c+=c%2;const en=Array.from({length:c+1},()=>Array(n+1).fill(null));en[0][0]={m:0,o:-1};
  for(let s=1;s<=c;s++)for(let j=0;j<=n;j++)for(let i=0;i<=j;i++){const e=en[s-1][i];if(!e||(j>i&&!sigar(i,j))||(i===j&&j<n))continue;const m=e.m+(kap-yer(i,j))**2;if(!en[s][j]||m<=en[s][j].m)en[s][j]={m,o:i}}
  const d=[];for(let s=c,j=n;s>0;s--){const i=en[s][j].o;d.unshift(Array.from({length:j-i},(_,k)=>i+k));j=i}return d}
const daire=()=>S.HARF.map(h=>`<i>${h}</i>`).join('');
// Oturumun ilk yaprağı: kurallar ve cevap kâğıdı.
export const kapakKagit=(ad,o,no)=>`<div class="kkapak"><p class="kust"><b>Sıra Bende</b><span>${K(ad)}</span></p><h2>${no}. oturum: ${K(o.ad)}</h2>
  <ul><li><b>${o.ders.reduce((a,x)=>a+x[2],0)} soru, ${o.dk} dakika.</b> Süreyi sen tut, bitince kalemi bırak.</li><li>Her sorunun tek doğru cevabı var. 3 yanlış 1 doğruyu götürür.</li><li>Cevaplarını bu sayfaya işaretle. Bitince uygulamada <b>Optik formu doldur</b> düğmesine bas, sonucunu gör.</li></ul>
  <p class="ksaat"><span>Tarih:</span><span>Başladığım saat:</span><span>Bitirdiğim saat:</span></p>
  <div class="kform">${o.ders.map(([,a,n])=>`<section><h3>${K(a)}</h3>${Array.from({length:n},(_,i)=>`<p><b>${i+1}</b>${daire()}</p>`).join('')}</section>`).join('')}</div>
  <p class="kalt">Bu deneme Sıra Bende uygulamasının kendi sorularıdır; resmî sınav değildir.</p></div>`;
export const sayfaKagit=({ad,oturum,ders,sol,sag,no,not})=>`<div class="kbas"><span>Sıra Bende, ${K(ad)}</span><b>${K(ders)}</b><span>${K(oturum)} oturum</span></div><div class="kiki"><div class="kkol">${sol}</div><div class="kkol">${sag}</div></div><div class="kson"><span>${K(not)}</span><b>${no}</b></div>`;
// Karalama yeri isteyen derslerde sorunun altı geniş bırakılır (mm).
const BOSLUK={matematik:34,fen:8},AZ=5,MM=96/25.4;

export default function kitapcikEkran(u){
  const {$,$$,ana,K,koy,dg,bag,git,yaz,simdi,denemeAl,soyle,tarih}=u,D=u.D,Y=()=>u.yapi(),E={},olay={};let tur=0;
  const acik=id=>(Y().denemeler||[]).includes(id);

  /* ---------- kitapçık ---------- */
  let secili='hepsi';
  const yaprak=ic=>`<div class="yaprak"><div class="ks">${ic}</div></div>`;
  async function diz(x,liste){const benim=++tur,kap=$('#kitap'),bilgi=$('#kbilgi'),dug=$('#kyaz');dug.disabled=true;bilgi.textContent='Sayfalar diziliyor…';
    const olcu=document.createElement('div');olcu.className='kolcu';olcu.setAttribute('aria-hidden','true');olcu.innerHTML=`<div class="kitap">${yaprak(sayfaKagit({ad:'.',oturum:'.',ders:'.',sol:'',sag:'',no:1,not:'.'}))}</div>`;ana.append(olcu);
    const kol=$('.kkol',olcu),yuk=kol.getBoundingClientRect().height*.985,sayfa=[];
    const kur=(d,sorular)=>{kol.innerHTML=sorular.map((q,i)=>soruKagit(q,i+1)).join('');return $$('.ksoru',kol).map(e=>e.getBoundingClientRect().height)};
    // Yazı tipi inmeden ölçülen sayfa taşar; önce bütün metin bir kez çizilir, sonra yazı tipi beklenir.
    kur('',liste.flatMap(o=>o.ders.flatMap(([d])=>x.ders[d])));await Promise.race([document.fonts?.ready,new Promise(r=>setTimeout(r,4000))]);if(benim!==tur||!olcu.isConnected)return olcu.remove();
    for(const o of liste){sayfa.push(yaprak(kapakKagit(x.ad,o,Y().oturum.indexOf(o)+1)));let no=1;
      o.ders.forEach(([d,a],di)=>{const s=x.ders[d],kollar=sutunla(kur(d,s),yuk,(BOSLUK[d]||AZ)*MM),html=k=>(kollar[k]||[]).map(i=>soruKagit(s[i],i+1)).join(''),sonra=o.ders[di+1];
        for(let k=0;k<kollar.length;k+=2){const bitti=k+2>=kollar.length;sayfa.push(yaprak(sayfaKagit({ad:x.ad,oturum:o.ad,ders:a,sol:html(k),sag:html(k+1),no:++no,not:!bitti?'Sıradaki sayfaya geç.':sonra?`Bu dersin soruları bitti. Sırada: ${sonra[1]}.`:`${o.ad} oturum bitti. Cevaplarını kontrol et.`})))}})}
    olcu.remove();kap.innerHTML=sayfa.join('');olcek();dug.disabled=false;bilgi.innerHTML=`<strong>${sayfa.length} sayfa.</strong> Arkalı önlü basarsan ${Math.ceil(sayfa.length/2)} yaprak.`}
  const olcek=()=>{const k=$('#kitap');if(k)k.style.setProperty('--kz',Math.min(1,k.parentElement.clientWidth/(210*MM)).toFixed(4))};
  addEventListener('resize',olcek);
  E.kitapcik=async id=>{if(!acik(id))return git('denemeler');const x=await denemeAl(id),ot=Y().oturum,ad=o=>`${ot.indexOf(o)+1}. oturum: ${o.ad}`;
    koy(`<div class="ekranda yigin"><h1>Kitapçığı yazdır</h1><p>Soruları kâğıtta çöz, cevaplarını optik formdan işle. Kitapçıkta cevap yoktur.</p>
      <div class="cipler" id="kot">${[['hepsi','İki oturum'],...ot.map(o=>[o.id,ad(o)])].map(([i,a])=>`<button class="cip" data-o="${i}" aria-pressed="${secili===i}">${K(a)}</button>`).join('')}</div>
      <p id="kbilgi" role="status"></p><div class="sira"><button class="dg" id="kyaz" disabled>Yazdır</button>${bag('Optik formu doldur','optik/'+id,'iki')}</div>
      <details><summary>Yazıcın yoksa</summary><div><p>“Yazdır”a bas, yazıcı yerine <strong>PDF olarak kaydet</strong>’i seç. Dosyayı kırtasiyede ya da okulda bastırabilirsin.</p></div></details>
      <h2>Önizleme</h2></div><div class="kitapkap" role="img" aria-label="Basılacak sayfaların küçük görünümü"><div class="kitap" id="kitap"></div></div><div class="ekranda">${bag('Geri dön','tam/'+id,'iki')}</div>`);
    const ciz=()=>diz(x,ot.filter(o=>secili==='hepsi'||o.id===secili));
    $$('#kot .cip',ana).forEach(c=>c.onclick=()=>{secili=c.dataset.o;$$('#kot .cip',ana).forEach(z=>z.setAttribute('aria-pressed',z===c));ciz()});
    $('#kyaz').onclick=()=>{const b=document.title;document.title=`${x.ad}${secili==='hepsi'?'':', '+ot.find(o=>o.id===secili).ad.toLocaleLowerCase('tr')}`;const geri=()=>{document.title=b};addEventListener('afterprint',geri,{once:true});if(window.print)window.print();else{geri();$('#kbilgi').textContent='Bu tarayıcı yazdıramıyor. Sayfayı telefonun kendi tarayıcısında aç.'}};
    await ciz()};

  /* ---------- optik form ---------- */
  const dolu=c=>c.filter(v=>v!=null).length;
  // Taslak, dosyadaki soru sayısıyla tutmuyorsa baştan başlar.
  const taslak=x=>{const o=D().optik[x.id],b=S.optikKur(x,Y(),simdi());return o&&o.c.length===b.c.length&&o.c.every((c,i)=>c.length===b.c[i].length)?o:b};
  // Optik formu yarım kalan deneme, Deneme ekranında hatırlatılır.
  const optikKutu=l=>l.filter(Boolean).map(x=>{const n=D().optik[x.id]?.c.flat()||[];return dolu(n)?`<section class="kutu yigin"><h2>Optik formun yarım</h2><p>${K(x.ad)}: ${dolu(n)}/${n.length} cevap işli.</p>${bag('Forma dön','optik/'+x.id)}</section>`:''}).join('');
  let ders='';
  E.optik=async id=>{if(!acik(id))return git('denemeler');const x=await denemeAl(id),d=D(),yr=d.denemeYarim;
    if(yr?.tur==='tam'&&yr.kaynak===id)return koy(`<h1>Bu denemeyi ekranda çözüyorsun</h1><p>Önce onu bitir ya da bırak, sonra kâğıttaki cevaplarını işle.</p><div class="sira">${dg('Denemeye dön','dDon')}${bag('Denemeler','denemeler','iki')}</div>`);
    const f=taslak(x),bol=Y().oturum.flatMap((o,oi)=>{let b=0;return o.ders.map(([i,a])=>{const n=x.ders[i].length,z={i,a,o:oi,b,n};b+=n;return z})}),al=z=>f.c[z.o].slice(z.b,z.b+z.n);
    if(!bol.some(z=>z.i===ders))ders=bol[0].i;
    const ciz=odak=>{const z=bol.find(z=>z.i===ders),sira=bol.indexOf(z),son=sira===bol.length-1;
      koy(`<h1>Optik formu doldur</h1><p>${K(x.ad)}: kâğıttaki cevaplarını işle. Boş bıraktığını boş geç; yanlış dokunursan aynı harfe bir daha dokun.</p>${d.gorulen[id]?`<p class="ipucu">Bu denemeyi ${tarih(d.gorulen[id])} günü gördün. Sonucun “tekrar” diye yazılır.</p>`:''}
        <div class="cipler" id="oders">${bol.map(k=>`<button class="cip" data-d="${k.i}" aria-pressed="${k===z}">${K(u.DERS[k.i])} <b>${dolu(al(k))}/${k.n}</b></button>`).join('')}</div>
        <section class="optik ogir"><h2 id="obas" tabindex="-1">${K(z.a)}</h2>${Array.from({length:z.n},(_,k)=>`<div class="ogsatir" role="group" aria-label="${k+1}. soru"><b>${k+1}</b>${S.HARF.map((h,s)=>`<button data-s="${k}-${s}" aria-pressed="${f.c[z.o][z.b+k]===s}" aria-label="${k+1}. soru, ${h}">${h}</button>`).join('')}</div>`).join('')}</section>
        <p class="hata" id="uyari" role="alert"></p><div id="emin"></div><div class="sira">${sira?'<button class="dg iki" id="oonc">Önceki ders</button>':''}<button class="dg" id="ola">${son?'Sonucumu göster':`Sıradaki: ${K(u.DERS[bol[sira+1].i])}`}</button></div>${son?'':'<div class="arac"><button class="dg sade" id="obit">Bitirdim, sonucumu göster</button></div>'}`,{odak:!odak});
      if(odak){$('#obas').focus({preventScroll:true});$('#oders').scrollIntoView({block:'start'})}
      const gec=i=>()=>{ders=i;ciz(true)};
      $$('#oders .cip',ana).forEach(c=>c.onclick=gec(c.dataset.d));
      $$('.ogsatir button',ana).forEach(b=>b.onclick=()=>{const [k,s]=b.dataset.s.split('-').map(Number),c=f.c[z.o],i=z.b+k;c[i]=c[i]===s?null:s;f.t=simdi();d.optik[id]=f;yaz();$$('button',b.parentElement).forEach((e,j)=>e.setAttribute('aria-pressed',c[i]===j));$(`#oders [data-d="${z.i}"] b`).textContent=`${dolu(al(z))}/${z.n}`;$('#emin').innerHTML='';$('#uyari').textContent=''});
      if($('#oonc'))$('#oonc').onclick=gec(bol[sira-1]?.i);$('#ola').onclick=son?sor:gec(bol[sira+1].i);if($('#obit'))$('#obit').onclick=sor};
    // Bitirmeden önce boş kalan dersleri ve oturumu açıkça söyler: tek oturum çözen, öbürünü boş saydırmasın.
    function sor(){const hepsi=f.c.flat(),n=dolu(hepsi);if(!n){$('#uyari').textContent='Önce cevaplarını işle.';return}
      const bosOt=Y().oturum.filter((_,i)=>!dolu(f.c[i]));
      $('#emin').innerHTML=`<div class="kutu yigin"><p><strong>${n} dolu, ${hepsi.length-n} boş.</strong> ${bosOt.length?`${bosOt.map(o=>K(o.ad)).join(' ve ')} oturumda hiç cevap yok; şimdi bitirirsen o oturumun ${bosOt.reduce((a,o)=>a+o.ders.reduce((b,z)=>b+z[2],0),0)} sorusu boş sayılır. O oturumu sonra çözeceksen bekle, işlediklerin burada kalır.`:'Sonucu gördükten sonra cevaplarını değiştiremezsin.'}</p><div class="sira"><button class="dg ${bosOt.length?'iki':''}" id="evet">${bosOt.length?'Yine de bitir':'Evet, sonucu göster'}</button><button class="dg ${bosOt.length?'':'iki'}" id="hayir">${bosOt.length?'Sonra devam ederim':'Bir daha bakayım'}</button></div></div>`;
      $('#emin').scrollIntoView({block:'center'});$(bosOt.length?'#hayir':'#evet').focus();
      $('#hayir').onclick=()=>{if(bosOt.length)return git('denemeler');$('#emin').innerHTML='';$('#ola').focus()};
      $('#evet').onclick=async()=>{$('#evet').disabled=true;const y=S.optikTam(f,x,Y(),!!D().gorulen[id],simdi()),r=await u.denemeKaydet(y,()=>{delete D().optik[id]});if(r){ders='';soyle('Cevapların işlendi.');location.replace('#/sonuc/'+r.t)}}}
    ciz(false)};
  return {E,olay,optikKutu}}
