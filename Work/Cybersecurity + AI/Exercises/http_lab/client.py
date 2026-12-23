from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from time import perf_counter
import json

url = "http://127.0.0.1:8000/"
start = perf_counter()

a = input("Please enter a url path(with or without / at start) : ")
try:
    if a[0] == "/":
        a = a[1:]
    url = url + a
    start = perf_counter()
except IndexError:
    url = url
try:
    with urlopen(url, timeout=3) as response:
        if response.headers["content-type"] == "application/json":
            response = json.loads()
        print("Status:", response.status)
        print("Body:", response.read().decode("utf-8"))
        print("Content-Type:", response.headers["Content-Type"])
except HTTPError as error:
    print("HTTP status:", error.code)
    print("Body:", error.read().decode("utf-8"))
except URLError as error:
    print("Connection error:", error.reason)

print("Time:", round(perf_counter() - start, 3), "s")