# 情感分析提示词

判断每条评论的情绪极性，量化玩家的整体满意度与情感趋势变化。

## 适用研究问题

- 玩家整体满意度如何？
- 哪些话题最容易引发负面情绪？
- 情感随版本更新如何演变？

## 技术方案

### 方案一：基于规则的快速分析 <Badge type="tip" text="推荐英文" />

使用 **VADER (Valence Aware Dictionary and sEntiment Reasoner)**：

- 专门针对社交媒体文本设计
- 无需训练，开箱即用
- 输出 compound score（-1 到 +1）
- 适合处理包含表情符号、俚语的非正式文本

### 方案二：基于深度学习的精细分析

使用预训练的 **BERT** 或 **RoBERTa** 模型：

- 英文推荐：`cardiffnlp/twitter-roberta-base-sentiment`
- 中文推荐：`uer/roberta-base-finetuned-chinanews-chinese`
- 可以捕捉更复杂的语义和上下文

## 分析步骤

1. **情感评分** — 对每条评论计算情感分数（-1 到 +1）
2. **情感分类** — 正面 (>0.05) / 负面 (<-0.05) / 中性
3. **验证分析** — 与 Steam 好评/差评标签对比，计算准确率
4. **时间趋势** — 按月统计平均情感分数的变化
5. **交叉分析**（可选）— 结合主题分析，找出情感最两极化的话题

## 推荐 Python 库

<div class="tech-tags">
  <span class="tech-tag">pandas</span>
  <span class="tech-tag">vaderSentiment</span>
  <span class="tech-tag">transformers</span>
  <span class="tech-tag">torch</span>
  <span class="tech-tag">textblob</span>
  <span class="tech-tag">matplotlib</span>
  <span class="tech-tag">seaborn</span>
  <span class="tech-tag">sklearn</span>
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
4. 确认评论文本列和好评/差评标签列的列名

第二步：情感分析
判断每条评论的情绪极性，量化玩家的整体满意度与情感趋势变化。

分析目标：
- 自动识别每条评论的情感倾向（正面、负面、中性）
- 量化玩家整体满意度
- 分析情感随时间的变化趋势
- 探索哪些话题最容易引发负面情绪

技术要求：
方案一：基于规则的快速分析（推荐用于英文）
使用 VADER：
- 专门针对社交媒体文本设计，无需训练
- 输出 compound score（-1 到 +1）

方案二：基于深度学习的精细分析
使用预训练 BERT/RoBERTa 模型：
- 英文推荐：cardiffnlp/twitter-roberta-base-sentiment
- 中文推荐：uer/roberta-base-finetuned-chinanews-chinese

分析步骤：
1. 情感评分：对每条评论计算情感分数
2. 情感分类：正面(>0.05) / 负面(<-0.05) / 中性
3. 验证分析：与 Steam 好评/差评标签对比，计算准确率和混淆矩阵
4. 时间趋势：按月统计平均情感分数，绘制趋势图
5. 主题-情感交叉分析（可选）

结果输出：
- 情感分数分布直方图：sentiment_score_distribution.png
- 情感分类饼图：sentiment_pie_chart.png
- 情感随时间变化趋势图：sentiment_over_time.png
- 情感-标签混淆矩阵热力图：sentiment_confusion_matrix.png
- 将结果保存到 output_sentiment/ 目录

代码规范：
- 数据读取路径用变量 DATA_PATH 统一管理
- 输出目录用变量 OUTPUT_DIR = 'output_sentiment/' 管理
- 每个步骤执行完打印简要统计结果
- 所有图表标题和标签用英文
- 添加进度条显示处理进度（使用 tqdm）

推荐 Python 库：pandas, vaderSentiment, transformers, torch, textblob, matplotlib, seaborn, sklearn, tqdm
```

## 示例代码结构

```python
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt
from tqdm import tqdm

DATA_PATH = 'data/reviews.csv'
OUTPUT_DIR = 'output_sentiment/'

def analyze_sentiment_vader(text):
    """使用 VADER 分析情感"""
    analyzer = SentimentIntensityAnalyzer()
    scores = analyzer.polarity_scores(text)
    return scores['compound']

def classify_sentiment(score):
    """将情感分数分类"""
    if score > 0.05:
        return 'positive'
    elif score < -0.05:
        return 'negative'
    else:
        return 'neutral'

if __name__ == '__main__':
    df = pd.read_csv(DATA_PATH)
    tqdm.pandas(desc="Analyzing sentiment")
    df['sentiment_score'] = df['review_text'].progress_apply(analyze_sentiment_vader)
    df['sentiment_class'] = df['sentiment_score'].apply(classify_sentiment)
```

## 预期输出

| 文件                               | 说明                 |
| ---------------------------------- | -------------------- |
| `sentiment_score_distribution.png` | 情感分数分布直方图   |
| `sentiment_pie_chart.png`          | 情感分类饼图         |
| `sentiment_over_time.png`          | 情感随时间变化趋势图 |
| `sentiment_confusion_matrix.png`   | 情感-标签混淆矩阵    |
| `reviews_with_sentiment.csv`       | 带情感标签的完整数据 |
