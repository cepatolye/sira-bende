// oynat-defter.html'in kodu.
import {KOK,GUN,tamam,uyu,W,D,$,$$,kayit,kur,bekle,bas,yazili,ac,tasma,doldur,dosyaVer,eskiKayit,eskiAyni,oynat} from './oynat-ortak.mjs?2';
const {fotoDepo}=await import(KOK+'js/foto.js'),depo=fotoDepo('sira-bende-foto-onizleme');
// Konum bilgisi taşıyan sahte bir telefon fotoğrafı: JPEG'in başına Exif bölümü eklenir.
async function sahteFoto(){const c=document.createElement('canvas');c.width=3000;c.height=2200;const x=c.getContext('2d');x.fillStyle='#fdfcf7';x.fillRect(0,0,3000,2200);x.fillStyle='#111';x.font='110px serif';['12. Kenarları 5√2 cm olan','karenin alanı kaçtır?','A) 25   B) 50   C) 100   D) 20'].forEach((s,i)=>x.fillText(s,300,500+i*260));
  const b=new Uint8Array(await (await new Promise(r=>c.toBlob(r,'image/jpeg',.9))).arrayBuffer()),m=new TextEncoder().encode('Exif\0\0GPS-GIZLI-KONUM'),e=new Uint8Array(m.length+4);e.set([255,225,0,m.length+2]);e.set(m,4);return new File([b.slice(0,2),e,b.slice(2)],'IMG_1.jpg',{type:'image/jpeg'})}
const metin=async b=>new TextDecoder('latin1').decode(await b.arrayBuffer());
oynat(async()=>{
  await depo.bosalt();const eski=eskiKayit(['sorum']);kur(eski);await ac('sorular');tasma('liste');tamam('boş defter açıldı',/Defterin boş/.test($('#ana').textContent));
  await bas(yazili('Soru ekle'));await bekle(()=>$('#f1'),'kaynak');const foto=await sahteFoto();tamam('deneme fotoğrafında konum bilgisi var',(await metin(foto)).includes('GPS-GIZLI'));dosyaVer('#f2',foto);
  await bekle(()=>$('.kirpcerceve'),'kırpma');tasma('kırpma');const k=$('.kose[data-k="2,3"]');for(let i=0;i<20;i++)k.dispatchEvent(new (W().KeyboardEvent)('keydown',{key:'ArrowUp',bubbles:true}));await bas('#kt');
  await bekle(()=>$('#ek'),'ayrıntı');tasma('ayrıntı');await bas('#ak');tamam('konu seçilmeden kaydedilmiyor',/Konuyu seç/.test($('#uyari').textContent));doldur('#ek','karekoklu');await bas('#eh [data-h="1"]');$('#en').value='Kökü nasıl çarpacağımı bulamadım';await bas('#ak');
  await bekle(()=>/^#\/sorum\//.test(W().location.hash)&&$('#fk img'),'soru sayfası');tasma('soru');const s=kayit().sorum[0],b=await depo.al(s.id),r=await createImageBitmap(b);
  tamam(`fotoğraf kaydedildi: ${r.width}×${r.height}, ${Math.round(b.size/1024)} KB`,Math.max(r.width,r.height)<=1400&&r.width/r.height>1.8&&b.type==='image/jpeg');tamam('konum bilgisi silindi',!/GPS|Exif/.test(await metin(b)));
  tamam('soruyu çözmediği açıkça yazıyor',/çözmez/.test($('#ana').textContent));await bas('#gh');await bekle(()=>$('canvas.onizle'),'paylaşım görseli');const kv=$('canvas.onizle');tamam(`paylaşılacak görsel hazır: ${kv.width}×${kv.height}`,kv.width===1080&&kv.height>700);tasma('görsel');
  await bas(yazili('Bu konudan 5 benzer'));await bekle(()=>$$('.numara button').length===5,'5 benzer soru');tamam('konudan 5 benzer soru açılıyor');

  const ileri=()=>{const x=kayit();x.sorum.forEach(z=>{if(z.sonra)z.sonra=Date.now()-1;z.sonOk=0});x.sinavYarim=null;kur(x)};
  ileri();await ac('bugun');tamam('günü gelen soru Bugün ekranında',/Soru defterim/.test($('#ana').textContent));
  await ac('sorular');await bas('[data-e=sorumBasla]');await bekle(()=>$('#ver')&&$('#fk img'),'tekrar');tasma('tekrar');tamam('not çözmeden önce görünmüyor',!/Notun:/.test($('#ana').textContent));await bas('.sik[data-i="1"]>button');await bas('#ver');await bekle(()=>$('.donut.iyi'),'doğru');
  tamam('doğru cevapta not açılıyor, 3 gün sonraya kuruluyor',/Notun:/.test($('#ana').textContent)&&kayit().sorum[0].ok===1&&Math.round((kayit().sorum[0].sonra-Date.now())/GUN)===3);await bas('#dev');await bekle(()=>!$('#ver'),'tekrar bitti');

  await ac('soruekle');await bas('#fy');await bekle(()=>$('#em'),'yazarak');$('#em').value='Aşağıdakilerden hangisi fiilimsidir?';doldur('#ek','uslu');await bas('#ak');await bekle(()=>kayit().sorum.length===2,'yazılı soru');ileri();
  await ac('sorular');await bas('[data-e=sorumBasla]');await bekle(()=>$('#ver'),'2. tekrar');for(let i=0;i<2;i++){await bas(()=>$('#bilme'));await bekle(()=>$('#dev'),'devam');if(!i){await bas('#dev');await bekle(()=>$('#ver'),'sıradaki')}}tamam('takılınan soru yarına dönüyor',kayit().sorum.every(x=>x.ok===0&&x.kez>0));

  // yedek: indirilen dosya yakalanır
  let dosya=null;const yakala=()=>{const u=W().URL,o=u.createObjectURL.bind(u);u.createObjectURL=z=>{dosya=z;return o(z)};W().HTMLAnchorElement.prototype.click=()=>{}};
  await ac('ayar',yakala);await bas('[data-e="yedek"]');await bekle(()=>dosya,'yedek');const y1=JSON.parse(await dosya.text());dosya=null;await bas('[data-e="yedek:foto"]');await bekle(()=>dosya,'fotoğraflı yedek');const y2=dosya,o2=JSON.parse(await y2.text());
  tamam(`iki yedek: fotoğrafsız ${Math.round(JSON.stringify(y1).length/1024)} KB, fotoğraflı ${Math.round(y2.size/1024)} KB`,!y1.foto&&Object.keys(o2.foto).length===1);
  const once=kayit().sorum;await bas('[data-e=sil1]');await bas('[data-e=sil2]');await bekle(()=>!localStorage.getItem('sira-bende-onizleme'),'silme');await bekle(async()=>!(await depo.anahtarlar()).length,'fotoğraf silme');tamam('her şeyi sil fotoğrafları da siliyor');
  kur(eskiKayit(['sorum']));await ac('ayar');dosyaVer('#yuk',new File([y2],'y.json',{type:'application/json'}));await bekle(()=>/Yedek yüklendi, 1 fotoğrafla/.test($('#yd').textContent),'geri yükleme');
  await ac('sorum/'+once[0].id);await bekle(()=>$('#fk img'),'geri gelen fotoğraf');tamam('yedekten soru, not ve fotoğraf geri geldi',JSON.stringify(kayit().sorum)===JSON.stringify(once));tamam('eski öğrenci kaydı yerinde',eskiAyni(kayit(),eski));

  // telefonda yer yok
  await ac('soruekle',()=>{W().IDBObjectStore.prototype.put=()=>{throw new (W().DOMException)('dolu','QuotaExceededError')}});dosyaVer('#f1',await sahteFoto());await bekle(()=>$('.kirpcerceve'),'kırpma');await bas('#kt');await bekle(()=>$('#ek'),'ayrıntı');doldur('#ek','uslu');await bas('#ak');await bekle(()=>/yer kalmadı/.test($('#uyari').textContent),'yer uyarısı');tamam('yer dolunca açık uyarı çıkıyor, yarım soru kalmıyor',kayit().sorum.length===2);

  await ac('soruyaz');const son=$$('#ek option').at(-1).value;doldur('#ek',son);doldur('#em','2 üzeri 5 kaça eşittir?');$$('[data-s]').forEach((e,i)=>e.value=['10','32','25','64'][i]);await bas(()=>$$('.harfdug')[1]);await bas('#ak');tamam('tuzağı yazılmayan kart kabul edilmiyor',/tuzağını/.test($('#uyari').textContent));$$('[data-t]').forEach((e,i)=>e.value='hata '+i);$('#em').dispatchEvent(new (W().Event)('input',{bubbles:true}));tasma('soru yaz');await bas('#ak');await bekle(()=>/^#\/sorum\//.test(W().location.hash)&&$('#gh'),'kart');await bas('#gh');await bekle(()=>$('canvas.onizle'),'kart görseli');tamam('kendi yazdığı soru kart oldu');

  let giden='';await ac('kalip/uslu');await ac('prova',()=>{W().navigator.share=async x=>{giden=x.text}});await bas(yazili('Başla'));await bas(()=>$$('[data-e^=hataBildir]')[0]);await bekle(()=>$('.hatakutu'),'hata kutusu');await bas(()=>$$('.hatakutu .cip')[1]);await bas('.hatakutu [data-e=geriPaylas]');await bekle(()=>giden,'paylaş');tamam('hata bildirimi paylaş menüsüne gitti: '+giden.replace(/\n/g,' | '),/Soru: [a-z-]+-/.test(giden)&&/İki şık da doğru/.test(giden));tasma('hata kutusu')});
