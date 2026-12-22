# KEPT ALIVE · s039 Shorts (2026-12-22; independent check applied; voice run ka039w). Slots (UTC):
# s1 Wed 2026-12-30 15:00Z (10:00 ET) FOOTAGE-LED     Penicillin: a Peoria cantaloupe strain, yield 4 -> 900 units/mL (USDA ARS Peoria page; UW-Madison CALS news, Raper oral history)
# s2 Wed 2026-12-30 23:00Z (18:00 ET) PAGE-SCAN + NUMBER-CARD-LED  Sp5 Dennis Fujii 'Papa Whiskey', Laos Feb 1971 (Army CMH 'Dust Off' pp.110-113; CMOHS citation)
# s3 Thu 2026-12-31 15:00Z (10:00 ET) MAP/ROUTE-CARD-LED  Tyrone Power + VRE-1 air evacuation from Okinawa, 1945 (Navy NHHC 'Battlefield Lifeline')
# s4 Thu 2026-12-31 23:00Z (18:00 ET) TRAILER (timeline/cards + real film) for long EP 28 (Gorgas, Panama 1905); wording ONLY from episodes/028-*/episode.py (lines 0, 9, 12, 15-17) as fixed by its independent check
# ALL footage ILLUSTRATIVE and labelled. Details, windows, licences: sources.md + make_clips.py (plan; composites NOT run).
CRED1 = "{\\fs22}Sources: USDA ARS (Peoria); UW-Madison CALS news (K. Raper oral history)\\NFilms: U.S. Army (NARA) · public domain"
CRED2 = "Book: U.S. Army CMH, Dust Off (1982), pp.110-113; CMOHS citation\\NFilm: U.S. Army, 101st Airborne, 1965-67 (DoD) · public domain"
CRED3 = "Sources: U.S. Navy (NHHC) 'Battlefield Lifeline'\\NFilms: U.S. Navy 1943, U.S. Army 1945 (NARA) · public domain"
CRED4 = "Sources: NLM; Smithsonian; CDC history; Gorgas 1907 (see EP 28)\\NFilm: Library of Congress, 1919 · public domain"
LAB1 = "USDA ARS PEORIA · UW-MADISON CALS (RAPER ORAL HISTORY)\\NARMY FILMS · 1944 AND UNDATED · ILLUSTRATIVE · NOT PEORIA, NOT A DOSE"
LAB2 = "ARMY CMH BOOK 'DUST OFF' (1982) · PP.110-113 · CMOHS CITATION\\NARMY FILM · 101ST AIRBORNE 1965-67 · ILLUSTRATIVE · NOT LAOS 1971"
LAB3 = "U.S. NAVY NHHC 'BATTLEFIELD LIFELINE'\\NNAVY 1943 · ARMY 1945 FILMS · ILLUSTRATIVE · NOT OKINAWA, NOT POWER"
LAB4 = "NLM · SMITHSONIAN · CDC HISTORY · GORGAS 1907 (EP 28)\\NLOC FILM, THE FINISHED CANAL 1919 · ILLUSTRATIVE · NOT THE 1905 EVENTS"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="{\\fs72}ABOUT 4 TO 900 UNITS PER ML<br>{\\fs76}[PENICILLIN YIELD · PEORIA + WISCONSIN, WWII]",
      broll=[("k39_pen", 0.0, .5), ("k39_pen", 15.33, .5), ("k39_pen", 21.33, .5), ("k39_pen", 27.0, .5)],
      title="A Peoria Cantaloupe in the Penicillin Story #shorts", label=LAB1,
      lines=[
  ("Nineteen forty-one. By one scientist's account, the English penicillin mold yields about four units per milliliter. By Christmas, in Peoria, Illinois, American researchers have it near forty.", [("card_s39_4to40", 0.0, .5), ("k39_pen", 3.43, .5)], "punch"),
  ("Then a moldy cantaloupe from a Peoria market turns out to hold the best strain yet: about a hundred, in its native state.", [("k39_pen", 8.9, .5)], "tense"),
  ("By his account, selected, two hundred fifty. An X-ray mutant, five hundred. An ultraviolet mutant at the University of Wisconsin, nine hundred.", [("card_s39_900", 0.0, .5), ("k39_pen", 17.33, .5)], "drive"),
  ("The Wisconsin strains were not patented; they went free to industry. USDA says the price per dose fell from twenty dollars in July nineteen forty-three to fifty-five cents three years later.", [("card_s39_price", 0.0, .5), ("k39_pen", 25.13, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="{\\fs78}ABOUT 100 HOURS AFTER HE WAS WOUNDED<br>{\\fs72}[SPECIALIST DENNIS FUJII · LAOS, FEB 1971]",
      broll=[("k39_fujii", 0.0, .5), ("k39_fujii", 13.9, .5), ("k39_fujii", 20.13, .5), ("k39_fujii", 23.67, .5)],
      title="17 Hours, 1 Radio: Crew Chief 'Papa Whiskey' #shorts", label=LAB2,
      lines=[
  ("February, nineteen seventy-one, Laos. A Dust Off helicopter crashes at a besieged fire base. Its crew chief, Specialist Dennis Fujii, is wounded.", [("pg_s39_p111", 0.0, .5), ("k39_fujii", 2.57, .5)], "punch"),
  ("A rescue ship lands and his crewmates board. Pinned down by mortar fire, he waves it off and stays, the only American on the base.", [("k39_fujii", 7.13, .5)], "tense"),
  ("On a radio, call sign Papa Whiskey, he spends seventeen hours directing flareships, gunships and jets, bringing fire within twenty meters of the perimeter.", [("card_s39_17h", 0.0, .5), ("k39_fujii", 16.0, .5)], "drive"),
  ("By the Army history's count, a hundred hours after he was wounded, he is admitted to a hospital. It says he helped save one hundred twenty-two Rangers. He later received the Medal of Honor.", [("pg_s39_p112", 0.0, .5), ("card_s39_122", 0.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="{\\fs76}MOVIE STAR TYRONE POWER FLEW WOUNDED OUT<br>{\\fs76}[OKINAWA AIR EVACUATION, 1945]",
      broll=[("k39_okin", 8.63, .5), ("k39_okin", 15.43, .5), ("k39_okin", 18.0, .5), ("k39_okin", 27.0, .5)],
      title="Movie Star Tyrone Power Flew Okinawa Air Evacuations #shorts", label=LAB3,
      lines=[
  ("The Navy history lists movie actor Tyrone Power among the pilots who flew air evacuation missions in the Okinawa campaign, nineteen forty-five.", [("k39_okin", 0.0, .5)], "punch"),
  ("Seven days after the landings, the first evacuation squadron plane touches down at Yontan: forty-five minutes on the ground, thirty-two litters loaded for Guam.", [("card_s39_45min", 0.0, .5), ("k39_okin", 11.03, .5)], "tense"),
  ("Guam is over twelve hundred miles away. At the June peak the squadron has thirty-three planes and fifty-four pilots, and one day completes twelve flights.", [("card_s39_route", 0.0, .5), ("k39_okin", 17.57, .5)], "drive"),
  ("By the Navy's count, in the whole campaign, Navy, Marine and Army Air Forces aircraft evacuate sixteen thousand, five hundred ninety-nine casualties, nearly sixty percent on that squadron's planes.", [("k39_okin", 21.73, .5)], "slow"),
 ]),
 dict(id="s4", credit=CRED4, hook="{\\fs70}ONE MOSQUITO. ONE COLONEL. A PRESIDENT'S CHOICE<br>{\\fs68}[PANAMA, 1905 · FULL STORY ON THE CHANNEL]",
      broll=[("k39_pan", 0.0, .5), ("k39_pan", 9.0, .5), ("k39_pan", 18.0, .5), ("k39_pan", 27.0, .5)],
      title="Panama, 1905: They Tried to Remove the Fever Doctor #shorts", label=LAB4,
      lines=[
  ("Panama, June, nineteen oh-five. Yellow fever is surging on the Isthmus, with sixty-two cases in a single month, by one physician's count.", [("card_s39_62", 0.0, .5), ("k39_pan", 2.23, .5)], "punch"),
  ("By several accounts, the men who run the project try to remove the doctor fighting it, a colonel who insists the disease comes down to one small mosquito.", [("k39_pan", 6.47, .5)], "tense"),
  ("Accounts differ on who started it. All agree on the ending: President Roosevelt backed him. His name is William Gorgas.", [("card_s39_gorgas", 0.0, .5), ("k39_pan", 13.77, .5)], "drive"),
  ("Full story on the channel.", [("k39_pan", 16.97, .5)], "slow"),
 ]),
]
META = {
 "s1": dict(at="2026-12-30T15:00:00Z", tags=["penicillin","peoria","nrrl","world war 2","antibiotics","medical history","war medicine"],
   desc="Penicillin was discovered in London but the way to mass-produce it was worked out in the United States, at a USDA lab in Peoria, Illinois (USDA ARS). A strain from a moldy cantaloupe from a Peoria market produced the largest amount of penicillin once it was improved and grown submerged in deep vats. By his own oral-history account, Kenneth Raper recalled yields of about 4 units per milliliter for the English culture, about 40 in Peoria by Christmas 1941, about 100 for the cantaloupe strain in its native state, 250 after selection, 500 for an X-ray mutant and 900 for an ultraviolet mutant at the University of Wisconsin-Madison (UW-Madison news, 2017). These are culture yields, not doses. USDA says the price fell from $20 per dose in July 1943 to $0.55 three years later. Full story on the channel.\nSources: USDA ARS NCAUR, 'Penicillin: Opening the Era of Antibiotics'; UW-Madison CALS News, 'D-Day invasion was bolstered by UW-Madison penicillin project' (2017). Footage: U.S. Army films 'U.S. Medics at Empress Augusta Bay, Bougainville' (7 Jan 1944) and 'Medical Story, New Caledonia' (undated) (NARA), public domain (illustrative, not Peoria, not a dose). Independent channel, not affiliated with DoD, USDA, CDC or NIH; appearance of U.S. government visual information does not imply endorsement. For education only. This is not medical advice. #shorts"),
 "s2": dict(at="2026-12-30T23:00:00Z", tags=["dennis fujii","medal of honor","dust off","vietnam war","lam son 719","medevac","medical history"],
   desc="On 18 February 1971, in Laos, a Dust Off air ambulance crashed at fire support base Ranger North. Its crew chief, Specialist Dennis Fujii, was wounded and stayed behind as the only American on the base. The Army history says that for the next seventeen hours, as 'Papa Whiskey', he directed flareships, gunships and jets by radio, bringing fire within twenty meters of the perimeter, and that 100 hours after he was wounded he was admitted to the 85th Evacuation Hospital, having helped save 122 Rangers. He later received the Medal of Honor (CMOHS citation).\nSources: Dorland and Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam, U.S. Army Center of Military History (1982), pp.110-113; Congressional Medal of Honor Society, Dennis M. Fujii. Footage: DoD film 'Screaming Eagles in Vietnam' (1st Brigade, 101st Airborne, 1965-67), public domain (illustrative, not Laos 1971). Independent channel, not affiliated with DoD, USDA, CDC or NIH; appearance of U.S. government visual information does not imply endorsement. Not medical advice. #shorts"),
 "s3": dict(at="2026-12-31T15:00:00Z", tags=["tyrone power","okinawa","air evacuation","world war 2","naval air transport","medical history"],
   desc="During the Okinawa campaign of 1945, a new Navy squadron, Evacuation Squadron (VRE) 1, flew wounded men over more than 1,200 miles to Guam. According to the Navy history (NHHC), its first plane landed at Yontan seven days after the landings, spent 45 minutes on the ground and loaded 32 litters. At the June peak VRE-1 operated 33 R5D aircraft with 54 pilots and once completed 12 flights in a day. The Navy history lists movie actor Tyrone Power among the pilots who flew air evacuation missions in the campaign. By the Navy's count, Navy, Marine and Army Air Forces aircraft evacuated 16,599 casualties in the campaign, nearly 60% on VRE-1 planes.\nSources: U.S. Navy (NHHC), 'Battlefield Lifeline' (The Sextant, 2015). Footage: U.S. Navy film 'Evacuation of Wounded Marines' (1943) and U.S. Army film 'Evacuation of wounded, Mindanao' (1945) (NARA), public domain (illustrative: other aircraft, other places; not Okinawa, not Power). Independent channel, not affiliated with DoD or the U.S. Navy; appearance of U.S. government visual information does not imply endorsement. Not medical advice. #shorts"),
 "s4": dict(at="2026-12-31T23:00:00Z", long_run="keptalive-028-long", tags=["william gorgas","yellow fever","panama canal","panama 1905","theodore roosevelt","medical history","mosquito"],
   desc="Panama, June 1905: yellow fever was surging on the Isthmus, with 62 cases in a single month by one physician's count. By several accounts the men running the canal project tried to remove the doctor in charge of fighting the disease, Col. William Gorgas, who insisted that it came down to one small mosquito. Accounts differ on who started it; all agree that President Roosevelt backed him. Full story on the channel.\nSources: see the description of the long documentary (WAR MEDICINE EP 28): NLM collection, Smithsonian, CDC history pages, Gorgas (1907). Footage: Library of Congress film 'Panama Canal: Scenes of the Finished Canal' (1919), public domain (illustrative, not the 1905 events). Independent channel, not affiliated with DoD, CDC or NIH; appearance of U.S. government visual information does not imply endorsement. For education only. This is not medical advice. #shorts"),
}
DISPLAY = [("sixteen thousand, five hundred ninety-nine","16,599"),("one hundred twenty-two","122"),("two hundred fifty","250"),("nine hundred","900"),("five hundred","500"),("nineteen forty-three","1943"),("nineteen forty-five","1945"),("nineteen forty-one","1941"),("nineteen seventy-one","1971"),("nineteen oh-five","1905"),("fifty-five cents","55 cents"),("twelve hundred","1,200"),("sixty-two","62"),("thirty-two","32"),("thirty-three","33"),("fifty-four","54"),("forty-five","45")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k39_pen", "k39_fujii", "k39_okin", "k39_pan"]
