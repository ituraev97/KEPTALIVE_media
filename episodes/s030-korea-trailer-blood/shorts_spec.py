# KEPT ALIVE · s030 Shorts. s1 = Sat 2026-12-12 18:00 ET (who the air-ambulance patients were: 90% -> 21% -> 62% Vietnamese, p.115-116; NUMBER-CARD template, because the 10:00 Short that day, s029-s3, is a book-page Short);
# s2 = Sun 2026-12-13 10:00 ET (Army deaths as % of hits, WWII/Korea/Vietnam, Dorland & Nanney p.116; BOOK-PAGE-insert template);
# s3 = Sun 2026-12-13 18:00 ET (TRAILER for long EP 19 'How Korea turned the helicopter into an ambulance': schoolyard rescue 13-14 Jan 1951, pp.10-13).
# Source for all three: Dorland & Nanney, "Dust Off: Army Aeromedical Evacuation in Vietnam" (U.S. Army Center of Military History, 1982), archive.org dustoffarmyaerom00dorl_0, leaf = printed page + 11. Page scans read (n127 = p.116; n21-n24 = pp.10-13).
# Pictures: s1 = number cards (card_s30_*) + archival Army film of Vietnam (huey63 composite s30_vB); s2 = highlighted book page inserts (pg_s30_*) + archival Army film (s30_vA);
# s3 = footage-led, Korea-era archival film (s30_ku / s30_km). ALL footage is ILLUSTRATIVE, labelled on screen, never claimed to show these events.
CRED1 = "Book: U.S. Army CMH, Dust Off (1982) · Film: U.S. Army · public domain"
CRED2 = "Book: U.S. Army CMH, Dust Off (1982) · Film: U.S. Army · public domain"
CRED3 = "Archival film: USMC / U.S. Army, public domain · NOT THIS EVENT"
LAB1 = "ARMY CMH BOOK 'DUST OFF' (1982) · P.116\\NARCHIVAL ARMY FILM, VIETNAM 1960s · NOT THESE EVENTS"
LAB2 = "ARMY CMH BOOK 'DUST OFF' (1982) · P.116\\NARCHIVAL ARMY FILM, VIETNAM 1960s · NOT THESE EVENTS"
LAB3 = "KOREA-ERA ARCHIVAL FILM · ILLUSTRATIVE\\NNOT THE SCHOOLYARD RESCUE · SOURCE: ARMY CMH 'DUST OFF' PP.10-13"
SHORTS = [
 dict(id="s1", credit=CRED2, hook="90% VIETNAMESE. THEN 21%.<br>[AIR AMBULANCE PATIENTS]",
      broll=[("s30_vB", 0.0, .5), ("s30_vB", 8.8, .5), ("s30_vB", 15.6, .5), ("s30_vB", 22.2, .5), ("s30_vB", 33.0, .5)],
      title="Air Ambulance Patients: 90% Vietnamese, Then 21% #shorts", label=LAB2,
      lines=[
  ("Before nineteen sixty-five, about ninety percent of air ambulance patients were Vietnamese, the Army's history says.", [("card_s30_90", 0.0, .5)], "punch"),
  ("By nineteen sixty-six, the Vietnamese share fell to twenty-one percent.", [("card_s30_21", 0.0, .5)], "tense"),
  ("As the U.S. handed over more fighting, it rose to sixty-two percent in nineteen seventy.", [("card_s30_62", 0.0, .5)], "drive"),
  ("From May nineteen sixty-two to March nineteen seventy-three, the ambulances moved between eight hundred fifty thousand and nine hundred thousand allied troops and Vietnamese civilians.", [("card_s30_850", 0.0, .5)], "tense"),
  ("Up to one hundred twenty thousand U.S. Army wounded in action admitted to a medical facility, ninety percent of that total, were probably carried by air ambulance.", [("card_s30_120", 0.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED1, hook="29.3 TO 19<br>[DEATHS AS % OF HITS]",
      broll=[("s30_vA", 0.0, .5), ("s30_vA", 12.8, .5), ("s30_vA", 27.3, .5), ("s30_vA", 36.2, .5)],
      title="Deaths as % of Hits: 29.3 WWII, 19 Vietnam #shorts", label=LAB1,
      lines=[
  ("The Army's history compares deaths as a percentage of hits: World War Two, twenty-nine point three percent. Korea, twenty-six point three. Vietnam, only nineteen.", [("pg_s30_hits", 0.0, .5)], "punch"),
  ("Among soldiers admitted to a medical facility, deaths were four point five percent in World War Two, two point five in Korea, two point six in Vietnam.", [("pg_s30_adm", 0.0, .5)], "tense"),
  ("That came despite thick jungle, and hopeless patients brought in just before they died.", [("pg_s30_despite", 0.0, .5)], "drive"),
  ("Helicopter evacuation was one part of Army medical care. Without that link, the authors say, it seems likely the death rate would have been higher, perhaps even above World War Two's.", [("pg_s30_link", 0.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="SURROUNDED ON ONE ACRE<br>[KOREA · JANUARY 1951]",
      broll=[("s30_ku", 0.0, .5), ("s30_km", 0.0, .5), ("s30_ku", 8.5, .5), ("s30_ku", 18.3, .5), ("s30_km", 6.7, .5)],
      title="Korea 1951: Pilots Landed in a Besieged Schoolyard #shorts", label=LAB3,
      lines=[
  ("On January thirteenth, nineteen fifty-one, Captain Albert Sebourn gets an evacuation request from a schoolhouse surrounded by a large Chinese Communist force. Its only perimeter: a one-acre schoolyard.", [("s30_ku", 0.0, .5)], "punch"),
  ("Sebourn lands. A mortar round damages his helicopter.", [("s30_km", 0.0, .5)], "tense"),
  ("Next morning, Captain Joseph Hely flies in ammunition. He spirals down, loads two patients, spirals out.", [("s30_ku", 8.5, .5)], "drive"),
  ("It violated the precept that helicopters not fly within range of enemy weapons, the Army's history says. Both captains won Distinguished Flying Crosses.", [("s30_ku", 18.3, .5)], "tense"),
  ("When the Korean War opened, the Army Medical Service had no helicopter ambulance units. Full story on the channel.", [("s30_km", 6.7, .5)], "slow"),
 ]),
]
DISPLAY = [("four point five", "4.5"), ("two point five", "2.5"), ("nineteen percent", "19%"), ("twenty-nine point three percent", "29.3%"), ("twenty-six point three", "26.3"), ("two point five percent", "2.5%"), ("two point six", "2.6"), ("nineteen sixty-five", "1965"), ("nineteen sixty-six", "1966"),
 ("nineteen sixty-two", "1962"), ("nineteen seventy-three", "1973"), ("nineteen seventy", "1970"), ("nineteen fifty-one", "1951"), ("eight hundred fifty thousand", "850,000"), ("nine hundred thousand", "900,000"),
 ("one hundred twenty thousand", "120,000"), ("ninety percent", "90%"), ("sixty-two percent", "62%"), ("twenty-one percent", "21%"), ("thirteenth", "13th")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["s30_vA", "s30_vB", "s30_ku", "s30_km"]
