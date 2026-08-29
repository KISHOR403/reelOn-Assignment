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
        
        page.route("**/*facebook*", lambda route: route.fulfill(
            status=200, content_type="application/javascript", body="window.FB={init:()=>{},login:()=>{}};"
        ))

        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        page.wait_for_timeout(15000)
        
        # Test clicking at different coordinates: (200, 565), (250, 565), (300, 565)
        # Using dispatchEvent for pointerdown, pointerup, click on flt-glass-pane or canvas
        res = page.evaluate("""() => {
            const target = document.querySelector('flt-glass-pane') || document.querySelector('canvas') || document.body;
            const rect = target.getBoundingClientRect();
            
            function simulateClick(x, y) {
                const opts = { clientX: x, clientY: y, bubbles: true, cancelable: true, pointerId: 1, pointerType: 'mouse', isPrimary: true };
                target.dispatchEvent(new PointerEvent('pointerdown', opts));
                target.dispatchEvent(new MouseEvent('mousedown', opts));
                target.dispatchEvent(new PointerEvent('pointerup', opts));
                target.dispatchEvent(new MouseEvent('mouseup', opts));
                target.dispatchEvent(new MouseEvent('click', opts));
            }
            
            simulateClick(250, 565);
            return {
                clicked: true,
                active: document.activeElement ? document.activeElement.tagName : null,
                inputs: document.querySelectorAll('input, textarea').length
            };
        }""")
        print("Simulation result:", res, flush=True)
        
        page.wait_for_timeout(1000)
        page.keyboard.type("9876543210", delay=100)
        page.wait_for_timeout(1500)
        page.screenshot(path="screenshots/auth_flow/click_simulated.png")
        print("Captured click_simulated.png", flush=True)
        
        browser.close()

if __name__ == "__main__":
    main()
