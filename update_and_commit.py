from pathlib import Path
from datetime import datetime
import subprocess

FILE = Path("index.html")

content = FILE.read_text()

marker = "<!-- BUILD_TIME -->"
timestamp = f"<!-- BUILD_TIME {datetime.utcnow().isoformat()} -->"

if marker in content:
    content = content.replace(marker, timestamp)
else:
    content = content.split("<!-- BUILD_TIME")[0] + timestamp

FILE.write_text(content)

def run(cmd):
    subprocess.run(cmd, shell=True, check=False)

run("git config user.name 'github-actions[bot]'")
run("git config user.email 'github-actions[bot]@users.noreply.github.com'")
run("git add index.html")
run(f"git commit -m 'Auto image update'")
run("git push")
