# Anlatımı telefonda (360 px) baştan sona oynatır, taşmayı söyler, ekranları resme döker:
# python3 araclar/anlat_bak.py <konu> <çıktı klasörü>
import http.server,functools,threading,json,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));konu,cik=sys.argv[1],sys.argv[2];os.makedirs(cik,exist_ok=True)
class S(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        # konular.json işareti olmadan da denenebilsin
        if s.path.split('?')[0].endswith('/icerik/konular.json'):
            j=json.load(open(KOK+'/icerik/konular.json'))
            for l in j.values():
                for x in l:
                    if x[0]==konu and len(x)<4:x.append(1)
            g=json.dumps(j).encode();s.send_response(200);s.send_header('Content-Type','application/json');s.send_header('Content-Length',str(len(g)));s.end_headers();s.wfile.write(g);return
        super().do_GET()
class V(http.server.ThreadingHTTPServer):
    def handle_error(s,*a):pass
srv=V(('127.0.0.1',0),functools.partial(S,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://localhost:{srv.server_port}/'
L=json.load(open(f'{KOK}/icerik/anlat-{konu}.json'))['parca'];sorun=0;im=[];dokun=0
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/google-chrome');p=b.new_context(viewport={'width':360,'height':780},service_workers='block',reduced_motion='reduce').new_page()
    def ilerle(n):
        # n. soru gelene kadar: kapalı satırı aç ya da düğmeye bas
        t=0
        while p.locator('.siklar').count()<n:
            g=p.locator('.sonuc-ac');(g if g.count() else p.locator('#ab .dg:not(.dinle)')).first.click();t+=1
        return t
    def hata(e):
        global sorun
        sorun+=1;print('HATA',e)
    p.on('pageerror',hata);p.goto(U);p.evaluate("localStorage.setItem('sira-bende-1',JSON.stringify({v:1,ad:'Ece',basla:1,dakika:10}))");p.reload();p.wait_for_selector('.anakart');p.goto(U+f'#/konu/{konu}');p.click(f'[data-e="anlat:{konu}"]')
    for i,P in enumerate(L):
        p.wait_for_selector('.anla')
        dokun+=ilerle(1)
        y=(P['soru']['dogru']+1)%3;p.locator('.siklar').last.locator(f'.sik[data-i="{y}"] button').click();p.locator('#ab .dg').click()
        ilerle(2)
        p.locator('.siklar').last.locator(f'.sik[data-i="{P["soru2"]["dogru"]}"] button').click();p.wait_for_timeout(120)
        k=p.evaluate("""()=>{const r=[];const W=document.documentElement;if(W.scrollWidth>W.clientWidth)r.push('sayfa taşıyor');
          document.querySelectorAll('.anla .sekil svg').forEach((s,i)=>{const v=s.viewBox.baseVal;s.querySelectorAll('text').forEach(t=>{const b=t.getBBox();if(b.x<0||b.x+b.width>v.width||b.y<0||b.y+b.height>v.height+2)r.push('şekil yazısı kenardan taşıyor: '+t.textContent)});
            const T=[...s.querySelectorAll('text')].map(t=>[t.getBBox(),t.textContent]);T.forEach(([a,x],m)=>T.slice(m+1).forEach(([c,y])=>{const w=Math.min(a.x+a.width,c.x+c.width)-Math.max(a.x,c.x),h=Math.min(a.y+a.height,c.y+c.height)-Math.max(a.y,c.y);if(w>2&&h>4)r.push('yazılar üst üste: '+x+' / '+y)}))});return r}""")
        for x in k:sorun+=1;print(f'{i+1}. parça:',x)
        f=f'{cik}/p{i+1:02}.png';p.screenshot(path=f,full_page=True);im.append(Image.open(f).convert('RGB'));p.locator('#ab .dg').click()
        if p.locator('#am').count():p.click('#am')
for k in range(0,len(im),5):
    g=im[k:k+5];C=Image.new('RGB',(370*len(g),max(x.height for x in g)),'white')
    for n,x in enumerate(g):C.paste(x,(370*n,0))
    C.save(f'{cik}/toplu{k//5+1}.png')
print(konu,len(L),'parça oynadı,',sorun,'sorun; parça başına',round(dokun/len(L),1),'dokunuş; resimler:',cik+'/toplu*.png')
