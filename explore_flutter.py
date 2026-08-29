import os
import sys
import time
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
        page.on("response", lambda res: print(f"[RES {res.status}] {res.url}") if 'api' in res.url or 'firebase' in res.url or 'identity' in res.url else None)

        print("Navigating to https://staging.reelon.in/start ...")
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded", timeout=60000)
        
        print("Waiting 15 seconds for Flutter Web initialization...")
        page.wait_for_timeout(15000)
        
        print("\nURL:", page.url)
        print("PAGE TITLE:", page.title())
        
        page.screenshot(path="screenshots/start_page_loaded.png")
        
        # Check all tags in DOM
        html_content = page.content()
        print(f"HTML content length: {len(html_content)}")
        
        # Check flt elements or shadow DOM
        flt_elements = page.query_selector_all("flt-semantics, flt-semantics-placeholder, input, button, textarea, p, span, div")
        print(f"Found {len(flt_elements)} DOM elements")
        
        # Look for visible inputs and buttons
        inputs = page.query_selector_all("input")
        print("\n--- INPUTS ---")
        for i, inp in enumerate(inputs):
            print(f"Input {i}: type='{inp.get_attribute('type')}', placeholder='{inp.get_attribute('placeholder')}', aria-label='{inp.get_attribute('aria-label')}', value='{inp.input_value()}'")

        # Let's inspect semantics placeholders / elements
        semantics = page.query_selector_all("flt-semantics")
        print(f"\n--- FLT-SEMANTICS ({len(semantics)}) ---")
        for i, s in enumerate(semantics[:30]):
            aria_label = s.get_attribute('aria-label')
            role = s.get_attribute('role')
            text = s.inner_text().strip()
            if aria_label or text or role:
                print(f"Semantics {i}: role='{role}', aria-label='{aria_label}', text='{text}'")

        browser.close()

if __name__ == "__main__":
    main()
