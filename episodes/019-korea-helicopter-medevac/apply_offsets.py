"""Rewrite C("k19_x", N) offsets, _BGS and _TAG in episode.py from /home/claude/clips/k19_offsets.json."""
import json, re, collections
O = json.load(open("/home/claude/clips/k19_offsets.json"))
src = open("episode.py").read()
seen = collections.Counter()
def rep(m):
    clip = m.group(1)
    ids = [k for k in O[clip] if k.startswith("L")]
    i = seen[clip]; seen[clip] += 1
    return 'C("%s", %.1f)' % (clip, O[clip][ids[i]])
src = re.sub(r'C\("(k19_\w+)", [0-9.]+\)', rep, src)
order = [("field","BG4"),("heli","BG5"),("field","BG11"),("hosp","BG18"),("heli","BG22"),("map","BG26"),
         ("maint","BG32"),("end","BG40"),("field","BG42"),("heli","BG46"),("field","BG52"),("hosp","BG54")]
bgs = "_BGS = [" + ", ".join('("k19_%s", %.1f)' % (c, O["k19_"+c][b]) for c, b in order) + "]"
src = re.sub(r'^_BGS = \[.*\]$', bgs, src, flags=re.M)
T = {
 "open": ("KOREA-ERA U.S. MARINE FILM · ARCHIVAL", "ILLUSTRATIVE · NOT THIS EVENT"),
 "heli": ("1950s HELICOPTER FILM · ARCHIVAL", "ILLUSTRATIVE · NOT THIS EVENT"),
 "field": ("KOREA-ERA MARINE AND ARMY FILM", "ILLUSTRATIVE · NOT THIS EVENT"),
 "hosp": ("ARMY MOBILE HOSPITAL FILM, 1951 · ARCHIVAL", "ILLUSTRATIVE · NOT THIS EVENT"),
 "early": ("1860s PHOTOS · 1909 · 1943 · 1918 FILM", "ILLUSTRATIVE · NOT THIS EVENT"),
 "ship": ("U.S. NAVY SHIP FILM · ARCHIVAL", "ILLUSTRATIVE · NOT THIS EVENT"),
 "maint": ("ARMY H-19 TRAINING FILM, 1956", "ILLUSTRATIVE · NOT THIS EVENT"),
 "end": ("ARCHIVAL HELICOPTER FILM · 1960s", "ILLUSTRATIVE · NOT KOREA"),
}
for k, (a, b) in T.items():
    src = re.sub(r'^ "%s": \(.*\),$' % k, ' "%s": ("%s", "%s"),' % (k, a, b), src, flags=re.M)
open("episode.py", "w").write(src)
print(seen)
