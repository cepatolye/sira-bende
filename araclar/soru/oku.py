"""Bir konunun sorularını okunur biçimde basar: python3 araclar/soru/oku.py <konu | deneme-NN> [--svg] [--kor] [--yeni] [--id=h13,h14]
--svg: şekillerin kaynağını da yazar · --kor: cevap, tuzak, çözüm ve ipucu yazılmaz (ikinci çözüm için) · --yeni: yalnız yeni sorular"""
import json, os, re, sys
IC = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'icerik'); id = sys.argv[1]; F = sys.argv[2:]
def oku(f):
    y = os.path.join(IC, f + '.json'); return json.load(open(y, encoding='utf8')) if os.path.exists(y) else None
def sv(s): return s if '--svg' in F else 'şekildeki yazılar: ' + ' | '.join(re.findall(r'<(?:text|tspan)[^>]*>([^<]+)<', s))
S = [q for l in oku(id)['ders'].values() for q in l] if id.startswith('deneme') else oku(id)['sorular'] + (oku('havuz-' + id) or {'sorular': []})['sorular']
for f in F:
    if f.startswith('--id='): S = [q for q in S if any(q['id'].endswith(x) for x in f[5:].split(','))]
if '--yeni' in F: S = [q for q in S if q.get('y')]
kor = '--kor' in F
for q in S:
    print(f"\n### {q['id']} ({q['basamak']}. basamak{', ' + q['rol'] if q.get('rol') and not kor else ''})")
    if q.get('metin'): print(q['metin'])
    if q.get('sekil'): print('[ŞEKİL]', sv(q['sekil']))
    print('KÖK:', q['kok'])
    if q.get('sik'):
        for i, s in enumerate(q['sik']):
            print(f"  {i}) {s}" + ('' if kor else '   ✓' if i == q['dogru'] else f"   ✗ {q['tuzak'][i]}"))
            if q.get('sikSekil'): print('     [ŞIK ŞEKLİ]', sv(q['sikSekil'][i]))
    elif not kor: print('  CEVAP:', q['cevap'])
    if not kor: print('ÇÖZÜM:', ' // '.join(q['cozum']))
