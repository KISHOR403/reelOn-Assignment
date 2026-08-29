import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots/auth_tests", exist_ok=True)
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
        
        # Intercept FB to prevent freeze
        page.route("**/*facebook*", lambda route: route.fulfill(
            status=200, content_type="application/javascript", body="window.FB={init:()=>{},login:()=>{}};"
        ))
        
        # Monitor all network calls
        page.on("request", lambda req: print(f"[REQ] {req.method} {req.url}", flush=True) if not req.url.endswith(('.png', '.svg', '.jpg', '.woff2', '.ttf', '.wasm', '.js')) else None)
        page.on("response", lambda res: print(f"[RES {res.status}] {res.url}", flush=True) if not res.url.endswith(('.png', '.svg', '.jpg', '.woff2', '.ttf', '.wasm', '.js')) else None)
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}", flush=True))

        print("\n--- 1. LOADING START PAGE ---", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        page.wait_for_timeout(8000)
        
        # Enable Flutter semantics
        page.evaluate("""() => {
            const btn = document.querySelector('flt-semantics-placeholder');
            if (btn) btn.click();
        }""")
        page.wait_for_timeout(2000)
        
        page.screenshot(path="screenshots/auth_tests/01_initial_auth_screen.png")
        print("Captured initial auth screen.", flush=True)
        
        # Helper to get semantics elements
        def get_semantics():
            return page.evaluate("""() => {
                const glassPane = document.querySelector('flt-glass-pane');
                const root = glassPane && glassPane.shadowRoot ? glassPane.shadowRoot : document;
                const nodes = [];
                root.querySelectorAll('*').forEach((el, idx) => {
                    const aria = el.getAttribute('aria-label') || '';
                    const role = el.getAttribute('role') || '';
                    const placeholder = el.getAttribute('placeholder') || '';
                    const value = el.value || '';
                    const text = el.innerText ? el.innerText.trim() : '';
                    const tag = el.tagName.toLowerCase();
                    if (tag === 'input' || tag === 'textarea' || role || aria || placeholder || text) {
                        const rect = el.getBoundingClientRect();
                        nodes.push({ idx, tag, role, aria, placeholder, value, text: text.substring(0, 50), rect: {x: rect.x, y: rect.y, w: rect.width, h: rect.height} });
                    }
                });
                return nodes;
            }""")
            
        nodes = get_semantics()
        print(f"Found {len(nodes)} semantic nodes:", flush=True)
        for n in nodes:
            print(f"  [{n['tag']}] role={n['role']} aria='{n['aria']}' ph='{n['placeholder']}' val='{n['value']}' text='{n['text']}' at ({n['rect']['x']}, {n['rect']['y']})", flush=True)

        browser.close()

if __name__ == "__main__":
    main()
