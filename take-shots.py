#!/usr/bin/env python3
"""Capture desktop, mobile, banner, and before/after carousel shots."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
SHOTS = ROOT / "shots"
SHOTS.mkdir(exist_ok=True)
BASE = "http://127.0.0.1:8765"

def save(page, name, **kwargs):
    path = SHOTS / name
    page.screenshot(path=str(path), **kwargs)
    print(f"wrote {path} ({path.stat().st_size} bytes)")

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--disable-dev-shm-usage"])

    # Desktop
    desk = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
    desk.goto(f"{BASE}/index.html", wait_until="networkidle")
    desk.wait_for_timeout(800)
    save(desk, "desktop.png")
    save(desk, "desktop-full.png", full_page=True)
    banner = desk.locator("#gift-banner")
    banner.screenshot(path=str(SHOTS / "gift-banner.png"))
    print(f"wrote {SHOTS / 'gift-banner.png'} ({(SHOTS / 'gift-banner.png').stat().st_size} bytes)")
    # Hero including banner + gift card object, useful for the Saturday post
    hero = desk.locator(".gift-banner, header.hero")
    # clip from top through the hero
    box = desk.locator("body").bounding_box()
    desk.screenshot(
        path=str(SHOTS / "gift-banner-hero.png"),
        clip={"x": 0, "y": 0, "width": 1440, "height": 900},
    )
    print(f"wrote {SHOTS / 'gift-banner-hero.png'}")
    desk.close()

    # Mobile
    mob = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=3)
    mob.goto(f"{BASE}/index.html", wait_until="networkidle")
    mob.wait_for_timeout(800)
    save(mob, "mobile.png")
    save(mob, "mobile-full.png", full_page=True)
    mob.close()

    # After carousel slide: mobile-ish portrait of the live sample site
    after = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
    after.goto(f"{BASE}/index.html", wait_until="networkidle")
    after.wait_for_timeout(800)
    save(after, "carousel-after.png")
    after.close()

    # Before carousel slide
    before = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
    before.goto(f"{BASE}/before.html", wait_until="networkidle")
    before.wait_for_timeout(800)
    save(before, "carousel-before.png")
    before.close()

    browser.close()

print("done")
