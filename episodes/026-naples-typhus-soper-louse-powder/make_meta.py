import json, re, importlib.util
src = open("episode.py").read(); T = json.load(open("timing.json")); st = T["starts"]
s = importlib.util.spec_from_file_location("e", "episode.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
def ts(x): x = int(x); return f"{x//60}:{x%60:02d}"
caps = re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)', src)
idx = [i for i, (t, sh, o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx) == len(caps), (len(idx), len(caps))
lines = ["0:00 Cold open: Naples, January 10, 1944"] + [f"{ts(st[i])} {n}. {t.title()}" for i, (n, t) in zip(idx, caps)]
title = "The Doctor Who Caught Typhus Was Sent to Stop It in Naples, 1943"
desc = """In December 1943 Fred L. Soper, who had spent six weeks in hospital with typhus earlier that year, reached Naples to help fight an epidemic of the disease with a white powder meant to kill body lice. On January 10, 1944, the typhus teams made 72,622 dustings in a single day. This documentary follows how the teams got there and what their own doctors said they could prove, and could not, using the 1947 paper by Soper and colleagues and the typhus team's own report.

This is episode 26 of KEPT ALIVE (WAR MEDICINE), a series on how medicine keeps people alive under pressure. All footage is archival film and is illustrative, marked on screen: no film of the dusting, the shelters or the stations is shown. "Dustings" are applications of powder, not numbers of people.

Chapters:
""" + "\n".join(lines) + """

Sources:
- F. L. Soper, W. A. Davis, F. S. Markham, L. A. Riehl, "Typhus fever in Italy, 1943-1945, and its control with louse powder," American Journal of Hygiene 45(3), 1947, National Library of Medicine, Profiles in Science, Fred L. Soper Papers: https://collections.nlm.nih.gov/ocr/nlm:nlmuid-101584650X40-doc
- "Report on the control of typhus in Naples, Italy, December 9, 1943 to January 2nd, 1944" (typed team report), NLM Fred L. Soper Papers: https://collections.nlm.nih.gov/ocr/nlm:nlmuid-101584650X123-doc
- National Library of Medicine, Profiles in Science, "World War II: Typhus Fever and Malaria in the Mediterranean": https://profiles.nlm.nih.gov/spotlight/vv/feature/typhus
- Northwestern University Galter Library, "Typhus and Malaria Commissions" (12th General Hospital Unit): https://sites.northwestern.edu/twelfthgeneralhospital/medical-surgical-service/typhus-commission
- U.S. Environmental Protection Agency, "DDT - A Brief History and Status": https://www.epa.gov/ingredients-used-pesticide-products/ddt-brief-history-and-status
- Centers for Disease Control and Prevention, "Typhus Fevers Basics": https://www.cdc.gov/typhus/about/index.html

Footage (public-domain U.S. government films via the Internet Archive; illustrative, NOT the events described): U.S. Navy films NPC-4931, NPC-4933, NPC-4934, NPC-4935 (Naples harbor and city, October 1943), NPC-1144b, NPC-1533a (December 1943, place not confirmed as Naples); National Archives films ARC-38981 (United News) and ARC-24348 ("The Liberation of Rome"); War Department Film Bulletin FB-168 ("Port Repairs", 1945).

Music and sound effects: library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Army, the U.S. Department of Defense, NIH, CDC or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #ww2 #typhus"""
assert "<" not in desc and ">" not in desc and len(desc.encode()) < 5000
open("youtube_description.txt", "w").write(desc)
tags = ["typhus", "naples 1944", "typhus naples", "fred soper", "louse powder", "ww2 medicine", "war medicine", "medical history", "military medicine", "ww2 documentary", "epidemic", "public health history", "medical documentary", "usa typhus commission", "world war 2 naples"]
meta = {"channel": "keptalive", "title": title, "description": desc, "tags": tags, "categoryId": "27", "publishAt": "2026-12-27T18:00:00Z", "type": "long", "packaging_ack": True}
json.dump(meta, open("meta.json", "w"), indent=1); print(len(desc.encode()), len(title)); print("\n".join(lines))
