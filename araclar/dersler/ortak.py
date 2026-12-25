# Oynatılan dersleri yazmak için küçük yardımcılar. Her ders bir dosya: python3 araclar/dersler/<konu>.py -> icerik/ders-<konu>.json
# Tuval 320 x 230 birimdir. Yazının x'i hizaya göre sol/orta/sağ kenarı, y'si ortasıdır.
import json,os,re,math
KOK=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def _o(**k):return {a:b for a,b in k.items() if b is not None}
def yaz(id,x,y,m,b=None,r=None,h=None,f=None,en=None):
    a=_o(b=b,r=r,h=h,f=f,en=en);return ['yaz',id,x,y,m]+([a] if a else [])
def ort(id,x,y,m,b=None,r=None,**k):return yaz(id,x,y,m,b,r,h='orta',**k)
def ciz(id,s,r=None,d=None,k=None,kesik=None,ust=None):
    a=_o(r=r,d=d,k=k,kesik=kesik,ust=ust);return ['ciz',id,s]+([a] if a else [])
def cizgi(id,a,b,c,d,**k):return ciz(id,['cizgi',a,b,c,d],**k)
def ok(id,a,b,c,d,**k):return ciz(id,['ok',a,b,c,d],**k)
def dik(id,x,y,g,h,rx=None,**k):return ciz(id,['dik',x,y,g,h]+([rx] if rx else []),**k)
def daire(id,x,y,r_,**k):return ciz(id,['daire',x,y,r_],**k)
def dilim(id,x,y,r_,a,b,**k):return ciz(id,['dilim',x,y,r_,a,b],**k)
def vur(id,tip=None):return ['vurgula',id]+([tip] if tip else [])
def solu(id):return ['soluklastir',id]
def canl(id):return ['canlandir',id]
def tasi(id,dx,dy):return ['tasi',id,dx,dy]
def renk(id,r=None,d=None):return ['renklendir',id,r]+([d] if d else [])
def sil(id):return ['sil',id]
class Sahne:
    def __init__(s,baslik):s.v={'baslik':baslik,'adim':[]};s.l=s.v['adim']
    def a(s,de,*yap,oku=None):
        x={'de':de}
        if oku:x['oku']=oku
        if yap:x['yap']=[list(y) for y in yap]
        s.l.append(x);return s
    def _q(s,ad,kok,sik,dogru,neden,evet,okuKok=None):
        n=list(neden);n.insert(dogru,None);s.v[ad]={'kok':kok,'sik':sik,'dogru':dogru,'neden':n,'evet':evet,**({'okuKok':okuKok} if okuKok else {})}
    # neden: yalnız iki yanlış şıkkın açıklaması, sırayla
    def soru(s,*a,**k):s._q('soru',*a,**k);s.v['yine']=[];s.l=s.v['yine'];return s
    def soru2(s,*a,**k):s._q('soru2',*a,**k);return s
class Ders:
    def __init__(s,konu,ad,boy=None):s.v={'konu':konu,'ad':ad,**({'boy':boy} if boy else {}),'sahne':[]}
    def sahne(s,b):x=Sahne(b);s.v['sahne'].append(x.v);return x
    def kaydet(s):
        with open(f"{KOK}/icerik/ders-{s.v['konu']}.json",'w') as f:json.dump(s.v,f,ensure_ascii=False,separators=(',',':'))
