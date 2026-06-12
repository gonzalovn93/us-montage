# GUIDE — how the montage is actually made

This is the deep-dive companion to the README: the real techniques, the `ffmpeg` filter graphs, and the lessons learned. If you want to **reproduce** the look or **understand** it, start here.

Everything below is plain `ffmpeg` — no editor. The Python is just glue (loops, lists, string-building the filter graphs).

---

## 1. The core idea

A montage is a **sequence of short "beats."** Each beat is one of:

- **split** — two video panels side by side (person A left, person B right)
- **solo** — a single panel floating in black (A on the left, B on the right)
- **text** — a black card with centered words
- **ending** — a split where one panel fades out early and the other keeps playing

Each beat is rendered to its **own MP4** (1920×1080), then they're all **concatenated**, graded, and given a music track. Rendering beats independently keeps each filter graph small and debuggable, and lets you re-render *one* beat without redoing the whole film.

## 2. Making 90 hours searchable (the unlock)

You can't scrub 90 hours. So turn each tape into a **contact sheet**: one thumbnail every N seconds, each stamped with its **timestamp in the source**, tiled into a grid.

```bash
ffmpeg -i tape.mp4 -vf \
 "fps=1/30,scale=360:-1,\
  drawtext=fontfile=arial.ttf:text='%{pts\:hms}':x=6:y=6:fontcolor=yellow:box=1:boxcolor=black@0.6,\
  tile=6x8" \
 -frames:v 100 sheet_%03d.jpg
```

- `fps=1/30` → one frame every 30s
- `drawtext ... %{pts\:hms}` → burn the source timestamp onto each thumbnail
- `tile=6x8` → 48 thumbnails per sheet

Now you skim an hour of tape in ~10 seconds and **write down the timestamps** of the good moments. This single trick is what makes the whole project tractable.

> I (the assistant) "watched" the footage by **reading these JPG contact sheets as images** and reading the burned-in timestamps — that's how clips were located and verified.

## 3. Trimming — cut fast, even deep in a 2-hour tape

Naïve trimming (`-i input -ss 01:48:00 ...`) **decodes from the start** to reach the cut → minutes per clip. The fix is **input seeking** (`-ss` *before* `-i`), which jumps via the index:

```bash
ffmpeg -ss 01:48:26 -i tape.mp4 -t 10 \
  -c:v libx264 -preset veryfast -crf 20 -c:a aac out.mp4
```

`-ss` before `-i` = ~1 second per cut instead of minutes. Re-encoding (not stream-copy) makes the cut **frame-accurate** and gives every clip a **uniform codec/format** so they concatenate cleanly later.

## 4. The feathered panel — the signature look

This is the heart of the aesthetic: a video panel that **glows softly out of black** instead of having a hard rectangular edge. The trick is to build a **soft-edged alpha mask** and merge it onto the clip:

```
# 1. scale the clip to fill the panel box and crop to it
[0:v]scale=720:920:force_original_aspect_ratio=increase,crop=720:920:CX:0,setpts=PTS-STARTPTS[v];

# 2. build a feather mask: white rectangle, smaller than the panel, BLURRED
color=black:s=720x920[mb]; color=white:s=640x840[mw];
[mb][mw]overlay=40:40[m1]; [m1]boxblur=40:1,format=gray[mask];

# 3. merge the mask as the clip's alpha channel
[v][mask]alphamerge[panel];

# 4. composite the panel onto a black canvas
color=black:s=1920x1080[bg]; [bg][panel]overlay=160:80,format=yuv420p[out]
```

Why it works: `boxblur` turns the white rectangle's hard edge into a **gradient**, and `alphamerge` uses that gradient as **transparency** — so the panel's edges dissolve into the black background. Vignette + glow for free.

**Gotchas that cost me time:**
- A filter output can only be consumed **once** — to use the mask for two panels, `split=2` it first.
- Always add `setpts=PTS-STARTPTS` after trimming a clip. Without it the clip's timestamps don't start at 0, and when you overlay it on a fresh black source you get a **black frame** (the clip "hasn't started yet").

## 5. Split vs single-person, and left/right

- **Vertical panels** (portrait, e.g. 720×920) read as more cinematic than near-square ones — you keep the full vertical slice of a horizontal source and crop the sides.
- Keep people on **consistent sides** (A left, B right) for split *and* solo beats — it mirrors the 500 Days credits and stops the eye from getting lost.
- **Per-clip horizontal crop offset**: subjects aren't always centered. A small `crop` x-offset (scaled to the panel) re-centers each one. (Direction is easy to get backwards — verify on a rendered frame.)

## 6. Text cards

Black canvas + `drawtext`. Two real lessons:

- **Render each line as its own `drawtext`** at a computed `y`. If you put `\n` in a `textfile`, some `ffmpeg` builds draw a **tofu box** for the newline character. One drawtext per line avoids it.
- Write the text file as **UTF-8 with `newline=''`** so a Windows `\r` doesn't sneak in (it also renders as a box). Accents (á, é, ñ, …) are fine once the file is clean UTF-8.

Fade each card in and out (`fade=t=in...,fade=t=out...`) so it breathes on the black.

## 7. The vintage grade

One filter chain over the concatenated film:

```
curves=r='0/0.04 0.5/0.5 1/0.96':b='0/0.06 1/0.94',   # warm: lift shadows, pull highlights
eq=saturation=0.9:contrast=1.02,                        # slightly desaturated
noise=alls=5:allf=t                                     # subtle film grain
```

(Skip a global `vignette` if your panels already vignette via the feather mask.)

## 8. Editing the music (cut & crossfade sections of a song)

You can re-arrange a song with `ffmpeg` — e.g. play 0:00→1:38, then jump to 2:01 and run that section under the finale (skipping a repeat verse):

```
[0:a]asplit=2[s0][s1];
[s0]atrim=0:99,asetpts=PTS-STARTPTS[a];        # 0:00 - 1:39
[s1]atrim=121:165,asetpts=PTS-STARTPTS[b];      # 2:01 - 2:45
[a][b]acrossfade=d=1.5:c1=tri:c2=tri[out]       # smooth 1.5s crossfade at the seam
```

`acrossfade` overlaps the two pieces so the cut sounds intentional, not jarring. Then lay that edited track under the video and fade it out at the end.

## 9. The staggered-fade ending

The emotional close: a split where **one panel fades out first** and the **other keeps playing** before it fades. You do it by giving each panel its **own** fade timing before compositing:

```
[p0]fade=t=in:st=0:d=0.4,fade=t=out:st=5.2:d=0.5[pf0];   # left fades at 5.2s
[p1]fade=t=in:st=0:d=0.4,fade=t=out:st=6.5:d=0.5[pf1];   # right keeps going, fades at 6.5s
color=black:s=1920x1080:d=7[bg];
[bg][pf0]overlay=160:80[t1]; [t1][pf1]overlay=1040:80,format=yuv420p[out]
```

Fading a panel's color to black on a black background = it simply dissolves away, leaving the other one alone on screen.

## 10. Rendering, concat & gotchas

- **Concatenate** beats with the concat demuxer (a text file of `file 'beat001.mp4'` lines + `-f concat -c copy`).
- **Final export must be `-pix_fmt yuv420p`** (+ `-movflags +faststart`). The grade filters can leave you in `yuv444p`, which **Windows Movies & TV / many players refuse to open**. Always force 4:2:0 on the final.
- **Never run two `ffmpeg` jobs that write the same output at once** — they corrupt each other (you'll see "Invalid NAL unit" on decode). Build the silent concat first, then do the slow final encode as **one** job.
- The grain filter inflates bitrate; expect a chunky file. Re-encode a smaller copy for sharing.

## 11. Lessons / what mattered most

1. **Curation > code.** The film lands because of *which* 3 seconds you pick and *how* you pair ages — not the filters.
2. **Contact sheets are the unlock.** Without timestamped thumbnails, 90 hours is unsearchable.
3. **Render in small beats.** Independent beat files = fast iteration; re-render one shot, not the movie.
4. **Verify on frames.** Pull a JPG from the output and actually look — crop directions, centering, and timing are easy to get wrong on paper.
5. **Keep people on their side.** Consistent left/right is what makes it feel like *(500) Days*.

---

*Tools: `ffmpeg`, `ffprobe`, Python 3. No paid software, no GUI editor.*
