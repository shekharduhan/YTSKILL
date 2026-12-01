"""Cut vertical reels (1080x1920, at most 60 s) from the finished episode videos. Free: ffmpeg only.

    python3 make_reels.py plan 1 46      # print the cut list
    python3 make_reels.py make 1 46      # render reels/EpNN/epNN-rKK.mp4 (skips ones already made)

How a reel is cut
- Each episode is split at its own scene headings (from audio/epNN.timing.json), so every reel
  starts and ends on a complete narration line and tells one moment of the story.
- The hook is its own reel. Story scenes and the resolution become reels; the recap of the last
  episode and the closing are skipped. A scene over 60 s is split at line boundaries into equal
  parts; a scene under 22 s is joined to the next one when the two fit in 60 s.
- Picture: the episode video (pictures already in sync with the voice) in the middle at full
  width, a blurred copy of it filling the frame behind. Top: series name and the scene's title.
  Below the picture: the narration as Hindi captions. Bottom: which episode has the full story.
"""
import glob, json, math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "reels")
MAX, MIN, TAIL = 60.0, 22.0, 0.6
SKIP = ("कथा का द्वार", "समापन")


def scenes(ep):
    t = json.load(open(os.path.join(HERE, "audio", f"ep{ep:02d}.timing.json"), encoding="utf-8"))
    out, cur = [], None
    for it in t["items"]:
        if it["kind"] == "scene":
            cur = {"title": it["text"], "lines": []}
            out.append(cur)
        elif it["kind"] == "text" and cur is not None:
            cur["lines"].append((it["start"], it["end"], it["text"]))
    return [s for s in out if s["lines"]], t["duration"]


def nice_title(raw):
    t = re.sub(r"^([^:]*दृश्य|समाधान)\s*:\s*", "", raw).strip().strip('"“”')
    return "" if t in ("हुक", "समाधान") else t


def plan(ep):
    sc, dur = scenes(ep)
    units = []
    for s in sc:
        if any(s["title"].startswith(k) for k in SKIP):
            continue
        ls = s["lines"]
        d = ls[-1][1] - ls[0][0]
        kind = "hook" if s["title"] == "हुक" else "end" if s["title"].startswith("समाधान") else "story"
        if d <= MAX:
            units.append({"kind": kind, "title": s["title"], "lines": ls})
            continue
        k = math.ceil(d / 55.0)
        target = d / k
        part, start = [], ls[0][0]
        for ln in ls:
            if part and ln[1] - start > target + 8 and len(units) >= 0:
                units.append({"kind": kind, "title": s["title"], "lines": part})
                part, start = [], ln[0]
            part.append(ln)
        units.append({"kind": kind, "title": s["title"], "lines": part})
    # join a short story scene to the next one when they fit together
    merged = []
    for u in units:
        if (merged and merged[-1]["kind"] == "story" and u["kind"] in ("story", "end")
                and merged[-1]["lines"][-1][1] - merged[-1]["lines"][0][0] < MIN
                and u["lines"][-1][1] - merged[-1]["lines"][0][0] <= MAX):
            merged[-1]["lines"] += u["lines"]
            continue
        if (merged and u["kind"] == "end" and u["lines"][-1][1] - u["lines"][0][0] < MIN
                and u["lines"][-1][1] - merged[-1]["lines"][0][0] <= MAX - 1):
            merged[-1]["lines"] += u["lines"]      # a short resolution finishes the reel before it
            continue
        merged.append(dict(u))
    # a part still over 60 s (one very long line) is cut back to whole lines that fit
    final = []
    for u in merged:
        ls = u["lines"]
        while ls[-1][1] - ls[0][0] > MAX - 1 and len(ls) > 1:
            ls = ls[:-1]
        u["lines"] = ls
        u["t0"] = max(0.0, ls[0][0] - 0.25)
        u["t1"] = min(dur, ls[-1][1] + TAIL)
        u["t1"] = min(u["t1"], u["t0"] + MAX)
        if u["t1"] - u["t0"] >= 10:
            final.append(u)
    return final


def ass_time(t):
    t = max(0.0, t)
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def srt_cues(ep):
    txt = open(os.path.join(HERE, "youtube-upload", f"Ep{ep:02d}", f"ep{ep:02d}.srt"), encoding="utf-8").read()
    cues = []
    for block in re.split(r"\n\s*\n", txt.strip()):
        rows = block.strip().splitlines()
        if len(rows) < 3:
            continue
        a, b = [sum(float(x) * f for x, f in zip(p.replace(",", ".").split(":"), (3600, 60, 1))) for p in rows[1].split(" --> ")]
        cues.append((a, b, " ".join(rows[2:])))
    return cues


def esc(s):
    return s.replace("\\", "").replace("{", "(").replace("}", ")")


def write_ass(path, ep, u, cues, et):
    d = u["t1"] - u["t0"]
    title = nice_title(u["title"]) or et
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Series,Noto Serif Devanagari,66,&H0037C3F2,&H0037C3F2,&H00100404,&H96000000,1,0,0,0,100,100,0,0,1,5,3,8,60,60,250,1
Style: Title,Noto Serif Devanagari,74,&H00E6F5FF,&H00E6F5FF,&H00100404,&H96000000,1,0,0,0,100,100,0,0,1,5,3,8,70,70,360,1
Style: Cap,Noto Sans Devanagari,62,&H00FFFFFF,&H00FFFFFF,&H00100404,&HA0000000,1,0,0,0,100,100,0,0,1,5,2,8,70,70,1320,1
Style: Foot,Noto Sans Devanagari,46,&H0037C3F2,&H0037C3F2,&H00100404,&H96000000,1,0,0,0,100,100,0,0,1,4,2,2,60,60,150,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = [f"Dialogue: 0,0:00:00.00,{ass_time(d)},Series,,0,0,0,,सूर्यवंश कथा"]
    if title:
        ev.append(f"Dialogue: 0,0:00:00.00,{ass_time(d)},Title,,0,0,0,,{esc(title)}")
    ev.append(f"Dialogue: 0,0:00:00.00,{ass_time(d)},Foot,,0,0,0,,पूरी कथा: सूर्यवंश कथा — भाग {ep}")
    for a, b, s in cues:
        if b <= u["t0"] or a >= u["t1"]:
            continue
        ev.append(f"Dialogue: 0,{ass_time(a - u['t0'])},{ass_time(min(b, u['t1']) - u['t0'])},Cap,,0,0,0,,{esc(s)}")
    open(path, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")


def render(ep, k, u, cues, et):
    d = os.path.join(OUT, f"Ep{ep:02d}")
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, f"ep{ep:02d}-r{k:02d}.mp4")
    if os.path.exists(out):
        return out
    ass = os.path.join(d, f".ep{ep:02d}-r{k:02d}.ass")
    write_ass(ass, ep, u, cues, et)
    dur = u["t1"] - u["t0"]
    vf = (f"[0:v]split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.20:saturation=0.85[bg];"
          f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,ass='{ass}'[v]")
    tmp = out + ".part.mp4"
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{u['t0']:.3f}", "-t", f"{dur:.3f}",
           "-i", os.path.join(HERE, "video", f"ep{ep:02d}.mp4"),
           "-filter_complex", vf, "-map", "[v]", "-map", "0:a",
           "-af", f"afade=t=in:d=0.15,afade=t=out:st={dur - 0.45:.3f}:d=0.45",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", "25",
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-threads", "4", tmp]
    subprocess.run(cmd, check=True)
    os.replace(tmp, out)
    os.remove(ass)
    return out


def caption_text(ep, u, ep_title):
    first = u["lines"][0][2]
    t = nice_title(u["title"]) or ep_title
    return (f"{t} | सूर्यवंश कथा भाग {ep}\n{first}\n"
            f"पूरी कथा चैनल पर: सूर्यवंश कथा — भाग {ep}\n"
            f"#सूर्यवंश #रामायण #भागवत #shorts #ramayan #ikshvaku")


def ep_title(ep):
    up = open(os.path.join(HERE, "youtube-upload", f"Ep{ep:02d}", "upload.txt"), encoding="utf-8").read()
    m = re.search(r"== TITLE ==\s*\n(.+)", up)
    return m.group(1).split("|")[0].strip() if m else f"भाग {ep}"


if __name__ == "__main__":
    step, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    total = 0
    for ep in range(a, b + 1):
        if not os.path.exists(os.path.join(HERE, "video", f"ep{ep:02d}.mp4")):
            continue
        units = plan(ep)
        total += len(units)
        if step == "plan":
            print(f"E{ep:02d}: {len(units)} reels  " +
                  "  ".join(f"{u['t1'] - u['t0']:.0f}s" for u in units))
            continue
        cues = srt_cues(ep)
        et = ep_title(ep)
        lines = []
        for k, u in enumerate(units, 1):
            render(ep, k, u, cues, et)
            lines.append(f"ep{ep:02d}-r{k:02d}.mp4  ({u['t1'] - u['t0']:.0f} s)\n{caption_text(ep, u, et)}\n")
            print(f"E{ep:02d} reel {k}/{len(units)} done", flush=True)
        open(os.path.join(OUT, f"Ep{ep:02d}", "captions.txt"), "w", encoding="utf-8").write("\n".join(lines))
    print("total reels:", total)
