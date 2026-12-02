# KEPT ALIVE · s023 Shorts. s1 = Dec 2 2026 18:00 ET (blood bank 1937), s2 = Dec 3 2026 10:00 ET (Dust Off hoist, Vietnam).
# s1 sources: Smithsonian Magazine / UChicago Chronicle / HHS (hiv.gov) pages; s2 source: Dorland & Nanney, "Dust Off: Army Aeromedical Evacuation in Vietnam" (CMH, 1982). See sources.md.
CRED1 = "Footage: U.S. government via DVIDS · 2026 training, not 1937"
CRED2 = "Footage: U.S. Army via DVIDS · 2026 training, not Vietnam"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="BLOOD, STORED 10 DAYS<br>[CHICAGO · MARCH 1937]", broll=[("1025657", 0.3, .5), ("1015261", 3.0, .5), ("1025657", 12.0, .5)], title="Before the Blood Bank, Hospitals Kept a Donor Phone List #shorts",
      label="COOK COUNTY HOSPITAL BLOOD BANK · MARCH 16, 1937\\NFOOTAGE: 2026 TRAINING (NOT 1937)",
      lines=[
  ("March sixteenth, nineteen thirty-seven, Chicago: Doctor Bernard Fantus opens a blood bank. Blood stored ten days, then unheard of, HHS says.", [("1025657", 0.3, .5), ("1025657", 12.0, .5)], "punch"),
  ("Before, hospitals kept a donor roster with phone numbers, and called a volunteer to rush in, HHS says.", [("1015261", 3.0, .5)], "tense"),
  ("Fantus coined the name. The Chicago Tribune says he'd planned a Blood Preservation Laboratory.", [("1015261", 16.5, .5), ("1015261", 8.0, .5)], "calm"),
  ("Cost, per Cook County Health: fifteen hundred dollars in nineteen thirty-seven. First year: one thousand three hundred sixty-four transfusions.", [("1025657", 15.5, .5)], "tense"),
  ("In twenty seventeen, HHS said, on average, every two seconds someone in the U.S. gets a transfusion.", [("1025657", 41.5, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="MAY 1966: FIRST HOIST MISSION<br>[UNRELIABLE WITHIN A WEEK]", broll=[("1030413", 0.5, .5), ("1030413", 10.0, .5), ("1030413", 40.0, .5)], title="The Rescue Hoist That Proved Unreliable in a Week #shorts",
      label="U.S. ARMY HISTORY · DUST OFF IN VIETNAM (CMH, 1982)\\NFOOTAGE: 2026 HOIST TRAINING (NOT VIETNAM)",
      lines=[
  ("May seventeenth, nineteen sixty-six, Nha Trang: Captain Donald Retzlaff flies Vietnam's first hoist mission, says the Army history.", [("1030413", 20.0, .5), ("1030413", 24.0, .5)], "punch"),
  ("Within a week, the hoist proved unreliable, prone to jam and break during a lift. Grounded two months.", [("1030413", 0.5, .5)], "tense"),
  ("The standard hoist later fitted could lift up to six hundred pounds, lowering a litter about two hundred fifty feet.", [("1030413", 10.0, .5)], "calm"),
  ("On hoist missions, crews knew a helicopter at a high hover was the most vulnerable target in the war.", [("1030413", 98.0, .5), ("1030413", 106.6, .5)], "tense"),
  ("A maintenance problem to the end, but it worked well enough to save several thousand lives, the history says.", [("1030413", 115.0, .5)], "slow"),
 ]),
]
DISPLAY = [("March sixteenth, nineteen thirty-seven", "March 16, 1937"), ("nineteen thirty-seven", "1937"), ("fifteen hundred dollars", "$1,500"), ("one thousand three hundred sixty-four", "1,364"),
 ("twenty seventeen", "2017"), ("ten days", "10 days"), ("nineteen thirty-seven", "1937"), ("two seconds", "2 seconds"), ("May seventeenth, nineteen sixty-six", "May 17, 1966"), ("two hundred fifty feet", "250 feet"),
 ("six hundred pounds", "600 pounds"), ("two months", "2 months"), ("Doctor Bernard", "Dr. Bernard")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["1025657", "1015261", "1030413"]
