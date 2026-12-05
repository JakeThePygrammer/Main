import csv
import time
from bs4 import BeautifulSoup
import requests

url = "https://www.bleepingcomputer.com/feed/"
headers = {
    "User-Agent": "Mozilla/5.0 (compatible; CyberNewsMonitor/1.0; +https://localhost)"
}


headerwrite = open("Exercise20.csv", "w", newline="")
headerscsv = ["title", "link", "date", "category"]
headerwriter = csv.DictWriter(headerwrite, fieldnames=headerscsv)
headerwriter.writeheader()
headerwrite.close()

def grabarticles():
    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "xml")
    highcatwords = ["critical", "attackers", "health", "healthcare", "exploit"]
    midcatwords = ["block", "warning", "hacker", "hackers", "breach", "break", "cyberattack", "fine", "hacked", "malware", "fake"]
    lowcatwords = ["how", "webinar","update", "updates"]
    items = soup.find_all("item")
    articles = []
    for item in items:
        title = item.find("title").text
        link = item.find("link").text
        date = item.find("pubDate").text[:-6]
        exists = False
        with open("Exercise20.csv", "r", newline="") as f:
            dict_reader = csv.DictReader(f)
            for line in dict_reader:
                linkcheck = line["link"]
                if link == linkcheck:
                    exists = True
        if exists:
            continue
        else:
            category = None
            if not category:
                for word in highcatwords:
                    if word.lower() in title.lower():
                        category = "High"
                        break
            if not category:
                for word in midcatwords:
                    if word.lower() in title.lower():
                        category = "Medium"
                        break
            if not category:
                for word in lowcatwords:
                    if word.lower() in title.lower():
                        category = "Low"
                        break
            if not category:
                category = "Uncategorized"
            dictionary = {"title": title, "link": link, "date": date, "category": category}
            articles.append(dictionary)
    f.close()
    append = open("Exercise20.csv", "a", newline="")
    dict_writer = csv.DictWriter(append, fieldnames=headerscsv)
    for article in articles:
        dict_writer.writerow(article)
    append.close()
    return articles

def viewarticles():
    categoryhigh = 0
    categorylow = 0
    categorymedium = 0
    uncategorized = 0
    articles = grabarticles()
    articlenum = len(articles)
    print(f"There are {articlenum} new articles since the last run : ")
    for dictionary in articles:
        title = dictionary["title"]
        link = dictionary["link"]
        date = dictionary["date"]
        category = dictionary["category"]
        if category == "High":
            categoryhigh += 1
        elif category == "Medium":
            categorymedium += 1
        elif category == "Low":
            categorylow += 1
        elif category == "Uncategorized":
            uncategorized += 1
        print("-----------------------------------------")
        print("Title: ", title)
        print("Link: ", link)
        print("Date: ", date)
        print("Category: ", category)
    print(r"|/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\|")
    print(f"There are {categoryhigh} new high importance articles.")
    print(f"There are {categorymedium} new medium importance articles.")
    print(f"There are {categorylow} new low importance articles.")
    print(f"There are {uncategorized} new uncategorized articles.")
    print(r"|\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/|")
    f = open("Exercise20.txt", "w", newline="")
    f.write(r"|/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\|")
    f.write("\n")
    f.write(f"There are {articlenum} new articles since the last run : \n")
    f.write(f"There are {categoryhigh} new high importance articles.\n")
    f.write(f"There are {categorymedium} new medium importance articles.\n")
    f.write(f"There are {categorylow} new low importance articles.\n")
    f.write(f"There are {uncategorized} new uncategorized articles.\n")
    f.write(r"|\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/|")
    f.write("\n")
    f.close()
while True:
    viewarticles()
    time.sleep(300)