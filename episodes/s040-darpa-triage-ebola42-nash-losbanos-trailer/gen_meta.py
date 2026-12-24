import json,re
src=open('shorts_spec.py').read(); ns={}
exec(re.search(r"META = \{.*?\n\}\n", src, re.S).group(0), ns); M=ns['META']
titles=re.findall(r'title="([^"]+#shorts)"', src)
for i,k in enumerate(["s1","s2","s3","s4"]):
    if k=="s4" and "TODO" in M[k]["desc"]: continue
    m=M[k]; d={"channel":"keptalive","title":titles[i],"description":m["desc"],"tags":m["tags"],"categoryId":"27","publishAt":m["at"],"type":"short"}
    if k=="s4": d["long_run"]=m["long_run"]   # EP 28 long: confirm the relay run id before upload (orchestrator)
    assert len(d["title"])<=60,(k,len(d["title"]))
    assert len(d["description"])<5000
    json.dump(d,open(f"meta_{k}.json","w"),indent=1)
    print(k,d["title"],len(d["title"]),d["publishAt"])
