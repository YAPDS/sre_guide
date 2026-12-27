# SRE Guide

Hugo 直接读取 `website/content/` 中的书稿。各语言的目录、章节与书籍元数据均在这里维护。配套插图位于书籍的 `assets/` 或 `static/media/`。

## 本地使用

在 `website/` 下运行。需要 Hugo 0.144.2、Python 3.9 或更高版本以及 GNU Make。Hugo 可安装到 PATH 或放在 `.build/hugo`。当前工作区已放置 Linux ARM64 版 Hugo。源码压缩包不含平台相关的二进制文件。

```sh
make serve
make build
make check
```

- `make serve` 启动 [英文站](http://127.0.0.1:1313/) 和 [中文站](http://127.0.0.1:1313/zh/)，并监视书稿、模板和静态资源的修改。
- `make build` 生成 `public/`。部署到子路径时使用 `make build FLAGS="--baseURL https://example.org/library/"`。
- `make check` 构建并校验文件、站内锚点、语言链接、公式数量和搜索索引，另用两本临时测试书验证分目录部署和部分译文。

## GitHub Pages 发布

在 GitHub 仓库的 **Settings → Pages → Build and deployment** 中，将 **Source** 设为 **GitHub Actions**。推送到 `master` 或 `main` 后，工作流会使用 Pages 配置的站点地址构建 Hugo，并发布 `public/`。

## 书籍与 URL

英文主页为 `/`，第二版主页为 `/sre-2e/`，中文版本使用 `/zh/sre-2e/`。首页卡片按书籍 `_index.md` 的 `weight` 排序。正文章节的 URL 默认使用小写文件名，也可通过 `slug` 指定。同一章的中英文页面使用相同的 `translationKey`，以便在当前章节切换语言。按 `/` 打开全文搜索。

添加书籍时，在 `content/en/<书籍ID>/` 或 `content/zh/<书籍ID>/` 下创建 `_index.md` 和章节 Markdown。可以参照第二版的 JSON front matter，用 `groups` 定义目录和顺序、`start` 指定起读页、`detail` 指定详细目录、`cover` 指定封面。章节用 `heading`、`previous` 和 `following` 设置正文标题和翻页链接。书内链接可使用相对 Markdown 文件名并带锚点。修改完成后运行 `make check`。

## 逐章翻译

直接编辑 `content/zh/sre-2e/` 下的中文 Markdown。通过 front matter 的 `title` 更新目录名称，通过 `heading` 更新正文标题。正文用 `<!-- English original ... -->` 注释保留对应的英文原文，可在 Markdown 编辑器中对照校订。

`translations/` 保留术语表和历史译稿。当前简体中文术语表位于 `translations/glossary/sre-2e-glossary.md`。

## 内容与资源

Goldmark 保留原稿内的 HTML 锚点，书稿应来自可信来源。行内数学使用单美元符号，块级公式使用双美元符号，构建时由 Hugo 转为 HTML 和 MathML。字体、样式和插图本地加载，无需 CDN。字体及 KaTeX 许可文件见 `static/`。本站默认只在本机预览，公开发布书籍前请确认相应授权。

## Google SRE 第一版

[原书目录](https://sre.google/sre-book/table-of-contents/)中的 48 个条目对应 `content/en/sre/` 下的 48 篇英文 Markdown。访问 `/sre/` 阅读，`/sre/table-of-contents/` 为另行生成的详细目录。每篇的 slug 决定网址，previous、following 和分组使用小写文件名去掉扩展名。

`assets/` 保存封面与 69 张原图，其中 5 个公式在 Markdown 中用 LaTeX 表示。`.source/` 保留官方目录、各页原始 HTML 和目录清单，仅供核对，未发布到 Hugo 站点。原始 HTML 使用原站资源路径。第 1 章的生产会议链接和第 17 章的脚注 98、100 在 Markdown 中已修复。

第一版由 Google, Inc. 版权所有，O’Reilly Media, Inc. 出版，原站标明 [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)。目前仅收录英文。
