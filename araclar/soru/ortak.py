"""Havuz sorusu ve çözüm anlatımı yazma yardımcıları. Rehber: belgeler/COZUM-ANLATIMI.md
Örnek:
  from ortak import *
  k = Konu('basinc')
  k.anlat('basinc-01', ne='...', bak=['...'], adim=[A('kâğıda yazılan', 'açıklaması', can=['denge', [...]])], ornek=O('soru', ['satır'], 'sonuç'), akil='...')
  k.soru(b=4, metin='...', kok='...', sik=['DOĞRU', 'yanlış 1', 'yanlış 2', 'yanlış 3'], tuzak=['1 neden', '2 neden', '3 neden'],
         ipucu=['', ''], cozum=['', ''], sure=100, sekil=SVG(...), kontrol=('js ifadesi', sonuc), ne='', bak=[], adim=[...], ornek=O(...), akil='')
  k.yaz()
Doğru şık hep ilk yazılır; yeri burada dengeli dağıtılır (uygulama zaten karıştırır)."""
import json, math, os, subprocess, sys
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IC = os.path.join(KOK, 'icerik')
# ---- şekil parçaları (yalnız izinli sınıflar) ----
def n(v):
    s = f'{v:.1f}'.rstrip('0').rstrip('.') if isinstance(v, float) else str(v)
    return '0' if s in ('-0', '') else s
def esc(s): return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def T(x, y, s, fs=13, a='middle', b=0): return f"<text class='c-yazi' x='{n(x)}' y='{n(y)}' font-size='{fs}' text-anchor='{a}'" + (" font-weight='700'" if b else '') + f">{esc(s)}</text>"
def L(x1, y1, x2, y2, c='cizgi', d=0): return f"<line class='c-{c}' x1='{n(x1)}' y1='{n(y1)}' x2='{n(x2)}' y2='{n(y2)}'" + (" stroke-dasharray='5 4'" if d else '') + "/>"
def P(pts, c='cizgi'): return f"<polygon class='c-{c}' points='" + ' '.join(f'{n(x)},{n(y)}' for x, y in pts) + "'/>"
def PL(pts, c='cizgi', d=0): return f"<polyline class='c-{c}' points='" + ' '.join(f'{n(x)},{n(y)}' for x, y in pts) + "'" + (" stroke-dasharray='5 4'" if d else '') + "/>"
def R(x, y, w, h, c='cizgi', rx=0): return f"<rect class='c-{c}' x='{n(x)}' y='{n(y)}' width='{n(w)}' height='{n(h)}'" + (f" rx='{rx}'" if rx else '') + "/>"
def C(x, y, r, c='cizgi'): return f"<circle class='c-{c}' cx='{n(x)}' cy='{n(y)}' r='{n(r)}'/>"
def E(x, y, rx, ry, c='cizgi'): return f"<ellipse class='c-{c}' cx='{n(x)}' cy='{n(y)}' rx='{n(rx)}' ry='{n(ry)}'/>"
def D(d, c='cizgi', k=0): return f"<path class='c-{c}' d='{d}'" + (" stroke-dasharray='5 4'" if k else '') + "/>"
def uc(x1, y1, x2, y2, c='cizgi', b=7):
    a = math.atan2(y2 - y1, x2 - x1)
    return PL([(x2 - b*math.cos(a - .45), y2 - b*math.sin(a - .45)), (x2, y2), (x2 - b*math.cos(a + .45), y2 - b*math.sin(a + .45))], c)
def OK(x1, y1, x2, y2, c='cizgi', d=0, b=7): return L(x1, y1, x2, y2, c, d) + uc(x1, y1, x2, y2, c, b)
def OLC(x1, y1, x2, y2, s, dx=0, dy=-5, a='middle', fs=13):
    """İki uçlu ölçü çizgisi ve yazısı."""
    return L(x1, y1, x2, y2, 'ince') + uc(x1, y1, x2, y2, 'ince', 5) + uc(x2, y2, x1, y1, 'ince', 5) + T((x1+x2)/2 + dx, (y1+y2)/2 + dy, s, fs, a)
def TABLO(x, y, gen, sat, h=24, fs=12):
    """gen: sütun genişlikleri, sat: satırlar (ilki başlık). Yüksekliği len(sat)*h."""
    s = ''; W = sum(gen)
    for i, r in enumerate(sat):
        s += R(x, y+i*h, W, h, 'dolu' if i == 0 else 'cizgi'); cx = x
        for j, (g, v) in enumerate(zip(gen, r)):
            if j: s += L(cx, y+i*h, cx, y+(i+1)*h, 'ince')
            s += T(cx+g/2, y+i*h+h/2+4, v, fs, b=1 if i == 0 or j == 0 else 0); cx += g
    return s
def KARELI(x0, y0, b, x1, x2, y1, y2):
    """Kareli zemin: (x0, y0) başlangıç noktası, b birim; x1..x2, y1..y2 aralığı."""
    return ''.join(L(x0+i*b, y0-y2*b, x0+i*b, y0-y1*b, 'ince') for i in range(x1, x2+1)) + ''.join(L(x0+x1*b, y0-j*b, x0+x2*b, y0-j*b, 'ince') for j in range(y1, y2+1))
def SVG(h, *p): return f"<svg viewBox='0 0 320 {n(h)}'>" + ''.join(p) + "</svg>"
# ---- anlatım parçaları ----
def A(yaz, de, can=None, k=None):
    d = {'yaz': yaz, 'de': de}
    if can: d['can'] = can
    if k: d['k'] = k
    return d
def O(soru, satir, sonuc): return {'soru': soru, 'satir': satir, 'sonuc': sonuc}
def kayit(ne, bak, adim, ornek, akil=None):
    d = {'ne': ne, 'bak': bak or [], 'adim': adim, 'ornek': ornek}
    if akil: d['akil'] = akil
    return d
def _oku(f):
    y = os.path.join(IC, f + '.json')
    return json.load(open(y, encoding='utf8')) if os.path.exists(y) else None
class Konu:
    """id: konu adı ('basinc') ya da deneme ('deneme-01'; yalnız anlat)."""
    def __init__(s, id):
        s.id = id; s.yeni = []; s.kayit = {}; h = _oku('havuz-' + id) or {'sorular': []}
        # Bu dosyayla daha önce yazılmış sorular (kaynak bir daha çalışınca) baştan yazılır; eski sorulara dokunulmaz.
        s.eski = [q for q in h['sorular'] if not q.get('y')]; s.no = len(s.eski)
    def anlat(s, id, ne, bak, adim, ornek, akil=None):
        assert id not in s.kayit, id; s.kayit[id] = kayit(ne, bak, adim, ornek, akil)
    def soru(s, b, kok, sik, tuzak, ipucu, cozum, sure, ne, bak, adim, ornek, akil=None, metin=None, sekil=None, sikSekil=None, kontrol=None):
        s.no += 1; i = s.no; id = f'{s.id}-h{i:02d}'; assert len(sik) == 4 and len(tuzak) == 3, (id, 'sik 4, tuzak 3 (yanlışlar için)')
        o = sum(map(ord, s.id)); yer = [2, 0, 3, 1, 1, 3, 0, 2][((i + o) * (3 if o % 2 else 5) + i // 4) % 8]; w = [1, 2, 3]
        if i % 3 == 0: w = [2, 3, 1]
        if i % 3 == 1: w = [3, 1, 2]
        w.insert(yer, 0); q = {'id': id, 'basamak': b, 'y': 1}
        if metin: q['metin'] = metin
        q['kok'] = kok
        if sekil: q['sekil'] = sekil
        q['sik'] = [str(sik[j]) for j in w]
        if sikSekil: q['sikSekil'] = [sikSekil[j] for j in w]
        q.update(dogru=yer, tuzak=[None if j == 0 else tuzak[j-1] for j in w], ipucu=ipucu, cozum=cozum, sure=sure)
        if kontrol: q['kontrol'] = {'ifade': kontrol[0], 'sonuc': kontrol[1]}
        s.yeni.append(q); s.kayit[id] = kayit(ne, bak, adim, ornek, akil)
    def yaz(s, denetle=True):
        j = lambda o, f: open(os.path.join(IC, f), 'w', encoding='utf8').write(json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('{"id"', '\n{"id"') + '\n')
        if s.yeni: j({'konu': s.id, 'sorular': s.eski + s.yeni}, f'havuz-{s.id}.json')
        e = (_oku('cozum-' + s.id) or {'anlat': {}})['anlat']; e.update(s.kayit)
        open(os.path.join(IC, f'cozum-{s.id}.json'), 'w', encoding='utf8').write('{"konu":"' + s.id + '","anlat":{\n' + ',\n'.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False, separators=(',', ':')) for k, v in sorted(e.items())) + '\n}}\n')
        print(s.id, len(s.yeni), 'yeni soru,', len(s.kayit), 'anlatım', ''.join('ABCD'[q['dogru']] for q in s.yeni))
        if denetle: sys.stdout.flush(); subprocess.run(['node', 'araclar/soru/denet.mjs', s.id], cwd=KOK)
