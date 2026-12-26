# KEPT ALIVE s041 Doss Short (2026-12-26). Wording = EP 29 lines (independently fact-checked 2026-12-24, 16 fixes applied); EP 29 long cancelled (owner 2026-12-24), so the CTA line is trimmed.
CRED1 = "Sources: Medal of Honor citation; Dictionary of Virginia Biography\\NFilm: U.S. Marine Corps, Okinawa 1945 (NARA) · public domain"
LAB1 = "MEDAL OF HONOR CITATION · VIRGINIA BIOGRAPHY\\NUSMC FILM · OKINAWA 1945 · ILLUSTRATIVE · NOT DOSS OR THE CLIFF"
SHORTS = [
 dict(id="s1", credit=CRED1, hook="{\\fs78}75 MEN? DOSS ESTIMATED 50<br>{\\fs68}[UNARMED MEDIC · OKINAWA 1945]",
      broll=[("k40_ok", 25.0, .5)],
      title="Saved 75 Men? Medic Doss Estimated 50 #shorts", label=LAB1,
      lines=[
  ("Okinawa, nineteen forty-five. A cliff four hundred feet high. Artillery, mortar and machine-gun fire drives the soldiers back.", [("k40_ok", 0.0, .5)], "punch"),
  ("One man stays. A medic who will not carry a weapon. By the Army's account, he spends several hours lowering the wounded down the cliff, one at a time.", [("k40_ok", 9.0, .5)], "tense"),
  ("His name is Desmond Doss. Many accounts say he saved seventy-five men. The Virginia state biography says he later estimated fifty, his commander wanted a hundred, and they settled on seventy-five.", [("card_s40_doss", 0.0, .5), ("k40_ok", 17.0, .5)], "drive"),
  ("We cannot check the count.", [("k40_ok", 29.0, .5)], "slow"),
 ]),
]
DISPLAY = [("seventy-five","75"),("four hundred","400"),("nineteen forty-five","1945"),("fifty","50"),("a hundred","100")]
DISPLAY = sorted(DISPLAY, key=lambda x: -len(x[0]))
CTA = "FOLLOW FOR MORE REAL MEDICINE"
MUTE = ["k40_ok"]
