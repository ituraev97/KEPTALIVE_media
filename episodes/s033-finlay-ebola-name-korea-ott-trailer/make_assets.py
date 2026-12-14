#!/usr/bin/env python3
"""s033 assets PLAN (not run before the owner's go). Adapt episodes/s032-*/make_assets.py: cards (card_s33_*), pg_s33_name (typeset quote card), composites k33_fin/k33_cng/k33_kor/k33_ott from the windows in sources.md ('Footage'); download from archive.org/download/<id>/<id>.mp4 (111-adc-8744, 111-adc-8761, 111-adc-3999, 111-lc-44268, NPC-1474, NPC-90, NPC-8943, loc-film-98501054 -> 00048451.mp4). 4:3 NARA sources: crop-fill, crop RTC/timecode, framerate=fps=30."""
COMP = {
 "k33_fin": [("loc-film-98501054", 14, 24), ("NPC-1474", 415, 422), ("111-adc-3999", 160, 168), ("NPC-1474", 428, 436), ("111-adc-3999", 210, 218), ("NPC-1474", 440, 446), ("111-adc-3999", 255, 263)],
 "k33_cng": [("111-lc-44268", a, b) for a, b in [(20, 27), (50, 56), (80, 87), (92, 98), (108, 114), (130, 136), (230, 236), (340, 346)]],
 "k33_kor": [("111-adc-8761", 20, 26), ("111-adc-8744", 10, 18), ("111-adc-8761", 80, 86), ("111-adc-8744", 50, 56), ("111-adc-8761", 98, 105), ("111-adc-8744", 160, 166), ("111-adc-8761", 140, 147), ("111-adc-8761", 250, 256)],
 "k33_ott": [("NPC-90", 0, 6), ("NPC-8943", 170, 176), ("NPC-90", 50, 56), ("NPC-8943", 220, 226), ("NPC-90", 60, 66), ("NPC-90", 80, 86), ("NPC-8943", 230, 236), ("NPC-90", 120, 126)],
}
