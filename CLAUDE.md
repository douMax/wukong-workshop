# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Workshop project for AI-assisted research on Black Myth: Wukong Steam reviews. It has two main parts:

1. **Python analysis scripts** — text mining (LDA topic modeling, sentiment analysis, co-occurrence analysis) on Steam review data using scikit-learn, gensim, jieba, VADER, networkx
2. **VitePress documentation site** — Chinese-language workshop guide deployed to Netlify

## Commands

### Documentation site (VitePress)
```bash
npm run docs:dev       # Local dev server
npm run docs:build     # Production build (output: docs/.vitepress/dist/)
npm run docs:preview   # Preview production build
```

### Python analysis
```bash
pip install pandas numpy matplotlib nltk scikit-learn gensim vaderSentiment networkx jieba
python topic_modeling.py   # Main bilingual LDA topic modeling script
```

## Architecture

- `docs/` — VitePress site (Chinese). Config at `docs/.vitepress/config.ts`. Custom theme in `docs/.vitepress/theme/`.
- `prompts/` — Markdown prompt templates for driving AI coding assistants (Cline/DeepSeek) to generate analysis scripts
- `topic_modeling.py` — Standalone bilingual (EN+ZH) LDA pipeline: load CSV → filter languages → preprocess (NLTK for English, jieba for Chinese) → LDA → chart + markdown report. Output goes to `output_topic/`.
- `web/` — Static HTML pages (setup guide, analysis method cards)
- `data/` — CSV review datasets (gitignored)
- `netlify.toml` — Deploys the VitePress build

## Key Details

- The project language is primarily Chinese (zh-CN); docs, prompts, and UI are in Chinese
- Data files (CSV) are gitignored — scripts expect `data/black_myth_wukong_reviews.csv`
- Python scripts output to `output_eda/` and `output_topic/` directories
- Node 18 is required for the VitePress build (set in netlify.toml)
