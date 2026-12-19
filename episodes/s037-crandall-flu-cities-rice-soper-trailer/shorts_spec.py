# KEPT ALIVE · s037 Shorts (DRAFT, scripts only, NOT voiced, NOT built; INDEPENDENT FACT-CHECK PENDING). Slots (UTC):
# s1 Sat 2026-12-26 15:00Z (10:00 ET) FOOTAGE-LED     Maj. Bruce Crandall, Ia Drang 14 Nov 1965 (Medal of Honor citation via CMOHS + Army.mil MoH page) [independent check 2026-12-19 applied, see factcheck_independent.md]
# s2 Sat 2026-12-26 23:00Z (18:00 ET) NUMBER-CARD-LED Philadelphia vs St. Louis, autumn 1918 (Hatchett, Mecher, Lipsitch, PNAS 2007, PMC1849867)
# s3 Sun 2026-12-27 15:00Z (10:00 ET) PAGE-SCAN-LED   Dec 18 1965 unarmed Medevac, WO1 Rice + Maj. Bobay's letter (Army CMH 'Dust Off', p.49)
# s4 Sun 2026-12-27 23:00Z (18:00 ET) TRAILER (footage-led) for long EP 26 (Naples typhus, Fred Soper's louse-powder teams); facts ONLY from episodes/026-naples-typhus-soper-louse-powder/sources.md (re-opened pages: AJH Table 4/text, NLM feature)
# ALL footage ILLUSTRATIVE and labelled. Details, windows, licences: sources.md. make_clips.py = plan + downloads (composites NOT run).
CRED1 = "Sources: CMOHS Medal of Honor citation; U.S. Army (army.mil) · Film: U.S. Army 'Big Picture' · public domain"
CRED2 = "Source: Hatchett, Mecher, Lipsitch, PNAS 2007 · Film: Hearst-Pathe via Library of Congress, 1918 · public domain"
CRED3 = "Book: U.S. Army CMH, Dust Off (1982), p.49 · Films: U.S. Army / DoD (NARA) · public domain"
CRED4 = "Sources: Am. J. Hygiene 1947 (NLM Soper Papers); NLM Profiles in Science · Film: U.S. Navy, Oct 1943 · NOT THE DUSTING"
LAB1 = "CMOHS CITATION · ARMY.MIL MEDAL OF HONOR PAGE\\NARMY 'BIG PICTURE' FILM · 1ST CAV HUEYS · ILLUSTRATIVE · NOT IA DRANG"
LAB2 = "PNAS 2007 · PHILADELPHIA + ST. LOUIS, 1918\\NNEW YORK LIBERTY LOAN PARADE, 1918 · ILLUSTRATIVE · NOT PHILADELPHIA"
LAB3 = "ARMY CMH BOOK 'DUST OFF' (1982) · P.49 (PAGE IMAGE)\\NARMY + DOD FILMS · VIETNAM ERA · ILLUSTRATIVE · NOT 18 DEC 1965"
LAB4 = "AM. J. HYGIENE 1947 · NLM SOPER PAPERS\\NNAVY FILM · NAPLES, OCT 1943 · ILLUSTRATIVE · NOT THE EPIDEMIC, NOT THE DUSTING"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="22 FLIGHTS, MOST UNDER FIRE, UNARMED<br>[IA DRANG, NOV 14 1965]",
      broll=[("k37_ia", 0.0, .5), ("k37_ia", 9.0, .5), ("k37_ia", 18.0, .5), ("k37_ia", 27.0, .5)],
      title="22 Flights, Most Under Fire, Unarmed: Crandall #shorts", label=LAB1,
      lines=[
  ("Twenty-two flights in one day, most under intense enemy fire, says his Medal of Honor citation. Major Bruce Crandall, Ia Drang Valley, November fourteenth, nineteen sixty-five, in an unarmed helicopter.", [("card_s37_22", 0.0, .5), ("k37_ia", 0.0, .5)], "punch"),
  ("Medical evacuation was not his mission. He saw the battalion needed ammunition, asked for volunteers, and led two helicopters in.", [("k37_ia", 9.0, .5)], "tense"),
  ("Crandall said medevac pilots were not allowed to land until a zone had been quiet for five minutes.", [("k37_ia", 18.0, .5)], "drive"),
  ("The Army credits him and Major Ed Freeman with evacuating about seventy wounded that day. Crandall received the Medal of Honor in two thousand seven.", [("card_s37_70", 0.0, .5), ("k37_ia", 27.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="257 VS 31: ONE PANDEMIC, TWO CITIES<br>[PHILADELPHIA VS ST. LOUIS, 1918]",
      broll=[("k37_flu", 0.0, .5), ("k37_flu", 14.0, .5), ("k37_flu", 28.0, .5), ("k37_flu", 37.0, .5)],
      title="1918 Flu: Philadelphia 257, St. Louis 31 per 100,000 #shorts", label=LAB2,
      lines=[
  ("Autumn nineteen eighteen, two cities. Philadelphia's peak week: two hundred fifty-seven estimated excess flu and pneumonia deaths per hundred thousand people. St. Louis's peak, with measures in place: thirty-one.", [("card_s37_257", 0.0, .5), ("k37_flu", 0.0, .5)], "punch"),
  ("Philadelphia authorities downplayed early cases and allowed a parade on September twenty-eighth. Schools closed October third. St. Louis acted two days after its first cases.", [("card_s37_dates", 0.0, .5), ("k37_flu", 14.0, .5)], "tense"),
  ("A seventeen-city study linked early, multiple measures to first peaks about half as high. Over sixteen weeks the two cities' totals were closer: seven hundred nineteen versus three hundred forty-seven.", [("card_s37_719", 0.0, .5), ("k37_flu", 28.0, .5)], "drive"),
  ("St. Louis death rates climbed again once measures were lifted.", [("k37_flu", 37.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="9 HELICOPTERS SHOT UP IN 3 MONTHS<br>[1ST CAV MEDEVAC PLATOON, DEC 1965]",
      broll=[("k37_med", 0.0, .5), ("k37_med", 9.0, .5), ("k37_med", 18.0, .5), ("k37_med", 27.0, .5)],
      title="Medevac, 1965: 9 Helicopters Shot Up in 3 Months #shorts", label=LAB3,
      lines=[
  ("December eighteenth, nineteen sixty-five. A First Cavalry Medevac helicopter lands for two wounded soldiers, unescorted and unarmed.", [("k37_med", 0.0, .5)], "punch"),
  ("An enemy soldier opens fire. A bullet comes through the open door. The copilot, Warrant Officer George Rice, dies within the hour, the first Medical Service Corps aviation warrant officer killed in action, the Army history says.", [("pg_s37_rice", 0.0, .5), ("k37_med", 9.0, .5)], "tense"),
  ("The platoon's commander, Major Carl Bobay, wrote that within three months two pilots had been killed and nine helicopters shot up. We are not proud of these statistics.", [("pg_s37_bobay", 0.0, .5), ("k37_med", 18.0, .5)], "tense"),
  ("What the next eight months may hold, he wrote, was too much to even consider.", [("k37_med", 27.0, .5)], "slow"),
 ]),
 dict(id="s4", credit=CRED4, hook="72,622 DUSTINGS IN ONE DAY<br>[SOPER'S TEAM, NAPLES, 1944]",
      broll=[("k26_naples", 540.0, .5), ("k26_naples", 600.0, .5), ("k26_naples", 330.0, .5), ("k26_naples", 620.0, .5), ("k26_naples", 580.0, .5)],
      title="Soper's Typhus Teams: 72,622 Dustings in a Day #shorts", label=LAB4,
      lines=[
  ("Naples, January tenth, nineteen forty-four. In one day, typhus teams make seventy-two thousand, six hundred twenty-two dustings: powder meant to kill body lice, pumped up a sleeve and down a collar, clothes on.", [("card_s37_72622", 0.0, .5), ("k26_naples", 540.0, .5)], "punch"),
  ("Twenty-six days earlier, the first day's count was seven hundred.", [("card_s37_700", 0.0, .5), ("k26_naples", 600.0, .5)], "tense"),
  ("Fred Soper, whose Rockefeller Foundation team ran the service, had himself spent six weeks in hospital with typhus.", [("card_s37_soper", 0.0, .5), ("k26_naples", 330.0, .5)], "tense"),
  ("By the end of May, more than three million dustings in and around Naples. For one district, the authors wrote that one cannot prove dusting was wholly responsible, only an important factor.", [("card_s37_3m", 0.0, .5), ("k26_naples", 620.0, .5)], "slow"),
  ("Full story on the channel.", [("k26_naples", 580.0, .5)], "slow"),
 ]),
]
META = {
 "s1": dict(at="2026-12-26T15:00:00Z", tags=["bruce crandall","ia drang","medal of honor","vietnam war","1st cavalry division","medevac","medical history"],
   desc="On 14 November 1965, at Landing Zone X-Ray in the Ia Drang Valley, Major Bruce Crandall of the 1st Cavalry Division flew an unarmed helicopter into a landing zone under fire. His Medal of Honor citation says medical evacuation was not his mission: he saw the battalion needed ammunition, sought volunteers and led two aircraft in, completing a total of 22 flights that day, most under intense enemy fire. The Army credits him and Maj. Ed Freeman with evacuating about 70 wounded soldiers. Crandall received the Medal of Honor in 2007.\nSources: Congressional Medal of Honor Society, Bruce P. Crandall citation; U.S. Army, army.mil Medal of Honor page (Lt. Col. Bruce P. Crandall). Footage: U.S. Army 'Big Picture: The New First Team' (NARA), public domain (illustrative, not Ia Drang).\n#medicine #medicalhistory #shorts"),
 "s2": dict(at="2026-12-26T23:00:00Z", tags=["1918 influenza","philadelphia","st louis","pandemic history","public health history","medical history"],
   desc="In autumn 1918 Philadelphia had a peak weekly estimated excess pneumonia and influenza death rate of 257 per 100,000 people; St. Louis, 31 (its peak while measures were in place; the authors note death rates climbed after the measures were lifted in mid-November). Philadelphia authorities downplayed early cases and allowed a parade on 28 September; schools and gatherings closed on 3 October. St. Louis acted on 7 October, two days after its first cases. A study of 17 U.S. cities associated early, multiple measures with first peak death rates about 50% lower (an association, not proof). Over the whole study period (8 September-28 December) the two cities' cumulative excess death rates were closer, 719 vs 347 per 100,000. The excess is estimated against a 1913-1917 baseline.\nSource: Hatchett RJ, Mecher CE, Lipsitch M. Public health interventions and epidemic intensity during the 1918 influenza pandemic. PNAS 2007 (PMC1849867). Footage: Hearst-Pathe News via Library of Congress, Fourth Liberty Loan parade, New York, 1918, public domain (illustrative, not Philadelphia).\n#medicine #medicalhistory #shorts"),
 "s3": dict(at="2026-12-27T15:00:00Z", tags=["dust off","medevac","vietnam war","1st cavalry division","army aviation","medical history"],
   desc="The Army's history of Dust Off records that on 18 December 1965 a Medevac helicopter of the 1st Cavalry Division's air ambulance platoon, unescorted and unarmed, was hit by an enemy soldier's fire as it landed for two wounded men (a bullet came through the open cargo door); the copilot, WO1 George W. Rice, died within the hour, the first Medical Service Corps aviation warrant officer killed in action. The platoon commander, Maj. Carl J. Bobay, wrote that within three months of operations in Vietnam two pilots had been killed and nine helicopters shot up (his platoon's first months, not the whole Army).\nSource: Dorland and Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam, U.S. Army Center of Military History (1982), p.49. Footage: U.S. Army and DoD films, Vietnam era (NARA), public domain (illustrative, not the 18 December mission).\n#medicine #medicalhistory #shorts"),
 "s4": dict(at="2026-12-27T23:00:00Z", long_run="keptalive-026-long", tags=["naples","typhus","fred soper","world war 2","rockefeller foundation","louse powder","medical history"],
   desc="Naples, 10 January 1944: the Rockefeller Foundation typhus team of Fred Soper, which ran the city's dusting service, recorded 72,622 dustings in one day, 26 days after a first day of 700; by the end of May more than 3 million in and around Naples. A dusting is an application of powder, not a person. NLM says Soper himself spent six weeks in hospital with typhus while later powder trials went on without him. For one district, Fuorigrotta, the authors wrote that one cannot prove dusting was wholly responsible for the end of the outbreak, only that it was an important contributing factor. Full story on the channel.\nSources: Soper, Davis, Markham, Riehl, Typhus fever in Italy 1943-1945 and its control with louse powder, Am. J. Hygiene 1947 (NLM Soper Papers); NLM Profiles in Science, Typhus Fever and Malaria in the Mediterranean. Footage: U.S. Navy film, Naples harbour, Oct 1943, public domain (illustrative, not the epidemic or the dusting).\n#medicine #medicalhistory #shorts"),
}
DISPLAY = [("seventy-two thousand, six hundred twenty-two","72,622"),("two hundred fifty-seven","257"),("seven hundred nineteen","719"),("three hundred forty-seven","347"),("nineteen eighteen","1918"),("nineteen sixty-five","1965"),("nineteen forty-four","1944"),("nineteen forty-three","1943"),("two thousand seven","2007"),("Twenty-two","22"),("thirty-one","31"),("seven hundred","700"),("seventeen","17")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k37_ia", "k37_flu", "k37_med", "k26_naples"]
