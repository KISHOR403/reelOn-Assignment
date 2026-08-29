import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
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

        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        
        print("Polling for splash transition...", flush=True)
        for t in range(1, 35):
            page.wait_for_timeout(1000)
            status = page.evaluate("""() => {
                const splash = document.getElementById('splash-branding');
                const fView = document.querySelector('flutter-view');
                const glass = document.querySelector('flutter-view flt-glass-pane');
                return {
                    splashPresent: !!splash,
                    splashHidden: splash ? splash.getAttribute('aria-hidden') : null,
                    splashOpacity: splash ? window.getComputedStyle(splash).opacity : null,
                    splashDisplay: splash ? window.getComputedStyle(splash).display : null,
                    fViewPresent: !!fView,
                    glassPresent: !!glass
                };
            }""")
            if t % 5 == 0:
                print(f"Time {t}s: {status}", flush=True)
                
        page.screenshot(path="screenshots/tested_flows/polled_state_35s.png")
        print("Captured polled_state_35s.png", flush=True)
        browser.close()

if __name__ == "__main__":
    main()
