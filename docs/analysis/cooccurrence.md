# 共现分析提示词

挖掘词语之间的关联网络，揭示玩家习惯将哪些概念联系在一起讨论。

## 适用研究问题

- 哪些概念被玩家关联在一起？
- "Boss + 难度" 还是 "画面 + 优化"？
- 哪个词是话题核心枢纽？

## 技术要点

### 文本预处理

**英文文本**：

- 使用 `nltk` 分词（word_tokenize）
- 转换为小写，过滤停用词、标点和数字
- 词性标注，保留名词、动词、形容词

**中文文本**：

- 使用 `jieba` 分词 + 自定义游戏术语词典
- 过滤停用词，保留有意义的词语（长度 ≥ 2）

### 共现矩阵构建

- 统计词对在同一条评论中同时出现的次数
- 筛选高频词（如出现次数 > 50 的词）
- 构建对称共现矩阵

### 网络图构建

使用 **NetworkX** 构建词语关联网络：

- **节点**：词语（大小 = 词频，颜色 = 社区聚类）
- **边**：共现关系（粗细 = 共现次数）
- **布局**：`spring_layout` 或 `kamada_kawai_layout`

### 网络分析指标

- **度中心性** — 识别连接最多的核心词
- **介数中心性** — 识别桥接不同话题的关键词
- **PageRank** — 识别最重要的词语
- **社区检测** — Louvain 算法发现词语聚类

## 推荐 Python 库

<div class="tech-tags">
  <span class="tech-tag">pandas</span>
  <span class="tech-tag">numpy</span>
  <span class="tech-tag">networkx</span>
  <span class="tech-tag">nltk</span>
  <span class="tech-tag">jieba</span>
  <span class="tech-tag">matplotlib</span>
  <span class="tech-tag">seaborn</span>
  <span class="tech-tag">python-louvain</span>
  <span class="tech-tag">tqdm</span>
</div>

## 提示词

```
我有一份黑神话悟空的 Steam 评论数据集，共 8000 条，存储在 CSV 文件中。

第一步：数据探索
请先读取 CSV 文件并：
1. 打印所有列名和数据类型
2. 显示前 5 行数据样例
3. 统计数据基本信息（总行数、缺失值等）
4. 确认评论文本所在的列名

第二步：共现网络分析
挖掘词语之间的关联网络，揭示玩家习惯将哪些概念联系在一起讨论。

分析目标：
- 发现词语之间的关联模式
- 识别话题的核心枢纽词
- 理解玩家如何将不同概念联系在一起
- 例如："Boss + 难度"、"画面 + 优化"、"剧情 + 西游记"等

技术要求：
1. 文本预处理
   - 英文文本：使用 nltk 分词，转换为小写，过滤停用词和标点
   - 中文文本：使用 jieba 分词，过滤停用词，保留长度≥2的词语

2. 共现矩阵构建
   - 统计词对在同一条评论中同时出现的次数
   - 筛选高频词（出现次数 > 50）
   - 构建对称共现矩阵

3. 网络图构建（使用 NetworkX）
   - 节点大小 = 词频，节点颜色 = 社区聚类
   - 边粗细 = 共现次数，只保留共现次数 > 阈值的边
   - 使用 spring_layout 力导向布局
   - 使用 Louvain 算法进行社区检测

4. 网络分析指标
   - 度中心性、介数中心性、PageRank
   - 打印 Top 10 中心性最高的词语

结果输出：
- 词频条形图：word_frequency_bar.png
- 共现矩阵热力图：cooccurrence_heatmap.png
- 词语共现网络图：cooccurrence_network.png
- 高频词对排行榜（Top 50）
- 保存到 output_cooccurrence/ 目录

代码规范：
- 数据读取路径用变量 DATA_PATH 统一管理
- 输出目录用变量 OUTPUT_DIR = 'output_cooccurrence/' 管理
- 每个步骤执行完打印简要统计结果
- 所有图表标题和标签用英文
- 使用 tqdm 显示处理进度

推荐 Python 库：pandas, numpy, networkx, nltk, jieba, matplotlib, seaborn, python-louvain, tqdm
```

## 示例代码结构

```python
import pandas as pd
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter, defaultdict
from itertools import combinations
from tqdm import tqdm

DATA_PATH = 'data/reviews.csv'
OUTPUT_DIR = 'output_cooccurrence/'

def build_cooccurrence_matrix(documents, min_freq=50):
    """构建词语共现矩阵"""
    word_freq = Counter()
    for doc in documents:
        word_freq.update(doc)

    high_freq_words = {word for word, freq in word_freq.items() if freq >= min_freq}

    cooccurrence = defaultdict(int)
    for doc in tqdm(documents, desc="Building co-occurrence matrix"):
        words = [w for w in doc if w in high_freq_words]
        for w1, w2 in combinations(set(words), 2):
            pair = tuple(sorted([w1, w2]))
            cooccurrence[pair] += 1

    return word_freq, cooccurrence, high_freq_words

def build_network_graph(cooccurrence, word_freq, min_cooccur=10):
    """构建词语共现网络图"""
    G = nx.Graph()
    for (w1, w2), count in cooccurrence.items():
        if count >= min_cooccur:
            G.add_edge(w1, w2, weight=count)
    return G
```

## 高级分析（可选）

- **时间演化分析**：按月构建共现网络，观察词语关联模式随时间的变化
- **情感-共现交叉分析**：分别分析正面/负面评论的词语共现，对比网络结构差异
- **子图提取**：提取特定主题的子网络，深入分析特定话题的讨论结构

## 预期输出

| 文件                       | 说明                  |
| -------------------------- | --------------------- |
| `word_frequency_bar.png`   | Top 30 高频词条形图   |
| `cooccurrence_heatmap.png` | Top 30 词语共现热力图 |
| `cooccurrence_network.png` | 词语共现网络可视化    |
| `word_frequency.csv`       | 词频统计表            |
| `top_word_pairs.csv`       | 高频词对排行榜        |
