import json, re, importlib.util
src = open("episode.py").read(); T = json.load(open("timing.json")); st = T["starts"]
s = importlib.util.spec_from_file_location("e", "episode.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
def ts(x): x = int(x); return f"{x//60}:{x%60:02d}"
caps = re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)', src)
idx = [i for i, (t, sh, o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx) == len(caps), (len(idx), len(caps))
lines = ["0:00 Cold open: Cairns, Queensland, 1943"] + [f"{ts(st[i])} {n}. {t.title()}" for i, (n, t) in zip(idx, caps)]
title = "Several Hundred Volunteers Were Infected With Malaria on Purpose"
desc = """In 1943 Australian Army doctor Neil Hamilton Fairley asked soldiers to volunteer to be infected with malaria, so that doctors could test whether a daily tablet could hold off the disease in a war. The Australian Dictionary of Biography says several hundred volunteers were infected without a single death. This documentary follows malaria in the Pacific war, from MacArthur's worry in 1943 and the shortage of quinine to the Cairns research unit and the U.S. Army's malaria control organization, using official histories.

This is episode 24 of KEPT ALIVE (WAR MEDICINE), a series on how medicine keeps people alive under pressure. All footage is illustrative archival film, marked on screen: no film of Cairns, of the volunteers or of the Australian units is shown. Counts differ between sources (about 700 men passed through the unit according to the Australian War Memorial); the film says whose number it uses. Rates are annual rates unless the film says otherwise.

Chapters:
""" + "\n".join(lines) + """

Sources:
- Medical Department, U.S. Army, "Preventive Medicine in World War II, Volume VI, Communicable Diseases: Malaria" (Office of the Surgeon General, 1963): https://collections.nlm.nih.gov/ocr/nlm:nlmuid-1278003RX5-mvpart
- U.S. Navy, "Military Malaria Control in the Field", NAVMED 142 (GPO, 1944): https://collections.nlm.nih.gov/ocr/nlm:nlmuid-101708659-bk
- Military Health System, MSMR, "Post-infection symptoms in U.S. soldiers with malaria during the Second World War" (2026): https://health.mil/News/Articles/2026/02/01/MSMR-Malaria-Post-Infection-World-War-II
- Australian Dictionary of Biography, "Fairley, Sir Neil Hamilton (1891-1966)": https://adb.anu.edu.au/biography/fairley-sir-neil-hamilton-10145
- Prosser and Clark, Medical Journal of Australia 2011;194(8), "The war on malaria and Nora Heysen's documentation of Australian medical research through art between 1943 and 1945": https://www.mja.com.au/journal/2011/194/8/war-malaria-and-nora-heysens-documentation-australian-medical-research-through
- Australian War Memorial, film record F07251 "Malaria research unit": https://awm.gov.au/collection/F07251
- Australian War Memorial, "The War on Malaria": https://www.awm.gov.au/articles/blog/the-war-on-malaria

Footage (public-domain films via the Internet Archive; illustrative, NOT the events described): "Malaria" (U.S. Public Health Service, 1944); "Health Education Against Malaria" (U.S. Public Health Service, 1944); United News newsreels (1942-43, National Archives); U.S. Army film ADC-164 (New Georgia, 1943); U.S. Navy films NPC-1210a, NPC-1840, NPC-4222 and BPR-1130 (Solomon Islands, 1942-43); U.S. Army film "Malaria Prevention" (1967, marked NOT WWII).

Music and sound effects: library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Army, the U.S. Navy, the U.S. Department of Defense or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #ww2 #malaria"""
assert "<" not in desc and ">" not in desc
open("youtube_description.txt", "w").write(desc)
tags = ["malaria", "ww2 malaria", "neil fairley", "cairns malaria research unit", "pacific war medicine", "war medicine", "medical history", "military medicine", "new guinea 1943", "atebrin", "mosquito borne disease", "ww2 documentary", "macarthur malaria", "australian army", "medical documentary"]
meta = {"channel": "keptalive", "title": title, "description": desc, "tags": tags, "categoryId": "27", "publishAt": "2026-12-23T18:00:00Z", "type": "long"}
json.dump(meta, open("meta.json", "w"), indent=1); print(len(desc.encode()), len(title)); print("\n".join(lines))
