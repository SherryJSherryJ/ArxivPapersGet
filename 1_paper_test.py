import feedparser

url = "https://arxiv.org/rss/cs.LG"

feed = feedparser.parse(url)

for entry in feed.entries[:3]:

    title = entry.title
    link = entry.link

    print(title)
