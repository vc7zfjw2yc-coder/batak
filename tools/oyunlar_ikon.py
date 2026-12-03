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
def icon(S, c1, c2):
    k = S / 1024
    im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im)
    for r in range(S, 0, -max(1, int(4 * k))):
        t = r / S; col = tuple(int(a * (1 - t) + b * t) for a, b in zip(c1, c2)) + (255,)
        d.ellipse([S / 2 - r, S * .42 - r, S / 2 + r, S * .42 + r], fill=col)
    piece(im, S * .30, S * .52, int(300 * k), int(420 * k), 'A♠', (25, 25, 30), 16)
    piece(im, S * .70, S * .52, int(300 * k), int(420 * k), 'K♥', (200, 30, 40), -16)
    piece(im, S * .50, S * .47, int(270 * k), int(380 * k), '7', (30, 90, 200), 0, tile=True)
    return im
def banner(c1, c2, label):
    W, H = 320, 180; b = Image.new('RGBA', (W, H), c2 + (255,)); b.alpha_composite(icon(H, c1, c2), (0, 0)); d = ImageDraw.Draw(b)
    d.text((172, 50), 'Oyunlar', font=font(34), fill=(255, 210, 122))
    if label: d.text((176, 100), label, font=font(22), fill=(255, 255, 255))
    return b.convert('RGB')
Y = ((52, 66, 120), (14, 18, 34)); P = ((186, 104, 44), (52, 24, 10))
O = os.path.join(R, 'oyunlar')
for cols, name, res, ios, label in [(Y, 'icon-512.png', 'main', 'Yonetici', ''), (P, 'icon-oyuncu-512.png', 'oyuncu', 'Oyuncu', 'Oyuncu')]:
    os.makedirs(os.path.join(O, 'icons'), exist_ok=True)
    icon(512, *cols).convert('RGB').save(os.path.join(O, 'icons', name))
    a = os.path.join(O, 'ios', ios, 'Assets.xcassets/AppIcon.appiconset'); os.makedirs(a, exist_ok=True)
    icon(1024, *cols).convert('RGB').save(os.path.join(a, 'icon-1024.png'))
    rb = os.path.join(O, 'android/app/src', res, 'res')
    for q, sz in [('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
        os.makedirs(os.path.join(rb, 'mipmap-' + q), exist_ok=True); icon(sz, *cols).convert('RGB').save(os.path.join(rb, 'mipmap-' + q, 'ic_launcher.png'))
    os.makedirs(os.path.join(rb, 'drawable-xhdpi'), exist_ok=True); banner(*cols, label).save(os.path.join(rb, 'drawable-xhdpi', 'banner.png'))
print('Oyunlar ikonları üretildi')
