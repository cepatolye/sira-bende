// Soru defterim ekranları: liste, ekleme, soru sayfası, tekrar, kendi sorunu yazma. Kurallar sorum.js'dedir.
import * as Q from './sorum.js';
import * as F from './foto.js';
import {kartCiz,gorselDosya,gorselGonder,gonderYazi} from './kart.js';
const H=['A','B','C','D'];
export default function sorumEkran(u){
  const {$,$$,ana,K,M,koy,dg,bag,git,yaz,simdi,kon,DERS,dersler,tarih,soyle,indir}=u,D=u.D,E={},olay={};
  const depo=F.fotoDepo('sira-bende-foto'+(u.yonetici?'-yonetici':'')+(u.onizleme?'-onizleme':''));
  // Ekrandaki fotoğrafların adresleri; ekran değişince bırakılır.
  let adres=[];const birak=()=>{adres.forEach(a=>URL.revokeObjectURL(a));adres=[]};addEventListener('hashchange',birak);
  const fotoUrl=async id=>{const b=await depo.al(id).catch(()=>null);if(!b)return null;const a=URL.createObjectURL(b);adres.push(a);return a};
  const fotoKoy=async(el,id,kucuk)=>{const a=await fotoUrl(id);if(!el?.isConnected)return;el.innerHTML=a?`<img src="${a}" alt="${kucuk?'':'Eklediğin sorunun fotoğrafı'}">`:kucuk?'':'<p class="soluk">Fotoğrafı bu telefonda yok. Fotoğrafsız yedekten dönmüş olabilir.</p>'};
  const konuAd=s=>kon(s.konu)?.ad||DERS[s.ders]||'Soru';
  const durum=s=>{if(s.tur==='kendi')return 'Senin yazdığın soru';if(s.bitti)return `Çözdün, ${tarih(s.bitti)}`;const g=M.gunNo(s.sonra)-M.gunNo(simdi());return g<=0?'Bugün sırada':g===1?'Yarın yeniden gelecek':`${g} gün sonra yeniden gelecek`};
  const satir=s=>`<a class="konu sorusatir" href="#/sorum/${s.id}"><span class="kapak" ${s.tur==='foto'?`data-foto="${s.id}"`:''} aria-hidden="true">${s.tur==='foto'?'':s.tur==='kendi'?'?':'Aa'}</span><span><b>${K(konuAd(s))}</b><small>${s.metin?K(s.metin.slice(0,60))+(s.metin.length>60?'…':'')+'<br>':''}${durum(s)}</small></span><span aria-hidden="true">›</span></a>`;

  /* ---------- liste ---------- */
  E.sorular=()=>{const l=[...D().sorum].reverse(),v=Q.sorumVakti(D(),simdi()),acik=l.filter(s=>s.tur!=='kendi'&&!s.bitti),bit=l.filter(s=>s.bitti),kendi=l.filter(s=>s.tur==='kendi');
    koy(`<h1>Soru defterim</h1><p>Kitapta, okulda, denemede takıldığın soruyu buraya koy. 1, 3 ve 7 gün sonra önüne geri gelir; üçünde de çözersen kapanır.</p>
    <div class="sira">${bag('Soru ekle','soruekle')}${bag('Kendi sorunu yaz','soruyaz','iki')}</div>
    ${v.length?`<section class="kutu yigin"><h2>Bugün ${v.length} sorun sırada</h2><p>Önce kendin dene, notun sonra açılır.</p>${dg('Çözmeye başla','sorumBasla')}</section>`:''}
    ${acik.length?`<section><h2>Çözmeye çalıştıkların</h2>${acik.map(satir).join('')}</section>`:l.length?'':'<p class="kutu">Defterin boş. İlk sorunu ekle: fotoğrafını çek, konusunu seç, nerede takıldığını tek cümleyle yaz.</p>'}
    ${kendi.length?`<section><h2>Senin yazdıkların</h2>${kendi.map(satir).join('')}</section>`:''}
    ${bit.length?`<details><summary>Kapattıkların (${bit.length})</summary><div>${bit.map(satir).join('')}</div></details>`:''}
    <p class="soluk kucuk">Fotoğraflar yalnız bu telefonda durur, uygulamanın sorularına karışmaz.</p>`);
    $$('[data-foto]',ana).forEach(e=>fotoKoy(e,e.dataset.foto,1))};

  /* ---------- ekleme ---------- */
  let ek=null;
  const dersKonu=(x,liste)=>`<div class="yigin"><label id="dl">Ders</label><div class="cipler" id="ed" role="group" aria-labelledby="dl">${dersler().map(d=>`<button class="cip" data-d="${d}" aria-pressed="${x.ders===d}">${DERS[d]}</button>`).join('')}</div></div><div class="yigin"><label for="ek">Konu</label><select class="yazi" id="ek">${konuSecenek(x,liste)}</select></div>`;
  const konuSecenek=(x,liste)=>`<option value="">Konuyu seç</option>${liste.filter(k=>k.ders===x.ders).map(k=>`<option value="${k.id}" ${k.id===x.konu?'selected':''}>${K(k.ad)}</option>`).join('')}`;
  const dersBagla=(x,liste)=>{$$('#ed .cip',ana).forEach(c=>c.onclick=()=>{x.ders=c.dataset.d;x.konu='';$$('#ed .cip',ana).forEach(z=>z.setAttribute('aria-pressed',z===c));$('#ek').innerHTML=konuSecenek(x,liste)});$('#ek').onchange=e=>{x.konu=e.target.value;$('#uyari').textContent=''}};
  const dogruSec=(v,bos)=>`<div class="cipler harfsec" id="eh" role="group" aria-label="Doğru şık">${H.map((h,i)=>`<button class="cip" data-h="${i}" aria-pressed="${v===i}">${h}</button>`).join('')}${bos?`<button class="cip" data-h="" aria-pressed="${v==null}">Bilmiyorum</button>`:''}</div>`;
  const dogruBagla=x=>$$('#eh .cip',ana).forEach(c=>c.onclick=()=>{x.dogru=c.dataset.h===''?null:+c.dataset.h;$$('#eh .cip',ana).forEach(z=>z.setAttribute('aria-pressed',z===c));$('#uyari').textContent=''});
  const YUZ='Fotoğrafta kimsenin yüzü ya da adı olmasın. Yalnız soruyu al.';
  E.soruekle=()=>{ek={tur:'',ders:'matematik',konu:'',dogru:null,not:'',metin:'',sik:['','','',''],resim:null};kaynak()};
  function kaynak(m=''){koy(`<h1>Soru ekle</h1><p>${YUZ}</p>${m?`<p class="hata" role="alert">${m}</p>`:''}<div class="yigin"><label class="dg" tabindex="0">Fotoğrafını çek<input type="file" id="f1" accept="image/*" capture="environment" class="gizli"></label><label class="dg iki" tabindex="0">Galeriden seç<input type="file" id="f2" accept="image/*" class="gizli"></label><button class="dg iki" id="fy">Yazarak ekle</button></div>${bag('Vazgeç','sorular','sade')}`);
    for(const f of ['#f1','#f2'])$(f).onchange=async e=>{const d=e.target.files[0];if(!d)return;soyle('Fotoğraf açılıyor');try{ek.resim=await F.fotoAc(d);ek.tur='foto';kirpEkran()}catch{kaynak('Bu dosya fotoğraf olarak açılamadı. Başka bir fotoğraf dene.')}};
    $('#fy').onclick=()=>{ek.tur='yazi';ayrinti()}}
  function kirpEkran(){koy(`<h1>Yalnız soruyu bırak</h1><p>Köşelerden çekip sorunun çevresini kes. ${YUZ}</p><div id="kr"></div><div class="arac"><button class="dg sade" id="kd">Döndür</button><button class="dg sade" id="ks">Baştan</button></div><div class="sira altta"><button class="dg iki" id="kv" style="flex:0 1 auto">Geri</button><button class="dg" id="kt">Tamam</button></div>`);
    let ham=ek.resim,k=F.kirpici($('#kr'),ham);$('#kd').onclick=()=>{ham=F.dondur(ham);k=F.kirpici($('#kr'),ham)};$('#ks').onclick=()=>k.sifirla();$('#kv').onclick=()=>kaynak();
    $('#kt').onclick=()=>{ek.kesik=F.kirp(ham,k.kare());ek.resim=ham;ayrinti()}}
  function ayrinti(){const f=ek.tur==='foto';koy(`<h1>${f?'Bu soru hangi konudan?':'Soruyu yaz'}</h1>${f?'<div class="sekil fotokutu" id="on"></div>':`<div class="yigin"><label for="em">Soru</label><textarea class="yazi" id="em" rows="4" maxlength="2000" placeholder="Soruyu olduğu gibi yaz">${K(ek.metin)}</textarea></div><details ${ek.sik.some(Boolean)?'open':''}><summary>Şıklarını da yaz (istersen)</summary><div>${H.map((h,i)=>`<label class="siksatir"><b>${h}</b><input class="yazi" data-s="${i}" maxlength="300" value="${K(ek.sik[i])}"></label>`).join('')}</div></details>`}
    ${dersKonu(ek,u.konular())}<div class="yigin"><h3>Doğru şık</h3>${dogruSec(ek.dogru,1)}</div>
    <div class="yigin"><label for="en">Nerede takıldın?</label><textarea class="yazi" id="en" rows="2" maxlength="600" placeholder="Örneğin: Kök içindeki sayıyı nasıl ayıracağımı bulamadım">${K(ek.not)}</textarea></div><p class="hata" id="uyari" role="alert"></p>
    <div class="sira altta"><button class="dg iki" id="ag" style="flex:0 1 auto">Geri</button><button class="dg" id="ak">Deftere koy</button></div>`);
    if(f){const c=ek.kesik;c.className='';c.setAttribute('role','img');c.setAttribute('aria-label','Eklediğin soru');$('#on').append(c)}
    dersBagla(ek,u.konular());dogruBagla(ek);const topla=()=>{ek.not=$('#en').value;if(!f){ek.metin=$('#em').value;ek.sik=$$('[data-s]',ana).map(i=>i.value)}};
    $('#ag').onclick=()=>{topla();f?kirpEkran():kaynak()};
    $('#ak').onclick=async e=>{topla();const y=t=>{$('#uyari').textContent=t;$('#uyari').scrollIntoView({block:'center'})};if(!f&&ek.metin.trim().length<5)return y('Önce soruyu yaz.');if(!f&&ek.sik.some(s=>s.trim())&&!ek.sik.every(s=>s.trim()))return y('Şıkların dördünü de yaz ya da hepsini boş bırak.');if(!ek.konu)return y('Konuyu seç ki doğru dersi önerebilelim.');
      e.target.disabled=true;let s=null;try{s=Q.sorumEkle(D(),ek,simdi());if(f){await depo.koy(s.id,await F.jpeg(ek.kesik));navigator.storage?.persist?.().catch(()=>{})}}
      catch(h){if(s)Q.sorumSil(D(),s.id);e.target.disabled=false;return y(F.doluMu(h)?'Telefonda yer kalmadı, fotoğraf kaydedilemedi. Defterinden eski fotoğrafları sil ya da telefonda yer aç, sonra yeniden dene.':'Fotoğraf kaydedilemedi. Gizli sekmedeysen normal sekmede aç ve yeniden dene.')}
      yaz();if(u.kayitsiz()){Q.sorumSil(D(),s.id);depo.sil(s.id).catch(()=>{});e.target.disabled=false;return y('Telefon kayda izin vermedi, soru eklenmedi. Yer açıp yeniden dene.')}
      ek=null;soyle('Deftere kondu');git('sorum/'+s.id+'/yeni')}}

  /* ---------- soru sayfası ---------- */
  const sikGoster=(s,acik)=>s.sik?`<ol class="duzsik">${s.sik.map((x,i)=>`<li class="${acik&&i===s.dogru?'dogru':''}"><b>${H[i]}</b><span>${K(x)}${acik&&s.tuzak&&i!==s.dogru&&s.tuzak[i]?`<small>Tuzağı: ${K(s.tuzak[i])}</small>`:''}</span></li>`).join('')}</ol>`:'';
  const govde=s=>`${s.tur==='foto'?'<div class="sekil fotokutu" id="fk"><p class="soluk">Açılıyor…</p></div>':''}${s.metin?`<p class="kutu sorumetin">${K(s.metin)}</p>`:''}`;
  const buyut=()=>{const k=$('#fk');if(k)k.onclick=()=>k.classList.toggle('buyuk')};
  const yolGoster=s=>{const z=kon(s.konu);if(!z)return '';return `<section class="yigin"><h2>Yol göster</h2><p>Uygulama bu soruyu <strong>çözmez</strong>; çözmene yarayacak yeri gösterir. Konusu: <strong>${K(z.ad)}</strong>.</p><div class="yigin">${u.dersListe()[z.id]?bag('Dersini izle','izle/'+z.id,'iki'):''}${z.anlat?dg('Konuyu baştan anlat',`anlat:${z.id}`,'iki'):bag('Konuya bak','konu/'+z.id,'iki')}${bag('Soruyu tanı kartları','kalip/'+z.id,'iki')}${dg('Bu konudan 5 benzer soru',`benzer:${z.id}`,'iki')}</div></section>`};
  E.sorum=async(id,ek2)=>{const s=Q.sorumBul(D(),id);if(!s)return git('sorular');const kendi=s.tur==='kendi';
    koy(`<h1>${K(konuAd(s))}</h1><p class="soluk">${ek2==='yeni'?'<strong>Deftere kondu.</strong> ':''}${durum(s)}.</p>${govde(s)}${sikGoster(s,kendi)}
    ${kendi?'':`<details ${s.not||s.dogru!=null?'':'open'}><summary>Notun ve doğru şık</summary><div><label for="en">Nerede takıldın?</label><textarea class="yazi" id="en" rows="2" maxlength="600">${K(s.not)}</textarea><h3>Doğru şık</h3>${dogruSec(s.dogru,1)}<p class="soluk">Cevabı sonra öğrenirsen buraya yaz; tekrarında önce sen çözersin, sonra bu açılır.</p><p id="uyari" role="status"></p></div></details>`}
    ${kendi?'':yolGoster(s)}
    <section class="yigin"><h2>${kendi?'Arkadaşına sor':'Birine sor'}</h2><p>${kendi?'Sorun tek görsel olur. Arkadaşın çözsün, sonra cevabını gönder.':'Soru ve notun tek görsel olur; öğretmenine ya da bir büyüğüne gönderirsin.'} Sen göndermeden kimseye gitmez.</p>
    ${kendi?'<div class="cipler"><button class="cip" id="gc" aria-pressed="false">Cevabı ve tuzakları da yaz</button></div>':s.not?'<div class="cipler"><button class="cip" id="gn" aria-pressed="true">Notumu da ekle</button></div>':''}<button class="dg" id="gh">Görseli hazırla</button><div id="go" class="yigin"></div></section>
    <div class="sira">${bag('Soru defterime dön','sorular','iki')}</div><div class="arac" id="sk">${dg('Bu soruyu sil','sorumSil:'+s.id,'sade sil')}</div>`);
    if(s.tur==='foto')fotoKoy($('#fk'),s.id).then(buyut);
    if(!kendi){const x={dogru:s.dogru};dogruBagla(x);const kay=()=>{Q.sorumDegis(D(),s.id,{not:$('#en').value,dogru:x.dogru});yaz();$('#uyari').textContent='Kaydettik.'};$('#en').onchange=kay;$$('#eh .cip',ana).forEach(c=>c.addEventListener('click',kay))}
    for(const b of ['#gc','#gn'])if($(b))$(b).onclick=()=>{$(b).setAttribute('aria-pressed',$(b).getAttribute('aria-pressed')!=='true');$('#go').innerHTML='';$('#gh').hidden=false};
    $('#gh').onclick=async()=>{const bs=b=>$(b)?.getAttribute('aria-pressed')==='true',x=Q.sorumBul(D(),s.id),p=[{tur:'baslik',metin:kendi?'Bunu çözebilir misin?':'Bu soruda takıldım',boy:52},{tur:'duz',metin:`${DERS[x.ders]}: ${konuAd(x)}`,renk:'#56637F',boy:34}],c=bs('#gc');
      if(x.tur==='foto'){const b=await depo.al(x.id).catch(()=>null);if(!b)return $('#go').innerHTML='<p class="hata">Fotoğraf bu telefonda yok.</p>';p.push({tur:'resim',resim:await F.fotoAc(b,1400)})}
      if(x.metin)p.push({tur:kendi?'kalin':'duz',metin:x.metin,boy:40},{tur:'bosluk',boy:10});if(x.sik)x.sik.forEach((m,i)=>p.push({tur:'sik',harf:H[i],metin:m,dogru:c&&i===x.dogru,alt:c&&i!==x.dogru&&x.tuzak?.[i]?'Tuzağı: '+x.tuzak[i]:''}));
      if(bs('#gn')&&x.not)p.push({tur:'bosluk',boy:12},{tur:'kutu',baslik:'Nerede takıldım',metin:x.not,el:1});
      const t=await kartCiz(p),f=await gorselDosya(t,kendi?'sorum':'takildigim-soru');t.className='onizle';t.setAttribute('role','img');t.setAttribute('aria-label','Gönderilecek görselin önizlemesi');$('#go').innerHTML='<h3>Gidecek görsel</h3>';$('#go').append(t);$('#go').insertAdjacentHTML('beforeend','<button class="dg" id="gg">Gönder</button><p id="gs" role="status" class="soluk"></p>');$('#gh').hidden=true;$('#go').scrollIntoView({block:'start'});$('#gg').onclick=async()=>{$('#gs').textContent=gonderYazi[await gorselGonder(f,indir)]}}};

  /* ---------- tekrar ---------- */
  function sorumYap(is){const l=Q.sorumVakti(D(),simdi()).slice(0,is.adet).map(s=>s.id);let ok=0;
    const bir=i=>{const s=Q.sorumBul(D(),l[i]);if(i>=l.length||!s)return u.isBitti(is,`<p class="el">${ok?`Kendi eklediğin ${ok} soruyu bugün çözdün.`:'Bu sorular yarın yeniden gelecek.'}</p>`);let c=null,kilit=false;
      koy(`<p class="soluk">${K(DERS[s.ders]||'')}: ${K(konuAd(s))}</p><h1>Bunu şimdi çözebilir misin?</h1>${govde(s)}<div class="siklar">${s.sik||s.dogru!=null||s.tur==='foto'?(s.sik||H.map(()=>'')).map((x,j)=>`<div class="sik" data-i="${j}"><button aria-pressed="false"><b>${H[j]}</b>${x?` &nbsp;${K(x)}`:''}</button></div>`).join(''):''}</div><p class="hata" id="uyari" role="alert"></p><div class="arac"><button class="dg sade" id="kr">Karalama kâğıdı</button></div><div id="karala"></div><div id="geri" class="yigin"></div><div class="sira altta" id="son"><button class="dg" id="ver">Kontrol et</button><button class="dg iki" id="bilme" style="flex:0 1 auto">Yine takıldım</button></div>`,{ders:true,ust:u.ustDers('Soru defterim',i/l.length,`${i+1}/${l.length}`)});
      if(s.tur==='foto')fotoKoy($('#fk'),s.id).then(buyut);u.aracBagla({kok:''});if(!s.sik&&s.tur==='foto')$('.siklar').classList.add('harfsik');
      $$('.sik',ana).forEach(z=>$('button',z).onclick=()=>{if(kilit)return;c=+z.dataset.i;$$('.sik',ana).forEach(y=>{y.classList.toggle('sec',y===z);$('button',y).setAttribute('aria-pressed',y===z)});$('#uyari').textContent=''});
      const sonuc=d=>{Q.sorumTekrar(D(),s.id,d,simdi());M.islendi(D(),simdi(),0,1);yaz();if(d)ok++;const z=Q.sorumBul(D(),s.id);soyle(d?'Doğru':'Bu sefer olmadı');$('#son').innerHTML='<button class="dg" id="dev">Devam</button>';$('#dev').onclick=()=>bir(i+1);return z};
      const not=s.not?`<p class="ipucu"><strong>Notun:</strong> ${K(s.not)}</p>`:'',sonra=(d,z)=>d?z.bitti?'<p>Üç tekrarda da çözdün. Bu soru kapandı.</p>':`<p>${tarih(z.sonra)} günü bir kez daha gelecek.</p>`:`<p>Yarın yeniden gelir. ${kon(s.konu)?`O zamana kadar “${K(konuAd(s))}” konusuna bak ya da soruyu birine gönder.`:''}</p>`;
      const bak=bil=>{if(kilit)return;if(!bil&&c==null&&$('.sik',ana)){$('#uyari').textContent='Önce bir şık seç.';return}kilit=true;$('#uyari').textContent='';const g=$('#geri');
        if(bil||s.dogru!=null){const d=!bil&&c===s.dogru,z=sonuc(d);if(s.dogru!=null){$(`.sik[data-i="${s.dogru}"]`)?.classList.add('dogru');if(!d&&!bil)$(`.sik[data-i="${c}"]`)?.classList.add('yanlis')}g.innerHTML=`<div class="donut ${d?'iyi':'olmadi'}"><h2>${d?'Doğru. Bir zamanlar burada takılmıştın.':'Bu sefer olmadı'}</h2>${s.dogru!=null&&!d?`<p>Doğru şık: <strong>${H[s.dogru]}</strong></p>`:''}${sonra(d,z)}</div>${not}`}
        else{g.innerHTML=`${not}<div class="kutu yigin"><h2>Çözebildin mi?</h2><p>Bu sorunun cevabını yazmamıştın, o yüzden sana soruyoruz.</p><div class="sira"><button class="dg" id="ce">Evet, çözdüm</button><button class="dg iki" id="ch">Henüz değil</button></div></div>`;$('#son').innerHTML='';const x=d=>{const z=sonuc(d);g.innerHTML=`${not}<div class="donut ${d?'iyi':'olmadi'}">${sonra(d,z)}</div>`};$('#ce').onclick=()=>x(true);$('#ch').onclick=()=>x(false)}
        g.scrollIntoView({block:'nearest'})};$('#ver').onclick=()=>bak(false);$('#bilme').onclick=()=>bak(true)};bir(0)}

  /* ---------- kendi sorunu yaz ---------- */
  let kd=null;
  E.soruyaz=()=>{const biten=u.konular().filter(k=>u.yonetici||D().konu[k.id]&&D().konu[k.id].asama!=='calis');if(!biten.length)return koy(`<h1>Kendi sorunu yaz</h1><p>Bir konuyu bitirince o konudan kendi sorunu yazarsın. Soru yazabilen, konuyu anlamıştır.</p>${bag('Konulara bak','konular')}${bag('Soru defterime dön','sorular','iki')}`);
    kd??={tur:'kendi',ders:biten[0].ders,konu:'',metin:'',sik:['','','',''],dogru:null,tuzak:['','','','']};const x=kd;
    koy(`<h1>Kendi sorunu yaz</h1><p>Bitirdiğin bir konudan soru kur. Yanlış şıkları gelişigüzel yazma: her biri, bir öğrencinin düşebileceği hata olsun.</p>
    <div class="yigin"><label for="ek">Konu</label><select class="yazi" id="ek"><option value="">Bitirdiğin konulardan seç</option>${biten.map(k=>`<option value="${k.id}" ${k.id===x.konu?'selected':''}>${DERS[k.ders]}: ${K(k.ad)}</option>`).join('')}</select></div>
    <div class="yigin"><label for="em">Sorun</label><textarea class="yazi" id="em" rows="4" maxlength="2000">${K(x.metin)}</textarea></div>
    <section class="yigin"><h2>Şıklar</h2><p>Doğru olanın harfine dokun. Öbür üçünün altına tuzağını yaz.</p>${H.map((h,i)=>`<div class="kendisik ${x.dogru===i?'dogru':''}" data-i="${i}"><button class="harfdug" aria-pressed="${x.dogru===i}" aria-label="${h} doğru şık olsun">${h}</button><div class="yigin"><input class="yazi" data-s aria-label="${h} şıkkı" placeholder="${h} şıkkı" maxlength="300" value="${K(x.sik[i])}"><input class="yazi" data-t aria-label="${h} şıkkının tuzağı" placeholder="Tuzağı: bunu seçen ne düşünür?" maxlength="200" value="${K(x.tuzak[i])}" ${x.dogru===i?'hidden':''}></div></div>`).join('')}</section>
    <div id="uyari" role="alert"></div><div class="sira"><button class="dg" id="ak">Kartımı yap</button>${bag('Vazgeç','sorular','iki')}</div>`);
    ana.oninput=()=>{x.metin=$('#em').value;x.sik=$$('[data-s]',ana).map(i=>i.value);x.tuzak=$$('[data-t]',ana).map(i=>i.value);$('#uyari').innerHTML=''};$('#ek').onchange=e=>{x.konu=e.target.value;x.ders=kon(x.konu)?.ders||x.ders};
    $$('.harfdug',ana).forEach((b,i)=>b.onclick=()=>{x.dogru=i;$$('.kendisik',ana).forEach((k,j)=>{k.classList.toggle('dogru',j===i);$('.harfdug',k).setAttribute('aria-pressed',j===i);$('[data-t]',k).hidden=j===i})});
    $('#ak').onclick=()=>{const e=[...(x.konu?[]:['Konuyu seç.']),...Q.kendiEksik(x)];if(e.length){$('#uyari').innerHTML=`<div class="donut olmadi"><ul class="duz">${e.map(m=>`<li>${m}</li>`).join('')}</ul></div>`;$('#uyari').scrollIntoView({block:'center'});return}
      const s=Q.sorumEkle(D(),x,simdi());kd=null;yaz();git('sorum/'+s.id+'/yeni')}};

  Object.assign(olay,{
    sorumBasla(){const n=Math.min(5,Q.sorumVakti(D(),simdi()).length);if(n)u.baslat({tur:'sorum',adet:n,dk:n*2})},
    sorumSil(id){$('#sk').innerHTML=`<p>Bu soru ve fotoğrafı telefondan silinir.</p><div class="sira">${dg('Vazgeç','sorumKal:'+id)}${dg('Evet, sil','sorumSil2:'+id,'iki sil')}</div>`},sorumKal(id){$('#sk').innerHTML=dg('Bu soruyu sil','sorumSil:'+id,'sade sil')},
    async sorumSil2(id){Q.sorumSil(D(),id);yaz();await depo.sil(id).catch(()=>{});git('sorular')},
    benzer(k){u.provaBasla(kon(k).ders,k,null,5)}});
  /* ---------- yedek için ---------- */
  async function fotolar(){const o={};for(const s of D().sorum)if(s.tur==='foto'){const b=await depo.al(s.id).catch(()=>null);if(b)o[s.id]=await F.veriUrl(b)}return o}
  async function fotoYukle(o){let kalan=0;for(const [id,v] of Object.entries(o))try{await depo.koy(id,F.veriBlob(v))}catch(e){kalan++;if(F.doluMu(e)){kalan=-1;break}}return kalan}
  return {E,olay,sorumYap,depo,fotolar,fotoYukle}}
