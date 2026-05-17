# Builds all exes and places them in the root folder

import sys
import subprocess
import shutil
from pathlib import Path

# get correct src folder whether running as script or exe
if getattr(sys, 'frozen', False):
    SRC = Path(sys.executable).parent
else:
    SRC = Path(__file__).parent

ROOT = SRC.parent
DIST = SRC / "dist"

scripts = [
    SRC / "main.py",
    SRC / "sort_now.py",
    SRC / "ui" / "ui.py",
]

for script in scripts:
    print(f"Building {script.name}...")
    subprocess.run([
        "python", "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--distpath", str(DIST),
        str(script)
    ])

# move exes to root
print("Moving exes to root...")
for exe in DIST.glob("*.exe"):
    dest = ROOT / exe.name
    shutil.move(str(exe), str(dest))
    print(f"Moved {exe.name} to root")

print("Done!")