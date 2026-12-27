// Bugün ekranı: öğrenci açınca ne yapacağını bir bakışta görür, tek dokunuşla başlar. Kurallar motor.js, hedef.js ve ek.js'dedir; burada yalnız çizim var.
import * as M from './motor.js';
import * as Z from './hedef.js';
import * as X from './ek.js';

export default function bugunEkran(u){
  const {K,koy,dg,liste,simge,simdi,DERS,ond,isAd,isDz,kon,anah,yarimIs,konular,odakSatir,yarimDeneme}=u,D=u.D;
  const adimAd=i=>M.ADIMLAR[M.adimNo(i.adim)].ad.replace(/^\d\. basamak: /,'');
  const sirala=l=>l.map((x,i)=>i?x.toLocaleLowerCase('tr'):x).join(', ');
  // Aynı konunun art arda gelen adımları tek iştir.
  const grupla=p=>{const g=[];for(const i of p){const s=g.at(-1);if(s&&i.tur==='adim'&&s.i.tur==='adim'&&s.i.konu===i.konu){s.l.push(i);s.dk+=i.dk}else g.push({i,l:[i],dk:i.dk})}return g};
  const isAlt=x=>{const i=x.i,a=i.tur==='adim'?x.l.length>1?sirala(x.l.map(adimAd))+'.':`${adimAd(i)}. ${M.ADIMLAR[M.adimNo(i.adim)].alt}.`:i.tur==='kanit'?'Aklında kalmış mı? 5 yeni soru.':i.tur==='sinav'?'Süreli, ipucu yok.':isAd(i)[1].replace(/([^.?!])$/,'$1.');return [a,i.neden].filter(Boolean).join(' ')};
  const isSim=i=>isDz(i)||(i.tur==='sorum'?'foto':'tuzak'),isRenk=i=>isDz(i)||'tekrar';
  const isAdi=i=>i.konu?kon(i.konu).ad:isAd(i)[0];
  const veri=()=>{const d=D(),t=simdi(),g=d.gunler[M.gunAd(t)]?.dk||0,kalan=M.sureDk(d)-g,bitti=g>0&&kalan<2,yr=yarimIs();
    const p=bitti?[]:M.plan({...d,yazili:false,dakika:Math.max(5,kalan)},konular(),t);
    if(yr){const e=p.findIndex(x=>anah(x)===anah(yr));if(e>=0)p.splice(e,1);p.unshift({...yr})}
    const s=new Date(t),dk=s.getHours()*60+s.getMinutes(),l=grupla(p);
    return {d,t,g,yr,l,bitti:bitti&&!yr,gec:dk>=1290||dk<300,sn:Z.acikSinav(d),tur:d.sinavYarim,yd:yarimDeneme(),h:M.haftaGunleri(d,t),son:X.sonDeneme(d),ger:d.hedef.puan?Z.gerekenNet(d.hedef.puan).toplam:0,art:X.degisim(d),kl:Z.kalanGun(d,t)}};
  /* ---------- parçalar ---------- */
  // Merdiven: konunun dokuz adımı. Dolu olanlar bitti, sarı olan sırada, çerçeveliler bugünün kalanı.
  const merdiven=x=>{if(!x.i.konu||!['adim','anlat'].includes(x.i.tur))return '';const k=D().konu[x.i.konu],ad=x.i.tur==='adim'?M.adimNo(x.i.adim):k?.adim||0,n=x.i.tur==='adim'?x.l.length:1;
    return `<div class="merdiven" role="img" aria-label="${M.ADIMLAR.length} adımdan ${ad} tanesi bitti">${ad?`<b>${M.ADIMLAR.length} adımdan ${ad} tanesi bitti</b>`:`<b>${M.ADIMLAR.length} adımda biter</b>`}${M.ADIMLAR.map((_,j)=>`<i class="${j<ad?'ol':j===ad?'bu':j<ad+n?'gun':''}" style="--n:${j}">${j===ad?j+1:''}</i>`).join('')}</div>`};
  // Soru sayısı belli işlerde her soru bir kart: numarası ve dört şıkkı.
  const kartlar=x=>{const n={tuzak:x.i.adet,sorum:x.i.adet,kanit:5}[x.i.tur];return n?`<div class="sorukart" aria-hidden="true">${Array.from({length:n},(_,j)=>`<i>${j+1}<span>${'<u></u>'.repeat(4)}</span></i>`).join('')}</div>`:''};
  const boy=s=>s.length>26?'uzun':s.length>19?'orta':'';
  const satirIs=(x,n)=>`<button class="mr" data-e="isBasla:${n}" data-dz="${isRenk(x.i)}"><span class="ms">${simge(isSim(x.i))}</span><span class="mt"><b>${K(isAdi(x.i))}</b><small>${K(isAlt(x))}</small></span><span class="msag"><b>${x.dk}</b> dk</span></button>`;
  const uyari=v=>liste(v.sn.length&&{h:'hedef',s:'sinav',dz:'tekrar',ad:`${DERS[v.sn[0].ders]} sınavını geç`,alt:`${v.sn[0].gecmis.at(-1).n} soruda ${v.sn[0].gecmis.at(-1).d} yaptın, ${v.sn[0].gecer} lazım. Geçene kadar yeni konu açılmaz.${v.sn.length>1?' Bir sınav daha bekliyor.':''}`},X.buHaftaDeneme(v.d,v.t)&&{h:'denemeler',s:'denemeler',ad:'Bu hafta bir tam deneme çöz',alt:'Son haftalar: haftada bir deneme'});
  const yarimTur=v=>v.tur?`<section class="kutu yigin"><h2>Yarım turun duruyor</h2><p>${v.tur.ders==='karisik'?'Karışık':DERS[v.tur.ders]}: ${v.tur.c.filter(x=>x!=null&&x!=='').length}/${v.tur.q.length} cevaplı.</p><div class="sira">${dg('Tura dön','sinavDon','kucuk')}${dg('Bırak','sinavSil','iki kucuk')}</div></section>`:'';
  const GK=['Pt','Sa','Ça','Pe','Cu','Ct','Pz'];
  const gunSay=v=>v.h.filter(x=>x.is).length;
  const hafta=v=>`<div class="gunler">${v.h.map((x,i)=>`<div class="${x.is?'is':''} ${x.ad===M.gunAd(v.t)?'bu':''} ${x.t>v.t&&x.ad!==M.gunAd(v.t)?'son':''}"><i>${x.is?'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.500l4.500 4.500L19 7.500"/></svg>':''}</i><span>${GK[i]}</span>${x.is?'<span class="gizli"> çalışıldı</span>':''}</div>`).join('')}</div>`;
  const olcek=(n,h)=>`<div class="olcek" role="img" aria-label="${ond(n)} net${h?`, hedef ${h} net`:''}, 90 soru üzerinden"><p style="--x:${Math.max(4,Math.min(96,n/.9))}%"><b>${ond(n)}</b></p><div><i style="width:${Math.max(2,Math.min(100,n/.9))}%"></i>${h?`<u style="left:${Math.min(100,h/.9)}%"></u>`:''}</div>${h?`<p class="alt" style="--x:${Math.min(96,h/.9)}%"><span>hedef ${h}</span></p>`:''}</div>`;
  const netCumle=v=>{const p=v.d.hedef.puan;return !v.son?p?`Hedefin ${p} puan`:'Hedefini seç':!p?`Son denemen ${ond(v.son.net)} net`:v.son.net>=v.ger?`${p} puanlık nete ulaştın`:`${p} puana ${ond(Math.round((v.ger-v.son.net)*10)/10)} net kaldı`};
  const netAlt=v=>v.art?v.art.metin:v.son?'':v.d.hedef.puan?'Bir deneme çöz ya da sonucunu gir, nerede olduğunu burada göstereyim.':'Kaç net gerektiğini ve günde ne kadar çalışacağını söyleyeyim.';
  const not=v=>v.d.neden?`<figure class="notum"><blockquote class="el">${K(v.d.neden)}</blockquote><figcaption>Kendine yazdığın not</figcaption></figure>`:'';
  const paylasSatir={e:'uygPaylas',s:'paylas',ad:'Uygulamayı paylaş',alt:'Bağlantıyı bir arkadaşına gönder'};
  const gecNot=v=>v.gec&&v.l.length?'<p class="gecnot">Geç oldu. Bugün kapatıp yarın dinlenmiş kafayla başlamak da iyi bir karar.</p>':'';
  const adSira=v=>v.d.ad?`${K(v.d.ad)}, sıra sende`:'Sıra sende';
  /* ---------- sayfa ---------- */
  // Sahne: günün tek büyük işi, dersinin renginde. Yarım deneme varsa onun, iş bittiyse günün kapanışının yeri burasıdır.
  const sahne=v=>{const b=(renk,bas,baslik,alt,orta,dug)=>`<section class="sahne anakart" data-dz="${renk}"><h1>${bas}</h1><div class="yigin"><h2 class="${boy(baslik)}">${K(baslik)}</h2>${alt?`<p>${alt}</p>`:''}</div>${orta}${dug}</section>`;
    if(v.yd)return b('sinav',adSira(v),`${v.yd.ad} ${v.yd.hal}`,v.yd.m,'',dg(v.yd.dugme,'dDon','tam bas'));
    if(v.bitti)return b('bitti',v.d.ad?`Eline sağlık, ${K(v.d.ad)}`:'Eline sağlık','Bugünlük tamam',`${v.g} dakika çalıştın. Yarın kaldığın yerden.`,'',dg('Biraz daha çalışayım','fazla','iki tam'));
    if(!v.l.length)return b('bitti',adSira(v),'Bekleyen iş yok','Bir konu seçebilir ya da karışık soru çözebilirsin.','','<a class="dg tam bas" href="#/konular">Konulara bak</a>');
    const x=v.l[0];return b(isRenk(x.i),adSira(v),isAdi(x.i),K(isAlt(x)),merdiven(x)||kartlar(x),dg(`<span>${v.yr?'Devam et':'Başla'}</span><small>${x.dk} dk</small>`,'basla','tam bas'))};
  const sayfa=v=>{const l=v.yd?v.l:v.l.slice(1),b=v.yd?0:1,d=l.reduce((a,x)=>a+x.dk,0);return `<div class="gunluk">${sahne(v)}${gecNot(v)}
    ${l.length?`<section class="yigin"><h2 class="baslik">${v.yd?'Bugünün işi':'Sonra'}<span>${d} dk</span></h2><div class="liste">${l.map((x,i)=>satirIs(x,i+b)).join('')}</div></section>`:''}
    ${uyari(v)}${yarimTur(v)}
    <section class="kutu yigin"><h2>${netCumle(v)}</h2>${v.son?olcek(v.son.net,v.ger):''}${netAlt(v)?`<p>${netAlt(v)}</p>`:''}<a class="altbag" href="#/hedef"><span>${v.d.hedef.puan?'Hedefime bak':'Hedef puanımı seç'}</span>${v.kl!=null?`<small>${Z.sinavi(v.d).ad}’ye ${v.kl} gün</small>`:''}${simge('ileri','ok')}</a></section>
    <section class="kutu yigin"><h2>${gunSay(v)?`Bu hafta ${gunSay(v)} gün çalıştın`:'Bu hafta'}</h2>${hafta(v)}</section>
    ${liste(u.havuzSatir(),odakSatir(),paylasSatir)}${not(v)}<p id="kopya" role="status" class="soluk"></p></div>`};
  const E={bugun(){if(!D().basla)return u.hos();koy(sayfa(veri()))}};
  const olay={isBasla(n){const x=veri().l[+n];x&&u.baslat({...x.i})}};
  return {E,olay}}
