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
            const fView = document.querySelector('flutter-view');
            const shadow = fView ? fView.shadowRoot : null;
            const canvas = shadow ? shadow.querySelector('canvas') : document.querySelector('canvas');
            const semantics = shadow ? shadow.querySelectorAll('flt-semantics, [role]') : [];
            return {
                fView: !!fView,
                hasShadow: !!shadow,
                fViewRect: fView ? fView.getBoundingClientRect() : null,
                canvasRect: canvas ? canvas.getBoundingClientRect() : null,
                shadowChildren: shadow ? Array.from(shadow.children).map(c => c.tagName) : [],
                semanticsCount: semantics.length
            };
        }""")
        print("Flutter-View Info:", info, flush=True)

        browser.close()

if __name__ == "__main__":
    main()
