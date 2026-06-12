#!/usr/bin/env python
"""Anniversary montage helper - turns long source videos into hand-pickable moments."""
import argparse
import csv
import json
import os
import subprocess

VIDEO_EXTS = {".mp4", ".mov", ".m4v", ".avi", ".mkv", ".wmv", ".mpg", ".mpeg", ".3gp", ".webm", ".mts", ".m2ts"}
FONT = "C\\:/Windows/Fonts/arial.ttf"


def run(cmd, capture=False):
    return subprocess.run(cmd, capture_output=capture, text=True)


def find_videos(folder):
    vids = []
    for root, _, files in os.walk(folder):
        for f in sorted(files):
            if os.path.splitext(f)[1].lower() in VIDEO_EXTS:
                vids.append(os.path.join(root, f))
    return vids


def probe(path):
    cmd = ["ffprobe", "-v", "error", "-print_format", "json",
           "-show_format", "-show_streams", path]
    p = run(cmd, capture=True)
    try:
        data = json.loads(p.stdout)
    except json.JSONDecodeError:
        return (0.0, 0, 0)
    dur = float(data.get("format", {}).get("duration", 0) or 0)
    w = h = 0
    for s in data.get("streams", []):
        if s.get("codec_type") == "video":
            w, h = s.get("width", 0), s.get("height", 0)
            break
    return (dur, w, h)


def hms(seconds):
    seconds = int(seconds)
    return f"{seconds // 3600:02d}:{(seconds % 3600) // 60:02d}:{seconds % 60:02d}"


def cmd_scan(args):
    vids = find_videos(args.folder)
    if not vids:
        print(f"No videos found under {args.folder}")
        return
    total = 0.0
    print(f"{'DURATION':>9}  {'RES':>11}  FILE")
    print("-" * 70)
    for v in vids:
        dur, w, h = probe(v)
        total += dur
        print(f"{hms(dur):>9}  {f'{w}x{h}':>11}  {os.path.relpath(v, args.folder)}")
    print("-" * 70)
    print(f"{len(vids)} videos, total {hms(total)} of footage")


def cmd_sheets(args):
    vids = find_videos(args.folder)
    out_dir = os.path.join(args.folder, "_contact_sheets")
    os.makedirs(out_dir, exist_ok=True)
    per_page = args.cols * args.rows
    for v in vids:
        base = os.path.splitext(os.path.basename(v))[0]
        out_pat = os.path.join(out_dir, f"{base}_sheet_%03d.jpg")
        vf = (
            f"fps=1/{args.interval},scale=360:-1,"
            f"drawtext=fontfile='{FONT}':text='%{{pts\\:hms}}':"
            f"x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6,"
            f"tile={args.cols}x{args.rows}"
        )
        cmd = ["ffmpeg", "-y", "-i", v, "-vf", vf, "-frames:v",
               "100", "-qscale:v", "3", out_pat]
        print(f"Contact sheet: {os.path.basename(v)}  (1 frame / {args.interval}s, {per_page} per page)")
        run(cmd, capture=True)
    print(f"\nDone. Open {out_dir} and skim. Each thumbnail is labeled with its timestamp.")


def cmd_scenes(args):
    vids = find_videos(args.folder)
    out_dir = os.path.join(args.folder, "_scenes")
    os.makedirs(out_dir, exist_ok=True)
    for v in vids:
        base = os.path.splitext(os.path.basename(v))[0]
        cmd = ["ffmpeg", "-i", v, "-filter:v",
               f"select='gt(scene,{args.threshold})',showinfo",
               "-f", "null", "-"]
        p = run(cmd, capture=True)
        times = []
        for line in p.stderr.splitlines():
            if "pts_time:" in line:
                try:
                    t = float(line.split("pts_time:")[1].split()[0])
                    times.append(t)
                except (IndexError, ValueError):
                    pass
        out_txt = os.path.join(out_dir, f"{base}_scenes.txt")
        with open(out_txt, "w") as fh:
            for t in times:
                fh.write(f"{hms(t)}  ({t:.2f}s)\n")
        print(f"{os.path.basename(v):40s}  {len(times):3d} shot changes")
    print(f"\nScene cut lists in {out_dir}.")


def cmd_trim(args):
    out_dir = os.path.join(os.path.dirname(os.path.abspath(args.csv)) or ".", "clips_out")
    os.makedirs(out_dir, exist_ok=True)
    with open(args.csv, newline="") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        print("clips.csv is empty (need header: file,in,out,label)")
        return
    base_dir = args.root if args.root else os.path.dirname(os.path.abspath(args.csv))
    for i, r in enumerate(rows, 1):
        src = r["file"].strip()
        if not os.path.isabs(src):
            src = os.path.join(base_dir, src)
        label = (r.get("label") or f"clip{i:02d}").strip()
        out = os.path.join(out_dir, f"{i:02d}_{label}.mp4")
        _p = lambda t: sum(x * 60**k for k, x in enumerate(reversed([float(v) for v in t.split(":")])))
        dur = max(1, _p(r["out"].strip()) - _p(r["in"].strip()))
        if args.copy:
            cmd = ["ffmpeg", "-y", "-ss", r["in"].strip(), "-i", src,
                   "-t", str(dur), "-c", "copy", out]
        else:
            # -ss BEFORE -i = fast input seek (no full-file decode for deep cuts)
            cmd = ["ffmpeg", "-y", "-ss", r["in"].strip(), "-i", src, "-t", str(dur),
                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                   "-c:a", "aac", "-b:a", "192k", out]
        print(f"[{i}/{len(rows)}] {label}: {r['in']} -> {r['out']}")
        run(cmd, capture=True)
    print(f"\n{len(rows)} clips written to {out_dir}.")


def main():
    ap = argparse.ArgumentParser(description="Anniversary montage helper")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan"); s.add_argument("folder"); s.set_defaults(func=cmd_scan)
    s = sub.add_parser("sheets"); s.add_argument("folder")
    s.add_argument("--interval", type=int, default=10)
    s.add_argument("--cols", type=int, default=6)
    s.add_argument("--rows", type=int, default=8)
    s.set_defaults(func=cmd_sheets)
    s = sub.add_parser("scenes"); s.add_argument("folder")
    s.add_argument("--threshold", type=float, default=0.3)
    s.set_defaults(func=cmd_scenes)
    s = sub.add_parser("trim"); s.add_argument("csv")
    s.add_argument("--root", default=r"C:\Gonzalo\Video Anita 8 años\Footage")
    s.add_argument("--copy", action="store_true")
    s.set_defaults(func=cmd_trim)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()



