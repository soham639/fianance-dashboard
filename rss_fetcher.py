
import feedparser

RSS_FEEDS = [
    "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms",
]

def fetch_news():
    data = []
    for feed_url in RSS_FEEDS:
        feed = feedparser.parse(feed_url)
        for item in feed.entries:
            data.append({
                "title": item.title,
                "link": item.link,
                "published": item.get("published", "")
            })
    return data
