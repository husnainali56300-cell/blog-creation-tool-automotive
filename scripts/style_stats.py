"""Style statistics per post: sentence length spread, paragraph length, dealer voice, contractions.
Usage: python style_stats.py <post.md> [...]   (tables, headings, images, lists and FAQ-only lines are skipped)"""
import re, statistics as st, sys

for f in sys.argv[1:]:
    s = open(f, encoding="utf8").read().split("\n---\n", 1)[-1]  # skip the research header on saved competitor pages
    s = re.split(r"\n## (?:Sources|Frequently Asked|.*Frequently Asked)", s)[0]
    paras = [p.strip() for p in s.split("\n\n")]
    paras = [re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", p) for p in paras
             if p and not p.startswith(("#", "|", "!", "-", "[", "*Extended", ">"))]
    text = " ".join(paras)
    sents = [x for x in re.split(r"(?<=[.?!])\s+(?=[A-Z\"'])", text) if len(x.split()) > 2]
    lens = [len(x.split()) for x in sents]
    words = text.split()
    we = len(re.findall(r"\b(we|we'd|we're|we'll|our|us)\b", text, re.I))
    contr = len(re.findall(r"\b\w+'(s|t|re|ll|d|ve)\b", text))
    plens = [len(p.split()) for p in paras]
    name = f.replace("\\", "/").split("/")[-2 if f.endswith("blog-post.md") else -1][:34]
    print(f"{name:34} words {len(words):5}  sent avg {st.mean(lens):4.1f} sd {st.pstdev(lens):4.1f} "
          f"short<8 {sum(l < 8 for l in lens) / len(lens):4.0%} long>30 {sum(l > 30 for l in lens) / len(lens):4.0%}  "
          f"para avg {st.mean(plens):4.1f}  we/our per 1k {we * 1000 / len(words):4.1f}  contractions/1k {contr * 1000 / len(words):4.1f}")
