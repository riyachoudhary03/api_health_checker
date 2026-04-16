import requests

def check_api(url: str) -> str:
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return "UP"
        else:
            return "DOWN"
    except Exception:
        return "DOWN"


if __name__ == "__main__":
    url = input("Enter URL: ")
    print(check_api(url))