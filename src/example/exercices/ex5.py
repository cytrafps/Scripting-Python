from bs4 import BeautifulSoup
import requests
import json
import sqlite3
import threading

with open("src/example/exercices/sources.json", "r", encoding="utf-8") as f:
    sources = json.load(f)


def fetch_feed(url):
    articles = []
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "xml")

        for item in soup.find_all("item"):
            if item.title is None or item.link is None:
                continue
            title = item.title.text.strip()
            link = item.link.text.strip()
            articles.append((title, link))
    except requests.RequestException:
        print("flux en échec :", url)
    return articles


tous_les_articles = []
lock = threading.Lock()
semaphore = threading.Semaphore(5)  
    

def worker(url):
    articles = fetch_feed(url)
    with lock:
        tous_les_articles.extend(articles)
    print(url, len(articles))


threads = []

for url in sources:
    thread = threading.Thread(target=worker, args=(url,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Total :", len(tous_les_articles))


#création de la bdd + insertion des articles

conn = sqlite3.connect("articles.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS articles
                  (id INTEGER PRIMARY KEY, title TEXT, link TEXT UNIQUE)''')
cursor.executemany(
    "INSERT OR IGNORE INTO articles (title, link) VALUES (?, ?)",
    tous_les_articles,
)
conn.commit()
conn.close()
