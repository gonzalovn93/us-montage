# Anniversary Montage - the (500) Days of Summer "Us" look

## The concept
Two lives growing up IN PARALLEL, converging. The device is the split-screen
pairing - you on one side, Anita on the other, at the same ages - cut to the rise
and fall of Regina Spektor's "Us," with a warm faded home-video grain. Near the end,
the two halves merge into one full-frame (you together). That merge is the payoff.

## Step 1 - Make footage findable (automated)
    python montage_helper.py scan   "C:\Gonzalo\Video Anita 8 anos\Footage"
    python montage_helper.py sheets "C:\Gonzalo\Video Anita 8 anos\Footage"
    python montage_helper.py scenes "C:\Gonzalo\Video Anita 8 anos\Footage"
Open _contact_sheets. Each thumbnail is labeled with its source timestamp. For each
moment you love, add a row to clips.csv. Keep clips SHORT - 2 to 5 seconds.

## Step 2 - Cut the clips (automated)
    python montage_helper.py trim clips.csv
Clean uniform clips land in clips_out\. (--copy = faster, less frame-precise.)

## Step 3 - Assemble (by hand) in CapCut or DaVinci Resolve (free, recommended)
1. Drop the song FIRST. Build to "Us." Mark beats / the swell - best pairings land there.
2. Split-screen: two video tracks, crop/position one clip left half, one right half.
   Pair matching ages: your age 4 <-> her age 4.
3. Order by age: babies -> toddlers -> kids -> teens. The arc IS the story.
4. Cut on the beat. Quicken pace as the song builds.
5. The merge: drop split, go full-frame to footage of you two TOGETHER.
6. Vintage grade: warm, lifted blacks, soft grain, gentle vignette. Apply consistently.
7. End card: recent photo + "Happy 8 years" / a date.

## Tips
- 60-90 seconds total is plenty (a verse + chorus).
- One-click stabilization for shaky clips. Mute source audio; the song carries it.
- These tapes have recorded-TV junk at the tails - skip it.
- Export 1080p; watch start-to-finish once before calling it done.
