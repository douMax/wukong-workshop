# 情感分析（Sentiment Analysis）提示词

我有一份黑神话悟空的 Steam 评论数据集，共 8000 条，存储在 CSV 文件中。

## 第一步：数据探索

请先读取 CSV 文件并：

1. 打印所有列名和数据类型
2. 显示前 5 行数据样例
3. 统计数据基本信息（总行数、缺失值等）
4. 确认评论文本列和好评/差评标签列的列名

## 第二步：情感分析

判断每条评论的情绪极性，量化玩家的整体满意度与情感趋势变化。

### 分析目标

- 自动识别每条评论的情感倾向（正面、负面、中性）
- 量化玩家整体满意度
- 分析情感随时间的变化趋势
- 探索哪些话题最容易引发负面情绪

### 技术要求

#### 方案一：基于规则的快速分析（推荐用于英文）

使用 **VADER (Valence Aware Dictionary and sEntiment Reasoner)**：

- 专门针对社交媒体文本设计
- 无需训练，开箱即用
- 输出 compound score（-1 到 +1）
- 适合处理包含表情符号、俚语的非正式文本

#### 方案二：基于深度学习的精细分析

使用预训练的 **BERT** 或 **RoBERTa** 模型：

- 使用 `transformers` 库加载预训练模型
- 英文推荐：`cardiffnlp/twitter-roberta-base-sentiment`
- 中文推荐：`uer/roberta-base-finetuned-chinanews-chinese`
- 可以捕捉更复杂的语义和上下文

### 分析步骤

1. **情感评分**
   - 对每条评论计算情感分数
   - VADER: compound score (-1 到 +1)
   - BERT: 正面/负面/中性的概率分布

2. **情感分类**
   - 正面：score > 0.05
   - 负面：score < -0.05
   - 中性：-0.05 ≤ score ≤ 0.05

3. **验证分析**
   - 与 Steam 的好评/差评标签（voted_up）对比
   - 计算分类准确率、混淆矩阵
   - 分析不一致的案例（如差评但情感正面）

4. **时间趋势分析**
   - 按月或按周统计平均情感分数
   - 绘制情感随时间变化的趋势图
   - 标注重要事件（如游戏更新、补丁发布）

5. **主题-情感交叉分析**（可选）
   - 结合主题分析结果
   - 分析不同主题的情感分布
   - 找出最受好评和最受批评的话题

### 结果输出

1. **数据文件**
   - 将情感分数和分类结果添加到原数据集
   - 保存为 `output_sentiment/reviews_with_sentiment.csv`

2. **统计报告**
   - 打印整体情感分布（正面/负面/中性的数量和比例）
   - 与 voted_up 标签的吻合率
   - 平均情感分数

3. **可视化图表**
   - 情感分数分布直方图：`sentiment_score_distribution.png`
   - 情感分类饼图：`sentiment_pie_chart.png`
   - 情感随时间变化趋势图：`sentiment_over_time.png`
   - 情感-标签混淆矩阵热力图：`sentiment_confusion_matrix.png`

### 代码规范

- 数据读取路径用变量 `DATA_PATH` 统一管理
- 输出目录用变量 `OUTPUT_DIR = 'output_sentiment/'` 管理
- 每个步骤执行完打印简要统计结果
- 所有图表标题和标签用英文（避免中文字体问题）
- 添加进度条显示处理进度（使用 tqdm）

### 推荐 Python 库

- `pandas` - 数据读取和处理
- `vaderSentiment` - VADER 情感分析
- `transformers` - BERT/RoBERTa 模型
- `torch` - PyTorch 深度学习框架
- `textblob` - 简单的情感分析（备选）
- `matplotlib` / `seaborn` - 数据可视化
- `sklearn` - 混淆矩阵等评估指标
- `tqdm` - 进度条显示

### 示例代码结构

```python
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt
import seaborn as sns
from tqdm import tqdm

DATA_PATH = 'data/reviews.csv'
OUTPUT_DIR = 'output_sentiment/'

def load_and_explore_data():
    """加载数据并探索基本信息"""
    pass

def analyze_sentiment_vader(text):
    """使用 VADER 分析情感"""
    analyzer = SentimentIntensityAnalyzer()
    scores = analyzer.polarity_scores(text)
    return scores['compound']

def classify_sentiment(score):
    """将情感分数分类为正面/负面/中性"""
    if score > 0.05:
        return 'positive'
    elif score < -0.05:
        return 'negative'
    else:
        return 'neutral'

def validate_with_labels(df):
    """与 Steam 标签对比验证"""
    pass

def visualize_sentiment(df):
    """可视化情感分析结果"""
    pass

def analyze_sentiment_over_time(df):
    """分析情感随时间的变化"""
    pass

if __name__ == '__main__':
    # 1. 加载数据
    df = load_and_explore_data()

    # 2. 情感分析
    tqdm.pandas(desc="Analyzing sentiment")
    df['sentiment_score'] = df['review_text'].progress_apply(analyze_sentiment_vader)
    df['sentiment_class'] = df['sentiment_score'].apply(classify_sentiment)

    # 3. 验证和统计
    validate_with_labels(df)

    # 4. 可视化
    visualize_sentiment(df)
    analyze_sentiment_over_time(df)

    # 5. 保存结果
    df.to_csv(f'{OUTPUT_DIR}reviews_with_sentiment.csv', index=False)
```
