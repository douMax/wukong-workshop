#!/usr/bin/env python3
"""
Topic Modeling on Black Myth: Wukong Steam Reviews
- Uses LDA (Latent Dirichlet Allocation) to extract topics from review text
- Supports both Chinese (schinese) and English reviews
- Saves topic distribution bar chart as topic_distribution.png
"""

import os
import re
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

# NLP & text processing
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Chinese text segmentation
import jieba

# Vectorization & LDA
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation

warnings.filterwarnings("ignore", category=DeprecationWarning)

# ====== CONFIG ======
DATA_PATH = "data/black_myth_wukong_reviews.csv"
N_TOPICS = 8
N_TOP_WORDS = 10
RANDOM_STATE = 42
OUTPUT_DIR = "output_topic"

# Download required NLTK data (handle SSL issues on macOS)
import ssl as _ssl

try:
    _create_unverified_https_context = _ssl._create_unverified_context
except AttributeError:
    pass
else:
    _ssl._create_default_https_context = _create_unverified_https_context

nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("punkt", quiet=True)

# ====== Chinese stopwords ======
_CHINESE_STOPWORDS = set("""
的 了 在 是 我 有 和 就 不 人 都 一 一个 上 也 很 到 说 要 去 你
会 着 没有 看 好 自己 这 他 她 它 们 那 为 以 能 之 与 及 但
或 被 从 而 吗 吧 啊 呢 嘛 哦 哈 呀 嗯 噢 哇 呵 啦 却 所 如
因为 所以 如果 虽然 但是 只是 不过 而且 然后 还是 或者 还是
这个 那个 什么 怎么 为什么 如何 哪些 这样 那样 这些 那些
非常 比较 相当 更 最 太 很 极 有点 稍微 几乎 已经 还 再 又
就 才 都 只 也 却 便 仍 尚 还 再 又 重新 经常 总是 有时 偶尔
大概 也许 可能 应该 可以 必须 需要 能够 会 要 想 愿意
已经 曾经 刚刚 正在 将要 马上 立刻 顿时 突然 逐渐 渐渐
不 没 别 勿 未 甭 不要 不用 没有 不必 未曾 尚未
来 去 进 出 上 下 回 过 起 开 到 在 往 向 从 对 于 关于 给
被 把 将 让 叫 替 为 为了 因为 对于 关于 除了 按照 根据 经过 通过
年 月 日 时 分 秒 天 周 小时 分钟 秒钟
""".split())


def ensure_output_dir():
    """Create output directory if it doesn't exist."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"[INFO] Output directory ready: {OUTPUT_DIR}/")


def load_and_inspect_data(filepath):
    """
    Load the CSV dataset and display column info.
    """
    print("=" * 60)
    print("STEP 1: Load Data & Identify Columns")
    print("=" * 60)
    df = pd.read_csv(filepath)
    print(f"\nDataset shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print(f"\nColumn names:\n  {', '.join(df.columns.tolist())}")
    print(f"\nFirst 3 rows of 'reviewText':")
    for i, txt in enumerate(df["reviewText"].head(3)):
        print(f"  [{i+1}] {txt[:80]}{'...' if len(str(txt)) > 80 else ''}")
    print(f"\nLanguage distribution (top 5):")
    print(df["language"].value_counts().head(5).to_string())
    return df


def filter_reviews(df):
    """
    Filter to English + Chinese (schinese) reviews only, drop empties.
    """
    print("\n" + "=" * 60)
    print("STEP 2: Filter Chinese & English Reviews")
    print("=" * 60)
    df = df.dropna(subset=["language", "reviewText"])

    # Keep only English and Simplified Chinese
    lang = df["language"].str.strip().str.lower()
    mask = lang.isin(["english", "schinese"])
    df_filtered = df[mask].copy()

    # Remove empty text
    df_filtered = df_filtered[df_filtered["reviewText"].str.strip().astype(bool)]

    print(f"  Total reviews after null-dropping: {len(df)}")
    print(f"  English + Chinese reviews after cleaning: {len(df_filtered)}")
    lang_counts = df_filtered["language"].value_counts()
    for l, c in lang_counts.items():
        print(f"    - {l}: {c}")
    if df_filtered.empty:
        print("  [ERROR] No usable reviews found. Aborting.")
    return df_filtered


def has_chinese(text):
    """Check if text contains Chinese characters."""
    return bool(re.search(r"[\u4e00-\u9fff]", text))


def preprocess_english_text(text):
    """
    Clean an English text string: lower-case, remove non-alpha, collapse spaces.
    """
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def prepare_documents_bilingual(df):
    """
    Preprocess both Chinese and English reviews for topic modeling.

    For English:  lower → strip non-alpha → NLTK tokenize → rm stopwords → lemmatize
    For Chinese:  jieba tokenize → rm stopwords (no lemmatization needed)
    """
    print("\n" + "=" * 60)
    print("STEP 3: Bilingual Text Preprocessing")
    print("=" * 60)

    en_stop = set(stopwords.words("english"))
    lemmatizer = WordNetLemmatizer()

    raw_docs = df["reviewText"].tolist()
    languages = df["language"].str.strip().str.lower().tolist()
    print(f"  Total documents to process: {len(raw_docs)}")

    processed_docs = []
    lang_used = []  # track which language pipeline was used
    doc_lengths = []

    for i, (doc, lang) in enumerate(zip(raw_docs, languages)):
        if has_chinese(doc):
            # ----- Chinese pipeline -----
            tokens = list(jieba.cut(doc))
            tokens = [t.strip() for t in tokens if t.strip()]
            tokens = [
                t for t in tokens
                if len(t) > 1 and t not in _CHINESE_STOPWORDS
            ]
            lang_used.append("zh")
        else:
            # ----- English pipeline -----
            cleaned = preprocess_english_text(doc)
            tokens = word_tokenize(cleaned)
            tokens = [
                lemmatizer.lemmatize(t)
                for t in tokens
                if t not in en_stop and len(t) > 2
            ]
            lang_used.append("en")

        processed_docs.append(" ".join(tokens))
        doc_lengths.append(len(tokens))

    # Stats
    doc_lengths = np.array(doc_lengths)
    n_en = lang_used.count("en")
    n_zh = lang_used.count("zh")
    non_empty_count = np.sum(doc_lengths > 0)
    print(f"  English documents: {n_en}")
    print(f"  Chinese documents: {n_zh}")
    print(f"  Non-empty documents: {non_empty_count}")
    print(f"  Mean tokens per doc: {doc_lengths.mean():.1f}")
    print(f"  Median tokens per doc: {np.median(doc_lengths):.1f}")

    # Remove empty docs
    non_empty_indices = [i for i, d in enumerate(processed_docs) if d.strip()]
    processed_docs = [processed_docs[i] for i in non_empty_indices]
    lang_used = [lang_used[i] for i in non_empty_indices]

    print(f"  Final document count for modeling: {len(processed_docs)}")
    return processed_docs, n_en, n_zh


def run_lda(documents, n_topics, n_top_words):
    """
    Run LDA topic modeling and extract top words per topic.
    """
    print("\n" + "=" * 60)
    print(f"STEP 4: LDA Topic Modeling (n_topics={n_topics})")
    print("=" * 60)

    # Create document-term matrix using CountVectorizer
    # Use unigrams + bigrams for richer features
    vectorizer = CountVectorizer(
        max_df=0.85,  # ignore terms appearing in >85% of docs
        min_df=5,  # ignore terms appearing in <5 docs
        max_features=5000,
        ngram_range=(1, 2),
        stop_words="english",
    )
    dtm = vectorizer.fit_transform(documents)
    vocab = vectorizer.get_feature_names_out()
    print(f"  Vocabulary size: {len(vocab)}")
    print(f"  DTM shape: {dtm.shape}")

    # Train LDA
    lda = LatentDirichletAllocation(
        n_components=n_topics,
        random_state=RANDOM_STATE,
        learning_method="batch",
        max_iter=50,
        n_jobs=-1,
    )
    lda.fit(dtm)
    print(f"  LDA model trained. Log-likelihood: {lda.score(dtm):.2f}")

    # Extract top words per topic
    topic_keywords = {}
    print(f"\n  Top {n_top_words} words per topic:")
    print("-" * 50)
    for topic_idx, topic in enumerate(lda.components_):
        top_indices = topic.argsort()[:-n_top_words - 1:-1]
        top_words = [vocab[i] for i in top_indices]
        topic_keywords[topic_idx] = top_words
        print(f"  Topic {topic_idx + 1}: {', '.join(top_words)}")

    return lda, vectorizer, dtm, topic_keywords


def generate_markdown_report(df, df_filtered, processed_docs, n_en, n_zh,
                             topic_keywords, topic_percentages, output_path):
    """
    Save a Markdown report with full topic modeling results.
    """
    lines = []
    lines.append("# Black Myth: Wukong — LDA Topic Modeling Report")
    lines.append("")
    lines.append("## 1. Data Overview")
    lines.append("")
    lines.append(f"- **Source file**: `{DATA_PATH}`")
    lines.append(f"- **Total rows**: {df.shape[0]}")
    lines.append(f"- **Columns**: {', '.join(df.columns.tolist())}")
    lines.append(f"- **Language distribution (top 5)**:")
    for lang, cnt in df["language"].value_counts().head(5).items():
        lines.append(f"  - {lang}: {cnt}")
    lines.append("")
    lines.append("## 2. Filtered Dataset (English + Chinese)")
    lines.append("")
    lines.append(f"- **Total reviews after filtering**: {len(df_filtered)}")
    lang_counts = df_filtered["language"].value_counts()
    for l, c in lang_counts.items():
        lines.append(f"  - {l}: {c}")
    lines.append("")
    lines.append("## 3. Text Preprocessing Summary")
    lines.append("")
    lines.append(f"- **Total documents processed**: {len(processed_docs)}")
    lines.append(f"- **English documents**: {n_en}")
    lines.append(f"- **Chinese documents**: {n_zh}")

    # Collect doc length stats from processed docs
    doc_lengths = [len(d.split()) for d in processed_docs if d.strip()]
    if doc_lengths:
        lines.append(f"- **Mean tokens per doc**: {np.mean(doc_lengths):.1f}")
        lines.append(f"- **Median tokens per doc**: {np.median(doc_lengths):.1f}")
    lines.append("")
    lines.append("## 4. LDA Configuration")
    lines.append("")
    lines.append(f"- **Number of topics**: `{N_TOPICS}`")
    lines.append(f"- **Top words per topic**: `{N_TOP_WORDS}`")
    lines.append(f"- **Random state**: `{RANDOM_STATE}`")
    lines.append("")
    lines.append("## 5. Topic Keywords (Top 10)")
    lines.append("")
    lines.append("| Topic | Proportion | Top 10 Keywords |")
    lines.append("|-------|-----------|-----------------|")
    topics_sorted = sorted(topic_keywords.keys())
    for t in topics_sorted:
        pct = topic_percentages.get(t, 0)
        keywords = ", ".join(topic_keywords[t])
        lines.append(f"| Topic {t + 1} | {pct:.1f}% | {keywords} |")
    lines.append("")
    lines.append("## 6. Topic Distribution")
    lines.append("")
    lines.append(f"- **Chart file**: `topic_distribution.png`")
    lines.append(f"- The chart is saved in the `{OUTPUT_DIR}/` directory.")
    lines.append("")
    for t in topics_sorted:
        pct = topic_percentages.get(t, 0)
        kw = ", ".join(topic_keywords[t])
        lines.append(f"- **Topic {t + 1}** ({pct:.1f}%): {kw}")
    lines.append("")

    report = "\n".join(lines)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"\n  Markdown report saved to: {output_path}")


def plot_topic_distribution(dtm, lda, output_path):
    """
    Plot a bar chart showing the proportion of documents assigned to each topic.
    """
    print("\n" + "=" * 60)
    print("STEP 5: Topic Distribution Visualization")
    print("=" * 60)

    # Get dominant topic for each document
    topic_probs = lda.transform(dtm)
    dominant_topics = np.argmax(topic_probs, axis=1)
    topic_counts = Counter(dominant_topics)
    total = sum(topic_counts.values())

    # Calculate percentages
    topics = sorted(topic_counts.keys())
    percentages = [topic_counts[t] / total * 100 for t in topics]
    labels = [f"Topic {t + 1}" for t in topics]

    print(f"  Topic distribution (document count, %):")
    for t, pct in zip(topics, percentages):
        print(f"    Topic {t + 1}: {topic_counts[t]:>4} docs ({pct:.1f}%)")

    # Plot
    fig, ax = plt.subplots(figsize=(10, 6))
    colors = plt.cm.tab10(np.linspace(0, 1, len(labels)))
    bars = ax.bar(labels, percentages, color=colors, edgecolor="white")

    # Annotate bars
    for bar, pct in zip(bars, percentages):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            f"{pct:.1f}%",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )

    ax.set_xlabel("Topic", fontsize=12)
    ax.set_ylabel("Percentage of Documents (%)", fontsize=12)
    ax.set_title(
        "Topic Distribution of Black Myth: Wukong Reviews (English + Chinese)",
        fontsize=14,
        fontweight="bold",
    )
    ax.set_ylim(0, max(percentages) * 1.15)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    print(f"\n  Chart saved to: {output_path}")
    plt.close()

    # Return topic_id -> percentage mapping for the report
    topic_percentages = dict(zip(topics, percentages))
    return topic_percentages


def main():
    print("=" * 60)
    print("  Black Myth: Wukong — Topic Modeling (LDA)")
    print("  (Bilingual: English + Chinese)")
    print("=" * 60)

    # Ensure output directory exists
    ensure_output_dir()

    # Step 1: Load & inspect data
    df = load_and_inspect_data(DATA_PATH)

    # Step 2: Filter English + Chinese reviews
    df_filtered = filter_reviews(df)

    if df_filtered.empty:
        return

    # Step 3: Bilingual preprocessing
    processed_docs, n_en, n_zh = prepare_documents_bilingual(df_filtered)

    if len(processed_docs) < N_TOPICS:
        print(
            f"\n[ERROR] Too few documents ({len(processed_docs)}) "
            f"for {N_TOPICS} topics. Aborting."
        )
        return

    # Step 4: Run LDA
    lda, vectorizer, dtm, topic_keywords = run_lda(
        processed_docs, N_TOPICS, N_TOP_WORDS
    )

    # Step 5: Plot and save topic distribution (returns percentages)
    chart_path = os.path.join(OUTPUT_DIR, "topic_distribution.png")
    topic_percentages = plot_topic_distribution(dtm, lda, chart_path)

    # Step 6: Save Markdown report
    report_path = os.path.join(OUTPUT_DIR, "topic_modeling_report.md")
    generate_markdown_report(
        df, df_filtered, processed_docs, n_en, n_zh,
        topic_keywords, topic_percentages, report_path,
    )

    print("\n" + "=" * 60)
    print("  Topic Modeling Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
