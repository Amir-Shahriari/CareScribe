"""Report which of the theme's CSS selectors match nothing in the live DOM.

The stylesheet targets Streamlit's internal `data-testid`s, which change between
releases without notice, and a selector that matches nothing fails silently: the
page still renders, just without the styling. Nothing in the pytest suite renders
CSS, so this is the check to run after any Streamlit upgrade.

    python packaging/check_theme_dom.py            # starts the specimen itself
    python packaging/check_theme_dom.py --shot out.png

It serves `packaging/theme_specimen.py`, opens it in headless Edge or Chrome,
waits for Streamlit's websocket to actually render (a plain `--dump-dom` returns
the empty app skeleton), then runs every selector in the injected stylesheet
through `querySelectorAll`. Selectors that only make sense in an interaction
state (`:hover`, `:focus-visible`, `::selection`, scrollbars) are stripped of
that state before testing, so a rule is judged on whether its element exists.

Stdlib + tornado (a Streamlit dependency), no extra install. Exit status 1 when
any selector is dead.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECIMEN = ROOT / "packaging" / "theme_specimen.py"

BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome", "chromium", "chromium-browser", "msedge",
]

# Selectors that only apply in a state no headless load reaches. They are tested
# with the state removed; what matters is whether the element exists.
_STATEFUL = re.compile(
    r"::?(?:hover|focus-visible|focus-within|focus|active|disabled|checked|"
    r"placeholder|selection|before|after|-webkit-scrollbar(?:-thumb|-track)?(?::hover)?)\b"
)

# `:not(:disabled)` and friends: drop the whole negation, not just the inner
# state, or the probe becomes the invalid `:not()`.
_NOT_STATE = re.compile(r":not\(:(?:disabled|hover|focus|active|checked)\)")

# Only these depend on Streamlit's private DOM, which is what changes across
# releases. Selectors on our own `.cs-*` markup are exercised by the app, not
# by this specimen, and are not judged here.
_STREAMLIT_COUPLED = re.compile(r"data-testid|data-baseweb|\.st[A-Z-]|\.st-key-|\.stApp")

# Rendered only while a script run is in progress (the "running" indicator), so a
# page at rest never contains it. Hidden by the theme; not judged here.
_TRANSIENT = ('stStatusWidget',)

JS_COLLECT = r"""
(() => {
  const out = [];
  for (const sheet of document.styleSheets) {
    let rules;
    try { rules = sheet.cssRules; } catch (e) { continue; }
    const owner = sheet.ownerNode;
    // Only the app's own injected <style>, identified by its tokens.
    if (!owner || !owner.textContent || !owner.textContent.includes('--cs-')) continue;
    const walk = (list) => {
      for (const r of list) {
        if (r.selectorText) out.push(r.selectorText);
        else if (r.cssRules) walk(r.cssRules);
      }
    };
    walk(rules);
  }
  return out;
})()
"""


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _browser() -> str:
    for candidate in BROWSERS:
        if Path(candidate).is_file():
            return candidate
        found = shutil.which(candidate)
        if found:
            return found
    sys.exit("No Edge or Chrome found for headless rendering.")


def _wait_http(url: str, timeout: float) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=2):
                return
        except Exception:  # noqa: BLE001
            time.sleep(0.4)
    raise TimeoutError(url)


class CDP:
    """A minimal Chrome DevTools Protocol client over tornado's websocket."""

    def __init__(self, ws_url: str) -> None:
        from tornado.ioloop import IOLoop
        from tornado.websocket import websocket_connect

        self._loop = IOLoop()
        self._conn = self._loop.run_sync(lambda: websocket_connect(ws_url, max_message_size=64 << 20))
        self._id = 0

    def call(self, method: str, **params):
        self._id += 1
        msg_id = self._id
        self._conn.write_message(json.dumps({"id": msg_id, "method": method, "params": params}))

        async def reply():
            while True:
                raw = await self._conn.read_message()
                if raw is None:
                    raise RuntimeError("devtools connection closed")
                data = json.loads(raw)
                if data.get("id") == msg_id:
                    if "error" in data:
                        raise RuntimeError(data["error"])
                    return data.get("result", {})

        return self._loop.run_sync(reply, timeout=60)

    def eval(self, expression: str):
        res = self.call("Runtime.evaluate", expression=expression, returnByValue=True, awaitPromise=True)
        return res.get("result", {}).get("value")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--shot", help="also save a full-page screenshot here")
    ap.add_argument("--timeout", type=float, default=60.0)
    args = ap.parse_args(argv)

    app_port, dbg_port = _free_port(), _free_port()
    server = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", str(SPECIMEN),
         "--server.address=127.0.0.1", f"--server.port={app_port}",
         "--server.headless=true", "--browser.gatherUsageStats=false"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=ROOT,
    )
    profile = tempfile.mkdtemp(prefix="cs-theme-")
    browser = None
    try:
        _wait_http(f"http://127.0.0.1:{app_port}/_stcore/health", args.timeout)
        browser = subprocess.Popen(
            [_browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
             f"--remote-debugging-port={dbg_port}", f"--user-data-dir={profile}",
             "--window-size=1400,920", f"http://127.0.0.1:{app_port}/"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        _wait_http(f"http://127.0.0.1:{dbg_port}/json/version", args.timeout)
        pages = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{dbg_port}/json").read())
        page = next(p for p in pages if p.get("type") == "page")
        cdp = CDP(page["webSocketDebuggerUrl"])

        # Wait for real content, not the skeleton: the specimen's last widget.
        deadline = time.monotonic() + args.timeout
        while time.monotonic() < deadline:
            ready = cdp.eval(
                "!!document.querySelector('[data-testid=\"stDataFrame\"]') && "
                "!!document.querySelector('[data-testid=\"stTabs\"], [role=\"tablist\"]')"
            )
            if ready:
                break
            time.sleep(0.5)
        else:
            print("FAIL  the specimen never finished rendering")
            return 2
        time.sleep(1.5)  # let late layout settle

        selectors = cdp.eval(JS_COLLECT) or []
        if not selectors:
            print("FAIL  found no theme stylesheet in the page (is theme.inject() running?)")
            return 2

        dead, alive = [], 0
        for group in selectors:
            for sel in (s.strip() for s in group.split(",")):
                if not sel or sel.startswith(":root") or sel in ("html", "body", "*"):
                    continue
                if not _STREAMLIT_COUPLED.search(sel):
                    continue  # our own markup; the specimen need not render it
                if any(t in sel for t in _TRANSIENT):
                    continue  # exists only mid-run; cannot be caught at rest
                probe = _NOT_STATE.sub("", sel)
                probe = _STATEFUL.sub("", probe).strip() or "*"
                n = cdp.eval(f"(() => {{ try {{ return document.querySelectorAll({json.dumps(probe)}).length }} catch (e) {{ return -1 }} }})()")
                if n and n > 0:
                    alive += 1
                else:
                    dead.append((sel, "invalid selector" if n == -1 else "matches nothing"))

        if args.shot:
            # The viewport as launched -- 1400x920, run_app.py's own window. A
            # stretched full-page capture replays the sidebar's open transition
            # and shows its content sliding in from off-screen: an artefact of
            # the capture that looks exactly like a layout bug.
            png = cdp.call("Page.captureScreenshot", format="png")
            Path(args.shot).write_bytes(base64.b64decode(png["data"]))
            print(f"screenshot -> {args.shot}")

        import streamlit
        print(f"streamlit {streamlit.__version__}: {alive} selectors live, {len(dead)} dead")
        for sel, why in dead:
            print(f"  DEAD  {sel}    ({why})")
        return 1 if dead else 0
    finally:
        if browser:
            browser.terminate()
        server.terminate()
        shutil.rmtree(profile, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
