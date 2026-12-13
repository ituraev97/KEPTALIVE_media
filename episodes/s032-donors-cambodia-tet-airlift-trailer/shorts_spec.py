# KEPT ALIVE · s032 Shorts. s1 = Tue 2026-12-15 15:00Z (NUMBER-CARD: Red Cross blood donations 1,200 -> 110,923 a week, Kendrick 'Blood Program in World War II' p.136);
# s2 = Wed 2026-12-16 15:00Z (BOOK-PAGE-insert: Cambodia May 1970, hoist missions 7.6% of missions but 53% of ships hit, Dorland & Nanney 'Dust Off' p.102);
# s3 = Wed 2026-12-16 23:00Z (FOOTAGE-LED: Tet 1968, 45th Medical Company 7 of 25 aircraft flyable, 'Dust Off' pp.90-91);
# s4 = Thu 2026-12-17 23:00Z (TRAILER for long EP 21 'THE SAVE', the blood airlift the Surgeon General rejected on 13 Nov 1943; facts only from episodes/021 fact-checked rows, Kendrick pp.465, 494, 560).
# ALL footage is ILLUSTRATIVE and labelled on screen, never claimed to show these events. Details + page images: sources.md.
CRED1 = "Book: U.S. Army, Blood Program in WWII (1964) · Film: U.S. Army Air Forces, 1943 · public domain"
CRED2 = "Book: U.S. Army CMH, Dust Off (1982) · Film: U.S. Army, 1971 · public domain"
CRED3 = "Book: U.S. Army CMH, Dust Off (1982) · Film: U.S. Army, 1966-68 · public domain"
CRED4 = "Book: U.S. Army, Blood Program in WWII (1964) · Films: U.S. Navy 1944, U.S. Army AF 1943 · NOT BLOOD FLIGHTS"
LAB1 = "ARMY HISTORY 'BLOOD PROGRAM IN WORLD WAR II' (1964) · P.136\\NARMY AIR FORCES CARGO FILM, 1943 · ILLUSTRATIVE · NOT A BLOOD DRIVE"
LAB2 = "ARMY CMH BOOK 'DUST OFF' (1982) · P.102\\NARMY FILM, 1ST AIR CAVALRY 1971 · ILLUSTRATIVE · NOT CAMBODIA 1970"
LAB3 = "ARMY CMH BOOK 'DUST OFF' (1982) · PP.90-91\\NARMY 'BIG PICTURE' FILM, 1966-68 · ILLUSTRATIVE · NOT TET, NOT THE 45TH"
LAB4 = "ARMY HISTORY 'BLOOD PROGRAM IN WORLD WAR II' (1964)\\NNAVY FILM 1944 + ARMY AIR FORCES TRAINING FILM 1943 · ILLUSTRATIVE · NOT BLOOD FLIGHTS"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="1,200 DONATIONS A WEEK<br>[THEN PEARL HARBOR]",
      broll=[("k32_nat", 0.0, .5), ("k32_nat", 8.0, .5), ("k32_nat", 16.0, .5), ("k32_nat", 24.0, .5), ("k32_nat", 32.0, .5)],
      title="Blood Donations: 1,200 a Week in 1941, 110,923 by 1944 #shorts", label=LAB1,
      lines=[
  ("In November nineteen forty-one, the Red Cross was collecting about twelve hundred blood donations a week, the Army's history says.", [("card_s32_1200", 0.0, .5)], "punch"),
  ("In December, after Pearl Harbor, weekly donations rose to forty-six hundred.", [("k32_nat", 0.0, .5)], "tense"),
  ("By the end of April, they exceeded fifty thousand. By September nineteen forty-three, one hundred thousand.", [("k32_nat", 8.0, .5)], "drive"),
  ("From January to July nineteen forty-four, donations averaged one hundred ten thousand, nine hundred twenty-three pints a week.", [("card_s32_110k", 0.0, .5)], "tense"),
  ("On the forty-eight-hour working week then in effect, the history says, that was about one pint every two seconds.", [("card_s32_2sec", 0.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="7.6% OF MISSIONS<br>[53% OF HITS, CAMBODIA 1970]",
      broll=[("k32_cam", 0.0, .5), ("k32_cam", 7.0, .5), ("k32_cam", 13.0, .5), ("k32_cam", 20.0, .5), ("k32_cam", 28.0, .5)],
      title="Cambodia 1970: Hoist Missions Were 7.6%, but 53% of Hits #shorts", label=LAB2,
      lines=[
  ("Hoist missions were only seven point six percent of one platoon's missions in May nineteen seventy. They accounted for fifty-three percent of its ships hit by enemy fire.", [("pg_s32_hoist", 0.0, .5)], "punch"),
  ("That platoon was the First Cavalry's air ambulance platoon, supporting the attack into Cambodia.", [("pg_s32_plt", 0.0, .5)], "tense"),
  ("That month it flew one thousand forty-two missions and evacuated sixteen hundred patients.", [("k32_cam", 20.0, .5)], "drive"),
  ("The dense jungle and forests along the border meant eighty hoist missions, for one hundred eighty-two patients.", [("pg_s32_jungle", 0.0, .5)], "tense"),
  ("In May four ships were destroyed and eleven damaged, the history says. Ten crewmen were wounded and one killed.", [("pg_s32_ships", 0.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="7 OF 25 FLYABLE<br>[TET, 1 FEB 1968]",
      broll=[("k32_tet", 0.0, .5), ("k32_tet", 8.0, .5), ("k32_tet", 14.0, .5), ("k32_tet", 19.0, .5), ("k32_tet", 28.0, .5)],
      title="Tet 1968: Air Ambulance Company Had 7 of 25 Aircraft Flyable #shorts", label=LAB3,
      lines=[
  ("Seven of twenty-five. On February first, nineteen sixty-eight, the Army's Forty-fifth Medical Company, an air ambulance company, was down to seven flyable aircraft of its twenty-five.", [("k32_tet", 0.0, .5)], "punch"),
  ("Tet's main attacks had begun the day before.", [("k32_tet", 8.0, .5)], "tense"),
  ("Both it and the Fifty-seventh Detachment, at Long Binh, needed a hospital for South Vietnamese army patients. The only one with open beds was at Vung Tau, sixty-five kilometers away.", [("k32_tet", 14.0, .5)], "drive"),
  ("So the Forty-fourth Medical Brigade gave the Forty-fifth two aircraft from another group.", [("k32_tet", 19.0, .5)], "tense"),
  ("By the time the fighting subsided, twenty-two of the Forty-fifth's aircraft had been damaged, the Army's history says.", [("k32_tet", 28.0, .5)], "slow"),
 ]),
 dict(id="s4", credit=CRED4, hook="201,105 UNITS OF BLOOD<br>[AFTER ARMY SAID NO, 1943]",
      broll=[("k32_air", 0.0, .5), ("k32_air", 8.0, .5), ("k32_air", 16.0, .5), ("k32_air", 24.0, .5), ("k32_air", 32.0, .5), ("k32_air", 40.0, .5)],
      title="201,105 Units of Blood Flown in WWII After the Army Said No #shorts", label=LAB4,
      lines=[
  ("Two hundred one thousand, one hundred five units of blood: what the Army's final report counted for its whole airlift to Europe.", [("card_s32_201k", 0.0, .5)], "punch"),
  ("On November thirteenth, nineteen forty-three, the Army's Surgeon General rejected a proposal for whole blood overseas, at once, the history says.", [("pg_s32_rej", 0.0, .5)], "tense"),
  ("His first reason: plasma was adequate.", [("pg_s32_why", 0.0, .5)], "drive"),
  ("The history says that plan was essentially the one used only ten months later.", [("pg_s32_same", 0.0, .5)], "tense"),
  ("The first shipment, two hundred fifty-eight bottles, left August twenty-first and reached France on August twenty-seventh.", [("pg_s32_first", 0.0, .5)], "drive"),
  ("Full story on the channel.", [("k32_air", 40.0, .5)], "slow"),
 ]),
]
DISPLAY = [("seven point six percent", "7.6%"), ("fifty-three percent", "53%"), ("one hundred ten thousand, nine hundred twenty-three", "110,923"), ("Two hundred one thousand, one hundred five", "201,105"), ("two hundred fifty-eight", "258"),
 ("nineteen forty-one", "1941"), ("nineteen forty-three", "1943"), ("nineteen forty-four", "1944"), ("nineteen seventy", "1970"), ("nineteen sixty-eight", "1968"), ("twelve hundred", "1,200"), ("forty-six hundred", "4,600"), ("fifty thousand", "50,000"), ("one hundred thousand", "100,000"),
 ("one thousand forty-two", "1,042"), ("sixteen hundred", "1,600"), ("eighty hoist", "80 hoist"), ("one hundred eighty-two", "182"), ("four ships", "4 ships"), ("eleven damaged", "11 damaged"), ("Ten crewmen", "10 crewmen"),
 ("Forty-fifth", "45th"), ("Forty-fourth", "44th"), ("twenty-two of", "22 of"), ("sixty-five kilometers", "65 kilometers"), ("forty-eight-hour", "48-hour"), ("Seven of twenty-five", "7 of 25"), ("seven flyable", "7 flyable"), ("its twenty-five", "its 25"), ("February first", "February 1"), ("November thirteenth", "November 13"), ("August twenty-first", "August 21"), ("August twenty-seventh", "August 27"), ("ten months", "10 months")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k32_nat", "k32_cam", "k32_tet", "k32_air"]
