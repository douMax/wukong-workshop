import { defineConfig } from "vitepress";

export default defineConfig({
  title: "Workshop",
  description: "AI 辅助科研 Workshop — Steam 评论文本分析",
  lang: "zh-CN",

  head: [
    ["link", { rel: "preconnect", href: "https://fonts.googleapis.com" }],
    [
      "link",
      {
        rel: "preconnect",
        href: "https://fonts.gstatic.com",
        crossorigin: "",
      },
    ],
    [
      "link",
      {
        href: "https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Noto+Sans+SC:wght@400;500;700&display=swap",
        rel: "stylesheet",
      },
    ],
  ],

  themeConfig: {
    nav: [],

    sidebar: [
      {
        text: "开始",
        items: [
          { text: "简介", link: "/" },
          { text: "环境安装", link: "/setup" },
        ],
      },
      {
        text: "演示步骤",
        items: [
          { text: "演示步骤", link: "/demo/" },
        ],
      },
      {
        text: "分析思路与提示词",
        items: [
          { text: "概览", link: "/analysis/" },
          { text: "预分析 EDA", link: "/analysis/eda" },
          { text: "主题分析", link: "/analysis/topic-modeling" },
          { text: "情感分析", link: "/analysis/sentiment-analysis" },
          { text: "共现分析", link: "/analysis/cooccurrence" },
        ],
      },
      {
        text: "其他",
        items: [{ text: "其他资源", link: "/resources" }],
      },
    ],

    outline: {
      label: "本页目录",
      level: [2, 3],
    },

    socialLinks: [
      { icon: "github", link: "https://github.com/douMax/wukong-workshop" },
    ],

    search: {
      provider: "local",
    },

    docFooter: {
      prev: "上一页",
      next: "下一页",
    },

    lastUpdated: {
      text: "最后更新",
    },
  },
});
