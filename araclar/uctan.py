# Uçtan uca deneme: python3 araclar/uctan.py [ekran-klasörü]
import sys,json,re,time,threading,http.server,functools,os
from playwright.sync_api import sync_playwright,expect
kok=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));cik=sys.argv[1] if len(sys.argv)>1 else '/tmp/ekran';os.makedirs(cik,exist_ok=True)
class S(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def end_headers(s):s.send_header('Cache-Control','no-store');super().end_headers()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(S,directory=kok));threading.Thread(target=srv.serve_forever,daemon=True).start()
URL=f'http://localhost:{srv.server_port}/';hatalar=[]
ic={};soru={}
for f in os.listdir(kok+'/icerik'):
    j=json.load(open(f'{kok}/icerik/{f}'))
    if 'sorular' in j and 'id' in j:
        ic[j['id']]=j
        for q in j['sorular']:soru[q['id']]=q
def tasma(p,ad):
    n=p.evaluate("()=>{const w=document.documentElement.clientWidth;return [document.documentElement.scrollWidth-w,[...document.querySelectorAll('#ana *,#ust *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>w+1&&!e.closest('svg')&&!e.closest('.sonuc-ac')&&!e.classList.contains('gizli')}).slice(0,3).map(e=>e.className+':'+e.textContent.slice(0,40))]}")
    if n[0]>0 or n[1]:hatalar.append(f'taşma {ad}: {n}')
def cek(p,ad,tam=False):tasma(p,ad);p.screenshot(path=f'{cik}/{ad}.png',full_page=tam)
def bul(p):
    # ekrandaki soruyu metninden bul
    t=p.evaluate("()=>document.querySelector('.kokcumle')?.innerHTML");m=p.evaluate("()=>[...document.querySelectorAll('.sik>button:first-child')].map(e=>e.innerHTML).sort().join('|')")
    return p.evaluate("""async([t,m])=>{const {bicim}=await import('./js/bicim.js');const l=await(await fetch('icerik/konular.json')).json();for(const [d,a] of Object.entries(l))for(const [id] of a){const r=await fetch('icerik/'+id+'.json');if(!r.ok)continue;const k=await r.json();const hr=await fetch('icerik/havuz-'+id+'.json');if(hr.ok)k.sorular.push(...(await hr.json()).sorular);const T=document.createElement('div');const n=x=>{T.innerHTML=bicim(x);return T.innerHTML};for(const q of k.sorular)if(n(q.kok)===t&&(!q.sik?m==='':q.sik.map(n).sort().join('|')===m))return q}return null}""",[t,m])
def cevapla(p,dogru=True):
    q=bul(p)
    if not q:hatalar.append('soru bulunamadı');return None
    if 'sik' in q:
        i=q['dogru'] if dogru else (q['dogru']+1)%4;p.click(f'.sik[data-i="{i}"]>button:first-child')
    else:p.fill('#cevap',q['cevap'] if dogru else '999')
    p.click('#ver');return q
def metin(p):return p.inner_text('#ana')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,locale='tr-TR',timezone_id='Europe/Istanbul',color_scheme='light');p=c.new_page()
    p.on('pageerror',lambda e:hatalar.append('js: '+str(e)));p.on('console',lambda m:m.type=='error' and 'Failed to load' not in m.text and hatalar.append('konsol: '+m.text));p.on('request',lambda r:not r.url.startswith((URL,'data:','blob:')) and hatalar.append('dış istek '+r.url))
    p.goto(URL);p.wait_for_selector('#hi');cek(p,'01-hos',True);p.fill('#ad','Elif');p.click('#hi');cek(p,'02-hayat',True)
    if p.locator('.cip').count()>1:p.locator('.cip').first.click()
    p.click('#hi');p.fill('#nd','Kendi atölyemi kurmak istiyorum.');cek(p,'03-neden');p.click('#hi');p.click('[data-p="450"]');cek(p,'03b-hedef',True);p.click('#hi');cek(p,'04-sure');p.locator('.cip').nth(2).click();p.click('#hi');cek(p,'05-islenen',True);p.click('#hi');p.wait_for_selector('.anakart');cek(p,'06-bugun',True)
    bas=sys.argv[2] if len(sys.argv)>2 else ('uslu' if 'uslu' in ic else sorted(ic)[0])
    p.goto(URL+'#/konu/'+bas);p.wait_for_selector('.adimlar');cek(p,'07-konu',True)
    p.click('.adimlar button');p.wait_for_selector('.kutu');p.locator('#ana .dg').click()
    for i in range(5):
        if i==0:cek(p,'08-yoklama',True)
        q=cevapla(p,i==0) if i<4 else p.click('#bilme')
    p.wait_for_selector('details');cek(p,'09-yer',True);p.locator('#ana .dg').last.click();p.wait_for_selector('h1');cek(p,'10-sirada',True)
    def adim(n):p.goto(URL+'#/konular');p.goto(URL+'#/konu/'+bas);p.wait_for_selector('.adimlar');p.locator('.adimlar button').nth(n).click()
    adim(1);k=ic[bas];KY=kok+'/icerik/kalip-'+k['ders']+'.json';KL=json.load(open(KY)).get(bas,[]) if os.path.exists(KY) else [];n=len(k['temel'])+len(k['hap'])+len(k['gorsel'])+len(KL)
    for i in range(n):
        p.wait_for_selector('#s')
        if p.locator('.igne').count():
            p.locator('.igne').first.click();p.wait_for_selector('.gb .balon');cek(p,f'11-gorsel{i}',True)
        elif i in(0,len(k['temel'])):cek(p,f'11-hap{i}',True)
        p.click('#s')
    adim(2)
    for g in range(len(k['kagit'])):
        for s in range(len(k['kagit'][g]['satir'])-1):p.locator('.sira .dg').first.click()
        p.wait_for_timeout(2600)
        if g==0:cek(p,'12-kagit',True)
        p.locator('.sira .dg').last.click()
    adim(3);cevapla(p,False);p.wait_for_selector('#dev');p.wait_for_timeout(1500);p.locator('#geri .cip').first.click();cek(p,'13-yanlis',True);p.click('#dev');cevapla(p,False);p.click('#dev');p.wait_for_selector('#t');cek(p,'14-in',True);p.click('#t')
    for i in range(2):
        cevapla(p);
        if i==0:p.wait_for_timeout(300);cek(p,'15-dogru',True)
        p.click('#dev')
    for a in(4,5):
        adim(a)
        for i in range(2):
            if i==0 and a==5:
                p.click('#kr');p.wait_for_selector('canvas');bx=p.locator('canvas').bounding_box();p.mouse.move(bx['x']+30,bx['y']+30);p.mouse.down();p.mouse.move(bx['x']+150,bx['y']+90,steps=8);p.mouse.up();p.click('#ip');cek(p,'16-karalama',True)
                p.click('[data-e=zorAc]');p.locator('[data-z=kaygi]').click();cek(p,'17-zor',True);p.locator('[data-z=konus]').click();cek(p,'18-konus',True);p.locator('#ana [data-e=dersDon]').click()
                if not p.locator('.kokcumle').count():hatalar.append('zorlanıyorumdan derse dönülmedi')
            cevapla(p);p.click('#dev')
    adim(6)
    for h in k['hata']:p.click(f".hatasatir[data-j='{h['yanlis']}']");h is k['hata'][0] and cek(p,'19-hata',True);p.click('#dev')
    adim(7)
    for i,s in enumerate(k['soy']):
        for j,x in enumerate(s['cumle']):
            if not x['g']:p.click(f".soycumle[data-j='{j}']")
        p.click('#ver');i==0 and cek(p,'20-soy',True);'Tertemiz' in metin(p) or hatalar.append('soy sonucu yanlış');p.click('#ver')
    adim(8)
    for i in range(2):
        if i==0:
            cek(p,'21-sinav',True);p.locator('[data-e^=hataBildir]').click();p.fill('#hn','deneme');'mailto' in p.get_attribute('#posta','href') or hatalar.append('hata bildir')
        cevapla(p);p.click('#dev')
    'şimdilik tamam' in metin(p) or hatalar.append('konu beklemeye geçmedi');cek(p,'22-tamam',True)
    # zamanı ileri al: 7. gün, 21. gün
    for gun,bek,ad in((8,'Aklında kalmış','23-yedi'),(15,'kapandı','24-kapandi')):
        p.evaluate("g=>{const a='sira-bende-1',d=JSON.parse(localStorage.getItem(a));for(const k of Object.values(d.konu)){k.sonra-=g*864e5}d.gunler={};d.tuzak.forEach(x=>x.sonra+=99*864e5);localStorage.setItem(a,JSON.stringify(d))}",gun);p.goto(URL+'#/bugun');p.reload();p.wait_for_selector('.anakart');'kalmış mı' in metin(p) or hatalar.append('kanıt planda yok');p.click('[data-e=basla]');p.wait_for_selector('.dersde #ana .dg');p.locator('#ana .dg').click()
        for i in range(5):cevapla(p)
        p.wait_for_selector('details');p.wait_for_timeout(1700);bek in metin(p) or hatalar.append(ad+': '+metin(p)[:80]);cek(p,ad,True)
    # deneme
    p.goto(URL+'#/deneme');p.wait_for_selector('.dn')
    p.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)");p.locator('.dn input').nth(0).fill('25');p.click('#kay');'geçemez' in p.inner_text('#uyari') or hatalar.append('deneme doğrulaması yok');p.locator('.dn input').nth(0).fill('10');p.locator('.dn input').nth(1).fill('6');p.locator('.dn input').nth(2).fill('5');p.locator('.dn input').nth(3).fill('9');p.locator('.cip').nth(3).click();cek(p,'25-deneme',True);p.click('#kay');p.wait_for_selector('h1');cek(p,'26-denemeson')
    p.goto(URL+'#/prova');p.wait_for_selector('.cip');cek(p,'27-prova');p.locator('#ana .dg').first.click();p.wait_for_selector('.numara');cek(p,'28-provasoru',True);p.click('#ile');p.click('#bit');p.click('#bit');p.wait_for_selector('details');cek(p,'29-provason',True)
    p.goto(URL+'#/gorusme');p.wait_for_selector('#h1');p.fill('#h1','Üslü sayıları anladım');p.fill('#h3','Akşam 7de masaya otururum');p.click('#hk');p.wait_for_selector('#hs .kutu');cek(p,'31-gorusme',True)
    p.goto(URL+'#/konu/uslu');p.wait_for_selector('.adimlar')
    p.click('[data-e="anlat:uslu"]');AL=json.load(open(kok+'/icerik/anlat-uslu.json'))['parca']
    for j in range(3):
        p.wait_for_selector('.anla')
        while not p.locator('.siklar').count():(p.locator('.sonuc-ac') if p.locator('.sonuc-ac').count() else p.locator('#ab .dg:not(.dinle)')).first.click()
        p.locator(f".siklar .sik[data-i='{AL[j]['soru']['dogru']}'] button").click();cek(p,f'33-anlat{j}',True);p.locator('#ab .dg').click()
    p.click('#ay');p.wait_for_selector('.sayfa');'4. parça' in metin(p) or hatalar.append('anlatım kaldığı yerden sürmüyor')
    p.goto(URL+'#/konu/uslu');p.wait_for_selector('.adimlar')
    if p.locator('#dahaSoru').count():
        p.click('#dahaSoru');p.wait_for_selector('.numara');cek(p,'32-dahasoru',True);p.click('#bit');p.click('#bit');p.wait_for_selector('details')
    for d in('matematik','turkce'):
        p.goto(URL+'#/denemeler');p.wait_for_selector('#dders');p.click(f'#dders [data-d={d}]');cek(p,'30-denemeler-'+d,True);p.click('#dbas');p.wait_for_selector('.harfli');cek(p,'30-deneme-soru-'+d,True)
        p.locator('.sik>button:first-child').first.click();p.click('#im');p.click('[data-e=dIzgara]');n=p.locator('.izgara button').count();cek(p,'30-izgara-'+d,True);n==20 or hatalar.append(f'ders denemesi {d}: {n} soru')
        p.click('#kon');cek(p,'30-optik-'+d,True);p.click('#bit');p.click('#evet');p.wait_for_selector('.sonuctablo');cek(p,'30-sonuc-'+d,True)
    for r in('bugun','konular','defter','hap','yol','veli','ayar','zor','dusunce'):
        p.goto(URL+'#/'+r);p.wait_for_timeout(350);cek(p,'30-'+r,True)
    yed=p.evaluate("localStorage.getItem('sira-bende-1')");open('/tmp/yedek.json','w').write(yed)
    p.goto(URL+'#/ayar');p.set_input_files('#yuk','/tmp/yedek.json');expect(p.locator('#yd')).to_contain_text('yüklendi');open('/tmp/kotu.json','w').write('{"v":1,"ad":"<img src=x onerror=alert(1)>"}');p.set_input_files('#yuk','/tmp/kotu.json');expect(p.locator('#yd')).to_contain_text('değişmedi')
    # koyu + küçük ekran + büyük yazı
    p.evaluate("()=>{const a='sira-bende-1',d=JSON.parse(localStorage.getItem(a));d.ayar.tema='koyu';d.ayar.yazi=1.25;localStorage.setItem(a,JSON.stringify(d))}");p.set_viewport_size({'width':320,'height':640});p.reload()
    for r in('bugun','konu/'+bas,'defter','yol','ayar','deneme'):p.goto(URL+'#/'+r);p.wait_for_timeout(350);cek(p,'40-koyu-'+r.replace('/','-'),True)
    adim(8);p.wait_for_selector('.kokcumle');cek(p,'41-koyu-soru',True)
    # yarıda bırakma, geri tuşu, Bilmiyorum, bozuk kayıt
    p.set_viewport_size({'width':390,'height':844});p.evaluate("localStorage.removeItem('sira-bende-1')");p.goto(URL+'#/bugun');p.reload();p.wait_for_selector('#hi')
    for i in range(6):p.click("#hi")
    p.wait_for_selector('.anakart');p.click('[data-e=basla]');p.wait_for_selector('.dersde #ana .dg');p.locator('#ana .dg').click();cevapla(p);iki=p.inner_text('.kokcumle');p.go_back();p.wait_for_selector('.anakart');'Kaldığın yerden' in metin(p) or hatalar.append('yarım kalan görünmüyor');p.locator('.hafta .is').count()==1 or hatalar.append('yarım gün sayılmadı')
    p.click('[data-e=basla]');p.wait_for_selector('.kokcumle');p.inner_text('.kokcumle')==iki or hatalar.append('kaldığı sorudan açılmadı')
    p.click('#bilme');p.click('#bilme');p.wait_for_selector('details');p.locator('#ana .dg').last.click();p.wait_for_selector('.isler');p.locator('[data-e=bugunluk]').click();p.wait_for_selector('.sayfa')
    kid=p.evaluate("Object.keys(JSON.parse(localStorage.getItem('sira-bende-1')).konu)[0]")
    p.evaluate("k=>{const a='sira-bende-1',d=JSON.parse(localStorage.getItem(a));d.konu[k].adim=8;localStorage.setItem(a,JSON.stringify(d))}",kid);p.reload();p.goto(URL+'#/konu/'+kid);p.wait_for_selector('.adimlar');p.locator('.adimlar button').nth(8).click()
    p.click('#bilme');p.wait_for_timeout(500);cek(p,'50-bilmiyorum',True);p.click('#dev');p.click('#bilme');p.click('#dev');p.wait_for_selector('#t');cek(p,'51-in',True);p.click('#t');cevapla(p);p.click('#dev');p.click('#bilme');p.click('#dev');p.click('#bilme');p.click('#dev');expect(p.locator('#ana')).to_contain_text('basamağı geçemedin');'şimdilik tamam' in metin(p) and hatalar.append('yapamayana tamam dendi');cek(p,'52-gecemedi',True)
    for kot in('{yarim','{"v":1,"basla":1,"konu":{"uslu":null,"zzz":{"asama":"calis","adim":1}},"tuzak":[null]}'):
        p.evaluate("k=>localStorage.setItem('sira-bende-1',k)",kot);p.goto(URL+'#/bugun');p.reload();p.wait_for_selector('#hi,.anakart');'açılamadı' in metin(p) and hatalar.append('bozuk kayıt çökertti')
    # çevrimdışı
    if os.path.exists(kok+'/sw.js'):
        p.goto(URL);p.wait_for_function("navigator.serviceWorker.controller!==null",timeout=15000);c.set_offline(True);p.goto(URL+'#/konular');p.reload();p.wait_for_selector('.konu');c.set_offline(False)
    # silme
    p.goto(URL+'#/ayar');p.click('[data-e=sil1]');p.click('[data-e=sil2]');p.wait_for_selector('#hi');p.evaluate("localStorage.getItem('sira-bende-1')") and hatalar.append('silinmedi')
    b.close()
print('\n'.join(dict.fromkeys(hatalar)) or 'Uçtan uca deneme temiz');sys.exit(bool(hatalar))
