import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots/input_tests", exist_ok=True)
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
        
        page.route("**/*facebook*", lambda route: route.fulfill(
            status=200, content_type="application/javascript", body="window.FB={init:()=>{},login:()=>{}};"
        ))
        
        page.on("request", lambda req: print(f"[REQ] {req.method} {req.url}", flush=True) if not req.url.endswith(('.png', '.svg', '.jpg', '.woff2', '.ttf', '.wasm', '.js')) else None)
        page.on("response", lambda res: print(f"[RES {res.status}] {res.url}", flush=True) if not res.url.endswith(('.png', '.svg', '.jpg', '.woff2', '.ttf', '.wasm', '.js')) else None)

        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        page.wait_for_timeout(8000)
        
        # Test clicking on the input field at (300, 566)
        print("\n--- TEST 1: Click input field at (300, 566) ---", flush=True)
        page.mouse.click(300, 566)
        page.wait_for_timeout(1000)
        page.screenshot(path="screenshots/input_tests/01_clicked_input.png")
        
        # Check if flutter spawned an active text editing element in DOM
        editing_el = page.evaluate("""() => {
            const active = document.activeElement;
            const glass = document.querySelector('flt-glass-pane');
            const shadow = glass ? glass.shadowRoot : null;
            const shadowActive = shadow ? shadow.activeElement : null;
            const textInputs = document.querySelectorAll('input, textarea');
            const shadowInputs = shadow ? shadow.querySelectorAll('input, textarea') : [];
            return {
                activeTag: active ? active.tagName : null,
                shadowActiveTag: shadowActive ? shadowActive.tagName : null,
                docInputs: textInputs.length,
                shadowInputs: shadowInputs.length
            };
        }""")
        print("Active editing state:", editing_el, flush=True)
        
        # Type a test phone number: '9876543210'
        print("\n--- TEST 2: Type valid 10-digit number '9876543210' ---", flush=True)
        page.keyboard.type("9876543210", delay=100)
        page.wait_for_timeout(1500)
        page.screenshot(path="screenshots/input_tests/02_typed_valid_phone.png")
        
        # Click Continue button at (250, 636)
        print("\n--- TEST 3: Click Continue button at (250, 636) ---", flush=True)
        page.mouse.click(250, 636)
        page.wait_for_timeout(4000)
        page.screenshot(path="screenshots/input_tests/03_after_continue_click.png")

        browser.close()

if __name__ == "__main__":
    main()
