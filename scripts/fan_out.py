"""Query fan-out from Google Australia autocomplete. Run per topic, before the outline.

python fan_out.py "<main keyword>" ["<shorter rephrasing>" ...]
Prints the real searches found, by fan-out type. Other countries are dropped; rival brands and unsourced questions are dropped by hand.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request

FORMS = {
    "rephrasing": ["{k}"],
    "question": ["does {k}", "how {k}", "what {k}", "when {k}", "can {k}", "is {k}", "why {k}"],
    "attribute": ["{k} cost", "{k} size", "{k} included"],
    "situation": ["{k} for", "{k} without", "{k} if"],
    "freshness": ["{k} 2026"],
    "comparison": ["{k} vs", "{k} or"],
    "local and buying": ["{k} australia", "{k} melbourne"],
}
ABROAD = re.compile(r"\b(uk|usa?|united states|america|canada|india|nz|new zealand|ireland|south africa|pakistan|uae|dubai|malaysia|philippines|singapore|germany|europe|egypt|nigeria|kenya|saudi|qatar|trunk|msrp|mpg|tires?)\b", re.I)
assert ABROAD.search("hyundai warranty uk") and not ABROAD.search("hyundai warranty australia used car")


def suggest(q):
    u = "https://suggestqueries.google.com/complete/search?client=firefox&gl=au&hl=en-AU&q=" + urllib.parse.quote(q)
    return json.loads(urllib.request.urlopen(u, timeout=15).read().decode("utf8", "replace"))[1]


if __name__ == "__main__":
    seen, failed = set(), 0
    for kind, forms in FORMS.items():
        found = []
        for q in [f.format(k=k) for k in sys.argv[1:] for f in forms]:
            try:
                for s in suggest(q):
                    if s not in seen and not ABROAD.search(s):
                        seen.add(s)
                        found.append(s)
            except Exception as e:
                failed += 1
                print("ERR", q, e)
            time.sleep(0.8)
        print(f"[{kind}]", " | ".join(found) or "none found")
    print(len(seen), "searches,", failed, "failed requests")
    sys.exit(1 if failed else 0)
