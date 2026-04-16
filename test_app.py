from app import check_api

def test_google():
    assert check_api("https://www.google.com") == "UP"

def test_invalid():
    assert check_api("https://invalid-url-1234.com") == "DOWN"