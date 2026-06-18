import os, subprocess, glob
PROJ = r"C:\Users\gonza\anniversary-montage"
CO   = os.path.join(PROJ, "clips_out")
SEG  = os.path.join(PROJ, "v2_beats")
TXT  = os.path.join(PROJ, "v2_text")
FONT = "C\\:/Windows/Fonts/arialbd.ttf"
W, H = 1920, 1080
PW, PH = 720, 920          # vertical/portrait panel
LX, RX, PY = 160, 1040, 80 # left x, right x, top y
FEATHER = 40

def scaled_w(ph): return int(round(ph * 16 / 9))
def crop_x(off):
    sw = scaled_w(PH); cx = (sw - PW)/2 + off*(sw/1920.0)
    return int(max(0, min(sw - PW, cx)))
def find(label):
    m = glob.glob(os.path.join(CO, f"*_{label}.mp4")); return m[0] if m else None
def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)
def esc(p): return p.replace("\\","/").replace(":","\\:")

CROP = {"anita_age0_SMILE":220,"gonza_age1_a":-300,"gonza_age1_b":-300,"anita_age2_e":460,
        "anita_age2_anniversary":390,"anita_age3_show":-200,"gonza_age3_a":240,"gonza_age5_e":-150,
        "gonza_age5_c":-250,"anita_age5_YACHT_dream":-50,"anita_age2_b":-350,"anita_age5_r":-100,"gonza_age7_a":250,"gonza_age1_c":350}

PAIRS = [
 ("gonza_age0_a","anita_age0_SMILE",4.0),("gonza_age1_d","anita_age1_a",3.2),
 ("gonza_age1_b","anita_age1_sleepy",4.0),("gonza_age1_a","anita_age1_with_DAD_scene",4.0),
 ("gonza_age1_c","anita_age1_b",3.2),("gonza_age2_HI_must","anita_age2_swimming",4.0),
 ("gonza_age2_must","anita_age2_must",4.0),("gonza_age2_a","anita_age2_b",3.2),
 ("gonza_age2_f","anita_age1_l",3.2),("gonza_age2_b","anita_age2_c",3.2),
 ("gonza_age2_scene","anita_age2_anniversary",4.0),("gonza_age2_c","anita_age2_d",3.2),
 ("gonza_age3_a","anita_age3_show",4.0),("gonza_age3_b","anita_age3_f",3.2),
 ("gonza_age2_h","anita_age4_a",4.0),("gonza_age5_GRAD_must","anita_age5_YACHT_dream",4.0),
 ("gonza_age5_a","anita_age5_q",3.2),("gonza_age5_b","anita_age5_a",6.0),
 ("gonza_age5_e","anita_age5_r",3.2),("gonza_age5_c","anita_age5_c",4.0),
 ("gonza_age5_d","anita_age5_s",3.2),("gonza_age8_b","anita_age6_costume_a",4.0),
 ("gonza_age6_a","anita_age5_e",3.2),("gonza_age7_a","anita_age5_n",3.2),
]
KEEP = {0,3,10,12,15,19,21}
try:
    from text_config import TEXTS  # your personal on-screen text (git-ignored; see text_config.example.py)
except ImportError:
    TEXTS = {
     "open":"When we were little,\nwe hadn't met yet…",
     "mid":"…but life was already\npreparing us for each other.",
     "c1":"Happy anniversary.","c2":"Forever starts soon.","c3":"01.01.26",
    }
TDUR = {"open":3.0,"mid":4.5,"c1":3.2,"c2":3.5,"c3":4.5}

os.makedirs(SEG, exist_ok=True); os.makedirs(TXT, exist_ok=True)
pass  # reuse existing beats

def fade(dur, d=0.4): return f"fade=t=in:st=0:d={d},fade=t=out:st={dur-d:.2f}:d={d}"
def panel_chain(idx, label):  # produce [p{idx}] feathered panel
    cx = crop_x(CROP.get(label,0))
    return (f"[{idx}:v]scale={PW}:{PH}:force_original_aspect_ratio=increase,crop={PW}:{PH}:{cx}:0,setpts=PTS-STARTPTS,setsar=1[v{idx}];"
            f"color=black:s={PW}x{PH}[mb{idx}];color=white:s={PW-2*FEATHER}x{PH-2*FEATHER}[mw{idx}];[mb{idx}][mw{idx}]overlay={FEATHER}:{FEATHER}[mo{idx}];"
            f"[mo{idx}]boxblur={FEATHER}:1,format=gray[mk{idx}];[v{idx}][mk{idx}]alphamerge[p{idx}];")

def render_split(g,a,dur,out):
    gf,af=find(g),find(a)
    if not gf or not af: print("MISS",g if not gf else a); return False
    fc=(panel_chain(0,g)+panel_chain(1,a)+
        f"color=black:s={W}x{H}:d={dur}[bg];[bg][p0]overlay={LX}:{PY}[t1];[t1][p1]overlay={RX}:{PY},{fade(dur)},format=yuv420p[out]")
    return run(["ffmpeg","-y","-ss","0","-i",gf,"-ss","0","-i",af,"-filter_complex",fc,"-map","[out]","-an",
                "-c:v","libx264","-preset","medium","-crf","19","-r","30","-t",str(dur),out]).returncode==0

def render_solo(label,side,dur,out):
    f=find(label)
    if not f: print("MISS",label); return False
    px = LX if side=="L" else RX
    fc=(panel_chain(0,label)+
        f"color=black:s={W}x{H}:d={dur}[bg];[bg][p0]overlay={px}:{PY},{fade(dur)},format=yuv420p[out]")
    return run(["ffmpeg","-y","-ss","0","-i",f,"-filter_complex",fc,"-map","[out]","-an",
                "-c:v","libx264","-preset","medium","-crf","19","-r","30","-t",str(dur),out]).returncode==0

def render_ending(g,a,out):
    gf,af=find(g),find(a)
    if not gf or not af: print("MISS ending"); return False
    dur=7.0
    fc=(panel_chain(0,g)+panel_chain(1,a)+
        "[p0]fade=t=in:st=0:d=0.4,fade=t=out:st=5.2:d=0.5[pf0];"+
        "[p1]fade=t=in:st=0:d=0.4,fade=t=out:st=6.5:d=0.5[pf1];"+
        f"color=black:s={W}x{H}:d={dur}[bg];[bg][pf0]overlay={LX}:{PY}[t1];[t1][pf1]overlay={RX}:{PY},format=yuv420p[out]")
    return run(["ffmpeg","-y","-ss","0","-i",gf,"-ss","0","-i",af,"-filter_complex",fc,"-map","[out]","-an",
                "-c:v","libx264","-preset","medium","-crf","19","-r","30","-t",str(dur),out]).returncode==0

def render_text(key,dur,out):
    lines=TEXTS[key].split("\n")
    fs = 92 if key=="c3" else 70
    lh=int(fs*1.45); n=len(lines); y0=(H-n*lh)//2
    draws=[]
    for i,ln in enumerate(lines):
        tf=os.path.join(TXT,f"{key}_{i}.txt")
        with open(tf,"w",encoding="utf-8",newline="") as fh: fh.write(ln)
        draws.append(f"drawtext=fontfile='{FONT}':textfile='{esc(tf)}':fontcolor=white:fontsize={fs}:x=(w-text_w)/2:y={y0+i*lh}")
    vf=",".join(draws)+f",{fade(dur,0.7)},format=yuv420p"
    return run(["ffmpeg","-y","-f","lavfi","-i",f"color=black:s={W}x{H}:d={dur}:r=30","-vf",vf,
                "-c:v","libx264","-preset","medium","-crf","19",out]).returncode==0

beats=[("text","open",TDUR["open"])]
# --- custom opening (introduce each -> pairs -> mid singles -> bridge); pairs 0-4 retired ---
beats.append(("solo","gonza_age1_d","L",2.7))                              # meet Gonzalo (mom holding)
beats.append(("solo","anita_age0_SMILE","R",2.7))                          # meet Anita (cradle)
beats.append(("split","gonza_age1_c","anita_age1_with_DAD_scene",4.0))     # balloon | bride
beats.append(("split","gonza_age1_b","anita_age1_sleepy",4.0))             # computer | sleeping
beats.append(("solo","anita_age1_f","R",2.0))                              # her solo (walking)
beats.append(("solo","gonza_age2_i","L",2.0))                              # his counterpart (trampoline)
beats.append(("split","gonza_age2_g","anita_age1_b",4.0))                  # bridge to threshold
# --- body unchanged: pairs 5..23 (HI/swimming singles onward) ---
for i,(g,a,d) in enumerate(PAIRS):
    if i < 5: continue
    if i==12: beats.append(("text","mid",TDUR["mid"]))
    if i in KEEP or i%2==0: beats.append(("split",g,a,d))
    else:
        beats.append(("solo",g,"L",max(2.6,d*0.85))); beats.append(("solo",a,"R",max(2.6,d*0.85)))
beats.append(("ending","gonza_age8_c","anita_bride2",7.0))
beats+=[("text","c1",TDUR["c1"]),("text","c2",TDUR["c2"]),("text","c3",TDUR["c3"])]

files=[]; total=0.0
for n,b in enumerate(beats):
    out=os.path.join(SEG,f"{n:03d}.mp4")
    if b[0]=="text": ok=(os.path.exists(out) or render_text(b[1],b[2],out)); dur=b[2]
    elif b[0]=="split": ok=(os.path.exists(out) or render_split(b[1],b[2],b[3],out)); dur=b[3]
    elif b[0]=="ending": ok=(os.path.exists(out) or render_ending(b[1],b[2],out)); dur=b[3]
    else: ok=(os.path.exists(out) or render_solo(b[1],b[2],b[3],out)); dur=b[3]
    if ok: files.append(out); total+=dur
    else: print("FAIL",n,b)
print(f"{len(files)} beats, total ~{total:.0f}s")
lst=os.path.join(SEG,"_list.txt")
with open(lst,"w",encoding="utf-8") as fh:
    for f in files: fh.write("file '"+f.replace("\\","/")+"'\n")
raw=os.path.join(PROJ,"_v2_raw.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",raw])
song=None
for p in [PROJ+r"\edited_us.m4a", PROJ+r"\*.mp3", r"C:\Gonzalo\Video Anita 8*\*.mp3"]:
    h=glob.glob(p)
    if h: song=h[0]; break
grade="curves=r='0/0.04 0.5/0.5 1/0.96':b='0/0.06 1/0.94',eq=saturation=0.9:contrast=1.02,noise=alls=5:allf=t"
final=os.path.join(PROJ,"MONTAGE_V4.mp4")
run(["ffmpeg","-y","-i",raw,"-i",song,"-filter_complex",
     f"[0:v]{grade}[v];[1:a]afade=t=out:st={max(total-3,0):.1f}:d=3,atrim=0:{total:.1f}[a]",
     "-map","[v]","-map","[a]","-c:v","libx264","-preset","medium","-crf","20",
     "-pix_fmt","yuv420p","-movflags","+faststart","-c:a","aac","-b:a","192k","-shortest",final])
print("DONE ->",final)













