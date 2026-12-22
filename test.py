import feedparser
import json
import sqlite3

url = "http://feeds.bbci.co.uk/news/world/rss.xml"

# Gets relevant details from RSS
feed = feedparser.parse(url)

print(feed.entries[0].title)
print(feed.entries[0].title_detail)