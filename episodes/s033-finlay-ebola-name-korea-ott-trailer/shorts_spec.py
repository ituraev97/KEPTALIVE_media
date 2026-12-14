# KEPT ALIVE · s033 Shorts (DRAFT, scripts only, NOT voiced). Slots ET: s1 Thu 2026-12-17 10:00 (15:00Z, NUMBER-CARD: Finlay 1881 -> Havana 1901);
# s2 Fri 12-18 10:00 (18-15:00Z, DOCUMENT-insert: how Ebola got its name, Breman et al. 2016); s3 Fri 12-18 18:00 (23:00Z, FOOTAGE-LED: Korea 11 helicopters / 17,700, Dust Off p.11, 13);
# s4 Sat 12-19 18:00 (23:00Z, TRAILER for long EP 22 flight nurses; NUMBER-CARD-led; facts only from episodes/022 fact-checked rows). ALL footage ILLUSTRATIVE and labelled. Details: sources.md
CRED1 = "Sources: PBS American Experience timeline; James Lind Library (Lechuga & Castro 2016) · Films: U.S. Navy 1944, U.S. Army 1945 · public domain"
CRED2 = "Source: Breman et al., J Infect Dis 2016 · Film: U.S. Army, Congo 1960 · public domain"
CRED3 = "Book: U.S. Army CMH, Dust Off (1982) · Films: U.S. Army Signal Corps, Korea 1951 · public domain"
CRED4 = "Sources: Air Force Medical Service; Nanney 1998; af.mil article, courtesy Air Force Museum · Films: U.S. Navy 1942-45 · public domain · NOT THESE EVENTS"
LAB1 = "PBS 'FEVER' TIMELINE · JAMES LIND LIBRARY (2016)\\NFILMS: NAVY 1944, ARMY 1945 · ILLUSTRATIVE · NOT HAVANA"
LAB2 = "BREMAN ET AL., J INFECT DIS 2016 · QUOTED TEXT\\NARMY FILM, CONGO 1960 · ILLUSTRATIVE · NOT THE OUTBREAK"
LAB3 = "ARMY CMH BOOK 'DUST OFF' (1982) · PP.11, 13\\NARMY SIGNAL CORPS FILMS, KOREA MARCH 1951 · ILLUSTRATIVE"
LAB4 = "AIR FORCE MEDICAL SERVICE · AF.MIL ARTICLE · NANNEY 1998\\NNAVY FILMS 1942-45 · ILLUSTRATIVE · NOT OTT'S FLIGHT"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="1881: MOSQUITOES CARRY YELLOW FEVER<br>[HAVANA ANSWERED: SILENCE]",
      broll=[("k33_fin", 0.0, .5), ("k33_fin", 8.0, .5), ("k33_fin", 16.0, .5), ("k33_fin", 24.0, .5), ("k33_fin", 32.0, .5)],
      title="Finlay, 1881: Mosquitoes Spread Yellow Fever. Silence #shorts", label=LAB1,
      lines=[
  ("Eighteen eighty-one. Carlos Finlay told Havana's Academy of Sciences that mosquitoes could carry yellow fever. Silence, PBS's timeline says.", [("card_s33_1881", 0.0, .5)], "punch"),
  ("Doubts followed his theory for two decades.", [("k33_fin", 0.0, .5)], "tense"),
  ("In July nineteen hundred, a U.S. Army board visited him at home in old Havana. In August, it began testing his theory.", [("k33_fin", 8.0, .5)], "drive"),
  ("One paper reports an average of four hundred sixty-two yellow fever deaths a year in Havana, eighteen ninety to nineteen hundred. January and February nineteen oh-one: twelve deaths.", [("card_s33_462", 0.0, .5)], "tense"),
  ("From September nineteen oh-one to July nineteen oh-two, PBS says, no yellow fever cases appeared in the city.", [("card_s33_zero", 0.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="EBOLA IS NAMED AFTER A RIVER<br>[60 KM FROM YAMBUKU]",
      broll=[("k33_cng", 0.0, .5), ("k33_cng", 7.0, .5), ("k33_cng", 14.0, .5), ("k33_cng", 21.0, .5), ("k33_cng", 28.0, .5)],
      title="Ebola Is Named After a River 60 km From Yambuku #shorts", label=LAB2,
      lines=[
  ("Ebola is named after a river about sixty kilometers from Yambuku, site of the nineteen seventy-six outbreak.", [("k33_cng", 0.0, .5)], "punch"),
  ("In late August, patients with a bleeding fever came to Yambuku's mission hospital, in what was then Zaire.", [("k33_cng", 7.0, .5)], "tense"),
  ("Karl Johnson, the commission's scientific director, suggested the name Ebola so the Yambuku community would not be stigmatized, he and other commission members later wrote.", [("pg_s33_name", 0.0, .5)], "drive"),
  ("The Ebola River is two hundred fifty kilometers long, outside the epidemic area.", [("k33_cng", 21.0, .5)], "tense"),
  ("Commission members accepted the name in Kinshasa. London accepted it in nineteen seventy-seven, after some debate. Yambuku stayed out of it.", [("k33_cng", 36.0, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="11 HELICOPTERS<br>[17,700 CASUALTIES, KOREA]",
      broll=[("k33_kor", 0.0, .5), ("k33_kor", 8.0, .5), ("k33_kor", 16.0, .5), ("k33_kor", 24.0, .5), ("k33_kor", 32.0, .5)],
      title="Korea: 11 Army Helicopters, 17,700 Casualties Evacuated #shorts", label=LAB3,
      lines=[
  ("Eleven aircraft. At the height of the Korean War, the Army's three operational helicopter detachments controlled only eleven.", [("k33_kor", 0.0, .5)], "punch"),
  ("By the end of the war, the Army's history says, they had evacuated about seventeen thousand seven hundred casualties.", [("k33_kor", 8.0, .5)], "tense"),
  ("The helicopters carried no radios. Pilots and ground troops used smoke signals and hand gestures.", [("k33_kor", 16.0, .5)], "drive"),
  ("Early in the war, a request went from an aid station to the division surgeon, the corps surgeon, and finally the Eighth Army Surgeon.", [("k33_kor", 24.0, .5)], "tense"),
  ("That often delayed a mission for hours, and sometimes it led to a cancellation because the casualty had already died.", [("k33_kor", 32.0, .5)], "slow"),
 ]),
 dict(id="s4", credit=CRED4, hook="NEVER FLOWN. 5 PATIENTS.<br>[11,000 MILES, 1943]",
      broll=[("k33_ott", 0.0, .5), ("k33_ott", 8.0, .5), ("k33_ott", 16.0, .5), ("k33_ott", 24.0, .5), ("k33_ott", 32.0, .5)],
      title="She Had Never Flown. 5 Patients, 11,000 Miles #shorts", label=LAB4,
      lines=[
  ("Second Lieutenant Elsie Ott had never flown. In January nineteen forty-three, she got orders to escort five seriously ill patients from Karachi to Walter Reed.", [("card_s33_ott", 0.0, .5)], "punch"),
  ("No special instructions, no medical supplies, the Air Force Medical Service says. About eleven thousand miles in less than a week.", [("k33_ott", 8.0, .5)], "tense"),
  ("By May twenty-ninth, nineteen forty-three, the Twelfth Air Force had flown fifteen thousand patients from Tunisia, Nanney's history says. One died in flight.", [("card_s33_15k", 0.0, .5)], "drive"),
  ("An Air Force article counts one million, one hundred seventy-six thousand, forty-eight patients flown in the war. Forty-six died en route.", [("card_s33_46", 0.0, .5)], "tense"),
  ("Full story on the channel.", [("k33_ott", 32.0, .5)], "slow"),
 ]),
]
META = {
 "s1": dict(at="2026-12-17T15:00:00Z", tags=["carlos finlay","yellow fever","mosquito","havana","cuba","army medical history"],
   desc="On August 14, 1881 Carlos Finlay read a paper at Havana's Academy of Sciences proposing that the mosquito could transmit yellow fever; PBS's timeline says it was met with silence, a precursor to the doubts his theory faced for the next two decades. In July 1900 a U.S. Army board visited Finlay at his home in old Havana and in August began testing his theory. One paper (James Lind Library) reports an average of 462 yellow fever deaths a year in Havana from 1890 to 1900 and 12 deaths in January and February 1901; PBS says no cases appeared in the city from September 1901 to July 1902. Sources: PBS American Experience, Fever timeline; Lechuga & Castro (2016), James Lind Library. Footage: U.S. Navy film NPC-1474 (1944), U.S. Army film 111-ADC-3999 (1945), via Internet Archive - illustrative, NOT Havana."),
 "s2": dict(at="2026-12-18T15:00:00Z", tags=["ebola","ebola 1976","yambuku","zaire","virus","outbreak history"],
   desc="Ebola virus is named after the Ebola River, which the 2016 account by members of the 1976 International Commission says is about 60 km from Yambuku and not in the area of the epidemic. During the 1976 field investigations, Karl Johnson, the Commission's scientific director, suggested the name so the Yambuku community would not be stigmatized; the name was accepted by Commission members in Kinshasa and, after some debate, at a London meeting in 1977. Source: Breman JG et al., Discovery and Description of Ebola Zaire Virus in 1976..., J Infect Dis 2016;214(suppl 3):S93-S101. Footage: U.S. Army film US Forces in Congo (1960, NARA 111-LC-44268, Internet Archive) - illustrative, NOT the outbreak."),
 "s3": dict(at="2026-12-18T23:00:00Z", tags=["korean war","helicopter","medevac","dust off","army medical history","military medicine"],
   desc="At the height of the Korean War the Army's three operational helicopter detachments controlled only eleven aircraft, yet by the end of the war they had evacuated about 17,700 casualties, the Army's history says. The helicopters carried no radios, so smoke signals and hand gestures were used; early in the war a mission request passed from an aid station to the division, corps and Eighth Army surgeons and was often delayed for hours, sometimes cancelled because the casualty had already died. Source: Dorland and Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam (U.S. Army Center of Military History, 1982, public domain), pp. 11, 13. Footage: U.S. Army Signal Corps films 111-ADC-8761 and 111-ADC-8744 (March 1951, Internet Archive) - illustrative."),
 "s4": dict(at="2026-12-19T23:00:00Z", long_run="keptalive-022-long", tags=["flight nurse","air evacuation","elsie ott","world war 2","aeromedical evacuation","army air forces"],
   desc="In January 1943 Second Lieutenant Elsie Ott, a nurse who had never flown, was ordered to escort five seriously ill patients from Karachi to Walter Reed Hospital. The Air Force Medical Service says she had no special instructions or medical supplies and moved the patients about 11,000 miles in less than a week. By May 29, 1943 the Twelfth Air Force had flown 15,000 patients out of Tunisia with one death in flight, according to Nanney (1998). An Air Force article (courtesy Air Force Museum) counts 1,176,048 patients air evacuated in WWII, of whom 46 died en route. Full story on the channel. Sources: Air Force Medical Service, Lt. Elsie Ott article; J. Nanney, Army Air Forces Medical Services in World War II (1998), p. 11; af.mil, Flight nurses revolutionize military medical care (courtesy Air Force Museum). Footage: U.S. Navy films NPC-90 (1942) and NPC-8943 (1945), Internet Archive - illustrative, NOT Ott's flight."),
}
DISPLAY = [("sixty kilometers","60 kilometers"),("two hundred fifty","250"),("seventeen thousand seven hundred","17,700"),("four hundred sixty-two","462"),("one million, one hundred seventy-six thousand, forty-eight","1,176,048"),("fifteen thousand","15,000"),("eleven thousand","11,000"),("Forty-six","46"),("eighteen eighty-one","1881"),("Eighteen eighty-one","1881"),("nineteen hundred","1900"),("eighteen ninety","1890"),("nineteen oh-one","1901"),("nineteen oh-two","1902"),("nineteen seventy-six","1976"),("nineteen seventy-seven","1977"),("nineteen forty-three","1943"),("May twenty-ninth","May 29"),("Eleven aircraft","11 aircraft"),("only eleven","only 11"),("twelve","12")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k33_fin", "k33_cng", "k33_kor", "k33_ott"]
