"""Save the newest Claude Docs export found in this session's transcript. Usage: python extract_doc_export.py <transcript.jsonl> <name starts with> <out file>"""
import base64, re, sys
best = None
for line in open(sys.argv[1], encoding="utf8"):
    if "bytes_b64" not in line:
        continue
    for m in re.finditer(r'\\"name\\":\\"([^\\"]+)\\".{0,1500}?\\"bytes_b64\\":\\"([A-Za-z0-9+/=]+)\\"', line):
        if m.group(1).startswith(sys.argv[2]):
            best = m
assert best, "no export found"
open(sys.argv[3], "wb").write(base64.b64decode(best.group(2)))
print(best.group(1))
