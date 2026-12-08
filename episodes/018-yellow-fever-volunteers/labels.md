# On-screen labels for the 018 composite clips (k18_*)

NO FILM OF THE 1900 YELLOW FEVER BOARD EXISTS. Every moving shot is ILLUSTRATIVE. Times are seconds inside the composite (made by `make_clips.py`); a line that starts at offset T shows the shot that is on screen at T and the following ones.
Rules: never put these shots under words that claim they show the event; keep crowd/passenger/soldier faces off lines about illness, death or patients; the 1940s mosquito film is always "MOSQUITO FILM, 1940s", never "Aedes aegypti" and never "today".

| clip id | window (s) | source | label text |
|---|---|---|---|
| k18_open | 0-12 | still: Camp Lazear plate, Kelly 1906 (PD) | CAMP LAZEAR, 1900 (PHOTO FROM KELLY, 1906) |
| k18_open | 12-36 | film `life_cycle_of_the_mosquito` 53-69 s, 116-124 s | ILLUSTRATIVE · MOSQUITO FILM, 1940s · NOT THIS EVENT |
| k18_mosq | 0-48 | film `life_cycle_of_the_mosquito` 149-197 s | ILLUSTRATIVE · MOSQUITO FILM, 1940s · NOT THIS EVENT |
| k18_havana | 0-20 | loc-film-00694250 Morro Castle, Havana harbor (Edison 1898) | ILLUSTRATIVE · NOT THIS EVENT · HAVANA HARBOR, 1898 (EDISON FILM) |
| k18_havana | 20-40 | loc-film-00694214 Gen. Lee's procession, Havana (Edison 1899) | ILLUSTRATIVE · NOT THIS EVENT · HAVANA, 1899 (EDISON FILM) |
| k18_havana | 40-60 | loc-film-00694322 Troops at evacuation of Havana (Edison 1899) | ILLUSTRATIVE · NOT THIS EVENT · HAVANA, 1899 (EDISON FILM) |
| k18_war | 0-24 | loc-film-98501058 Troops landing at Daiquiri | ILLUSTRATIVE · NOT THIS EVENT · U.S. TROOPS, CUBA 1898 (EDISON FILM) |
| k18_war | 24-49 | loc-film-98501077 Pack mules, Santiago trail | ILLUSTRATIVE · NOT THIS EVENT · U.S. TROOPS, CUBA 1898 (EDISON FILM) |
| k18_war | 49-73 | loc-film-98501035 Roosevelt's Rough Riders (staged cavalry scene) | ILLUSTRATIVE · NOT THIS EVENT · CAVALRY, 1898 (EDISON FILM) |
| k18_hosp | 0-11 | still: Camp Lazear building plate, Kelly 1906 (PD) | CAMP LAZEAR, 1900 (PHOTO FROM KELLY, 1906) · NOT A HOSPITAL |
| k18_hosp | 11-36 | loc-film-00694179 Colored troops disembarking (1898) | ILLUSTRATIVE · NOT A HOSPITAL · U.S. TROOPS, 1898 (EDISON FILM) |
| k18_hosp | 36-68 | loc-film-98501080 Troops making military road, Santiago | ILLUSTRATIVE · NOT A HOSPITAL · U.S. TROOPS, CUBA 1898 (EDISON FILM) |
| k18_hosp | 68-90 | loc-film-98501059 Packing ammunition on mules, Cuba | ILLUSTRATIVE · NOT A HOSPITAL · U.S. TROOPS, CUBA 1898 (EDISON FILM) |
| k18_lab | 0-70 | NIH/PHS film `hmdvid-7600280A` 1660-1690 s, 1760-1800 s (ducts, plant, dials; 1966, colour) | ILLUSTRATIVE · NOT THIS EVENT · NIH LAB-DESIGN FILM, 1966 (NO MICROSCOPE FILM USED) |
| k18_portraits | 0-12 | Finlay, Kelly 1906 plate | PUBLIC-DOMAIN PORTRAIT · CARLOS J. FINLAY · FROM KELLY 1906 |
| k18_portraits | 12-16 | Reed, 1901 plate | PUBLIC-DOMAIN PORTRAIT · WALTER REED, 1901 · FROM KELLY 1906 |
| k18_portraits | 16-20 | Carroll, 1901 plate | PUBLIC-DOMAIN PORTRAIT · JAMES CARROLL, 1901 · FROM KELLY 1906 |
| k18_portraits | 20-24 | Agramonte, 1902 plate | PUBLIC-DOMAIN PORTRAIT · ARISTIDES AGRAMONTE, 1902 · FROM KELLY 1906 |
| k18_portraits | 24-36 | Lazear plate | PUBLIC-DOMAIN PORTRAIT · JESSE W. LAZEAR · FROM KELLY 1906 |
| k18_portraits | 36-44 | Reed, 1882 plate | PUBLIC-DOMAIN PORTRAIT · WALTER REED, 1882 · FROM KELLY 1906 |
| k18_portraits | 44-52 | Finlay plate (second crop of the same portrait) | PUBLIC-DOMAIN PORTRAIT · CARLOS J. FINLAY · FROM KELLY 1906 |
| k18_portraits | 52-76 | bust of Reed by Hans Schuler, Kelly 1906 plate | PUBLIC-DOMAIN PHOTO · BUST OF WALTER REED (HANS SCHULER) · FROM KELLY 1906 |
| k18_camp | 0-25 | loc-film-00694246 Military camp at Tampa (1898) | ILLUSTRATIVE · NOT THIS EVENT · U.S. ARMY CAMP, TAMPA 1898 (EDISON FILM) |
| k18_camp | 25-48 | loc-film-98500973 Cavalry supplies unloading at Tampa | ILLUSTRATIVE · NOT THIS EVENT · U.S. ARMY, TAMPA 1898 (EDISON FILM) |
| k18_camp | 48-80 | loc-film-98500537 71st Regiment, Camp Wyckoff | ILLUSTRATIVE · NOT THIS EVENT · U.S. ARMY CAMP, 1898 (EDISON FILM) |
| k18_ship | 0-36 | loc-film-00694367 Immigrants landing at Ellis Island (Edison 1903) | ILLUSTRATIVE · NOT CUBA · ELLIS ISLAND, NEW YORK 1903 (EDISON FILM) |
| k18_ship | 36-55 | loc-film-98500975 Transport Whitney leaving dock (1898) | ILLUSTRATIVE · NOT THIS EVENT · ARMY TRANSPORT, 1898 (EDISON FILM) |
| k18_clean | 0-91 (5 windows) | USDA film `TheCCCAtWorkMosquitoControl` (1936) at 97-117, 124-136, 182-199, 340-366, 405-421 s | ILLUSTRATIVE · MOSQUITO CONTROL, U.S. 1936 · NOT HAVANA 1901 |
| k18_end | 0-25 | loc-film-00694250 Morro Castle (later window than k18_havana) | ILLUSTRATIVE · NOT THIS EVENT · HAVANA HARBOR, 1898 (EDISON FILM) |
| k18_end | 25-40.5 | loc-film-00694292 S.S. Coptic in the harbor (1897) | ILLUSTRATIVE · NOT THIS EVENT · STEAMSHIP IN HARBOR, 1897 (EDISON FILM) |

Notes
- The lab id changed: the Centron 1948 microscope film (`0434_Microscope_and_Its_Uses_The_01_00_18_00`) has no licence field on archive.org and was NOT used. Replacement: NIH 1966 film (PD Mark). It is a 1966 colour film of lab equipment; it must never be called "1900s" or "Cuba".
- k18_portraits Finlay appears twice (0 s and 44 s), different push-in direction. No Gorgas or Sternberg portrait exists in the set.
- Film windows were checked on contact sheets for slates, intertitles, burned-in text and wounds. Crowd faces (Havana 1899, Ellis Island 1903, Coptic pier 1897) are healthy people in public scenes: keep them off lines about illness or death.
