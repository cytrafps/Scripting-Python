from bs4 import BeautifulSoup
import requests
import json
import sqlite3
import threading

with open("src/example/exercices/sources.json", "r") as f:
    sources = json.load(f)

def fetch_feed(url):
    articles = []
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "xml")
        
        for item in soup.find_all("item"):
            title = item.title.text
            link = item.link.text
            articles.append((title, link))
    except requests.RequestException:
        print("flux en échec :", url)
    return articles

 




tous_les_articles = []
threads = []

for url in sources:
    thread = threading.Thread(target=lambda u=url: fetch_feed(u))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

conn = sqlite3.connect("articles.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS articles
                  (id INTEGER PRIMARY KEY, title TEXT, link TEXT UNIQUE)''')
cursor.executemany("INSERT OR IGNORE INTO articles (title, link) VALUES (?, ?)", tous_les_articles)
conn.commit()
conn.close()
