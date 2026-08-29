import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots/auth_execution", exist_ok=True)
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
        
        # Intercept FB to prevent hang
        page.route("**/*facebook*", lambda route: route.fulfill(
            status=200, content_type="application/javascript", body="window.FB={init:()=>{},login:()=>{}};"
        ))
        
        # Track all network requests
        network_logs = []
        def log_req(req):
            if not req.url.endswith(('.png', '.svg', '.jpg', '.woff2', '.ttf', '.wasm', '.js', '.otf')):
                entry = f"[REQ] {req.method} {req.url}"
                print(entry, flush=True)
                network_logs.append(entry)
                
        def log_res(res):
            if not res.url.endswith(('.png', '.svg', '.jpg', '.woff2', '.ttf', '.wasm', '.js', '.otf')):
                entry = f"[RES {res.status}] {res.url}"
                print(entry, flush=True)
                network_logs.append(entry)

        page.on("request", log_req)
        page.on("response", log_res)
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}", flush=True))

        print("--- STEP 0: Loading App ---", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        page.wait_for_timeout(14000) # Wait for Flutter UI to fully render
        
        page.screenshot(path="screenshots/auth_execution/00_auth_initial_view.png")
        print("Initial Auth View captured.", flush=True)
        
        # Scenario 1: Verify Initial State
        print("\n--- Scenario 1: Initial State & Empty Input ---", flush=True)
        page.mouse.click(250, 636) # Click continue when empty
        page.wait_for_timeout(1000)
        page.screenshot(path="screenshots/auth_execution/01_empty_continue_clicked.png")
        
        # Scenario 2: Short Mobile Number "12345"
        print("\n--- Scenario 2: Short Mobile Number '12345' ---", flush=True)
        page.mouse.click(250, 566)
        page.wait_for_timeout(500)
        page.keyboard.type("12345", delay=80)
        page.wait_for_timeout(1000)
        page.screenshot(path="screenshots/auth_execution/02_short_mobile_12345.png")
        page.mouse.click(250, 636) # Click Continue
        page.wait_for_timeout(1000)
        page.screenshot(path="screenshots/auth_execution/02b_short_mobile_continue_clicked.png")
        
        # Clear field (select all and backspace)
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        page.wait_for_timeout(500)
        
        # Scenario 3: Alphabetic characters "abcdef"
        print("\n--- Scenario 3: Alphabetic Characters 'abcdef' ---", flush=True)
        page.mouse.click(250, 566)
        page.keyboard.type("abcdef", delay=80)
        page.wait_for_timeout(1000)
        page.screenshot(path="screenshots/auth_execution/03_alphabetic_input.png")
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        page.wait_for_timeout(500)

        # Scenario 4: Special Characters "!@#$%^&*"
        print("\n--- Scenario 4: Special Characters '!@#$%^&*' ---", flush=True)
        page.mouse.click(250, 566)
        page.keyboard.type("!@#$%^&*", delay=80)
        page.wait_for_timeout(1000)
        page.screenshot(path="screenshots/auth_execution/04_special_characters_input.png")
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        page.wait_for_timeout(500)

        # Scenario 5: Valid Email "test.actor@example.com"
        print("\n--- Scenario 5: Valid Email 'test.actor@example.com' ---", flush=True)
        page.mouse.click(250, 566)
        page.keyboard.type("test.actor@example.com", delay=80)
        page.wait_for_timeout(1000)
        page.screenshot(path="screenshots/auth_execution/05_valid_email_entered.png")
        page.mouse.click(250, 636) # Click Continue
        page.wait_for_timeout(3000)
        page.screenshot(path="screenshots/auth_execution/05b_after_email_continue.png")
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        page.wait_for_timeout(500)

        # Scenario 6: Country Code Dropdown Click at (65, 566)
        print("\n--- Scenario 6: Country Code Picker Click ---", flush=True)
        page.mouse.click(65, 566)
        page.wait_for_timeout(1500)
        page.screenshot(path="screenshots/auth_execution/06_country_code_modal.png")
        # Close picker or click outside (e.g. at 250, 200)
        page.mouse.click(250, 200)
        page.wait_for_timeout(1000)

        # Scenario 7: Valid 10-Digit Mobile Number "9876543210"
        print("\n--- Scenario 7: Valid 10-Digit Indian Mobile Number '9876543210' ---", flush=True)
        page.mouse.click(250, 566)
        page.keyboard.type("9876543210", delay=80)
        page.wait_for_timeout(1000)
        page.screenshot(path="screenshots/auth_execution/07_valid_mobile_entered.png")
        
        # Click Continue on valid mobile number
        print("\n--- Scenario 8: Submit Valid Mobile Number ---", flush=True)
        page.mouse.click(250, 636)
        page.wait_for_timeout(5000)
        page.screenshot(path="screenshots/auth_execution/08_after_valid_mobile_continue.png")

        browser.close()
        print("\nAuth test suite completed successfully!", flush=True)

if __name__ == "__main__":
    main()
