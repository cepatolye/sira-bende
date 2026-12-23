# Bütün soru, hap, kâğıt ve görselleri 320 px genişlikte basar; taşma ve işlenmemiş işaret arar.
import threading,http.server,functools,os
from playwright.sync_api import sync_playwright
kok=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class S(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(S,directory=kok));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');p=b.new_page(viewport={'width':320,'height':640});p.route('**/js/app.js',lambda r:r.fulfill(body='',content_type='text/javascript'));p.goto(f'http://localhost:{srv.server_port}/')
    r=p.evaluate("""async()=>{const {bicim:B}=await import('./js/bicim.js');const l=await(await fetch('icerik/konular.json')).json();const a=document.querySelector('#ana'),h=[];let n=0;await document.fonts.load('16px Kalem');await document.fonts.load('16px Atkinson');
     const dene=(ad,x)=>{a.innerHTML=x;n++;const w=302.5;for(const e of a.querySelectorAll('*')){if(e.closest('svg'))continue;const r=e.getBoundingClientRect();if(r.right>w+1&&r.width&&!e.classList.contains('gizli')){h.push(ad+' taşma '+Math.round(r.right-w)+' '+e.className+' '+e.textContent.slice(0,50));break}}if(/\\*\\*|==|__|\\^\\{|√\\{|\\{\\{|\\}\\}/.test(a.innerText))h.push(ad+' işlenmemiş: '+a.innerText.match(/.{0,20}(\\*\\*|==|__|\\^\\{|√\\{|\\{\\{|\\}\\}).{0,20}/)[0]);
      for(const s of a.querySelectorAll('svg')){const v=s.getBoundingClientRect();for(const t of s.querySelectorAll('text')){const r=t.getBoundingClientRect();if(r.left<v.left-4||r.right>v.right+4||r.bottom>v.bottom+4||r.top<v.top-4){h.push(ad+' şekil yazısı dışarıda: '+t.textContent);break}}}};
     for(const g of Object.values(l))for(const [id] of g){const k=await(await fetch('icerik/'+id+'.json')).json();try{const hv=await(await fetch('icerik/havuz-'+id+'.json')).json();k.sorular=[...k.sorular,...hv.sorular]}catch{};
      for(const q of k.sorular)dene(q.id,(q.metin?`<div class="metin"><p>${B(q.metin)}</p></div>`:'')+(q.sekil?`<div class="sekil">${q.sekil}</div>`:'')+`<h1 class="kokcumle">${B(q.kok)}</h1>`+(q.sik||[]).map((s,i)=>`<div class="sik"><button>${q.sikSekil?q.sikSekil[i]:B(s)}</button><button class="ele">Ele</button></div>`).join('')+`<div class="kagit">${q.cozum.map(c=>`<span class="satir">${B(c)}</span>`).join('')}</div>`+(q.tuzak||[]).concat(q.ipucu).map(t=>`<p class="ipucu">${B(t||'')}</p>`).join(''));
      k.hap.concat(k.temel).forEach((x,i)=>dene(id+' hap'+i,`<h1>${B(x.baslik)}</h1><div class="hap"><p>${B(x.metin)}</p><p class="ornek">${B(x.ornek)}</p><p class="tuzak">${B(x.tuzak||'')}</p></div>`));
      k.kagit.forEach((x,i)=>dene(id+' kagit'+i,`<p class="kutu">${B(x.soru)}</p><div class="kagit">${x.satir.map(s=>`<div><span class="satir">${B(s.yaz)}</span><span class="balon">${B(s.balon)}</span></div>`).join('')}<div class="sonuc">${B(x.sonuc)}</div></div>`));
      k.hata.forEach((x,i)=>dene(id+' hata'+i,`<div class="kagit">${x.satir.map(s=>`<button class="hatasatir">${B(s)}</button>`).join('')}</div><p>${B(x.neden)}</p><p class="el">${B(x.dogrusu)}</p>`));k.soy.forEach((x,i)=>dene(id+' soy'+i,x.cumle.map(c=>`<button class="soycumle">${B(c.t)}</button>`).join('')+B(x.asil)));k.gorsel.forEach((x,i)=>dene(id+' gorsel'+i,`<div class="sekil">${x.svg}</div>`))}
     return [n,h]}""");print(r[0],'parça,',len(r[1]),'sorun');print('\n'.join(r[1][:40]));b.close()
