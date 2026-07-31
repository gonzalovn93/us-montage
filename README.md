# 🎞️ Us — a hand-made *(500) Days of Summer*–style family montage

Turn **hours of old home-video tapes** into a cinematic split-screen montage where two people **grow up in parallel** — soft "film" panels glowing out of black, cut to music, building to a reveal at the end.

Built entirely with **free, open-source tools**: [`ffmpeg`](https://ffmpeg.org) + a few small Python scripts. **No CapCut, no Premiere, no timeline.** Every cut, crop, fade, the feathered split-screen, the text cards and the music edit are just `ffmpeg` filter graphs, orchestrated by code.

> **The story.** I made this as an 8th-anniversary gift. Both our fathers had digitized their home-video tapes and handed them to us on flash drives, so I ended up with **37 tapes — 63 hours** of my wife and me as kids, years before we met. The goal: the opening of *(500) Days of Summer* — two lives growing up side by side, set to Regina Spektor's *"Us"* — ending on a bride-&-groom beat and our wedding date. I wasn't planning to *code* a video… but it turned out to be the most controllable, repeatable way to do it. We got married on 11.06.26.

---

![The ending beat: the two of us as kids, dressed as groom and bride, in feathered panels on black](docs/demo.jpg)

*The last beat before the cards — the two of us at four, in costume, twenty-five years before the actual wedding.*

## What this repo is

- A **method** for making "parallel-life" montages from raw home footage.
- A tiny **toolkit** — 3 Python scripts wrapping `ffmpeg` — that took me from 63 hours of tape to a finished 2:15 film.

It is **not** the footage itself (that's personal/private and git-ignored). It's the *recipe* + the *machine*.

## The look

- **Vertical "film" panels** that **glow softly out of black** (feathered, vignetted edges) — not hard split-screen lines.
- **Two people, paired by age**: person A always on the **left**, person B on the **right**.
- A **mix of split-screen and single-person beats** (one panel floating in black) — like the real 500 Days credits.
- **Vintage grade** (warm, lifted blacks, light grain).
- **Text cards** on black, woven through (open → middle → close).
- A **staggered fade-out ending** + a final date card.

## The pipeline at a glance

| Step | What | Tool |
|------|------|------|
| 1. Inventory | List every tape, duration, resolution | `montage_helper.py scan` |
| 2. Make it searchable | 1 timestamped thumbnail / 30s → skim 63h in minutes | `montage_helper.py sheets` |
| 3. Hand-pick | Choose moments by timestamp into a list | you + `gen_clips.py` |
| 4. Trim | Cut clean, uniform clips (fast even deep in a 2h tape) | `montage_helper.py trim` |
| 5. Assemble | Feathered split/solo panels, text cards, ending | `build_v2.py` |
| 6. Finish | Vintage grade + edited music + render | `build_v2.py` |

## Quickstart

```bash
# 0. install ffmpeg + python 3, then:
# 1. inventory your footage folder
python montage_helper.py scan   "D:/footage"
# 2. generate contact sheets (skim these to find moments)
python montage_helper.py sheets "D:/footage" --interval 30
# 3. put your picked timestamps in gen_clips.py, then:
python gen_clips.py            # writes clips.csv
python montage_helper.py trim clips.csv   # cuts clips -> clips_out/
# 4. set your pairing/order in build_v2.py, then:
python build_v2.py             # renders the montage
```

## The scripts

- **`montage_helper.py`** — `scan` (inventory) · `sheets` (timestamped contact sheets) · `scenes` (shot-change detection) · `trim` (cut a CSV of in/out points into clips).
- **`gen_clips.py`** — your hand-picked `(file, timestamp, duration, label)` rows → a `clips.csv`.
- **`build_v2.py`** — the assembler: builds each "beat" (feathered split / single-person / text card / ending), concatenates them, applies the grade, lays in the (optionally edited) music, and exports an MP4.

## How the magic actually works

The interesting techniques — the **feathered panel glowing out of black**, the **single-person vs split layout**, the **text cards**, the **music edit (cutting/​crossfading sections of a song)**, the **staggered-fade ending**, and the **gotchas** that bit me — are all written up in **[GUIDE.md](GUIDE.md)**.

## Requirements

- `ffmpeg` / `ffprobe` (v8 used here; v4+ fine)
- Python 3
- A font for the text cards (any `.ttf`)

No other dependencies. Runs on a laptop.

## A note on the craft

The code is the *easy* part. The film works because of the **curation** — knowing which 3 seconds out of an hour matter, and pairing them so two kids "grow up together" frame for frame. The scripts just make that curation **fast and repeatable**, and give you pixel-level control over the look.

---

*Made with ffmpeg, Python, and 63 hours of family tapes. 🤍*


