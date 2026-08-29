import requests
import re

def main():
    r = requests.get('https://staging.reelon.in/start')
    # Find all script tags in index.html
    scripts = re.findall(r'<script[\s\S]*?</script>', r.text)
    print(f"Found {len(scripts)} scripts in start index.html:\n")
    for i, s in enumerate(scripts):
        print(f"--- Script {i} ---")
        print(s[:1000])

if __name__ == "__main__":
    main()
