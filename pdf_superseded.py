"""
F.O.C.U.S.(c) - keep only the newest PDF of each kind in the project folder | Jachbit 2026

After a generator writes a new timestamped PDF (e.g. FOCUS_Reversal_CheatSheet_20261127_131241.pdf),
retire_older(out) moves every OLDER PDF with the same name (only the timestamp differs) into the
"superceded PDF" folder next to it. Nothing is deleted or overwritten; a file already in that
folder under the same name gets a numbered copy instead.
"""
import os
import re
import shutil

FOLDER = "superceded PDF"
_TS = re.compile(r"^(?P<base>.+)_\d{8}_\d{6}\.pdf$", re.IGNORECASE)


def retire_older(out_path):
    """Move the older timestamped copies of out_path's PDF into 'superceded PDF'. Returns the moved names."""
    here, name = os.path.split(os.path.abspath(out_path))
    m = _TS.match(name)
    if not m:
        return []
    base = m.group("base")
    dest = os.path.join(here, FOLDER)
    moved = []
    for f in os.listdir(here):
        fm = _TS.match(f)
        if not fm or fm.group("base") != base or f == name:
            continue
        os.makedirs(dest, exist_ok=True)
        target = os.path.join(dest, f)
        n = 1
        while os.path.exists(target):
            stem, ext = os.path.splitext(f)
            target = os.path.join(dest, f"{stem}_{n}{ext}")
            n += 1
        shutil.move(os.path.join(here, f), target)
        moved.append(f)
    if moved:
        print(f"  moved {len(moved)} older copy(ies) to '{FOLDER}': " + ", ".join(sorted(moved)))
    return moved
