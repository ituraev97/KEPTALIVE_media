# KEPT ALIVE · s021 Shorts, Mon 2026-11-30 (s1 10:00, s2 18:00). Two different diseases, two templates:
# s1 number-card-led: Army typhoid rate per 1,000 men, Spanish-American War 141.59 vs World War 0.37 (vol. IX Communicable and Other Diseases, printed p.22)
# s2 bar-chart/page-led: Army measles death ratio per 1,000 per year, Civil War 2.02 vs Spanish-American+Philippine 0.32 vs WWI 0.63 (same volume, printed p.411)
# Own graphics + page scans only (public domain U.S. Army history); no footage, no bodies, no wounds on screen. No clip ids -> used_clips.json not touched.
CRED1 = "Source: Army Medical Dept. in the World War, vol. IX (1928, PD)"
CRED2 = "Source: Army Medical Dept. in the World War, vol. IX (1928, PD)"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="141.59 vs 0.37<br>[ARMY TYPHOID · PER 1,000 MEN]", title="Army Typhoid: 141.59 per 1,000 (Spanish-Am. War), 0.37 WWI",
      label="U.S. ARMY WWI MEDICAL HISTORY · TYPHOID PER 1,000\\NSPANISH-AMERICAN WAR 141.59 · WORLD WAR I 0.37",
      lines=[
  ("One hundred forty-one point five nine. Typhoid rate per thousand men, Spanish-American War.", [("card_141", 0.5, .5)], "punch"),
  ("World War One: zero point three seven. The Army's history: about three hundred eighty-two to one.", [("card_037", 0.5, .5)], "tense"),
  ("In U.S. camps, only five hundred forty-six cases among enlisted men. A large share caught it before reporting.", [("pg_546", 0.5, .5)], "drive"),
  ("In France, the history says, the possibility of acquiring it from outside sources was almost unlimited.", [("pg_france", 0.5, .5)], "tense"),
  ("It adds: this covers men protected, in so far as possible, by vaccines. History only.", [("pg_vacc", 0.5, .5)], "calm"),
  ("Its words for the drop: the progress made in the control of typhoid fever.", [("card_progress", 0.5, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="2.02 vs 0.63<br>[MEASLES DEATHS PER 1,000]", title="Measles Deaths per 1,000, Civil War 2.02 vs WWI 0.63",
      label="ARMY MEDICAL HISTORY · MEASLES DEATHS PER 1,000\\NCIVIL WAR 2.02 · SPAN.-AMER. 0.32 · WWI 0.63",
      lines=[
  ("Two point oh two. Civil War troops: measles deaths per thousand. World War One: zero point six three.", [("bars_measles", 0.5, .5)], "punch"),
  ("The Army's history: measles better controlled in the World War as a whole. Under one-third of the Civil War death rate, twice the Spanish-American War's.", [("pg_mrates", 0.5, .5)], "tense"),
  ("In the World War, medical officers held that deaths did not follow uncomplicated measles, but complications and concurrent diseases.", [("pg_mop", 0.5, .5)], "drive"),
  ("Yet the Army charged all later developments to the cause of admission, so those deaths count as measles.", [("pg_mop", 8.0, .5)], "tense"),
  ("Its note: consider the method of computation.", [("pg_mmeth", 0.5, .5)], "calm"),
  ("Officers' view: measles first, complications after.", [("card_mend", 0.5, .5)], "slow"),
 ]),
]
DISPLAY = [
 ("One hundred forty-one point five nine", "141.59"), ("zero point three seven", "0.37"), ("about three hundred eighty-two to one", "about 382 to 1"),
 ("five hundred forty-six", "546"), ("World War One", "World War I"), ("Two point oh two", "2.02"), ("zero point six three", "0.63"),
]
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["card_141", "card_037", "pg_546", "pg_france", "pg_vacc", "card_progress", "bars_measles", "pg_mrates", "pg_mop", "pg_mmeth", "card_mend"]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
