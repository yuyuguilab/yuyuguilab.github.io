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
| `/papers/`、`/zh/papers/` | 论文落地页（见[论文落地页](#论文落地页)） |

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
├── source/papers/        # 论文落地页（中文构建：每篇 index.md + paper_zh.pdf）
├── source-en/papers/     # 论文落地页（英文构建：每篇 index.md + paper.pdf）
├── source/images/        # 站点级图片（中文构建用）
├── source-en/images/     # 站点级图片（英文构建用，文件名互为镜像）
├── tools/build.js        # 双语构建脚本（英文根站 + 中文 /zh/ + sitemap）
├── tools/gen_papers.py   # 从各论文仓的 GitHub release 生成 /papers/ 落地页
├── tools/check_papers.py # 按谷歌学术收录指南校验落地页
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

## 论文落地页

`/papers/<repo>/`（英文）与 `/zh/papers/<repo>/`（中文）是预印本落地页——题名、作者、可见摘要、同目录的全文 PDF、概念 DOI 与 BibTeX 块，并带 Highwire `citation_*` 元标记，供谷歌学术逐篇收录。索引页在 `/papers/` 与 `/zh/papers/`，已挂顶部导航。

页面是**生成的，不是手写的**：`tools/gen_papers.py` 读取每个论文仓最新已发布 GitHub release（题名/摘要取 LaTeX 源，BibTeX＋概念 DOI 取 README，ORCID/许可/关键词取 `.zenodo.json`），并把 PDF 复制到页面同目录。**本地工作树从不参与**，未发布的改动不会漏到站上。`tools/check_papers.py` 按谷歌学术收录指南逐页校验（必需 meta 标记、同目录可检索 PDF ≤5MB、可见摘要、内链、sitemap），`--online` 查外链，`--live` 做发布后核验。

论文发新版后刷新页面即可。可见文字刻意保持静态——没有版本号与更新时间，只有首发日期——所以新版发布实际只是换 PDF：

```bash
python3 tools/gen_papers.py && node tools/build.js && python3 tools/check_papers.py --online
```

## 本地预览

```bash
npm install
node tools/build.js                    # 构建双语站点到 public/
python3 -m http.server -d public 8000  # 访问 http://localhost:8000
```

`build.js` 将英文站生成到 `public/`、中文站生成到 `public/zh/`，注入语言切换目标，并写出 `sitemap.xml` + `robots.txt`。

## 部署

推送到 `main` 分支即触发 GitHub Actions 工作流，自动构建并部署到 GitHub Pages。
