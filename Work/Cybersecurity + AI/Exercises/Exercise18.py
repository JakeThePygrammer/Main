from bs4 import BeautifulSoup
import requests
url = "https://books.toscrape.com/"
response = requests.get(url)


soup = BeautifulSoup(response.content,'html.parser')

title = soup.find_all(class_='product_pod')
f = open("Exercise18.txt", "w")
for item in title:
     price = item.find(class_='price_color')
     h3 = item.find('h3')
     a2 = h3.find('a')
     f.write(f"Title : {a2['title']} Price : {price.text}\n")
f.close()