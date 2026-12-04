# KEPT ALIVE · s024 Shorts (Sat 2026-12-05). s1 = Larrey / "1 hour" (cut from long 015, published Fri 2026-12-04), s2 = Union ambulances (Photographic History of the Civil War, 1911).
# Pictures are public-domain scans shown as push-in clips ph_* (make_ph.py); last line of s1 = 2026 DARPA footage via DVIDS (labelled).
CRED1 = "Images: public domain · Internet Archive · DARPA finals 2026 via DVIDS"
CRED2 = "Photos: Photographic History of the Civil War (1911) · public domain"
LAB1 = "PMC11246613 · LARREY REVIEW (2024) · PAINTINGS AND 1815 BOOK, ILLUSTRATIVE\\N2026 DARPA FINALS FOOTAGE · SIMULATED CASUALTIES · DVIDS"
LAB2 = "PHOTOGRAPHIC HISTORY OF THE CIVIL WAR, 1911\\NCIVIL WAR PHOTOGRAPHS · ILLUSTRATIVE"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="24-36 HOURS TO ABOUT 1<br>[NAPOLEON'S SURGEON]", broll=[("ph_larrey_pt", 0.0, .5), ("ph_memo_fa", 0.0, .5), ("ph_memo_title", 0.0, .5), ("ph_larrey_uni", 0.0, .5), ("1029279", 104.0, .5)],
      title="Napoleon's Surgeon Said to Cut Care Delay to ~1 Hour #shorts", label=LAB1,
      lines=[
  ("In seventeen ninety-two, a French army surgeon sees wounded men left where they fell until the battle ends.", [("ph_larrey_pt", 0.0, .5)], "punch"),
  ("Dominique Jean Larrey sees care often comes twenty-four to thirty-six hours late. His fix: flying ambulances.", [("ph_memo_fa", 0.0, .5)], "tense"),
  ("Horse-drawn wagons built to move fast, taking friend and enemy alike to a field hospital about three miles behind the lines.", [("ph_memo_title", 0.0, .5)], "tense"),
  ("A medical review says that at its peak, the delay in care fell to about one hour.", [("ph_larrey_uni", 0.0, .5)], "drive"),
  ("In twenty twenty-six, robots in DARPA's Triage Challenge, in simulated disasters, took on the same problem. Full story on the channel.", [("1029279", 104.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="'A TORMENT TO SUFFERERS'<br>[2-WHEELED UNION AMBULANCE]", broll=[("ph_amb_types", 0.0, .5), ("ph_bearers", 0.0, .5), ("ph_amb57", 0.0, .5), ("ph_amb_parked", 0.0, .5), ("ph_let_staff", 0.0, .5)],
      title="2-Wheeled Union Ambulance: 'Torment to Sufferers' #shorts", label=LAB2,
      lines=[
  ("Union ambulances came in two-wheeled and four-wheeled types. A nineteen eleven book says the two-wheeled ones were soon found intolerable.", [("ph_amb_types", 0.0, .5)], "punch"),
  ("The two-wheeled ones transmitted every bump in the road by a direct jolt to the patient.", [("ph_bearers", 0.0, .5)], "tense"),
  ("A caption on a Fifty-seventh New York photo says their rocking proved a torment to sufferers.", [("ph_amb57", 0.0, .5)], "tense"),
  ("The four-wheeled Rucker, the book's caption says, was accepted late in the war. It gave complete satisfaction.", [("ph_amb_parked", 0.0, .5)], "drive"),
  ("The book credits Dr. Jonathan Letterman with organizing the ambulance corps. Full story on the channel.", [("ph_let_staff", 0.0, .5)], "slow"),
 ]),
]
DISPLAY = [("Seventeen ninety-two", "1792"), ("nineteen eleven", "1911"), ("twenty twenty-six", "2026"), ("twenty-four to thirty-six hours", "24 to 36 hours"), ("twenty-four", "24"), ("thirty-six", "36"), ("three miles", "3 miles"), ("Fifty-seventh", "57th")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["1029279"]
