# Bir ders bölümünden dikey kısa video üretir (sessiz, gömülü altyazılı). Dış hizmet kullanmaz: çizim Pillow, sıkıştırma ffmpeg.
# python3 araclar/video.py karekoklu 2      -> video/karekoklu.mp4 ve video/karekoklu.jpg
# python3 araclar/video.py karekoklu 2 12.5 -> yalnız 12,5. saniyenin karesi: /tmp/kare-karekoklu-12.5.png
import json,os,subprocess,sys,math
from fontTools.ttLib import TTFont
from fontTools.svgLib.path import parse_path
from fontTools.pens.basePen import BasePen
from PIL import Image,ImageDraw,ImageFont
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));FT='/tmp/sb-font';os.makedirs(FT,exist_ok=True)
G,Y,FPS=720,1280,15
RENK={'yazi':'#1B2547','mavi':'#2F5FC4','kirmizi':'#C4162C','yesil':'#176B4E','turuncu':'#A9470F','soluk':'#56637F','sari':'#FFE45C','acikmavi':'#E1EAFB','acikyesil':'#DDF2E8','acikturuncu':'#FCE8DA','acikkirmizi':'#FBE3E5','beyaz':'#FFFFFF'}
MUR='#1B2A5E'
def ttf(ad):
    p=f'{FT}/{ad}.ttf'
    if not os.path.exists(p):
        f=TTFont(f'{KOK}/font/{ad}.woff2');f.flavor=None;f.save(p+f'.{os.getpid()}');os.replace(p+f'.{os.getpid()}',p)
    return p
AILE={'el':['patrick-hand-latin-400-normal','patrick-hand-latin-ext-400-normal'],'atk':['atkinson-hyperlegible-next-latin-wght-normal','atkinson-hyperlegible-next-latin-ext-wght-normal'],'gab':['gabarito-latin-wght-normal','gabarito-latin-ext-wght-normal']}
YOL={a:ttf(a) for l in AILE.values() for a in l};HARITA={a:set(TTFont(p).getBestCmap()) for a,p in YOL.items()};_f={}
def font(ad,b,w):
    k=(ad,round(b),w)
    if k not in _f:
        f=ImageFont.truetype(YOL[ad],round(b))
        if 'wght' in ad:f.set_variation_by_axes([w])
        _f[k]=f
    return _f[k]
def harf(c,aile,b,w):
    for a in AILE[aile]+AILE['atk']+AILE['gab']:
        if ord(c) in HARITA[a]:return font(a,b,w)
    return ImageFont.truetype(YEDEK,round(b*.92))
YEDEK=next(p for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'] if os.path.exists(p))
# ---- küçük metin dili (js/bicim.js ile aynı işaretler) ----
def kapanis(s,i,d):
    while i<len(s):
        if s[i]=='{':d+=1
        elif s[i]=='}':
            d-=1
            if d==0:return i
        i+=1
    return -1
def coz(s,k=False,m=False,u=False):
    o=[];i=0;t=''
    def bos():
        nonlocal t
        if t:o.append(('t',t,k,m,u));t=''
    while i<len(s):
        iki=s[i:i+2]
        if iki=='{{':
            e=kapanis(s,i+2,2);ic=s[i+2:e-1];d=0
            for j,c in enumerate(ic):
                d+=(c=='{')-(c=='}')
                if c=='|' and d==0:break
            bos();o.append(('kesir',coz(ic[:j],k),coz(ic[j+1:],k)));i=e+1;continue
        if iki in('^{','√{'):
            e=kapanis(s,i+2,1);bos();o.append(('us' if iki[0]=='^' else 'kok',coz(s[i+2:e],k)));i=e+1;continue
        if iki in('**','==','__','!!'):
            bos();k,m,u={'**':(not k,m,u),'==':(k,not m,u),'__':(k,m,not u),'!!':(k,m,u)}[iki];i+=2;continue
        t+=s[i];i+=1
    bos();return o
# Ölçer ve çizer. Dönüş: genişlik. y: satır ortası
def yazdir(d,x,y,p,aile,b,renk,ciz=True):
    x0=x
    for r in p:
        if r[0]=='t':
            _,t,k,m,u=r;w=750 if k else 400;f0=font(AILE[aile][0],b,w)
            en=sum(harf(c,aile,b,w).getlength(c) for c in t)
            if ciz:
                if m:d.rectangle([x-2,y-b*.42,x+en+2,y+b*.48],fill=RENK['sari'])
                for c in t:
                    f=harf(c,aile,b,w);d.text((x,y+b*.33),c,font=f,fill=renk,anchor='ls',stroke_width=1 if k and aile=='el' else 0,stroke_fill=renk);x+=f.getlength(c)
                if u:d.line([x-en,y+b*.46,x,y+b*.46],fill=renk,width=max(2,round(b*.06)))
            else:x+=en
        elif r[0]=='us':x+=1+yazdir(d,x+1,y-b*.36,r[1],aile,b*.66,renk,ciz)
        elif r[0]=='kok':
            en=yazdir(d,0,0,r[1],aile,b,renk,False);w=max(2,round(b*.07))
            if ciz:d.line([(x+b*.04,y+b*.1),(x+b*.15,y+b*.04),(x+b*.27,y+b*.4),(x+b*.42,y-b*.52),(x+b*.5+en+b*.08,y-b*.52)],fill=renk,width=w,joint='curve');yazdir(d,x+b*.5,y,r[1],aile,b,renk)
            x+=b*.62+en
        else:
            q=b*.82;a,c=(yazdir(d,0,0,z,aile,q,renk,False) for z in r[1:]);en=max(a,c)+b*.2
            if ciz:yazdir(d,x+(en-a)/2,y-q*.52,r[1],aile,q,renk);yazdir(d,x+(en-c)/2,y+q*.58,r[2],aile,q,renk);d.line([x,y+q*.04,x+en,y+q*.04],fill=renk,width=max(2,round(b*.06)))
            x+=en
    return x-x0
# Sözcükten satırlara böler
def satirla(s,aile,b,en):
    p=coz(s);par=[]
    for r in p:
        if r[0]=='t':
            import re
            for w in re.findall(r'\S+|\s+',r[1]):par.append(('t',w)+r[2:])
        else:par.append(r)
    kume=[];bit=True
    for r in par:
        if r[0]=='t' and r[1].isspace():bit=True;continue
        if bit:kume.append([r]);bit=False
        else:kume[-1].append(r)
    bosl=font(AILE[aile][0],b,400).getlength(' ');sat=[];gen=0
    for k in kume:
        w=yazdir(None,0,0,k,aile,b,None,False)
        if sat and gen+bosl+w<=en:sat[-1].append((gen+bosl,k));gen+=bosl+w
        else:sat.append([(0,k)]);gen=w
    return sat
def paragraf(d,x,y,s,aile,b,renk,en,ara=1.38,orta=False):
    for st in satirla(s,aile,b,en):
        gen=st[-1][0]+yazdir(None,0,0,st[-1][1],aile,b,None,False);dx=(en-gen)/2 if orta else 0
        for gx,k in st:yazdir(d,x+dx+gx,y+b*ara/2,k,aile,b,renk)
        y+=b*ara
    return y
# ---- şekiller ----
class Nokta(BasePen):
    def __init__(s):super().__init__(None);s.l=[]
    def _moveTo(s,p):s.l.append([p])
    def _lineTo(s,p):s.l[-1].append(p)
    def _curveToOne(s,a,b,c):
        p=s.l[-1][-1]
        for i in range(1,17):t=i/16;u=1-t;s.l[-1].append(tuple(u**3*p[j]+3*u*u*t*a[j]+3*u*t*t*b[j]+t**3*c[j] for j in(0,1)))
    def _closePath(s):s.l[-1].append(s.l[-1][0])
    def _endPath(s):pass
def noktalar(y):n=Nokta();parse_path(y,n);return n.l
def main():
    konu,no=sys.argv[1],sys.argv[2];tek=float(sys.argv[3]) if len(sys.argv)>3 else None
    v=json.loads(subprocess.check_output(['node',f'{KOK}/araclar/video-veri.mjs',konu,no]));BOY=v['boy'];S=2.125;KX,KY=(G-320*S)/2,300;TW,TH=round(320*S),round(BOY*S);A=2
    def zemin():
        im=Image.new('RGB',(G,Y),'#F7FAFD');d=ImageDraw.Draw(im)
        for i in range(0,G,28):d.line([i,0,i,Y],fill='#E6EEF6')
        for i in range(0,Y,28):d.line([0,i,G,i],fill='#E6EEF6')
        yazdir(d,40,66,coz('**Sıra Bende**'),'gab',36,MUR)
        paragraf(d,40,120 if len(v['baslik'])>26 else 160,'**'+v['baslik']+'**','gab',62,MUR,G-80,1.15)
        d.rounded_rectangle([KX,KY,KX+TW,KY+TH],16,fill='#fff',outline='#C6D3E3',width=2)
        for i in range(1,16):d.line([KX+i*20*S,KY+2,KX+i*20*S,KY+TH-2],fill='#EDF3F9')
        for i in range(1,math.ceil(BOY/20)):d.line([KX+2,KY+i*20*S,KX+TW-2,KY+i*20*S],fill='#EDF3F9')
        return im
    taban=zemin()
    def alt(im,s,b=50,renk=None,y=None):paragraf(ImageDraw.Draw(im),40,y or KY+TH+50,s,'atk',b,renk or RENK['yazi'],G-80);return im
    # Her öge kendi katmanı: (resim, sol, üst, kutu)
    def katman(ciz):
        im=Image.new('RGBA',(TW*A,(TH+40)*A),(255,255,255,0));ciz(ImageDraw.Draw(im));im=im.resize((TW,TH+40),Image.LANCZOS);k=im.getbbox() or (0,0,1,1);return im.crop(k),k
    o=S*A
    def yazi(x,y,m,a):
        b=a.get('b',24)*o*1.0;r=RENK[a.get('r') or 'yazi'];en=a.get('en')
        if en:
            sat=satirla(m,'el',b,en*o);h=len(sat)*b*1.15
            return lambda d:paragraf(d,x*o-(en*o/2 if a.get('h')=='orta' else 0),y*o-h/2,m,'el',b,r,en*o,1.15,a.get('h')=='orta')
        p=coz(m);g=yazdir(None,0,0,p,'el',b,None,False);sx=x*o-(g/2 if a.get('h')=='orta' else g if a.get('h')=='sag' else 0);return lambda d:yazdir(d,sx,y*o,p,'el',b,r)
    def sekil(y,a):
        def f(d):
            k=round(a.get('k',2.2)*o);dl=a.get('d');r=a.get('r') or ('yok' if dl else 'yazi')
            for l in noktalar(y):
                l=[(p[0]*o,p[1]*o) for p in l]
                if dl and dl!='yok' and len(l)>2:d.polygon(l,fill=RENK[dl])
                if r!='yok':
                    if a.get('kesik'):
                        ac=True;kal=6*o
                        for p,q in zip(l,l[1:]):
                            u=math.dist(p,q);t=0
                            while t<u:
                                g=min(kal,u-t)
                                if ac:d.line([tuple(p[j]+(q[j]-p[j])*t/u for j in(0,1)),tuple(p[j]+(q[j]-p[j])*(t+g)/u for j in(0,1))],fill=RENK[r],width=k)
                                t+=g;kal-=g
                                if kal<=.01:ac=not ac;kal=(6 if ac else 5)*o
                    else:
                        d.line(l,fill=RENK[r],width=k,joint='curve')
                        for p in (l[0],l[-1]):d.ellipse([p[0]-k/2,p[1]-k/2,p[0]+k/2,p[1]+k/2],fill=RENK[r])
        return f
    def vurgu(kt,tip):
        x,y,x2,y2=(q/S for q in kt);w,h=x2-x,y2-y
        yol=f'M{x+w*.15} {y-3}C{x+w*.7} {y-9} {x+w+17} {y+h*.1} {x+w+12} {y+h*.6}C{x+w+6} {y+h+9} {x+w*.2} {y+h+9} {x-6} {y+h*.7}C{x-12} {y+h*.2} {x+w*.1} {y-7} {x+w*.45} {y-6}' if tip=='cember' else f'M{x-2} {y+h+3}C{x+w*.3} {y+h+6} {x+w*.6} {y+h+1} {x+w+3} {y+h+4}'
        return sekil(yol,{'r':'kirmizi','k':2.4})
    # Zaman çizelgesi: olay = (başlangıç, süre, ne, ...)
    t=0;plan=[];GIR=2.4;plan.append((0,GIR,'giris',None));t=GIR
    for a in v['adim']:plan.append((t,a['sure'],'adim',a));t+=a['sure']
    q=v['soru'];plan.append((t,7.8,'soru',q));t+=7.8;plan.append((t,5.5,'cevap',q));t+=5.5;plan.append((t,2.6,'son',None));t+=2.6;SURE=t
    E={};sira=[]
    def koy(im):
        for k in sira:
            e=E[k]
            for r,(x,y,_,_) in [(e['r'],e['k'])]+e['ek']:
                if e['op']<1:r=r.copy();r.putalpha(r.getchannel('A').point(lambda z:int(z*e['op'])))
                im.paste(r,(round(KX+x+e['dx']*S),round(KY+y+e['dy']*S)),r)
        return im
    def soru_ekran(q,ac):
        im=taban.copy();d=ImageDraw.Draw(im);d.rounded_rectangle([KX,KY,KX+TW,KY+TH],16,fill='#fff',outline='#C6D3E3',width=2);yazdir(d,KX+24,KY+44,coz('**Sıra sende**'),'gab',36,RENK['kirmizi'])
        y=paragraf(d,KX+24,KY+76,q['kok'],'atk',38,RENK['yazi'],TW-48)+18
        for i,s in enumerate(q['sik']):
            dg=ac and i==q['dogru'];n=len(satirla(s,'atk',36,TW-140));h=max(74,n*50+22);d.rounded_rectangle([KX+24,y,KX+TW-24,y+h],14,fill=RENK['acikyesil'] if dg else '#fff',outline=RENK['yesil'] if dg else '#8093AF',width=4 if dg else 2);yazdir(d,KX+44,y+h/2,coz('**'+'ABC'[i]+'**'),'gab',34,RENK['yesil'] if dg else RENK['soluk']);paragraf(d,KX+96,y+(h-n*50)/2,s,'atk',36,RENK['yazi'],TW-140);y+=h+12
        return im,y
    def ekran_giris():
        im=Image.new('RGB',(G,Y),MUR);d=ImageDraw.Draw(im);yazdir(d,60,120,coz('Sıra Bende'),'gab',40,RENK['sari']);y=paragraf(d,60,440,'**'+v['baslik']+'**','gab',88,'#fff',G-120,1.15);paragraf(d,60,y+30,v['ad'],'atk',40,'#C9D6F2',G-120);return im
    def ekran_son():
        im=Image.new('RGB',(G,Y),MUR);d=ImageDraw.Draw(im);y=paragraf(d,60,470,'**Devamı uygulamada, “Ders izle” bölümünde.**','gab',72,'#fff',G-120,1.18);yazdir(d,60,y+60,coz('Sıra Bende'),'gab',44,RENK['sari']);return im
    N=round(SURE*FPS);cik=f'{KOK}/video/{konu}'
    ff=None
    if tek is None:
        os.makedirs(f'{KOK}/video',exist_ok=True);ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{G}x{Y}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','slow','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart','-tune','animation','-threads','2',cik+'.mp4'],stdin=subprocess.PIPE)
    n=0
    def ver(im):
        nonlocal n
        if tek is None:ff.stdin.write(im.tobytes())
        elif n==round(tek*FPS):im.save(f'/tmp/kare-{konu}-{sys.argv[3]}.png');print('kare yazıldı');sys.exit()
        n+=1
    for bas,sure,ne,a in plan:
        son=round((bas+sure)*FPS)
        if ne!='adim':
            im=ekran_giris() if ne=='giris' else ekran_son() if ne=='son' else soru_ekran(a,ne=='cevap')[0]
            if ne=='cevap':alt(im,a['evet'],46,RENK['yesil'],max(KY+TH+50,soru_ekran(a,True)[1]+24))
            elif ne=='soru':alt(im,'Kâğıda yaz, sonra bak.',44,RENK['soluk'],max(KY+TH+50,soru_ekran(a,False)[1]+24))
            if ne=='giris' and tek is None:im.save(cik+'.jpg',quality=82,optimize=True)
            while n<son:ver(im)
            continue
        zem=alt(taban.copy(),a['de']);z=bas;resim=koy(zem.copy())
        for y in a['yap']:
            i,s=y['is'],y['sure'];tur=i[0];b0=n
            if tur=='temizle':E.clear();sira.clear();resim=koy(zem.copy());z+=s;continue
            yeni=[];eski=resim.copy()
            if tur in('yaz','ciz'):
                r,k=katman(yazi(i[2],i[3],i[4],i[5] if len(i)>5 else {}) if tur=='yaz' else sekil(i[2],i[3]));E[i[1]]={'r':r,'k':k,'op':1,'dx':0,'dy':0,'ek':[]};sira.append(i[1]);yeni=[(r,k,E[i[1]])]
            elif tur=='vurgula':
                for k0 in i[1].split():
                    r,k=katman(vurgu(E[k0]['k'],i[2] if len(i)>2 else None));E[k0]['ek'].append((r,k));yeni.append((r,k,E[k0]))
            else:
                for k0 in i[1].split():
                    if tur=='sil':E.pop(k0);sira.remove(k0)
                    elif tur=='soluklastir':E[k0]['op']=.22
                    elif tur=='canlandir':E[k0]['op']=1
                    elif tur=='tasi':E[k0]['dx']+=i[2];E[k0]['dy']+=i[3]
                    elif tur=='renklendir':
                        rr=E[k0]['r'];al=rr.getchannel('A');E[k0]['r']=Image.new('RGBA',rr.size,RENK[i[2]]);E[k0]['r'].putalpha(al)
            bit=round((z+s)*FPS)
            while n<bit and yeni:
                p=(n+1-b0)/max(1,bit-b0);im=eski.copy()
                for r,(x,y0,x2,_),e in yeni:
                    w=max(1,round((x2-x)*p));c=r.crop((0,0,w,r.size[1]));im.paste(c,(round(KX+x+e['dx']*S),round(KY+y0+e['dy']*S)),c)
                ver(im)
            resim=koy(zem.copy());z+=s
        while n<son:ver(resim)
    ff.stdin.close();ff.wait();b=os.path.getsize(cik+'.mp4');print(f"{konu}: {v['baslik']}, {SURE:.0f} sn, {b/1e6:.2f} MB");assert b<4e6 and 60<=SURE<=90;json.dump({'ad':v['baslik'],'sn':round(SURE)},open(cik+'.json','w'),ensure_ascii=False)
main()
