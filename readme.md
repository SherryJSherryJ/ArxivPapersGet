# ArxivPapersGet

用 AI 自动抓取 arXiv 最新论文，翻译成中文并整理为 CSV 文件。

> 本项目代码由 AI 辅助生成，使用 Python 编写，调用阿里云百炼平台的千问大模型（qwen-turbo）。

---

## 环境配置

本项目使用 Miniconda3 管理环境。

```bash
conda create -n ArxivPapersGet python=3.10
conda activate ArxivPapersGet
conda install -c conda-forge feedparser openai
```

---

## API Key 配置

在使用前，将代码中的 `API_KEY` 替换为你自己的阿里云百炼 API Key：

```python
API_KEY = "你的key"
```

可以先运行 `0_test_key.py` 验证 Key 是否可用，正确输出应为：

```
你好，世界
```

---

## 文件说明

| 文件 | 说明 | 预期输出 |
|------|------|----------|
| `0_test_key.py` | 测试 API Key 是否可用 | 终端输出"你好，世界" |
| `1_paper_test.py` | 测试能否从 arXiv 拉取论文 | 终端输出 3 篇论文的标题和链接 |
| `2_paper_csv.py` | 测试能否将论文整理为 CSV | 生成 `paper_test.csv` |
| `3_paper_3.py` | 拉取最新 3 篇论文，翻译为中文并生成 CSV | 生成 `papers_YYYYMMDD.csv` |
| `4_paper_total.py` | 拉取最近 3 小时内新发表的论文并生成 CSV | 生成 `papers_YYYYMMDD.csv` |

> `3_paper_3.py` 中的数量 `3` 可根据需求自行修改。
> `4_paper_total.py` 中的时间范围 `3小时` 可根据需求自行修改。

---

## 使用流程

```
1. 配置环境
2. 填入 API Key
3. 运行 test_key.py 验证配置
4. 根据需求运行 3_paper_3.py 或 4_paper_total.py
```