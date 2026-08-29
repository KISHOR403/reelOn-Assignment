import os
import sys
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
                "--no-sandbox",
            ]
        )
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        # Intercept and mock facebook sdk so it doesn't fail/hang
        def handle_route(route):
            if "facebook" in route.request.url:
                print(f"[MOCKED ROUTE] {route.request.url}", flush=True)
                route.fulfill(
                    status=200,
                    content_type="application/javascript",
                    body="""
                    window.FB = {
                        init: function(opts) { console.log('FB.init called with', opts); },
                        login: function(cb) { cb({status: 'unknown'}); },
                        getLoginStatus: function(cb) { cb({status: 'unknown'}); }
                    };
                    """
                )
            else:
                route.continue_()

        page.route("**/*", handle_route)
        
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}", flush=True))
        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}", flush=True))

        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded", timeout=60000)
        
        for i in range(1, 10):
            page.wait_for_timeout(3000)
            page.screenshot(path=f"screenshots/mocked_fb_step_{i*3}s.png")
            print(f"Elapsed: {i*3}s | URL: {page.url} | Title: {page.title()}", flush=True)

        browser.close()

if __name__ == "__main__":
    main()
