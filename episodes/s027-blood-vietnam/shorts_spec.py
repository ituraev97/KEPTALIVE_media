# KEPT ALIVE · s027 Shorts. s1 (Tue 2026-12-08 10:00 ET) = the $1.40 Collins box; s2 (Tue 18:00 ET) = 100 units -> 38,000 a month; s3 (Wed 2026-12-09 18:00 ET, trailer for long 017) = 21-day clock.
# Facts: episodes/017-blood-for-vietnam/sources.md (Neel, Medical Support of the U.S. Army in Vietnam, CMH 1973, pp.114,119,122,124,125; independent fact-check 2026-12-07).
# Pictures = archival film composites built for long 017 (k17_*): none of it shows these events; every Short carries an ILLUSTRATIVE label.
CRED = "Archival film: U.S. DoD / Army, public domain · NOT THESE SHIPMENTS"
LAB = "ARCHIVAL U.S. MILITARY FILM · ILLUSTRATIVE\\NNOT THIS EVENT"
SHORTS = [
 dict(id="s1", credit=CRED, hook="$1.40 BOX<br>[REPLACED A $100 BOX]", broll=[("k17_hosp", 5.0, .5), ("k17_hosp", 30.0, .5), ("k17_staff", 20.0, .5), ("k17_hosp", 70.0, .5), ("k17_c130", 10.0, .5)],
      title="A $1.40 Box Replaced a $100 Box for Blood in Vietnam #shorts", label=LAB,
      lines=[
  ("The Army's history says one blood box cost one dollar forty. The box it replaced cost one hundred dollars.", [("k17_hosp", 5.0, .5)], "punch"),
  ("Major William Collins, who directed a blood bank at the 406th Medical Laboratory, suggested a styrofoam insert.", [("k17_hosp", 30.0, .5)], "normal"),
  ("Filled with eighteen units of blood and wet ice, it kept ice adequate for forty-eight hours, twice as long as the old box.", [("k17_staff", 20.0, .5)], "tense"),
  ("Collins received nine hundred thirty-five dollars for the suggestion. The history says it saved fifty-six thousand dollars the first year.", [("k17_hosp", 70.0, .5)], "drive"),
  ("The history says many would remember Vietnam as the war of the white styrofoam blood box. Full story on the channel.", [("k17_c130", 10.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED, hook="UNDER 100 NEEDED<br>[TO 38,000 A MONTH]", broll=[("k17_port", 5.0, .5), ("k17_staff", 60.0, .5), ("k17_port", 44.0, .5), ("k17_c141", 30.0, .5), ("k17_staff", 110.0, .5)],
      title="Vietnam Blood Need: Under 100 Units a Month to 38,000 #shorts", label=LAB,
      lines=[
  ("In nineteen sixty-five, the Army needed less than one hundred units of blood a month in Vietnam.", [("k17_port", 5.0, .5)], "punch"),
  ("By February nineteen sixty-six, the requirement was eight thousand a month.", [("k17_staff", 60.0, .5)], "normal"),
  ("By nineteen sixty-eight, more than thirty thousand a month. The requirement peaked at thirty-eight thousand units, in February nineteen sixty-nine.", [("k17_port", 44.0, .5)], "tense"),
  ("The history says medical officers planning in nineteen sixty-five could not envision those numbers.", [("k17_c141", 30.0, .5)], "drive"),
  ("By mid-nineteen seventy, requirements fell below fifteen thousand. Full story on the channel.", [("k17_staff", 110.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED, hook="WHOLE BLOOD HAD A<br>[21-DAY CLOCK]", broll=[("k17_c141", 5.0, .5), ("k17_port", 90.0, .5), ("k17_c130", 40.0, .5), ("k17_hosp", 45.0, .5), ("k17_ship", 20.0, .5)],
      title="Blood Had a 21-Day Clock; Usually 4-7 Days Old on Arrival #shorts", label=LAB,
      lines=[
  ("From donor to patient, the Army's history says, liquid whole blood had a life expectancy of twenty-one days.", [("k17_c141", 5.0, .5)], "punch"),
  ("The first shipment of whole blood from the United States, two thousand thirty-six units, arrived in Japan in July nineteen sixty-six.", [("k17_port", 90.0, .5)], "normal"),
  ("The history says blood was usually four to seven days old before it arrived in Vietnam.", [("k17_c130", 40.0, .5)], "tense"),
  ("The average amount that outdated unused was about twenty-nine percent, with extremes of nine and fifty percent.", [("k17_hosp", 45.0, .5)], "drive"),
  ("Some waste, the history says, was the price of making sure no fighting man died for want of blood. Full story on the channel.", [("k17_ship", 20.0, .5)], "slow"),
 ]),
]
DISPLAY = [("nineteen sixty-five", "1965"), ("nineteen sixty-six", "1966"), ("nineteen sixty-eight", "1968"), ("nineteen sixty-nine", "1969"), ("mid-nineteen seventy", "mid-1970"), ("thirty-eight thousand", "38,000"), ("one dollar forty", "$1.40"), ("one hundred dollars", "$100"), ("nine hundred thirty-five dollars", "$935"), ("fifty-six thousand", "$56,000"), ("two thousand thirty-six", "2,036"), ("twenty-nine percent", "29%"), ("twenty-one days", "21 days")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k17_open", "k17_air", "k17_port", "k17_hosp", "k17_ship", "k17_map", "k17_staff", "k17_c141", "k17_c130", "k17_huey"]
