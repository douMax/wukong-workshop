# Black Myth: Wukong — LDA Topic Modeling Report

## 1. Data Overview

- **Source file**: `data/black_myth_wukong_reviews.csv`
- **Total rows**: 8000
- **Columns**: id, platform, author, authorProfileUrl, reviewText, rating, helpfulCount, reviewDate, language, metadata_commentCount, metadata_earlyAccess, metadata_playtimeAtReview, metadata_playtimeForever, metadata_receivedForFree, metadata_steamId, metadata_steamPurchase, metadata_votedUp, metadata_votesFunny, metadata_votesUp, metadata_weightedVoteScore
- **Language distribution (top 5)**:
  - schinese: 4273
  - english: 1723
  - russian: 601
  - brazilian: 383
  - spanish: 196

## 2. Filtered Dataset (English + Chinese)

- **Total reviews after filtering**: 5973
  - schinese: 4257
  - english: 1716

## 3. Text Preprocessing Summary

- **Total documents processed**: 5242
- **English documents**: 2265
- **Chinese documents**: 3708
- **Mean tokens per doc**: 14.5
- **Median tokens per doc**: 3.0

## 4. LDA Configuration

- **Number of topics**: `8`
- **Top words per topic**: `10`
- **Random state**: `42`

## 5. Topic Keywords (Top 10)

| Topic | Proportion | Top 10 Keywords |
|-------|-----------|-----------------|
| Topic 1 | 14.2% | monkey, best, game, 爱玩, 好玩 爱玩, best game, played, 喜欢, 垃圾, game played |
| Topic 2 | 10.6% | 游戏, 不错, 国产, 支持, 期待, 国产 游戏, 希望, 钟馗, 值得, 音乐 |
| Topic 3 | 8.1% | 3a, 国产, 中国, 游戏, 大作, 文化, 国产 3a, 第一款, 3a 大作, 优秀 |
| Topic 4 | 7.5% | 大圣, 多言, 无需, 无需 多言, 神话, monke, 我们, 故事, 推荐, 神作 |
| Topic 5 | 12.9% | game, like, feel, bos, combat, boss, time, wukong, fight, story |
| Topic 6 | 14.8% | 好玩, 就是, 第一个, 大学生, 第一个 大学生, 好玩 就是, 好玩 好玩, 村里, 村里 第一个, 游戏 好玩 |
| Topic 7 | 13.9% | game, good, great, amazing, fun, graphic, good game, like, great game, story |
| Topic 8 | 17.9% | 游戏, boss, 就是, 剧情, 地图, 战斗, 设计, 体验, 感觉, 玩家 |

## 6. Topic Distribution

- **Chart file**: `topic_distribution.png`
- The chart is saved in the `output_topic/` directory.

- **Topic 1** (14.2%): monkey, best, game, 爱玩, 好玩 爱玩, best game, played, 喜欢, 垃圾, game played
- **Topic 2** (10.6%): 游戏, 不错, 国产, 支持, 期待, 国产 游戏, 希望, 钟馗, 值得, 音乐
- **Topic 3** (8.1%): 3a, 国产, 中国, 游戏, 大作, 文化, 国产 3a, 第一款, 3a 大作, 优秀
- **Topic 4** (7.5%): 大圣, 多言, 无需, 无需 多言, 神话, monke, 我们, 故事, 推荐, 神作
- **Topic 5** (12.9%): game, like, feel, bos, combat, boss, time, wukong, fight, story
- **Topic 6** (14.8%): 好玩, 就是, 第一个, 大学生, 第一个 大学生, 好玩 就是, 好玩 好玩, 村里, 村里 第一个, 游戏 好玩
- **Topic 7** (13.9%): game, good, great, amazing, fun, graphic, good game, like, great game, story
- **Topic 8** (17.9%): 游戏, boss, 就是, 剧情, 地图, 战斗, 设计, 体验, 感觉, 玩家
