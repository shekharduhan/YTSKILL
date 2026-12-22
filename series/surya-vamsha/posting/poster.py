# Posting runner for the Composio workbench (state lives in /mnt/files).
# Usage in a workbench cell:  exec(open('/mnt/files/poster.py').read()); start(n_temple=2, n_faceless=1)
# then poll with status().
import json, os, time, threading, traceback
ROOT = "/mnt/files"
STATE = f"{ROOT}/post_state.json"
LOG = f"{ROOT}/post_log.txt"
IG_USER = "me"
FB_PAGE = "1466314986563669"          # Ananta Katha
_lock = threading.Lock()

def _load(p, d):
    try: return json.load(open(p))
    except Exception: return d

def log(msg):
    with open(LOG, "a") as f: f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")

def queue():
    """All items in posting order: temple reels (day, slot), then faceless list order."""
    items = []
    for r in _load(f"{ROOT}/temples/manifest.json", []):
        p = f"{ROOT}/temples/day{r['day']:02d}/{r['id']}.mp4"
        items.append(dict(r, kind="temple", path=p))
    for r in _load(f"{ROOT}/faceless/meta.json", []):
        items.append(dict(r, kind="faceless", path=None))
    for r in _load(f"{ROOT}/us/meta.json", []):
        items.append(dict(r, kind="us", path=f"{ROOT}/us/{r['id']}.mp4"))
    return items

def _vf(it):
    """Faceless videos come straight from Drive; temple reels from workbench storage."""
    if it.get("drive_id"):
        from urllib.parse import urlparse
        r, e = run_composio_tool("GOOGLEDRIVE_DOWNLOAD_FILE", {"fileId": it["drive_id"]})
        if e: raise RuntimeError("drive: " + str(e)[:200])
        key = urlparse(r["data"]["downloaded_file_content"]["s3url"]).path.lstrip("/")
        return {"name": it["id"] + ".mp4", "mimetype": "video/mp4", "s3key": key}
    return _s3(it["path"])

def _s3(path):
    # Workbench storage can't hold files over ~20 MB, so big videos are kept as path.part0, .part1, ...
    if not os.path.exists(path) and os.path.exists(path + ".part0"):
        import glob, shutil
        tmp = "/tmp/" + os.path.basename(path)
        with open(tmp, "wb") as o:
            for p in sorted(glob.glob(path + ".part*")):
                with open(p, "rb") as f: shutil.copyfileobj(f, o)
        path = tmp
    d, e = upload_local_file(path)
    if e: raise RuntimeError("stage: " + e)
    return {"name": os.path.basename(path), "mimetype": "video/mp4", "s3key": d["s3key"]}

def ig_quota_left():
    r, e = run_composio_tool("INSTAGRAM_GET_IG_USER_CONTENT_PUBLISHING_LIMIT", {"ig_user_id": IG_USER})
    if e: return 0
    x = r["data"]["data"][0]
    return x["config"]["quota_total"] - x["quota_usage"]

def post_ig(it, vf):
    r, e = run_composio_tool("INSTAGRAM_POST_IG_USER_MEDIA", {"ig_user_id": IG_USER, "media_type": "REELS",
        "share_to_feed": True, "caption": it["ig_caption"], "video_file": vf})
    if e: raise RuntimeError("ig create: " + str(e)[:300])
    cid = r["data"]["id"]
    for _ in range(3):
        r, e = run_composio_tool("INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH", {"ig_user_id": IG_USER, "creation_id": cid,
            "max_wait_seconds": 300, "poll_interval_seconds": 5})
        if not e: break
        time.sleep(30)
    if e: raise RuntimeError("ig publish: " + str(e)[:300])
    mid = r["data"]["id"]
    if it.get("comment"):
        run_composio_tool("INSTAGRAM_POST_IG_MEDIA_COMMENTS", {"ig_media_id": mid, "message": it["comment"][:300]})
    return mid

def post_fb(it, vf):
    r, e = run_composio_tool("FACEBOOK_PUBLISH_PAGE_REEL", {"page_id": FB_PAGE, "video": vf,
        "description": it["fb_desc"], "video_state": "PUBLISHED"})
    if e: raise RuntimeError("fb: " + str(e)[:300])
    d = r.get("data", {})
    return str(d.get("video_id") or d.get("id") or d)[:60]

def post_yt(it, vf):
    r, e = run_composio_tool("YOUTUBE_MULTIPART_UPLOAD_VIDEO", {"title": it["yt_title"], "description": it["yt_desc"],
        "tags": it.get("yt_tags", []), "categoryId": it.get("yt_category", "27"), "privacyStatus": "public", "videoFile": vf})
    if e: raise RuntimeError("yt: " + str(e)[:300])
    d = r.get("data", {})
    return str(d.get("id") or d.get("video_id") or d)[:60]

def _run(n_temple, n_faceless, platforms, only_ids):
    st = _load(STATE, {})
    picks = []
    items = queue()
    if only_ids:
        picks = [i for i in items if i["id"] in only_ids]
    else:
        for kind, n in (("temple", n_temple), ("faceless", n_faceless)):
            todo = [i for i in items if i["kind"] == kind and (i.get("drive_id") or os.path.exists(i["path"]))
                    and any(not str(st.get(i["id"], {}).get(p, "")).startswith("ok:") for p in platforms)]
            picks += todo[:n]
    log(f"run start: {[i['id'] for i in picks]} on {platforms}")
    yt_blocked = False
    for it in picks:
        s = st.setdefault(it["id"], {})
        vf = None
        for p in platforms:
            if str(s.get(p, "")).startswith("ok:"): continue
            if p == "yt" and yt_blocked: continue
            if p == "ig" and it.get("already_on_ig"): s[p] = "ok:already-on-ig"; continue
            try:
                if p == "ig" and ig_quota_left() < 1:
                    s[p] = "wait: ig quota full"; log(f"{it['id']} ig quota full"); continue
                vf = vf or _vf(it)
                s[p] = "ok:" + {"ig": post_ig, "fb": post_fb, "yt": post_yt}[p](it, vf)
                log(f"{it['id']} {p} {s[p]}")
            except Exception as x:
                msg = str(x)
                s[p] = "err:" + msg[:200]; log(f"{it['id']} {p} ERROR {msg[:300]}")
                if p == "yt" and "quota" in msg.lower(): yt_blocked = True
            with _lock: json.dump(st, open(STATE, "w"), ensure_ascii=False, indent=0)
    log("run end")

def start(n_temple=2, n_faceless=0, platforms=("ig", "fb", "yt"), only_ids=None):
    t = threading.Thread(target=lambda: _safe(n_temple, n_faceless, list(platforms), only_ids), daemon=True)
    t.start(); globals()["_t"] = t; return "started"

def _safe(*a):
    try: _run(*a)
    except Exception: log("CRASH " + traceback.format_exc()[-800:])

def status(n=15):
    running = globals().get("_t") is not None and globals()["_t"].is_alive()
    lines = open(LOG).read().splitlines()[-n:] if os.path.exists(LOG) else []
    return {"running": running, "log": lines}

def summary():
    st = _load(STATE, {}); c = {}
    for v in st.values():
        for p, s in v.items(): c[(p, str(s).split(":")[0])] = c.get((p, str(s).split(":")[0]), 0) + 1
    return c

def due(now_ist):
    """Items whose slot (IST 'YYYY-MM-DD HH:MM') is <= now_ist and not yet ok on all their platforms."""
    st = _load(STATE, {}); out = []
    for s in _load(f"{ROOT}/schedule.json", []):
        if s["when"] > now_ist: break
        for i in (s.get("ids") or [s["id"]]):
            if any(not str(st.get(i, {}).get(p, "")).startswith("ok:") for p in s["platforms"]):
                out.append((i, s["platforms"]))
    return out

def run_due(now_ist, max_items=8):
    """Post everything due, oldest first, at most max_items per run (the rest waits for the next run)."""
    items = {i["id"]: i for i in queue()}
    picks = [(items[i], p) for i, p in due(now_ist) if i in items and (items[i].get("drive_id") or os.path.exists(items[i]["path"] or ""))]
    # Items only waiting for YouTube (about 1 upload a day) must not block Instagram/Facebook posts:
    # take items that still need ig/fb first, then at most 2 that only need yt.
    st0 = _load(STATE, {})
    need_other = [(it, p) for it, p in picks if any(q != "yt" and not str(st0.get(it["id"], {}).get(q, "")).startswith("ok:") for q in p)]
    only_yt = [(it, p) for it, p in picks if (it, p) not in need_other]
    picks = need_other[:max_items] + only_yt[:2]
    def go():
        try:
            st = _load(STATE, {}); yt_blocked = False
            log(f"run_due {now_ist}: {[it['id'] for it, _ in picks]}")
            for it, plats in picks:
                s = st.setdefault(it["id"], {}); vf = None
                for p in plats:
                    if str(s.get(p, "")).startswith("ok:"): continue
                    if p == "yt" and yt_blocked: continue
                    if p == "ig" and it.get("already_on_ig"): s[p] = "ok:already-on-ig"; continue
                    try:
                        if p == "ig" and ig_quota_left() < 1:
                            s[p] = "wait: ig quota full"; log(f"{it['id']} ig quota full"); continue
                        vf = vf or _vf(it)
                        s[p] = "ok:" + {"ig": post_ig, "fb": post_fb, "yt": post_yt}[p](it, vf)
                        log(f"{it['id']} {p} {s[p]}")
                    except Exception as x:
                        msg = str(x); s[p] = "err:" + msg[:200]; log(f"{it['id']} {p} ERROR {msg[:300]}")
                        if p == "yt" and ("quota" in msg.lower() or "exceeded" in msg.lower()): yt_blocked = True
                    json.dump(st, open(STATE, "w"), ensure_ascii=False, indent=0)
                if all(str(s.get(p, "")).startswith("ok:") for p in plats): _trash_posted(it["id"])
            log("run_due end")
        except Exception: log("CRASH " + traceback.format_exc()[-800:])
    t = threading.Thread(target=go, daemon=True); t.start(); globals()["_t"] = t
    return [it["id"] for it, _ in picks]


# ---- Drive mode: every Claude session gets its own /mnt/files, so background sessions read
# everything from the Google Drive folder "Ananta auto-posting" instead (index.json maps names to ids).
DRIVE_IDS = {}

def _drive_get(fid):
    import requests
    r, e = run_composio_tool("GOOGLEDRIVE_DOWNLOAD_FILE", {"fileId": fid})
    if e: raise RuntimeError("drive get: " + str(e)[:200])
    return requests.get(r["data"]["downloaded_file_content"]["s3url"], timeout=120).content

def drive_boot(index_id):
    """Load schedule, metadata and state from Drive into /tmp/ap and point the poster at it."""
    g = globals()
    g["ROOT"] = "/tmp/ap"; g["STATE"] = "/tmp/ap/post_state.json"; g["LOG"] = "/tmp/ap/post_log.txt"
    for d in ("/tmp/ap/temples", "/tmp/ap/faceless", "/tmp/ap/us"): os.makedirs(d, exist_ok=True)
    idx = json.loads(_drive_get(index_id)); DRIVE_IDS.clear(); DRIVE_IDS.update(idx)
    for name, path in (("schedule.json", "schedule.json"), ("temple_manifest.json", "temples/manifest.json"),
                       ("faceless_meta.json", "faceless/meta.json"), ("us_meta.json", "us/meta.json"),
                       ("post_state.json", "post_state.json")):
        if name in idx: open(f"/tmp/ap/{path}", "wb").write(_drive_get(idx[name]))
    return len(idx)

def drive_push_state():
    if "post_state.json" not in DRIVE_IDS: return
    r, e = run_composio_tool("GOOGLEDRIVE_EDIT_FILE", {"file_id": DRIVE_IDS["post_state.json"],
        "content": open(STATE).read(), "mime_type": "application/json"})
    if e: log("state push ERROR " + str(e)[:200])

def _trash_posted(item_id):
    """Once a video is posted on all its platforms, move its Drive copy to the trash (the user asked for posted files to be removed)."""
    k = item_id + ".mp4"
    if k not in DRIVE_IDS: return
    r, e = run_composio_tool("GOOGLEDRIVE_TRASH_FILE", {"file_id": DRIVE_IDS[k]})
    log(f"{item_id} drive trash " + ("ERROR " + str(e)[:150] if e else "ok"))

_queue_local = queue
def queue():
    items = _queue_local()
    for it in items:
        k = it["id"] + ".mp4"
        if not it.get("drive_id") and k in DRIVE_IDS: it["drive_id"] = DRIVE_IDS[k]
    return items

_json_dump = __import__("json").dump
def _dump_and_push(obj, fp, *a, **k):
    _json_dump(obj, fp, *a, **k)
    if DRIVE_IDS and getattr(fp, "name", "") == STATE:
        fp.flush(); drive_push_state()

class _J:   # json shim so every state save inside run_due also updates Drive
    def __getattr__(self, n): return getattr(__import__("json"), n)
    dump = staticmethod(_dump_and_push)
json = _J()


US_SLOTS = ["06:47", "22:47"]          # IST = 8:17 PM and 12:17 PM US Eastern
def add_us(ids, first_day="2026-12-21"):
    """Append US shorts to the schedule, filling the next free US slots from first_day 22:47 on."""
    import datetime as _dt
    sch = _load(f"{ROOT}/schedule.json", [])
    taken = {s["when"] for s in sch if s["kind"] == "us"}
    have = {s["id"] for s in sch if s["kind"] == "us"}
    d = _dt.date.fromisoformat(first_day); added = []
    for i in ids:
        if i in have: continue
        while True:
            free = [t for t in US_SLOTS if f"{d} {t}" not in taken and f"{d} {t}" >= first_day + " 22:47"]
            if free: break
            d += _dt.timedelta(days=1)
        w = f"{d} {free[0]}"; taken.add(w)
        sch.append({"when": w, "id": i, "kind": "us", "platforms": ["ig", "fb", "yt"], "title": i}); added.append((i, w))
    sch.sort(key=lambda x: x["when"]); json.dump(sch, open(f"{ROOT}/schedule.json", "w"), ensure_ascii=False)
    return added
