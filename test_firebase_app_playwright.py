import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--ignore-gpu-blocklist",
                "--use-gl=angle",
                "--use-angle=d3d11",
                "--enable-gpu-rasterization",
                "--no-sandbox",
            ]
        )
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}", flush=True))
        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}", flush=True))
        page.on("response", lambda res: print(f"[RES {res.status}] {res.url}", flush=True) if 'api' in res.url or 'identity' in res.url or 'auth' in res.url or 'firestore' in res.url else None)

        print("Navigating to https://reelon-dts-staging.web.app/ ...", flush=True)
        page.goto("https://reelon-dts-staging.web.app/", wait_until="domcontentloaded", timeout=60000)
        
        for i in range(1, 6):
            page.wait_for_timeout(4000)
            page.screenshot(path=f"screenshots/firebase_step_{i*4}s.png")
            print(f"Elapsed: {i*4}s | URL: {page.url} | Title: {page.title()}", flush=True)
            
        page.screenshot(path="screenshots/firebase_app_loaded.png")
        browser.close()

if __name__ == "__main__":
    main()
