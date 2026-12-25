import feedparser
import time
from turso_http import Connection
from dotenv import load_dotenv
from API.article_dates import publication_timestamp

load_dotenv()

REFRESH_INTERVAL_SECONDS = 45 * 60

SOURCES = (
    "http://feeds.bbci.co.uk/news/world/rss.xml",
    "http://feeds.bbci.co.uk/news/technology/rss.xml",
    "http://feeds.bbci.co.uk/sport/rss.xml",
    "https://www.aljazeera.com/xml/rss/all.xml",
    "https://feeds.feedburner.com/TheHackersNews",
    "https://www.wired.com/feed/rss",
)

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

try:
    cursor.execute(
        "ALTER TABLE articles ADD COLUMN publishedTimestamp INTEGER NOT NULL DEFAULT 0"
    )
except RuntimeError as error:
    if "duplicate column" not in str(error).lower():
        raise

cursor.execute("CREATE INDEX IF NOT EXISTS idx_article_timestamp ON articles (publishedTimestamp DESC, title DESC)")

cursor.execute("SELECT title, datePublished FROM articles")
for title, date_published in cursor.rows:
    cursor.execute(
        "UPDATE articles SET publishedTimestamp = ? WHERE title = ?",
        (publication_timestamp(date_published), title),
    )
connection.commit()

# Extracts data and pushes it to the database.
def pushToSQLite(feed):
    for art in feed.entries:
        article = {
            "title": art.get("title", ""),
            "datePublished": art.get("published", art.get("updated", "")),
            "link": art.get("link", ""),
            "summary": art.get("summary", art.get("description", "")),
            "RSS": feed.href,
        }
        if not article["title"] or not article["link"]:
            continue
        timestamp = publication_timestamp(article["datePublished"])
        cursor.execute("INSERT OR IGNORE INTO articles "
                        "(title, datePublished, link, summary, RSS, publishedTimestamp) "
                        "VALUES (?, ?, ?, ?, ?, ?)",
                        (article["title"],  \
                        article["datePublished"], \
                        article["link"],  \
                        article["summary"], \
                        article["RSS"],
                        timestamp))
    connection.commit()


def refresh_all_sources():
    for source in SOURCES:
        try:
            feed = feedparser.parse(source)
            if feed.bozo and not feed.entries:
                print(f"Could not refresh {source}: {feed.bozo_exception}")
                continue
            pushToSQLite(feed)
        except Exception as error:
            print(f"Could not refresh {source}: {error}")


if __name__ == "__main__":
    while True:
        refresh_all_sources()
        print(connection.execute("SELECT COUNT(*) FROM articles").fetchone())
        time.sleep(REFRESH_INTERVAL_SECONDS)