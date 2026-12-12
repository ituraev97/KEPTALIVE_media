# KEPT ALIVE · s031 Shorts. s1 = Mon 2026-12-14 15:00Z (10:00 ET; NUMBER-CARD template: plasma kept in a freezer built for steel rivets, Neel 'Medical Support of the U.S. Army in Vietnam' p.125);
# s2 = Mon 2026-12-14 23:00Z (18:00 ET; BOOK-PAGE-insert template: 8 heat-seeking missiles fired at white air ambulances, Dorland & Nanney 'Dust Off' pp.86-87);
# s3 = Tue 2026-12-15 15:00Z (10:00 ET; FOOTAGE-LED TRAILER for long EP 20 'THE SAVE: Dust Off and the red cross' (Laos 1971): 750 AA guns, 1,400 missions, ten air ambulances destroyed, Dust Off p.110 + p.113).
# Sources: s1 = Spurgeon Neel, Vietnam Studies: Medical Support of the U.S. Army in Vietnam 1965-1970 (CMH Pub 90-16, archive.org CMHPub90-16; jp2 leaf 0142 = printed p.125, read on the page image);
# s2/s3 = Dorland & Nanney, Dust Off (CMH 1982), archive.org dustoffarmyaerom00dorl_0, leaf = printed page + 11 (n97 = p.86, n98 = p.87, n121 = p.110, n124 = p.113; all read on the page images).
# Pictures: s1 = number cards (card_s31_*) + Army logistics film 'Logistics in Vietnam: Pipeline to Victory' (s31_log); s2 = highlighted book-page inserts (pg_s31_*) + 'The Big Picture: First Cavalry Division' 1969 (s31_cavB);
# s3 = footage-led, same Big Picture film, other windows (s31_cav). ALL footage is ILLUSTRATIVE, labelled on screen, never claimed to show these events.
CRED1 = "Book: U.S. Army, Vietnam Studies (Neel, 1973) · Film: U.S. Army · public domain"
CRED2 = "Book: U.S. Army CMH, Dust Off (1982) · Film: U.S. Army, 1969 · public domain"
CRED3 = "Book: U.S. Army CMH, Dust Off (1982) · Film: U.S. Army, 1969 · NOT THIS OPERATION"
LAB1 = "ARMY 'VIETNAM STUDIES' (1973) · P.125\\NARMY LOGISTICS FILM · ILLUSTRATIVE · NOT BLOOD OR PLASMA"
LAB2 = "ARMY CMH BOOK 'DUST OFF' (1982) · PP.86-87\\NARCHIVAL ARMY FILM, 1969 · OLIVE-DRAB, NOT 1972"
LAB3 = "ARMY CMH BOOK 'DUST OFF' (1982) · PP.110, 113\\NARCHIVAL ARMY FILM, VIETNAM 1969 · NOT LAOS 1971"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="PLASMA KEPT IN A<br>[ENGINEERS' RIVET FREEZER]",
      broll=[("s31_log", 0.0, .5), ("s31_log", 7.9, .5), ("s31_log", 15.8, .5), ("s31_log", 23.7, .5), ("s31_log", 32.6, .5)],
      title="Vietnam: Plasma Kept in an Engineers' Rivet Freezer #shorts", label=LAB1,
      lines=[
  ("A week or two: the longest an ordinary refrigerator's freezing compartment can keep fresh frozen plasma, the Army's history says.", [("card_s31_week", 0.0, .5)], "punch"),
  ("Factor five, the most critical of all clotting factors, deteriorates slowly above minus twenty degrees Celsius.", [("card_s31_m20", 0.0, .5)], "tense"),
  ("The ideal freezer, the history says: a small one used by construction engineers to cool steel rivets.", [("card_s31_rivet", 0.0, .5)], "drive"),
  ("After diligent searching, enough of these freezers were found for all hospitals in Vietnam.", [("card_s31_all", 0.0, .5)], "tense"),
  ("By July nineteen sixty-nine, a newly designed four-cubic-foot freezer, similar to the engineers' freezer, was issued in Vietnam.", [("card_s31_1969", 0.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="8 MISSILES AT WHITE<br>[AIR AMBULANCES, 1972-73]",
      broll=[("s31_cavB", 0.0, .5), ("s31_cavB", 5.9, .5), ("s31_cavB", 12.8, .5), ("s31_cavB", 20.7, .5), ("s31_cavB", 24.6, .5)],
      title="Vietnam: 8 Missiles Fired at White Air Ambulances #shorts", label=LAB2,
      lines=[
  ("The enemy fired eight heat-seeking missiles at white air ambulances between July nineteen seventy-two and January nineteen seventy-three.", [("pg_s31_eight", 0.0, .5)], "punch"),
  ("In nineteen seventy-one, the Army had begun painting some air ambulances white.", [("pg_s31_aug", 0.0, .5)], "tense"),
  ("Millions of leaflets were to be dropped, telling the enemy: you should not fire at them.", [("pg_s31_leaf", 0.0, .5)], "drive"),
  ("In April nineteen seventy-two, the SA-seven arrived. Most pilots could not fly low enough for the enemy to see the white or the red crosses.", [("pg_s31_sa7", 0.0, .5)], "tense"),
  ("The only protection against it, the history says, was a new paint that dried to a dull charcoal green.", [("pg_s31_green", 0.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="750 GUNS. 1,400 MISSIONS.<br>[LAOS, 1971]",
      broll=[("s31_cav", 0.0, .5), ("s31_cav", 3.9, .5), ("s31_cav", 8.8, .5), ("s31_cav", 15.7, .5), ("s31_cav", 20.6, .5)],
      title="Laos 1971: 750 Guns, 1,400 Air Ambulance Missions #shorts", label=LAB3,
      lines=[
  ("Laos, nineteen seventy-one: some seven hundred fifty medium-caliber antiaircraft machine guns along Route Nine and the Sepone valley, the Army's history says.", [("s31_cav", 0.0, .5)], "punch"),
  ("Many Dust Off crews flew every mission in pairs, so one crew could recover a downed teammate.", [("s31_cav", 8.8, .5)], "tense"),
  ("In the two-month operation, Dust Off and Medevac crews flew some fourteen hundred missions, evacuating forty-two hundred patients. Six crewmen were killed, fourteen wounded.", [("s31_cav", 15.7, .5)], "drive"),
  ("Ten air ambulances were destroyed, about one out of every ten of all aircraft lost in the operation.", [("s31_cav", 31.5, .5)], "tense"),
  ("Full story on the channel.", [("s31_cav", 35.4, .5)], "slow"),
 ]),
]
DISPLAY = [("Sepone", "Xe Pon"), ("seven hundred fifty", "750"), ("fourteen hundred", "1,400"), ("forty-two hundred", "4,200"), ("minus twenty degrees Celsius", "-20°C"), ("nineteen seventy-three", "1973"), ("nineteen seventy-two", "1972"),
 ("nineteen seventy-one", "1971"), ("nineteen sixty-nine", "1969"), ("four-cubic-foot", "4-cubic-foot"), ("eight heat-seeking", "8 heat-seeking"), ("Factor five", "Factor V"), ("SA-seven", "SA-7"), ("Route Nine", "Route 9"), ("ten air ambulances", "10 air ambulances"), ("ten to twelve", "10 to 12")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["s31_log", "s31_cav", "s31_cavB"]
