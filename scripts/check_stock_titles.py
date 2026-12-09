"""Count stock by grade and price from a saved dealer search page, and check title lengths.
Usage: python check_stock_titles.py <saved search page.html> <titles.txt>"""
import collections
import re
import sys

page = open(sys.argv[1], encoding="utf8", errors="replace").read()
page = re.sub(r"<script.*?</script>", "", page, flags=re.S)
text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "|", page))
text = re.sub(r"(\| *)+", "|", text)
rows = re.findall(
    r"\|Tucson\|([^|]*NX4[^|]*)\|(?:New\|)?(New|Demo|Used)\|[^$]*?Stock No: (\w+)\s*\|\s*([$][\d,]+)", text
)
counts = collections.Counter((grade.strip(), cond, price) for grade, cond, _, price in rows)
print(len(rows), "listings")
for key, n in sorted(counts.items()):
    print(n, key)
for title in open(sys.argv[2], encoding="utf8").read().splitlines():
    print(len(title), "OVER" if len(title) > 60 else "ok", title)
