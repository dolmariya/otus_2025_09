import requests


def test_get(url, status_code):
    print(url, status_code)
    r = requests.get(url)
    assert r.status_code == int(status_code)