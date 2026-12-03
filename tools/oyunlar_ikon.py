"""Oyunlar (Okey + Pişti + Batak) iPhone ikonu."""
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def font(sz):
    p = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()
def piece(base, x, y, w, h, txt, col, ang, tile=False):
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=int(w * .12), fill=(255, 250, 236) if not tile else (250, 240, 214), outline=(150, 130, 90), width=max(2, w // 50))
    f = font(int(w * (.5 if tile else .42))); bb = d.textbbox((0, 0), txt, font=f)
    d.text(((w - (bb[2] - bb[0])) / 2 - bb[0], (h - (bb[3] - bb[1])) / 2 - bb[1] - (h * .08 if tile else 0)), txt, font=f, fill=col)
    if tile: d.ellipse([w * .4, h * .72, w * .6, h * .72 + w * .2], fill=col)
    c = c.rotate(ang, expand=True, resample=Image.BICUBIC)
    base.alpha_composite(c, (int(x - c.width / 2), int(y - c.height / 2)))
S = 1024
im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im)
for r in range(S, 0, -4):
    t = r / S; col = tuple(int(a * (1 - t) + b * t) for a, b in zip((52, 66, 120), (14, 18, 34))) + (255,)
    d.ellipse([S / 2 - r, S * .42 - r, S / 2 + r, S * .42 + r], fill=col)
piece(im, S * .30, S * .52, 300, 420, 'A♠', (25, 25, 30), 16)
piece(im, S * .70, S * .52, 300, 420, 'K♥', (200, 30, 40), -16)
piece(im, S * .50, S * .47, 270, 380, '7', (30, 90, 200), 0, tile=True)
os.makedirs(os.path.join(R, 'oyunlar/ios/Assets.xcassets/AppIcon.appiconset'), exist_ok=True)
im.convert('RGB').save(os.path.join(R, 'oyunlar/ios/Assets.xcassets/AppIcon.appiconset/icon-1024.png'))
print('Oyunlar ikonu üretildi')
