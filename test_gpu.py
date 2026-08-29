import os
import sys
import time
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
    os.makedirs("screenshots", exist_ok=True)
    with sync_playwright() as p:
        # Launch with native D3D11 GPU acceleration on Windows
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--ignore-gpu-blocklist",
                "--use-gl=angle",
                "--use-angle=d3d11",
                "--enable-gpu-rasterization",
                "--enable-zero-copy",
                "--no-sandbox",
                "--disable-setuid-sandbox"
            ]
        )
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}", flush=True))
        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}", flush=True))

        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded", timeout=60000)
        
        for i in range(1, 7):
            page.wait_for_timeout(5000)
            page.screenshot(path=f"screenshots/gpu_step_{i*5}s.png")
            print(f"Elapsed: {i*5}s | URL: {page.url}", flush=True)
            
        # Check shadow roots, glass panes, canvas
        elements = page.evaluate("""() => {
            const el = document.querySelector('flt-glass-pane');
            const canvas = document.querySelector('canvas');
            return {
                glassPane: !!el,
                canvas: !!canvas,
                canvasWidth: canvas ? canvas.width : 0,
                canvasHeight: canvas ? canvas.height : 0,
                bodyHtml: document.body.innerHTML.substring(0, 500)
            };
        }""")
        print("DOM / Flutter State:", elements, flush=True)
        
        browser.close()

if __name__ == "__main__":
    main()
