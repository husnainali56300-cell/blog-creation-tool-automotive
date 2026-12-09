import urllib.request,urllib.parse,json,time
seeds="""ford ranger tremor vs
ford everest sport vs
ford everest tremor vs
ford everest v6 vs
ford ranger phev pro power
ford ranger phev vs
ford ranger phev charging
ford transit custom payload
ford transit custom trail vs
ford tourneo custom boot
ford mustang mach-e vs
ford mustang mach-e boot
ford mustang dark horse vs
ford ranger roof load
ford trailer brake controller
does ford ranger need adblue
ford ranger adblue
ford everest adblue
ford ranger beep
ford deep sleep mode
ford ranger oil change interval
ford everest child seat
ford everest boot space
ford everest wading
ford ranger wading depth
ford ranger drive modes
ford ranger cabin filter
ford everest cabin filter
ford zone lighting
ford pro trailer backup assist
ford ranger flexible rack
fordpass remote start
ford transit custom shelving
ford ranger wiper blades""".split("\n")
for s in seeds:
    u="https://suggestqueries.google.com/complete/search?client=firefox&gl=au&hl=en-AU&q="+urllib.parse.quote(s)
    try:
        d=json.loads(urllib.request.urlopen(u,timeout=15).read().decode("utf8","replace"))
        print(s,"->"," | ".join(x for x in d[1] if x!=s))
    except Exception as e: print(s,"ERR",e)
    time.sleep(1.5)
