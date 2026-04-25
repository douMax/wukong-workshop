# 共现分析（Co-occurrence Analysis）提示词

我有一份黑神话悟空的 Steam 评论数据集，共 8000 条，存储在 CSV 文件中。

## 第一步：数据探索

请先读取 CSV 文件并：

1. 打印所有列名和数据类型
2. 显示前 5 行数据样例
3. 统计数据基本信息（总行数、缺失值等）
4. 确认评论文本所在的列名

## 第二步：共现网络分析

挖掘词语之间的关联网络，揭示玩家习惯将哪些概念联系在一起讨论。

### 分析目标

- 发现词语之间的关联模式
- 识别话题的核心枢纽词
- 理解玩家如何将不同概念联系在一起
- 例如："Boss + 难度"、"画面 + 优化"、"剧情 + 西游记"等

### 技术要求

#### 1. 文本预处理

- **英文文本**：
  - 使用 `nltk` 进行分词（word_tokenize）
  - 转换为小写
  - 过滤停用词（使用 nltk.corpus.stopwords）
  - 过滤标点符号和数字
  - 词性标注，保留名词、动词、形容词

- **中文文本**：
  - 使用 `jieba` 进行分词
  - 加载自定义词典（游戏相关术语）
  - 过滤停用词（使用中文停用词表）
  - 保留有意义的词语（长度 ≥ 2）

#### 2. 共现矩阵构建

- 统计词对在同一条评论中同时出现的次数
- 使用滑动窗口方法（窗口大小可设为整条评论或固定词数）
- 构建词语共现矩阵（对称矩阵）
- 筛选高频词（如出现次数 > 50 的词）

#### 3. 网络图构建

使用 **NetworkX** 构建词语关联网络：

- **节点**：词语
  - 节点大小 = 词频（出现次数）
  - 节点颜色 = 社区/聚类（使用社区发现算法）
- **边**：共现关系
  - 边的粗细 = 共现次数
  - 只保留共现次数 > 阈值的边（如 > 10）
- **布局算法**：
  - `spring_layout`（力导向布局）
  - `kamada_kawai_layout`（适合中小型网络）

#### 4. 网络分析指标

计算以下网络指标：

- **度中心性（Degree Centrality）**：识别连接最多的核心词
- **介数中心性（Betweenness Centrality）**：识别桥接不同话题的关键词
- **PageRank**：识别最重要的词语
- **社区检测**：使用 Louvain 算法发现词语聚类

### 结果输出

#### 1. 数据文件

- 词频统计表：`output_cooccurrence/word_frequency.csv`
- 共现矩阵：`output_cooccurrence/cooccurrence_matrix.csv`
- 高频词对排行榜（Top 50）：`output_cooccurrence/top_word_pairs.csv`
- 网络节点属性表：`output_cooccurrence/network_nodes.csv`

#### 2. 统计报告

- 打印总词汇量、高频词数量
- 打印 Top 20 高频词及其出现次数
- 打印 Top 30 高频词对及共现次数
- 打印网络统计信息（节点数、边数、平均度、聚类系数等）
- 打印 Top 10 中心性最高的词语

#### 3. 可视化图表

- **词频条形图**：`word_frequency_bar.png`
  - Top 30 高频词的横向条形图
- **共现矩阵热力图**：`cooccurrence_heatmap.png`
  - Top 30 词语的共现强度热力图
  - 使用 seaborn 的 heatmap
- **词语共现网络图**：`cooccurrence_network.png`
  - 节点大小表示词频
  - 边粗细表示共现强度
  - 节点颜色表示社区
  - 标注 Top 20 核心词的标签
- **交互式网络图**（可选）：`cooccurrence_network.html`
  - 使用 pyvis 或 plotly 生成
  - 支持鼠标悬停查看详细信息
  - 支持拖拽和缩放

### 代码规范

- 数据读取路径用变量 `DATA_PATH` 统一管理
- 输出目录用变量 `OUTPUT_DIR = 'output_cooccurrence/'` 管理
- 每个步骤执行完打印简要统计结果
- 所有图表标题和标签用英文（避免中文字体问题）
- 使用 tqdm 显示处理进度
- 添加详细注释说明算法逻辑

### 推荐 Python 库

- `pandas` - 数据读取和处理
- `numpy` - 数值计算
- `nltk` - 英文文本处理
- `jieba` - 中文分词
- `networkx` - 网络图构建和分析
- `matplotlib` - 基础绘图
- `seaborn` - 热力图绘制
- `pyvis` - 交互式网络可视化（可选）
- `python-louvain` / `community` - 社区检测
- `tqdm` - 进度条显示

### 示例代码结构

```python
import pandas as pd
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter, defaultdict
from itertools import combinations
from tqdm import tqdm

DATA_PATH = 'data/reviews.csv'
OUTPUT_DIR = 'output_cooccurrence/'

def load_and_explore_data():
    """加载数据并探索基本信息"""
    pass

def preprocess_text(text):
    """文本预处理：分词、去停用词"""
    # 返回词语列表
    pass

def build_cooccurrence_matrix(documents, min_freq=50):
    """构建词语共现矩阵"""
    # 1. 统计词频
    word_freq = Counter()
    for doc in documents:
        word_freq.update(doc)

    # 2. 筛选高频词
    high_freq_words = {word for word, freq in word_freq.items() if freq >= min_freq}

    # 3. 构建共现矩阵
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

    # 添加节点（词语）
    for word, freq in word_freq.items():
        G.add_node(word, weight=freq)

    # 添加边（共现关系）
    for (w1, w2), count in cooccurrence.items():
        if count >= min_cooccur:
            G.add_edge(w1, w2, weight=count)

    return G

def analyze_network(G):
    """分析网络指标"""
    print(f"Network Statistics:")
    print(f"  Nodes: {G.number_of_nodes()}")
    print(f"  Edges: {G.number_of_edges()}")
    print(f"  Average Degree: {sum(dict(G.degree()).values()) / G.number_of_nodes():.2f}")

    # 中心性分析
    degree_cent = nx.degree_centrality(G)
    betweenness_cent = nx.betweenness_centrality(G)
    pagerank = nx.pagerank(G)

    return degree_cent, betweenness_cent, pagerank

def visualize_network(G, output_path):
    """可视化网络图"""
    plt.figure(figsize=(20, 20))

    # 布局
    pos = nx.spring_layout(G, k=2, iterations=50)

    # 节点大小和颜色
    node_sizes = [G.nodes[node]['weight'] * 10 for node in G.nodes()]

    # 社区检测
    import community
    communities = community.best_partition(G)
    node_colors = [communities[node] for node in G.nodes()]

    # 边的粗细
    edge_widths = [G[u][v]['weight'] / 10 for u, v in G.edges()]

    # 绘制
    nx.draw_networkx_nodes(G, pos, node_size=node_sizes,
                          node_color=node_colors, cmap=plt.cm.Set3, alpha=0.8)
    nx.draw_networkx_edges(G, pos, width=edge_widths, alpha=0.3)

    # 只标注高度中心性的节点
    degree_cent = nx.degree_centrality(G)
    top_nodes = sorted(degree_cent.items(), key=lambda x: x[1], reverse=True)[:20]
    labels = {node: node for node, _ in top_nodes}
    nx.draw_networkx_labels(G, pos, labels, font_size=12, font_family='sans-serif')

    plt.axis('off')
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()

def visualize_heatmap(cooccurrence, top_words, output_path):
    """绘制共现矩阵热力图"""
    # 构建矩阵
    matrix = np.zeros((len(top_words), len(top_words)))
    word_to_idx = {word: i for i, word in enumerate(top_words)}

    for (w1, w2), count in cooccurrence.items():
        if w1 in word_to_idx and w2 in word_to_idx:
            i, j = word_to_idx[w1], word_to_idx[w2]
            matrix[i, j] = count
            matrix[j, i] = count

    # 绘制热力图
    plt.figure(figsize=(14, 12))
    sns.heatmap(matrix, xticklabels=top_words, yticklabels=top_words,
                cmap='YlOrRd', annot=False, fmt='d', cbar_kws={'label': 'Co-occurrence Count'})
    plt.title('Word Co-occurrence Heatmap (Top 30 Words)', fontsize=16, pad=20)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == '__main__':
    # 1. 加载数据
    df = load_and_explore_data()

    # 2. 文本预处理
    print("Preprocessing text...")
    documents = df['review_text'].apply(preprocess_text).tolist()

    # 3. 构建共现矩阵
    word_freq, cooccurrence, high_freq_words = build_cooccurrence_matrix(documents)

    # 4. 构建网络图
    G = build_network_graph(cooccurrence, word_freq)

    # 5. 网络分析
    degree_cent, betweenness_cent, pagerank = analyze_network(G)

    # 6. 可视化
    visualize_network(G, f'{OUTPUT_DIR}cooccurrence_network.png')

    # 7. 保存结果
    # ... 保存各种统计结果到 CSV
```

### 高级分析（可选）

1. **时间演化分析**
   - 按时间段（如按月）分别构建共现网络
   - 观察词语关联模式随时间的变化
   - 识别新出现或消失的话题

2. **情感-共现交叉分析**
   - 分别分析正面评论和负面评论的词语共现
   - 对比两者的网络结构差异
   - 识别正面/负面情感的特征词对

3. **子图提取**
   - 提取特定主题的子网络（如"性能优化"相关词语）
   - 深入分析特定话题的讨论结构
