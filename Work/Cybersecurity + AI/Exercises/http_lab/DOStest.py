from urllib.request import urlopen

counter = 0
while True:
    url = "http://127.0.0.1:8000/"
    with urlopen(url, timeout=3) as response:
        counter += 1
        print(counter)
