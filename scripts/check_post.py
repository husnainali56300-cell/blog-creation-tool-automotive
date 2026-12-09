"""Stage 12 text checks on an exported post. Usage: python check_post.py <blog-post.md> [--stop "## Where to find us"]"""
import re, sys
s = open(sys.argv[1], encoding="utf8").read()
stop = sys.argv[sys.argv.index("--stop") + 1] if "--stop" in sys.argv else None
body = s.split(stop)[0] if stop else s
plain = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", body)
plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", plain)
words = re.findall(r"[A-Za-z0-9$][\w$,.'%/-]*", plain)
print("article words:", len(words))
print("bold:", [b for b in re.findall(r"\*\*(.+?)\*\*", body)])
gap = None
for m in re.finditer(r"(?<!!)\[([^\]]+)\]\((https[^)]+)\)", body):
    n = len(re.findall(r"\S+", re.sub(r"\([^)]*\)|[*#|]", " ", body[: m.start()])))
    print("link", m.group(1), m.group(2), "gap", None if gap is None else n - gap)
    gap = n
print("images:", len(re.findall(r"!\[", body)))
for pat in ["—", "–", ";", r"\b(tire|color|trunk|hood|gas|truck|center|miles)\b", "New Zealand", r"\b(RACV|Toyota|Kia|Ford|Mazda)\b", r"\bvery\b|\breally\b"]:
    hits = re.findall(".{20}" + pat + ".{10}", body)
    if hits: print("CHECK", pat, hits[:3])
for p in re.split(r"\n\s*\n", plain):
    if not p.lstrip().startswith(("|", "#", "-", ">")):
        for sent in re.split(r"(?<=[.?]) ", p):
            if len(sent.split()) > 27: print("LONG", len(sent.split()), sent[:90])
        if len(p.split()) > 80: print("PARA", len(p.split()), p[:60])
