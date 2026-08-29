import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots/tested_flows", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--ignore-gpu-blocklist", "--use-gl=angle", "--use-angle=d3d11", "--no-sandbox"]
        )
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        page.route("**/*facebook*", lambda route: route.fulfill(
            status=200, content_type="application/javascript", body="window.FB = { init: function(){}, login: function(cb){cb({status:'unknown'});} };"
        ))
        
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}", flush=True))
        page.on("request", lambda req: print(f"[REQ] {req.method} {req.url}", flush=True) if not req.url.endswith(('.png', '.svg', '.jpg', '.woff2', '.ttf', '.wasm', '.js', '.otf')) else None)
        page.on("response", lambda res: print(f"[RES {res.status}] {res.url}", flush=True) if not res.url.endswith(('.png', '.svg', '.jpg', '.woff2', '.ttf', '.wasm', '.js', '.otf')) else None)

        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        page.wait_for_timeout(15000)
        
        page.screenshot(path="screenshots/tested_flows/01_auth_screen.png")
        print("Captured 01_auth_screen.png", flush=True)
        
        # Dispatch exact pointer events to flt-glass-pane at (250, 566)
        click_res = page.evaluate("""() => {
            const glass = document.querySelector('flutter-view flt-glass-pane');
            if (!glass) return 'No glass pane';
            
            function clickAt(x, y) {
                const eventInit = {
                    clientX: x,
                    clientY: y,
                    screenX: x,
                    screenY: y,
                    pageX: x,
                    pageY: y,
                    bubbles: true,
                    cancelable: true,
                    view: window,
                    pointerId: 1,
                    pointerType: 'mouse',
                    isPrimary: true,
                    button: 0,
                    buttons: 1
                };
                glass.dispatchEvent(new PointerEvent('pointerdown', eventInit));
                glass.dispatchEvent(new MouseEvent('mousedown', eventInit));
                eventInit.buttons = 0;
                glass.dispatchEvent(new PointerEvent('pointerup', eventInit));
                glass.dispatchEvent(new MouseEvent('mouseup', eventInit));
                glass.dispatchEvent(new MouseEvent('click', eventInit));
            }
            
            clickAt(250, 566);
            return 'Dispatched clickAt(250, 566)';
        }""")
        print("Click dispatch result:", click_res, flush=True)
        
        page.wait_for_timeout(1000)
        
        # Check text editing host
        edit_host = page.evaluate("""() => {
            const host = document.querySelector('flutter-view flt-text-editing-host');
            const inputs = host ? Array.from(host.querySelectorAll('input, textarea')).map(i => ({
                tag: i.tagName,
                cls: i.className,
                val: i.value,
                rect: i.getBoundingClientRect()
            })) : [];
            return {
                hostFound: !!host,
                inputs: inputs
            };
        }""")
        print("Text editing host state:", edit_host, flush=True)
        
        # Now type 9876543210
        print("Typing 9876543210 via keyboard...", flush=True)
        page.keyboard.type("9876543210", delay=100)
        page.wait_for_timeout(1500)
        
        page.screenshot(path="screenshots/tested_flows/02_typed_phone.png")
        print("Captured 02_typed_phone.png", flush=True)
        
        # Click Continue at (250, 636)
        print("Clicking Continue at (250, 636)...", flush=True)
        page.evaluate("""() => {
            const glass = document.querySelector('flutter-view flt-glass-pane');
            const x = 250, y = 636;
            const eventInit = {
                clientX: x,
                clientY: y,
                screenX: x,
                screenY: y,
                pageX: x,
                pageY: y,
                bubbles: true,
                cancelable: true,
                view: window,
                pointerId: 1,
                pointerType: 'mouse',
                isPrimary: true,
                button: 0,
                buttons: 1
            };
            glass.dispatchEvent(new PointerEvent('pointerdown', eventInit));
            glass.dispatchEvent(new MouseEvent('mousedown', eventInit));
            eventInit.buttons = 0;
            glass.dispatchEvent(new PointerEvent('pointerup', eventInit));
            glass.dispatchEvent(new MouseEvent('mouseup', eventInit));
            glass.dispatchEvent(new MouseEvent('click', eventInit));
        }""")
        page.wait_for_timeout(4000)
        page.screenshot(path="screenshots/tested_flows/03_after_continue.png")
        print("Captured 03_after_continue.png", flush=True)

        browser.close()

if __name__ == "__main__":
    main()
