"""Crop, label (outlined pill, lower right) and export the roadside images. Usage: python make_images_roadside.py <photo folder> <post folder>"""
import os
import sys
import zipfile

from PIL import Image, ImageDraw, ImageFont, ImageOps

SRC, OUT = sys.argv[1], sys.argv[2]
JOBS = [
    ("d_road__yltz0ecyu59izvuhlrv115cuo6zn.jpg", "01-hyundai-coastal-track", None, (0.8, 0.5)),
    ("pages_genuine-service__783cgkisgsgbl66gblu3mjmwff5x.jpg", "04-technician-wheel-removed", None, (0.5, 0.9)),
    ("pages_hybrid__cn1lkxjnxfiuf83zgxlokj1tb04c.jpg", "02-hyundai-santa-fe-nullarbor", "Hyundai Santa Fe, Nullarbor", (0.55, 0.75)),
    ("pages_hybrid__iit3w1ht3tdaz3wk7wlfdtqi6ik6.jpg", "03-hyundai-santa-fe-paddock", "Hyundai Santa Fe", (0.65, 0.75)),
]
for d in ("jpeg", "webp"):
    os.makedirs(f"{OUT}/{d}", exist_ok=True)
for src, name, label, centre in JOBS:
    im = ImageOps.fit(Image.open(f"{SRC}/{src}").convert("RGB"), (1200, 675), Image.LANCZOS, centering=centre)
    if label:
        d = ImageDraw.Draw(im)
        f = ImageFont.truetype("C:/Windows/Fonts/seguisb.ttf", 24)
        w = int(d.textlength(label, f)) + 56
        box = (1200 - w - 28, 675 - 78, 1200 - 28, 675 - 26)
        d.rounded_rectangle(box, radius=26, fill=(16, 22, 26), outline="white", width=3)
        d.text((box[0] + 28, box[1] + 10), label, font=f, fill="white")
    im.save(f"{OUT}/jpeg/{name}.jpg", quality=88)
    q = 86
    while True:
        im.save(f"{OUT}/webp/{name}.webp", quality=q, method=6)
        if os.path.getsize(f"{OUT}/webp/{name}.webp") < 195000:
            break
        q -= 4
    print(name, os.path.getsize(f"{OUT}/webp/{name}.webp"), "q", q)
