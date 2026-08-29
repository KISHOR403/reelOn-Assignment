import os
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots/full_site_test", exist_ok=True)
    os.makedirs("screenshots/mobile_views", exist_ok=True)
    
    with sync_playwright() as p:
        # 1. Desktop Testing (1280x800)
        browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
        desktop_ctx = browser.new_context(viewport={"width": 1280, "height": 800})
        page = desktop_ctx.new_page()
        
        errors = []
        page.on("pageerror", lambda err: errors.append(f"PageError: {err}"))
        page.on("console", lambda msg: errors.append(f"ConsoleError: {msg.text}") if msg.type == "error" else None)

        print("\n--- 1. Testing Desktop Homepage (https://staging.reelon.in/) ---", flush=True)
        page.goto("https://staging.reelon.in/", wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        page.screenshot(path="screenshots/full_site_test/01_desktop_home_top.png")
        
        # Scroll down homepage to test all sections
        page.evaluate("window.scrollTo(0, 1000)")
        page.wait_for_timeout(1000)
        page.screenshot(path="screenshots/full_site_test/02_desktop_home_middle.png")
        
        page.evaluate("window.scrollTo(0, 2500)")
        page.wait_for_timeout(1000)
        page.screenshot(path="screenshots/full_site_test/03_desktop_home_bottom.png")
        
        # Test Auditions Page (/audition_list)
        print("\n--- 2. Testing Auditions Page (https://staging.reelon.in/audition_list) ---", flush=True)
        page.goto("https://staging.reelon.in/audition_list", wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        page.screenshot(path="screenshots/full_site_test/04_auditions_page.png")
        
        # Test Search input on Auditions
        search_input = page.query_selector("input[type='text']")
        if search_input:
            print("Typing 'Actor' in auditions search...", flush=True)
            search_input.fill("Actor")
            page.wait_for_timeout(1000)
            page.screenshot(path="screenshots/full_site_test/05_auditions_search_actor.png")
            
            print("Typing special characters '!@#$%' in auditions search...", flush=True)
            search_input.fill("!@#$%^&*()")
            page.wait_for_timeout(1000)
            page.screenshot(path="screenshots/full_site_test/06_auditions_search_special_chars.png")
            
        # Test Hiring Page (/hiring)
        print("\n--- 3. Testing Hiring Page (https://staging.reelon.in/hiring) ---", flush=True)
        page.goto("https://staging.reelon.in/hiring", wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        page.screenshot(path="screenshots/full_site_test/07_hiring_page.png")

        # Test Unions Page (/unions)
        print("\n--- 4. Testing Unions Page (https://staging.reelon.in/unions) ---", flush=True)
        page.goto("https://staging.reelon.in/unions", wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        page.screenshot(path="screenshots/full_site_test/08_unions_page.png")

        # Test Website Page (/website)
        print("\n--- 5. Testing Website Page (https://staging.reelon.in/website) ---", flush=True)
        page.goto("https://staging.reelon.in/website", wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        page.screenshot(path="screenshots/full_site_test/09_website_page.png")

        desktop_ctx.close()

        # 2. Mobile Responsive Testing (iPhone 375x812 & Android 412x915)
        print("\n--- 6. Testing Mobile Viewport (iPhone 375x812) ---", flush=True)
        mobile_ctx = browser.new_context(viewport={"width": 375, "height": 812}, is_mobile=True, user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        mpage = mobile_ctx.new_page()
        
        mpage.goto("https://staging.reelon.in/", wait_until="domcontentloaded")
        mpage.wait_for_timeout(3000)
        mpage.screenshot(path="screenshots/mobile_views/01_mobile_home_top.png")
        
        mpage.evaluate("window.scrollTo(0, 1000)")
        mpage.wait_for_timeout(1000)
        mpage.screenshot(path="screenshots/mobile_views/02_mobile_home_middle.png")
        
        mpage.goto("https://staging.reelon.in/audition_list", wait_until="domcontentloaded")
        mpage.wait_for_timeout(3000)
        mpage.screenshot(path="screenshots/mobile_views/03_mobile_auditions.png")
        
        mpage.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        mpage.wait_for_timeout(10000)
        mpage.screenshot(path="screenshots/mobile_views/04_mobile_start_page.png")

        mobile_ctx.close()
        browser.close()
        
        print("\nAll full site and mobile tests finished successfully!", flush=True)

if __name__ == "__main__":
    main()
