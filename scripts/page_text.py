import sys,re,html
for f in sys.argv[1:]:
    s=open(f,encoding='utf8',errors='replace').read()
    t=re.search(r'<title>(.*?)</title>',s,re.S)
    s=re.sub(r'<(script|style|svg|noscript|nav|footer)\b.*?</\1>',' ',s,flags=re.S)
    s=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' | ',s)))
    s=re.sub(r'(\| *)+','| ',s)
    print('=====',f,t and t.group(1)); print(s[:2600])
