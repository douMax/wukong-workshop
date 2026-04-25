# 简介

本 Workshop 以《黑神话：悟空》的 Steam 评论数据集（约 8,000 条）为素材，带你从零开始体验 **AI 辅助文本分析**的完整流程。

## 流程概览

1. **环境准备** — 安装 Python、VS Code 及 AI Agent（Copilot / Cline + DeepSeek）
2. **数据探索** — EDA 预处理：数据结构、文本长度分布、词频分析、时间趋势
3. **主题建模** — 使用 LDA 无监督提取评论中的核心话题
4. **扩展分析** — 情感分析、共现网络分析等多种文本挖掘方法

::: tip 工作流
在 VS Code 中向 AI Agent 发送提示词 → AI 自动生成 Python 分析代码 → 运行并查看可视化结果
:::

## 技术栈

| 工具                  | 用途                  |
| --------------------- | --------------------- |
| Python 3.11+          | 数据分析运行环境      |
| VS Code               | 代码编辑器 + 集成终端 |
| Cline / Copilot       | AI 编程助手（Agent）  |
| DeepSeek / OpenRouter | LLM API 服务          |
| pandas, matplotlib    | 数据处理与可视化      |
| sklearn, gensim       | 主题建模 (LDA)        |
| nltk, jieba           | 中英文文本预处理      |
| networkx              | 共现网络分析          |

## 快速开始

### 1. 安装环境

参考 [环境安装](/setup) 完成 Python、VS Code 和 AI Agent 的配置。

### 2. 安装 Python 依赖

```bash
pip install pandas numpy matplotlib nltk scikit-learn gensim vaderSentiment networkx jieba
```

### 3. 开始分析

前往 [演示步骤](/demo/) 查看从 EDA 到主题建模的完整流程，或直接查看 [分析思路与提示词](/analysis/) 获取可复用的提示词模板。
