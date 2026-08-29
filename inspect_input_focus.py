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

        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        page.wait_for_timeout(15000)
        
        # Enable accessibility in Flutter Web first
        page.evaluate("""() => {
            const btn = document.querySelector('flt-semantics-placeholder');
            if (btn) btn.click();
        }""")
        page.wait_for_timeout(2000)
        
        # Let's inspect all elements inside shadow root
        res = page.evaluate("""() => {
            const pane = document.querySelector('flt-glass-pane');
            const shadow = pane ? pane.shadowRoot : null;
            if (!shadow) return 'no shadow';
            
            const inputs = shadow.querySelectorAll('input, textarea, [role=\"textbox\"]');
            const info = [];
            for (const el of inputs) {
                const r = el.getBoundingClientRect();
                info.push({
                    tag: el.tagName,
                    role: el.getAttribute('role'),
                    aria: el.getAttribute('aria-label'),
                    placeholder: el.getAttribute('placeholder'),
                    val: el.value,
                    rect: {x: r.x, y: r.y, w: r.width, h: r.height}
                });
            }
            return {
                inputsCount: inputs.length,
                inputs: info
            };
        }""")
        print("Inputs in Flutter Shadow DOM:", res, flush=True)

        # Let's click on the first input inside the shadow root if found, or click canvas at (200, 566)
        page.mouse.move(200, 566)
        page.mouse.down()
        page.wait_for_timeout(100)
        page.mouse.up()
        page.wait_for_timeout(1000)
        
        # Check active element again
        focus_info = page.evaluate("""() => {
            const pane = document.querySelector('flt-glass-pane');
            const shadow = pane ? pane.shadowRoot : null;
            const active = shadow ? shadow.activeElement : document.activeElement;
            const allInputs = document.querySelectorAll('input, textarea');
            const shadowInputs = shadow ? shadow.querySelectorAll('input, textarea') : [];
            return {
                activeTag: active ? active.tagName : null,
                activeClass: active ? active.className : null,
                activeAria: active ? active.getAttribute('aria-label') : null,
                allInputsCount: allInputs.length,
                shadowInputsCount: shadowInputs.length,
                inputs: Array.from(shadowInputs).map(i => ({
                    tag: i.tagName,
                    cls: i.className,
                    val: i.value,
                    rect: i.getBoundingClientRect()
                }))
            };
        }""")
        print("Focus Info after click:", focus_info, flush=True)
        
        # Type into the focused input
        page.keyboard.type("9876543210", delay=100)
        page.wait_for_timeout(2000)
        
        page.screenshot(path="screenshots/auth_flow/typed_phone_canvas.png")
        print("Captured typed phone screenshot.", flush=True)
        browser.close()

if __name__ == "__main__":
    main()
