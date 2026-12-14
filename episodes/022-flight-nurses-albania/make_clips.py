#!/usr/bin/env python3
"""EP 22 footage composites k22_* (1920x1080, 30p, silent AAC) -> /home/claude/clips/<id>.mp4, registered ({"cuts": []}) in clips.json.
Sequential allocation: every line that uses a composite takes the NEXT `need` seconds of it (no source second is used twice);
offsets -> k22_offsets.json (episode.py reads it). ALL footage ILLUSTRATIVE (footage_plan.md). Downloads: archive.org derivatives -> /home/claude/dl022.
usage: make_clips.py [clip ids...]     (needs dur.json = per-line durations, written by `make_clips.py plan`)
Films: a=NPC-8916 b=NPC-8940 c=NPC-11498 d=NPC-2656a e=ARC-38954 f=ARC-38950 g=ARC-38969 h=NPC-1498b i=NPC-1912 j=ARC-39000 k=NPC-4932"""
import subprocess, sys, os, hashlib, json
DL = "/home/claude/dl022"; OUT = "/home/claude/clips"; TMP = DL + "/seg"; HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(TMP, exist_ok=True); W, H = 1920, 1080
FILMS = {  # key: (file, active crop x,y,w,h = picture without burned-in timecode)
 "a": ("NPC-8916.mp4", (0, 0, 1280, 720)), "b": ("NPC-8940.mp4", (0, 0, 640, 360)), "c": ("NPC-11498.mp4", (0, 0, 640, 360)),
 "d": ("NPC-2656a.mp4", (0, 0, 640, 272)), "e": ("ARC-38954.mp4", (0, 0, 640, 360)), "f": ("ARC-38950.mp4", (0, 0, 640, 360)),
 "g": ("ARC-38969.mp4", (0, 0, 640, 360)), "h": ("NPC-1498b.mp4", (0, 0, 640, 276)), "i": ("NPC-1912.mp4", (0, 0, 640, 282)),
 "j": ("ARC-39000.mp4", (0, 0, 640, 360)), "k": ("NPC-4932.mp4", (0, 0, 640, 254))}
# windows (film, start, end[, opts]) in composite order
WIN = {
 "k22_r4d": [("a", 64, 80), ("a", 198, 251), ("a", 282, 316), ("a", 318, 366), ("a", 366, 430), ("a", 430, 500)],
 "k22_iwo": [("b", 66, 110), ("b", 140, 156), ("b", 448, 488)],
 "k22_nurse": [("d", 10, 16), ("a", 450, 486)],
 "k22_c54": [("c", 84, 107), ("c", 130, 149)],
 "k22_tunisia": [("f", 58, 79), ("f", 84, 93), ("e", 350, 366), ("e", 420, 446), ("e", 504, 528), ("e", 534, 562), ("e", 276, 292)],
 "k22_sicily": [("g", 320, 343), ("g", 370, 398), ("h", 5, 18), ("h", 20, 112), ("h", 115, 132), ("i", 6, 135), ("i", 138, 190), ("i", 264, 298)],
 "k22_naples": [("k", 12, 119), ("k", 231, 308), ("k", 126, 230)],
 "k22_alps": [("j", 216, 220), ("j", 72, 79), ("j", 46, 52), ("j", 264, 270), ("e", 294, 299), ("e", 324, 348), ("e", 372, 379), ("f", 70, 74), ("f", 85, 93), ("e", 534, 562), ("e", 240, 244)],
}
# (clip, line index, kind 'c' = footage shot / 'b' = card background); lines in order of use
USES = [("k22_r4d", 0, "c"), ("k22_r4d", 1, "c"), ("k22_alps", 2, "c"), ("k22_r4d", 3, "b"), ("k22_c54", 4, "b"), ("k22_nurse", 5, "c"), ("k22_c54", 6, "c"),
 ("k22_naples", "7x", "b"), ("k22_r4d", 8, "b"), ("k22_naples", 9, "c"), ("k22_r4d", 11, "c"), ("k22_c54", 12, "b"), ("k22_nurse", 13, "c"), ("k22_naples", 15, "c"),
 ("k22_naples", 16, "b"), ("k22_tunisia", 17, "b"), ("k22_tunisia", 18, "c"), ("k22_tunisia", "18g", "b"), ("k22_tunisia", 19, "c"), ("k22_tunisia", 20, "b"),
 ("k22_sicily", 21, "c"), ("k22_naples", 22, "c"), ("k22_sicily", 23, "c"), ("k22_naples", 24, "b"), ("k22_r4d", 25, "c"), ("k22_alps", 26, "c"),
 ("k22_naples", 27, "c"), ("k22_alps", 28, "c"), ("k22_naples", 29, "c"), ("k22_tunisia", 30, "c"), ("k22_tunisia", 7, "b"), ("k22_alps", 31, "c"), ("k22_naples", 32, "c"),
 ("k22_naples", 33, "b"), ("k22_sicily", 34, "b"), ("k22_sicily", 35, "c"), ("k22_r4d", 37, "c"), ("k22_naples", 38, "b"), ("k22_r4d", 39, "c"),
 ("k22_r4d", 40, "b"), ("k22_naples", 41, "c"), ("k22_r4d", 42, "c"), ("k22_c54", 43, "c"), ("k22_r4d", 44, "c"), ("k22_naples", 45, "b")]
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
def run(c): subprocess.run(["nice", "-n", "10"] + c, check=True)

def need_table():
    d = json.load(open(HERE + "/dur.json"))  # per-line seconds incl. gap
    n = {}
    for c, i, k in USES:
        if i == "18g": n[(c, i)] = round(d["18"] / 2 + 1.5, 2)
        elif i == 18: n[(c, i)] = round(d["18"] / 2 + 1.0, 2)
        else: n[(c, i)] = round(d[str(i).rstrip("x")] + (1.3 if k == "c" else 1.3), 2)
    return n

def seg_film(k, ss, d, out, o):
    fn, (ax, ay, aw, ah) = FILMS[k]
    cw = aw; ch = cw * 9 / 16
    if ch > ah: ch = ah; cw = ch * 16 / 9
    cw = int(cw) // 2 * 2; ch = int(ch) // 2 * 2
    x = int(ax + 0.5 * (aw - cw)); y = int(ay + 0.0 * (ah - ch))
    vf = f"framerate=fps=30,crop={cw}:{ch}:{x}:{y},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5,setsar=1,format=yuv420p"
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
    for k, a, b, *o in WIN[name]:
        d = round(b - a, 3); key = hashlib.md5(repr((k, a, b)).encode()).hexdigest()[:8]; out = f"{TMP}/{name}_{len(segs)}_{key}.mp4"
        if not os.path.exists(out): seg_film(k, a, d, out, {})
        segs.append(out); wins.append([round(t, 2), k, a, b]); t += d
    concat(name, segs)
    wp = f"{OUT}/k22_windows.json"; w = json.load(open(wp)) if os.path.exists(wp) else {}; w[name] = wins; json.dump(w, open(wp, "w"), indent=1)
    print("made", name, round(t, 1), "s", flush=True)

def plan():
    n = need_table(); off = {}; used = {}
    for c, i, k in USES:
        o = used.get(c, 0.2); off[f"{c}|{i}"] = round(o, 2); used[c] = o + n[(c, i)]
    for c, u in used.items():
        have = sum(b - a for _, a, b, *_ in WIN[c]) if c in WIN else 999
        print(c, "uses", round(u, 1), "of", have, "OK" if u <= have else "SHORT !!!")
    json.dump(off, open(HERE + "/k22_offsets.json", "w"), indent=1)

# ---- k22_pages: three 25-s strips (AFMS article text; Craven & Cate p.538; p.210), slow push-in on the highlighted paragraph
IMG = "/home/claude/work22/img"
SEC = 25
def afms_page():
    from PIL import Image, ImageDraw, ImageFont
    pw, ph = 1800, 2400; im = Image.new("RGB", (pw, ph), (244, 242, 236)); d = ImageDraw.Draw(im)
    fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 54); fr = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 44)
    fs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
    def wrap(t, f, wd):
        ws, ln, out = t.split(), "", []
        for w in ws:
            if d.textlength(ln + " " + w, font=f) > wd and ln: out.append(ln); ln = w
            else: ln = (ln + " " + w).strip()
        return out + [ln]
    y = 90; d.text((100, y), "airforcemedicine.af.mil  ·  U.S. AIR FORCE MEDICAL SERVICE", font=fs, fill=(90, 90, 90)); y += 90
    for l in wrap("This Month in AFMS History: Lt. Elsie Ott and the first official aeromedical evacuation flight", fb, pw - 200): d.text((100, y), l, font=fb, fill=(20, 20, 20)); y += 74
    y += 50; bands = None
    paras = ["After making four more stops, the C-87 landed at Morrison Field in Florida on January 23. The next day, Ott and her wards flew to Bolling Field, Washington, D.C., where medical attendants met the patients and transferred them to Walter Reed Hospital.",
             "“The future success and development of air evacuation rested in the hands of Lt Ott during those seven days,” stated an Army Air Corps officer. “Had she failed it would be difficult to regain the lost confidence of all concerned.”",
             "When locals charged her patients for their meals at each stop, Ott personally paid for those who had no money. She arranged for further air transportation at Accra and West Palm Beach."]
    for pi, p in enumerate(paras):
        ls = wrap(p, fr, pw - 200); y0 = y
        for l in ls: d.text((100, y), l, font=fr, fill=(25, 25, 25)); y += 68
        if pi == 1: bands = (y0, y)
        y += 56
    return im, bands

def pages_strips():
    from PIL import Image, ImageDraw, ImageFilter, ImageChops
    Image.MAX_IMAGE_PIXELS = None; segs = []
    specs = [("afms", None, None), ("n638", (0.080, 0.275), "s638"), ("n270", (0.795, 0.915), "s270")]
    for i, (nm, fr, fn) in enumerate(specs):
        if nm == "afms":
            page, (y0, y1) = afms_page(); bands = [(y0, y1)]; x0, x1 = 80, page.width - 80
        else:
            page = Image.open(f"{IMG}/{fn}.jpg").convert("RGB"); bands = [(int(fr[0] * page.height), int(fr[1] * page.height))]; x0, x1 = int(page.width * 0.07), int(page.width * 0.93)
        hl = Image.new("RGB", page.size, (255, 225, 60)); mask = Image.new("L", page.size, 0)
        for a, b in bands: ImageDraw.Draw(mask).rectangle([x0, a - 14, x1, b + 14], fill=255)
        page = Image.composite(ImageChops.multiply(page, hl), page, mask)
        yc = (bands[0][0] + bands[-1][1]) // 2; Hh = int(page.width * 1080 / 980); top = max(0, min(page.height - Hh, yc - Hh // 2))
        fg = page.crop((0, top, page.width, top + Hh)).resize((980, 1080), Image.LANCZOS)
        bg = page.resize((1920, int(page.height * 1920 / page.width))).crop((0, 200, 1920, 1280)).filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.35))
        bg.paste(fg, (470, 0)); bg = bg.resize((3840, 2160), Image.LANCZOS); png = f"{TMP}/pg_{nm}.png"; bg.save(png)
        out = f"{TMP}/k22_pages_{i}.mp4"
        n = SEC * 30; vf = f"zoompan=z='min(zoom+0.0004,1.3)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps=30,format=yuv420p"
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf", vf, "-frames:v", str(n), "-an"] + ENC + [out]); segs.append(out)
    concat("k22_pages", segs); print("made k22_pages", flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "plan": plan(); sys.exit()
    for n in (a or list(WIN) + ["k22_pages"]):
        pages_strips() if n == "k22_pages" else build(n)
