# KEPT ALIVE · s025 Shorts (Sun 2026-12-06). s1 = Dust Off at night (ideas/next.md 20261205-keptalive-1), s2 = CW3 Michael Novosel, 2 Oct 1969 (trailer for long 016).
# Source for both: Dorland & Nanney, "Dust Off: Army Aeromedical Evacuation in Vietnam" (U.S. Army Center of Military History, 1982), Internet Archive dustoffarmyaerom00dorl_0; pictures = highlighted book pages (public domain, make_docs.py).
CRED1 = "Pages: U.S. Army CMH, Dust Off (1982), public domain · night hoist: U.S. Coast Guard 2026 via DVIDS"
CRED2 = "Pages: U.S. Army CMH, Dust Off (1982), public domain · Medal of Honor citation: CMOHS"
LAB1 = "ARMY CMH BOOK 'DUST OFF' (1982) · PAGES 81-83\\NNIGHT HOIST: 2026 U.S. COAST GUARD · NOT VIETNAM · DVIDS"
LAB2 = "ARMY CMH BOOK 'DUST OFF' (1982) · PAGES 96-98\\NBOOK PAGES · ILLUSTRATIVE"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="NIGHT + WEATHER ACCIDENTS KILLED MORE PILOTS THAN FIRE<br>[DUST OFF, VIETNAM]", broll=[("ph_n_died", 0.0, .5), ("ph_n_dust", 0.0, .5), ("ph_n_lights", 0.0, .5), ("ph_n_reduced", 0.0, .5), ("1030654", 8.0, .5)],
      title="Night and Weather Killed More Dust Off Pilots Than Fire #shorts", label=LAB1,
      lines=[
  ("Army history says more Dust Off pilots died in night and weather accidents than from enemy fire.", [("ph_n_died", 0.0, .5)], "punch"),
  ("Roads and towns were rarely well lit. Adequate lighting at the pickup zone rarely existed.", [("ph_n_dust", 0.0, .5)], "tense"),
  ("Within range of enemy fire, below one thousand feet, the helicopter doused its outside lights. About five hundred feet from touchdown: one quick flash of the landing light.", [("ph_n_lights", 0.0, .5)], "tense"),
  ("At night, the enemy could always hear the noisy Huey, but rarely see it.", [("ph_n_reduced", 0.0, .5)], "drive"),
  ("The history says only night hoist missions let the enemy get an accurate fix on an air ambulance. Full story on the channel.", [("1030654", 8.0, .5)], "slow"),
 ]),
 dict(id="s2", credit=CRED2, hook="FATHER OF FOUR. GLAUCOMA.<br>[DUST OFF PILOT, 1969]", broll=[("ph_b_age", 0.0, .5), ("ph_b_seven", 0.0, .5), ("ph_b_six", 0.0, .5), ("ph_b_thirty", 0.0, .5), ("ph_b_29", 0.0, .5)],
      title="Pilot With Glaucoma Flew 11 Hours; 29 Wounded Evacuated #shorts", label=LAB2,
      lines=[
  ("A father of four, nearly fifty, put medicine in his eyes four times a day for glaucoma.", [("ph_b_age", 0.0, .5)], "punch"),
  ("On October second, nineteen sixty-nine, Novosel had already flown seven hours when a call came for stranded soldiers at the Cambodian border.", [("ph_b_seven", 0.0, .5)], "tense"),
  ("Enemy fire forced him out at least six times. Each time, he came back.", [("ph_b_six", 0.0, .5)], "tense"),
  ("Near dusk, an enemy soldier stood up about thirty feet in front of his helicopter and opened fire at him.", [("ph_b_thirty", 0.0, .5)], "drive"),
  ("After eleven hours in the air, his crew had evacuated twenty-nine wounded South Vietnamese soldiers. Only one of them died. Novosel received the Medal of Honor. Full story on the channel.", [("ph_b_29", 0.0, .5)], "slow"),
 ]),
]
DISPLAY = [("nineteen sixty-nine", "1969"), ("one thousand feet", "1,000 feet"), ("five hundred feet", "500 feet"), ("twenty-nine", "29"), ("eleven hours", "11 hours"), ("seven hours", "7 hours"), ("thirty feet", "30 feet"), ("October second", "October 2")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["1030654"]
