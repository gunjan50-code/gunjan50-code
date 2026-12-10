"""Render the SVG cards that embed pictures (banner, About, Education) into
animated WebP files. GitHub blocks pictures inside SVGs, but shows WebP fine.

Needs Playwright and Microsoft Edge:  pip install playwright
Run after make_art.py:               python scripts/render_webp.py
"""
import io
import os
import re

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
CARDS = ["hero", "about", "journey"]
LOOP_MS = 12000   # every float/glow animation is stretched to this, so the loop is seamless
FPS = 12
SCALE = 1.5       # render sharper than 1x so it looks crisp on retina screens

FREEZE = """t => {
  for (const a of document.getAnimations()) {
    const timing = a.effect.getTiming();
    if (timing.iterations === Infinity) {
      a.effect.updateTiming({ duration: %d });
      a.pause(); a.currentTime = t;
    } else { a.finish(); }
  }
}""" % LOOP_MS


def render(page, name):
    path = os.path.join(ASSETS, name + ".svg")
    with open(path, encoding="utf-8") as f:
        w, h = map(int, re.search(r'width="(\d+)" height="(\d+)"', f.read()).groups())
    page.set_viewport_size({"width": w, "height": h})
    page.goto("file:///" + path.replace("\\", "/"))
    page.wait_for_timeout(300)
    frames = []
    n = LOOP_MS * FPS // 1000
    for i in range(n):
        page.evaluate(FREEZE, i * LOOP_MS / n)
        png = page.screenshot(omit_background=True)
        frames.append(Image.open(io.BytesIO(png)).convert("RGBA"))
    out = os.path.join(ASSETS, name + ".webp")
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=1000 // FPS,
                   loop=0, quality=82, method=6, lossless=False)
    print(f"{name}.webp  {os.path.getsize(out) // 1024} KB  {len(frames)} frames")


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge")
        page = browser.new_page(device_scale_factor=SCALE)
        for card in CARDS:
            render(page, card)
        browser.close()
