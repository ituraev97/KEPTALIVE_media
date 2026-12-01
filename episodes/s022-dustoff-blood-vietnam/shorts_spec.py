# KEPT ALIVE · s022 Shorts, Tue 2026-12-01 (s1 10:00 ET, s2 18:00 ET). Source for every number: Spurgeon Neel, "Medical Support of the U.S. Army in Vietnam, 1965-1970"
# (Dept. of the Army, Vietnam Studies, CMH Pub 90-16, 1973; public domain; archive.org CMHPub90-16). See sources.md.
# s1 footage-led: NARA 1969 film of a Dust-off crew (82d Med Det, 45th Med Co) + two page inserts.  s2 number/page-led: 2026 DVIDS walking-blood-bank TRAINING footage + page inserts.
CRED1 = "Footage: U.S. National Archives, 1969 film (111-LC-54398) · public domain"
CRED2 = "Footage: U.S. government via DVIDS · 2026 training, not Vietnam"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="AVG 35-MINUTE FLIGHTS<br>[DUST-OFF · PEAK OF 1968]", broll=[("dust82", 22.0, .5), ("dust82", 46.0, .5), ("dust82", 600.0, .5)], title="Dust-Off: 35-Minute Average Flights, 39 Crew Killed in 2 Years #shorts",
      label="U.S. ARMY HISTORY · MEDICAL SUPPORT IN VIETNAM 1965-70\\NARCHIVAL FILM 1969 · 82D MED DET, 45TH MED CO",
      lines=[
  ("Peak of combat operations, nineteen sixty-eight: a hundred sixteen air ambulances. Flights averaged about thirty-five minutes.", [("dust82", 15.5, .5), ("pg_neel70", 0.5, .5)], "punch"),
  ("Of the wounded who reached medical facilities, about ninety-seven point five percent survived, it says.", [("dust82", 30.0, .5)], "tense"),
  ("Several scores of these early flying medics flew unarmed helicopters into hostile areas, it says. In a two-year period, thirty-nine crew members were killed, two hundred ten wounded.", [("pg_neel73", 0.5, .5)], "tense"),
  ("Among the most famous early pilots: Major Charles Kelly, killed in action July first, nineteen sixty-four.", [("dust82", 760.0, .5)], "calm"),
  ("Flights of about thirty-five minutes often meant the difference between life and death for hundreds of patients, it says.", [("dust82", 372.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="AVG 29% OF BLOOD OUTDATED<br>[VIETNAM · ARMY HISTORY]", broll=[("1015259", 7.0, .5), ("1011586", 30.0, .5)], title="Vietnam: Average 29% of Whole Blood Outdated (Army History) #shorts",
      label="U.S. ARMY HISTORY · VIETNAM BLOOD PROGRAM\\NFOOTAGE: 2026 TRAINING (NOT VIETNAM)",
      lines=[
  ("On average, about twenty-nine percent of the whole blood in Vietnam outdated unused. Extremes: nine and fifty percent.", [("1011586", 0.5, .5), ("pg_neel124", 0.5, .5)], "punch"),
  ("Whole blood lasted twenty-one days. It was usually four to seven days old on reaching Vietnam.", [("1015259", 18.0, .5)], "tense"),
  ("Monthly demand: under one hundred units in nineteen sixty-five. Peak: thirty-eight thousand, February nineteen sixty-nine.", [("1015259", 41.0, .5), ("pg_neel114", 0.5, .5)], "tense"),
  ("Outdating was hard to eliminate, it says, because filling requisitions instantly for subdepots throughout Vietnam was impossible.", [("1015259", 3.0, .5)], "tense"),
  ("Its conclusion: some waste of blood was the price to assure that not one fighting man would die for the want of blood.", [("1011586", 3.0, .5)], "slow"),
 ]),
]
DISPLAY = [("A hundred sixteen", "116"), ("thirty-five minutes", "35 minutes"), ("ninety-seven point five percent", "97.5 percent"), ("thirty-nine crew members", "39 crew members"),
 ("two hundred ten", "210"), ("July first, nineteen sixty-four", "July 1, 1964"), ("nineteen sixty-eight", "1968"), ("thirty-five-minute", "35-minute"), ("nineteen sixty-five", "1965"), ("nineteen sixty-nine", "1969"),
 ("twenty-nine percent", "29 percent"), ("twenty-one days", "21 days"), ("four to seven", "4 to 7"), ("thirty-eight thousand", "38,000"), ("one hundred units", "100 units"), ("nine and fifty percent", "9 and 50 percent")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["pg_neel70", "pg_neel73", "pg_neel114", "pg_neel124", "dust82", "1015259", "1011586"]
