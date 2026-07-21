# Legal Open Library — 合法开放书库索引

> **English Summary:** Catalog of public-domain / Creative Commons books for EVO science grounding. Only legally downloadable titles. Paid textbooks (e.g. Freeman & Herron commercial PDF) are listed as **buy/link-only**, never mirrored.
> 策略：本地优先公版与 OA；商业教材只记入口。

## 下载政策（已确认）

| 允许 | 禁止 |
|------|------|
| Public Domain（美国公版） | 未授权商业 PDF |
| CC BY / CC BY-NC-SA 等开放许可教材 | 盗版镜像 |
| 作者/出版社明确免费发布 | 付费电子书破解 |

## 已下载 / 本地下载状态

| 文件 | 许可 | 状态 | 用途 |
|------|------|------|------|
| `oa-books/darwin-origin-of-species-1st-1859.txt` | Public Domain (Gutenberg #1228) | **本地已存** (~971 KB，含 END 标记) | 选择论原典 |
| `oa-books/darwin-origin-of-species-6th.txt` | Public Domain (Gutenberg #2009) | **本地已存** (~1.3 MB，含 END 标记) | 定稿版 |
| `oa-books/darwin-voyage-of-beagle.txt` | Public Domain (Gutenberg #944) | **本地已存** (~1.2 MB，含 END 标记) | 田野观察叙事 |
| `oa-books/darwin-descent-of-man.txt` | Public Domain (Gutenberg #2300) | 下载中/易断流 — 跑 [`fetch-oa-books.sh`](fetch-oa-books.sh) | 人类卷 / 性选择 |
| `oa-books/openstax-biology-2e.pdf` | CC BY-NC-SA | **待浏览器下载**（CDN 对脚本常 403） | 进化单元教材底座 |
| 本地已有 `进化分析 第二版 .pdf` | **商业版权** | **仅本地已有副本；不传播、不镜像** | F&H 体系对照 |

### 一键拉取公版（推荐你本机终端执行）

```bash
cd projects/evolution-novel
bash references/fetch-oa-books.sh
# 然后浏览器打开：
# https://openstax.org/details/books/biology-2e  → Download PDF
# 保存为 references/oa-books/openstax-biology-2e.pdf
```

## 官方 OA 教材（请本机从官网拉取 PDF）

OpenStax CDN 对部分自动化请求返回 403；**请在浏览器打开下载**（合法、推荐）：

| 书名 | 许可 | 官网 | 对本项目的用处 |
|------|------|------|----------------|
| OpenStax *Biology 2e* | CC BY-NC-SA 4.0 | https://openstax.org/details/books/biology-2e | Unit 4 Evolutionary Processes；新手村+分支科学底座 |
| OpenStax *Concepts of Biology* | CC BY 4.0 | https://openstax.org/details/books/concepts-biology | 更短科普向 |
| OpenStax *Biology* (1e) | CC BY 4.0 | https://openstax.org/details/books/biology | 备用 |

下载后放到 `references/oa-books/`，文件名建议：

- `openstax-biology-2e.pdf`
- `openstax-concepts-of-biology.pdf`

并在本表「状态」列改为 `本地已存`。

## 公版经典（Project Gutenberg — 可脚本下载）

| 作品 | PG | URL | 用途 |
|------|-----|-----|------|
| Darwin, *On the Origin of Species* (1st 1859) | 1228 | https://www.gutenberg.org/ebooks/1228 | 选择论原典 |
| Darwin, *Origin* (6th) | 2009 | https://www.gutenberg.org/ebooks/2009 | 定稿版 |
| Darwin, *The Voyage of the Beagle* | 944 | https://www.gutenberg.org/ebooks/944 | 田野观察叙事 |
| Darwin, *The Descent of Man* | 2300 | https://www.gutenberg.org/ebooks/2300 | 人类卷 / 性选择 |
| Wallace, *The Malay Archipelago* | 2530 | https://www.gutenberg.org/ebooks/2530 | 生物地理、独立发现选择 |

## 开放网络书库（在线读，不强制下载）

| 资源 | URL | 质量 | 用途 |
|------|-----|------|------|
| NCBI Bookshelf | https://www.ncbi.nlm.nih.gov/books/ | S | 权威医学/进化章节 |
| LibreTexts Biology | https://bio.libretexts.org/ | A | 模块化教材 |
| Open Textbook Library | https://open.umn.edu/opentextbooks/ | A | 发现更多 OA |

## 归因模板（OpenStax）

```
OpenStax Biology 2e. Access for free at https://openstax.org/books/biology-2e/pages/1-introduction
Licensed under CC BY-NC-SA 4.0.
```

## 与网状选线的关系

- **新手村（分子）**：优先 OpenStax Biology 2e 细胞/代谢 + Understanding Evolution（见 `biology-sites.md`）
- **分支科学**：物种形成 / 系统树 → OpenStax Unit 4 + F&H Ch.4/16（本地商业 PDF 只对照）
- **开放世界事件节点**（GOE、大灭绝）：章末注释优先挂 OA 章节 URL，其次 DOI
