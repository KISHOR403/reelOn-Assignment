import os
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

routes = [
    "/",
    "/start",
    "/hiring",
    "/auditions",
    "/unions",
    "/website",
    "/login",
    "/signup",
    "/register",
    "/auth",
    "/profile"
]

def main():
    os.makedirs("screenshots/routes", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--no-sandbox", "--disable-setuid-sandbox"]
        )
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()

        for route in routes:
            url = f"https://staging.reelon.in{route}"
            print(f"\n==========================================")
            print(f"Testing URL: {url}")
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=20000)
                page.wait_for_timeout(3000)
                
                safe_name = route.replace("/", "_").strip("_") or "home"
                screenshot_path = f"screenshots/routes/route_{safe_name}.png"
                page.screenshot(path=screenshot_path)
                
                print(f"Status: OK | Final URL: {page.url} | Title: {page.title()}")
                
                # Check for forms, inputs, buttons
                inputs = page.query_selector_all("input")
                buttons = page.query_selector_all("button")
                print(f"Inputs found: {len(inputs)}, Buttons found: {len(buttons)}")
                for inp in inputs:
                    print(f"  Input: type={inp.get_attribute('type')} placeholder={inp.get_attribute('placeholder')} name={inp.get_attribute('name')}")
                for btn in buttons[:5]:
                    print(f"  Btn: '{btn.inner_text().strip().replace(chr(10), ' ')}'")
            except Exception as e:
                print(f"Error navigating to {url}: {e}")

        browser.close()

if __name__ == "__main__":
    main()
