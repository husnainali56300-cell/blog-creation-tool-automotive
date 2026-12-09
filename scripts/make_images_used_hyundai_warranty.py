"""Crop and export the used Hyundai warranty images, plain, no labels. Usage: python make_images_used_hyundai_warranty.py <photo folder> <post folder>"""
import os
import sys
import zipfile

from PIL import Image, ImageOps

SRC, OUT = sys.argv[1], sys.argv[2]
JOBS = [
    ("pages_hybrid__vtl2n4yexeu1bacq1a9oc2mul15i.jpg", "01-hyundai-tucson-paddock", (0.5, 0.75)),
    ("pages_genuine-service__w7non2cw6lag4kpnw24dmyzmr2fl.jpg", "02-technician-checking-engine-bay", (0.5, 0.15)),
    ("pages_hyundai-bluelink__yt2nzmg9n50nqsluvt4g9pa88t4s.jpg", "03-hyundai-bluelink-phone", (0.7, 0.5)),
    ("pages_pre-paid-service-plan__pl93cgjj84nzcbcr58l14oah0v23.jpg", "04-hyundai-key-handover", (0.65, 0.5)),
]
for d in ("jpeg", "webp"):
    os.makedirs(f"{OUT}/{d}", exist_ok=True)
for src, name, centre in JOBS:
    im = ImageOps.fit(Image.open(f"{SRC}/{src}").convert("RGB"), (1200, 675), Image.LANCZOS, centering=centre)
    im.save(f"{OUT}/jpeg/{name}.jpg", quality=88)
    q = 86
    while True:
        im.save(f"{OUT}/webp/{name}.webp", quality=q, method=6)
        if os.path.getsize(f"{OUT}/webp/{name}.webp") < 195000:
            break
        q -= 4
    print(name, os.path.getsize(f"{OUT}/webp/{name}.webp"), "q", q)
with zipfile.ZipFile(f"{OUT}/used-hyundai-warranty-checks-webp.zip", "w") as z:
    for name in sorted(os.listdir(f"{OUT}/webp")):
        z.write(f"{OUT}/webp/{name}", name)
