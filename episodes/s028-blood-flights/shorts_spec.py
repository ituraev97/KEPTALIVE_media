# KEPT ALIVE · s028 Shorts. s1 (Wed 2026-12-09 10:00 ET) = the blood route to Vietnam; s2 (Thu 2026-12-10 10:00 ET) = 10 units every 10 days; s3 (Thu 18:00 ET) = one million units, all donated.
# Facts: episodes/017-blood-for-vietnam/sources.md (Neel, Medical Support of the U.S. Army in Vietnam, CMH 1973, pp.114-126; page scans read 2026-12-06, fact-checked).
# Pictures = archival film composites built for long 017 (k17_*): none of it shows these events; every Short carries an ILLUSTRATIVE label.
CRED = "Archival film: U.S. DoD / Army, public domain · NOT THESE SHIPMENTS"
LAB = "ARCHIVAL U.S. MILITARY FILM · ILLUSTRATIVE\\NNOT THIS EVENT"
SHORTS = [
 dict(id="s1", credit=CRED, hook="38,000 UNITS A MONTH<br>[NEEDED AT PEAK]", broll=[("k17_c141", 10.0, .5), ("k17_air", 40.0, .5), ("k17_c141", 31.0, .5), ("k17_port", 60.0, .5), ("k17_c130", 16.0, .5)],
      title="Vietnam Needed 38,000 Units of Blood a Month #shorts", label=LAB,
      lines=[
  ("At its peak, in February nineteen sixty-nine, the Army needed thirty-eight thousand units of blood a month in Vietnam. Where did it come from?", [("k17_c141", 10.0, .5)], "punch"),
  ("The history says donors gave at forty-two military-designated centers. The blood went to a laboratory at McGuire Air Force Base, New Jersey.", [("k17_air", 40.0, .5)], "normal"),
  ("Then by air through Alaska to Japan, re-iced when needed along the way.", [("k17_c141", 31.0, .5)], "tense"),
  ("From Japan to Saigon, later Cam Ranh Bay. By then it was about seven days old.", [("k17_port", 60.0, .5)], "drive"),
  ("Most went on by C-one-thirty to six subdepots, then plane, helicopter or ambulance to hospitals. Full story on the channel.", [("k17_c130", 16.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED, hook="10 UNITS EVERY 10 DAYS<br>[THEN 8,000 A MONTH]", broll=[("k17_hosp", 20.0, .5), ("k17_staff", 30.0, .5), ("k17_port", 20.0, .5), ("k17_hosp", 60.0, .5), ("k17_staff", 90.0, .5)],
      title="10 Units of Blood Every 10 Days: Vietnam, Early 1965 #shorts", label=LAB,
      lines=[
  ("Until spring nineteen sixty-five, one hospital in Vietnam gave every whole-blood transfusion. Its supply from Japan: ten units, every ten days.", [("k17_hosp", 20.0, .5)], "punch"),
  ("That was the Eighth Field Hospital. In February nineteen sixty-five, the Vietcong made surprise attacks at Qui Nhon and Pleiku.", [("k17_staff", 30.0, .5)], "normal"),
  ("An Army mobile laboratory bled local donors to supply the needed one hundred twenty-three units of whole blood.", [("k17_port", 20.0, .5)], "tense"),
  ("By February nineteen sixty-six, the requirement was eight thousand units a month.", [("k17_hosp", 60.0, .5)], "drive"),
  ("Medical officers planning in late nineteen sixty-five, the history says, could not envision how far the need would climb. Full story on the channel.", [("k17_staff", 90.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED, hook="OVER 1 MILLION UNITS<br>[ALL DONATED FREE]", broll=[("k17_c130", 64.0, .5), ("k17_ship", 10.0, .5), ("k17_hosp", 71.5, .5), ("k17_staff", 60.0, .5), ("k17_hosp", 100.0, .5)],
      title="Over 1 Million Units of Blood to Vietnam, All Donated #shorts", label=LAB,
      lines=[
  ("A table in the Army's history counts about one million, eighty-eight thousand units of blood shipped to Vietnam, nineteen sixty-six through November nineteen seventy.", [("k17_c130", 64.0, .5)], "punch"),
  ("For the first time in American military history, the history says, every unit was donated free of charge.", [("k17_ship", 10.0, .5)], "normal"),
  ("Donors: military personnel, their dependents, and civilians employed at military installations.", [("k17_hosp", 71.5, .5)], "tense"),
  ("Not once was it necessary, it says, to contract for blood from the American Red Cross or the American Association of Blood Banks.", [("k17_staff", 60.0, .5)], "drive"),
  ("Most of the credit for recruiting donors, it says, goes to young officers and sergeants. Full story on the channel.", [("k17_hosp", 100.0, .5)], "slow"),
 ]),
]
DISPLAY = [("thirty-eight thousand", "38,000"), ("one million, eighty-eight thousand", "1,088,000"), ("eight thousand", "8,000"), ("one hundred twenty-three", "123"), ("nineteen sixty-five", "1965"), ("nineteen sixty-six", "1966"), ("nineteen seventy", "1970"), ("June nineteen sixty-nine", "June 1969"), ("ten units, every ten days", "10 units, every 10 days"), ("C-one-thirty", "C-130")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k17_open", "k17_air", "k17_port", "k17_hosp", "k17_ship", "k17_map", "k17_staff", "k17_c141", "k17_c130", "k17_huey"]
