from openai import OpenAI

client = OpenAI(
    api_key="这里替换成你自己API的key",  # 替换这里
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

response = client.chat.completions.create(
    model="qwen-turbo",
    messages=[{"role": "user", "content": "请把这句话翻译成中文：Hello, world!"}]
)

print(response.choices[0].message.content)
