import feedparser
import csv

url = "https://arxiv.org/rss/cs.LG"
feed = feedparser.parse(url)

with open("papers_test.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["标题", "链接"])
    for entry in feed.entries[:3]:
        writer.writerow([entry.title, entry.link])

print("保存完成！")
