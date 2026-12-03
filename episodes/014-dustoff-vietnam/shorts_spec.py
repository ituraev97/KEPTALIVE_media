# KEPT ALIVE · 014 Shorts. s1 = trailer for the long (Thu 2026-12-03 18:00 ET); s2, s3 = cut from the long (Fri 2026-12-04 10:00 / 18:00 ET).
# Every fact is a line of the fact-checked long (episodes/014-dustoff-vietnam/episode.py) = Dorland & Nanney, Dust Off (CMH Pub 90-28, 1982). See sources.md.
# Footage: NARA 1969 Army film "Dustoffs" (111-LC-54366) shown as ILLUSTRATION (labelled); s3 = 2026 DVIDS 1030996 Marine hoist TRAINING (labelled NOT VIETNAM).
CRED1 = "Footage: National Archives 1969 Army film · public domain"
CRED3 = "Footage: DVIDS · 2026 training, not Vietnam"
LAB1 = "U.S. ARMY HISTORY · DORLAND AND NANNEY, DUST OFF (1982)\\N1969 ARMY FILM · ILLUSTRATIVE, NOT THE EVENT"
LAB3 = "U.S. ARMY HISTORY · DORLAND AND NANNEY, DUST OFF (1982)\\N2026 MARINE HOIST TRAINING · NOT VIETNAM"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="51 WOUNDED<br>[ONE DAY · STARTED IN FOG]", broll=[("d69_lz", 10.0, .5), ("d69_rotor", 4.0, .5), ("d69_lz", 30.0, .5), ("d69_land", 10.0, .5), ("d69_walk", 9.4, .5)],
      title="Dust Off Pilot: Zero-Visibility Fog, Then 51 Wounded #shorts", label=LAB1,
      lines=[
  ("January sixth, nineteen sixty-eight. The fog is so thick the helicopter crew cannot see their own rotor tips.", [("d69_lz", 10.0, .5)], "punch"),
  ("Major Patrick Brady lowers his side window, and tilts the helicopter sideways. The rotor blades blow just enough fog away to see a trail.", [("d69_rotor", 4.0, .5)], "tense"),
  ("He lands in a clearing less than twenty meters square, and carries out six wounded men.", [("d69_lz", 30.0, .5)], "tense"),
  ("By night he has flown three aircraft, and evacuated fifty-one wounded soldiers.", [("d69_land", 10.0, .5)], "drive"),
  ("It earned him the Medal of Honor. The full story of Dust Off is on the channel.", [("d69_walk", 9.4, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED1, hook="JULY 1, 1964<br>[A DUST OFF PILOT'S REPLY]", broll=[("d69_air", 33.0, .5), ("d69_crew", 8.0, .5), ("d69_land", 30.0, .5), ("d69_redcross", 15.0, .5), ("d69_walk", 3.0, .5)],
      title="'When I Have Your Wounded': Dust Off, July 1, 1964 #shorts", label=LAB1,
      lines=[
  ("July first, nineteen sixty-four. Enemy fire is hitting a helicopter over the Mekong Delta.", [("d69_air", 33.0, .5)], "punch"),
  ("An American adviser on the ground radios the pilot to get out of the area. The Army's history records the answer: When I have your wounded.", [("d69_crew", 8.0, .5)], "tense"),
  ("The pilot, Major Charles Kelly, commanded the Army's fifty-seventh Medical Detachment. A bullet came through the open door. He did not make it back.", [("d69_land", 30.0, .5)], "tense"),
  ("His crew survived. Other Dust Off aircraft picked them up.", [("d69_redcross", 15.0, .5)], "calm"),
  ("The history says the Kelly spirit stayed with Dust Off until the end of the war. Full story on the channel.", [("d69_walk", 3.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="1 HIT PER 44 TRIPS<br>[HOIST VS 311 STANDARD]", broll=[("mc13", 8.0, .5), ("mc13", 20.0, .5), ("mc13", 60.0, .5), ("mc13", 91.0, .5), ("mc13", 27.0, .5)],
      title="Dust Off Hoist Missions: 1 Enemy Hit per 44 Trips #shorts", label=LAB3,
      lines=[
  ("In the peak years, only about one Dust Off mission in sixty used the hoist. Yet one in ten enemy hits happened on one.", [("mc13", 8.0, .5)], "punch"),
  ("A standard mission took an enemy hit about once every three hundred eleven trips.", [("mc13", 20.0, .5)], "tense"),
  ("A hoist mission, once every forty-four.", [("mc13", 60.0, .5)], "drive"),
  ("The Army's history calls them seven times as dangerous. The crews knew a helicopter at a high hover was the most vulnerable target in the war.", [("mc13", 91.0, .5)], "tense"),
  ("About eight thousand were flown. The history says the hoist worked well enough to save several thousand lives. Full story on the channel.", [("mc13", 27.0, .5)], "slow"),
 ]),
]
DISPLAY = [("January sixth, nineteen sixty-eight", "January 6, 1968"), ("July first, nineteen sixty-four", "July 1, 1964"), ("nineteen sixty-five to sixty-nine", "1965 to 1969"), ("fifty-seventh", "57th"),
 ("fifty-one", "51"), ("twenty meters", "20 meters"), ("three hundred eleven", "311"), ("forty-four", "44"), ("eight thousand", "8,000"), ("seven times", "7 times"), ("one in sixty", "1 in 60"), ("one in ten", "1 in 10")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["d69_lz", "d69_air", "d69_land", "d69_emblem", "d69_crew", "d69_redcross", "d69_walk", "mc13"]
