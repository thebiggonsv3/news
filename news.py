import feedparser
from turso_http import Connection
from dotenv import load_dotenv

load_dotenv()

BBC_Global = "http://feeds.bbci.co.uk/news/world/rss.xml"
BBC_Tech = "http://feeds.bbci.co.uk/news/technology/rss.xml"
BBC_Sports = "http://feeds.bbci.co.uk/sport/rss.xml" 

AJ_Global = "https://www.aljazeera.com/xml/rss/all.xml"
HackerNews_Cyber = "https://feeds.feedburner.com/TheHackersNews"
Wired = "https://www.wired.com/feed/rss"


# Gets relevant details from RSS
feed = feedparser.parse(BBC_Global)
feed2 = feedparser.parse(AJ_Global)
feed3 = feedparser.parse(BBC_Tech)
feed4 = feedparser.parse(BBC_Sports)
feed5 = feedparser.parse(HackerNews_Cyber)
feed6 = feedparser.parse(Wired)

# Initializes SQLite connection
connection = Connection()
cursor = connection.cursor()

# Creates necessary headers
cursor.execute("""
    CREATE TABLE IF NOT EXISTS articles (
        title TEXT PRIMARY KEY NOT NULL,
        datePublished TEXT NOT NULL,
        link TEXT NOT NULL,
        summary TEXT NOT NULL,
        RSS TEXT NOT NULL
    )
""")

# Extracts data and psuhes it to db
def pushToSQLite(feedNo):
    for arts in feedNo.entries:
        article = {
            "title": arts.title,
            "datePublished": arts.published,
            "link": arts.link,
            "summary": arts.summary,
            # Sort by which RSS it came from
            "RSS": feedNo.href
        }
        cursor.execute("INSERT OR IGNORE INTO articles (title, datePublished, link, summary, RSS) " \
                        "VALUES (?, ?, ?, ?, ?)", \
                        (article["title"],  \
                        article["datePublished"], \
                        article["link"],  \
                        article["summary"], \
                        article["RSS"]))
    connection.commit()

pushToSQLite(feed)
pushToSQLite(feed2)
pushToSQLite(feed3)
pushToSQLite(feed4)
pushToSQLite(feed5)
pushToSQLite(feed6)
print(connection.execute("SELECT COUNT(*) FROM articles").fetchone())