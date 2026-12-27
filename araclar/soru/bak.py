"""Bir konunun yeni şekillerini ve canlı şekillerini yan yana tek resme dizer: python3 araclar/soru/bak.py <konu> [hepsi | kor]
kor: yalnız yeni soruların kendi şekilleri, çözüm adımları olmadan (ikinci göz için).
Çıktı: /tmp/bak/<konu>-1.png, -2.png ... (cairosvg ve Pillow gerekir)"""
import cairosvg, glob, io, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); id = sys.argv[1]; os.makedirs('/tmp/bak', exist_ok=True)
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['node', 'araclar/soru/svgler.mjs', id, d] + sys.argv[2:3], cwd=KOK, check=True)
    f = sorted(glob.glob(d + '/*.svg')); g = 360; kol = 4; yt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12); S = []; W = None
    def kapat():
        if W: W['r'].crop((0, 0, kol*(g+8), max(W['h']))).save(f'/tmp/bak/{id}-{len(S)}.png'); print(f'/tmp/bak/{id}-{len(S)}.png')
    for p in f:
        try: im = Image.open(io.BytesIO(cairosvg.svg2png(url=p, output_width=g, background_color='white'))).convert('RGB')
        except Exception as e: print('açılamadı', os.path.basename(p), e); continue
        if not W or min(W['h']) + im.height + 24 > 1500:
            kapat(); W = {'r': Image.new('RGB', (kol*(g+8), 1500), '#c9ccd6'), 'h': [0]*kol}; S.append(1)
        k = W['h'].index(min(W['h'])); x, y = k*(g+8), W['h'][k]; ImageDraw.Draw(W['r']).text((x+4, y+3), os.path.basename(p)[4:-4], fill='#a00', font=yt); W['r'].paste(im, (x, y+20)); W['h'][k] += im.height + 28
    kapat()
