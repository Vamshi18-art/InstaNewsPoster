import feedparser
import random

def get_fresh_news():
    topics = ["education", "technology", "business", "economy", "science", "health", "politics"]
    topic = random.choice(topics)
    url = f"https://news.google.com/rss/search?q={topic}+india&hl=en-IN&gl=IN&ceid=IN:en"

    feed = feedparser.parse(url)
    return [{'title': entry.title, 'link': entry.link} for entry in feed.entries[:2]]