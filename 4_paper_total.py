import feedparser
import csv
import time
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime
from openai import OpenAI

# ===== 配置 =====
API_KEY = "这里替换成你自己API的key"       # 替换这里
OUTPUT_FILE      = f"papers_{datetime.now().strftime('%Y%m%d')}.csv"
HOURS = 3                    # 抓取最近3小时（AI说arXiv更新有延迟，建议48小时，但是48小时内容太多了，俺的token经不住消耗啊）

URLS = {
    "cs.LG": "https://arxiv.org/rss/cs.LG",  # 机器学习
    "cs.AI": "https://arxiv.org/rss/cs.AI",  # 人工智能
    "cs.CL": "https://arxiv.org/rss/cs.CL",  # 自然语言处理
    "cs.CV": "https://arxiv.org/rss/cs.CV",  # 计算机视觉
    "cs.DS": "https://arxiv.org/rss/cs.DS",  # 数据结构与算法
    "cs.LO": "https://arxiv.org/rss/cs.LO",  # 逻辑
}

# ===== 初始化客户端 =====
client = OpenAI(
    api_key=API_KEY,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

def get_publish_time(entry):
    """解析论文发布时间"""
    try:
        if hasattr(entry, "published"):
            return parsedate_to_datetime(entry.published)
        elif hasattr(entry, "updated"):
            return parsedate_to_datetime(entry.updated)
    except:
        pass
    return None

def is_within_hours(entry, hours):
    """判断论文是否在指定小时内发布"""
    pub_time = get_publish_time(entry)
    if pub_time is None:
        return True  # 无法判断时间则保留
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)
    return pub_time >= cutoff

def clean_abstract(text):
    """清理摘要中的 HTML 标签"""
    import re
    text = re.sub(r"<[^>]+>", "", text)
    return text.strip()

def summarize(title, abstract):
    """调用 qwen-turbo 翻译标题并根据摘要生成中文梗概"""
    try:
        response = client.chat.completions.create(
            model="qwen-turbo",
            max_tokens=400,
            messages=[
                {
                    "role": "user",
                    "content": f"""请做以下两件事：
1. 把论文标题翻译成中文
2. 根据摘要内容用2-3句话写中文梗概（不要凭标题猜测，要基于摘要）

标题：{title}
摘要：{abstract}

请严格按以下格式回复，不要多余内容：
中文标题：xxx
中文梗概：xxx"""
                }
            ]
        )
        lines = response.choices[0].message.content.strip().split("\n")
        chinese_title = lines[0].replace("中文标题：", "").strip()
        summary = lines[1].replace("中文梗概：", "").strip()
        return chinese_title, summary
    except Exception as e:
        print(f"  ⚠️ API调用失败：{e}")
        return "翻译失败", "总结失败"


# ===== 主程序 =====
all_papers = []

for category, url in URLS.items():
    print(f"\n📥 获取 {category} ...")
    feed = feedparser.parse(url)

    # 过滤时间
    recent = [e for e in feed.entries if is_within_hours(e, HOURS)]
    print(f"  共 {len(feed.entries)} 篇，{HOURS}小时内 {len(recent)} 篇")

    for i, entry in enumerate(recent):
        title = entry.title
        link = entry.link
        abstract = clean_abstract(entry.get("summary", "无摘要"))
        pub_time = get_publish_time(entry)
        pub_str = pub_time.strftime("%Y-%m-%d %H:%M") if pub_time else "未知"

        print(f"  [{i+1}/{len(recent)}] {title}")

        chinese_title, summary = summarize(title, abstract)
        print(f"    → {chinese_title}")
        print(f"    → {summary}")

        all_papers.append({
            "方向": category,
            "发布时间": pub_str,
            "英文标题": title,
            "中文标题": chinese_title,
            "中文梗概": summary,
            "英文摘要": abstract,
            "链接": link,
        })

        time.sleep(0.3)  # 避免 API 限速

# ===== 保存 CSV =====
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
    fieldnames = ["方向", "发布时间", "英文标题", "中文标题", "中文梗概", "英文摘要", "链接"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(all_papers)

print(f"\n✅ 完成！共处理 {len(all_papers)} 篇论文，已保存到 {OUTPUT_FILE}")
