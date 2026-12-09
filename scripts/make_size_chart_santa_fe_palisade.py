"""Size chart from Hyundai's spec sheets (zero-based bars). Usage: python make_size_chart_santa_fe_palisade.py <post folder> <file name without extension>"""
import sys

from PIL import Image, ImageDraw, ImageFont

OUT, NAME = sys.argv[1], sys.argv[2]
ROWS = [("Length", 4830, 5060), ("Width", 1900, 1980), ("Height with roof rails", 1770, 1805)]
G, GB = "C:/Windows/Fonts/georgia.ttf", "C:/Windows/Fonts/georgiab.ttf"
f = lambda p, s: ImageFont.truetype(p, s)
SF, PA, INK = (176, 98, 58), (29, 78, 89), (36, 38, 42)
im = Image.new("RGB", (1200, 675), (250, 247, 241))
d = ImageDraw.Draw(im)
d.text((60, 40), "How much bigger is the Palisade?", font=f(GB, 38), fill=INK)
d.text((60, 92), "Exterior size in millimetres", font=f(G, 22), fill=(90, 92, 96))
for x, colour, name in ((760, SF, "Santa Fe"), (920, PA, "Palisade Elite")):
    d.rectangle((x, 96, x + 22, 118), fill=colour)
    d.text((x + 32, 94), name, font=f(G, 21), fill=INK)
X0, FULL = 60, 900  # pixels for the longest bar
y = 150
for label, a, b in ROWS:
    d.text((X0, y), label, font=f(GB, 22), fill=INK)
    for i, (v, colour) in enumerate(((a, SF), (b, PA))):
        top = y + 34 + i * 46
        w = round(FULL * v / 5060)
        d.rectangle((X0, top, X0 + w, top + 38), fill=colour)
        d.text((X0 + w + 14, top + 5), f"{v:,}", font=f(GB, 24), fill=INK)
    y += 155
d.text((60, 630), "Source: Hyundai Australia, Santa Fe MY26 and Palisade August 2026 specification sheets", font=f(G, 17), fill=(90, 92, 96))
im.save(f"{OUT}/jpeg/{NAME}.jpg", quality=92)
im.save(f"{OUT}/webp/{NAME}.webp", quality=88, method=6)
