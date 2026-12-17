import json, re, sys
cal = {e["id"]: e for e in json.load(open("calendar.json", encoding="utf-8"))}
B = json.load(open("block3.json", encoding="utf-8"))
want = [e["id"] for e in json.load(open("calendar.json", encoding="utf-8")) if 13 <= e["day"] <= 18]
errs = []
def wc(s): return len([w for w in s.split() if re.search(r"\w", w)])
if len(B) != 60: errs.append(f"count {len(B)}")
if [r["id"] for r in B] != want: errs.append("id order mismatch")
keys = "id day slot format series part parts temple_no temple badge hook_text cards end_text narration caption hashtags pinned_comment sources claim_type".split()
digit = re.compile(r"[0-9०-९]")
numwords = re.compile(r"(सन |सदी|मीटर|फ़ुट|डिग्री|गज़)")
prev_end = prev_last = None
for r in B:
    i = r["id"]; c = cal[i]
    for k in keys:
        if k not in r: errs.append(f"{i} missing {k}")
    for k in ("day","slot","format","series","part","parts","temple_no"):
        if r[k] != c[k]: errs.append(f"{i} {k} != calendar")
    if wc(r["hook_text"]) > 8: errs.append(f"{i} hook {wc(r['hook_text'])}")
    if not 5 <= len(r["cards"]) <= 7: errs.append(f"{i} cards n={len(r['cards'])}")
    for j, cd in enumerate(r["cards"]):
        if wc(cd) > 14: errs.append(f"{i} card{j+1} {wc(cd)}: {cd}")
    if wc(r["end_text"]) > 7: errs.append(f"{i} end {wc(r['end_text'])}")
    n = wc(r["narration"])
    if not 50 <= n <= 75: errs.append(f"{i} narration {n}")
    if not 8 <= len(r["hashtags"]) <= 12: errs.append(f"{i} hashtags {len(r['hashtags'])}")
    if "#मंदिरोंकेरहस्य" not in r["hashtags"]: errs.append(f"{i} base tag")
    if digit.search(r["narration"]): errs.append(f"{i} digit in narration")
    if "नमस्ते" in r["narration"][:20]: errs.append(f"{i} namaste")
    if "Follow" not in r["narration"].split("।")[-2] + r["narration"].split("।")[-1]: errs.append(f"{i} narration not ending with follow")
    if "Follow" not in r["caption"].splitlines()[-1]: errs.append(f"{i} caption follow")
    if "?" not in r["caption"].splitlines()[-2]: errs.append(f"{i} caption question")
    text = " ".join([r["hook_text"]] + r["cards"] + [r["end_text"]])
    if (digit.search(text.replace("#","").replace("भाग","")) and re.search(r"\d", re.sub(r"(भाग \d/\d|भाग \d|मंदिर #\d+|#\d+|[ABC]\)|मान्यता \d|अध्याय \d)", "", text))) or numwords.search(r["narration"]):
        if not r["sources"]: errs.append(f"{i} numbers but no source")
    if r["format"] == "quiz" and r["day"] >= 8 and not r["cards"][0].startswith("कल का जवाब"): errs.append(f"{i} quiz first card")
    if r["end_text"] == prev_end: errs.append(f"{i} end_text repeats previous")
    if r["cards"][-1] == prev_last: errs.append(f"{i} last card repeats previous")
    prev_end, prev_last = r["end_text"], r["cards"][-1]
    if r["claim_type"] not in ("verified","legend","mixed"): errs.append(f"{i} claim_type")
print("\n".join(errs) if errs else "ALL OK")
ends=[r["end_text"] for r in B]; lasts=[r["cards"][-1] for r in B]
import collections
for k,v in collections.Counter(ends).items():
    if v>1: print("dup end_text", v, k)
for k,v in collections.Counter(lasts).items():
    if v>1: print("dup last card", v, k)
for r in B:
    if not r["sources"]: print("no sources", r["id"])
