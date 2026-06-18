# (500) Days "Us"-style split-screen montage -- v1 (explicit pairing + per-clip crop offsets).
import os, subprocess, glob

PROJ  = r"C:\Users\gonza\anniversary-montage"
CLIPS = os.path.join(PROJ, "clips_out")
SEG   = os.path.join(PROJ, "montage_segments")
SONG_GLOBS = [PROJ + r"\*.mp3", r"C:\Gonzalo\Video Anita 8*\*.mp3",
              PROJ + r"\*.m4a", r"C:\Gonzalo\Video Anita 8*\*.m4a", PROJ + r"\*.wav"]
W, H = 1920, 1080
HALF = W // 2
CX = (W - HALF) // 2   # default crop x = 480

# (gonza_label, anita_label, seconds)
PAIRS = [
 ("gonza_age0_a",        "anita_age0_SMILE",        4.0),
 ("gonza_age1_a",        "anita_age1_sleepy",       4.0),
 ("gonza_age1_d",        "anita_age1_a",            3.2),
 ("gonza_age1_b",        "anita_age1_with_DAD_scene",4.0),
 ("gonza_age1_c",        "anita_age1_b",            3.2),
 ("gonza_age2_HI_must",  "anita_age2_swimming",     4.0),
 ("gonza_age2_must",     "anita_age2_must",         4.0),
 ("gonza_age2_a",        "anita_age2_b",            3.2),
 ("gonza_age2_f",        "anita_age2_e",            3.2),
 ("gonza_age2_b",        "anita_age2_c",            3.2),
 ("gonza_age2_scene",    "anita_age2_anniversary",  4.0),
 ("gonza_age2_c",        "anita_age2_d",            3.2),
 ("gonza_age3_a",        "anita_age3_show",         4.0),
 ("gonza_age3_b",        "anita_age3_f",            3.2),
 ("gonza_age2_d",        "anita_age4_a",            4.0),
 ("gonza_age5_GRAD_must","anita_age5_YACHT_dream",  4.0),
 ("gonza_age5_a",        "anita_age5_q",            3.2),
 ("gonza_age5_b",        "anita_age5_a",            6.0),
 ("gonza_age5_e",        "anita_age5_r",            3.2),
 ("gonza_age5_c",        "anita_age5_c",            4.0),
 ("gonza_age5_d",        "anita_age5_s",            3.2),
 ("gonza_age6_GOOOOL",   "anita_age6_costume_a",    4.0),
 ("gonza_age6_a",        "anita_age6_costume_b",    3.2),
 ("gonza_age7_a",        "anita_age6_costume_c",    3.2),
]
# per-clip horizontal crop offset (px from center; negative=show more left, positive=more right)
CROP = {
 "anita_age0_SMILE":  220,
 "gonza_age1_a":     -300,
 "gonza_age1_b":     -300,
 "anita_age2_e":      460,
 "anita_age2_anniversary": 390,
 "anita_age3_show":  -200,
 "gonza_age3_a":      240,
 "gonza_age5_e":     -150,
 "gonza_age5_c":      120,
 "anita_age5_YACHT_dream": 180,
}
def cropx(label):
    return max(0, min(W - HALF, CX + CROP.get(label, 0)))

def find(label):
    m = glob.glob(os.path.join(CLIPS, f"*_{label}.mp4"))
    return m[0] if m else None
def run(cmd): subprocess.run(cmd, capture_output=True, text=True)

os.makedirs(SEG, exist_ok=True)
for old in glob.glob(os.path.join(SEG, "*.mp4")):
    try: os.remove(old)
    except OSError: pass
segs, total = [], 0.0
for idx, (gl, al, dur) in enumerate(PAIRS, 1):
    g, a = find(gl), find(al)
    if not g or not a:
        print("  MISSING:", gl if not g else al); continue
    gx, ax = cropx(gl), cropx(al)
    out = os.path.join(SEG, f"{idx:02d}_{gl.split('_')[1]}.mp4")
    fc = (f"[0:v]trim=0:{dur},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,"
          f"crop={HALF}:{H}:{gx}:0,setsar=1[l];"
          f"[1:v]trim=0:{dur},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,"
          f"crop={HALF}:{H}:{ax}:0,setsar=1[r];[l][r]hstack=inputs=2[v]")
    run(["ffmpeg","-y","-i",g,"-i",a,"-filter_complex",fc,"-map","[v]","-an",
         "-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-r","30",out])
    segs.append(out); total += dur
print(f"  {len(segs)} segments, ~{total:.0f}s")

lst = os.path.join(SEG, "_list.txt")
with open(lst, "w", encoding="utf-8") as f:
    for s in segs: f.write("file '" + s.replace("\\","/") + "'\n")
raw = os.path.join(PROJ, "_montage_raw.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",raw])
song = None
for p in SONG_GLOBS:
    hit = glob.glob(p)
    if hit: song = hit[0]; break
grade = ("curves=r='0/0.04 0.5/0.5 1/0.96':b='0/0.06 1/0.94',"
         "eq=saturation=0.88:contrast=1.03,vignette=PI/5,noise=alls=6:allf=t")
final = os.path.join(PROJ, "MONTAGE_v1.mp4")
if song:
    print("  song:", os.path.basename(song))
    run(["ffmpeg","-y","-i",raw,"-i",song,"-filter_complex",
         f"[0:v]{grade}[v];[1:a]afade=t=out:st={max(total-3,0):.1f}:d=3,atrim=0:{total:.1f}[a]",
         "-map","[v]","-map","[a]","-c:v","libx264","-preset","slow","-crf","19",
         "-pix_fmt","yuv420p","-movflags","+faststart","-c:a","aac","-b:a","192k","-shortest",final])
else:
    run(["ffmpeg","-y","-i",raw,"-vf",grade,"-c:v","libx264","-preset","slow","-crf","19",
         "-pix_fmt","yuv420p","-movflags","+faststart","-an",final])
print("DONE ->", final)




