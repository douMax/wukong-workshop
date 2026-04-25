# 分析思路与提示词

本节介绍 Workshop 中使用的 4 种文本分析方法，以及对应的 AI 提示词模板。

::: tip 使用方法
将提示词复制给 AI 助手（Cline、Copilot、ChatGPT 等），AI 会先探索数据结构，然后自动生成对应的分析代码。可根据实际需求调整参数。
:::

## 分析方法概览

<div class="analysis-cards">

<div class="analysis-card card-blue">
<div class="en-label">Topic Modeling</div>

#### 🔬 主题分析

自动发现评论中反复出现的核心话题，将 8,000 条评论归纳为若干主题群。使用 LDA 无监督聚类，输出每个主题的关键词分布。

**核心工具**：`gensim` · `sklearn` · `pyLDAvis` · `nltk`

</div>

<div class="analysis-card card-teal">
<div class="en-label">Sentiment Analysis</div>

#### 💚 情感分析

判断每条评论的情绪极性，量化玩家整体满意度。使用 VADER 规则词典或预训练 BERT 模型，输出 -1 到 +1 的情感分数。

**核心工具**：`vaderSentiment` · `transformers` · `textblob`

</div>

<div class="analysis-card card-coral">
<div class="en-label">Co-occurrence Analysis</div>

#### 🔗 共现分析

挖掘词语之间的关联网络，揭示玩家习惯将哪些概念联系在一起讨论。构建加权词语关联网络图。

**核心工具**：`networkx` · `jieba` · `matplotlib` · `nltk`

</div>

</div>

## 提示词导航

| 分析类型          | 说明                         | 链接                               |
| ----------------- | ---------------------------- | ---------------------------------- |
| 📊 **预分析 EDA** | 数据探索、描述性统计与可视化 | [查看提示词](./eda)                |
| 🔬 **主题分析**   | LDA 主题建模完整提示词       | [查看提示词](./topic-modeling)     |
| 💚 **情感分析**   | VADER / BERT 情感分析提示词  | [查看提示词](./sentiment-analysis) |
| 🔗 **共现分析**   | 词语共现网络分析提示词       | [查看提示词](./cooccurrence)       |

## 综合提示词

如果想一次性完成所有三项分析（主题 + 情感 + 共现），可以使用以下综合提示词：

::: details 点击展开综合提示词

```
我有一份黑神话悟空的 Steam 评论数据集，共 8000 条，存储在 CSV 文件中，
列名为：review_id, review_text, voted_up（True/False）, timestamp。

请帮我编写 Python 脚本，依次完成以下三项分析，每项分析独立成一个函数：

1. 主题分析（Topic Modeling）
   - 使用 LDA 对评论文本进行主题提取，主题数量设为 8
   - 输出每个主题的 Top 10 关键词
   - 输出一张主题占比柱状图，保存为 topic_distribution.png

2. 情感分析（Sentiment Analysis）
   - 使用 VADER 对每条评论打情感分数（compound score）
   - 将评论分为正面（>0.05）、负面（<-0.05）、中性三类
   - 与 voted_up 字段对比，输出吻合率
   - 输出一张情感分布饼图，保存为 sentiment_distribution.png

3. 共现分析（Co-occurrence Analysis）
   - 对评论文本分词（英文用 nltk，过滤停用词）
   - 统计词对在同一条评论中的共现次数，取 Top 30 词对
   - 用 networkx 绘制共现网络图，节点大小=词频，边粗细=共现次数
   - 保存为 cooccurrence_network.png

要求：
- 数据读取路径用变量 DATA_PATH 统一管理
- 每个函数执行完打印简要统计结果
- 所有图表标题和标签用英文（避免中文字体问题）
- 依赖库：pandas, nltk, sklearn, gensim, vaderSentiment, networkx, matplotlib
```

:::
