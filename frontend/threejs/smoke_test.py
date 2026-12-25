"""Headless Chromium smoke test for the built OXYGEN Forge Three.js editor."""
from __future__ import annotations
import json
import subprocess
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
server = subprocess.Popen(
    ["npm", "run", "dev", "--", "--host", "127.0.0.1", "--port", "4179", "--strictPort"],
    cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT,
)
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 1000}, accept_downloads=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        for attempt in range(40):
            try:
                page.goto("http://127.0.0.1:4179", wait_until="networkidle", timeout=5000)
                break
            except Exception:
                if attempt == 39:
                    raise
                time.sleep(.5)
        page.locator("#viewport canvas").wait_for()
        assert page.locator("#char-name").input_value() == "Oxygen Hero"
        page.locator("#add-character").click()
        assert page.locator("#char-name").input_value() == "Character 2"
        page.locator("#hair").select_option("none")
        page.locator("#environment").select_option("night")
        page.locator("#auto-frame").click()
        with page.expect_download() as download_info:
            page.locator("#save-project").click()
        download = download_info.value
        target = Path("/tmp") / download.suggested_filename
        download.save_as(target)
        payload = json.loads(target.read_text())
        assert len(payload["characters"]) == 2
        assert payload["characters"][1]["hair"] == "none"
        assert payload["environment"] == "night"
        assert not errors, errors
        page.screenshot(path="/tmp/oxygen-forge-threejs-browser.png", full_page=True)
        browser.close()
finally:
    server.terminate()
    try:
        server.wait(timeout=5)
    except subprocess.TimeoutExpired:
        server.kill()
print("OXYGEN_THREEJS_CHROMIUM_BROWSER_SMOKE_OK")
