import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots/auth_flow", exist_ok=True)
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
        
        # Intercept ALL facebook calls
        def handle_route(route):
            if "facebook" in route.request.url.lower():
                # print(f"[MOCKED FB] {route.request.url}")
                route.fulfill(
                    status=200,
                    content_type="application/javascript",
                    body="window.FB = { init: function(){}, login: function(cb){cb({status:'unknown'});} };"
                )
            else:
                route.continue_()

        page.route("**/*", handle_route)
        
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}", flush=True))
        page.on("request", lambda req: print(f"[REQ] {req.method} {req.url}", flush=True) if ('auth' in req.url.lower() or 'identity' in req.url.lower() or 'otp' in req.url.lower() or 'firebase' in req.url.lower() or 'api' in req.url.lower()) else None)
        page.on("response", lambda res: print(f"[RES {res.status}] {res.url}", flush=True) if ('auth' in res.url.lower() or 'identity' in res.url.lower() or 'otp' in res.url.lower() or 'firebase' in res.url.lower() or 'api' in res.url.lower()) else None)

        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        
        # Wait until the canvas has rendered (check after 15s)
        page.wait_for_timeout(15000)
        page.screenshot(path="screenshots/auth_flow/01_auth_screen_ready.png")
        print("Auth screen ready captured.", flush=True)
        
        # Helper to click and type
        def test_input(name, text, should_click_continue=True):
            print(f"\n--- Testing: {name} (input='{text}') ---", flush=True)
            # Click on the input box at (250, 566)
            page.mouse.click(250, 566)
            page.wait_for_timeout(300)
            # Select all and delete previous
            page.keyboard.press("Control+A")
            page.keyboard.press("Backspace")
            page.wait_for_timeout(300)
            
            if text:
                page.keyboard.type(text, delay=80)
                page.wait_for_timeout(500)
            
            page.screenshot(path=f"screenshots/auth_flow/{name}_typed.png")
            
            if should_click_continue:
                # Click Continue button at (250, 636)
                page.mouse.click(250, 636)
                page.wait_for_timeout(3000)
                page.screenshot(path=f"screenshots/auth_flow/{name}_after_continue.png")

        # Test Case 1: Empty input & Continue
        test_input("TC01_empty_input", "", should_click_continue=True)
        
        # Test Case 2: Short invalid mobile "12345"
        test_input("TC02_short_mobile_12345", "12345", should_click_continue=True)
        
        # Test Case 3: 9-digit incomplete mobile "987654321"
        test_input("TC03_9digits_mobile", "987654321", should_click_continue=True)
        
        # Test Case 4: Alphabetic characters in mobile input "abcdefghij"
        test_input("TC04_alphabetic_input", "abcdefghij", should_click_continue=True)
        
        # Test Case 5: Special characters "!@#$%^&*()"
        test_input("TC05_special_chars", "!@#$%^&*()", should_click_continue=True)
        
        # Test Case 6: Too long number "987654321012345"
        test_input("TC06_too_long_number", "987654321012345", should_click_continue=True)
        
        # Test Case 7: Spaces "   9876543210   "
        test_input("TC07_spaces_input", "   9876543210   ", should_click_continue=True)

        # Test Case 8: Valid Indian mobile number "9876543210"
        test_input("TC08_valid_indian_mobile", "9876543210", should_click_continue=True)

        browser.close()
        print("Completed all auth flow test scenarios!", flush=True)

if __name__ == "__main__":
    main()
