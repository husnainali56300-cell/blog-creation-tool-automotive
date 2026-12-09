"""Fact lock: run BEFORE writing, and again on the finished post.

python verify_facts.py <facts.json> [--fetch] [--post blog-post.md --stop "## Sources"]

facts.json: {"raw": [source names read with page scripts kept], "dir": "sources folder", "sources": {name: url}, "facts": [{"claim", "source", "find": regex or "absent": regex}], "derived": {"230": "5,060 - 4,830"}}
--fetch downloads every source again. A fact passes only if its regex is found in the source's text.
--post fails on any number in the post that no passed fact (or listed subtraction) contains.
"""
import html
import json
import os
import re
import subprocess
import sys
import time


def text(path, raw=False):
    if path.endswith(".pdf"):
        out = subprocess.run(["pdftotext", "-raw", "-enc", "UTF-8", path, "-"], capture_output=True).stdout.decode("utf8", "replace")
    else:
        out = open(path, encoding="utf8", errors="replace").read()
        if not raw:  # raw: keep page data in scripts (offer prices and end dates load from it)
            out = re.sub(r"<(script|style|svg|noscript)\b.*?</\1>", " ", out, flags=re.S)
        else:
            out = out.replace('\\"', '"')
        out = html.unescape(re.sub(r"<[^>]+>", " ", out))
    return re.sub(r"\s+", " ", out).replace("’", "'")


def numbers(s):
    return set(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", s))


cfg_path = sys.argv[1]
cfg = json.load(open(cfg_path, encoding="utf8"))
folder = os.path.join(os.path.dirname(cfg_path), cfg["dir"])
os.makedirs(folder, exist_ok=True)
files = {n: os.path.join(folder, n + (".pdf" if ".pdf" in u else ".html")) for n, u in cfg["sources"].items()}
bad = 0
if "--fetch" in sys.argv:
    for n, u in cfg["sources"].items():
        r = subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0", "-m", "90", "-o", files[n], "-w", "%{http_code}", u], capture_output=True, text=True)
        if r.stdout != "200":
            print("FETCH FAIL", r.stdout, u)
            bad += 1
        time.sleep(1.5)
cache = {n: text(p, n in cfg.get("raw", [])) for n, p in files.items()}
ok_numbers = set()
for f in cfg["facts"]:
    if "absent" in f:  # a claim that the source does NOT say something
        hit = len(cache[f["source"]]) > 500 and not re.search(f["absent"], cache[f["source"]], re.I)
    else:
        hit = re.search(f["find"], cache[f["source"]], re.I)
    if hit:
        ok_numbers |= numbers(f["claim"])
    else:
        bad += 1
    print("PASS" if hit else "FAIL", "|", f["claim"], "|", f["source"])
print(len(cfg["facts"]), "facts,", bad, "problems")
if "--post" in sys.argv:
    post = open(sys.argv[sys.argv.index("--post") + 1], encoding="utf8").read()
    if "--stop" in sys.argv:
        post = post.split(sys.argv[sys.argv.index("--stop") + 1])[0]
    post = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", post)
    post = re.sub(r"\]\([^)]*\)", "]", post)
    loose = sorted(numbers(post) - ok_numbers - set(cfg.get("derived", {})))
    print("numbers in post with no verified fact:", loose or "none")
    bad += len(loose)
sys.exit(1 if bad else 0)
