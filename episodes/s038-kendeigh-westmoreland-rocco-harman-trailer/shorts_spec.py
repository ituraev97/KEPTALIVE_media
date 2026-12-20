# KEPT ALIVE · s038 Shorts (DRAFT, scripts only, NOT voiced, NOT built; INDEPENDENT FACT-CHECK PENDING). Slots (UTC):
# s1 Mon 2026-12-28 15:00Z (10:00 ET) FOOTAGE-LED     Ens. Jane Kendeigh, first Navy flight nurse on Iwo Jima, 6 Mar 1945 (Navy NHHC 'Battlefield Lifeline'; Pacific War Museum blog)
# s2 Mon 2026-12-28 23:00Z (18:00 ET) NUMBER-CARD-LED Westmoreland, March 1967: 120 air ambulances needed, 64 on hand (Army CMH 'Dust Off', pp.55-56)
# s3 Tue 2026-12-29 15:00Z (10:00 ET) PAGE-SCAN-LED   Louis Rocco, Medevac crash 24 May 1970 (CMOHS citation + Army CMH 'Dust Off', pp.102-106)
# s4 Tue 2026-12-29 23:00Z (18:00 ET) TRAILER (map/timeline-led) for long EP 27 (Harman, first helicopter rescue, Burma, April 1944); wording ONLY from episodes/027-*/episode.py as fixed by factcheck_independent.md
# ALL footage ILLUSTRATIVE and labelled. Details, windows, licences: sources.md. make_clips.py = plan + downloads (composites NOT run).
CRED1 = "{\\fs22}Sources: U.S. Navy (NHHC) 'Battlefield Lifeline'; Nat'l Museum of the Pacific War\\NFilm: U.S. Navy, Iwo Jima 1945 · public domain"
CRED2 = "Book: U.S. Army CMH, Dust Off (1982), pp.55-56\\NFilm: U.S. Army, 1st Cavalry, May 1967 (NARA) · public domain"
CRED3 = "CMOHS citation; Book: U.S. Army CMH, Dust Off (1982), pp.102-106\\NFilm: U.S. Army, May 1970 (NARA) · public domain"
CRED4 = "Sources: USAF AFLCMC history office; U.S. Army CMH; Defense Media Network\\NFilms: U.S. Army / Ford-NARA · public domain"
LAB1 = "NAVY NHHC 'BATTLEFIELD LIFELINE' · PACIFIC WAR MUSEUM\\NNAVY FILM · IWO JIMA, MARCH 1945 · ILLUSTRATIVE · NOT KENDEIGH'S FLIGHT"
LAB2 = "ARMY CMH BOOK 'DUST OFF' (1982) · PP.55-56\\NARMY FILM · 1ST CAVALRY, MAY 1967 · ILLUSTRATIVE · NOT AN AIR AMBULANCE COUNT"
LAB3 = "CMOHS CITATION · ARMY CMH BOOK 'DUST OFF' · PP.104-106 (PAGE IMAGES)\\NARMY FILM · 101ST AIRBORNE, CAMBODIA, MAY 1970 · ILLUSTRATIVE · NOT 24 MAY"
LAB4 = "USAF HISTORY OFFICE · ARMY CMH · DEFENSE MEDIA NETWORK\\N{\\fscx92}SIKORSKY DEMO ~1941-43 · ARMY FILM BURMA 1944 · ILLUSTRATIVE · NOT HARMAN, NOT THE YR-4B"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="22 YEARS OLD, LANDING ON IWO JIMA<br>[ENS. JANE KENDEIGH · 6 MARCH 1945]",
      broll=[("k38_kend", 0.0, .5), ("k38_kend", 7.73, .5), ("k38_kend", 24.0, .5), ("k38_kend", 26.0, .5)],
      title="Navy Nurse Jane Kendeigh, 22, Landed on Iwo Jima #shorts", label=LAB1,
      lines=[
  ("Twenty-two years old, Ensign Jane Kendeigh lands on Iwo Jima, March sixth, nineteen forty-five: the first Navy flight nurse sent to a Pacific battlefield.", [("card_s38_kend", 0.0, .5), ("k38_kend", 2.87, .5)], "punch"),
  ("The wounded Marines she tends are the first of some two thousand, three hundred ninety-three evacuated by Navy aircraft in fifteen days.", [("card_s38_2393", 0.0, .5), ("k38_kend", 12.0, .5)], "tense"),
  ("Asked how the men reacted to a woman there, she said: the same as other places. They whistled.", [("k38_kend", 15.47, .5)], "drive"),
  ("She is also the first Navy nurse to land at Okinawa. In that campaign, Navy, Marine and Army aircraft evacuate sixteen thousand, five hundred ninety-nine casualties.", [("card_s38_16599", 0.0, .5), ("k38_kend", 27.4, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="{\\fs83}WESTMORELAND: 120 NEEDED, 64 ON HAND<br>{\\fs88}[VIETNAM AIR AMBULANCES, MARCH 1967]",
      broll=[("k38_wm", 0.0, .5), ("k38_wm", 20.0, .5), ("k38_wm", 16.0, .5), ("k38_wm", 24.0, .5)],
      title="Westmoreland Needed 120 Air Ambulances. Had 64 #shorts", label=LAB2,
      lines=[
  ("March nineteen sixty-seven. General Westmoreland tells the Army's Pacific command Vietnam needs one hundred twenty air ambulances. It has sixty-four.", [("card_s38_120", 0.0, .5), ("k38_wm", 2.47, .5)], "punch"),
  ("Even if the forty-nine more he is entitled to arrive, he will still be seven short.", [("card_s38_7short", 0.0, .5), ("k38_wm", 6.9, .5)], "tense"),
  ("So the Army improvises: more non-medical helicopters for the air ambulance companies, basic medical training for assault crews, and a corpsman aboard some assault aircraft.", [("k38_wm", 10.0, .5)], "drive"),
  ("In nineteen sixty-seven, one new air ambulance company, the Forty-fifth, deploys without the pilots for an entire flight platoon.", [("card_s38_45th", 0.0, .5), ("k38_wm", 22.23, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="BROKEN HIP. HE SAVED 3 CREWMEN<br>{\\fs80}[LOUIS ROCCO · MEDEVAC CRASH, 24 MAY 1970]",
      broll=[("k38_rocco", 0.0, .5), ("k38_rocco", 21.0, .5), ("k38_rocco", 16.0, .5), ("k38_rocco", 24.0, .5)],
      title="Broken Hip, He Saved 3 Medevac Crewmen: Rocco #shorts", label=LAB3,
      lines=[
  ("Louis Rocco, an Army medical adviser, rides a Medevac helicopter near the Cambodian border, May twenty-fourth, nineteen seventy. It crash-lands under fire. His wrist and hip are broken.", [("pg_s38_p104", 0.0, .5), ("k38_rocco", 3.37, .5)], "punch"),
  ("He goes back for the crew, carrying each unconscious man about twenty meters to friendly lines, his citation says.", [("card_s38_20m", 0.0, .5), ("k38_rocco", 8.73, .5)], "tense"),
  ("It credits him with saving three comrades.", [("k38_rocco", 13.0, .5)], "drive"),
  ("Three more Medevac helicopters are hit trying to reach them. The rescue comes the next morning.", [("pg_s38_p105", 0.0, .5), ("k38_rocco", 15.7, .5)], "tense"),
  ("Nine pilots and crewmen of the rescue received Silver Stars. Rocco received the Medal of Honor.", [("pg_s38_p106", 0.0, .5)], "slow"),
 ]),
 dict(id="s4", credit=CRED4, hook="{\\fs79}4 MEN. 4 TRIPS. A 'FIRST' HELICOPTER RESCUE<br>{\\fs68}[BURMA, APRIL 1944 · USAF HISTORY OFFICE WORDING]",
      broll=[("k38_harman", 0.0, .5), ("k38_harman", 2.77, .5), ("k38_harman", 20.0, .5), ("k38_harman", 30.0, .5)],
      title="4 Men, 4 Trips: A 'First' Helicopter Rescue, Burma #shorts", label=LAB4,
      lines=[
  ("Burma, April, nineteen forty-four. Three British soldiers and an American pilot hide behind Japanese lines. One machine can reach them, carrying one passenger at a time.", [("card_s38_map", 0.0, .5), ("k38_harman", 4.8, .5)], "punch"),
  ("No helicopter has done this in combat. Its pilot, Lieutenant Carter Harman, has a Princeton music degree.", [("k38_harman", 10.4, .5)], "tense"),
  ("That means four trips. By Harman's account, on the second, the engine overheats on a sandbar and won't restart. He spends the night there.", [("card_s38_4trips", 0.0, .5), ("k38_harman", 18.4, .5)], "drive"),
  ("Sources disagree on the dates, but the Air Force history office calls it the first helicopter combat rescue.", [("card_s38_dates", 0.0, .5), ("k38_harman", 22.9, .5)], "slow"),
  ("Full story on the channel.", [("k38_harman", 28.2, .5)], "slow"),
 ]),
]
META = {
 "s1": dict(at="2026-12-28T15:00:00Z", tags=["jane kendeigh","iwo jima","flight nurse","world war 2","navy nurse","air evacuation","medical history"],
   desc="On 6 March 1945 Ensign Jane Kendeigh, 22, landed on Iwo Jima as the first Navy flight nurse sent to a Pacific battlefield (U.S. Navy history, NHHC). The wounded Marines she tended were the first of some 2,393 evacuated from Iwo Jima by Navy aircraft over fifteen days, per NHHC (a museum blog gives 2,293 for one squadron, VRE-1; the sources differ). Asked how the men reacted to a woman in a combat zone, she said: 'The same as other places, they whistled.' She was also the first Navy nurse to land at Okinawa, where Navy, Marine Corps and Army Air Forces aircraft evacuated 16,599 casualties during the campaign.\nSources: Naval History and Heritage Command, 'Battlefield Lifeline' (history.navy.mil); National Museum of the Pacific War, 'Navy Flight Nurse Jane Kendeigh, Documenting a First' (2020). Footage: U.S. Navy film NPC-8916, Iwo Jima, March 1945 (NARA), public domain (illustrative, not Kendeigh's flight).\n#medicine #medicalhistory #shorts"),
 "s2": dict(at="2026-12-28T23:00:00Z", tags=["dust off","vietnam war","air ambulance","westmoreland","army aviation","medical history"],
   desc="The Army's history of Dust Off records that in March 1967 General William Westmoreland told U.S. Army, Pacific that his theater needed 120 air ambulances but had only 64; even with 49 more he would lack seven. Stopgaps included giving the 498th and 436th air ambulance companies more non-medical aircraft, basic medical training for assault and transport crewmen, and designating some assault aircraft to carry a medical corpsman. The new 45th Medical Company (Air Ambulance), unable to get its last twelve authorized pilots, deployed without the pilots for one entire flight platoon.\nSource: Dorland and Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam, U.S. Army Center of Military History (1982), pp.55-56. Footage: U.S. Army film, 1st Cavalry Division (Airmobile), Binh Dinh, May 1967 (NARA), public domain (illustrative, not an air ambulance count).\n#medicine #medicalhistory #shorts"),
 "s3": dict(at="2026-12-29T15:00:00Z", tags=["louis rocco","medal of honor","medevac","vietnam war","cambodia 1970","dust off","medical history"],
   desc="On 24 May 1970 Louis Rocco, a U.S. Army medical adviser, was aboard a Medevac helicopter sent for eight wounded South Vietnamese soldiers near the Cambodian border. It crash-landed under enemy fire. His Medal of Honor citation says that, with a fractured wrist and hip, he pulled the survivors from the burning wreckage and carried each unconscious man about 20 meters to the friendly perimeter, and credits him with saving three comrades. Other Medevac helicopters were hit trying to reach them; the crew was rescued the next morning. The Army history says nine pilots and crewmen of the rescue received the Silver Star.\nSources: Congressional Medal of Honor Society, Louis R. Rocco citation; Dorland and Nanney, Dust Off, U.S. Army Center of Military History (1982), pp.102-106. Footage: U.S. Army film, 101st Airborne Division in Cambodia, May 1970 (NARA), public domain (illustrative, not the 24 May events).\n#medicine #medicalhistory #shorts"),
 "s4": dict(at="2026-12-29T23:00:00Z", long_run="keptalive-027-long", tags=["carter harman","first helicopter rescue","burma 1944","air commandos","world war 2","helicopter history","medical history"],
   desc="Burma, April 1944: four men (three British soldiers and the American pilot of a downed liaison plane) hid behind Japanese lines and the one machine that could reach them carried one passenger at a time. Lt. Carter Harman flew a Sikorsky YR-4B helicopter; by his own account the engine overheated on a sandbar and he spent a night there. Sources disagree on dates (23, 25, 26-27 April) and on details; the U.S. Air Force history office calls it the first helicopter combat rescue. Full story on the channel.\nSources: USAF AFLCMC history office, 'This Week in AFLCMC History, April 22-28, 2024'; Dorland and Nanney, Dust Off (U.S. Army CMH, 1982); Defense Media Network, 'The First Helicopter Rescue'. Footage: Sikorsky helicopter demonstration at Greenfield Village (NARA/Ford, about 1941-43) and Army film 'Parachute Use, Burma, 6 June 1944' (NARA), public domain (illustrative, not Harman, not the rescue).\n#medicine #medicalhistory #shorts"),
}
DISPLAY = [("two thousand, three hundred ninety-three","2,393"),("sixteen thousand, five hundred ninety-nine","16,599"),("nineteen forty-five","1945"),("nineteen sixty-seven","1967"),("nineteen seventy","1970"),("nineteen forty-four","1944"),("one hundred twenty","120"),("sixty-four","64"),("forty-nine","49"),("Twenty-two","22")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k38_kend", "k38_wm", "k38_rocco", "k38_harman"]
