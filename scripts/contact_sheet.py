"""Contact sheet of a folder of photos. Usage: python contact_sheet.py <folder> <out.png>"""
import glob, sys
from PIL import Image, ImageDraw
fs = sorted(f for f in glob.glob(sys.argv[1] + "/*") if f.lower().endswith((".avif", ".jpg", ".png")))
W, H, C = 480, 330, 4
S = Image.new("RGB", (C * W, (len(fs) + C - 1) // C * H), "white")
d = ImageDraw.Draw(S)
for i, f in enumerate(fs):
    im = Image.open(f).convert("RGB")
    w, h = im.size
    im.thumbnail((W - 8, H - 30))
    S.paste(im, (i % C * W, i // C * H))
    d.text((i % C * W + 4, i // C * H + H - 24), f"{f.replace(chr(92), '/').split('/')[-1][:44]} {w}x{h}", fill="black")
S.save(sys.argv[2])
