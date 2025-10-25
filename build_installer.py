import os
import subprocess
import sys
import shutil
from pathlib import Path

def run_command(cmd):
    subprocess.run(cmd, shell=True, check=True)

# Step 1: Ensure required packages
print("Installing dependencies...")
run_command(f"{sys.executable} -m pip install watchdog pyinstaller")

# Step 2: Build watcher executable
print("Building watcher.exe...")
run_command("pyinstaller --noconsole --onefile watcher.py")

# Step 3: Build setup executable
print("Building setup.exe...")
run_command("pyinstaller --noconsole --onefile setup.py")

# Step 4: Combine both into a single folder
dist_folder = Path("dist_combined")
dist_folder.mkdir(exist_ok=True)

for exe in ["watcher.exe", "setup.exe"]:
    built_path = Path("dist") / exe
    if built_path.exists():
        shutil.move(str(built_path), dist_folder / exe)

print(f"✅ All executables are in {dist_folder.resolve()}")
print("Next step: We’ll create a combined installer using Inno Setup.")
