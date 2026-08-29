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
            if (!fView) return 'No flutter view';
            
            const children = Array.from(fView.children).map(c => ({
                tag: c.tagName,
                className: c.className,
                id: c.id,
                rect: c.getBoundingClientRect()
            }));
            
            return {
                fViewTag: fView.tagName,
                childrenCount: fView.children.length,
                children: children,
                innerHtml: fView.innerHTML.substring(0, 500)
            };
        }""")
        print("Flutter-View Children:", info, flush=True)

        browser.close()

if __name__ == "__main__":
    main()
