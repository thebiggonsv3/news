import feedparser
import sqlite3

url = "http://feeds.bbci.co.uk/news/world/rss.xml"
url2 = "https://feeds.content.dowjones.io/public/rss/RSSWorldNews"
url3 = "https://www.aljazeera.com/xml/rss/all.xml"

# Gets relevant details from RSS
feed = feedparser.parse(url)
feed2 = feedparser.parse(url2)
feed3 = feedparser.parse(url3)

# Initializes SQLite connection
connection = sqlite3.connect("article_database.db")
cursor = connection.cursor()

# Creates necessary headers
cursor.execute("""
    CREATE TABLE IF NOT EXISTS articles (
        title TEXT PRIMARY KEY NOT NULL,
        datePublished TEXT NOT NULL,
        link TEXT NOT NULL,
        summary TEXT NOT NULL
    )
""")

# Extracts data and psuhes it to db
def pushToSQLite(feedNo):
    for arts in feedNo.entries:
        article = {
            "title": arts.title,
            "datePublished": arts.published,
            "link": arts.link,
            "summary": arts.summary
        }
        cursor.execute("INSERT OR IGNORE INTO articles (title, datePublished, link, summary) " \
                        "VALUES (?, ?, ?, ?)", \
                        (article["title"],  \
                        article["datePublished"], \
                        article["link"],  \
                        article["summary"]))
    connection.commit()

pushToSQLite(feed)
pushToSQLite(feed2)
pushToSQLite(feed3)