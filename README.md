# 🐵 Black Myth Wukong — Steam Reviews Workshop

**AI 辅助科研 Workshop 项目** — 对《黑神话：悟空》Steam 评论进行文本分析与主题建模。

> 这是一个动手实操的 Workshop 项目，使用 **VS Code + Cline + DeepSeek API** 工作流，通过自然语言驱动 AI 生成分析代码，完成从数据处理到可视化的全流程。

---

## 📂 项目结构

```
wukong-workshop/
├── index.html                          # 🪟 环境安装教程（Windows & macOS）
├── analysis_cards.html                 # 📇 分析方法知识卡片（主题/情感/共现）
├── topic_analysis_results.md           # 📊 双语主题建模结果报告
├── topic_distribution.png              # 📈 主题分布柱状图（英文）
├── topic_distribution_bilingual.png    # 📈 主题分布柱状图（中英双语）
├── .gitignore
├── prompts/                            # 📝 AI 提示词（用于驱动 Cline 生成代码）
│   ├── eda.md                          #   EDA 探索性数据分析脚本提示词
│   ├── topic-modeling.md               #   主题建模脚本提示词
│   └── prompt.md                       #   综合分析脚本提示词（主题+情感+共现）
└── scripts/                            # 🐍 Python 分析脚本
    ├── check_languages.py              #   检查数据集中语言分布
    ├── preprocess_data.py              #   数据预处理（筛选中英文优质评论）
    ├── topic_modeling.py               #   英文 LDA 主题建模
    └── topic_modeling_bilingual.py     #   中英双语 LDA 主题建模
```

---

## 🚀 快速开始

### 1. 环境准备

参考 [`index.html`](index.html) 完成以下安装：

- **Python 3.11+**
- **VS Code**
- **Cline 插件** + **DeepSeek API 配置**

### 2. 安装依赖

```bash
pip install pandas numpy matplotlib nltk scikit-learn gensim vaderSentiment networkx jieba
```

### 3. 运行分析

```bash
# 数据预处理：从原始数据中筛选中英文优质评论
cd scripts
python preprocess_data.py

# 英文主题建模
python topic_modeling.py

# 中英双语主题建模
python topic_modeling_bilingual.py

# 检查语言分布
python check_languages.py
```

---

## 📖 项目说明

### 🎯 分析目标

对《黑神话：悟空》Steam 评论数据进行文本挖掘，自动发现玩家讨论的核心话题，量化各话题占比。

### 🧠 分析方法

| 方法                              | 说明                              | 核心工具                     |
| --------------------------------- | --------------------------------- | ---------------------------- |
| **主题建模 (Topic Modeling)**     | 使用 LDA 无监督提取 8 个核心话题  | `sklearn`, `gensim`, `jieba` |
| **情感分析 (Sentiment Analysis)** | 使用 VADER 对每条评论进行情感评分 | `vaderSentiment`             |
| **共现分析 (Co-occurrence)**      | 挖掘词语关联网络，发现概念间联系  | `networkx`, `matplotlib`     |

### 📊 分析结果

基于 **994 条**中英文评论的 LDA 主题建模，共提取 **8 个主题**：

| 主题    | 占比   | 核心关键词                      |
| ------- | ------ | ------------------------------- |
| Topic 1 | 4.13%  | monkey, goty, china             |
| Topic 2 | 22.99% | game, good, fun, graphics, best |
| Topic 3 | 4.56%  | 闪避, 神作, 打断, 简单          |
| Topic 4 | 2.45%  | 垃圾, 半成品, 恶心 (负面反馈)   |
| Topic 5 | 6.88%  | 好玩, 国产, 3A, 大学生          |
| Topic 6 | 22.89% | game, boss, combat, wukong      |
| Topic 7 | 3.36%  | monke, peak, dlc                |
| Topic 8 | 32.74% | 游戏, 剧情, 神话, boss, 设计    |

> 详细结果见 [`topic_analysis_results.md`](topic_analysis_results.md)

---

## 🛠️ 脚本详解

### [`scripts/preprocess_data.py`](scripts/preprocess_data.py)

- 从原始 CSV 中筛选高质量中文（500 条）和英文（500 条）评论
- 过滤无意义内容（纯数字、过短文本等）
- 设置随机种子保证可复现

### [`scripts/topic_modeling.py`](scripts/topic_modeling.py)

- 纯英文 LDA 主题建模
- 使用 CountVectorizer（unigram + bigram）
- 输出 8 个主题的 Top 10 关键词及分布图

### [`scripts/topic_modeling_bilingual.py`](scripts/topic_modeling_bilingual.py)

- 中英双语 LDA 主题建模
- 中文使用 `jieba` 分词 + 自定义停用词表
- 英文使用正则分词 + NLTK 停用词
- 输出 Markdown 报告 + 分布图

### [`scripts/check_languages.py`](scripts/check_languages.py)

- 快速查看数据集中各语言评论的数量分布

---

## 🧩 提示词说明

`prompts/` 目录下的文件是用于驱动 Cline（AI 编程助手）的提示词模板，格式为 Markdown：

- **[`eda.md`](prompts/eda.md)** — 要求 AI 编写 EDA 脚本（基本统计、词频、时间分布）
- **[`topic-modeling.md`](prompts/topic-modeling.md)** — 要求 AI 编写主题建模脚本
- **[`prompt.md`](prompts/prompt.md)** — 综合要求（主题建模 + 情感分析 + 共现分析）

直接在 Cline 面板中粘贴对应内容，AI 便会自动生成完整 Python 脚本。

---

## 📚 参考资料

- [LDA 主题模型 (Wikipedia)](https://en.wikipedia.org/wiki/Latent_Dirichlet_allocation)
- [VADER 情感分析](https://github.com/cjhutto/vaderSentiment)
- [NetworkX 网络分析](https://networkx.org/)
- [Cline VS Code 插件](https://marketplace.visualstudio.com/items?itemName=saoudrizwan.claude-dev)
- [DeepSeek API](https://platform.deepseek.com/)

---

## 📄 许可证

本项目仅用于教育 & Workshop 教学目的。
