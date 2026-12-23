# Görsellerdeki balon numaraları yazıların üstüne binmesin diye en yakın boş yere kaydırır.
import json,glob,sys
from playwright.sync_api import sync_playwright
css=open('stil.css').read();n=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');p=b.new_page(viewport={'width':390,'height':700})
    for f in sorted(glob.glob('icerik/*.json')):
        k=json.load(open(f));deg=False
        for g in k.get('gorsel',[]) if isinstance(k,dict) else []:
            p.set_content(f"<style>{css}</style><main><div class=sekil><div id=k style='position:relative'>{g['svg']}</div></div></main>");p.eval_on_selector('.sekil svg',"e=>e.style.maxHeight='none'")
            r=p.evaluate("""bal=>{const K=document.querySelector('#k').getBoundingClientRect();const y=[...document.querySelectorAll('#k text')].map(t=>t.getBoundingClientRect()).map(r=>[r.left-K.left-2,r.top-K.top-1,r.right-K.left+2,r.bottom-K.top+1]);const kon=[];
             const iyi=(x,t)=>x>=13&&t>=13&&x<=K.width-13&&t<=K.height-13&&!y.some(a=>x+13>a[0]&&x-13<a[2]&&t+13>a[1]&&t-13<a[3])&&!kon.some(c=>Math.hypot(c[0]-x,c[1]-t)<30);
             return bal.map(b=>{const X=b.x/100*K.width,T=b.y/100*K.height;for(let r=0;r<90;r+=2)for(let a=0;a<360;a+=20){const x=X+r*Math.cos(a*Math.PI/180),t=T+r*Math.sin(a*Math.PI/180);if(iyi(x,t)){kon.push([x,t]);return [Math.round(x/K.width*1000)/10,Math.round(t/K.height*1000)/10,r]}}kon.push([X,T]);return [b.x,b.y,-1]})}""",g['balon'])
            for a,(x,y,d) in zip(g['balon'],r):
                if d>0:a['x'],a['y']=x,y;n+=1;deg=True
                if d<0 or d>40:print('uzağa kaydı',f,g['baslik'],a['metin'],d)
        if deg:json.dump(k,open(f,'w'),ensure_ascii=False,indent=1)
    b.close()
print(n,'balon kaydırıldı')
