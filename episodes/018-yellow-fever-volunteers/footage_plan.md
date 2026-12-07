# KEPT ALIVE 018 - FOOTAGE PLAN (yellow fever / Army Yellow Fever Board, Cuba 1900)

Written 2026-12-07. Local downloads: /home/claude/dl018/ (film/ = 19 mp4, stills/ = 10 jpg). All files ffprobe-verified (h264 + aac, plays). Contact sheets (frames every 4 s, 1 s, 5 s, 9 s ...) are in /home/claude/dl018/sheets/ and were viewed. Metadata JSON for each id is in /home/claude/dl018/meta/. Nothing committed.

NO FILM OF THESE EVENTS EXISTS. Every clip is ILLUSTRATIVE. Never put a clip under words that claim it shows the event.

## Global notes
- Edison/LOC films (loc-film-*): the first ~14 s of every file is a baked-in "PRESERVED BY / Library of Congress NAVCC" slate + title card (black frames at ~13 s). USE ONLY FROM 15 s (some end with a credit card: Rough Riders after 39 s, Ellis after 155 s). Windows below already exclude this.
- Licence evidence for LOC films: archive.org metadata field licenseurl = https://creativecommons.org/publicdomain/mark/1.0/ ; rights = "Public domain. American film first published in 1898 to 1903; copyright has expired. Library of Congress catalog notes no known restrictions". Check URL pattern: https://archive.org/metadata/<id> . Source item page: https://www.loc.gov/item/<LOC number>/ (not reachable via proxy, see Blocked).
- No gore, no patients, no sick faces in any listed window. Crowds/soldiers/immigrants are healthy people in public scenes (Havana crowds and Ellis immigrants show faces; none under illness lines; label them NOT CUBA / NOT THIS EVENT).
- Distinct source films downloaded: 19 (need >= 8). Usable moving footage in the windows below is about 20 min (target ~10 min), so the plan can be cut down.
- Label wording must carry film year/place, e.g. "ILLUSTRATIVE · NOT THIS EVENT · EDISON FILM, HAVANA 1899".

## Per clip id

### k18_open (cold open: tent/screened building feel + mosquito)
- Use: k18_camp_tampa 15-40 (tents, 1898) for 0.5 s start, then k18_mosq_lifecycle 53-73 for the mosquito. For the 14.0 s start use camp_supplies 15-38 or camp_wyckoff 15-40.
- Label: "ILLUSTRATIVE · NOT THIS EVENT · U.S. ARMY CAMP, TAMPA 1898" / "ILLUSTRATIVE · MOSQUITO FILM, 1940s".
- Status: COVERED (approximate feel; no screened wood building exists in footage, the Camp Lazear still k18_portraits/camplazear_building can be cut in as a real photo, label "CAMP LAZEAR, 1900 (PHOTO)").

### k18_mosq (macro mosquito feeding on skin)
- Source: archive.org id `life_cycle_of_the_mosquito` ("The Life Cycle of the Mosquito", Emerson Yorke Studio / Young America Films, 1940s, with US Public Health Service, Rutgers, Rockefeller Foundation). Prelinger collection.
- Licence evidence: metadata licenseurl http://creativecommons.org/licenses/publicdomain/ (https://archive.org/metadata/life_cycle_of_the_mosquito). Weak spot: uploader-asserted PD for a 1940s sponsored educational film (see Risks).
- Local: /home/claude/dl018/film/k18_mosq_lifecycle.mp4 (from life_cycle_of_the_mosquito_512kb.mp4), 705.57 s, 320x240, 29.97 fps (low-res, upscale softly or use as inset/vignette).
- Windows (no faces; a bare forearm only): 53-73 (mosquito standing on skin, striped legs), 117-125, 149-197 (feeding/standing macro, dark), 145-... avoid labelled diagrams 77-113 and 129-145 unless the in-film text labels are wanted (they show HEAD/THORAX/FEMALE/MALE overlays). Breeding scenes: 201-235 (ponds, ditch, water barrel at 229-233), 237-277 (eggs, larvae), 305-360 (larvae/wrigglers), 441-557 (pupae). Avoid 1-37 (title and credit cards) and 41-49 (river/arm leader is OK but short).
- Label: "ILLUSTRATIVE · MOSQUITO FILM, 1940s · NOT THIS EVENT". Species not claimed (film does not say Aedes aegypti in the windows seen; striped legs only).
- Status: COVERED with a caveat: not modern lab footage, not confirmed Aedes aegypti.

### k18_havana (Havana street/harbor 1898-1899)
- `loc-film-00694250-morro-castle-havana-harbor` (Edison 1898) - /home/claude/dl018/film/k18_havana_morro.mp4, 63.97 s, 1440x1080 24 fps. Window 15-63 (Morro Castle walls from water, no people). 
- `loc-film-00694214-general-lee-s-procession-havana` (Edison 1899) - k18_havana_lee.mp4, 90.84 s. Window 15-90 (wide shot of troop procession and crowd under trees, no faces readable).
- `loc-film-00694322-troops-at-evacuation-of-havana` (Edison 1899) - k18_havana_evac.mp4, 170.79 s. Window 15-168 (crowd, US flag; most useful 15-47 flag over building; 49-169 hats/crowd closeups with some faces, cut selectively).
- Licence: PD Mark, see Global.
- Label: "ILLUSTRATIVE · NOT THIS EVENT · HAVANA 1898" / "HAVANA 1899 (EDISON FILM)".
- Status: COVERED (about 280 s available; shot at 0.5 s, 12.0 s, 24.0 s need three different windows: Morro 15-39, Lee 15-39, Evac 15-39).

### k18_war (US troops in Cuba 1898)
- `loc-film-98501059-packing-ammunition-on-mules-cuba` - k18_war_mules.mp4, 48.18 s, 640x480. Window 13-48.
- `loc-film-98501058-u-s-troops-landing-at-daiquir-cuba` - k18_war_daiquiri.mp4, 39.71 s, 640x480. Window 15-39.
- `loc-film-98501077-pack-mules-with-ammunition-on-the-santiago-trail-cuba` - k18_war_santiagotrail.mp4, 60.67 s, 1440x1080. Window 15-60.
- `loc-film-98501080-troops-making-military-road-in-front-of-santiago` - k18_war_road.mp4, 54.31 s. Window 13-55.
- `loc-film-98501035-roosevelt-s-rough-riders-embarking-for-santiago` - k18_war_riders.mp4, 44.6 s (note: the frames show cavalry horses charging/riding; it is a staged drill, no wounds). Window 15-39.
- `loc-film-00694179-colored-troops-disembarking` - k18_war_disembark.mp4, 61.35 s. Window 15-58 (men on gangplank from steamship).
- Licence: PD Mark (all LOC Edison/AM&B). Label: "ILLUSTRATIVE · NOT THIS EVENT · U.S. TROOPS, CUBA 1898 (EDISON FILM)".
- Status: COVERED (about 240 s).

### k18_hosp (army hospital tents / wards)
- NOT COVERED with real footage. Found nothing PD with hospital tents/wards and no patients: only LOC "Wounded soldiers embarking in row boats" (loc-film-00694003-..., 1898) and "Red Cross ambulance on battlefield" (00694286, 1900), both rejected because they depict wounded/casualty staging; and fc-fc-45 (US Army General Hospital No. 36, 1919) which is already in used_clips.json as `200-FC-45 (gh36)` (do not reuse).
- Fallback (recommended): tent footage as the "tents and wards of the era" stand-in: k18_camp_tampa 15-40 and k18_camp_wyckoff 15-65, labelled "ILLUSTRATIVE · ARMY TENT CAMP 1898 · NOT A HOSPITAL"; plus Ken-Burns of the Camp Lazear plates below and the Kelly 1906 book page leaf 176-? text (optional). Do not use any film of patients.
- k18_hosp is called 6 times in episode.py (0.5, 10, 20, 30, 40, 50 s): rotate camp_tampa, camp_supplies, wyckoff, Camp Lazear stills (field + building) and a Havana Morro shot.

### k18_lab (microscope / lab bench)
- Source: archive.org id `0434_Microscope_and_Its_Uses_The_01_00_18_00` ("The Microscope and Its Use", Centron Corp. 1948, Prelinger Archives).
- Licence evidence: NONE on the item (no licenseurl, no rights field; Prelinger Archives collection only). TREAT AS PROVISIONAL until Prelinger/PD status is confirmed (see Risks).
- Local: /home/claude/dl018/film/k18_lab_microscope.mp4, 523.08 s, 640x480 29.97 fps.
- Windows with no faces (microscopes, hands, slide views): 29-77, 81-113 (microbes under the scope, paramecia), 117-181 (microscope parts on a table, in-film captions "Base/Stage/Objective" appear), 257-281 (hands/closeups), 313-333, 361-401 (slide views and hands). Avoid 185-253 and 285-309 and 417-521 (faces of actors).
- Label: "ILLUSTRATIVE · MICROSCOPE, 1948 FILM · NOT THIS EVENT".
- Status: COVERED but licence evidence weak. Alternative PD-flagged option not yet checked: `laboratory_diagnosis_of_rabies` (Prelinger, 362 s, no licence field; not downloaded).

### k18_portraits (PD stills; Ken-Burns)
- Source book: archive.org id `walterreedyellow00kelluoft`, Howard A. Kelly, "Walter Reed and Yellow Fever" (1906), University of Toronto scan. Licence evidence: metadata possible-copyright-status = NOT_IN_COPYRIGHT (https://archive.org/metadata/walterreedyellow00kelluoft); US 1906 publication = public domain.
- Local stills (1400 px wide JPEG plates from the IIIF image service, https://iiif.archive.org/iiif/walterreedyellow00kelluoft$<leaf>/full/1400,/0/default.jpg), all in /home/claude/dl018/stills/:
  - kelly1906_reed1901.jpg (leaf 10): Walter Reed, 1901, frontispiece. 1400x2435
  - kelly1906_reed1874.jpg (leaf 41): Reed 1874 (young)
  - kelly1906_reed1882.jpg (leaf 93): Reed 1882
  - kelly1906_finlay.jpg (leaf 133): Dr. Carlos J. Finlay
  - kelly1906_carroll.jpg (leaf 209): James Carroll, 1901
  - kelly1906_lazear.jpg (leaf 331): Jesse W. Lazear
  - kelly1906_agramonte.jpg (leaf 339): Aristides Agramonte, 1902 (has handwritten signature and date 1902 on the plate; crop or keep as an authentic detail)
  - kelly1906_reed_bust.jpg (leaf 305): bust of Reed by Hans Schuler (alternative to a portrait)
  - Note: leaf 63 (Reed 1876) was seen on the contact sheet but not downloaded; leaf numbers are IIIF indices (0-based) of that scan.
  - Crop the page margins (plates have cream paper borders and a printed caption below the photo).
- NOT FOUND: Gorgas, Sternberg portraits (Wikimedia Commons, NLM, LOC pictures blocked by proxy; Siler 1922 Gorgas article scan `siler-1922-gorgas-americanjou-01ameruoft`, licenseurl PD Mark, contains a plate at leaf ~6 but I did not locate a portrait on the sheet checked). Use a Reed or Carroll still in those lines, or look again once Wikimedia is unblocked.
- Label: "PUBLIC-DOMAIN PORTRAIT · (NAME), 1901 · FROM KELLY 1906" (these are real portraits, no ILLUSTRATIVE tag needed).
- Status: COVERED for Reed, Carroll, Lazear, Agramonte, Finlay (episode.py calls k18_portraits at 0.5, 12, 24, 36, 44, 52 s: assign Finlay, Reed1901, Lazear, Carroll, Agramonte, Reed bust); MISSING Gorgas, Sternberg.

### k18_camp (tents / camp life; real Camp Lazear photographs)
- Real Camp Lazear plates (same Kelly 1906 book): kelly1906_camplazear_field.jpg (leaf 175, caption: "Camp Lazear where the experiments with the yellow fever mosquito were first carried out and the transmission of the disease by this means proven", shows tents on open ground) and kelly1906_camplazear_building.jpg (leaf 187, caption: building where the experiments proved yellow fever is not transmitted by infected clothing (fomites), shows two men; the figure on the left is Dr. Carroll). Both PD as above. The building plate shows two men, no patient: allowed. Label: "CAMP LAZEAR, 1900 (PHOTO FROM KELLY, 1906)".
- Film (all `loc-film-*`, PD Mark):
  - `loc-film-00694246-military-camp-at-tampa-taken-from-train` - k18_camp_tampa.mp4, 41.17 s. Window 15-40 (rows of tents). 1898, Tampa, Florida.
  - `loc-film-98500973-u-s-cavalry-supplies-unloading-at-tampa-florida` - k18_camp_supplies.mp4, 38.31 s, 640x480. Window 15-38.
  - `loc-film-98500537-71st-regiment-camp-wyckoff` - k18_camp_wyckoff.mp4, 65.6 s. Window 15-65 (marching soldiers, tent behind).
  - `loc-film-00694212-fun-in-camp` - k18_camp_fun.mp4, 68.64 s. Window 15-65; shows a tame bear and women at a tent; use only as a last-resort camp scene (tone mismatch).
- Label: "ILLUSTRATIVE · NOT THIS EVENT · U.S. ARMY CAMP 1898".
- Status: COVERED (called at 0.5, 10, 20, 30, 40, 50 s: alternate stills and film).

### k18_ship (immigrant steamer / Spanish emigrants)
- `loc-film-00694367-emigrants-i-e-immigrants-landing-at-ellis-island` (Edison 1903) - k18_ship_ellis.mp4, 158.17 s. Windows 17-53 (steamer side, no people clear), 57-155 (passengers with luggage on a pier; faces visible, healthy). Label: "ILLUSTRATIVE · NOT CUBA · IMMIGRANTS, ELLIS ISLAND NEW YORK 1903".
- `loc-film-00694292-s-s-coptic-in-the-harbor` (Edison 1897) - k18_ship_coptic.mp4, 38.17 s. Window 15-34 (steamship in harbor; fades to dark after ~35 s).
- `loc-film-98500975-transport-whitney-leaving-dock` (Edison 1898) - k18_ship_whitney.mp4, 34.25 s, 640x480. Window 15-34.
- Licence PD Mark. Label as above.
- Status: COVERED (about 200 s; called at 0.5, 12, 22 s).

### k18_clean (sanitation / mosquito control)
- Source: archive.org id `TheCCCAtWorkMosquitoControl` ("The CCC at Work - Mosquito Control", USDA Extension Service, 1936; NARA RG 33 no. 486).
- Licence evidence: metadata licenseurl http://creativecommons.org/publicdomain/mark/1.0/ (https://archive.org/metadata/TheCCCAtWorkMosquitoControl); US federal film, same film as NARA FedFlix `33-486`.
- Local: /home/claude/dl018/film/k18_clean_ccc.mp4, 483.62 s, 640x480 (grainy 16 mm look, many black intertitle cards).
- Windows containing footage (no intertitles/black, no faces closer than medium crowd): 33-41 (truck/camp), 97-118 (truck, marsh pools), 125-152 (survey crew), 161-166, 185-198 (ditch digging), 249-258, 289-306 (wagon/foot bridges), 321-366 (ditch draining, stagnant pools, spade closeups, 353-365 is a ditch with a measuring pole), 405-430 (boats and camp). Avoid 1-31 title cards, 45-95 intertitles, 449-470 (mess hall crowd, faces).
- Label: "ILLUSTRATIVE · MOSQUITO CONTROL, U.S. 1936 · NOT HAVANA 1901".
- NOTE: no real Havana 1901 sanitation footage found; the earlier used ids `AedesAegyptiControl`, `ItsUpToYouDengue-yellowFeverControl1945`, `DdtWeaponAgainstDisease1944` are in used_clips.json and were not reused. Also rejected `gov.ntis.ava16767vnb1` ("Insects as Carriers of Disease", 1944): it is a Disney cartoon, not real footage (file deleted).
- Status: COVERED (about 190 s of clean footage).

### k18_end (closing: Havana / harbor)
- Reuse windows from Morro Castle (k18_havana_morro 15-63, e.g. 45-63 for a slow ending) and k18_ship_whitney 15-34 (steamer leaving the dock). A DVIDS "Walter Reed Army hospital today" clip was not found (DVIDS search is a JS page; no direct file IDs reachable).
- Label: "ILLUSTRATIVE · NOT THIS EVENT · HAVANA HARBOR 1898".
- Status: COVERED with archive footage only (no modern DVIDS).

## Moving-footage total (usable windows, seconds)
Havana ~280, war ~240, camp ~160, ship ~200, clean ~190, lab ~170 (provisional), mosq ~330 = about 1,570 s (26 min) before trimming; needs ~600 s for ~12 min runtime.

## Blocked / failed
- commons.wikimedia.org and upload.wikimedia.org: HTTP 429 "too many requests" from the egress proxy for every request (API and direct file). No Wikimedia Commons stills could be verified or fetched.
- www.loc.gov (pictures/search), collections.nlm.nih.gov, phil.cdc.gov: proxy refused (curl code 000, rate-limit message). No Library of Congress item pages, NLM digital collections or CDC PHIL macro video were reachable. archive.org (advancedsearch, metadata, download, iiif.archive.org), www.dvidshub.net (HTML only, search returned a JS challenge) and catalog.archives.gov (home only) were reachable.
- No 512kb derivative exists for the LOC films (full 640x480 or 1440x1080 h264 only, 3-110 MB each); total download 897 MB.

## Missing / risks
1. k18_hosp: no real hospital footage; fallback uses tents + Camp Lazear stills.
2. Gorgas and Sternberg portraits not found (Wikimedia/NLM blocked).
3. Modern CDC/USDA/DVIDS mosquito macro not found; the only mosquito macro is the 1940s `life_cycle_of_the_mosquito` film (low-res 320x240, uploader-asserted PD, species unstated). Needs the "1940s" label, not "TODAY".
4. Licence strength: LOC films (explicit PD Mark + rights text) and Kelly 1906 book (NOT_IN_COPYRIGHT) and CCC film (PD Mark) are solid. `0434_Microscope_and_Its_Uses_The_01_00_18_00` (Centron 1948) has NO licence field on archive.org; Prelinger status only. Confirm or swap before publishing.
5. Edison/AM&B frames: staged 1898-99 films (Rough Riders charge, Wyckoff drill); fine as ILLUSTRATIVE, never as "the war's disease".
6. Crowd/immigrant faces (Havana evacuation, Ellis Island) are real identifiable-ish people in public scenes: avoid under lines about illness or death (episode lines about Lazear's death, "patients", "died").
7. LOC clips are short (34-170 s); the same film must not be cut in more than ~2 windows or the same shot will visibly repeat. Many clip ids have 6+ calls in episode.py: rotate sources within an id (the plan above lists 3-6 per id).
8. Stills: IIIF images are cream-paper book plates with captions; crop. Agramonte plate carries a handwritten 1902 inscription.
9. Frames were extracted at 4 s cadence (frames at 1, 5, 9, 13 ... s); short flashes between samples (e.g. a face in a crowd) were not checked.
