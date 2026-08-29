import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots/continuous_test", exist_ok=True)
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
        
        # Take periodic screenshots so RAF renders
        for sec in range(2, 20, 2):
            page.wait_for_timeout(2000)
            page.screenshot(path=f"screenshots/continuous_test/frame_{sec}s.png")
            print(f"Frame {sec}s captured", flush=True)

        browser.close()

if __name__ == "__main__":
    main()
