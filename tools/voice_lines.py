"""Collects every phrase Walkme can say for the towns in tools/areas.json, by running the app itself.

Writes build/voice-lines.json and voice/stories.json (the exact wording that was recorded).
"""
import functools, http.server, json, pathlib, sys, threading
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def collect(setup=None):
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_context(user_agent="WalkmeVoiceRecorder/1.0 (https://github.com/2hy5dvw9sc-pixel/Walkme)").new_page()
        pg.set_default_timeout(600000)
        if setup: setup(pg)
        pg.goto(f"http://127.0.0.1:{srv.server_port}/index.html", wait_until="load")
        out = pg.evaluate("a => walkme.lines(a)", json.loads((ROOT / "tools/areas.json").read_text()))
        b.close()
    srv.shutdown(); return out
if __name__ == "__main__":
    out = collect(); print("\n".join(out["log"]))
    if not out["stories"]["places"]: sys.exit("No places came back from Wikipedia, so nothing was changed.")
    (ROOT / "build").mkdir(exist_ok=True); (ROOT / "voice").mkdir(exist_ok=True)
    (ROOT / "build/voice-lines.json").write_text(json.dumps(out["lines"], indent=0, ensure_ascii=False) + "\n")
    (ROOT / "tools/sources.json").write_text(json.dumps(out["sources"], indent=0, ensure_ascii=False) + "\n")
    (ROOT / "voice/stories.json").write_text(json.dumps(out["stories"], ensure_ascii=False) + "\n")
    print(len(out["lines"]), "phrases,", sum(len(l["text"]) for l in out["lines"]), "characters")
