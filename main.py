from config import URL

def hello(url):
    print("Hello World")
    print(f"Redirecting to {url}")

if __name__ == '__main__':
    hello(URL)