import os
import sys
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
        
        # Capture all possible logs
        page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text} (args: {msg.args})", flush=True))
        page.on("pageerror", lambda err: print(f"[PAGE ERROR] {err}", flush=True))
        page.on("requestfailed", lambda req: print(f"[REQ FAILED] {req.url} -> {req.failure}", flush=True))

        print("Navigating to https://staging.reelon.in/start ...", flush=True)
        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        
        page.wait_for_timeout(10000)
        
        # Let's inspect window._flutter, window.flutterConfiguration, and Dart errors in JS context
        debug_info = page.evaluate("""() => {
            return {
                flutter: typeof window._flutter,
                flutterState: window._flutter ? Object.keys(window._flutter) : null,
                dartGlobal: typeof window.$$dart_stack,
                firebaseApps: typeof window.firebase !== 'undefined' ? window.firebase.apps : null,
                location: window.location.href,
                documentTitle: document.title,
                localStorageKeys: Object.keys(localStorage),
                sessionStorageKeys: Object.keys(sessionStorage),
                cookie: document.cookie
            };
        }""")
        print("\n--- DEBUG INFO ---", flush=True)
        print(debug_info, flush=True)

        browser.close()

if __name__ == "__main__":
    main()
