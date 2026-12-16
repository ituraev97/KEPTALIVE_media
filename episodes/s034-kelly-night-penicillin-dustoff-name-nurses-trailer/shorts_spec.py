# KEPT ALIVE · s034 Shorts (DRAFT, scripts only, NOT voiced, NOT built). Slots ET: s1 Sun 2026-12-20 10:00 (15:00Z, FOOTAGE-LED: Maj. Charles Kelly's 720 km night circuit + ice cream, Dust Off pp.35-36);
# s2 Sun 12-20 18:00 (23:00Z, NUMBER-CARD-led: Oxford 1941 penicillin, 2,000 L + urine 'P patrol', Museum of the History of Science, Oxford);
# s3 Mon 12-21 10:00 (15:00Z, PAGE-SCAN-led: 'Dust Off' call sign origin + 197 in one day, Dust Off pp.25, 29, 30);
# s4 Mon 12-21 18:00 (23:00Z, TRAILER for long EP 23 nurses of Bataan/Corregidor/Santo Tomas/Los Banos; TIMELINE-led; facts only from episodes/023-nurses-bataan-santo-tomas/sources.md rows 1,2,6,8,25,27).
# ALL footage ILLUSTRATIVE and labelled. Details + quotes + page leaf numbers: sources.md.  make_clips.py (not run) builds cards/pages/composites.
CRED1 = "Book: U.S. Army CMH, Dust Off (1982), pp.34-36 · Films: U.S. Army 1960s · public domain"
CRED2 = "Source: Museum of the History of Science, Oxford · Film: U.S. Army, England 1944 · public domain"
CRED3 = "Book: U.S. Army CMH, Dust Off (1982), pp.25, 29-30 · Film: U.S. Army 1967 · public domain"
CRED4 = "Sources: National WWII Museum; Army Nurse Corps history; Navy NHHC · Films: U.S. Army 1945 · NOT THESE EVENTS"
LAB1 = "ARMY CMH BOOK 'DUST OFF' (1982) · PP.35-36\\NARMY 'BIG PICTURE' FILM, 1960s · ILLUSTRATIVE · NOT KELLY, NOT 1964"
LAB2 = "OXFORD MUSEUM OF THE HISTORY OF SCIENCE · 'BACK FROM THE DEAD'\\NARMY FILM, ENGLAND 1944 · ILLUSTRATIVE · NOT OXFORD, NOT 1941"
LAB3 = "ARMY CMH BOOK 'DUST OFF' (1982) · PP.25, 29-30 (PAGE IMAGES)\\NARMY FILM, 1967 · ILLUSTRATIVE · NOT THE 57TH, NOT 1963"
LAB4 = "NATIONAL WWII MUSEUM · ARMY NURSE CORPS HISTORY · NAVY NHHC\\NARMY FILMS, MANILA FEB 1945 · ILLUSTRATIVE · NOT THE NURSES"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="720 KM, NEARLY EVERY NIGHT<br>[MAJOR KELLY, 1964]",
      broll=[("k34_kel", 0.0, .5), ("k34_kel", 8.0, .5), ("k34_kel", 16.0, .5), ("k34_kel", 24.0, .5), ("k34_kel", 32.0, .5)],
      title="720 km, Most Nights: Dust Off Major Kelly, 1964 #shorts", label=LAB1,
      lines=[
  ("Seven hundred twenty kilometers: Major Charles Kelly's night circuit, flown almost every night in nineteen sixty-four.", [("card_s34_720", 0.0, .5)], "punch"),
  ("Many nights, his crew carried ten to fifteen patients who otherwise would have waited until daylight.", [("k34_kel", 0.0, .5)], "tense"),
  ("In March, seventy-four hours of that flying evacuated nearly a fourth of the month's evacuees, the Army history says.", [("k34_kel", 8.0, .5)], "drive"),
  ("A round hit his fuel drain valve. The tower asked if he needed anything else. Yes, Kelly said: bring me some ice cream.", [("k34_kel", 16.0, .5)], "tense"),
  ("The engine quit just after landing, tanks empty. The base commander handed him a quart.", [("k34_kel", 24.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="2,000 LITERS, 1 CASE<br>[OXFORD, 1941]",
      broll=[("k34_pen", 0.0, .5), ("k34_pen", 8.0, .5), ("k34_pen", 16.0, .5), ("k34_pen", 24.0, .5), ("k34_pen", 32.0, .5)],
      title="Penicillin, 1941: Oxford Recycled It From Urine #shorts", label=LAB2,
      lines=[
  ("Penicillin was so precious in Oxford in nineteen forty-one that patients' urine went back to the lab by bicycle.", [("k34_pen2", 35.0, .5)], "punch"),
  ("Lady Florey was often the courier. Leftover penicillin was extracted, to be injected again.", [("k34_pen2", 21.0, .5), ("k34_pen2", 28.0, .5)], "tense"),
  ("Why? Two thousand liters of culture fluid, Oxford's history of science museum says, were needed to make enough penicillin for one case of sepsis.", [("card_s34_2000", 0.0, .5), ("k34_pen2", 14.0, .5)], "drive"),
  ("One early specimen, dated June twenty-fifth, nineteen forty-one, was recovered from patients' urine.", [("k34_pen", 24.0, .5)], "tense"),
  ("Wartime Britain could not make it on the scale needed, so Florey and Heatley moved production across the Atlantic that year.", [("k34_pen2", 7.0, .5), ("k34_pen", 3.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="12 + 14 BY JUNE 1962<br>[197 IN ONE DAY, 1963]",
      broll=[("k34_name", 0.0, .5), ("k34_name", 8.0, .5), ("k34_name", 16.0, .5), ("k34_name", 24.0, .5), ("k34_name", 32.0, .5)],
      title="Dust Off Began as an Unused Call Word. Then 197 in a Day #shorts", label=LAB3,
      lines=[
  ("Dust Off began as an unused word on a call-word list from a Navy office.", [("pg_s34_p30", 0.0, .5), ("k34_name", 0.0, .5)], "punch"),
  ("For a year, the Army's first air ambulance detachment in Vietnam had no call sign, just Army and a tail number. Army twelve-three-four-five.", [("pg_s34_p29", 0.0, .5), ("k34_name", 16.0, .5)], "tense"),
  ("In nineteen sixty-three, Major Lloyd Spencer picked Dust Off from the unused call words.", [("k34_name", 8.0, .5)], "drive"),
  ("By the end of June nineteen sixty-two, the unit had evacuated only twelve American and fourteen South Vietnamese personnel.", [("pg_s34_p25", 0.0, .5), ("k34_name", 24.0, .5)], "tense"),
  ("On September tenth, nineteen sixty-three, it evacuated one hundred ninety-seven Vietnamese from the Delta in one day.", [("card_s34_197", 0.0, .5), ("k34_name", 32.0, .5)], "slow"),
 ]),
 dict(id="s4", credit=CRED4, hook="77 NURSES CAPTURED<br>[ALL 77 SURVIVED]",
      broll=[("k34_nur", 0.0, .5), ("k34_nur", 8.0, .5), ("k34_nur", 16.0, .5), ("k34_nur", 24.0, .5), ("k34_nur", 32.0, .5)],
      title="77 Nurses Were Captured in the Philippines. All Survived #shorts", label=LAB4,
      lines=[
  ("The National WWII Museum says all seventy-seven American military nurses taken prisoner in the Philippines survived.", [("card_s34_77", 0.0, .5)], "punch"),
  ("April twenty-ninth, nineteen forty-two: two PBY planes leave Corregidor, carrying twenty nurses between them.", [("tl_s34_pby", 0.0, .5)], "tense"),
  ("One reaches Australia. The other is damaged landing on a Mindanao lake, and everyone aboard is captured.", [("k34_nur", 8.0, .5)], "drive"),
  ("February twenty-third, nineteen forty-five, Los Baños camp. Paratroopers drop. Navy nurse Margaret Nash runs to one and asks: Do you have any food?", [("tl_s34_lb", 0.0, .5)], "tense"),
  ("She had been in Japanese custody since early nineteen forty-two. Full story on the channel.", [("k34_nur", 24.0, .5)], "slow"),
 ]),
]
META = {
 "s1": dict(at="2026-12-20T15:00:00Z", tags=["dust off","charles kelly","vietnam war","medevac","air ambulance","army medical history"],
   desc="Major Charles Kelly, commander of the Army's 57th Medical Detachment (the Dust Off helicopter ambulances), flew a 720-kilometer night circuit from Soc Trang in the Mekong Delta in 1964, almost every night, stopping at outposts to check for casualties; many nights his crew carried ten to fifteen patients who otherwise would have waited until daylight. In March, 74 hours of this night flying evacuated nearly one-fourth of that month's evacuees (the history's own March totals differ between pages, so no total is given here). On one mission a round hit the main fuel drain valve; Kelly flew out, radioed the tower for priority, and when asked if he needed anything else said: 'Yes, bring me some ice cream.' The engine quit just after he landed; the base commander handed him a quart of ice cream. Source: Dorland and Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam (U.S. Army Center of Military History, 1982, public domain), pp.35-36. Footage: U.S. Army 'The Big Picture: U.S. Army Advisor in Vietnam' (NARA 111-TV-605, Internet Archive) - illustrative, NOT Kelly, NOT 1964."),
 "s2": dict(at="2026-12-20T23:00:00Z", long_run="keptalive-021-long", tags=["penicillin","florey","oxford","world war 2","antibiotics","medical history"],
   desc="In Oxford in 1941 penicillin was so precious that patients' urine was collected in hospital and carried back to the laboratory by bicycle, Lady Florey often being the courier for this so-called 'P patrol'; any remaining penicillin was extracted so it could be injected into the patient again, says the Museum of the History of Science, Oxford. The museum also says it was necessary to produce 2,000 litres of culture fluid to obtain enough penicillin to treat a single case of sepsis, that an early specimen dated 25 June 1941 was recovered from patients' urine, and that wartime Britain could not produce penicillin on the industrial scale required, so Howard Florey and Norman Heatley moved production across the Atlantic in 1941. History only, not medical advice. Source: Museum of the History of Science, University of Oxford, 'Back from the Dead' exhibition pages (penicillin culture and specimen; consumption, inv. nos 23034, 14439). Footage: U.S. Army film 111-ADC-2684, 55th General Hospital, England, October 1944 (NARA, Internet Archive) - illustrative, NOT Oxford, NOT 1941."),
 "s3": dict(at="2026-12-21T15:00:00Z", long_run="keptalive-020-long", tags=["dust off","vietnam war","57th medical detachment","medevac","army aviation","military history"],
   desc="For a year the Army's first helicopter ambulance unit in Vietnam, the 57th Medical Detachment, had no tactical call sign, simply 'Army' and the aircraft's tail number. In 1963 Major Lloyd Spencer visited the Navy office that controlled all call words in South Vietnam and chose 'Dust Off' from a list of unused ones. By the end of June 1962 the detachment had evacuated only twelve American and fourteen ARVN personnel; on 10 September 1963 it evacuated 197 Vietnamese from the Delta in one day, with Vietnamese jammed into the cabin and standing on the skids. Source: Dorland and Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam (U.S. Army Center of Military History, 1982, public domain), pp.25, 29-30. Footage: U.S. Army film LC-51874 (11th Armored Cavalry Regiment, 1967, NARA, Internet Archive) - illustrative, NOT the 57th, NOT 1963. Full story on the channel."),
 "s4": dict(at="2026-12-21T23:00:00Z", long_run="keptalive-023-long", tags=["army nurses","navy nurses","bataan","corregidor","los banos","world war 2 prisoners"],
   desc="The National WWII Museum counts 77 American military nurses taken prisoner in the Philippines (Army and Navy together) and says all 77 survived. On 29 April 1942 two PBY planes left Corregidor carrying 20 nurses between them; one reached Australia, the other was damaged landing and all aboard were captured (Army Nurse Corps history; Parameters, 1992). On 23 February 1945 American paratroopers descended on the Los Banos camp on Luzon, and Navy nurse Margaret Nash, who had been in Japanese custody since early 1942, ran to one and asked, 'Do you have any food?' (Naval History and Heritage Command). Full story on the channel. Sources: National WWII Museum, 'Nurse POWs: Angels of Bataan and Corregidor'; U.S. Army CMH, The Army Nurse Corps (1993); Manning, Parameters 22(1), 1992; NHHC, 'Navy Nurses Behind Enemy Lines in the Philippines'. Footage: U.S. Army films 111-ADC-2176 and 111-ADC-3334 (Manila, February 1945, NARA, Internet Archive) - illustrative, NOT the nurses, NOT Los Banos."),
}
DISPLAY = [("seven hundred twenty","720"),("four hundred fifty","450"),("seventy-four","74"),("Two thousand","2,000"),("one hundred ninety-seven","197"),("seventy-seven","77"),("twelve-three-four-five","12345"),("nineteen sixty-four","1964"),("nineteen sixty-three","1963"),("nineteen sixty-two","1962"),("nineteen forty-one","1941"),("nineteen forty-two","1942"),("nineteen forty-five","1945"),("June twenty-fifth","June 25"),("April twenty-ninth","April 29"),("February twenty-third","February 23"),("September tenth","September 10"),("ten to fifteen","10 to 15"),("ten nurses","10 nurses"),("twelve American","12 American"),("fourteen South","14 South")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k34_kel", "k34_pen", "k34_pen2", "k34_name", "k34_nur"]
