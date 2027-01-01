"""Puts new clips into voice/, drops ones no longer used, and lists what is there. Run by .github/workflows/voice.yml."""
import json, pathlib, shutil
ROOT = pathlib.Path(__file__).resolve().parent.parent
want = {l["id"] for l in json.loads((ROOT / "build/voice-lines.json").read_text())}
(ROOT / "voice").mkdir(exist_ok=True); shutil.copy(ROOT / "build/stories.json", ROOT / "voice/stories.json")
for name in ("emma", "heart"):
    out = ROOT / "voice" / name; out.mkdir(exist_ok=True)
    for f in (ROOT / "new" / name).glob("*.mp3"): shutil.move(str(f), out / f.name)
    for f in out.glob("*.mp3"):
        if f.stem not in want: f.unlink()
    have = sorted(f.stem for f in out.glob("*.mp3"))
    (out / "index.json").write_text(json.dumps(have) + "\n"); print(name, len(have), "of", len(want), "clips")
