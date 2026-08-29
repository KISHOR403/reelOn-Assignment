import requests

def main():
    r = requests.get('https://staging.reelon.in/start', timeout=15)
    print("STATUS:", r.status_code)
    print("HEADERS:", r.headers)
    print("\n--- HTML CONTENT ---")
    print(r.text[:2000])

    # Check flutter bootstrap js
    if 'flutter_bootstrap.js' in r.text or 'reelon-dts-staging' in r.text:
        import re
        urls = re.findall(r'src=["\'](https?://[^"\']+)["\']', r.text)
        print("\nFound Script URLs:", urls)
        for u in urls:
            try:
                sr = requests.get(u, timeout=10)
                print(f"\n--- SCRIPT {u} (len={len(sr.text)}) ---")
                print(sr.text[:500])
            except Exception as e:
                print(f"Failed to fetch {u}: {e}")

if __name__ == "__main__":
    main()
