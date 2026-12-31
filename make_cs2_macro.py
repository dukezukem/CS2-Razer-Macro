#!/usr/bin/env python3
"""Build Razer Synapse macros (XML) that pull down the spray of CS2 guns.

The spray patterns come from the CS2 game files: per-bullet stick points in
degrees (x = left, y = up) for every weapon with a fixed pattern, built with the
open-source model from github.com/akiver/cs-spray-patterns (verified against CS2
demos). CS2 has a fixed pattern per weapon, so the same file works every time.

The macro holds the left mouse button for one full magazine and moves the mouse
along the gun's spray pattern. The pull is in mouse counts, so it depends on
your in-game sensitivity (Counter-Strike: 1 count = 0.022 degrees x sensitivity).
Pass --sens with your in-game sensitivity. Use --strength to fine-tune.

Usage
-----
  python3 make_cs2_macro.py --weapon ak47                     # one file, Synapse 4, sens 1.0
  python3 make_cs2_macro.py --weapon m4a1 --sens 1.5 --out my_m4a4.xml
  python3 make_cs2_macro.py --weapon m4a1_silencer --version 3
  python3 make_cs2_macro.py --all --outdir CS2_Macros         # every gun, Synapse 4 and 3
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_macro import STEP_MS, move_points, pretty, syn3_xml, syn4_xml  # noqa: E402

with open(os.path.join(HERE, "cs2_patterns.json"), encoding="utf-8") as f:
    WEAPONS = {w["key"]: w for w in json.load(f)}

# CS2: one mouse count turns the aim 0.022 degrees at in-game sensitivity 1.0.
DEG_PER_COUNT_SENS_1 = 0.022


def pull_path(pts, counts_per_deg, cycle_ms):
    """Mouse path as [(t_ms, x, y), ...]; x/y are cumulative counts from the start.

    pts are landing points in degrees (x = left, y = up). To cancel a landing
    point the mouse moves the other way: right by +x, down by +y (screen counts).
    The move from point i-1 to point i runs during the interval before shot i.
    """
    k = counts_per_deg
    shots = len(pts)
    corr = [(x * k, y * k) for x, y in pts]
    interval = float(cycle_ms)
    total_ms = int(round(shots * interval))  # hold through the last shot
    path = []
    t = 0
    while t <= total_ms:
        if t < (shots - 1) * interval:
            idx = int(t // interval)
            f = (t - idx * interval) / interval
            x0, y0 = corr[idx]
            x1, y1 = corr[idx + 1]
            x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        else:
            x, y = corr[-1]
        path.append((t, x, y))
        t += STEP_MS
    return path


def default_filename(key, version):
    return f"CS2_{WEAPONS[key]['short']}_NoRecoil_Synapse{version}.xml"


def build(key, version, counts_per_deg, strength, name=None):
    """Return (filename, xml_text, info_line) for one macro."""
    w = WEAPONS[key]
    pts = w["pts"]
    shots = w["shots"]
    if name is None:
        name = f"CS2 {w['name']} NoRecoil"
    path = pull_path(pts, counts_per_deg * strength, w["cycle_ms"])
    points = move_points(path)
    hold_ms = int(path[-1][0])
    macro = syn4_xml(name, points, hold_ms) if version == 4 else syn3_xml(name, points, hold_ms)
    end = path[-1]
    info = (f"{w['name']}: {shots} shots, {w['cycle_ms']} ms per shot, {hold_ms} ms hold, "
            f"{len(points)} move points, pull X={round(end[1])} Y={round(end[2])} counts (down)")
    return default_filename(key, version), pretty(macro), info


def main():
    ap = argparse.ArgumentParser(description="Build CS2 recoil macros for Razer Synapse.")
    ap.add_argument("--weapon", choices=list(WEAPONS), default="ak47", help="Weapon key (default ak47)")
    ap.add_argument("--version", type=int, choices=[3, 4], default=4, help="Synapse version (default 4)")
    ap.add_argument("--sens", type=float, default=1.0, help="In-game Counter-Strike sensitivity (default 1.0)")
    ap.add_argument("--dpi", type=float, default=800, help="Mouse DPI, only used with --cm360 (default 800)")
    ap.add_argument("--cm360", type=float, default=None,
                    help="Optional: cm of mouse travel for a 360 turn; overrides --sens")
    ap.add_argument("--strength", type=float, default=1.0, help="Pull strength multiplier (default 1.0; try 0.8-1.2)")
    ap.add_argument("--name", default=None, help="Macro name shown in Synapse")
    ap.add_argument("--out", default=None, help="Output file name (default CS2_<Gun>_NoRecoil_Synapse<ver>.xml)")
    ap.add_argument("--all", action="store_true", help="Build every weapon for Synapse 4 and 3 into --outdir")
    ap.add_argument("--outdir", default="CS2_Macros", help="Folder for --all (default CS2_Macros)")
    a = ap.parse_args()

    if a.cm360 is not None:
        counts_per_deg = a.dpi * a.cm360 / 2.54 / 360.0
    else:
        counts_per_deg = 1.0 / (DEG_PER_COUNT_SENS_1 * a.sens)

    jobs = []
    if a.all:
        for key in WEAPONS:
            for version in (4, 3):
                folder = os.path.join(a.outdir, "Synapse4" if version == 4 else "Synapse3")
                jobs.append((key, version, os.path.join(folder, default_filename(key, version))))
    else:
        jobs.append((a.weapon, a.version, a.out or default_filename(a.weapon, a.version)))

    for key, version, out in jobs:
        fname, text, info = build(key, version, counts_per_deg, a.strength, a.name)
        folder = os.path.dirname(out)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print(f"Wrote {out}: Synapse {version}, {info}; strength={a.strength}")
    if a.all:
        print(f"Done: {len(jobs)} files in {a.outdir}")


if __name__ == "__main__":
    main()
