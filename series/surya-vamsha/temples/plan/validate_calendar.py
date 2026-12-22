import json, collections, sys
P = "/home/user/YTSKILL/series/surya-vamsha/temples/plan/calendar.json"
d = json.load(open(P, encoding="utf-8"))
MIX = {1:"series",2:"temple",3:"fact",4:"series",5:"quiz",6:"legend",7:"ritual",8:"series",9:"myth_or_fact",10:"cliff"}
KEYS = ["id","day","slot","format","series","part","parts","temple_no","temple","topic"]
err = []
if len(d) != 300: err.append(f"count {len(d)}")
ids = [x["id"] for x in d]
if len(set(ids)) != len(ids): err.append("duplicate ids")
for x in d:
    if list(x.keys()) != KEYS: err.append(f"{x['id']} keys")
    if x["id"] != f"d{x['day']:02d}-s{x['slot']:02d}": err.append(f"{x['id']} id mismatch")
    if MIX[x["slot"]] != x["format"]: err.append(f"{x['id']} format {x['format']}")
    if not x["temple"] or not x["topic"]: err.append(f"{x['id']} empty")
    if x["format"] != "series" and (x["series"] or x["part"] or x["parts"]): err.append(f"{x['id']} stray series")
    if x["format"] != "temple" and x["temple_no"]: err.append(f"{x['id']} stray temple_no")
per_day = collections.Counter(x["day"] for x in d)
if sorted(per_day) != list(range(1,31)) or set(per_day.values()) != {10}: err.append("10 per day failed")
for day in range(1,31):
    if sorted(x["slot"] for x in d if x["day"]==day) != list(range(1,11)): err.append(f"day {day} slots")
ser = collections.defaultdict(list)
for x in sorted(d, key=lambda x:(x["day"],x["slot"])):
    if x["format"]=="series": ser[x["series"]].append(x)
if len(ser) != 18: err.append(f"{len(ser)} series")
for t, xs in ser.items():
    if [x["part"] for x in xs] != [1,2,3,4,5] or any(x["parts"]!=5 for x in xs): err.append(f"series parts {t}")
    if len({x["slot"] for x in xs})!=1 or [x["day"] for x in xs] != list(range(xs[0]["day"], xs[0]["day"]+5)): err.append(f"series not consecutive {t}")
tn = [(x["day"],x["temple_no"]) for x in d if x["format"]=="temple"]
if sorted(n for _,n in tn) != list(range(1,31)) or any(a!=b for a,b in tn): err.append("temple_no")
if len({x["topic"] for x in d}) != 300: err.append("duplicate topics")
print("OK" if not err else "\n".join(err))
print("series:", len(ser), "| distinct temple strings:", len({x['temple'] for x in d}))
sys.exit(1 if err else 0)
