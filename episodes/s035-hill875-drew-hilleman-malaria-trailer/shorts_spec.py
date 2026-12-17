# KEPT ALIVE · s035 Shorts (DRAFT, scripts only, NOT voiced, NOT built, INDEPENDENT FACT-CHECK PENDING). Slots (UTC):
# s1 Tue 2026-12-22 15:00Z  FOOTAGE-LED     Dak To / Hill 875, Nov 1967, Lt. Col. Byron Howlett (Dust Off, Army CMH 1982 pp.60-61)
# s2 Tue 2026-12-22 23:00Z  NUMBER-CARD-LED Blood for Britain 1940-41, Dr. Charles Drew, 14,556 donations (NLM Profiles in Science)
# s3 Wed 2026-12-23 15:00Z  TIMELINE-LED    Maurice Hilleman 1957, 40 million doses (Army NMHM page + CDC 1957-58 page)
# s4 Wed 2026-12-23 23:00Z  DOCUMENT/STAT-LED TRAILER for long EP 24 (malaria, Cairns volunteers, Fairley); facts ONLY from episodes/024-malaria-cairns-volunteers (verified rows, fact-check wording fixes applied)
# ALL footage ILLUSTRATIVE and labelled. Details, quotes, windows, licences: sources.md. make_clips.py NOT written yet (after the check).
CRED1 = "Book: U.S. Army CMH, Dust Off (1982), pp.60-61 · Film: NARA, Nov 1967 · public domain"
CRED2 = "Source: NLM, Profiles in Science (Charles R. Drew) · Film: U.S. Army, Tokyo 1950 · public domain"
CRED3 = "Sources: Natl. Museum of Health and Medicine; CDC · Film: U.S. Army, undated · public domain"
CRED4 = "Sources: Australian Dictionary of Biography; Australian War Memorial · Films: U.S. Navy 1943-44 · NOT CAIRNS"
LAB1 = "ARMY CMH BOOK 'DUST OFF' (1982) · PP.60-61\\NNARA FILM · HILL 875 GROUND ACTION, NOV 1967 · NOT THE LANDING"
LAB2 = "NLM PROFILES IN SCIENCE · CHARLES R. DREW\\NARMY FILM · BLOOD BANK, TOKYO 1950 · ILLUSTRATIVE · NOT 1940"
LAB3 = "ARMY MUSEUM OF HEALTH AND MEDICINE · CDC\\NARMY FILM 'ARMY MEDICAL RESEARCH' (UNDATED) · ILLUSTRATIVE · NOT 1957"
LAB4 = "AUSTRALIAN DICTIONARY OF BIOGRAPHY · AUSTRALIAN WAR MEMORIAL\\NU.S. NAVY FILMS 1943-44 · ILLUSTRATIVE · NOT CAIRNS"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="60 HOURS, ONE LANDING ZONE<br>[HILL 875, 1967]",
      broll=[("k35_hill", 0.0, .5), ("k35_hill", 8.0, .5), ("k35_hill", 16.0, .5), ("k35_hill", 24.0, .5), ("k35_hill", 32.0, .5), ("k35_hill", 40.0, .5)],
      title="60 Hours, 1 Landing Zone: Dust Off at Hill 875, 1967 #shorts", label=LAB1,
      lines=[
  ("For sixty hours, the Army's history says, only a few aircraft could reach Hill eight seventy-five.", [("card_s35_60", 0.0, .5)], "punch"),
  ("Dak To, November nineteen sixty-seven. Lieutenant Colonel Byron Howlett has four Air Force fighters and four gunships cover his approach to one small landing zone.", [("k35_hill", 0.0, .5)], "tense"),
  ("He lands, loads casualties, and leaves with five seriously injured soldiers. His helicopter takes a hit in the rotor head.", [("k35_hill", 8.0, .5), ("k35_hill", 16.0, .5)], "drive"),
  ("After Howlett leaves, Major William Hill tries the same landing zone. Fourteen hits. He aborts.", [("k35_hill", 24.0, .5)], "tense"),
  ("The next day, the area secured, Dust Off evacuates one hundred sixty casualties.", [("k35_hill", 32.0, .5), ("k35_hill", 40.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="14,556 DONATIONS<br>[DR. CHARLES DREW, 1940-41]",
      broll=[("k35_blood", 0.0, .5), ("k35_blood", 8.0, .5), ("k35_blood", 16.0, .5), ("k35_blood", 24.0, .5), ("k35_blood", 32.0, .5)],
      title="14,556 Blood Donations: Charles Drew, 1940-41 #shorts", label=LAB2,
      lines=[
  ("Fourteen thousand five hundred fifty-six blood donations: that was Blood for Britain by January nineteen forty-one.", [("card_s35_14556", 0.0, .5)], "punch"),
  ("Over five thousand liters of plasma solution went to England, the National Library of Medicine says.", [("card_s35_5000", 0.0, .5), ("k35_blood", 0.0, .5)], "tense"),
  ("Dr. Charles Drew became its medical supervisor. He standardized the collection and records, and had one lab check the batches for bacteria.", [("k35_blood", 8.0, .5), ("k35_blood", 16.0, .5)], "drive"),
  ("In February nineteen forty-one he helped run a Red Cross pilot that introduced mobile collection units, later called bloodmobiles.", [("k35_blood", 24.0, .5)], "tense"),
  ("People called him the father of the blood bank. He never claimed the title himself.", [("k35_blood", 32.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="40 MILLION DOSES (EST.)<br>[HILLEMAN, 1957]",
      broll=[("k35_flu", 0.0, .5), ("k35_flu", 8.0, .5), ("k35_flu", 16.0, .5), ("k35_flu", 24.0, .5), ("k35_flu", 32.0, .5)],
      title="Est. 40 Million Flu Doses, 1957: Hilleman's Warning #shorts", label=LAB3,
      lines=[
  ("The Army's medical museum says a newspaper story on a new Asian flu made Maurice Hilleman declare: This is the pandemic. It's here.", [("card_s35_quote", 0.0, .5)], "punch"),
  ("He gets a virus sample from Navy doctors in Japan.", [("k35_flu", 0.0, .5)], "tense"),
  ("He sends it to six American vaccine makers. The vaccine has to be ready in about four months.", [("tl_s35_flu", 0.0, .5), ("k35_flu", 8.0, .5), ("k35_flu", 16.0, .5)], "drive"),
  ("By September nineteen fifty-seven, an estimated forty million doses are available, says the Army's medical museum.", [("card_s35_40m", 0.0, .5), ("k35_flu", 24.0, .5)], "tense"),
  ("The CDC's estimate for the pandemic: one point one million deaths worldwide, one hundred sixteen thousand in the United States.", [("k35_flu", 32.0, .5)], "slow"),
 ]),
 dict(id="s4", credit=CRED4, hook="MALARIA RATE: 2,496 TO 26<br>[PER 1,000 A YEAR · AUSTRALIAN ARMY]",
      broll=[("k35_mal", 0.0, .5), ("k35_mal", 8.0, .5), ("k35_mal", 16.0, .5), ("k35_mal", 24.0, .5), ("k35_mal", 32.0, .5)],
      title="Volunteers Infected With Malaria on Purpose, 1943 #shorts", label=LAB4,
      lines=[
  ("Cairns, Queensland, nineteen forty-three. Australian Army doctor Neil Hamilton Fairley asks soldiers to volunteer to be infected with malaria.", [("k35_mal", 0.0, .5)], "punch"),
  ("About seven hundred volunteers pass through the unit he directed, the Australian War Memorial says. All are deliberately infected.", [("k35_mal", 8.0, .5), ("pg_s35_adb", 0.0, .5)], "tense"),
  ("Several hundred were infected without a single death, says the Australian Dictionary of Biography. The test: could a daily tablet hold off malaria?", [("k35_mal", 16.0, .5), ("k35_mal", 24.0, .5)], "drive"),
  ("The Dictionary says the army's malaria rate early in the Papuan campaign was as high as two thousand four hundred ninety-six per thousand a year. By November nineteen forty-four: twenty-six.", [("card_s35_2496", 0.0, .5), ("k35_mal", 32.0, .5)], "tense"),
  ("Full story on the channel.", [("k35_mal", 40.0, .5)], "slow"),
 ]),
]
META = {
 "s1": dict(at="2026-12-22T15:00:00Z", long_run="keptalive-020-long", tags=["dust off","hill 875","dak to","vietnam war","medevac","army aviation","military history"],
   desc="For sixty hours at Hill 875, the Army's Dust Off history says, only a few aircraft could reach the ground forces; Lt. Col. Byron Howlett's landing is one of the stories it tells.\nSources: U.S. Army CMH, Dust Off (1982), pp. 60-61. Footage: NARA, Nov 1967, public domain (ground action on Hill 875, not the landing).\n#medicine #medicalhistory #shorts"),
 "s2": dict(at="2026-12-22T23:00:00Z", long_run="keptalive-021-long", tags=["charles drew","blood for britain","blood bank","plasma","world war 2","medical history"],
   desc="The National Library of Medicine says Blood for Britain collected 14,556 blood donations by January 1941, with Dr. Charles Drew as its medical supervisor.\nSource: NLM, Profiles in Science (Charles R. Drew). Footage: U.S. Army, Tokyo 1950, public domain (illustrative, not 1940).\n#medicine #medicalhistory #shorts"),
 "s3": dict(at="2026-12-23T15:00:00Z", tags=["maurice hilleman","1957 flu pandemic","asian flu","influenza","walter reed","vaccine history"],
   desc="The Army's medical museum says Maurice Hilleman recognized the 1957 flu pandemic early and an estimated 40 million vaccine doses were available by September 1957; CDC estimates 1.1 million deaths worldwide.\nSources: Natl. Museum of Health and Medicine; CDC. Footage: U.S. Army, undated, public domain (illustrative, not 1957).\n#medicine #medicalhistory #shorts"),
 "s4": dict(at="2026-12-23T23:00:00Z", long_run="keptalive-024-long", tags=["malaria","neil hamilton fairley","cairns","world war 2","new guinea","medical history"],
   desc="In 1943 Australian Army doctor Neil Hamilton Fairley asked soldiers to be infected with malaria on purpose to test a daily tablet. Full story on the channel.\nSources: Australian War Memorial; Australian Dictionary of Biography. Footage: U.S. Navy 1943-44, public domain (illustrative, not Cairns).\n#medicine #medicalhistory #shorts"),
}
DISPLAY = [("fourteen thousand five hundred fifty-six","14,556"),("two thousand four hundred ninety-six","2,496"),("one hundred sixty","160"),("eight seventy-five","875"),("forty million","40 million"),("one point one million","1.1 million"),("one hundred sixteen thousand","116,000"),("five thousand liters","5,000 liters"),("nineteen sixty-seven","1967"),("nineteen forty-one","1941"),("nineteen forty-three","1943"),("nineteen forty-four","1944"),("nineteen fifty-seven","1957"),("sixty hours","60 hours"),("five seriously","5 seriously"),("seven hundred","700")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k35_hill", "k35_blood", "k35_flu", "k35_mal"]
