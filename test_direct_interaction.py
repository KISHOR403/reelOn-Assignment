import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots/direct_auth", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--ignore-gpu-blocklist", "--use-gl=angle", "--use-angle=d3d11", "--no-sandbox"]
        )
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        page.route("**/*facebook*", lambda route: route.fulfill(
            status=200, content_type="application/javascript", body="window.FB = { init: function(){}, login: function(cb){cb({status:'unknown'});} };"
        ))
        
        page.on("request", lambda req: print(f"[REQ] {req.method} {req.url}", flush=True) if ('auth' in req.url.lower() or 'identity' in req.url.lower() or 'otp' in req.url.lower() or 'firebase' in req.url.lower() or 'api' in req.url.lower()) else None)
        page.on("response", lambda res: print(f"[RES {res.status}] {res.url}", flush=True) if ('auth' in res.url.lower() or 'identity' in res.url.lower() or 'otp' in res.url.lower() or 'firebase' in res.url.lower() or 'api' in res.url.lower()) else None)

        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        page.wait_for_timeout(15000)
        
        # Remove splash overlay if still present
        page.evaluate("() => { if (typeof removeSplashFromWeb === 'function') removeSplashFromWeb(); }")
        page.wait_for_timeout(1000)
        
        page.screenshot(path="screenshots/direct_auth/01_splash_removed.png")
        print("Captured 01_splash_removed.png", flush=True)
        
        # Click on the input field at (250, 566)
        print("Clicking input field at (250, 566)...", flush=True)
        page.mouse.click(250, 566)
        page.wait_for_timeout(1000)
        
        # Type valid mobile number
        print("Typing 9876543210...", flush=True)
        page.keyboard.type("9876543210", delay=100)
        page.wait_for_timeout(1500)
        page.screenshot(path="screenshots/direct_auth/02_typed_phone.png")
        print("Captured 02_typed_phone.png", flush=True)
        
        # Click Continue at (250, 636)
        print("Clicking Continue at (250, 636)...", flush=True)
        page.mouse.click(250, 636)
        page.wait_for_timeout(4000)
        page.screenshot(path="screenshots/direct_auth/03_after_continue.png")
        print("Captured 03_after_continue.png", flush=True)

        browser.close()

if __name__ == "__main__":
    main()
