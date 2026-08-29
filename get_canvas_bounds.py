import os
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

def main():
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

        page.goto("https://staging.reelon.in/start", wait_until="domcontentloaded")
        page.wait_for_timeout(15000)
        
        info = page.evaluate("""() => {
            const glass = document.querySelector('flt-glass-pane');
            const shadow = glass ? glass.shadowRoot : null;
            const canvas = shadow ? shadow.querySelector('canvas') : document.querySelector('canvas');
            const scene = shadow ? shadow.querySelector('flt-scene-host') : null;
            return {
                windowWidth: window.innerWidth,
                windowHeight: window.innerHeight,
                devicePixelRatio: window.devicePixelRatio,
                glassRect: glass ? glass.getBoundingClientRect() : null,
                canvasRect: canvas ? canvas.getBoundingClientRect() : null,
                canvasWidth: canvas ? canvas.width : null,
                canvasHeight: canvas ? canvas.height : null,
                sceneRect: scene ? scene.getBoundingClientRect() : null
            };
        }""")
        print("Canvas & Glasspane Bounds:", info, flush=True)

        browser.close()

if __name__ == "__main__":
    main()
