# KEPT ALIVE · s029 Shorts. s1 = Fri 2026-12-11 10:00 ET (Dust Off loss rate, Dorland & Nanney p.117); s2 = Fri 12-11 18:00 ET (trailer for long 018 yellow fever);
# s3 = Sat 2026-12-12 10:00 ET (Geneva Conventions vs. armed air ambulances, p.85).
# Source for s1/s3: Dorland & Nanney, "Dust Off: Army Aeromedical Evacuation in Vietnam" (U.S. Army Center of Military History, 1982), archive.org dustoffarmyaerom00dorl_0, leaf = printed page + 11. Pictures = highlighted book pages (make_docs.py).
# Source for s2: episodes/018-yellow-fever-volunteers/episode.py + sources.md (fact-checked). Pictures = archival film/plates built for 018 (k18_*), all ILLUSTRATIVE.
CRED1 = "Book pages: U.S. Army CMH, Dust Off (1982), public domain"
CRED2 = "Archival film: Library of Congress / USDA · Kelly 1906 · public domain · NOT THIS EVENT"
LAB1 = "ARMY CMH BOOK 'DUST OFF' (1982) · PAGE 117\\NBOOK PAGE · PUBLIC DOMAIN"
LAB2 = "ILLUSTRATIVE ARCHIVAL FILM + 1906 PHOTO\\NNOT THIS EVENT"
LAB3 = "ARMY CMH BOOK 'DUST OFF' (1982) · PAGE 85\\NBOOK PAGE · PUBLIC DOMAIN"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="3.3× LOSSES TO FIRE<br>[AIR AMBULANCES, VIETNAM]", broll=[("ph_d_33", 0.0, .5), ("ph_d_15", 0.0, .5), ("ph_d_1400", 0.0, .5), ("ph_d_48", 0.0, .5), ("ph_d_third", 0.0, .5)],
      title="Air Ambulance Losses to Fire: 3.3x Other Helicopters #shorts", label=LAB1,
      lines=[
  ("In Vietnam, the Army's history says, air ambulances were lost to hostile fire at three point three times the rate of all other helicopter missions.", [("ph_d_33", 0.0, .5)], "punch"),
  ("Even compared with nonmedical helicopters on combat missions, it was one point five times as high.", [("ph_d_15", 0.0, .5)], "tense"),
  ("About fourteen hundred Army officers served as air ambulance pilots. About forty were killed by hostile fire, or by crashes it induced.", [("ph_d_1400", 0.0, .5)], "drive"),
  ("Forty-eight more were killed in nonhostile crashes, many at night and in bad weather on evacuation missions.", [("ph_d_48", 0.0, .5)], "tense"),
  ("Slightly more than a third of the aviators became casualties, the history says. Full story on the channel.", [("ph_d_third", 0.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="A VOLUNTEER. 15 MOSQUITOES<br>[CUBA, 1900]", broll=[("k18_open", 13.0, .5), ("k18_hosp", 0.5, .5), ("k18_havana", 12.0, .5), ("k18_camp", 5.0, .5), ("k18_mosq", 10.0, .5)],
      title="15 Mosquitoes, 1 Volunteer: Cuba, December 1900 #shorts", label=LAB2,
      lines=[
  ("December twenty-first, nineteen hundred, outside Havana. Fifteen mosquitoes that had fed on yellow fever patients are released into a screened wooden building.", [("k18_open", 13.0, .5)], "punch"),
  ("A civilian Army employee, John Moran, has agreed to be bitten. A Board member later wrote that he asked for no pay.", [("k18_hosp", 0.5, .5)], "tense"),
  ("Other volunteers signed a contract. One that survives, dated November twenty-sixth, offers one hundred dollars in American gold.", [("k18_havana", 12.0, .5)], "drive"),
  ("If he fell ill, a further hundred on recovery. If he left camp during the experiments, he would forfeit the benefits.", [("k18_camp", 5.0, .5)], "tense"),
  ("The full story of the Army's Yellow Fever Board is on the channel.", [("k18_mosq", 10.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED1, hook="ARMY HISTORY: NO ARMS RULE<br>[CREWS TOOK PISTOLS]", broll=[("ph_g_geneva", 0.0, .5), ("ph_g_red", 0.0, .5), ("ph_g_pistols", 0.0, .5), ("ph_g_armor", 0.0, .5), ("ph_g_m60", 0.0, .5)],
      title="Geneva Custom Said No Arms. Air Ambulances Carried Them #shorts", label=LAB3,
      lines=[
  ("International custom and the Geneva Conventions, the Army's history says, dictated that an ambulance not carry arms or ammunition.", [("ph_g_geneva", 0.0, .5)], "punch"),
  ("But in Vietnam, the frequent enemy fire at air ambulances marked with red crosses made that policy unrealistic.", [("ph_g_red", 0.0, .5)], "tense"),
  ("Early in the war, the crews started taking along pistols, rifles, and sometimes grenade launchers.", [("ph_g_pistols", 0.0, .5)], "drive"),
  ("Ground crews installed extra armor plating on the backs and sides of the pilots' seats.", [("ph_g_armor", 0.0, .5)], "tense"),
  ("After hoist missions began in late 1966, the history says, only the First Cavalry's air ambulance platoon responded by putting machine guns on its aircraft. Full story on the channel.", [("ph_g_m60", 0.0, .5)], "slow"),
 ]),
]
DISPLAY = [("three point three", "3.3"), ("one point five", "1.5"), ("fourteen hundred", "1,400"), ("nineteen hundred", "1900"), ("one hundred dollars", "$100"), ("November twenty-sixth", "November 26"), ("December twenty-first", "December 21"), ("Forty-eight", "48"), ("Fifteen mosquitoes", "15 mosquitoes")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k18_open", "k18_hosp", "k18_havana", "k18_camp", "k18_mosq"]
