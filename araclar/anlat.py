# "Baştan anlat" derslerini üretir ve denetler: python3 araclar/anlat.py [konu ...]
# Kaynak: araclar/anlatim/<konu>.py (içinde `parca` listesi). Çıktı: icerik/anlat-<konu>.json
import json,os,sys,re,importlib,glob
B=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(B,'anlatim'));sys.dont_write_bytecode=True
K=os.path.join(os.path.dirname(B),'icerik','')
# Güvenlik kuralı (CSP) satır içi style'ı engeller; şekillerdeki style'lar stil.css sınıflarına çevrilir.
STIL={'opacity:.45': 's-soluk', 'opacity:.6': 's-yari', 'fill:none': 's-bos', 'stroke:var(--yuzey);stroke-width:5;stroke-linejoin:round;paint-order:stroke': 's-hale', 'stroke-width:5': 's-kalin', 'stroke-width:1.4;stroke-opacity:.75': 's-ince', 'stroke:var(--yuzey);stroke-width:4;stroke-linejoin:round;paint-order:stroke': 's-hale2', 'stroke-width:1.3;stroke-opacity:.6': 's-ince2', 'fill:var(--yuzey)': 's-yuzey', 'stroke:none': 's-cizgisiz'}
def temizle(o):
    if isinstance(o,dict):return {k:temizle(v) for k,v in o.items()}
    if isinstance(o,list):return [temizle(v) for v in o]
    if not isinstance(o,str) or '<svg' not in o:return o
    def et(m):
        t=m[0];z=re.search(r" style='([^']*)'",t)
        if not z:return t
        c=STIL[z[1]];t=t.replace(z[0],'')
        return re.sub(r"class='",f"class='{c} ",t,count=1) if "class='" in t else re.sub(r'^<(\w+)',rf"<\1 class='{c}'",t)
    return re.sub(r'<[a-z]+[^>]*>',et,o)
def denet(P):
    h=[]
    kel=lambda s:len(s.split())
    def met(s,y,n):
        if not s or kel(s)>n:h.append(f'{y}: boş ya da {n} kelimeden uzun ({kel(s or "")})')
        if re.search(r'<[a-zA-Z/]',s or ''):h.append(y+': HTML')
        if re.search(r'[—–]',s or ''):h.append(y+': uzun çizgi')
        for t in('__','**','=='):
            if (s or '').count(t)%2:h.append(y+': işaret çifti')
    if not 5<=len(P)<=36:h.append(f'{len(P)} parça (5-36)')
    if len({p["baslik"] for p in P})!=len(P):h.append('aynı başlık')
    for i,p in enumerate(P):
        y=f'{i+1}. parça';met(p['baslik'],y+' başlık',9)
        if not p.get('bolum'):h.append(y+': bölüm yok')
        if not 2<=len(p['adim'])<=8:h.append(y+': 2-8 adım')
        if not 1<=len(p['yine'])<=3:h.append(y+': yine 1-3')
        for j,a in enumerate(p['adim']+p['yine']):
            met(a['yaz'],f'{y} adım {j+1}',45)
            if 'satir' in a:
                if not 2<=len(a['satir'])<=5:h.append(f'{y} adım {j+1}: 2-5 satır')
                for x in a['satir']:met(x,f'{y} adım {j+1} satır',12)
            if a.get('sekil') and not re.match(r"<svg viewBox='0 0 320 \d+'>",a['sekil']):h.append(y+' svg başı')
        if not any('satir' in a or a.get('sekil') for a in p['adim']):h.append(y+': ana adımda şekil ya da kâğıt örneği yok')
        for q in(p['soru'],p['soru2']):
            met(q['kok'],y+' kök',30);met(q['evet'],y+' evet',22)
            if len(q['sik'])!=3 or len(set(q['sik']))!=3:h.append(y+': 3 farklı şık')
            if len(q['neden'])!=3 or q['neden'][q['dogru']] is not None or sum(x is None for x in q['neden'])!=1:h.append(y+': neden')
            if not q['evet'].startswith('Evet: '):h.append(y+': evet "Evet: " ile başlar')
    dg=[q['dogru'] for p in P for q in(p['soru'],p['soru2'])]
    return h
if __name__=='__main__':
    ad=sys.argv[1:] or sorted(os.path.basename(x)[:-3] for x in glob.glob(os.path.join(B,'anlatim','*.py')) if not x.endswith('ortak.py'));kotu=0
    for i in ad:
        P=temizle(importlib.import_module(i).parca);json.dump({'konu':i,'parca':P},open(K+f'anlat-{i}.json','w'),ensure_ascii=False,indent=1);h=denet(P);kotu+=len(h);print(i,len(P),'parça',sum(len(p['adim']) for p in P),'adım','TAMAM' if not h else '');[print('  !',x) for x in h]
    sys.exit(bool(kotu))
