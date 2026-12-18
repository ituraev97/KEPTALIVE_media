# KEPT ALIVE · s036 Shorts (DRAFT, scripts only, NOT voiced, NOT built; INDEPENDENT FACT-CHECK PENDING). Slots (UTC):
# s1 Thu 2026-12-24 15:00Z (10:00 ET) FOOTAGE-LED     Bastogne, 19-27 Dec 1944 (326th Airborne Med. Co. after-action report, AMEDD Office of Medical History)
# s2 Thu 2026-12-24 23:00Z (18:00 ET) NUMBER-CARD-LED Bundibugyo, Uganda, Nov 2007: the fifth Ebola virus species (CDC EID 2010 + CDC MMWR 2026)
# s3 Fri 2026-12-25 15:00Z (10:00 ET) PAGE-SCAN-LED   Dr. Mary E. Walker, 911 Medals of Honor rescinded 1917 (Army CMH + AMEDD ACHH citation pages)
# s4 Fri 2026-12-25 23:00Z (18:00 ET) TRAILER (footage-led) for long EP 25 (USS Solace, Pearl Harbor); facts ONLY from episodes/025-solace-pearl-harbor-hospital-ship/sources.md
# ALL footage ILLUSTRATIVE and labelled. Details, windows, licences: sources.md. make_clips.py = plan + downloads (composites NOT run).
CRED1 = "Source: AMEDD Office of Medical History, 326th Abn Med Co report · Film: NARA, Jan 1945 · public domain"
CRED2 = "Sources: CDC EID 2010; CDC MMWR 2026 · Film: CDC video, 2021 (Uganda labs) · public domain"
CRED3 = "Sources: U.S. Army CMH; AMEDD Center of History · Film: U.S. Army 'Big Picture' · public domain"
CRED4 = "Sources: USS Solace action report; NHHC; Navy medical history · Films: U.S. Navy · NOT THE SOLACE'S BOATS"
LAB1 = "AMEDD OFFICE OF MEDICAL HISTORY · 326TH ABN MED CO REPORT\\NNARA FILM · SNOW, BELGIUM, JAN 1945 · ILLUSTRATIVE · NOT DEC 1944"
LAB2 = "CDC EID (2010) · CDC MMWR (2026)\\NCDC VIDEO 2021 · UGANDA LABORATORIES · ILLUSTRATIVE · NOT 2007"
LAB3 = "U.S. ARMY CENTER OF MILITARY HISTORY · AMEDD HISTORY\\NARMY 'BIG PICTURE' FILM · ARMY DECORATIONS · ILLUSTRATIVE · NOT HER MEDAL · NOT 1865"
LAB4 = "USS SOLACE ACTION REPORT, 12 DEC 1941 · NAVY HISTORY\\NNAVY FILM + BUMED 2026 VIDEO · PEARL HARBOR · ILLUSTRATIVE · NOT THE SOLACE'S BOATS"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="143 MEDICAL MEN LOST<br>[NEAR BASTOGNE, DEC 19 1944]",
      broll=[("k36_snow", 0.0, .5), ("k36_snow", 8.0, .5), ("k36_snow", 16.0, .5), ("k36_snow", 24.0, .5), ("k36_snow", 32.0, .5)],
      title="143 Medical Men Lost Near Bastogne, Dec 1944 #shorts", label=LAB1,
      lines=[
  ("Near Bastogne, December nineteenth, nineteen forty-four. Enemy troops overrun the 101st Airborne's clearing station. The Army report counts one hundred forty-three medical men lost, all but one captured.", [("card_s36_143", 0.0, .5)], "punch"),
  ("Christmas Day, six-thirty p.m.: a Piper Cub flies in penicillin. The same day, Major Howard Serrel, a Third Army surgeon, is flown in too. Fifteen surgical procedures in thirty-six hours.", [("k36_snow", 0.0, .5), ("k36_snow", 8.0, .5)], "tense"),
  ("Next day, a glider brings a team of five more Third Army doctors.", [("k36_snow", 16.0, .5)], "drive"),
  ("By the time a road opened on December twenty-seventh, the makeshift hospital and one aid station had cared for nine hundred forty-three American and one hundred twenty-five German casualties.", [("card_s36_943", 0.0, .5), ("k36_snow", 24.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="THE 5TH EBOLA VIRUS<br>[UGANDA, 2007]",
      broll=[("k36_ugl", 0.0, .5), ("k36_ugl", 12.6, .5), ("k36_ugl", 25.2, .5)],
      title="A 5th Ebola Virus Species Found in Uganda, 2007 #shorts", label=LAB2,
      lines=[
  ("Before two thousand seven, scientists knew four Ebola virus species. Then samples from western Uganda showed a fifth.", [("card_s36_5th", 0.0, .5)], "punch"),
  ("Bundibugyo District, November two thousand seven. After reports of a mysterious illness, diagnostic samples reach the CDC in Atlanta.", [("k36_ugl", 5.0, .5), ("k36_ugl", 8.8, .5)], "tense"),
  ("Large outbreaks of the Zaire species had killed about eighty to ninety percent of patients. Of forty-three patients confirmed from samples taken while they were ill, seventeen died: about forty percent.", [("card_s36_17of43", 0.0, .5), ("k36_ugl", 15.9, .5)], "drive"),
  ("The researchers caution that the lower figure may reflect which cases were detected.", [("k36_ugl", 21.1, .5)], "tense"),
  ("In May twenty twenty-six, the Democratic Republic of the Congo and Uganda declared new Bundibugyo outbreaks, the CDC reports.", [("card_s36_2026", 0.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="911 MEDALS OF HONOR REVOKED<br>[SHE KEPT WEARING HERS, 1917]",
      broll=[("k36_moh", 0.0, .5), ("k36_moh", 8.0, .5), ("k36_moh", 16.0, .5), ("k36_moh", 24.0, .5)],
      title="1917: 911 Medals of Honor Revoked. She Wore Hers #shorts", label=LAB3,
      lines=[
  ("Nineteen seventeen. A board takes back nine hundred eleven Medals of Honor. One belongs to Dr. Mary Walker, a Civil War contract surgeon.", [("card_s36_911", 0.0, .5)], "punch"),
  ("Captured in April eighteen sixty-four, she was held four months as a prisoner of war. President Andrew Johnson awarded her the medal in November eighteen sixty-five.", [("k36_moh", 0.0, .5), ("k36_moh", 8.0, .5)], "tense"),
  ("The board called the award unwarranted, because she was a civilian employee, not a member of the armed forces.", [("pg_s36_walker", 0.0, .5)], "drive"),
  ("She kept wearing the medal for the rest of her life.", [("k36_moh", 16.0, .5)], "slow"),
  ("The Army's records credit President Carter with restoring it on June tenth, nineteen seventy-seven, and list her as the only woman to receive it.", [("card_s36_1977", 0.0, .5), ("k36_moh", 24.0, .5)], "slow"),
 ]),
 dict(id="s4", credit=CRED4, hook="2 BOATS, 1 BURNING BATTLESHIP<br>[PEARL HARBOR, DEC 7 1941]",
      broll=[("k36_pearl", 0.0, .5), ("k36_pearl", 8.0, .5), ("k36_pearl", 16.0, .5), ("k36_pearl", 21.0, .5), ("k36_pearl", 29.0, .5)],
      title="Pearl Harbor: 2 Boats Into the Burning Arizona #shorts", label=LAB4,
      lines=[
  ("Pearl Harbor, December seventh, nineteen forty-one. The hospital ship Solace sends two motor launches to the burning battleship Arizona.", [("k36_pearl", 0.0, .5), ("k36_pearl", 8.0, .5)], "punch"),
  ("The ship's report says the rescue parties board the Arizona while her crew is abandoning ship. They bring off burned and injured men, some very close to the flames.", [("k36_pearl", 16.0, .5)], "tense"),
  ("Later, the report says, an explosion on the West Virginia sends men into the water, and one boat picks up over three dozen. The surface is covered with flames.", [("card_s36_3dozen", 0.0, .5), ("k36_pearl", 21.0, .5)], "drive"),
  ("And the Solace herself, by her own report, was not attacked.", [("k36_pearl", 29.0, .5)], "slow"),
  ("Full story on the channel.", [("k36_pearl", 29.0, .5)], "slow"),
 ]),
]
META = {
 "s1": dict(at="2026-12-24T15:00:00Z", tags=["bastogne","battle of the bulge","101st airborne","326th airborne medical company","world war 2","medical history","penicillin"],
   desc="After-action report of the 326th Airborne Medical Company: on 19 December 1944 its division clearing station near Bastogne was overrun and 143 medical men were lost, all but one captured. On 25 December a Piper Cub flew in penicillin and a Third Army surgeon; by 27 December the makeshift hospital and one aid station had cared for 943 American and 125 German casualties.\nSource: AMEDD Office of Medical History, 326th Airborne Medical Company, 101st Airborne Division, in the Battle of the Bulge (NARA RG 407 after-action reports). Footage: NARA film, snow in Belgium, January 1945, public domain (illustrative, not December 1944).\n#medicine #medicalhistory #shorts"),
 "s2": dict(at="2026-12-24T23:00:00Z", tags=["ebola","bundibugyo","uganda","cdc","outbreak","medical history","virology"],
   desc="Before 2007 four Ebola virus species were known; in November 2007 samples from Bundibugyo District, Uganda, reached the CDC and a fifth species was identified. Of 43 patients confirmed from samples taken during acute illness, 17 died (about 40%), lower than large Zaire-species outbreaks, and the authors caution this may reflect which cases were detected. In May 2026 the DRC and Uganda declared new Bundibugyo outbreaks.\nSources: CDC, Emerging Infectious Diseases (2010), MacNeil et al.; CDC MMWR 75(22), June 2026. Footage: CDC video 2021, Uganda laboratories, public domain (illustrative, not 2007).\n#medicine #medicalhistory #shorts"),
 "s3": dict(at="2026-12-25T15:00:00Z", tags=["mary edwards walker","medal of honor","civil war","army medicine","women in history","medical history"],
   desc="The Army's Center of Military History says Dr. Mary Edwards Walker, a Civil War contract acting assistant surgeon, received the Medal of Honor in 1865; a Board of Medal Awards rescinded it in 1917 along with 910 others, calling it unwarranted because she was a civilian employee. She kept wearing it. Army records credit President Carter with restoring it on 10 June 1977 and list her as the only woman recipient.\nSources: U.S. Army Center of Military History (Dr. Mary Edwards Walker, 2016); AMEDD Center of History and Heritage (Medal of Honor awardees). Footage: U.S. Army 'Big Picture: Medal of Honor', public domain (illustrative: Army decorations, not her medal, not 1865).\n#medicine #medicalhistory #shorts"),
 "s4": dict(at="2026-12-25T23:00:00Z", long_run="keptalive-025-long", tags=["pearl harbor","uss solace","hospital ship","world war 2","navy medicine","december 7 1941","medical history"],
   desc="On 7 December 1941 the hospital ship USS Solace sent two motor launches with rescue parties to the burning battleship Arizona, her action report says; later, after an explosion on the West Virginia sent men into the water, one boat picked up over three dozen, and the report says the surface was covered with flames. The Solace herself was not attacked. Full story on the channel.\nSources: USS Solace (AH-5) action report, 12 Dec 1941 (NHHC / NARA); NHHC ship history (DANFS). Footage: U.S. Navy films and a 2026 Navy Medicine video, public domain (illustrative, not the Solace's boats).\n#medicine #medicalhistory #shorts"),
}
DISPLAY = [("one hundred forty-three","143"),("nine hundred forty-three","943"),("one hundred twenty-five","125"),("nine hundred eleven","911"),("one hundred","100"),("nineteen forty-four","1944"),("nineteen forty-one","1941"),("nineteen seventeen","1917"),("nineteen seventy-seven","1977"),("eighteen sixty-four","1864"),("eighteen sixty-five","1865"),("two thousand seven","2007"),("twenty twenty-six","2026"),("forty-three","43"),("thirty-six","36"),("six-thirty","6:30")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k36_snow", "k36_ugl", "k36_moh", "k36_pearl"]
