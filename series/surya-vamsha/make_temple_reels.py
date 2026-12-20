"""Text-only vertical reels for "मंदिरों के रहस्य" from temples/plan/block*.json. Free: PIL + ffmpeg.

    python3 make_temple_reels.py make all          # every reel
    python3 make_temple_reels.py make d01-s01 d01-s02
    python3 make_temple_reels.py voice all         # later: record the narration (ElevenLabs, cached)

A reel (1080x1920, 25 fps):
- Background: a deep colour gradient chosen by the reel's format, with a gold temple mandala drawn
  here (no stock art), turning and breathing slowly, plus a vignette.
- Top: page mark "मंदिरों के रहस्य" and the badge (भाग 2/5, मंदिर #14 …).
- A bell strikes and the hook pops in large. Then each text card fades in for as long as it takes to
  read it (about 0.36 s a word, at least 2.4 s). The last 3 s: the end card in a gold box.
- Sound: the bell and a soft tanpura-like drone, both made here from sine waves. If a recorded
  narration exists (temples/voice/<id>.mp3), it is laid over the drone and the cards are timed to it.
- All text stays inside the area Instagram, Facebook and YouTube Shorts leave clear.
Output: temples/out/dayDD/dDD-sSS.mp4 and temples/out/dayDD/posts.txt.
"""
import glob, json, math, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
BASE = os.path.join(HERE, "temples")
PLAN, OUT, CACHE, VOICE = (os.path.join(BASE, d) for d in ("plan", "out", "cache", "voice"))
W, H, FPS = 1080, 1920, 25

# (top colour, bottom colour) per format, as RGB
PALETTE = {
    "series": ((58, 10, 18), (12, 2, 6)),          # deep maroon
    "temple": ((70, 32, 4), (14, 6, 0)),           # saffron-brown
    "fact": ((10, 30, 62), (2, 6, 16)),            # indigo
    "quiz": ((8, 48, 44), (2, 10, 10)),            # teal
    "legend": ((44, 12, 60), (8, 2, 14)),          # violet
    "ritual": ((62, 36, 6), (12, 6, 2)),           # turmeric
    "myth_or_fact": ((20, 24, 30), (4, 4, 6)),     # slate
    "cliff": ((60, 4, 4), (8, 0, 0)),              # blood red
}


def reels():
    out = []
    for f in sorted(glob.glob(os.path.join(PLAN, "block*.json"))):
        out += json.load(open(f, encoding="utf-8"))
    return {r["id"]: r for r in out}


PHOTOS = os.path.join(BASE, "photos")      # optional real photo per reel: photos/<id>.jpg (credit in photos/credits.json)


def photo_credit(rid):
    try:
        with open(os.path.join(PHOTOS, "credits.json"), encoding="utf-8") as f:
            return json.load(f).get(rid, {})
    except FileNotFoundError:
        return {}


def photo_bg(r):
    """A darkened, vignetted copy of the reel's photo, a little larger than the frame so it can drift."""
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
    src = os.path.join(PHOTOS, r["id"] + ".jpg")
    if not os.path.exists(src):
        return None
    out = os.path.join(CACHE, f"photo-{r['id']}.png")
    if os.path.exists(out) and os.path.getmtime(out) > max(os.path.getmtime(src), os.path.getmtime(os.path.join(PHOTOS, "credits.json"))):
        return out
    os.makedirs(CACHE, exist_ok=True)
    BW, BH = 1188, 2112
    im = Image.open(src).convert("RGB")
    k = max(BW / im.width, BH / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    fx = photo_credit(r["id"]).get("fx", 0.5)       # where the temple sits across the photo
    x = min(max(round(fx * im.width - BW / 2), 0), im.width - BW)
    y = (im.height - BH) // 2
    im = im.crop((x, y, x + BW, y + BH))
    im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(0.62)).enhance(0.9)
    sh = Image.new("L", (BW, BH), 0)                # dark band behind the words, darker edges
    d = ImageDraw.Draw(sh)
    for yy in range(BH):
        c = yy / BH
        band = max(0.0, 1 - abs(c - 0.47) / 0.22)
        edge = max(0.0, (abs(c - 0.5) - 0.32) / 0.18)
        d.line([(0, yy), (BW, yy)], fill=int(255 * min(0.78, 0.5 * band + 0.75 * edge)))
    sh = sh.filter(ImageFilter.GaussianBlur(40))
    im = Image.composite(Image.new("RGB", (BW, BH), (8, 5, 3)), im, sh)
    im.save(out)
    return out


def background(fmt):
    """A large square image (so it can turn without showing corners): gradient + mandala + vignette."""
    from PIL import Image, ImageDraw, ImageFilter
    os.makedirs(CACHE, exist_ok=True)
    out = os.path.join(CACHE, f"bg-{fmt}.png")
    if os.path.exists(out):
        return out
    S = 2300
    top, bot = PALETTE.get(fmt, PALETTE["series"])
    top = tuple(min(255, int(x * 1.7)) for x in top); bot = tuple(min(255, int(x * 1.5)) for x in bot)
    g = Image.new("RGB", (1, S))
    for y in range(S):
        t = y / (S - 1)
        g.putpixel((0, y), tuple(round(top[i] * (1 - t) + bot[i] * t) for i in range(3)))
    im = g.resize((S, S))
    m = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(m)
    c = S // 2
    gold = (242, 195, 55)
    for k, (r, n, a) in enumerate([(1100, 48, 40), (960, 32, 50), (800, 24, 58), (640, 16, 62), (470, 12, 40), (300, 8, 30)]):
        d.ellipse([c - r, c - r, c + r, c + r], outline=gold + (a,), width=4)
        for j in range(n):                      # petals
            th = 2 * math.pi * j / n + (k % 2) * math.pi / n
            pr = r * 0.18
            px, py = c + (r - pr) * math.cos(th), c + (r - pr) * math.sin(th)
            d.ellipse([px - pr * 0.55, py - pr, px + pr * 0.55, py + pr], outline=gold + (a,), width=3)
            x2, y2 = c + r * 0.82 * math.cos(th), c + r * 0.82 * math.sin(th)
            d.line([(c + r * 0.3 * math.cos(th), c + r * 0.3 * math.sin(th)), (x2, y2)], fill=gold + (a // 2,), width=2)
    glow = m.filter(ImageFilter.GaussianBlur(6))
    im = Image.alpha_composite(Image.alpha_composite(im.convert("RGBA"), glow), m)
    # a soft dark pool in the middle so the words always read
    pool = Image.new("L", (S, S), 0)
    ImageDraw.Draw(pool).ellipse([c - 620, c - 420, c + 620, c + 420], fill=120)
    pool = pool.filter(ImageFilter.GaussianBlur(170))
    im = Image.composite(Image.new("RGBA", (S, S), (0, 0, 0, 255)), im, pool)
    v = Image.new("L", (S, S), 0)                # vignette
    ImageDraw.Draw(v).ellipse([S * 0.08, S * 0.08, S * 0.92, S * 0.92], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(220))
    dark = Image.new("RGBA", (S, S), (0, 0, 0, 255))
    im = Image.composite(im, dark, v).convert("RGB")
    im.save(out)
    return out


def ass_time(t):
    t = max(0.0, t)
    h, rem = divmod(t, 3600); m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def esc(s):
    return s.replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", " ")


def timeline(r, voice_len=None):
    """Start and end of the hook, each card and the end card."""
    hook = 2.8
    reads = [max(2.4, 0.36 * len(c.split()) + 0.9) for c in r["cards"]]
    if voice_len:                                 # stretch the cards to the recorded voice
        k = max(0.6, (voice_len - hook + 0.6) / sum(reads))
        reads = [x * k for x in reads]
    spans, t = [("hook", r["hook_text"], 0.0, hook)], hook
    for c, x in zip(r["cards"], reads):
        spans.append(("card", c, t, t + x)); t += x
    spans.append(("end", r["end_text"], t, t + 3.0))
    return spans, t + 3.0


def write_ass(path, r, spans, d):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Mark,Noto Serif Devanagari,50,&H0037C3F2,&H0037C3F2,&H00100404,&H96000000,1,0,0,0,100,100,0,0,1,4,2,8,90,90,230,1
Style: Badge,Noto Sans Devanagari,48,&H00100404,&H00100404,&H0037C3F2,&H00000000,1,0,0,0,100,100,0,0,3,14,0,8,90,90,315,1
Style: Hook,Noto Serif Devanagari,112,&H0037C3F2,&H0037C3F2,&H00100404,&HB4000000,1,0,0,0,100,100,0,0,1,8,4,5,100,100,0,1
Style: Card,Noto Sans Devanagari,88,&H00FFFFFF,&H00FFFFFF,&H00100404,&HB4000000,1,0,0,0,100,100,0,0,1,7,3,5,120,120,0,1
Style: End,Noto Sans Devanagari,68,&H00100404,&H00100404,&H0037C3F2,&H00000000,1,0,0,0,100,100,0,0,3,22,0,5,110,110,0,1
Style: Orn,Noto Sans Devanagari,46,&H0037C3F2,&H0037C3F2,&H00100404,&H00000000,1,0,0,0,100,100,0,0,1,0,0,5,100,100,0,1
Style: Swipe,Noto Sans Devanagari,40,&H00E6F5FF,&H00E6F5FF,&H00100404,&H96000000,1,0,0,0,100,100,0,0,1,3,2,2,100,100,430,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    end_start = spans[-1][2]
    ev = [f"Dialogue: 0,0:00:00.00,{ass_time(d)},Mark,,0,0,0,,मंदिरों के रहस्य",
          f"Dialogue: 0,0:00:00.00,{ass_time(end_start)},Badge,,0,0,0,,{esc(r['badge'])}"]
    n_cards = sum(1 for s in spans if s[0] == "card")
    i = 0
    for kind, text, a, b in spans:
        if kind == "hook":
            ev.append(f"Dialogue: 1,{ass_time(a)},{ass_time(b)},Hook,,0,0,0,,"
                      f"{{\\pos(540,880)\\fscx70\\fscy70\\t(0,260,\\fscx100\\fscy100)\\fad(0,200)}}{esc(text)}")
        elif kind == "card":
            i += 1
            ev.append(f"Dialogue: 1,{ass_time(a)},{ass_time(b)},Card,,0,0,0,,"
                      f"{{\\move(540,930,540,890,0,300)\\fad(220,160)}}{esc(text)}")
            ev.append(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},Orn,,0,0,0,,{{\\pos(540,650)\\fad(220,160)}}━━━━  ◆  ━━━━")
            ev.append(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},Orn,,0,0,0,,{{\\pos(540,1130)\\fad(220,160)}}━━━━  ◆  ━━━━")
            # progress dots under the card so viewers see how much is left
            dots = " ".join("●" if k < i else "○" for k in range(n_cards))
            ev.append(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},Swipe,,0,0,0,,{dots}")
        else:
            ev.append(f"Dialogue: 1,{ass_time(a)},{ass_time(b)},End,,0,0,0,,"
                      f"{{\\pos(540,880)\\fad(200,0)\\fscx85\\fscy85\\t(0,300,\\fscx100\\fscy100)}}{esc(text)}")
    open(path, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")


def sound(d, path, card_starts, dry=False):
    """Bell at the start (and a soft one at each card) over a tanpura-like drone, from sine waves."""
    drone = ("0.30*sin(2*PI*130.81*t)+0.18*sin(2*PI*196.00*t)+0.22*sin(2*PI*261.63*t)"
             "+0.05*sin(2*PI*392.0*t)+0.03*sin(2*PI*523.25*t)")
    bell = lambda t0, v: (f"+{v}*between(t,{t0:.2f},{t0 + 4:.2f})*exp(-(t-{t0:.2f})*1.6)*("
                          f"sin(2*PI*523.25*(t-{t0:.2f}))+0.6*sin(2*PI*1318.5*(t-{t0:.2f}))+0.35*sin(2*PI*2093*(t-{t0:.2f})))")
    expr = f"({drone})*(0.75+0.25*sin(2*PI*0.18*t))*0.35" + bell(0.05, 0.55) + "".join(bell(t, 0.10) for t in card_starts)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", f"aevalsrc='{expr}':s=44100:d={d:.2f}",
                    "-af", f"lowpass=f=4000,{'' if dry else 'aecho=0.8:0.6:70|110:0.22|0.15,'}afade=t=in:d=0.02,"
                           f"afade=t=out:st={max(0, d - 1.2):.2f}:d=1.2,volume=0.32",
                    "-ac", "1", path], check=True)


def duration(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def render(r, force=False):
    day = os.path.join(OUT, f"day{r['day']:02d}")
    os.makedirs(day, exist_ok=True)
    out = os.path.join(day, f"{r['id']}.mp4")
    if os.path.exists(out) and not force:
        return out
    voice = os.path.join(VOICE, r["id"] + ".mp3")
    vlen = duration(voice) if os.path.exists(voice) else None
    spans, d = timeline(r, vlen)
    ass, bed = out + ".ass", out + ".bed.wav"
    write_ass(ass, r, spans, d)
    sound(d, bed, [s[2] for s in spans if s[0] == "card"], dry=bool(vlen))
    frames = int(d * FPS)
    bg = photo_bg(r)
    if bg:                                       # real photo: slow push-in, gentle drift
        v = (f"[0:v]scale=w='1188*(1+0.10*n/{frames})':h=-1:eval=frame,"
             f"crop={W}:{H}:x='(iw-{W})/2+40*sin(PI*n/{frames})':y='(ih-{H})/2',setsar=1,fps={FPS},"
             f"ass='{ass}',format=yuv420p[v]")
    else:
        bg = background(r["format"])
        v = (f"[0:v]rotate=a='t*0.012':ow=2300:oh=2300,"
             f"scale=w='2300*(1+0.06*sin(PI*n/{frames}))':h=-1:eval=frame,crop={W}:{H},setsar=1,fps={FPS},"
             f"ass='{ass}',format=yuv420p[v]")
    inputs = ["-loop", "1", "-t", f"{d:.3f}", "-i", bg, "-i", bed]
    amix = "[1:a]anull[a]"
    if vlen:
        inputs += ["-i", voice]
        amix = "[1:a]volume=0.45[b];[2:a]adelay=2600|2600[vo];[b][vo]amix=inputs=2:duration=first:normalize=0[a]"
    cmd = ["ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", v + ";" + amix,
           "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
           out + ".part.mp4"]
    subprocess.run(cmd, check=True)
    os.replace(out + ".part.mp4", out)
    os.remove(ass); os.remove(bed)
    return out


def credit_line(rid):
    c = photo_credit(rid)
    if not c or not os.path.exists(os.path.join(PHOTOS, rid + ".jpg")):
        return ""
    if c["license"] in ("CC0", "Public domain"):
        return "📷 Photo: Wikimedia Commons (public domain)\n"
    return f"📷 Photo: {c['artist']} / Wikimedia Commons, {c['license']}\n"


def posts(day):
    rows = []
    for r in sorted((x for x in reels().values() if x["day"] == day), key=lambda x: x["slot"]):
        rows.append(f"{r['id']}.mp4   [{r['badge']}]  {r.get('temple', '')}\n{r['caption'].strip()}\n"
                    f"{credit_line(r['id'])}{' '.join(r['hashtags'])}\nPIN THIS COMMENT: {r['pinned_comment'].strip()}\n")
    open(os.path.join(OUT, f"day{day:02d}", "posts.txt"), "w", encoding="utf-8").write(
        f"Day {day}: post in this order, spread through the day.\n"
        "Voice: F5-Hindi by SPRING Lab, IIT Madras (CC BY 4.0). Put this line in your bio once.\n\n" + "\n".join(rows))


def record(r):
    import eleven_render as er, numpy as np, wave
    os.makedirs(VOICE, exist_ok=True)
    p = os.path.join(VOICE, r["id"] + ".mp3")
    if os.path.exists(p):
        return p
    a = er.tidy(er.decode(er.tts(r["narration"].strip(), None, None)))
    tmp = p + ".wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(er.SR)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-15:TP=-1.5:LRA=7",
                    "-ar", "44100", "-b:a", "192k", p], check=True)
    os.remove(tmp)
    return p


if __name__ == "__main__":
    step, ids = sys.argv[1], [a for a in sys.argv[2:] if not a.startswith("--")]
    R = reels()
    pick = sorted(R) if ids in (["all"], []) else ids
    if step == "voice":
        for i in pick:
            record(R[i]); print("voice", i, flush=True)
    elif step == "make":
        days = set()
        for i in pick:
            render(R[i], force="--force" in sys.argv)
            days.add(R[i]["day"])
            print("made", i, flush=True)
        for day in sorted(days):
            posts(day)
