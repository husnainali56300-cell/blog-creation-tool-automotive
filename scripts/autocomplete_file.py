import json,sys,time,urllib.parse,urllib.request
for s in open(sys.argv[1]).read().splitlines():
    u="https://suggestqueries.google.com/complete/search?client=firefox&gl=au&hl=en-AU&q="+urllib.parse.quote(s)
    try:
        d=json.loads(urllib.request.urlopen(u,timeout=15).read().decode("utf8","replace"))
        print(s,"->"," | ".join(x for x in d[1] if x!=s))
    except Exception as e: print(s,"ERR",e)
    time.sleep(1.2)
