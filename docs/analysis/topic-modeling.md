# 主题分析提示词

使用 LDA（Latent Dirichlet Allocation）模型对评论文本进行无监督主题提取。

## 适用研究问题

- 玩家在谈论哪些方面？
- 战斗系统、剧情故事、画面表现、性能优化……各占多少比重？
- 评论中反复出现的核心话题有哪些？

## 技术要点

### 文本预处理

- **英文文本**：使用 `nltk` 进行分词和停用词过滤
- **中文文本**：使用 `jieba` 分词，并过滤停用词
- 转换为小写，去除标点符号和数字

### LDA 建模

- 使用 `gensim` 或 `sklearn` 的 LDA 实现
- 主题数量设为 **5-8 个**（可调整）
- 每个主题提取 Top 10 关键词
- 计算每条评论归属的主题分布

### 结果输出

- 每个主题的 Top 10 关键词及权重
- 为每个主题人工标注描述性名称
- 主题占比柱状图
- 交互式主题可视化（pyLDAvis）
- 每条评论的主题归属 CSV

## 推荐 Python 库

<div class="tech-tags">
  <span class="tech-tag">pandas</span>
  <span class="tech-tag">gensim</span>
  <span class="tech-tag">sklearn</span>
  <span class="tech-tag">nltk</span>
  <span class="tech-tag">jieba</span>
  <span class="tech-tag">pyLDAvis</span>
  <span class="tech-tag">matplotlib</span>
  <span class="tech-tag">seaborn</span>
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

第二步：主题建模分析
使用 LDA（Latent Dirichlet Allocation）模型对评论文本进行主题提取：

分析目标：
- 自动发现评论中反复出现的核心话题
- 将 8000 条评论归纳为若干主题群
- 了解玩家在谈论哪些方面（战斗系统、剧情故事、画面表现、性能优化等）

技术要求：
1. 文本预处理
   - 英文文本：使用 nltk 进行分词和停用词过滤
   - 中文文本：使用 jieba 分词，并过滤停用词
   - 转换为小写，去除标点符号和数字

2. LDA 建模
   - 使用 gensim 或 sklearn 的 LDA 实现
   - 主题数量设为 5-8 个（可调整）
   - 每个主题提取 Top 10 关键词
   - 计算每条评论归属的主题分布

3. 结果输出
   - 打印每个主题的 Top 10 关键词及权重
   - 为每个主题人工标注一个描述性名称
   - 生成主题占比柱状图，保存为 output_topic/topic_distribution.png
   - 生成交互式主题可视化（使用 pyLDAvis），保存为 output_topic/lda_visualization.html
   - 将每条评论的主题归属保存到新的 CSV 文件

代码规范：
- 数据读取路径用变量 DATA_PATH 统一管理
- 输出目录用变量 OUTPUT_DIR = 'output_topic/' 管理
- 每个步骤执行完打印简要统计结果
- 所有图表标题和标签用英文（避免中文字体问题）
- 添加适当的注释说明关键步骤

推荐 Python 库：pandas, gensim, sklearn, nltk, jieba, pyLDAvis, matplotlib, seaborn
```

## 示例代码结构

```python
import pandas as pd
from gensim import corpora, models
import matplotlib.pyplot as plt

DATA_PATH = 'data/reviews.csv'
OUTPUT_DIR = 'output_topic/'

def load_and_explore_data():
    """加载数据并探索基本信息"""
    pass

def preprocess_text(text):
    """文本预处理：分词、去停用词等"""
    pass

def train_lda_model(texts, num_topics=8):
    """训练 LDA 模型"""
    pass

def visualize_topics(lda_model, corpus, dictionary):
    """可视化主题分布"""
    pass

if __name__ == '__main__':
    df = load_and_explore_data()
    processed_texts = df['review_text'].apply(preprocess_text)
    lda_model, corpus, dictionary = train_lda_model(processed_texts)
    visualize_topics(lda_model, corpus, dictionary)
```
