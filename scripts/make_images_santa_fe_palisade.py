"""Crop, label and export the Santa Fe vs Palisade images. Usage: python make_images_santa_fe_palisade.py <photo folder> <post folder>"""
import os
import sys
import zipfile

from PIL import Image, ImageDraw, ImageFont, ImageOps

SRC, OUT = sys.argv[1], sys.argv[2]
# file, output name, label (None = plain), crop centre, add 'Overseas model shown' (lost in the crop)
JOBS = [
    ("127832.avif", "01-hyundai-palisade-family-driveway", None, (0.5, 0.68), False),
    ("159219.avif", "02-hyundai-palisade-second-third-row-seats", "Palisade rows two and three", (0.5, 0.5), False),
    ("127831.avif", "03-hyundai-santa-fe-hybrid-country-road", "Santa Fe Hybrid", (0.5, 0.56), False),
    ("PALISADE-Cargo-1920x720-D.jpg", "04-hyundai-palisade-boot-seats-folded", "Palisade boot", (0.5, 0.5), True),
]
SERIF = "C:/Windows/Fonts/georgia.ttf"
for d in ("jpeg", "webp"):
    os.makedirs(f"{OUT}/{d}", exist_ok=True)
for src, name, label, centre, overseas in JOBS:
    im = ImageOps.fit(Image.open(f"{SRC}/{src}").convert("RGB"), (1200, 675), Image.LANCZOS, centering=centre)
    d = ImageDraw.Draw(im)
    if label:
        a, b = ImageFont.truetype(SERIF, 25), ImageFont.truetype(SERIF, 16)
        sub = "Jefferson Hyundai"
        w = int(max(d.textlength(label, a), d.textlength(sub, b))) + 44
        d.rectangle((1200 - w, 0, 1200, 84), fill=(44, 47, 52))  # tab hanging from the top edge, right
        d.text((1200 - w + 22, 14), label, font=a, fill=(247, 244, 238))
        d.text((1200 - w + 22, 52), sub, font=b, fill=(205, 203, 198))
    if overseas:
        f = ImageFont.truetype(SERIF, 16)
        t = "Overseas model shown"
        d.text((1200 - 22 - d.textlength(t, f), 675 - 34), t, font=f, fill="white")
    im.save(f"{OUT}/jpeg/{name}.jpg", quality=88)
    q = 86
    while True:
        im.save(f"{OUT}/webp/{name}.webp", quality=q, method=6)
        if os.path.getsize(f"{OUT}/webp/{name}.webp") < 195000:
            break
        q -= 4
    print(name, os.path.getsize(f"{OUT}/webp/{name}.webp"), "q", q)
with zipfile.ZipFile(f"{OUT}/santa-fe-vs-palisade-webp.zip", "w") as z:
    for name in sorted(os.listdir(f"{OUT}/webp")):
        z.write(f"{OUT}/webp/{name}", name)
S = Image.new("RGB", (1220, 1080), "white")
for i, j in enumerate(JOBS):
    t = Image.open(f"{OUT}/jpeg/{j[1]}.jpg")
    t.thumbnail((600, 340))
    S.paste(t, (i % 2 * 610, i // 2 * 350))
S.save(f"{SRC}/../final_sheet.png")
