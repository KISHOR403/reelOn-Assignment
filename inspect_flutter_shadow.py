import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--ignore-gpu-blocklist",
                "--use-gl=angle",
                "--use-angle=d3d11",
                "--enable-gpu-rasterization",
                "--no-sandbox",
            ]
        )
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}", flush=True))
        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}", flush=True))

        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(8000)
        
        # Click the accessibility placeholder to enable full DOM semantics in Flutter
        res = page.evaluate("""() => {
            const btn = document.querySelector('flt-semantics-placeholder');
            if (btn) {
                btn.click();
                return 'Clicked placeholder';
            }
            return 'Placeholder not found';
        }""")
        print("Enable accessibility action:", res, flush=True)
        
        page.wait_for_timeout(3000)
        
        # Inspect shadow root
        shadow_info = page.evaluate("""() => {
            const glassPane = document.querySelector('flt-glass-pane');
            if (!glassPane) return { error: 'No flt-glass-pane' };
            const root = glassPane.shadowRoot || glassPane;
            
            // Get all elements inside shadow root
            const allElements = root.querySelectorAll('*');
            const elementList = [];
            
            for (const el of allElements) {
                const tag = el.tagName.toLowerCase();
                const ariaLabel = el.getAttribute('aria-label') || '';
                const role = el.getAttribute('role') || '';
                const text = el.innerText ? el.innerText.trim() : '';
                const placeholder = el.getAttribute('placeholder') || '';
                const value = el.value || '';
                const type = el.getAttribute('type') || '';
                
                if (tag === 'input' || tag === 'button' || tag === 'flt-semantics' || ariaLabel || role || text || placeholder) {
                    elementList.push({
                        tag,
                        role,
                        ariaLabel,
                        text: text.substring(0, 100),
                        placeholder,
                        value,
                        type,
                        rect: el.getBoundingClientRect()
                    });
                }
            }
            return {
                elementsCount: allElements.length,
                interactiveCount: elementList.length,
                elements: elementList.slice(0, 50)
            };
        }""")
        
        print("\nShadow Root Info:", shadow_info, flush=True)
        page.screenshot(path="screenshots/shadow_inspected.png")
        browser.close()

if __name__ == "__main__":
    main()
