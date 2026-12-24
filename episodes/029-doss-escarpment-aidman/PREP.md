# PREP — EP 29 OKINAWA 1945 (Desmond Doss). START run 2026-12-24 (fork of the long-video task). NOT committed, NOT fact-checked, voice NOT ordered.
Publish slot planned: Sat 2027-01-02 18:00Z (13:00 ET) — next free long day after EP 28 (12-31). Orchestrator may change it.
## State
- episode.py: 32 lines, 1,717 spoken words, est. 11 min at 155 wpm + 1.9 s gaps. tts_spec.json written in the 028 format (vo.lines/names raw_NN.wav/tones/tempo 1.0/speed 1.0). sources.md (claim -> page), titles.md (A/B/C + thumbnail ideas), footage_plan.md (candidates only, nothing downloaded).
- Source copies: /home/claude/src_029 (army.mil, CMOHS, DocsTeach citation) and /home/claude/src_029b (statements, LOC, NWW, DVB). Re-fetch with tools/cinema/web_client.py if the container is fresh.
## Remaining (next run = FINISH, per RUNBOOK 2026-12-01)
1. Independent fact-check (fresh agent, not the author) of every spoken line vs sources.md + the page copies, plus titles/thumbnail text; apply fixes BEFORE ordering the voice.
2. Order voice: `python3 pipeline/tts_ep.py request <RUN> episodes/029-doss-escarpment-aidman --hint "<names>"` (META hint is in episode.py) — fresh run id; hard names: Okinawa, Maeda, Shuri, Urasoe, Gornto, Leyte, Guam.
3. FINISH run: fetch voice; download + contact-sheet candidate films, build k29_ok/k29_pac/k29_tr composites (variety_check on a ledger copy), fetch the NARA photo, graphics, build_ep, finalize.py (setsid nohup), thumbnails (A/B/C), upload via upload_client (publishAt = next free 13:00 ET), write upload.json.
## Key risks for the checker
1. THE NUMBER 75 (lines 0, 15-16, 27, 29): the citation's 75 = approximate CASUALTIES the barrage inflicted; later accounts (AMY, NWW, LOC) = 75 RESCUED; DVB = Doss estimated 50, his CO wanted 100, compromise 75 (Doss 'later said'). The script must never state '75 saved' as a flat fact; title A uses 'credited with'.
2. DATE of the cliff rescue: citation none; NWW ~May 5 (order to retreat); AMY 'about a week into the fight' + Sabbath; DVB 'on the first day' (29 Apr). May 5 1945 = Saturday (computed). Line 15 gives the disagreement; check it does not assert May 5.
3. DATE of the night attack/grenade: citation, NWW, CMOHS = 21 May; DVB = 12 May. Line 21 follows the citation and says so.
4. Bronze Star: DVB/LOC = Leyte (Philippines); NWW = Guam + Leyte (two). Script says Leyte only.
5. 1-A-O wording (line 5) from LOC's definition; LOC does not say in so many words that Doss was classified 1-A-O. 'registers with a statement that his convictions forbid... but permit...' is the LOC's quoted definition applied to him: soften if the checker finds it too strong.
6. Randle quote (line 26) is quoted from the DocsTeach DESCRIPTION, not from the document image; the script says 'The National Archives description quotes it'. The statements (line 25) were not readable (images): only authors/dates/scope from the descriptions are used. Gornto = 'platoon leader' per DocsTeach description ('a medic with Gornto's platoon') — 'a platoon leader' is an inference: check/soften.
7. 'Fifteen men decorated that day' = DVB (joined fourteen other men at the White House). NWW says 'White House lawn'. Truman quote only via NWW.
8. 'Taking off medic markings' (line 12) = NWW only, 'in the museum's account'. 'Unarmed' = NWW. Doss 'does not eat meat' = DVB.
9. Religion appears as biography (SDA, Sabbath, Golden Rule quote): no evangelism; the Golden Rule line is Doss's own stated reason (NWW). No health advice anywhere; 'administers plasma' = citation's words, no dose.
10. Footage: all illustrative, chip texts in episode.py; no film of Doss; one NARA portrait (fetch not yet done).
11. Teaser (line 30) is generic: EP 30 undecided (topics.md 111 'Antietam 1862 - Letterman' is the natural next; set the line after the FINISH run).
## Trailer wording for the s040 s4 Short (from episode.py lines 0, 1, 15-16 only; ~85 words; set long_run to the real EP 29 relay run id at upload)
1. "Okinawa, nineteen forty-five. A cliff four hundred feet high. Artillery, mortar and machine-gun fire drives the soldiers back." (L0)
2. "One man stays. A medic who will not carry a weapon. By the Army's account, he spends several hours lowering the wounded down the cliff, one at a time." (L0, L15)
3. "His name is Desmond Doss. Many accounts say he saved seventy-five men. The Virginia state biography says he later estimated fifty, his commander wanted a hundred, and they settled on seventy-five." (L1, L16)
4. "We cannot check the count. Full story on the channel." (L16)
