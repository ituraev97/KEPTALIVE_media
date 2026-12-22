import json, re, importlib.util
src = open("episode.py").read(); T = json.load(open("timing.json")); st = T["starts"]
s = importlib.util.spec_from_file_location("e", "episode.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
def ts(x): x = int(x); return f"{x//60}:{x%60:02d}"
caps = re.findall(r'G\("chapter", case="[^"]*", n="([IVX]+)", t="([^"]+)"\)', src)
idx = [i for i, (t, sh, o) in enumerate(m.LINES) if any("chapter" in str(x) for x in sh)]
assert len(idx) == len(caps), (len(idx), len(caps))
lines = ["0:00 Cold open: Panama, 1905"] + [f"{ts(st[i])} {n}. {t.title()}" for i, (n, t) in zip(idx, caps)]
title = "Panama, 1905: They Tried to Fire the Doctor Fighting Yellow Fever"
alts = {"B": "Workers Fled Panama in 1905. One Colonel Blamed a Mosquito", "C": "Panama, 1905: Yellow Fever Flared. Roosevelt Had to Pick a Side"}
desc = """In 1905 yellow fever flared again on the Isthmus of Panama, workers were leaving, and Colonel William C. Gorgas, the Army doctor who insisted the disease was carried by one kind of mosquito, was under pressure to be removed from the canal project. This documentary follows Gorgas, the commission and President Roosevelt through 1905 as the sources tell it, and where they disagree.

This is episode 28 of KEPT ALIVE (WAR MEDICINE \u00b7 EP 28), a series on how medicine keeps people alive under pressure. Honest limits: no film of the 1905 epidemic, of a patient or of a ward exists in our set, so all footage is archival film from other years (1906 to 1927) and is marked illustrative on screen. The accounts differ on who tried to remove Gorgas (the Shonts commission in most; Roosevelt himself in one), on the date of the last yellow fever case (four dates in four sources) and on the exodus of workers; the 1905 case counts come from a 1947 address quoting a physician's count. The films show other places and years, never the events described.

Chapters:
""" + "\n".join(lines) + """

Sources (pages opened for this episode):
- W. C. Gorgas, "Sanitary Work on the Isthmus of Panama During the Last Three Years," Medical Record, 18 May 1907 (U.S. National Library of Medicine collections, nlmuid-101648340-bk): https://collections.nlm.nih.gov/catalog/nlm:nlmuid-101648340-bk
- T. W. Martin, "Doctor William Crawford Gorgas of Alabama," Newcomen Society address, 1947 (National Library of Medicine, nlmuid-2935038RX349-leaf)
- P. S. Sutter, "'The First Mountain to Be Removed': Yellow Fever Control and the Construction of the Panama Canal," Environmental History 21(2), 2016: https://pmc.ncbi.nlm.nih.gov/articles/PMC8932943/
- CDC, malaria history, "The Panama Canal"
- E. Chaves-Carballo, "Death, disease, and discrimination during the construction of the Panama Canal (1904-1914)," Hektoen International, 2021
- Smithsonian Institution Libraries, "Make the Dirt Fly!"
- W. C. Gorgas, "Sanitation in Panama" (1915), chapters I-VII (Havana material only)
- EBSCO Research Starters, "William Gorgas"; Encyclopedia of Alabama, "William Crawford Gorgas"; GlobalSecurity.org, "Panama Canal Sanitation 1903-1914"; National Library of Medicine biographical sketch (nlmuid-2933044RX60)

Footage (public-domain films via the Internet Archive; all illustrative, NOT the events described): Library of Congress films "Dr. William Gorgas" (190?), "TR's Arrival in Panama, November 1906", "TR Speaking in Panama, November 1906", "William H. Taft in Panama", "The Story of the Panama Canal" (1927) and "Panama Canal: Scenes of the Finished Canal" (1919); Duhem films via the Prelinger Archives, "Panama by Air" (1914) and "Through the Panama Canal" (1912); Pathe newsreel c. 1921 (NARA, 24-20).

Music and sound effects: library recordings credited in the channel's sound library.

For education only. This is not medical advice. If you have a health concern, talk to a doctor.
KEPT ALIVE is an independent channel and is not affiliated with or endorsed by the U.S. Army, the U.S. Department of Defense, the Library of Congress, the CDC or any government agency. Appearance of U.S. government visual information does not imply or constitute endorsement.

#medicalhistory #yellowfever #panamacanal"""
assert "<" not in desc and ">" not in desc and len(desc.encode()) < 5000 and len(title) <= 70 and all(len(a) <= 70 for a in alts.values())
open("youtube_description.txt", "w").write(desc)
tags = ["william gorgas", "yellow fever", "panama canal", "panama 1905", "yellow fever panama", "mosquito control", "theodore roosevelt panama", "canal zone history", "history of medicine", "war medicine", "medical history", "military medicine", "army medical department", "medical documentary", "tropical disease history"]
meta = {"channel": "keptalive", "title": title, "description": desc, "tags": tags, "categoryId": "27", "publishAt": "2026-12-31T18:00:00Z", "type": "long", "packaging_ack": True}
json.dump(meta, open("meta.json", "w"), indent=1); print(len(desc.encode()), len(title), {k: len(v) for k, v in alts.items()}); print("\n".join(lines))
