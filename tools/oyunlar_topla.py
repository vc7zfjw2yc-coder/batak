"""Oyunlar uygulamasının dosyalarını toplar (Okey + Pişti + Batak).
Kullanım: python3 tools/oyunlar_topla.py OKEY_KLASORU PISTI_KLASORU CIKIS_KLASORU
Çıkış: CIKIS/yonetici ve CIKIS/oyuncu (her birinde menü + okey/ pisti/ batak/)"""
import os, shutil, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
okey, pisti, out = sys.argv[1], sys.argv[2], sys.argv[3]
src = {'okey': okey, 'pisti': pisti, 'batak': R}
for tip in ['yonetici', 'oyuncu']:
    d = os.path.join(out, tip)
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    menu = open(os.path.join(R, 'oyunlar/www/index.html'), encoding='utf-8').read()
    if tip == 'oyuncu':
        menu = menu.replace('<title>Oyunlar</title>', '<title>Oyunlar Oyuncu</title>')
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(menu)
    shutil.copy(os.path.join(R, 'oyunlar/www/oyunlar.js'), d)
    shutil.copy(os.path.join(R, 'oyunlar/icons', 'icon-512.png' if tip == 'yonetici' else 'icon-oyuncu-512.png'), os.path.join(d, 'icon-512.png'))
    for g, base in src.items():
        gd = os.path.join(d, g); os.makedirs(gd)
        sd = base if tip == 'yonetici' else os.path.join(base, 'oyuncu')
        html = open(os.path.join(sd, 'index.html'), encoding='utf-8').read()
        assert '</body>' in html, g
        html = html.replace('</body>', '<script src="../oyunlar.js"></script>\n</body>', 1)
        open(os.path.join(gd, 'index.html'), 'w', encoding='utf-8').write(html)
        for f in ['icon-512.png', 'icon-180.png', 'manifest.json']:
            if os.path.exists(os.path.join(sd, f)): shutil.copy(os.path.join(sd, f), gd)
print('Oyunlar toplandı:', out)
