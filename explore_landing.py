import os
from playwright.sync_api import sync_playwright

def main():
    os.makedirs("screenshots", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}"))
        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}"))

        print("Navigating to https://staging.reelon.in/ ...")
        page.goto("https://staging.reelon.in/", wait_until="domcontentloaded", timeout=30000)
        page.wait_for_timeout(3000)
        
        print("\nPAGE TITLE:", page.title())
        print("PAGE URL:", page.url)
        
        page.screenshot(path="screenshots/landing_page_desktop.png", full_page=True)
        
        buttons = page.query_selector_all("button")
        print("\n--- BUTTONS ---")
        for i, b in enumerate(buttons):
            text = b.inner_text().strip().replace('\n', ' ')
            vis = b.is_visible()
            cls = b.get_attribute('class') or ''
            print(f"Button {i}: '{text}' | visible={vis} | class='{cls[:50]}'")
            
        links = page.query_selector_all("a")
        print("\n--- LINKS ---")
        for i, a in enumerate(links):
            href = a.get_attribute("href")
            text = a.inner_text().strip().replace('\n', ' ')
            vis = a.is_visible()
            if text or href:
                print(f"Link {i}: '{text}' -> {href} | visible={vis}")
                
        inputs = page.query_selector_all("input")
        print("\n--- INPUTS ---")
        for i, inp in enumerate(inputs):
            print(f"Input {i}: type='{inp.get_attribute('type')}', placeholder='{inp.get_attribute('placeholder')}', name='{inp.get_attribute('name')}', id='{inp.get_attribute('id')}'")
            
        # Get body text summary
        body_text = page.inner_text("body")
        print("\n--- BODY TEXT PREVIEW (FIRST 500 CHARS) ---")
        print(body_text[:500])
        
        browser.close()

if __name__ == "__main__":
    main()
