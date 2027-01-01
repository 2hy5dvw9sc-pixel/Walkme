"""Records every phrase with Kokoro, a free AI voice model (Apache 2.0). Run by .github/workflows/voice.yml: make_voice.py emma"""
import json, pathlib, sys
import numpy as np
from kokoro import KPipeline
from voice_clean import clean, write
ROOT = pathlib.Path(__file__).resolve().parent.parent
VOICES = {"emma": ("b", "bf_emma"), "heart": ("a", "af_heart")}
lines = json.loads((ROOT / "build/voice-lines.json").read_text())
for name in sys.argv[1:]:
    lang, voice = VOICES[name]; out = ROOT / "voice" / name; out.mkdir(parents=True, exist_ok=True)
    want, done = {l["id"] for l in lines}, []
    for f in out.glob("*.mp3"):
        if f.stem not in want: f.unlink()
    pipe = KPipeline(lang_code=lang, repo_id="hexgrad/Kokoro-82M")
    for l in lines:
        mp3 = out / (l["id"] + ".mp3")
        if not mp3.exists():
            try:
                a = np.concatenate([np.asarray(x[2]) for x in pipe(l["text"], voice=voice, speed=0.95)])
                loud = np.where(np.abs(a) > 0.01)[0]
                a = a[max(0, loud[0] - 1200): loud[-1] + 3600]
                n = 240; a[:n] *= np.linspace(0, 1, n); a[-n:] *= np.linspace(1, 0, n)
                rms = np.sqrt(np.mean(a[np.abs(a) > 0.02] ** 2)); a = a * (0.11 / rms); a = a / max(1, np.abs(a).max() / 0.95)
                write(mp3, clean(a, l["text"])[0])
            except Exception as e:                      # one odd phrase must not stop the rest: the phone's voice reads it instead
                print("skipped:", l["text"][:80], "|", e); continue
        done.append(l["id"])
    (out / "index.json").write_text(json.dumps(sorted(done)) + "\n")
    print(name, len(done), "of", len(lines), "clips")
