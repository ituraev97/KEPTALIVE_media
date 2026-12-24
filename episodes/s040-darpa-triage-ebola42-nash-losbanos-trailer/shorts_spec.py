# KEPT ALIVE · s040 Shorts (Phase A 2026-12-24; independent fact-check NOT yet done; voice NOT ordered). Slots (UTC; ET = -5):
# s1 Fri 2027-01-01 15:00Z (10:00 ET) FOOTAGE-LED   DARPA Triage Challenge Finals, Disaster City TX, 13 Nov 2026 (DARPA news 16 Nov 2026; DARPA events page; DVIDS 1033869)
# s2 Fri 2027-01-01 23:00Z (18:00 ET) NUMBER-CARD / TIMELINE-LED  Ebola: why 42 days (WHO benchmark; Kenya countdown from 12 Nov 2026; Standard Media 14 Dec, Al Jazeera/AP 11 Nov)
# s3 Sat 2027-01-02 15:00Z (10:00 ET) FOOTAGE-LED (WWII film)  Navy nurse Margaret Nash, Los Banos 23 Feb 1945 (wording from EP 23 lines 0-1, already independently fact-checked)
# s4 Sat 2027-01-02 23:00Z (18:00 ET) TRAILER for long EP 29 (publish Sat 2027-01-02 13:00 ET = 18:00Z)  -> PLACEHOLDER, orchestrator fills from episodes/029-*/episode.py
# Footage ILLUSTRATIVE and labelled (see LAB*). Windows + licences: sources.md + make_clips.py (composites NOT run until verified).
CRED1 = "Sources: DARPA (news 16 Nov 2026; Triage Challenge pages); DVIDS\\NVideo: DARPA / DVIDS B-roll, Nov 2026 · public domain"
CRED2 = "Sources: WHO; CDC; Kenya Ministry of Health (23 Dec 2026); Standard Media; AP\\NFilms: U.S. military, 2014-15 (DVIDS) · public domain"
CRED3 = "Source: U.S. Navy NHHC, 'Rescue - 23 February 1945'; National WWII Museum\\NFilm: U.S. Army Air Forces, 1945 (NARA) · public domain"
CRED4 = "Sources: Medal of Honor citation; Dictionary of Virginia Biography\\NFilm: U.S. Marine Corps, Okinawa 1945 (NARA) · public domain"
LAB1 = "DARPA TRIAGE CHALLENGE FINALS · NOV 2026 · DVIDS B-ROLL\\NSIMULATED CASUALTIES · COMPETITION, NOT A REAL DISASTER"
LAB2 = "WHO · CDC · KENYA MINISTRY OF HEALTH (VIA MEDIA)\\NU.S. MILITARY FILMS 2014-15 · ILLUSTRATIVE · NOT KENYA, NOT 2026"
LAB3 = "U.S. NAVY NHHC · NATIONAL WWII MUSEUM\\NARMY AIR FORCES FILM · LOS BANOS 1945 · NOT THE DROP · NO NASH"
LAB4 = "MEDAL OF HONOR CITATION · VIRGINIA BIOGRAPHY · EP 29\\NUSMC FILM · OKINAWA 1945 · ILLUSTRATIVE · NOT DOSS OR THE CLIFF"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="{\\fs78}ROBOTS vs. A SIMULATED TORNADO<br>{\\fs72}[DARPA FINALS · TEXAS · NOV 2026]",
      broll=[("k40_darpa", 11.6, .5), ("k40_darpa", 72.0, .5)],
      title="DARPA's Robots Triaged a Simulated Tornado: $1.5M #shorts", label=LAB1,
      lines=[
  ("November thirteenth, twenty twenty-six, Disaster City, Texas. DARPA's Triage Challenge Finals end after scenarios like a simulated tornado hitting an open-air market, with smoke, darkness and obstacle lanes.", [("k40_darpa", 0.0, .5)], "punch"),
  ("The Systems teams field robots and drones. Their job: find the simulated casualties, assess them, evaluate trauma, and capture vital signs. DARPA describes four gates, each scored separately.", [("card_s40_4gates", 0.0, .5), ("k40_darpa", 11.8, .5)], "tense"),
  ("The team RoboScout wins the systems competition: one point five million dollars. The goal is faster, more accurate triage when medical resources are limited.", [("card_s40_15m", 0.0, .5), ("k40_darpa", 72.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="{\\fs78}42 DAYS = TWICE THE LONGEST INCUBATION<br>{\\fs72}[HOW AN EBOLA OUTBREAK IS ENDED]",
      broll=[("k40_ebola", 0.0, .5), ("k40_ebola", 9.0, .5), ("k40_ebola", 21.0, .5), ("k40_ebola", 32.0, .5)],
      title="Why Ebola Outbreaks End After 42 Days, Not 21 #shorts", label=LAB2,
      lines=[
  ("Forty-two days. After Kenya's last Ebola patient left hospital on November eleventh, the health ministry began counting. Day one was November twelfth.", [("card_s40_42", 0.0, .5), ("k40_ebola", 0.0, .5)], "punch"),
  ("Why forty-two? Ebola's incubation period runs from two to twenty-one days. The World Health Organization's benchmark is twice the longest: forty-two days with no new confirmed or probable case.", [("k40_ebola", 6.9, .5)], "tense"),
  ("Kenya counted nine confirmed infections, two deaths, and one hundred thirty-five contacts, each watched for twenty-one days.", [("card_s40_135", 0.0, .5), ("k40_ebola", 18.3, .5)], "drive"),
  ("Day forty-two fell on December twenty-third. Kenya declared the outbreak over, with enhanced surveillance for ninety more days.", [("k40_ebola", 23.6, .5)], "slow"),
 ]),
 dict(id="s3", credit=CRED3, hook="{\\fs72}SHE LAY ON THE SAND OVER A 3-DAY-OLD BABY<br>{\\fs70}[NAVY NURSE MARGARET NASH · 1945]",
      broll=[("k40_nash", 0.0, .5), ("k40_nash", 9.0, .5), ("k40_nash", 21.0, .5), ("k40_nash", 32.0, .5)],
      title="Navy Nurse Margaret Nash Shielded a 3-Day-Old Baby #shorts", label=LAB3,
      lines=[
  ("February twenty-third, nineteen forty-five. Los Baños, a prison camp deep behind Japanese lines in the Philippines. American paratroopers drop on the camp around seven in the morning.", [("k40_nash", 0.0, .5)], "punch"),
  ("Navy nurse Margaret Nash runs to a paratrooper and asks one question: do you have any food? Her chief nurse tells two nurses, protect the babies with all your life.", [("k40_nash", 9.9, .5)], "tense"),
  ("On a beach two miles away, Japanese gunners open fire. Nash lies down on the sand over the baby in her care, a girl just three days old.", [("card_s40_nash", 0.0, .5), ("k40_nash", 18.9, .5)], "drive"),
  ("The National WWII Museum counts seventy-seven American military nurses taken prisoner in the Philippines. All seventy-seven survived.", [("k40_nash", 25.0, .5)], "slow"),
 ]),
 dict(id="s4", credit=CRED4, hook="{\\fs74}A MEDIC. A CLIFF. 75 MEN?<br>{\\fs68}[DESMOND DOSS · OKINAWA 1945]",
      broll=[("k40_ok", 0.0, .5), ("k40_ok", 9.0, .5), ("k40_ok", 18.0, .5), ("k40_ok", 26.0, .5)],
      title="Did Desmond Doss Really Save 75 Men? Okinawa, 1945 #shorts", label=LAB4,
      lines=[
  ("Okinawa, nineteen forty-five. A cliff four hundred feet high. Artillery, mortar and machine-gun fire drives the soldiers back.", [("k40_ok", 0.0, .5)], "punch"),
  ("One man stays. A medic who will not carry a weapon. By the Army's account, he spends several hours lowering the wounded down the cliff, one at a time.", [("k40_ok", 8.0, .5)], "tense"),
  ("His name is Desmond Doss. Many accounts say he saved seventy-five men. The Virginia state biography says he later estimated fifty, his commander wanted a hundred, and they settled on seventy-five.", [("card_s40_doss", 0.0, .5), ("k40_ok", 16.6, .5)], "drive"),
  ("We cannot check the count. Full story on the channel.", [("k40_ok", 25.7, .5)], "slow"),
 ]),
]
META = {
 "s1": dict(at="2027-01-01T15:00:00Z", tags=["darpa triage challenge","triage","robots","mass casualty","military medicine","medical technology","disaster city"],
   desc="On 13 November 2026 the DARPA Triage Challenge concluded its Finals at Disaster City in College Station, Texas. Competitors used autonomous systems and human-machine teams in simulated catastrophic events, including a tornado hitting an open-air market, smoke, heavy darkness and complex obstacle lanes (DARPA news, 16 Nov 2026). DARPA describes four scored gates (locating casualties, swift initial assessment, detailed trauma evaluation, capturing vital signs; DARPA video description, DVIDS) plus a human-machine teaming lane in which autonomous systems and medics work together. RoboScout won the Systems competition and $1.5 million; Disruptors won the Data competition and $1 million. All casualties were simulated. Full story on the channel.\nSources: DARPA, 'DARPA Triage Challenge completes Finals event' (16 Nov 2026); DARPA Triage Challenge winners page; DVIDS video 1033869 description. Footage: DARPA B-roll via DVIDS (video 1033869, Nov 2026), U.S. government, public domain (competition with simulated casualties, not a real disaster). Independent channel, not affiliated with DoD, DARPA, CDC or NIH; appearance of U.S. government visual information does not imply endorsement. For education only. This is not medical advice. #shorts"),
 "s2": dict(at="2027-01-01T23:00:00Z", tags=["ebola","42 days","outbreak","incubation period","who","kenya","public health"],
   desc="Ebola disease can begin 2 to 21 days after exposure (WHO, CDC). WHO's benchmark for ending an outbreak is 42 days, twice the maximum incubation period, with no new confirmed or probable case after the last potential exposure. Kenya's health ministry began its 42-day countdown on 12 November 2026, the day after its last patient was discharged, and declared the outbreak over on 23 December 2026. By the ministry's count there were nine confirmed infections, two deaths and 135 contacts, each monitored for 21 days. Kenya said enhanced surveillance would continue for 90 more days (Kenya Ministry of Health, Al Jazeera). Full story on the channel.\nSources: WHO Ebola disease fact sheet; WHO Disease Outbreak News DON630; CDC Ebola; Kenya Ministry of Health, 'Kenya officially declares end of Ebola Bundibugyo outbreak' (23 Dec 2026); Al Jazeera (23 Dec 2026); Kenyans.co.ke 'WHO explains when a country can be declared Ebola-free' (18 Oct 2026); Al Jazeera/AP (11 Nov 2026); Standard Media (14 Dec 2026). Footage: U.S. military films of the 2014-15 Ebola response (DVIDS 375379, 420240), public domain, illustrative, not Kenya, not 2026. Independent channel, not affiliated with DoD, WHO, CDC or NIH; appearance of U.S. government visual information does not imply endorsement. For education only. This is not medical advice. If you have a health concern, talk to a doctor. #shorts"),
 "s3": dict(at="2027-01-02T15:00:00Z", tags=["margaret nash","los banos","navy nurses","world war 2","philippines","prisoners of war","war medicine"],
   desc="On 23 February 1945, American paratroopers dropped on the Los Baños prison camp on Luzon, deep behind Japanese lines. Navy nurse Margaret Nash, one of the Navy nurses held there, ran to a paratrooper and asked if he had any food. Her chief nurse, Lt. Cdr. Laura Cobb, told two nurses to protect the camp's babies with all their life. On the beach two miles away Japanese gunners opened fire, and Nash lay on the sand over a three-day-old girl (U.S. Navy, NHHC). The National WWII Museum counts 77 American military nurses taken prisoner in the Philippines and says all 77 survived. Full story on the channel.\nSources: U.S. Navy NHHC, 'Navy Nurses Behind Enemy Lines in the Philippines'; National WWII Museum, 'Nurse POWs: Angels of Bataan and Corregidor'. Footage: U.S. Army Air Forces film of the Los Baños rescue, 1945 (NARA, archive.org RescuePrisonersLosBanos), public domain; no footage of Nash is shown. Independent channel, not affiliated with DoD, the Navy or NIH; appearance of U.S. government visual information does not imply endorsement. For education only. This is not medical advice. #shorts"),
 "s4": dict(at="2027-01-02T23:00:00Z", long_run="TODO-029-long", tags=["desmond doss","okinawa","medal of honor","combat medic","world war 2","hacksaw ridge","war medicine"],
   desc="On Okinawa in 1945, Pfc. Desmond Doss, an Army medic who did not carry a weapon, stayed on the Maeda Escarpment as soldiers were driven back and, by the Army's account, spent several hours lowering wounded men down the cliff. Many accounts say he saved 75 men. The Medal of Honor citation uses 75 as an approximate number of casualties; the Dictionary of Virginia Biography says Doss later estimated 50, his commander wanted 100, and they settled on 75. We cannot check the count. Full story on the channel.\nSources: Medal of Honor citation (CMOHS); Leepson, Dictionary of Virginia Biography (Library of Virginia, 2015). Footage: U.S. Marine Corps film 'Okinawa Bulletin No. 2 - Final Phases' (1945, NARA 127-MH-6197B), public domain (illustrative, not Doss, not the escarpment). Independent channel, not affiliated with DoD, USDA, CDC or NIH; appearance of U.S. government visual information does not imply endorsement. For education only. This is not medical advice. #shorts"),
}
DISPLAY = [("one hundred thirty-five","135"),("seventy-seven","77"),("twenty twenty-six","2026"),("nineteen forty-five","1945"),("forty-two","42"),("twenty-one","21"),("one point five million","$1.5 million"),("twenty-third","23rd"),("ninety","90"),("thirteenth","13th"),("seventy-five","75"),("four hundred","400")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k40_darpa", "k40_ebola", "k40_nash", "k40_ok"]
