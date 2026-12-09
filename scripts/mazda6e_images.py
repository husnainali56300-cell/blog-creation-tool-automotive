"""Crop the chosen Traralgon Mazda photos to 1200x675 and add the label band (Mazda 6e vs CX-6e post)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
post = sys.argv[1]
src = os.path.join(post, 'candidates2')
picks = [  # (source file, output name, label or None)
    ('68_vlp-image-gallery-grid-1200x800-05.jpg', 'mazda-6e-red-hatchback-home-charger', None),
    ('75_460fg5fkx4n8x79v6ngio26c7b3k.jpg', 'mazda-6e-plugging-in-charge-cable', 'Mazda 6e'),
    ('83_nra4xf32zfhzoy0ny9bj5ngv1f7y.jpg', 'mazda-cx-6e-white-suv-on-road', 'Mazda CX-6e'),
    ('89_x6brwpvwvj84g9beatnvmmrzyto3.jpg', 'mazda-6e-dashboard-touchscreen-tan-trim', None),
    ('88_vkmaf2oyyb2bywjmabtp7t52legf.jpg', 'mazda-cx-6e-white-suv-rear-view', None),
]
font = ImageFont.truetype('C:/Windows/Fonts/trebucbd.ttf', 30)
for f, name, label in picks:
    im = Image.open(os.path.join(src, f)).convert('RGB')
    w, h = im.size
    if w / h > 16 / 9:
        nw = round(h * 16 / 9); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = round(w * 9 / 16); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = im.resize((1200, 675), Image.LANCZOS)
    if label:  # dark translucent band along the bottom, text left-aligned
        band = Image.new('RGBA', (1200, 64), (12, 14, 18, 170))
        d = ImageDraw.Draw(band)
        d.text((36, 32), label, font=font, fill=(255, 255, 255, 255), anchor='lm')
        base = im.convert('RGBA'); base.alpha_composite(band, (0, 675 - 64)); im = base.convert('RGB')
    q = 85
    while True:
        p = os.path.join(post, 'webp', name + '.webp'); im.save(p, 'WEBP', quality=q, method=6)
        if os.path.getsize(p) < 200_000 or q <= 50: break
        q -= 5
    im.save(os.path.join(post, 'jpeg', name + '.jpg'), 'JPEG', quality=88, optimize=True)
    kb = os.path.getsize(p) // 1024
    assert kb < 200 and Image.open(p).size == (1200, 675), name
    print(name, f'{kb} KB q{q}', 'label' if label else 'plain')
