"""Follower-focused vertical reels from written scripts (shorts/plan/block*.json). Free except the voice.

    python3 make_shorts.py voice d01-s01 d01-s02 ...   # record narration (ElevenLabs, cached, never paid twice)
    python3 make_shorts.py voice all
    python3 make_shorts.py make all                    # render every reel that has narration
    python3 make_shorts.py make d01-s01

A reel (1080x1920, 25 fps):
- Pictures fill the whole screen, each slowly panning across its width (the 16:9 art is wider
  than the phone), changing at the narration's sentence boundaries.
- First 2.5 s: the hook in very large words. All the time: the badge (भाग 2/5, राजा #14 …) and
  a small series mark. Word-by-word Hindi captions follow the voice (times from a local Whisper
  pass over the recording). Last 3 s: the end line in a gold box ("भाग 3 कल — Follow करें").
- A soft drone made here with ffmpeg sits under the voice (no stock music, nothing to license).
- All text stays inside the area Instagram, Facebook and YouTube Shorts leave clear.
Output: shorts/out/dayDD/dDD-sSS.mp4 and shorts/out/dayDD/posts.txt (caption, hashtags, pinned comment).
"""
import glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PLAN = os.path.join(HERE, "shorts", "plan")
VOICE = os.path.join(HERE, "shorts", "voice")
OUT = os.path.join(HERE, "shorts", "out")
W, H, FPS = 1080, 1920, 25


def reels():
    out = []
    for f in sorted(glob.glob(os.path.join(PLAN, "block*.json"))):
        out += json.load(open(f, encoding="utf-8"))
    return {r["id"]: r for r in out}


def voice_path(rid):
    return os.path.join(VOICE, rid + ".mp3")


def record(r):
    import eleven_render as er
    p = voice_path(r["id"])
    if os.path.exists(p):
        return p
    os.makedirs(VOICE, exist_ok=True)
    src = er.tts(r["narration"].strip(), None, None)        # cached by text: never paid twice
    a = er.tidy(er.decode(src))                              # trim the silence the voice adds
    tmp = p + ".wav"
    if True:
        import numpy as np, wave
        with wave.open(tmp, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(er.SR)
            w.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-15:TP=-1.5:LRA=7",
                    "-ar", "44100", "-b:a", "192k", p], check=True)
    os.remove(tmp)
    return p


def duration(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def words_timed(r, audio):
    """Times for every script word, from Whisper word times mapped onto the script's own words."""
    import numpy as np
    from faster_whisper import WhisperModel
    global _wm
    if "_wm" not in globals():
        _wm = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=os.cpu_count())
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", audio, "-ar", "16000", "-ac", "1", "-f", "s16le", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, _ = _wm.transcribe(a, language="hi", beam_size=1, word_timestamps=True, condition_on_previous_text=False)
    heard = [(w.start, w.end) for s in segs for w in s.words]
    script = r["narration"].split()
    if not heard:
        d = duration(audio)
        return [(w, d * i / len(script), d * (i + 1) / len(script)) for i, w in enumerate(script)]
    out = []
    for i, w in enumerate(script):
        j = min(len(heard) - 1, int(i * len(heard) / len(script)))
        k = min(len(heard) - 1, int((i + 1) * len(heard) / len(script)) - 1)
        out.append((w, heard[j][0], max(heard[j][0] + 0.12, heard[max(j, k)][1])))
    for i in range(len(out) - 1):                             # no gaps or overlaps between words
        out[i] = (out[i][0], out[i][1], out[i + 1][1])
    return out


def ass_time(t):
    t = max(0.0, t)
    h, rem = divmod(t, 3600); m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def esc(s):
    return s.replace("\\", "").replace("{", "(").replace("}", ")")


def caption_groups(words):
    """2-4 words per caption, breaking after a sentence end or a pause mark."""
    groups, cur = [], []
    for w in words:
        cur.append(w)
        t = w[0]
        if len(cur) >= 4 or t.endswith(("।", "?", "!", "…", ",")) and len(cur) >= 2:
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    return groups


def write_ass(path, r, words, d):
    hook_end = min(2.6, d * 0.3)
    end_start = max(hook_end + 1, d - 3.0)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Mark,Noto Serif Devanagari,44,&H0037C3F2,&H0037C3F2,&H00100404,&H96000000,1,0,0,0,100,100,0,0,1,4,2,8,90,90,230,1
Style: Badge,Noto Sans Devanagari,50,&H00100404,&H00100404,&H0037C3F2,&H00000000,1,0,0,0,100,100,0,0,3,14,0,8,90,90,310,1
Style: Hook,Noto Serif Devanagari,104,&H00FFFFFF,&H00FFFFFF,&H00100404,&HB4000000,1,0,0,0,100,100,0,0,1,8,4,5,90,90,0,1
Style: Cap,Noto Sans Devanagari,78,&H00FFFFFF,&H0037C3F2,&H00100404,&HB4000000,1,0,0,0,100,100,0,0,1,7,3,8,120,120,1230,1
Style: End,Noto Sans Devanagari,66,&H00100404,&H00100404,&H0037C3F2,&H00000000,1,0,0,0,100,100,0,0,3,20,0,5,110,110,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = [f"Dialogue: 0,0:00:00.00,{ass_time(d)},Mark,,0,0,0,,सूर्यवंश कथा",
          f"Dialogue: 0,0:00:00.00,{ass_time(end_start)},Badge,,0,0,0,,{esc(r['badge'])}",
          f"Dialogue: 1,0:00:00.00,{ass_time(hook_end)},Hook,,0,0,0,,{{\\fad(0,250)\\pos(540,820)}}{esc(r['hook_text'])}",
          f"Dialogue: 1,{ass_time(end_start)},{ass_time(d)},End,,0,0,0,,{{\\fad(200,0)\\pos(540,820)}}{esc(r['end_text'])}"]
    for g in caption_groups(words):
        a, b = g[0][1], g[-1][2]
        if b <= hook_end or a >= end_start:
            continue
        a = max(a, hook_end)
        # the word being spoken turns gold (karaoke timing, in centiseconds)
        txt = " ".join("{\\k%d}%s" % (max(1, round((w[2] - w[1]) * 100)), esc(w[0])) for w in g)
        ev.append(f"Dialogue: 0,{ass_time(a)},{ass_time(min(b, end_start))},Cap,,0,0,0,,{txt}")
    open(path, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")


def picture_times(r, words, d):
    """Change picture at sentence ends nearest to equal shares of the reel."""
    n = len(r["pictures"])
    ends = [w[2] for w in words if w[0].endswith(("।", "?", "!"))] or [d]
    cuts = []
    for k in range(1, n):
        target = d * k / n
        c = min(ends, key=lambda t: abs(t - target))
        cuts.append(c if (not cuts or c > cuts[-1] + 1.5) and c < d - 1.5 else target)
    times = [0.0] + sorted(cuts) + [d]
    return [(times[i], times[i + 1]) for i in range(n)]


def drone(d, path):
    """A quiet tanpura-like drone (Sa-Pa-Sa) with slow swell, made from sine waves."""
    expr = ("0.30*sin(2*PI*130.81*t)+0.18*sin(2*PI*196.00*t)+0.22*sin(2*PI*261.63*t)"
            "+0.06*sin(2*PI*392.0*t)+0.04*sin(2*PI*523.25*t)")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                    f"aevalsrc='{expr}*(0.75+0.25*sin(2*PI*0.18*t))':s=44100:d={d:.2f}",
                    "-af", f"lowpass=f=1800,aecho=0.8:0.7:60|90:0.25|0.18,afade=t=in:d=1.2,"
                           f"afade=t=out:st={max(0, d - 1.5):.2f}:d=1.5,volume=0.11",
                    "-ac", "1", path], check=True)


def prepared(ep, n):
    """The picture with any letterbox bars cut off, scaled so it fills the phone's height."""
    from PIL import Image
    from brand_assets import unletterbox
    d = os.path.join(HERE, "shorts", "cache")
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, f"ep{ep:02d}-{n:02d}.png")
    if not os.path.exists(out):
        im = unletterbox(Image.open(os.path.join(HERE, "images", f"ep{ep:02d}", f"{n:02d}.png")).convert("RGB"))
        h = H + 80
        w = max(W + 2, round(im.width * h / im.height))
        im.resize((w, h), Image.LANCZOS).save(out)
    return out


def shade():
    """Soft dark gradients at the top and bottom so the words read on any picture."""
    from PIL import Image
    out = os.path.join(HERE, "shorts", "cache", "shade.png")
    if not os.path.exists(out):
        import numpy as np
        a = np.zeros((H, W, 4), np.uint8)
        y = np.arange(H)[:, None]
        top = np.clip((560 - y) / 560, 0, 1) * 150
        bot = np.clip((y - 1050) / 870, 0, 1) ** 0.8 * 185
        a[..., 3] = np.maximum(top, bot).astype(np.uint8)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        Image.fromarray(a, "RGBA").save(out)
    return out


def render(r):
    audio = voice_path(r["id"])
    if not os.path.exists(audio):
        return None
    day = os.path.join(OUT, f"day{r['day']:02d}")
    os.makedirs(day, exist_ok=True)
    out = os.path.join(day, f"{r['id']}.mp4")
    if os.path.exists(out):
        return out
    vd = duration(audio)
    d = vd + 0.9                                    # a breath after the last word
    words = words_timed(r, audio)
    ass = out + ".ass"
    write_ass(ass, r, words, d)
    bed = out + ".drone.wav"
    drone(d, bed)
    spans = picture_times(r, words, d)
    inputs, chains = [], []
    for i, (p, (a, b)) in enumerate(zip(r["pictures"], spans)):
        img = prepared(p["ep"], p["n"])
        dur = b - a + (0.5 if i < len(spans) - 1 else 0)
        inputs += ["-loop", "1", "-t", f"{dur:.3f}", "-i", img]
        frames = max(2, int(dur * FPS))
        left_to_right = i % 2 == 0
        x = f"(iw-{W})*(0.2+0.6*n/{frames})" if left_to_right else f"(iw-{W})*(0.8-0.6*n/{frames})"
        chains.append(f"[{i}:v]crop={W}:{H}:x='{x}':y='(ih-{H})/2+40*sin(n/{frames}*PI)',"
                      f"setsar=1,fps={FPS},format=yuv420p[p{i}]")
    # cross-fade the pictures
    cur, t = "[p0]", spans[0][1] - spans[0][0]
    for i in range(1, len(spans)):
        chains.append(f"{cur}[p{i}]xfade=transition=fade:duration=0.5:offset={t - 0.0:.3f}[x{i}]")
        cur, t = f"[x{i}]", t + (spans[i][1] - spans[i][0])
    # darken top and bottom for the words, then the text
    n = len(r["pictures"])
    chains.append(f"{cur}[{n + 2}:v]overlay=0:0,ass='{ass}',trim=duration={d:.3f}[v]")
    cmd = ["ffmpeg", "-loglevel", "error", "-y", *inputs, "-i", audio, "-i", bed, "-i", shade(),
           "-filter_complex", ";".join(chains) + f";[{n}:a]apad=pad_dur=1[va];[va][{n + 1}:a]amix=inputs=2:duration=longest:normalize=0[a]",
           "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out + ".part.mp4"]
    subprocess.run(cmd, check=True)
    os.replace(out + ".part.mp4", out)
    for f in (ass, bed):
        os.remove(f)
    return out


def posts(day_reels, day):
    rows = []
    for r in day_reels:
        rows.append(f"{r['id']}.mp4   [{r['badge']}]\n{r['caption'].strip()}\n{' '.join(r['hashtags'])}\n"
                    f"PIN THIS COMMENT: {r['pinned_comment'].strip()}\n")
    open(os.path.join(OUT, f"day{day:02d}", "posts.txt"), "w", encoding="utf-8").write("\n".join(rows))


if __name__ == "__main__":
    step, ids = sys.argv[1], sys.argv[2:]
    R = reels()
    pick = list(R) if ids in (["all"], []) else ids
    if step == "voice":
        for i in pick:
            record(R[i]); print("voice", i, flush=True)
    elif step == "make":
        done = {}
        for i in pick:
            if render(R[i]):
                print("made", i, flush=True)
                done.setdefault(R[i]["day"], []).append(R[i])
        for day in done:
            posts([r for r in R.values() if r["day"] == day and os.path.exists(voice_path(r["id"]))], day)
