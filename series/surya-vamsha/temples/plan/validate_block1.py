import json,re,sys
P="/home/user/YTSKILL/series/surya-vamsha/temples/plan/"
cal=json.load(open(P+"calendar.json")); b=json.load(open(P+"block1.json"))
exp=[r["id"] for r in cal if r["day"]<=6]
err=[]
if len(b)!=60: err.append("count %d"%len(b))
if [r["id"] for r in b]!=exp: err.append("ids mismatch")
wc=lambda t: len(t.split())
keys="id day slot format series part parts temple_no temple badge hook_text cards end_text narration caption hashtags pinned_comment sources claim_type".split()
prev_end=None; prev_last=None
for r in b:
  i=r["id"]
  if list(r)!=keys: err.append(i+" keys")
  if wc(r["hook_text"])>8: err.append(i+" hook %d"%wc(r["hook_text"]))
  if not 5<=len(r["cards"])<=7: err.append(i+" ncards")
  for c in r["cards"]:
    if wc(c)>14: err.append(i+" card %d: %s"%(wc(c),c))
  if wc(r["end_text"])>7: err.append(i+" end %d"%wc(r["end_text"]))
  n=wc(r["narration"])
  if not 50<=n<=75: err.append(i+" narr %d"%n)
  if re.search(r"\d",r["narration"]): err.append(i+" digit in narration")
  if "Follow" not in r["narration"].split("।")[-2]: err.append(i+" last sentence no follow")
  last=r["narration"].strip().split("।")[-2]
  if last==prev_last: err.append(i+" same follow line as prev")
  if r["end_text"]==prev_end: err.append(i+" same end as prev")
  prev_last=last; prev_end=r["end_text"]
  if not 8<=len(r["hashtags"])<=12 or "#मंदिरोंकेरहस्य" not in r["hashtags"]: err.append(i+" tags")
  if len(set(r["hashtags"]))!=len(r["hashtags"]): err.append(i+" dup tags")
  txt=" ".join(r["cards"])+r["hook_text"]+r["end_text"]
  hasnum=bool(re.search(r"\d",re.sub(r"(भाग \d/\d|मंदिर #\d+|#\d+)","",txt)))
  if not 1<=len(r["sources"])<=3: err.append(i+" nsources")
  if hasnum and not r["sources"]: err.append(i+" number w/o source")
  if "?" not in r["caption"].split("\n")[-2] or not r["caption"].split("\n")[-1].startswith("Follow"): err.append(i+" caption shape")
  if r["claim_type"] not in("verified","legend","mixed"): err.append(i+" claim")
  if "नमस्ते" in r["hook_text"]+r["narration"][:20]: err.append(i+" namaste")
print("\n".join(err) or "ALL OK")
