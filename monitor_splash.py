import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots", exist_ok=True)
    with sync_playwright() as p:
        # Launch with flags for fast rendering and proper webgl
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--enable-unsafe-swiftshader",
                "--disable-web-security",
                "--no-sandbox",
            ]
        )
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}", flush=True))
        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}", flush=True))
        page.on("requestfailed", lambda req: print(f"[REQ FAILED] {req.url} - {req.failure}", flush=True))
        page.on("response", lambda res: print(f"[RES {res.status}] {res.url}", flush=True) if not res.url.endswith(('.png', '.svg', '.jpg', '.woff2', '.ttf')) else None)

        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded", timeout=60000)
        
        for i in range(1, 13):
            page.wait_for_timeout(5000)
            page.screenshot(path=f"screenshots/splash_step_{i*5}s.png")
            print(f"Elapsed: {i*5}s | URL: {page.url} | Title: {page.title()}", flush=True)
            
            # Check if flt-semantics or canvas or text changed
            semantics = page.query_selector_all("flt-semantics, input, button, a")
            if len(semantics) > 0:
                print(f"Found {len(semantics)} interactive elements at {i*5}s!", flush=True)
                for idx, s in enumerate(semantics[:15]):
                    aria = s.get_attribute('aria-label') or ''
                    role = s.get_attribute('role') or ''
                    txt = s.inner_text().strip()
                    if aria or role or txt:
                        print(f"  El {idx}: role='{role}' aria='{aria}' text='{txt}'", flush=True)
                break
                
        browser.close()

if __name__ == "__main__":
    main()
