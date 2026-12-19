# V10 sources verify

English Summary: Checked all 41 `sourced`/`corrected` rows in `sources/V10-sources.md` against the live page and the current 科学点 in `V10-quaternary.md`. Every quote is on the page. Thirteen 科学点 overstate the quote. No scene_ma is earlier than a date inside its quote. Both hosts are allowlisted.

Scope: status `sourced` or `corrected` only (41 rows). `pending` rows were not checked.

Method: each URL returned HTTP 200. Quote check ignores whitespace and curly-quote differences. A date counts only if it is inside the quote. “scene not earlier” means `scene_ma` is not older than that date.

Allowlist: `humanorigins.si.edu` is Smithsonian NMNH — Human Origins in `references/biology-sites.md`. `openstax.org` is OpenStax Biology 2e in `references/oa-library.md`. No other host appears.

Counts: url ok 41 pass / 0 fail; quote verbatim 41 pass / 0 fail; faithful 28 pass / 13 fail; time ok 41 pass / 0 fail.

| id | url ok | quote verbatim | faithful | time ok | note |
| --- | --- | --- | --- | --- | --- |
| ch347 | yes | yes | yes | yes | 引语无年代。展品 Age: About 2.3 million years 不在引语内，不计入。 |
| ch348 | yes | yes | yes | yes | scene 2.46 晚于引语 2.6 Ma。 |
| ch349 | yes | yes | yes | yes | 「不止一种」弱于 several other；未加强。 |
| ch350 | yes | yes | no | yes | 见失败清单。同句动词是 suggest，不是 show。 |
| ch351 | yes | yes | yes | yes | 2% / 20% 在引语里；「约」比原文弱。引语无年代。 |
| ch355 | yes | yes | yes | yes | 连续石片疤的转写，未加年代。 |
| ch357 | yes | yes | no | yes | scene 1.85 落在引语 about 1.85–1.75 的老端，不算更早。失败在人属/hominin。 |
| ch361 | yes | yes | no | yes | 引语无年代。节题 Beginning 2.6–1.8 Ma 不在引语内；scene 1.72 仍晚于 1.8。 |
| ch364 | yes | yes | no | yes | scene 1.55 晚于引语的 5–7 Ma 与约 2 Ma。失败在去掉 suggests。 |
| ch365 | yes | yes | yes | yes | scene 1.48 晚于引语 about 1.76 Ma。 |
| ch371 | yes | yes | yes | yes | 漏了 home；未加强。引语无年代。 |
| ch378 | yes | yes | yes | yes | scene 0.79 等于引语 790,000 years。 |
| ch390 | yes | yes | yes | yes | 上一句主语是 Neanderthals。引语无数字年代。 |
| ch391 | yes | yes | yes | yes | scene 0.33 落在引语 300–400 ka 内，不早于 400 ka。 |
| ch392 | yes | yes | yes | yes | 页内 it = H. heidelbergensis。引语无年代。 |
| ch395 | yes | yes | no | yes | 引语无年代。展品 Age: Over 104,000 years 不在引语内。 |
| ch396 | yes | yes | yes | yes | 页面原文含 so that for a flake。引语无年代。 |
| ch397 | yes | yes | no | yes | 节题 By 350,000 years ago 不在引语内；scene 0.24 仍晚于 350 ka。 |
| ch399 | yes | yes | no | yes | 引语无年代。 |
| ch400 | yes | yes | yes | yes | scene 0.18 落在引语 past 300 ka 之内，不更早。 |
| ch402 | yes | yes | yes | yes | 科学点漏了 cooking 与 164 ka，弱于引语。scene 0.14 晚于 164 ka。 |
| ch405 | yes | yes | yes | yes | scene 0.08 对齐引语 about 80,000 years ago。 |
| ch407 | yes | yes | yes | yes | scene 0.05 不早于引语 within the past 60,000 years。 |
| ch408 | yes | yes | yes | yes | scene 0.04 不早于引语 By 40,000 years ago。 |
| ch409 | yes | yes | yes | yes | scene 0.030 落在引语 about 30,000–23,000 的老端。 |
| ch410 | yes | yes | yes | yes | 引语无年代。 |
| ch411 | yes | yes | yes | yes | scene 0.020 晚于引语 By 40,000 years ago。漏了 perhaps trading，未加强。 |
| ch412 | yes | yes | yes | yes | 同句主语是 people first came。scene 0.016 不早于 within the past 30,000 years。 |
| ch415 | yes | yes | yes | yes | 引语无年代。上一句 past 12,000 years 不在引语内；scene 0.009 仍晚于它。 |
| ch416 | yes | yes | no | yes | scene 0.0075（7500 年前）晚于引语 as early as 8,000 years ago。 |
| ch418 | yes | yes | no | yes | scene 0.005 晚于引语 around 8,000 years ago。 |
| ch419 | yes | yes | no | yes | 引语无年代。 |
| ch421 | yes | yes | no | yes | 引语无年代。下一句 early nineteenth century 不在引语内。 |
| ch422 | yes | yes | no | yes | 引语无年代。上一句是真菌在环境中抑制细菌，不是这句引语。 |
| ch426 | yes | yes | yes | yes | 引语无年代。 |
| nd-L02-036 | yes | yes | yes | yes | 引语无年代。 |
| nd-L02-038 | yes | yes | yes | yes | 引语无年代。科学点只取菌席中的古菌，未加强。 |
| nd-L03-022 | yes | yes | no | yes | 引语无地质年代。大约 20 种在引语内。 |
| nd-L05-025 | yes | yes | yes | yes | 引语无年代。 |
| nd-L05-026 | yes | yes | yes | yes | 引语无年代。 |
| nd-L05-027 | yes | yes | yes | yes | 漏了 food spoilage，未加强。引语无年代。 |

## Failures

只改科学点。这些行的 scene_ma 不必移动。

1. **ch350** — 同句是 “Dental microwear studies suggest that the diet of H. habilis was flexible…”。科学点把 suggest 写成「显示」，并漏掉 some animal tissues。改为：牙齿微磨损研究提示，能人食性灵活多样，能吃包括叶子、木本植物和一些动物组织在内的较广食物，但并不常规食用或专吃硬食。

2. **ch357** — 引语是 hominins，不是 genus Homo。同页后文才把 1.66 Ma 的东亚人群写成 genus Homo。改为：非洲以外已知最早的人族（hominin）证据来自格鲁吉亚德马尼西，化石年龄约185万至175万年。

3. **ch361** — favored 是偏爱的地点，不是「固定的」。改为：有的早期人类群体开始把各处的工具和食物带到偏爱的休息和进食地点。

4. **ch364** — “Genetic evidence suggests” 被写成「定在」，去掉了提示语气。改为：遗传证据提示，黑猩猩与人的谱系在500万至700万年前分开，黑猩猩与倭黑猩猩的谱系大约在200万年前分开。

5. **ch395** — 引语把鸟类算作快速猎物，把猛犸算作危险大型猎物。科学点用「这类」把两者都说成危险大型猎物。改为：石质或骨质投掷尖端装在矛或标枪上，使人能够捕猎鸟类这类快速猎物，以及猛犸这类危险大型猎物。

6. **ch397** — 引语的动词是 marked，皮肤也是 marked，不是涂抹。改为：祖先用赭石和锰标记器物，也可能标记自己的皮肤。

7. **ch399** — shared habitats 是栖息地重叠，不是「相遇」，地区是欧洲、亚洲和中东。改为：尼安德特人与现代人在欧洲、亚洲和中东共享栖息地。

8. **ch416** — 引语说的是稻田灌溉和毁林等活动可能早在 8000 年前导致二氧化碳和甲烷浓度急剧上升，不是灌溉「可能出现」。改为：稻田灌溉和森林砍伐等农业活动，可能早在8000年前就导致二氧化碳和甲烷浓度急剧上升。

9. **ch418** — “By around 8,000 years ago, humans were using symbols” 是到那时已经在用，不是「大约8000年前开始」。改为：到大约8000年前，人类已经用符号表示词语和概念；真正的文字在其后几千年里发展出来。

10. **ch419** — 引语是人群聚集使疾病得以传播并成为流行病，没有「更快」。改为：人群大量聚集，使疾病得以传播并成为流行病。

11. **ch421** — 引语是这些新技术以化石燃料为动力，尤其是煤。科学点另加了工坊、开始、持续燃烧。改为：这些新技术以化石燃料为动力，尤其是煤。

12. **ch422** — 引语是青霉素和头孢菌素等重要抗生素从真菌中分离出来，没有说霉菌产物被用来压住细菌感染。改为：青霉素和头孢菌素等重要抗生素是从真菌中分离出来的。

13. **nd-L03-022** — 引语是 can tint，科学点写成已经染红。改为：大约20种海生甲藻在夏季数量暴发时，可以把海水染成浑红色，这种现象称为赤潮。
