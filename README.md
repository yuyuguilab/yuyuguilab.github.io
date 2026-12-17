# YYG Strategy Lab · 余玉桂战略研究室

**English** | [简体中文](README.zh-CN.md)

The bilingual research blog of YYG Strategy Lab (余玉桂战略研究室) — cross-disciplinary notes on astronomy, geography, politics, philosophy, economy, international affairs, and technology, with a focus on AI and the human-referential fitting theory of AGI.

Every post is published in two languages with symmetric URLs. The site runs on **Hexo 8** with a custom minimal `academic` theme (light cards + frosted glass + dark mode) and deploys automatically via GitHub Actions.

- Live site: <https://yuyuguilab.github.io/>
- Chinese site: <https://yuyuguilab.github.io/zh/>

## Site Layout

| Path | Content |
|------|---------|
| `/` | English site (default, full homepage at the root — SEO-friendly) |
| `/zh/` | Chinese site |
| `/papers/`, `/zh/papers/` | Landing pages for the nine preprints (see [Paper Landing Pages](#paper-landing-pages)) |

The root path serves the full English homepage directly (no redirect interstitial). Chinese browsers are silently guided to `/zh/` via hreflang plus a tiny inline script that does not block rendering. Each page's top navigation has a language switch that toggles between `/...` and `/zh/...` at the same path. A sitemap with hreflang pairs and `robots.txt` are generated at build time.

## Repository Structure

```
├── _config.yml           # Main Hexo config (English site, root path /)
├── _config.zh.yml        # Chinese site override: root=/zh/ + source dir
├── themes/academic/      # academic theme (minimal academic style)
│   ├── layout/*.njk      # Nunjucks templates (home/post/page/category/archive)
│   ├── source/css        # Styles (light cards + frosted glass + dark mode)
│   ├── source/images     # Theme-level assets (logo, shared by both languages)
│   └── languages/        # Chinese/English UI strings
├── source/_posts/        # Chinese posts
├── source-en/_posts/     # English posts (one-to-one with Chinese)
├── source/papers/        # Paper landing pages (Chinese build: index.md + paper_zh.pdf per paper)
├── source-en/papers/     # Paper landing pages (English build: index.md + paper.pdf per paper)
├── source/images/        # Site-level images (Chinese build)
├── source-en/images/     # Site-level images (English build, mirrored filenames)
├── tools/build.js        # Bilingual build script (EN root site + ZH /zh/ + sitemap)
├── tools/gen_papers.py   # Generates the /papers/ landing pages from the paper repos' GitHub releases
├── tools/check_papers.py # Checks the landing pages against Google Scholar's inclusion guidelines
└── .github/workflows/    # GitHub Actions deployment
```

Note the naming: `source/` builds the **Chinese** site and `source-en/` the **English** one — the opposite of what the directory names might suggest.

## Writing a Post

Create two files with the same filename, one per language:

```markdown
<!-- source/_posts/<slug>.md (Chinese) -->
---
title: 文章标题
date: 2026-07-01
categories: [商业]
tags: [标签1, 标签2]
---

正文……

<!-- source-en/_posts/<slug>.md (English) -->
---
title: Article Title
date: 2026-07-01
categories: [商业]
tags: [tag1, tag2]
---

Body in English...
```

**Categories stay in Chinese in both files** (e.g. `[商业]`): `_config.yml`'s `category_map` translates them into URL slugs, keeping the two languages fully symmetric (`/business/x/` ↔ `/zh/business/x/`).

The category system has 11 topics: Business · Economy · Politics · International · Nations · Philosophy · Astronomy · Geography · Technology · Personal · Miscellany.

**Images** used by a post (social preview cards, figures) go into both `source/images/` and `source-en/images/` under the same filename, so either build can resolve `/images/...`.

## Paper Landing Pages

`/papers/<repo>/` (English) and `/zh/papers/<repo>/` (Chinese) are landing pages for the preprints — title, author, visible abstract, a same-directory full-text PDF, the concept DOI and a BibTeX block — with Highwire `citation_*` meta tags so Google Scholar can index each paper. The index lives at `/papers/` and `/zh/papers/`, linked from the top navigation.

The pages are **generated, not handwritten**: `tools/gen_papers.py` reads the latest published GitHub release of each paper repository (title/abstract from the LaTeX sources, BibTeX + concept DOI from the README, ORCID/licence/keywords from `.zenodo.json`) and copies the PDFs next to the pages. The local working tree is never consulted, so unpublished changes cannot leak onto the site. `tools/check_papers.py` verifies every page against Google Scholar's inclusion guidelines (required meta tags, same-directory searchable PDF ≤ 5 MB, visible abstract, internal links, sitemap), with `--online` for external links and `--live` for post-deploy checks.

After publishing a new paper version, refresh the pages. The visible text is intentionally static — no version numbers or update times, only the first-publication date — so a new release really only swaps the PDF:

```bash
python3 tools/gen_papers.py && node tools/build.js && python3 tools/check_papers.py --online
```

## Local Preview

```bash
npm install
node tools/build.js                    # Build the bilingual site into public/
python3 -m http.server -d public 8000  # Open http://localhost:8000
```

`build.js` generates the English site into `public/`, the Chinese site into `public/zh/`, injects the language-switch targets, and writes `sitemap.xml` + `robots.txt`.

## Deployment

Pushing to `main` triggers a GitHub Actions workflow that builds the site and deploys it to GitHub Pages.
