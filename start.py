"""Prepare the data, install packages if needed, start the app and open the browser."""
import shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"

def run(cmd, cwd=ROOT):
    if subprocess.run(cmd, cwd=cwd).returncode:
        sys.exit("Start failed. See the message above.")

npm = shutil.which("npm")
if not npm:
    sys.exit("Node.js is not installed. Get the LTS version from https://nodejs.org, then run this again.")
run([sys.executable, str(ROOT / "pipeline" / "build.py")])
if not (WEB / "node_modules" / ".bin" / "vite").exists():
    print("Installing packages (first run only, needs internet)...")
    run([npm, "install"], WEB)
print("Starting. Press Ctrl+C to stop.")
try:
    run([npm, "run", "dev", "--", "--open"], WEB)
except KeyboardInterrupt:
    pass
