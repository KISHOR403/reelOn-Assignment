import os
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}"))
        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}"))
        page.on("response", lambda res: print(f"[RES {res.status}] {res.url}") if 'api' in res.url or 'auth' in res.url or 'otp' in res.url else None)

        print("Navigating to https://staging.reelon.in/start ...")
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded", timeout=30000)
        page.wait_for_timeout(3000)
        
        print("\nURL after /start:", page.url)
        print("PAGE TITLE:", page.title())
        
        page.screenshot(path="screenshots/start_page.png", full_page=True)
        
        # Check inputs
        inputs = page.query_selector_all("input")
        print("\n--- INPUTS ---")
        for i, inp in enumerate(inputs):
            print(f"Input {i}: type='{inp.get_attribute('type')}', placeholder='{inp.get_attribute('placeholder')}', name='{inp.get_attribute('name')}', id='{inp.get_attribute('id')}', value='{inp.input_value()}'")
            
        # Check buttons
        buttons = page.query_selector_all("button")
        print("\n--- BUTTONS ---")
        for i, b in enumerate(buttons):
            text = b.inner_text().strip().replace('\n', ' ')
            vis = b.is_visible()
            disabled = b.is_disabled()
            print(f"Button {i}: '{text}' | visible={vis} | disabled={disabled}")
            
        # Check text on the page
        body_text = page.inner_text("body")
        print("\n--- PAGE TEXT ---")
        print(body_text)
        
        browser.close()

if __name__ == "__main__":
    main()
