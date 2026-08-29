import requests

def test_firebase_app():
    url = "https://reelon-dts-staging.web.app/"
    r = requests.get(url, timeout=10)
    print("STATUS:", r.status_code)
    print("HTML (len={}):".format(len(r.text)))
    print(r.text[:1000])

if __name__ == "__main__":
    test_firebase_app()
