"""Only the named public assets from the game may enter the Pages artifact."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

source, output = map(Path, sys.argv[1:])
files = """
index.html style.css app.js bible.js controls.js fortress.js links.js personal.js player.js scene.js
books.json trials.json assets/CormorantGaramond-LICENSE.txt assets/CormorantGaramond.ttf
assets/keep.svg assets/parchment.svg
""".split()
digest = hashlib.sha256()
if source.is_symlink() or (source / "assets").is_symlink():
    sys.exit("Expected regular source directories")
for name in sorted(files):
    path = source / name
    if path.is_symlink() or not path.is_file():
        sys.exit(f"Expected regular file: {name}")
    data = path.read_bytes()
    if not data:
        sys.exit(f"Empty file: {name}")
    if name == "bible.js" and data.count(b"'__YVP_DEMO_APP_KEY__'") != 1:
        sys.exit("Missing browser identifier placeholder")
    if name.endswith(".js"):
        subprocess.run(["node", "--check", "-"], input=data, check=True)
    if name.endswith(".json") and not json.loads(data):
        sys.exit(f"Empty JSON: {name}")
    if name == "trials.json" and not json.loads(data).get("trials"):
        sys.exit("Missing trials")
    target = output / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    digest.update(name.encode() + b"\0" + hashlib.sha256(data).digest())

(output / "build.txt").write_text(digest.hexdigest() + "\n")
