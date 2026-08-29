import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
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
        
        # Intercept FB
        def handle_route(route):
            if "facebook" in route.request.url.lower():
                route.fulfill(
                    status=200,
                    content_type="application/javascript",
                    body="window.FB = { init: function(){}, login: function(cb){cb({status:'unknown'});} };"
                )
            else:
                route.continue_()

        page.route("**/*", handle_route)
        
        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        
        # Wait 15s for the app to finish loading and transition from splash
        page.wait_for_timeout(15000)
        
        page.screenshot(path="screenshots/auth_flow/verify_loaded.png")
        print("Captured verify_loaded.png", flush=True)
        
        # Now click at the input field (250, 566)
        print("Clicking input field at (250, 566)...", flush=True)
        page.mouse.click(250, 566)
        page.wait_for_timeout(1000)
        
        # Type mobile number
        print("Typing 9876543210...", flush=True)
        page.keyboard.type("9876543210", delay=100)
        page.wait_for_timeout(2000)
        page.screenshot(path="screenshots/auth_flow/verify_typed.png")
        print("Captured verify_typed.png", flush=True)
        
        # Click Continue button at (250, 636)
        print("Clicking Continue button at (250, 636)...", flush=True)
        page.mouse.click(250, 636)
        page.wait_for_timeout(4000)
        page.screenshot(path="screenshots/auth_flow/verify_after_continue.png")
        print("Captured verify_after_continue.png", flush=True)

        browser.close()

if __name__ == "__main__":
    main()
