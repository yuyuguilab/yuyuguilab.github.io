# 余玉桂战略研究室 · YYG Strategy Lab

[English](README.md) | **简体中文**

余玉桂战略研究室（YYG Strategy Lab）的双语研究博客——天文、地理、政治、哲学、经济、国际与技术领域的跨学科笔记，侧重 AI 与 AGI 人本拟合论。

每篇文章均以中英双语发布、URL 完全对称。站点基于 **Hexo 8** 与自写的极简 `academic` 主题（浅色卡片 + 毛玻璃 + 深色模式），经 GitHub Actions 自动部署。

- 线上站点：<https://yuyuguilab.github.io/>
- 中文站点：<https://yuyuguilab.github.io/zh/>

## 站点布局

| 路径 | 内容 |
|------|------|
| `/` | 英文站（默认主站，根路径直接是完整首页，SEO 友好） |
| `/zh/` | 中文站 |

根路径直接是完整英文首页（无过渡跳转页）；中文浏览器通过 hreflang + 极小内联脚本静默引导至 `/zh/`，不阻塞渲染。每页顶部导航有语言切换按钮，在 `/...` ↔ `/zh/...` 同路径间切换。构建时同时生成带 hreflang 配对的 `sitemap.xml` 与 `robots.txt`。

## 仓库结构

```
├── _config.yml           # Hexo 主配置（英文站，根路径 /）
├── _config.zh.yml        # 中文站覆盖：root=/zh/ + source 目录
├── themes/academic/      # academic 主题（极简学术风格）
│   ├── layout/*.njk      # Nunjucks 模板（首页/文章/独立页/分类/归档）
│   ├── source/css        # 样式（浅色卡片 + 毛玻璃 + 深色模式）
│   ├── source/images     # 主题级资产（logo，双语共用）
│   └── languages/        # 中英文界面文案
├── source/_posts/        # 中文文章
├── source-en/_posts/     # 英文文章（与中文一一对应）
├── source/images/        # 站点级图片（中文构建用）
├── source-en/images/     # 站点级图片（英文构建用，文件名互为镜像）
├── tools/build.js        # 双语构建脚本（英文根站 + 中文 /zh/ + sitemap）
└── .github/workflows/    # GitHub Actions 部署
```

注意命名：`source/` 构建的是**中文**站，`source-en/` 构建的是**英文**站——与目录名的直觉相反。

## 写作新文章

中英各建一个同名文件：

```markdown
<!-- source/_posts/<slug>.md（中文） -->
---
title: 文章标题
date: 2026-07-01
categories: [商业]
tags: [标签1, 标签2]
---

正文……

<!-- source-en/_posts/<slug>.md（英文） -->
---
title: Article Title
date: 2026-07-01
categories: [商业]
tags: [tag1, tag2]
---

Body in English...
```

**两个文件的 `categories` 都写中文分类名**（如 `[商业]`）：`_config.yml` 的 `category_map` 会映射成 URL slug，保证中英 URL 完全对称（`/business/x/` ↔ `/zh/business/x/`）。

分类体系共 11 类：商业 · 经济 · 政治 · 国际 · 国家 · 哲学 · 天文 · 地理 · 技术 · 个人 · 杂谈。

**图片**（社交预览卡、正文图）须同时放入 `source/images/` 与 `source-en/images/` 且文件名一致，两个构建都能解析 `/images/...`。

## 本地预览

```bash
npm install
node tools/build.js                    # 构建双语站点到 public/
python3 -m http.server -d public 8000  # 访问 http://localhost:8000
```

`build.js` 将英文站生成到 `public/`、中文站生成到 `public/zh/`，注入语言切换目标，并写出 `sitemap.xml` + `robots.txt`。

## 部署

推送到 `main` 分支即触发 GitHub Actions 工作流，自动构建并部署到 GitHub Pages。
