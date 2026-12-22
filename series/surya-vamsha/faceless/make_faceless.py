"""Render a faceless story short (English, US audience) from a story JSON.

    python3 make_faceless.py stories/us-001.json      -> out/us-001.mp4 (+ qc/us-001.jpg, qc/us-001.txt)

Story JSON: {"id", "voice", "speed", "scenes": [{"text", "img", "fx"?, "fy"?}], ...posting fields}
Style follows STYLE_GUIDE.md: one picture per sentence, slow push-in, two-word captions with the
spoken word in red, a dry narrator over a quiet bed, no intro and no end card.
"""
import difflib, json, os, re, subprocess, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, QC, TMP = (os.path.join(HERE, d) for d in ("out", "qc", "tmp"))
KOK = os.environ.get("KOKORO_DIR", "/tmp/claude-0/-home-user-YTSKILL/f8295009-901a-5e2d-8c34-064b4cbea9be/scratchpad/kokoro")
W, H, FPS, SR = 1080, 1920, 30, 24000
GAP = 0.14            # silence between sentences
LEAD = 0.25           # silence before the first word

_k = _w = None
def kokoro():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(f"{KOK}/kokoro-v1.0.onnx", f"{KOK}/voices-v1.0.bin")
    return _k

def whisper():
    global _w
    if _w is None:
        from faster_whisper import WhisperModel
        _w = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=2)
    return _w

def trim(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    return a[max(idx[0] - 240, 0): idx[-1] + 480] if len(idx) else a

def voice(s):
    parts, spans, t = [np.zeros(int(LEAD * SR), np.float32)], [], LEAD
    for sc in s["scenes"]:
        a, sr = kokoro().create(sc["text"], voice=s.get("voice", "am_michael"), speed=s.get("speed", 1.05), lang="en-us")
        assert sr == SR
        a = trim(a.astype(np.float32))
        spans.append((t, t + len(a) / SR)); t += len(a) / SR + GAP
        parts += [a, np.zeros(int(GAP * SR), np.float32)]
    audio = np.concatenate(parts)
    return audio, spans

def norm(w): return re.sub(r"[^a-z0-9']", "", w.lower())

def word_times(audio, s, spans):
    """Script words with (start, end), taken from Whisper word timestamps, falling back to even spacing per sentence."""
    script = []
    for i, sc in enumerate(s["scenes"]):
        for w in sc["text"].split():
            script.append({"w": w, "scene": i})
    from scipy.signal import resample_poly          # Whisper expects 16 kHz; Kokoro gives 24 kHz
    a16 = resample_poly(audio, 16000, SR).astype(np.float32) if SR != 16000 else audio
    segs, _ = whisper().transcribe(a16, language="en", word_timestamps=True, beam_size=1)
    heard = [(x.word.strip(), x.start, x.end) for sg in segs for x in sg.words]
    sm = difflib.SequenceMatcher(a=[norm(x["w"]) for x in script], b=[norm(h[0]) for h in heard], autojunk=False)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            script[blk.a + k]["t"] = (heard[blk.b + k][1], heard[blk.b + k][2])
    # fill gaps: spread unmatched words evenly between known neighbours inside their sentence span
    for i, sc in enumerate(s["scenes"]):
        idx = [j for j, x in enumerate(script) if x["scene"] == i]
        a0, a1 = spans[i]
        j = 0
        while j < len(idx):
            if "t" in script[idx[j]]: j += 1; continue
            run = j                               # a run of unmatched words idx[run..j2-1]
            while j < len(idx) and "t" not in script[idx[j]]: j += 1
            lo = script[idx[run - 1]]["t"][1] if run > 0 else a0
            hi = script[idx[j]]["t"][0] if j < len(idx) else a1
            step = max(0.08, (hi - lo) / (j - run))
            for n, jj in enumerate(idx[run:j]):
                script[jj]["t"] = (lo + n * step, lo + (n + 1) * step)
    # keep every word inside its own sentence's audio span and in strictly increasing order,
    # so a wrong Whisper match can't stretch a caption across scenes or overlap the next one
    fixed = 0
    for i, sc in enumerate(s["scenes"]):
        idx = [j for j, x in enumerate(script) if x["scene"] == i]
        a0, a1 = spans[i]
        n = len(idx)
        for k, j in enumerate(idx):
            st, en = script[j]["t"]
            st2 = min(max(st, a0), a1 - 0.05 * (n - k))
            en2 = min(max(en, st2 + 0.05), a1)
            if abs(st2 - st) > 0.15: fixed += 1
            script[j]["t"] = (st2, en2)
        prev = a0 - 1
        for k, j in enumerate(idx):
            st, en = script[j]["t"]
            if st <= prev:
                if prev + 0.04 - st > 0.15: fixed += 1
                st = prev + 0.04
            script[j]["t"] = (st, max(en, st + 0.04)); prev = st
    s["_fixed_words"] = fixed
    matched = sum(1 for blk in sm.get_matching_blocks() for _ in range(blk.size))
    return script, matched / max(1, len(script)), " ".join(h[0] for h in heard)

def ass_time(t):
    h, r = divmod(max(t, 0), 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"

def captions(words, path, end):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,1,0,1,7,4,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    chunks = []
    i = 0
    while i < len(words):              # two words per chunk, never across sentences
        c = [words[i]]
        if i + 1 < len(words) and words[i + 1]["scene"] == words[i]["scene"] and len(words[i]["w"]) + len(words[i + 1]["w"]) <= 16:
            c.append(words[i + 1])
        chunks.append(c); i += len(c)
    for ci, c in enumerate(chunks):
        c_end = chunks[ci + 1][0]["t"][0] if ci + 1 < len(chunks) else end
        for wi, w in enumerate(c):
            st = w["t"][0]
            en = c[wi + 1]["t"][0] if wi + 1 < len(c) else c_end
            txt = " ".join(("{\\c&H2A30E8&}" + x["w"].upper() + "{\\c&HFFFFFF&}") if k == wi else x["w"].upper()
                           for k, x in enumerate(c))
            pop = "{\\fscx108\\fscy108\\t(0,90,\\fscx100\\fscy100)}" if wi == 0 else ""
            ev.append([st, max(en, st + 0.05), f"Cap,,0,0,0,,{{\\pos({W//2},{int(H*0.47)})}}{pop}{txt}"])
    ev.sort(key=lambda e: e[0])
    for k in range(len(ev) - 1):                 # never two captions on screen at once
        ev[k][1] = min(ev[k][1], ev[k + 1][0])
    lines = [f"Dialogue: 0,{ass_time(a)},{ass_time(b)},{t}" for a, b, t in ev if b - a >= 0.02]
    open(path, "w", encoding="utf-8").write(head + "\n".join(lines) + "\n")

def picture(sc, sid, n):
    from PIL import Image, ImageEnhance
    BW, BH = int(W * 1.12), int(H * 1.12)
    im = Image.open(sc["img"]).convert("RGB")
    k = max(BW / im.width, BH / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    fx, fy = sc.get("fx", 0.5), sc.get("fy", 0.45)
    x = min(max(round(fx * im.width - BW / 2), 0), im.width - BW)
    y = min(max(round(fy * im.height - BH / 2), 0), im.height - BH)
    im = ImageEnhance.Brightness(im.crop((x, y, x + BW, y + BH))).enhance(0.86)
    p = os.path.join(TMP, f"{sid}-{n}.png"); im.save(p); return p

def render(story_path):
    s = json.load(open(story_path)); sid = s["id"]
    for d in (OUT, QC, TMP): os.makedirs(d, exist_ok=True)
    audio, spans = voice(s)
    total = len(audio) / SR + 0.6
    wav = os.path.join(TMP, sid + ".wav"); sf.write(wav, np.concatenate([audio, np.zeros(int(0.6 * SR), np.float32)]), SR)
    words, match, heard = word_times(audio, s, spans)
    ass = os.path.join(TMP, sid + ".ass"); captions(words, ass, total)
    # each picture holds from its sentence start (first one from 0) to the next sentence start
    starts = [0.0] + [sp[0] for sp in spans[1:]]
    durs = [(starts[i + 1] if i + 1 < len(starts) else total) - starts[i] for i in range(len(starts))]
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for i, sc in enumerate(s["scenes"]):
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{durs[i]:.3f}", "-i", picture(sc, sid, i)]
    cmd += ["-i", wav, "-f", "lavfi", "-t", f"{total:.2f}", "-i",
            "aevalsrc='0.05*sin(2*PI*55*t)*(0.6+0.4*sin(2*PI*0.08*t))+0.03*sin(2*PI*82.4*t)':s=48000"]
    fl = []
    for i, d in enumerate(durs):
        n = max(1, int(d * FPS))
        z = "in" if i % 2 == 0 else "out"
        zexpr = f"1+0.05*on/{n}" if z == "in" else f"1.05-0.05*on/{n}"
        fl.append(f"[{i}:v]scale={int(W*1.12)}:{int(H*1.12)},zoompan=z='{zexpr}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s={W}x{H}:fps={FPS},setsar=1[v{i}]")
    k = len(durs)
    fl.append("".join(f"[v{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=0,ass='{ass}',format=yuv420p[v]")
    fl.append(f"[{k}:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80[vo];"
              f"[{k+1}:a]lowpass=f=300,volume=0.35[bed];[vo][bed]amix=inputs=2:duration=first:normalize=0,"
              f"loudnorm=I=-14:TP=-1.5:LRA=7[a]")
    out = os.path.join(OUT, sid + ".mp4")
    cmd += ["-filter_complex", ";".join(fl), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium",
            "-crf", "20", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart",
            "-t", f"{total:.2f}", out + ".part.mp4"]
    subprocess.run(cmd, check=True)
    os.replace(out + ".part.mp4", out)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", f"fps={len(durs)/total:.4f},scale=180:-1,tile=6x2",
                    "-frames:v", "1", os.path.join(QC, sid + ".jpg")], check=True)
    script_txt = " ".join(sc["text"] for sc in s["scenes"])
    open(os.path.join(QC, sid + ".txt"), "w").write(f"duration {total:.1f}s  words {len(words)}  whisper-match {match:.0%}  timing-fixes {s.get('_fixed_words',0)}\n\nSCRIPT: {script_txt}\n\nHEARD:  {heard}\n")
    print(f"made {sid} {total:.1f}s match {match:.0%}")
    return out, total, match

if __name__ == "__main__":
    for p in sys.argv[1:]: render(p)
