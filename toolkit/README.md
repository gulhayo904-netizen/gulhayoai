# Устоз AI — reel toolkit

Cartoon reels for @gulhayo.ai, drawn in code (1080x1920, 30 fps, silent; the voice is added later in ElevenLabs).

- `engine.py` — base drawing: fonts, banners, cards, characters, avatar «Устоз AI», chrome tags.
- `assets.py`, `chars2.py`, `chars3.py` — SVG characters → `png/` stickers (Anvar aka, Jasur, robot, kelin, qaynona, opa, xola, buva, plov, tomatoes, backgrounds room/street/bazaar/hovli).
- `lib.py` — reel compositor: shots timeline, phone chat UI, big banners, word-by-word captions (current word yellow), `auto_lines()` (Latin captions straight from ElevenLabs word timings), `set_latin_chrome()`, `part_badge(n)`, `follow_card` (end card with OBUNA BO'LISH button + tapping hand).
- `series.py` — «Buva va sun'iy intellekt» parts 1–3 (example of a series episode). `v2.py`, `v3.py` — single skits (Cyrillic examples).

Usage: `pip install pillow numpy` (+ `rsvg-convert`, `ffmpeg`), run from this folder.
Save ElevenLabs words with `lib.save_words("word start end|...", "x.json")` (tags as `[t] start end`), then build SHOTS like in `series.py`; `python3 file.py stills t1 t2` for a contact sheet, without `stills` for the full render.
