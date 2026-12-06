# KEPT ALIVE · s026 Shorts (Mon 2026-12-07). s1 (10:00 ET) = Novosel father and son; s2 (18:00 ET, trailer for long 016) = Novosel gave up his rank.
# Facts from episodes/016-novosel-glaucoma-pilot/sources.md (fact-checked 2026-12-05): CMH Dust Off (1982) pp.96-98; army.mil 265606 (2023); National Medal of Honor Museum.
# Pictures = archival film excerpts built for long 016 (k16_*): none of it shows Novosel or these events; every Short carries an ILLUSTRATIVE label.
CRED1 = "Archival film: U.S. Army / Army Pictorial Center, public domain · NOT THE NOVOSELS"
CRED2 = "Archival film: U.S. Army, public domain · Sources: CMH Dust Off (1982), Medal of Honor Museum, army.mil"
LAB1 = "ARCHIVAL ARMY FILM · 1960s · ILLUSTRATIVE\\NNOT THE NOVOSELS · NOT THIS EVENT"
LAB2 = "ARCHIVAL ARMY FILM · 1963-1967 · ILLUSTRATIVE\\NNOT NOVOSEL · NOT THIS EVENT"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="HE RESCUED HIS SON<br>[THEN HIS SON, HIM]", broll=[("k16_son", 81.0, .5), ("k16_son", 24.0, .5), ("k16_cobra", 36.0, .5), ("k16_huey", 72.0, .5), ("k16_heli", 7.0, .5)],
      title="Pilot Rescued His Son in Vietnam. Then His Son Rescued Him #shorts", label=LAB1,
      lines=[
  ("In December nineteen sixty-nine, Dust Off pilot Michael Novosel learned his twenty-year-old son was coming to fly in his unit.", [("k16_son", 81.0, .5)], "punch"),
  ("An assignments officer called to ask if that was all right. Certainly, send him right down, Novosel said.", [("k16_son", 24.0, .5)], "normal"),
  ("The Army account says the father flew in to rescue his son and his crew after their aircraft was disabled.", [("k16_cobra", 36.0, .5)], "tense"),
  ("About a week later, his helicopter lost its tail rotor assembly. His son swooped in and picked up his father and his crew.", [("k16_huey", 72.0, .5)], "drive"),
  ("Hearing over the radio that his son was coming, he told his crew: I'll never hear the last of this. Full story on the channel.", [("k16_heli", 7.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="GAVE UP HIS RANK<br>[TO FLY DUST OFF]", broll=[("k16_crew", 6.0, .5), ("k16_heli", 7.0, .5), ("k16_crew", 28.0, .5), ("k16_huey", 27.0, .5), ("k16_huey", 99.0, .5)],
      title="He Gave Up His Rank to Fly Medevac in Vietnam: Mike Novosel #shorts", label=LAB2,
      lines=[
  ("He was a lieutenant colonel in the Air Force Reserve and an airline pilot. Michael Novosel gave up both to fly Army helicopters in Vietnam.", [("k16_crew", 6.0, .5)], "punch"),
  ("Dust Off was the call sign of the Army's air ambulances.", [("k16_heli", 7.0, .5)], "normal"),
  ("The National Medal of Honor Museum says he gave up the rank solely for the chance to fly helicopters.", [("k16_crew", 28.0, .5)], "tense"),
  ("By the end of his Vietnam service, an Army article says, he had flown two thousand five hundred forty-three missions and evacuated five thousand five hundred eighty-nine wounded.", [("k16_huey", 27.0, .5)], "drive"),
  ("He received the Medal of Honor in nineteen seventy-one. Full story on the channel.", [("k16_huey", 99.0, .5)], "slow"),
 ]),
]
DISPLAY = [("nineteen sixty-nine", "1969"), ("nineteen seventy-one", "1971"), ("twenty-year-old", "20-year-old"), ("two thousand five hundred forty-three", "2,543"), ("five thousand five hundred eighty-nine", "5,589")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k16_son", "k16_cobra", "k16_huey", "k16_heli", "k16_crew"]
