#!/usr/bin/env python3
"""EP 21 footage composites k21_* (1920x1080, 30p, silent AAC) -> /home/claude/clips/<id>.mp4, registered ({"cuts": []}) in clips.json;
windows -> /home/claude/clips/k21_windows.json. ALL footage ILLUSTRATIVE (footage_plan.md). Downloads: archive.org derivatives -> /home/claude/dl021 (not in git).
usage: make_clips.py [fetch] [sheets <ids..>] [clip ids...]   (sheets = 4-s contact sheets of the windows -> /home/claude/cs21)
Films: a=NPC-5152 b=NPC-4363 c=NPC-2017 d=NPC-4287 e=NPC-4358 f=ADC-1577e g=NPC-4338 h=gov.archives.arc.38939 (4:3) i=gov.archives.arc.2894 (4:3) j=NPC-4356a
NPC films are 640x360 with a burned-in timecode in the lower part: the 16:9 crop uses only the active top part (a: 262 px, others 280 px), then scales to 1080p."""
import subprocess, sys, os, hashlib, json
DL = "/home/claude/dl021"; OUT = "/home/claude/clips"; TMP = DL + "/seg"; CS = "/home/claude/cs21"; HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True); os.makedirs(CS, exist_ok=True)
W, H = 1920, 1080; A = "https://archive.org/download/"
FILMS = {  # key: (file, archive id, active crop x,y,w,h)
 "a": ("NPC-5152.mp4", "NPC-5152", (0, 0, 640, 262)), "b": ("NPC-4363.mp4", "NPC-4363", (0, 0, 640, 280)),
 "c": ("NPC-2017.mp4", "NPC-2017", (0, 0, 640, 280)), "d": ("NPC-4287.mp4", "NPC-4287", (0, 0, 640, 280)),
 "e": ("NPC-4358.mp4", "NPC-4358", (0, 0, 640, 280)), "f": ("ADC-1577e.mp4", "ADC-1577e", (0, 0, 640, 280)),
 "g": ("NPC-4338.mp4", "NPC-4338", (0, 0, 640, 280)), "h": ("gov.archives.arc.38939_512kb.mp4", "gov.archives.arc.38939", (2, 0, 316, 240)),
 "i": ("gov.archives.arc.2894_512kb.mp4", "gov.archives.arc.2894", (3, 0, 314, 240)), "j": ("NPC-4356a.mp4", "NPC-4356a", (0, 0, 640, 280))}
PLAN = json.load(open(os.path.join(HERE, "k21_plan.json")))
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(c): subprocess.run(["nice", "-n", "10"] + c, check=True)

def fetch():
    os.makedirs(DL, exist_ok=True)
    for k, (fn, i, _) in FILMS.items():
        if not os.path.exists(f"{DL}/{fn}"): run(["curl", "-sL", "--retry", "3", "-o", f"{DL}/{fn}", f"{A}{i}/{fn}"])

def seg_film(k, ss, d, out, o):
    fn, _, (ax, ay, aw, ah) = FILMS[k]
    z = o.get("z", 1.0); by = o.get("by", 0.5); fx = o.get("fx", 0.5)
    cw = aw / z; ch = cw * 9 / 16
    if ch > ah / z: ch = ah / z; cw = ch * 16 / 9      # crop-fill 16:9 from the active picture (no timecode)
    cw = int(cw) // 2 * 2; ch = int(ch) // 2 * 2
    x = int(ax + fx * (aw - cw)); y = int(ay + by * (ah - ch))
    vf = f"framerate=fps=30,crop={cw}:{ch}:{x}:{y},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6,setsar=1,format=yuv420p"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss}", "-i", f"{DL}/{fn}", "-t", f"{d}", "-vf", vf, "-r", "30", "-an"] + ENC + [out])

def register(name):
    p = f"{OUT}/clips.json"; m = json.load(open(p)); m[name] = {"cuts": []}; json.dump(m, open(p, "w"), indent=1)

def concat(name, segs):
    lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{OUT}/{name}.mp4"])
    register(name)

def build(name):
    segs, t, wins = [], 0.0, []
    for k, a, b, o in PLAN[name]:
        d = round(b - a, 3); key = hashlib.md5(repr((k, a, b, o)).encode()).hexdigest()[:8]; out = f"{TMP}/{name}_{len(segs)}_{key}.mp4"
        if not os.path.exists(out): seg_film(k, a, d, out, o)
        segs.append(out); wins.append([round(t, 2), k, a, b]); t += d
    concat(name, segs)
    wp = f"{OUT}/k21_windows.json"; w = json.load(open(wp)) if os.path.exists(wp) else {}; w[name] = wins; json.dump(w, open(wp, "w"), indent=1)
    print("made", name, round(t, 1), "s", flush=True)

def sheets(names, step=4):
    from PIL import Image, ImageDraw
    for name in names:
        for wi, (k, a, b, o) in enumerate(PLAN[name]):
            fn = FILMS[k][0]; ts = []; t = a
            while t < b - 0.5: ts.append(t); t += step
            ts.append(b - 0.7); tiles = []
            for t in ts:
                p = f"{CS}/_t.png"
                subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t}", "-i", f"{DL}/{fn}", "-frames:v", "1", "-vf", "scale=240:-2", p], check=True)
                im = Image.open(p).convert("RGB"); d = ImageDraw.Draw(im); d.rectangle([0, 0, 52, 14], fill=(0, 0, 0)); d.text((2, 1), f"{t:.0f}s", fill=(255, 255, 0)); tiles.append(im)
            cols = 8; tw = max(i.width for i in tiles); th = max(i.height for i in tiles); rows = (len(tiles) + cols - 1) // cols
            sh = Image.new("RGB", (cols * tw, rows * th))
            for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * tw, (i // cols) * th))
            sh.save(f"{CS}/{name}_{wi}_{k}_{a}-{b}.jpg", quality=85); print("sheet", name, wi, k, a, b, flush=True)

# ---- k21_pages: six 24-s strips of Kendrick, Blood Program in World War II (archive.org DTIC_ADA286756; leaf = printed page + 25; Foreword = leaves 7-8)
IMG = "/home/claude/work21/img"
# (leaf, [(y0, y1) highlighted rows in original page pixels])   p.461 four items | p.464 NRC meeting | p.468 July-1 report | p.488 Hawley radiogram | p.493 10 Aug conference | Foreword
PAGES = [(486, [(1013, 1230)]), (489, [(2172, 2279)]), (493, [(1931, 2429)]), (513, [(1196, 1457)]), (518, [(1482, 1530), (2322, 2369)]), (7, [(791, 951)])]
def build_pages(name="k21_pages"):
    from PIL import Image, ImageDraw, ImageFilter, ImageChops
    Image.MAX_IMAGE_PIXELS = None; segs = []
    for i, (p, bands) in enumerate(PAGES):
        im = f"{IMG}/p{p}.jpg"
        if not os.path.exists(im): run(["curl", "-sL", "-o", im, f"{A}DTIC_ADA286756/page/n{p}.jpg"])
        page = Image.open(im).convert("RGB"); hl = Image.new("RGB", page.size, (255, 225, 60)); mask = Image.new("L", page.size, 0)
        for y0, y1 in bands: ImageDraw.Draw(mask).rectangle([150, y0 - 12, page.width - 130, y1 + 12], fill=255)
        page = Image.composite(ImageChops.multiply(page, hl), page, mask)
        yc = (bands[0][0] + bands[-1][1]) // 2; Hh = int(page.width * 1080 / 980); top = max(0, min(page.height - Hh, yc - Hh // 2))
        fg = page.crop((0, top, page.width, top + Hh)).resize((980, 1080), Image.LANCZOS)
        bg = page.resize((1920, int(page.height * 1920 / page.width))).crop((0, 200, 1920, 1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.35))
        bg.paste(fg, (470, 0)); bg = bg.resize((3840, 2160), Image.LANCZOS); png = f"{TMP}/pg_{p}.png"; bg.save(png)
        out = f"{TMP}/{name}_{i}.mp4"
        vf = "zoompan=z='min(zoom+0.0004,1.3)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=720:s=1920x1080:fps=30,format=yuv420p"
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf", vf, "-frames:v", "720", "-an"] + ENC + [out]); segs.append(out)
    concat(name, segs); print("made", name, flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "fetch": fetch(); a = a[1:]
    if a and a[0] == "sheets": sheets(a[1:] or list(PLAN)); sys.exit()
    for n in (a or list(PLAN) + ["k21_pages"]):
        build_pages(n) if n == "k21_pages" else build(n)
