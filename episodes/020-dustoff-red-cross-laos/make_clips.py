#!/usr/bin/env python3
"""Builds the EP 20 footage composites k20_* (1920x1080, 30p, silent AAC via anullsrc) -> /home/claude/clips/<id>.mp4
and registers them ({"cuts": []}) in /home/claude/clips/clips.json; writes /home/claude/clips/k20_windows.json.
ALL footage is ILLUSTRATIVE (see footage_plan.md / sources.md). Downloads: python3 make_clips.py fetch -> /home/claude/dl020 (not in git).
usage: make_clips.py [fetch] [sheets <ids..>] [clip ids...]   (sheets = 4-s contact sheets of the windows -> /home/claude/cs)
Films: a=LC-55707 b=LC-55745 c=arc.34383 d=arc.33997 e=LC-55813a f=NVA 1972 g=dimoc.20051 h=Airpower at Khe Sanh i=LC-52426
4:3 films (c d g h): crop-fill to 16:9 (never blurred pillarbox), per-window bias/zoom; 59.94 'doubled' files: fps=30 first."""
import subprocess, sys, os, hashlib, json
DL = "/home/claude/dl020"; OUT = "/home/claude/clips"; TMP = DL + "/seg"; CS = "/home/claude/cs"
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True); os.makedirs(CS, exist_ok=True)
W, H = 1920, 1080
A = "https://archive.org/download/"
FETCH = {
 "LC-55707.mp4": "LC-55707", "LC-55745.mp4": "LC-55745", "gov.archives.arc.34383_512kb.mp4": "gov.archives.arc.34383",
 "gov.archives.arc.33997_512kb.mp4": "gov.archives.arc.33997", "LC-55813a.mp4": "LC-55813a",
 "NorthVietnameseArmyNVAInvasion04-28-1972-05-07-1972.mp4": "NorthVietnameseArmyNVAInvasion04-28-1972-05-07-1972",
 "gov.dod.dimoc.20051_512kb.mp4": "gov.dod.dimoc.20051", "Air.Power.At.Khe.Sahn_512kb.mp4": "Airpower_at_khe_sanh", "LC-52426.mp4": "LC-52426"}
# film -> (file, pre filter, source size w,h, active crop (x,y,w,h))
FILMS = {
 "a": ("LC-55707.mp4", "", (0, 0, 640, 360)), "b": ("LC-55745.mp4", "", (0, 0, 640, 360)),
 "c": ("gov.archives.arc.34383_512kb.mp4", "fps=30,", (0, 0, 320, 240)), "d": ("gov.archives.arc.33997_512kb.mp4", "fps=30,", (0, 0, 320, 240)),
 "e": ("LC-55813a.mp4", "", (0, 0, 640, 360)), "f": ("NorthVietnameseArmyNVAInvasion04-28-1972-05-07-1972.mp4", "", (0, 0, 640, 360)),
 "g": ("gov.dod.dimoc.20051_512kb.mp4", "fps=30,", (0, 0, 320, 240)), "h": ("Air.Power.At.Khe.Sahn_512kb.mp4", "", (0, 0, 317, 240)),
 "i": ("LC-52426.mp4", "", (0, 0, 640, 360)),
}
def f(k, a, d, **o): return ("film", k, a, d, o)   # o: by = vertical bias 0..1 (4:3 crop-fill), z = zoom>=1, fx = horizontal bias 0..1
PLAN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "k20_plan.json"))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "k20_plan.json")) else {}
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(c): subprocess.run(["nice", "-n", "10"] + c, check=True)

def fetch():
    for fn, i in FETCH.items():
        if not os.path.exists(f"{DL}/{fn}"): run(["curl", "-sL", "--retry", "3", "-o", f"{DL}/{fn}", f"{A}{i}/{fn}"])

def seg_film(k, ss, d, out, o):
    fn, pre, (ax, ay, aw, ah) = FILMS[k]
    z = o.get("z", 1.0); by = o.get("by", 0.5); fx = o.get("fx", 0.5)
    cw = aw / z; ch = cw * 9 / 16
    if ch > ah / z: ch = ah / z; cw = ch * 16 / 9      # fill 16:9 from the active picture
    cw = int(cw) // 2 * 2; ch = int(ch) // 2 * 2
    x = int(ax + fx * (aw - cw)); y = int(ay + by * (ah - ch))
    vf = f"{pre}framerate=fps=30,crop={cw}:{ch}:{x}:{y},scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss}", "-i", f"{DL}/{fn}", "-t", f"{d}", "-vf", vf, "-r", "30", "-an"] + ENC + [out])

def build(name):
    segs, t, wins = [], 0.0, []
    for k, a, b, o in PLAN[name]:
        d = round(b - a, 3)
        key = hashlib.md5(repr((k, a, b, o)).encode()).hexdigest()[:8]; out = f"{TMP}/{name}_{len(segs)}_{key}.mp4"
        if not os.path.exists(out): seg_film(k, a, d, out, o)
        segs.append(out); wins.append([round(t, 2), k, a, b]); t += d
    lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{OUT}/{name}.mp4"])
    p = f"{OUT}/clips.json"; m = json.load(open(p)); m[name] = {"cuts": []}; json.dump(m, open(p, "w"), indent=1)
    wp = f"{OUT}/k20_windows.json"; w = json.load(open(wp)) if os.path.exists(wp) else {}; w[name] = wins; json.dump(w, open(wp, "w"), indent=1)
    print("made", name, round(t, 1), "s", flush=True)

def sheets(names, step=4):
    from PIL import Image, ImageDraw
    for name in names:
        for wi, (k, a, b, o) in enumerate(PLAN[name]):
            fn = FILMS[k][0]; ts = []; t = a
            while t < b - 0.5: ts.append(t); t += step
            ts.append(b - 0.7)
            tiles = []
            for t in ts:
                p = f"{CS}/_t.png"
                subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t}", "-i", f"{DL}/{fn}", "-frames:v", "1", "-vf", "scale=-2:160", p], check=True)
                im = Image.open(p).convert("RGB"); d = ImageDraw.Draw(im); d.rectangle([0, 0, 52, 14], fill=(0, 0, 0)); d.text((2, 1), f"{t:.0f}s", fill=(255, 255, 0)); tiles.append(im)
            cols = 6; tw = max(i.width for i in tiles); rows = (len(tiles) + cols - 1) // cols
            sh = Image.new("RGB", (cols * tw, rows * 160)); 
            for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * tw, (i // cols) * 160))
            sh.save(f"{CS}/{name}_{wi}_{k}_{a}-{b}.jpg", quality=85); print("sheet", name, wi, k, a, b, flush=True)

# ---- k20_pages: five 20-s strips of Dorland & Nanney page images (archive.org dustoffarmyaerom00dorl_0, leaf = printed page + 11), original-pixel rows 2598x4361
IMG = "/home/claude/work/img"
PAGES = [(96, 2309, 2612), (97, 2488, 3038), (98, 440, 870), (128, 1021, 2012), (124, 597, 924)]   # p.85 armor/pistols, p.86 crosses, p.87 leaflet, p.117 casualties, p.113 'Ten air ambulances were destroyed'
def build_pages(name="k20_pages"):
    from PIL import Image, ImageDraw, ImageFilter, ImageChops
    Image.MAX_IMAGE_PIXELS = None
    segs = []
    for i, (p, y0, y1) in enumerate(PAGES):
        im = f"{IMG}/p{p}.jpg"
        if not os.path.exists(im): run(["curl", "-sL", "-o", im, f"{A}dustoffarmyaerom00dorl_0/page/n{p}.jpg"])
        page = Image.open(im).convert("RGB")
        hl = Image.new("RGB", page.size, (255, 225, 60)); mask = Image.new("L", page.size, 0)
        ImageDraw.Draw(mask).rectangle([150, y0 - 12, page.width - 130, y1 + 12], fill=255)
        page = Image.composite(ImageChops.multiply(page, hl), page, mask)
        yc = (y0 + y1) // 2; Hh = 2806; top = max(0, min(page.height - Hh, yc - Hh // 2))
        fg = page.crop((0, top, page.width, top + Hh)).resize((980, 1080), Image.LANCZOS)
        bg = page.resize((1920, int(page.height * 1920 / page.width))).crop((0, 200, 1920, 1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.35))
        bg.paste(fg, (470, 0)); bg = bg.resize((3840, 2160), Image.LANCZOS); png = f"{TMP}/pg_{p}.png"; bg.save(png)
        out = f"{TMP}/{name}_{i}.mp4"
        vf = "zoompan=z='min(zoom+0.0004,1.3)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1920x1080:fps=30,format=yuv420p"
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf", vf, "-frames:v", "600", "-an"] + ENC + [out]); segs.append(out)
    lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", f"{OUT}/{name}.mp4"])
    pj = f"{OUT}/clips.json"; m = json.load(open(pj)); m[name] = {"cuts": []}; json.dump(m, open(pj, "w"), indent=1); print("made", name, flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "fetch": fetch(); a = a[1:]
    if a and a[0] == "sheets": sheets(a[1:] or list(PLAN)); sys.exit()
    for n in (a or list(PLAN) + ["k20_pages"]):
        build_pages(n) if n == "k20_pages" else build(n)
