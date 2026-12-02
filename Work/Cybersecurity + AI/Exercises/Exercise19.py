from bs4 import BeautifulSoup
import requests
url = "https://web-scraping.dev/products"
response = requests.get(url)


soup = BeautifulSoup(response.content,'html.parser')

title = soup.find_all(class_='mb-0')
price = soup.find_all(class_='price')
mostexpensiveitem = ""
mostexpensiveprice = 0.0
leastexpensiveitem = ""
leastexpensiveprice = float("inf")
averageprice = 0.0
f = open("Exercise19.txt", "w")
for item in range(len(title)):
     averageprice += float(price[item].text)
     if float(price[item].text) > mostexpensiveprice:
         mostexpensiveitem = title[item].text
         mostexpensiveprice = float(price[item].text)
     if float(price[item].text) < leastexpensiveprice:
         leastexpensiveitem = title[item].text
         leastexpensiveprice = float(price[item].text)

print(f"The most expensive item is {mostexpensiveitem} at a price of ${mostexpensiveprice}.")
print(f"The least expensive item is {leastexpensiveitem} at a price of ${leastexpensiveprice}.")
print(f"The average product price is ${averageprice / len(price)}.")

f.write(f"The most expensive item is {mostexpensiveitem} at a price of ${mostexpensiveprice}.\n")
f.write(f"The least expensive item is {leastexpensiveitem} at a price of ${leastexpensiveprice}.\n")
f.write(f"The average product price is ${averageprice / len(price)}.\n")
f.close()