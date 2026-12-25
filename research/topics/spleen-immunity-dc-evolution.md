[返回仓库首页](../../README.md) · [七级分类总索引](../../species/README.md) · [打开互动生命树 ↗](https://xuzhen-li.github.io/natures-experiments/)

# 脾脏、适应性免疫与树突状细胞：从天然实验到人类临床

> 专题执笔：Worker 4 · 核验日期 2026-12-23；海马 `tlx1` 单位点无脾专题增补：Worker 2B · 2026-12-25  
> 全部 DOI、PMID、基因符号、组装号、统计数字与图片 URL 均取自本轮已核验真源包。未闭合项标 `[待确认]`，开放设想标 `[推测]`。  
> 真源：`.cursor/plans/spleen-dc-notes/01-spleen-origin-and-ica.md`、`02-adaptive-immunity-knockouts-and-redpulp.md`、`03-dc-fdc-xl-evolution-and-human-translation.md`、`04-verified-wikimedia-media.md`；海马增补另核 `.cursor/plans/seahorse-notes/01-seahorse-tlx1-sources.md`、`02-verified-media.md`。

人类脾脏同时承担三件事：过滤血液、组织适应性免疫、储存可动员的红细胞。出生时没有脾脏的婴儿、切脾后的成人、疫苗需要长期记忆的健康人，以及深潜缺氧或器官移植中的患者，都直接碰到这三件事里的某一件。自然界已经把这些模块拆开做过实验：文昌鱼没有真正脾脏，却留下人类 `RAG1/2` 的转座子前体；海七鳃鳗用肠道盲道和 `VLR` 平行做出 B 样与 T 样分工；软骨鱼第一次出现独立脾脏白髓；热带爪蟾把 `RPSA` 无脾表型搬进活体胚胎；线纹海马带着 `tlx1` 同源框单位点替换，斑马鱼同源敲入 `tlx1A208T` / `G622A` 后所检个体全数无脾；大西洋鳕和棘刺光角鮟鱇分别丢掉 `MHC II/CD4` 与整套 `RAG` 介导适应性免疫；韦德尔氏海豹和人类巴瑶族则把红髓储血推到生理与遗传两端。把这些天然实验读清楚，可以直接推进孤立性先天无脾症、疫苗长效记忆、`RAG` 相关免疫缺陷、移植耐受、缺氧储血，以及脾脏树突状细胞（DC）与滤泡树突状细胞（FDC）的三线临床转化。

本专题深度解读核心 9 个代表物种，并增补海马 `tlx1` 单位点无脾专题（第三节 `3.6`），文末「阅读路径」附 7 个免疫延伸科档案直链（紫海胆、蒲氏盲鳗、斑马鱼、原鸡、埃及果蝠、羊驼、线纹海马）。文内「阅读站内七级档案」指向仓库相对路径，「在互动生命树中定位」指向线上抽屉。

---

## 一、人类临床与基础医学问题地图

| 人类关键难题 | 临床或基础医学要点（已核） | 自然实验物种 | 核心基因 / 结构 | 当前证据边界 |
|---|---|---|---|---|
| 孤立性先天无脾症（ICA） | ICA 患者出生时无脾、无其他发育缺陷，易发生危及生命的细菌感染。`RPSA` 单倍剂量不足是已核主因之一；翻译区与非翻译区突变可呈不完全外显。 | 热带爪蟾 *Xenopus tropicalis*；线纹海马 *Hippocampus erectus*（`tlx1` 单点变异；斑马鱼同源敲入 `tlx1A208T` / `G622A` 致全数无脾）；斑马鱼 *Danio rerio*（`tlx1` 敲除）；人类 *Homo sapiens* | `RPSA`；脾原基 `nkx2-5`、`bapx1`、`pod1`；人类另核到 `NKX2-5`、`NKX2-3`、`SF-1`–`TLX1`；海马 / 海龙 `tlx1` 同源框 Ala→Thr，功能编号按斑马鱼 `tlx1A208T` | 人类 ICA 以 `TLX1` 编码突变为主因的英文摘要证据 `[待确认]`。三重对比：爪蟾 `RPSA` 敲低、斑马鱼 `tlx1` 敲除、海马 `tlx1` 单位点（斑马鱼敲入复现全数无脾）。敲入实验在斑马鱼完成，不是海马活体敲入。海马自身 Tlx1 残基编号 `[待确认]`。 |
| 人类生发中心与疫苗长效记忆 | 哺乳动物 GC 亮区由 FDC 网络滞留未加工抗原；FDC 是高亲和力抗体与 B 细胞记忆所必需。 | 护士鲨 *Ginglymostoma cirratum*；非洲爪蟾 *Xenopus laevis*（姊妹种）；人类脾脏 | 护士鲨滤泡：`CXCR5`、`AID`、`Ki67`、`CXCR4`；哺乳动物 FDC：`CXCL13`、`CR1/CR2`、`FcγR` | 护士鲨有 GC 样滤泡与完整抗原呈递，初次免疫后 `>8` 年仍可回忆；真正基质 FDC 迄今仅见于鸟类与哺乳动物。爪蟾 `XL` 细胞抗原约第 30 天消失，尚非长期库。 |
| `RAG1/2` 重排失控与免疫缺陷 / 淋巴瘤 | 有颌类用 `RAG` 完成抗原受体基因的体细胞多样化；这条机器的起源可追溯到头索动物转座子。 | 佛罗里达文昌鱼 *Branchiostoma floridae*；棘刺光角鮟鱇 *Photocorynus spiniceps* | `ProtoRAG`、`RAG1`、`RAG2`、`Artemis`；鮟鱇 `rag1`/`rag2` 假基因化，并丢失 `aicda` | `ProtoRAG` 2016/2019 功能实验主材料是同属 *B. belcheri*。人类 `RAG` 缺陷与淋巴瘤的临床队列本轮真源未单列 `[待确认]`。 |
| CD4⁺ / MHC-II 缺陷与器官移植免疫耐受 | 经典辅助 T 细胞轴依赖 MHC-II、CD4 与不变链。软骨鱼可缺少经典 CD4 模块但仍有多态 MHC-II；鳕鱼把 MHC-II、CD4、Ii 一起丢掉；性寄生鮟鱇进一步拆掉 RAG 与 MHC 呈递。 | 澳洲象鲨 *Callorhinchus milii*；大西洋鳕 *Gadus morhua*；棘刺光角鮟鱇 | 象鲨：缺经典 `CD4` 及多数相关辅助模块，仍有多态 MHC-II。鳕鱼：丢失 MHC-II、CD4、invariant chain（`Ii`）。鮟鱇：`mhc1u`/`mhc2a` 检测不到，仍有 `mhc1z` | 鳕鱼 `Ii` 与基因符号 `CD74` 的对应关系 `[待确认]`。鮟鱇雄鱼与雌鱼血管完全共用循环的组织学逐字证据 `[待确认]`。移植耐受的直接临床外推 `[推测]`。 |
| 红髓贮血与缺氧医学 | 深潜哺乳动物把大量红细胞扣在脾脏，潜水或肾上腺素后释放。人类巴瑶族巨脾连到 `PDE10A`。 | 韦德尔氏海豹 *Leptonychotes weddellii*；对照北象海豹；人类巴瑶族 | 脾脏相对体重 `0.89%`；安静扣押约 `20.1` 升红细胞；巴瑶族 `PDE10A` | 「无 EPO 依赖红系前体增殖」本轮摘要引句未写出 `[待确认]`。Qvist 1986 动脉血红蛋白 `15.1`→`22.4 g/100 ml` `[待确认]`。 |
| 脾脏 DC / FDC 三线医学难题 | 线 1：cDC1 交叉呈递与肿瘤免疫 / 疫苗。线 2：脾脏清除血源荚膜菌，无脾或切脾后爆发性败血症（OPSI / ICA）。线 3：FDC 长期滞留抗原，服务疫苗记忆，也牵动自身免疫与 HIV 病毒库。 | 护士鲨髓系 APC；非洲爪蟾 `XL` 细胞；人类与小鼠脾脏；大西洋鳕 DC 样簇 | cDC1：`BATF3`/`IRF8`/`XCR1`/`CLEC9A`。cDC2：`IRF4`/`SIRPA`/`CD1c`。pDC：`TCF4`/`TLR7/9`/`IRF7`。FDC：PDGFRβ⁺ 血管周前体、`LTα1β2–LTβR`、`TNF`、`CXCL13`/`CR1/2`/`FcγR` | 人脾没有小鼠式连续边缘区，存在滤泡周区与鞘毛细血管（Steiniger 2015）。健康人脾 cDC1/cDC2/FDC 空间图谱 `[待确认]`。 |

---

## 二、两张架构图

### 图 1 · 脾脏与适应性免疫的演化阶梯

```mermaid
flowchart TB
  A["佛罗里达文昌鱼 Branchiostoma floridae<br/>无真正脾脏 · 无 MHC-II / 淋巴细胞<br/>基因组保留 ProtoRAG · 功能实验主材料多为 B. belcheri"]
  B["海七鳃鳗 Petromyzon marinus<br/>无真正脾脏 · 肠道盲道 typhlosole 前脾造血<br/>鳃尖类胸腺 thymoid · VLRA / VLRB / VLRC"]
  C["软骨鱼三杰<br/>护士鲨：首个真脾脏白髓 + MHC-II+ DC 网络 + GC 样滤泡<br/>小斑猫鲨：脾脏约 4 个月出现 · 31 条染色体基因组<br/>澳洲象鲨：缺经典 CD4 模块 · 仍有多态 MHC-II"]
  D["热带爪蟾 Xenopus tropicalis<br/>RPSA 敲低复现无脾 · 人类 ICA 活体模型<br/>姊妹种非洲爪蟾：XL 细胞一身二任 cDC 与 FDC 样功能"]
  D2["线纹海马 Hippocampus erectus<br/>tlx1 同源框单位点 Ala→Thr · 解剖无明确脾脏<br/>斑马鱼敲入 tlx1A208T / G622A 与 tlx1 敲除同样全数无脾"]
  E["天然免疫敲除<br/>大西洋鳕：丢失 MHC-II / CD4 / Ii · MHC-I 进入内体<br/>棘刺光角鮟鱇：RAG1/2 假基因化 · MHC 呈递严重退化"]
  F["红髓储血天花板<br/>韦德尔氏海豹：巨脾收缩储血 · 约 20.1 L 红细胞<br/>人类巴瑶族：PDE10A 自然选择增大脾脏"]
  A --> B --> C --> D --> D2 --> E --> F
```

这条阶梯按已核解剖与基因事实排列，用来对照人类问题，并不表示每一步都由前一种直接变成后一种。文昌鱼与七鳃鳗都还没有真正脾脏；软骨鱼第一次给出独立脾脏白髓；爪蟾把脾发育基因接到人类 ICA；线纹海马把同一条 ICA 问题接到 `tlx1` 单位点，功能验证落在斑马鱼同源敲入；鳕鱼与鮟鱇是有颌类内部的天然敲除；海豹与巴瑶族把同一器官的储血功能推到极限。

### 图 2 · 造血系 DC 与基质系 FDC 的分工，以及人类脾脏微解剖

```mermaid
flowchart LR
  subgraph heme["造血系 · 骨髓淋巴-髓系来源"]
    cDC1["cDC1<br/>BATF3 / IRF8 / XCR1 / CLEC9A<br/>交叉呈递 · 启动 CD8+ T"]
    cDC2["cDC2<br/>IRF4 / SIRPA / CD1c<br/>MHC-II 呈递 · 启动 CD4+ T"]
    pDC["pDC<br/>TCF4 / TLR7/9 / IRF7<br/>识别病毒核酸 · I 型干扰素"]
  end
  subgraph stroma["非造血间充质基质系"]
    FDC["FDC<br/>PDGFRβ+ 血管周前体<br/>LTα1β2–LTβR · TNF<br/>CXCL13 / CR1/2 / FcγR<br/>GC 亮区长期滞留完整抗原"]
  end
  subgraph evo["演化中间态 · 已核证据"]
    XL["非洲爪蟾 XL 细胞<br/>MHC-II hi · 表面展示天然抗原<br/>约第 30 天消失 · 尚非长期库"]
    SHK["护士鲨髓系 APC<br/>Irf4 / Irf8 / Batf3 / Cd83<br/>捕获完整抗原<br/>真正基质 FDC 迄今仅见于鸟类与哺乳动物"]
  end
  subgraph human["人类脾脏微解剖 · Steiniger 2015 / 1997"]
    WP["白髓：PALS + 初级/次级滤泡<br/>次级滤泡分 GC、mantle zone、superficial zone"]
    PFZ["滤泡周区 perifollicular zone<br/>位于边缘区与红髓之间<br/>sialoadhesin+ 巨噬细胞形成毛细血管鞘"]
    SC["鞘毛细血管 sheathed capillaries<br/>对应多数其他脊椎动物的脾椭圆体<br/>大鼠小鼠缺少这类血管"]
    RP["红髓：开放循环为主<br/>人脾没有小鼠式连续边缘区"]
  end
  cDC1 --- cDC2 --- pDC
  SHK --> XL --> FDC
  WP --- PFZ --- SC --- RP
```

小鼠和大鼠在白髓与红髓之间有边界清楚的边缘区；人脾没有这一连续区域。人脾次级滤泡分为 GC、mantle zone 与 superficial zone；红髓小动脉和鞘毛细血管周围有淋巴细胞，尤其是 B 细胞。写人类无脾败血症时，应并列小鼠边缘区机制与人脾滤泡周区、鞘毛细血管，避免把小鼠桥接通道结论直接写成人类结构。健康人脾是否存在与小鼠完全同构的 bridging channels，以及人脾 cDC1/cDC2 是否按小鼠方式分区，目前 `[待确认]`。

---

## 三、九大已上线代表物种深度解读与当前研究进展

下列配图全部使用本轮实测 HTTP 200 的 `upload.wikimedia.org/.../960px-...` 地址。文昌鱼 Commons 无本种合格实拍，图为同属替补。鮟鱇图为伦敦自然史博物馆模型。核心 9 种配图沿用 2026-12-23 HEAD 核验；`3.6` 线纹海马主图与配图为 2026-12-25 GET 实测 HTTP 200。

### 3.1 ProtoRAG 起源：没有脾脏的头索动物

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/Branchiostoma_lanceolatum.jpg/960px-Branchiostoma_lanceolatum.jpg" alt="同属替补：欧洲文昌鱼 Branchiostoma lanceolatum" width="100%" />
      <p><sub>同属替补实拍。Commons 无佛罗里达文昌鱼合格实拍。画面为欧洲文昌鱼 <em>Branchiostoma lanceolatum</em>。摄影：Hans Hillewaert，<a href="https://commons.wikimedia.org/wiki/File:Branchiostoma_lanceolatum.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>
    </td>
    <td valign="top">
      <p><strong>佛罗里达文昌鱼 <em>Branchiostoma floridae</em></strong> · OTT <code>176532</code> · 染色体基因组 <code>GCF_000003815.2</code></p>
      <p><strong>核心突破。</strong>现存最基部的脊索动物之一：没有真正脾脏，缺乏 MHC-II 与淋巴细胞，防御以吞噬细胞和巨噬细胞样细胞为主。基因组里留下人类 <code>RAG1/2</code> V(D)J 重排的转座子前体 <code>ProtoRAG</code>。2016 年 <em>Cell</em> 把它写成寻找已久的 RAG 转座子分子活化石。</p>
      <p><strong>2022–2026 进展。</strong>2025 年 <em>PLoS Biology</em> 证明：解开 V(D)J 发夹的 <code>Artemis</code> 核酸酶，同样能解开 <code>ProtoRAG</code> 留下的发夹；佛罗里达文昌鱼第 5 号染色体上只有一份 <code>Artemis</code>。2026 年 <em>PNAS</em> 综述脊索动物 TLR、NLR、MHC、RAG 等免疫构件的演化动态。</p>
      <p><strong>基因组与实验就绪度。</strong>参考组装 <code>GCF_000003815.2</code>，19 条染色体，总长 <code>513,445,848 bp</code>。实验可及性中等：基因组检索成熟，活体功能实验主材料须另标同属种。</p>
      <p><strong>尚存边界。</strong>2016/2019 活体、BAC 测序与冷冻电镜主材料是白氏文昌鱼 <em>B. belcheri</em>。经典 cDC/FDC 尚未被鉴定 <code>[待确认]</code>。IUCN 本地库无记录 <code>[待确认]</code>。</p>
      <p><a href="../../species/Animalia/Chordata/Leptocardii/Amphioxiformes/Branchiostomatidae/Branchiostoma/Branchiostoma_floridae/README.md">阅读站内七级档案</a> · <a href="https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=branchiostoma-floridae">在互动生命树中定位 ↗</a></p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/8/8b/Branchiostoma_%28I1342%29_%2829014085923%29.jpg/960px-Branchiostoma_%28I1342%29_%2829014085923%29.jpg" alt="同属替补：未定种 Branchiostoma sp." width="80%" />
</p>
<p align="center"><sub>同属替补。未定种 <em>Branchiostoma</em> sp.，采集地 Old Plantation Flats, Northampton County, VA；文件描述不能据此定为 <em>B. floridae</em>。摄影：Smithsonian Environmental Research Center，<a href="https://commons.wikimedia.org/wiki/File:Branchiostoma_(I1342)_(29014085923).jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>。</sub></p>

### 3.2 无颌类平行免疫：盲道、类胸腺与 VLR

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/bc/Petromyzon_marinus.001_-_Aquarium_Finisterrae.jpg/960px-Petromyzon_marinus.001_-_Aquarium_Finisterrae.jpg" alt="海七鳃鳗 Petromyzon marinus 水族箱活体" width="100%" />
      <p><sub>海七鳃鳗水族箱活体，口盘与鳃孔可见。摄影：Fernando Losada Rodríguez，<a href="https://commons.wikimedia.org/wiki/File:Petromyzon_marinus.001_-_Aquarium_Finisterrae.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>
    </td>
    <td valign="top">
      <p><strong>海七鳃鳗 <em>Petromyzon marinus</em></strong> · OTT <code>227494</code> · 染色体基因组 <code>GCF_048934315.1</code></p>
      <p><strong>核心突破。</strong>没有真正脾脏，也没有有颌类那一套 <code>RAG/Ig/TCR/MHC</code>。幼体肠道盲道（typhlosole）与后肾承担淋巴—造血，被当作前脾造血组织来对照。盲鳗肠道造血巢则不宜称为原始脾。适应性免疫改用亮氨酸丰富重复序列构成的 <code>VLRA/VLRB/VLRC</code>：B 样细胞在盲道和肾发育，T 样细胞在幼体鳃丝尖端类胸腺（thymoid）装配。</p>
      <p><strong>2022–2026 进展。</strong>2023 年发表改进的海七鳃鳗种系基因组组装。2024 年用 PacBio 长读长评估循环淋巴细胞 <code>VLRB</code> 库，PMC 方法写明材料为 <em>Petromyzon marinus</em> 幼体。2025 年 NCBI 发布染色体级参考组装 <code>GCF_048934315.1</code>，84 条染色体。</p>
      <p><strong>基因组与实验就绪度。</strong>参考组装总长 <code>1,808,332,251 bp</code>。幼体广泛用于 VLR 与造血组织研究；成体为寄生性溯河种类，世代周期长。IUCN <code>LC</code>。</p>
      <p><strong>尚存边界。</strong>Bajoghli 2011 与 Pancer 2004 题名/摘要未写 <em>Petromyzon marinus</em>，全文物种名 <code>[待确认]</code>。2024 年 <em>Nat Commun</em> 单细胞材料是 <em>Lampetra morii</em>，不能写成海七鳃鳗事实。经典 cDC/FDC 是否存在 <code>[待确认]</code>。</p>
      <p><a href="../../species/Animalia/Chordata/Petromyzonti/Petromyzontiformes/Petromyzontidae/Petromyzon/Petromyzon_marinus/README.md">阅读站内七级档案</a> · <a href="https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=petromyzon-marinus">在互动生命树中定位 ↗</a></p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/7/72/Petromyzon_marinus.002_-_Aquarium_Finisterrae.JPG/960px-Petromyzon_marinus.002_-_Aquarium_Finisterrae.JPG" alt="海七鳃鳗口盘正面特写" width="70%" />
</p>
<p align="center"><sub>海七鳃鳗口盘正面特写：同心圆角质齿与中央口孔清晰。摄影：Fernando Losada Rodríguez，<a href="https://commons.wikimedia.org/wiki/File:Petromyzon_marinus.002_-_Aquarium_Finisterrae.JPG">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>

### 3.3 软骨鱼真脾脏三杰

脾脏作为最早的次级淋巴器官，与适应性免疫一起出现在早期有颌脊椎动物祖先中。三杰分别回答：成体脾脏里有没有 GC 样滤泡、胚胎何时长出脾脏、辅助 T 细胞模块最少能缺到哪一步。

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/a/a8/Tibur%C3%B3n_nodriza_%28Ginglymostoma_cirratum%29%2C_San_Pedro%2C_Belice%2C_2025-12-18%2C_DD_02.jpg/960px-Tibur%C3%B3n_nodriza_%28Ginglymostoma_cirratum%29%2C_San_Pedro%2C_Belice%2C_2025-12-18%2C_DD_02.jpg" alt="护士鲨 Ginglymostoma cirratum 水下头部侧视" width="100%" />
      <p><sub>护士鲨水下头部侧视，拍摄地伯利兹 San Pedro。摄影：Diego Delso，<a href="https://commons.wikimedia.org/wiki/File:Tiburón_nodriza_(Ginglymostoma_cirratum),_San_Pedro,_Belice,_2025-12-18,_DD_02.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>
    </td>
    <td valign="top">
      <p><strong>护士鲨 <em>Ginglymostoma cirratum</em></strong> · OTT <code>400227</code> · Scaffold 基因组 <code>GCA_024137785.1</code></p>
      <p><strong>核心突破。</strong>成体脾脏有界限清楚、血管丰富的白髓：中央 T 区含 MHC-II 阳性 DC 网络，外围是 sIg+ B 细胞区。新生鲨白髓几乎只有 B 细胞，约 5 月龄才出现 T 细胞与 DC。2023 年单核测序加 RNAscope 显示，PE 抗原进入脾滤泡，与 <code>CXCR5</code> 高表达的中心细胞样 B 细胞及推定 Tfh 共定位，外围是 <code>Ki67+ AID+ CXCR4+</code> 中心母细胞样 B 细胞环。髓系 APC 表达 <code>Irf4</code>、<code>Irf8</code>、<code>Batf3</code>、<code>Id2</code>、<code>Cd83</code>，并以保留 BCR 表位的非降解形式呈递抗原。作者写明：真正的 FDC 迄今只在哺乳动物和鸟类中被发现。</p>
      <p><strong>2022–2026 进展。</strong>2022 年血浆免疫蛋白组。2023 年 <em>Cell Reports</em> 给出 GC 进化基础。2024 年定位 <code>IgNAR</code> 位点。2025 年报道护士鲨胰腺含与外分泌/内分泌腺分开的 B 细胞滤泡，并具有脾滤泡中已报道的 B 细胞选择特征。初次免疫后超过 8 年仍可回忆，是当时非哺乳脊椎动物最长的免疫记忆记录（Eve 2020）。</p>
      <p><strong>基因组与实验就绪度。</strong>唯一组装 <code>GCA_024137785.1</code>，Scaffold，总长 <code>4,357,855,346 bp</code>，无 RefSeq 配对。IUCN <code>VU</code>。脾脏组织学、单核转录组和长间隔回忆实验已经做成。</p>
      <p><strong>尚存边界。</strong>组装对应的基因组论文 <code>[待确认]</code>。滤泡中展示完整抗原的具体 APC 身份，以及 CR/Fc 受体同源物 <code>[待确认]</code>。骨髓与淋巴结是否完全缺如 <code>[待确认]</code>。计划草稿曾写「FDC 样基质细胞」，与 Matz 2023 全文不符，本专题按髓系 APC 书写。</p>
      <p><a href="../../species/Animalia/Chordata/Elasmobranchii/Orectolobiformes/Ginglymostomatidae/Ginglymostoma/Ginglymostoma_cirratum/README.md">阅读站内七级档案</a> · <a href="https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=ginglymostoma-cirratum">在互动生命树中定位 ↗</a></p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/5/53/Ginglymostoma_cirratum_%28tibur%C3%B3n_gata%29_01.jpg/960px-Ginglymostoma_cirratum_%28tibur%C3%B3n_gata%29_01.jpg" alt="护士鲨沙底上方全身俯视" width="80%" />
</p>
<p align="center"><sub>护士鲨沙底上方俯视全身。摄影：ElasmoGirl，<a href="https://commons.wikimedia.org/wiki/File:Ginglymostoma_cirratum_(tiburón_gata)_01.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>。</sub></p>

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/9/9b/Ecomare_-_hondshaai_%28hondshaai-zeeaquarium-1108-sd%29.jpg/960px-Ecomare_-_hondshaai_%28hondshaai-zeeaquarium-1108-sd%29.jpg" alt="小斑猫鲨成体" width="100%" />
      <p><sub>小斑猫鲨水族箱成体。摄影：Ecomare/Sytske Dijksen，<a href="https://commons.wikimedia.org/wiki/File:Ecomare_-_hondshaai_(hondshaai-zeeaquarium-1108-sd).jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>
    </td>
    <td valign="top">
      <p><strong>小斑猫鲨 <em>Scyliorhinus canicula</em></strong> · OTT <code>1026500</code> · 染色体基因组 <code>GCF_902713615.2</code></p>
      <p><strong>核心突破。</strong>卵生软骨鱼，胚胎封在半透明卵鞘里。1993 年发育观察给出器官时序：胸腺、脾脏与 Leydig 器官约在 4 个月出现，epigonal 与肠相关淋巴髓样组织最晚分化。这条时序让卵鞘胚胎成为追踪有颌类早期脾脏出现顺序的窗口。</p>
      <p><strong>2022–2026 进展。</strong>2023 年在同一基因组区域找到三个 <code>MHC IIβ</code> 位点，均在不同组织中表达。2024 年整合参考基因组、转录组与形态数据，讨论有颌类感觉器官演化。2025 年报道 <code>MHC IIβ</code> 等位基因共分离与单倍型多样性。2017 年已鉴定全部 <code>TCR</code> 与 <code>CD3</code> 基因；2013 年可诱导抗原特异单体 IgM 应答。</p>
      <p><strong>基因组与实验就绪度。</strong>参考组装 <code>GCF_902713615.2</code> / <code>sScyCan1.2</code>，染色体级，31 条染色体，总长 <code>4,220,389,930 bp</code>。IUCN <code>LC</code>。研究成熟度按档案标为新兴模型。</p>
      <p><strong>尚存边界。</strong>本轮 PubMed 检索猫鲨脾原基 <code>Nkx2-5</code> / <code>Tlx1</code> 命中 0 条，分子发育文献 <code>[待确认]</code>。脾脏 DC/FDC 单细胞图谱未核到 <code>[待确认]</code>。计划草稿把本种写成已完成 <code>Nkx2-5</code>/<code>Tlx1</code> 原基追踪，与核验结果不符。</p>
      <p><a href="../../species/Animalia/Chordata/Elasmobranchii/Carcharhiniformes/Scyliorhinidae/Scyliorhinus/Scyliorhinus_canicula/README.md">阅读站内七级档案</a> · <a href="https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=scyliorhinus-canicula">在互动生命树中定位 ↗</a></p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/bb/Ecomare_-_hondshaai_in_eikapsel_%28hondshaai-in-eikapsel-sdw%29.jpg/960px-Ecomare_-_hondshaai_in_eikapsel_%28hondshaai-in-eikapsel-sdw%29.jpg" alt="小斑猫鲨卵鞘内胚胎" width="70%" />
</p>
<p align="center"><sub>透明卵鞘内蜷曲的小斑猫鲨橙色胚胎，附着丝清晰。摄影：Ecomare/Salko de Wolf，<a href="https://commons.wikimedia.org/wiki/File:Ecomare_-_hondshaai_in_eikapsel_(hondshaai-in-eikapsel-sdw).jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/0/03/Callorhinchus_milii_Sunshine.jpg/960px-Callorhinchus_milii_Sunshine.jpg" alt="澳洲象鲨水族箱活体" width="100%" />
      <p><sub>澳洲象鲨水族箱活体，日本 Sunshine 水族馆饲养个体。摄影：Totti，<a href="https://commons.wikimedia.org/wiki/File:Callorhinchus_milii_Sunshine.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>
    </td>
    <td valign="top">
      <p><strong>澳洲象鲨 <em>Callorhinchus milii</em></strong> · OTT <code>550662</code> · Scaffold 基因组 <code>GCF_018977255.1</code></p>
      <p><strong>核心突破。</strong>全头亚纲代表。2014 年 <em>Nature</em> 全基因组分析把它写成已知演化最慢的脊椎动物基因组之一。同一篇论文写明：软骨鱼适应性免疫缺少经典 <code>CD4</code> 共受体，以及多数与 CD4 谱系相关的转录因子、细胞因子和细胞因子受体，尽管存在多态 MHC-II。这给人类 CD4 缺陷研究提供了一份「有 MHC-II、缺经典 CD4 模块」的天然对照。</p>
      <p><strong>2022–2026 进展。</strong>本轮 PubMed 对 2022–2026 年象鲨文献的命中以生理、食性与基因组伴随论文为主，未检出新的脾脏或辅助 T 细胞专题一手论文，缺口标 <code>[待确认]</code>。2018 年系统转录组再分析支持软骨鱼能够产生与哺乳动物相当的一系列 CD4+ T 细胞亚群；该文实验主体是小斑猫鲨，象鲨部分是对已发表基因组的再分析。</p>
      <p><strong>基因组与实验就绪度。</strong>当前参考组装 <code>GCF_018977255.1</code>，Scaffold，总长 <code>991,519,186 bp</code>，Datasets 标 <code>atypical: contaminated</code>；染色体数未返回 <code>[待确认]</code>。2012 年全长 cDNA 已覆盖脾脏组织。IUCN <code>LC</code>。</p>
      <p><strong>尚存边界。</strong>象鲨脾脏 DC/FDC 专职鉴定未核到 <code>[待确认]</code>。CD4 模块缺失如何改变 APC–T 对话，只能作为开放问题。2014 基因组对应历史组装为 <code>GCA_000165045.2</code>，与当前参考组装分开写。</p>
      <p><a href="../../species/Animalia/Chordata/Holocephali/Chimaeriformes/Callorhinchidae/Callorhinchus/Callorhinchus_milii/README.md">阅读站内七级档案</a> · <a href="https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=callorhinchus-milii">在互动生命树中定位 ↗</a></p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/9/9f/Callorhinchus_milii_104095567.jpg/960px-Callorhinchus_milii_104095567.jpg" alt="澳洲象鲨海滩卵鞘" width="60%" />
</p>
<p align="center"><sub>海滩卵石上的澳洲象鲨黑色宽扁卵鞘，边缘波状。此图为海滩卵鞘。摄影：wild_wind，<a href="https://commons.wikimedia.org/wiki/File:Callorhinchus_milii_104095567.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>。</sub></p>

### 3.4 两栖与硬骨鱼：发育模型与天然免疫敲除

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/b9/Western_clawed_frog_%28Xenopus_tropicalis%29_Madden_Haag.jpg/960px-Western_clawed_frog_%28Xenopus_tropicalis%29_Madden_Haag.jpg" alt="热带爪蟾活体背面" width="100%" />
      <p><sub>热带爪蟾活体背面。左下角有浅色署名。摄影：MH Herpetology，<a href="https://commons.wikimedia.org/wiki/File:Western_clawed_frog_(Xenopus_tropicalis)_Madden_Haag.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>
    </td>
    <td valign="top">
      <p><strong>热带爪蟾 <em>Xenopus tropicalis</em></strong> · OTT <code>940184</code> · 染色体基因组 <code>GCF_000004195.4</code></p>
      <p><strong>核心突破。</strong>人类 ICA 最直接的活体功能模型。2018 年 <em>Development</em> 写明：<code>RPSA</code> 为蛙 <em>Xenopus tropicalis</em> 正常脾脏发育所必需；早期胚胎敲低 <code>Rpsa</code> 破坏 pre-rRNA 加工与核糖体生物发生，并损害脾原基 <code>nkx2-5</code>、<code>bapx1</code>、<code>pod1</code> 表达。作者据此给出第一个 <code>RPSA</code> 介导无脾的动物模型。</p>
      <p><strong>2022–2026 进展。</strong>RefSeq 注释 <code>GCF_000004195.4-RS_2026_09</code> 于 2026-09-22 更新。脾脏 <code>XL</code> 双功能细胞的一手实证来自姊妹种非洲爪蟾 <em>Xenopus laevis</em>：Neely 等 2018 年 <em>European Journal of Immunology</em>（PMID <code>29235109</code>，DOI <code>10.1002/eji.201747260</code>）；2026 年 Flowers 等显示抗原约第 30 天消失。热带爪蟾脾是否有相同 XL 细胞 <code>[待确认]</code>。</p>
      <p><strong>基因组与实验就绪度。</strong>参考组装 10 条染色体，总长 <code>1,451,283,599 bp</code>。早期胚胎可做 <code>Rpsa</code> 敲低并读出脾原基表型。实验可及性高。IUCN <code>LC</code>。</p>
      <p><strong>尚存边界。</strong>计划草稿把 XL 细胞写成热带爪蟾本种事实，并曾把 Neely 2018 写成 <em>PLoS Biology</em>，均与核验结果不符。人类 ICA 基因网另核到 <code>NKX2-5</code>（2012）、<code>NKX2-3</code>（2020）、<code>SF-1</code> 反式激活 <code>TLX1</code>（2014）；<code>TLX1</code> 编码突变作为 ICA 主因 <code>[待确认]</code>。</p>
      <p><a href="../../species/Animalia/Chordata/Amphibia/Anura/Pipidae/Xenopus/Xenopus_tropicalis/README.md">阅读站内七级档案</a> · <a href="https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=xenopus-tropicalis">在互动生命树中定位 ↗</a></p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/1/1e/Xenopus_tropicalis-Africa_Museum.jpg/960px-Xenopus_tropicalis-Africa_Museum.jpg" alt="热带爪蟾馆藏标本" width="50%" />
</p>
<p align="center"><sub>比利时皇家非洲博物馆浸制标本，标签写明塞拉利昂 Towahun-Tangahun，1969。摄影：Ji-Elle，<a href="https://commons.wikimedia.org/wiki/File:Xenopus_tropicalis-Africa_Museum.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/7/77/Atlantic_Cod%2C_Atlantischer_Kabeljau_%28Gadus_morhua%29.jpg/960px-Atlantic_Cod%2C_Atlantischer_Kabeljau_%28Gadus_morhua%29.jpg" alt="大西洋鳕水族箱活体" width="100%" />
      <p><sub>大西洋鳕水族箱活体全身侧视。摄影：Wilhelm Thomas Fiege，<a href="https://commons.wikimedia.org/wiki/File:Atlantic_Cod,_Atlantischer_Kabeljau_(Gadus_morhua).jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>
    </td>
    <td valign="top">
      <p><strong>大西洋鳕 <em>Gadus morhua</em></strong> · OTT <code>114170</code> · 染色体基因组 <code>GCF_902167405.1</code></p>
      <p><strong>核心突破。</strong>2011 年 <em>Nature</em> 写明：大西洋鳕丢失 MHC-II、CD4 与不变链（invariant chain，<code>Ii</code>）；同时 MHC-I 基因数目高度扩增，TLR 家族组成独特。2016 年对 66 种真骨鱼的比较表明，MHC-II 在整个鳕形目谱系缺失，因此是在它们共同祖先里一次丢失的。</p>
      <p><strong>2022–2026 进展。</strong>2023–2024 年细胞学把所测 MHC-I 变体定位到内体溶酶体，并在鳕鱼 MHC-I 区室（cMIC）找到与哺乳动物交叉呈递有关的蛋白，作者提出 MHC-I 可能用类似机制呈递外源肽以补偿 MHC-II 缺失；2024 全文同时写此前缺乏交叉呈递的实验证据。2025 年鳕鱼对 TI-2 抗原仍能产生强烈半抗原特异 IgM；免疫血清被动转移可保护幼稚鱼抵抗弧菌。2026 年胞内 <code>TLR25</code> 感染后迁到核周并上调 <code>IL-6</code>、<code>IL-18</code>。</p>
      <p><strong>基因组与实验就绪度。</strong>参考组装 23 条染色体，总长 <code>669,949,713 bp</code>。脾脏与外周血单细胞图谱已发表。IUCN <code>VU</code>。</p>
      <p><strong>尚存边界。</strong>单细胞找到可能代表 DC 的簇，以及命名为 dendritic cell cluster 1 和 2 的两群细胞；它们是否等于哺乳动物 cDC1/cDC2，以及丢失 MHC-II 后的功能重塑，整体仍 <code>[待确认]</code>。<code>Ii</code> 与基因符号 <code>CD74</code> 的对应关系 <code>[待确认]</code>。计划草稿把 <code>CD74</code> 与 cDC1/cDC2 重塑写成已完成事实，与核验结果不符。</p>
      <p><a href="../../species/Animalia/Chordata/Actinopterygii/Gadiformes/Gadidae/Gadus/Gadus_morhua/README.md">阅读站内七级档案</a> · <a href="https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=gadus-morhua">在互动生命树中定位 ↗</a></p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/0/08/Cod_at_MacDuff_Aquarium_by_Bruce_McAdam.jpg/960px-Cod_at_MacDuff_Aquarium_by_Bruce_McAdam.jpg" alt="大西洋鳕头部近景" width="70%" />
</p>
<p align="center"><sub>大西洋鳕水族箱近景。摄影：Bruce McAdam，<a href="https://commons.wikimedia.org/wiki/File:Cod_at_MacDuff_Aquarium_by_Bruce_McAdam.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a>。</sub></p>

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/2/2a/Photocorynus_spiniceps_female.jpg/960px-Photocorynus_spiniceps_female.jpg" alt="棘刺光角鮟鱇雌鱼博物馆模型" width="100%" />
      <p><sub>博物馆模型图。<em>Photocorynus spiniceps</em> 雌鱼博物馆模型。摄影：Emőke Dénes，伦敦自然史博物馆，<a href="https://commons.wikimedia.org/wiki/File:Photocorynus_spiniceps_female.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>
    </td>
    <td valign="top">
      <p><strong>棘刺光角鮟鱇 <em>Photocorynus spiniceps</em></strong> · OTT <code>3630306</code> · 公开核组装数 <code>0</code></p>
      <p><strong>核心突破。</strong>深海性寄生角鮟鱇，永久多雄附着（Swann 原文代码 <code>[PAn]</code>）。2020 年 <em>Science</em> 对 10 种角鮟鱇做鸟枪法全基因组测序。临时附着种缺少功能性 <code>aicda</code>；永久附着伴随更多改写，并在部分物种中丢失功能性 <code>rag</code> 基因。<em>P. spiniceps</em> 与 <em>Haplophryne mollis</em> 的免疫基因组缺少有颌脊椎动物 RAG 介导适应性免疫的全部定义特征；二者 <code>rag1</code> 与 <code>rag2</code> 均为假基因化版本。该种检测不到 <code>mhc1u</code> 与 <code>mhc2a</code>，每个个体仍有 1–2 个 <code>mhc1z</code> 等位基因。</p>
      <p><strong>2022–2026 进展。</strong>2022 年综述把鮟鱇独特交配策略与适应性免疫关键基因丢失联系起来。2023 年调查指出，迄今在 Lophioidei 与 Ceratioidei 两个亚目发现适应性免疫组分丢失。2024 年系统重建支持永久融合支系趋同退化了适应性免疫。</p>
      <p><strong>基因组与实验就绪度。</strong>NCBI 公开核参考基因组组装数为 0。原始测序为 BioProject <code>PRJNA578585</code> 下 4 条 WGS：<code>SRR10320451</code>–<code>SRR10320454</code>。按新兴模型入库。IUCN <code>LC</code>。</p>
      <p><strong>尚存边界。</strong>计划默认焦点 <em>Ceratias holboelli</em> 属于永久一对一附着，原文写明 <code>mhc2</code> 多样性仍在，并未把它写成 <code>rag</code> 丢失种。雄鱼与雌鱼血管完全共用循环的组织学逐字证据 <code>[待确认]</code>。sqlite 无中文俗名记录；本专题沿用档案用名「棘刺光角鮟鱇」。</p>
      <p><a href="../../species/Animalia/Chordata/Actinopterygii/Lophiiformes/Linophrynidae/Photocorynus/Photocorynus_spiniceps/README.md">阅读站内七级档案</a> · <a href="https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=photocorynus-spiniceps">在互动生命树中定位 ↗</a></p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/4/4f/Photocorynus_spiniceps_male.jpg/960px-Photocorynus_spiniceps_male.jpg" alt="棘刺光角鮟鱇雄鱼博物馆模型" width="80%" />
</p>
<p align="center"><sub>模型图。同馆雄鱼模型：体型显著小于雌鱼，眼大、口端位。模型未展示附着状态。摄影：Emőke Dénes，<a href="https://commons.wikimedia.org/wiki/File:Photocorynus_spiniceps_male.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>

### 3.5 哺乳动物红髓储血极限

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/e/e1/Fish8743_%2827968121936%29.jpg/960px-Fish8743_%2827968121936%29.jpg" alt="韦德尔氏海豹岸上休息个体" width="100%" />
      <p><sub>韦德尔氏海豹岸上休息个体。照片：NOAA Photo Library，文件描述摄影师 Amy Van Cise，<a href="https://commons.wikimedia.org/wiki/File:Fish8743_(27968121936).jpg">Wikimedia Commons 文件页</a>，许可：Public domain（API 未返回 LicenseUrl，UsageTerms=Public domain）。</sub></p>
    </td>
    <td valign="top">
      <p><strong>韦德尔氏海豹 <em>Leptonychotes weddellii</em></strong> · OTT <code>175259</code> · 染色体基因组 <code>GCF_054177405.1</code></p>
      <p><strong>核心突破。</strong>南极深潜哺乳动物把巨大收缩性脾脏当成可开闸的红细胞仓库。1986 年尸检脾脏占体重 <code>0.89%</code>；作者推测潜水反射相关交感输出可引起深刻脾收缩，同时声明没有直接证据。1996 年估计安静时有 <code>20.1</code> 升红细胞被扣押，推测位于脾脏，并在注射肾上腺素或潜水时释放。同科北象海豹 2001 年 MRI 证明强迫潜水时脾脏迅速收缩，同时肝血窦充盈。</p>
      <p><strong>2022–2026 进展。</strong>2022 年 <em>Communications Biology</em> 发表韦德尔氏海豹基因组组装与注释，研究缺氧耐受与脂质代谢相关基因；该论文对应的具体组装 accession 本轮未从全文核对 <code>[待确认]</code>，与 2025-12-24 DNA Zoo 发布的 17 条染色体参考组装 <code>GCF_054177405.1</code> 分开写。2026 年潜水医学综述再次写到脾脏增大与收缩增强，以及巴瑶族与 <code>PDE10A</code> 附近变异相关的脾脏增大。</p>
      <p><strong>基因组与实验就绪度。</strong>当前参考组装 17 条染色体，总长 <code>2,401,725,666 bp</code>。实验可及性低：南极野外生理实验已有经典文献，常规实验室多代繁育本轮未给出。IUCN <code>LC</code>。</p>
      <p><strong>尚存边界。</strong>人类巴瑶族是人群。2018 年 <em>Cell</em>：<code>PDE10A</code> 遗传变异上的自然选择增大了巴瑶人的脾脏。2021 年提出巨脾表型似乎来自 <code>PDE10A</code> 表达降低后甲状腺激素产量增加，确切机制仍未知。「无 EPO 依赖」表述 <code>[待确认]</code>。韦德尔氏海豹脾脏边缘区 / DC 微解剖 <code>[待确认]</code>。1986 年摘要种加词拼作 <code>weddelli</code>，入库学名以接受名 <em>Leptonychotes weddellii</em> 为准。</p>
      <p><a href="../../species/Animalia/Chordata/Mammalia/Carnivora/Phocidae/Leptonychotes/Leptonychotes_weddellii/README.md">阅读站内七级档案</a> · <a href="https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=leptonychotes-weddellii">在互动生命树中定位 ↗</a></p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/8/87/2024_Leptonychotes_weddellii_-_Weddellrobbe_-_by_2eight_-_9SC3673.jpg/960px-2024_Leptonychotes_weddellii_-_Weddellrobbe_-_by_2eight_-_9SC3673.jpg" alt="韦德尔氏海豹冰面生态" width="80%" />
</p>
<p align="center"><sub>Half Moon Island 冰面上的韦德尔氏海豹。摄影：Stefan Brending (2eight)，<a href="https://commons.wikimedia.org/wiki/File:2024_Leptonychotes_weddellii_-_Weddellrobbe_-_by_2eight_-_9SC3673.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/3.0/de/deed.en">CC BY-SA 3.0 de</a>。</sub></p>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/4/49/Mirounga_angustirostris_calling_1_edit.jpg/960px-Mirounga_angustirostris_calling_1_edit.jpg" alt="北象海豹对照" width="70%" />
</p>
<p align="center"><sub>红髓储血对照：北象海豹 <em>Mirounga angustirostris</em>，加州 Año Nuevo。该种有 MRI 脾收缩证据，本库暂无完整七级档案。摄影：Grendelkhan，<a href="https://commons.wikimedia.org/wiki/File:Mirounga_angustirostris_calling_1_edit.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>

### 3.6 海马 `tlx1` 单位点替换与无脾：斑马鱼同源敲入证据

核心 9 种之外，人类 ICA 还需要第三条硬骨鱼证据：自然界已经出现过「一个氨基酸替换对应整个脾脏缺席」的谱系。湿实验焦点种是线纹海马 *Hippocampus erectus*。功能开关本身是在斑马鱼里敲进去的同源位点，用来回答：单个点突变是否足以关掉整个器官。

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/2/2c/Gfp-lined-seahorse.jpg/960px-Gfp-lined-seahorse.jpg" alt="线纹海马 Hippocampus erectus 水族箱活体侧视" width="100%" />
      <p><sub>线纹海马水族箱活体侧视：吻管、冠状突、躯干骨环与背鳍清晰。摄影：Yinan Chen，<a href="https://commons.wikimedia.org/wiki/File:Gfp-lined-seahorse.jpg">Wikimedia Commons 文件页</a>，许可：Public Domain（Creative Commons Public Domain Dedication）。</sub></p>
    </td>
    <td valign="top">
      <p><strong>线纹海马 <em>Hippocampus erectus</em></strong> · OTT <code>630161</code> · NCBI taxid <code>109281</code> · 本轮 NCBI Datasets 公开组装数 <code>0</code></p>
      <p><strong>核心突破。</strong>Liu et al. 2022 <em>Nature Communications</em>（PMID <code>36494371</code>，PMC <code>PMC9734139</code>，DOI <code>10.1038/s41467-022-35338-7</code>）写明：海马 <code>tlx1</code> 转录因子同源框里一处特异氨基酸替换，与海马无脾相关，并用斑马鱼 CRISPR-Cas9 验证。解剖确认 *H. erectus* 等所检海马无明确脾脏。斑马鱼同源敲入 <code>tlx1A208T</code>（核苷酸供体 <code>G622A</code>）与全基因敲除 <code>tlx1▲</code> 一样，所有检查个体均无脾；紧邻位点 <code>tlx1A207T</code> 脾脏完全正常。单靠这一个点突变，就在斑马鱼里复现了整个脾脏缺失表型。</p>
      <p><strong>为什么单个点突变就能关掉整个器官。</strong>脾脏要长出来，依赖 <code>tlx1</code> 这类同源框转录因子在原基里按时打开下游程序。Liu 2022 图注写：海马在同源框发生丙氨酸（A, Ala）到苏氨酸（T, Thr）的错义突变。18 种海马 PCR 全部检出苏氨酸密码子 <code>ACT</code>，其他脊椎动物为丙氨酸密码子 <code>GCT</code> / <code>GCC</code> / <code>GCG</code>。斑马鱼把同一位置改成 <code>A208T</code> 后，表型与整基因敲除 <code>tlx1▲</code> 重合：所检个体全数无脾。邻近的 <code>A207T</code> 只隔一个残基，脾脏仍与野生型相似。因此，关掉整个器官的是这一处特异残基，邻近位点替换本身不够。Methods 样本量：野生型 23，<code>tlx1▲</code> 11，<code>tlx1A208T</code> 27，<code>tlx1A207T</code> 17。</p>
      <p><strong>雄性育儿袋免疫耐受假说。</strong>海龙科雄鱼育儿，海马雄性妊娠把卵包进胎盘样组织。摘要提出：父亲要免疫耐受异体胚胎，雄性妊娠与特定免疫适应共演化；<code>tlx1</code> 氨基酸替换与海马无脾相关。正文把无脾、MHC / 补体通路改变与育儿袋妊娠放在同一套免疫基因简化叙事里。作者同时保留因果保留意见：该突变当初是否直接造成这一海龙科支系的功能性无脾，还是另有突变先去掉脾发育基因的稳定选择、随后 <code>tlx1</code> 才突变，现有数据不能判定。</p>
      <p><strong>海马与海龙的物种边界。</strong>Liu 2022：所检 *Hippocampus* 与 *Syngnathus* 均无明确脾脏，并共享该 <code>tlx1</code> 突变；*Syngnathoides biaculeatus* 与 *Nerophis ophidion* 保留脾脏。Roth et al. 2020 <em>PNAS</em>（PMID <code>32284407</code>，DOI <code>10.1073/pnas.1916251117</code>）必须按属拆开：海龙属 *Syngnathus* 丢失 MHC II 通路若干基因；海马属 *Hippocampus* 的不变链（<code>CD74</code>）高度分歧，MHC II 序列也高度分歧，但没有出现与 *Syngnathus* 相同的 MHC II 基因丢失。不得把「海龙科丢失 MHC II」写成海马与海龙同一件事。Roth 2020 基因组样本无 *H. erectus*。</p>
      <p><strong>基因组与实验就绪度。</strong>焦点种 *H. erectus* 本轮 NCBI Datasets / Assembly 组装数为 0。已发表染色体级组装见 Li et al. 2021（PMID <code>33597547</code>）：总长 <code>420.66 Mb</code>，22 条 superscaffold，contig N50 <code>15.5 Mb</code>，数据在 BioProject <code>PRJNA613175</code> / <code>PRJNA613176</code> / <code>PRJNA612146</code>，本轮仍无 NCBI 组装号。近缘对照虎尾海马 *H. comes* 有 RefSeq 参考基因组 <code>GCF_001891065.2</code>（Scaffold）。IUCN <code>VU</code>。功能验证在斑马鱼，实验可及性按斑马鱼模型计；海马活体敲入本轮未见。</p>
      <p><strong>尚存边界。</strong>这是斑马鱼同源位点敲入，不是海马活体敲入。海马自身 Tlx1 蛋白残基编号 OA 正文未给出 <code>[待确认]</code>。功能实验编号一律按斑马鱼 <code>A208T</code> / 核苷酸位点 <code>622</code>。Liu 2022 Results / Methods 有一处把方向写成亲水苏氨酸被疏水丙氨酸替换（T→A），与图注、密码子 PCR 及 CRISPR 基因型 A→T 冲突；功能基因型仍按 <code>A208T</code> 记录，冲突原文并列保留。人类 ICA 是否以 <code>TLX1</code> 编码突变为主因，仍 <code>[待确认]</code>。</p>
      <p><a href="../../species/Animalia/Chordata/Actinopterygii/Syngnathiformes/Syngnathidae/Hippocampus/Hippocampus_erectus/README.md">阅读站内七级档案</a> · <a href="https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=hippocampus-erectus">在互动生命树中定位 ↗</a></p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/b7/Boulogne_sur_mer.-_Nausica%C3%A0_%28Hippocampe%29.jpg/960px-Boulogne_sur_mer.-_Nausica%C3%A0_%28Hippocampe%29.jpg" alt="线纹海马活体侧视，尾部卷附" width="50%" />
</p>
<p align="center"><sub>线纹海马活体侧视，尾部卷附：头冠、躯干与卷尾完整可见。拍摄地 Nausicaá, Boulogne-sur-Mer。摄影：PIERRE ANDRE LECLERCQ，<a href="https://commons.wikimedia.org/wiki/File:Boulogne_sur_mer.-_Nausica%C3%A0_(Hippocampe).jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>。</sub></p>

人类 ICA 由此形成三重对比。热带爪蟾：<code>RPSA</code> 敲低破坏核糖体生物发生与脾原基基因，给出第一个 <code>RPSA</code> 介导无脾的动物模型。斑马鱼：既有 <code>tlx1</code> 突变造成先天无脾的硬骨鱼对照（Xie 2019，PMID <code>31678534</code>），也有 Liu 2022 的全基因敲除 <code>tlx1▲</code>。线纹海马：天然携带 <code>tlx1</code> 同源框单位点替换，斑马鱼同源敲入 <code>tlx1A208T</code> / <code>G622A</code> 后所检个体全数无脾。三条证据分别对应剂量敏感的核糖体基因、转录因子整基因缺失，以及转录因子上的一个氨基酸开关。斑马鱼延伸档案见文末阅读路径。

---

## 四、重点扩展专题：树突状细胞与滤泡树突状细胞的演化与人类三线均衡转化

哺乳动物里被叫做 dendritic cell 的细胞至少分成两条谱系。造血系 cDC / pDC 来自骨髓淋巴-髓系造血；滤泡树突状细胞（FDC）来自间充质血管周前体。二者同名不同源。演化上，完整抗原向 B 细胞展示的功能早于真正 FDC：鲨鱼滤泡有髓系 APC 和完整抗原，爪蟾用 XL 细胞一身二任，哺乳动物才出现血管周来源的专职 FDC。

### 4.1 已核验科学配图（B1–B4）

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Spleen_%28254_07%29_Section%3B_mammal.jpg/960px-Spleen_%28254_07%29_Section%3B_mammal.jpg" alt="哺乳动物脾脏切片：白髓滤泡与中央动脉" width="100%" />
      <p><sub>B1 · 哺乳动物脾脏光学显微切片：中央深染白髓滤泡、中央动脉与周围红髓，带 0.1 mm 比例尺。文件名只写 mammal。作者：Doc. RNDr. Josef Reischig, CSc.，<a href="https://commons.wikimedia.org/wiki/File:Spleen_(254_07)_Section;_mammal.jpg">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>。</sub></p>
    </td>
    <td width="50%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Human_splenic_symmetrical_and_asymmetrical_secondary_follicles.png/960px-Human_splenic_symmetrical_and_asymmetrical_secondary_follicles.png" alt="人类脾脏次级滤泡荧光多重标记" width="100%" />
      <p><sub>B2 · 人类脾脏荧光多重标记拼图：标注 GC、MZ、red pulp、Ki67/CD27 等。作者：Lettau M, Wiedemann A, Schrezenmeier EV, Giesecke-Thiel C, Dörner T，<a href="https://commons.wikimedia.org/wiki/File:Human_splenic_symmetrical_and_asymmetrical_secondary_follicles.png">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>。图中 MZ 标注按原图保留；人脾是否具有小鼠式连续边缘区，正文按 Steiniger 2015 分开写。</sub></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/f/fa/Dendritic_cell_revealed.jpg/960px-Dendritic_cell_revealed.jpg" alt="NIH 人类树突状细胞表面形态" width="100%" />
      <p><sub>B3 · 人类树突状细胞表面形态。文件描述写为 artistic rendering of the surface。作者：National Institutes of Health (NIH)，<a href="https://commons.wikimedia.org/wiki/File:Dendritic_cell_revealed.jpg">Wikimedia Commons 文件页</a>，许可：Public domain（API 未返回 LicenseUrl，UsageTerms=Public domain）。</sub></p>
    </td>
    <td width="50%" valign="top">
      <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/0/09/Mature_myeloid_dendritic_cells.png/960px-Mature_myeloid_dendritic_cells.png" alt="成熟髓系树突状细胞扫描电镜" width="100%" />
      <p><sub>B4 · 成熟髓系树突状细胞扫描电镜四联图：成熟 DC 簇、微绒毛样突起，以及凋亡/坏死对照。比例尺 10 µm / 2 µm。作者：Josef Neumüller, Sylvia Emanuela Neumüller-Guber, Johannes Huber, Adolf Ellinger and Thomas Wagner，<a href="https://commons.wikimedia.org/wiki/File:Mature_myeloid_dendritic_cells.png">Wikimedia Commons 文件页</a>，许可：<a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>。</sub></p>
    </td>
  </tr>
</table>

### 4.2 四条谱系的分子身份证

**共同框架。** 人 DC 主要分成 pDC、cDC1、cDC2。经典 DC 的共识标准包括依赖 Flt3L、来自共同 DC 祖细胞、组成性表达 `ZBTB46`、并能激活初始 T 细胞。`ZBTB46` 选择性地表达于 cDC 及其定向祖细胞，不表达于 pDC、单核细胞或巨噬细胞。

| 谱系 | 关键程序 | 功能定位 | 已核一手依据 |
|---|---|---|---|
| cDC1 | `BATF3`、`IRF8`、`XCR1`、`CLEC9A`/`DNGR-1` | 把外源抗原交叉呈递到 MHC-I，启动 CD8+ T 细胞 | 删除 Batf3 后 CD8α+ DC 发育被废除，交叉呈递与抗病毒/抗肿瘤 CD8 反应受损（Hildner 2008）。人 IRF8 突变造成 DC 免疫缺陷（Hambleton 2011）。XCR1 在小鼠 CD8+ DC 上选择性表达。CLEC9A 识别坏死细胞并交叉呈递死细胞抗原。人脾 DNGR-1+ BDCA3hi DC 对应小鼠 CD8α+ DC，表达 BATF3、IRF8（Poulin 2010）。 |
| cDC2 | `IRF4`、`SIRPA`/`CD172a`、`CD1c` | 以 MHC-II 呈递并激活 CD4+ T 细胞 | IRF-4 对 CD11bhighCD8α− cDC 发育关键。人 CD1c+ DC 对应小鼠 IRF4 依赖的 CD11b+ DC。SIRPA 可标记部分 cDC2/DC3 相关群，不宜单独当成全部 cDC2 的专属开关。 |
| pDC | `TCF4`/`E2-2`、`TLR7`/`TLR9`、`IRF7` | 识别病毒核酸，大量分泌 I 型干扰素 | E2-2/Tcf4 是小鼠和人 pDC 发育的特异必需调控因子。pDC 选择性表达 TLR7 与 TLR9。pDC 经 TLR9 亚家族大量产 IFN 完全依赖 IRF-7。 |
| FDC | PDGFRβ+ 血管周前体；`LTα1β2–LTβR`；`TNF`；`CXCL13`；`CR1/CR2`；`FcγR` | 在 GC 亮区长期滞留完整抗原，支持亲和力成熟 | FDC 来自广泛存在的血管周前体（preFDC），表达 PDGFRβ。脾脏成熟 FDC 网络依赖放射抗性基质细胞表达 LTβR，以及 B 细胞表达 LTβ 与 TNF。FDC 经 CR1/CR2 获取补体包被免疫复合物，内吞后仍保持完整，并周期性重新展示给抗原特异 B 细胞。 |

小鼠脾脏里，桥接通道有 CD4+ / 33D1+ DC，T 区有与 CD8+ T 聚集的 cDC1，边缘区有 Langerin+ cDC1，GC 由 FDC 驻守。把桥接通道 DC 直接等同于现行命名的 cDC2，本轮摘要未闭环，标 `[待确认]`。

### 4.3 跨物种 DC / FDC 演化阶梯（按真源校正书写）

| 阶梯 | 物种 | 已核结论 | 必须保留的边界 |
|---|---|---|---|
| 头索基线 | 文昌鱼 | 鳃和肠有淋巴样聚集；微生物刺激后出现吞噬细胞；肠内有少量巨噬细胞样细胞。缺乏 MHC-II 与淋巴细胞。 | 本轮没有找到把文昌鱼细胞鉴定为经典 cDC1/cDC2/pDC 或 FDC 的论文。专职类树突 APC `[待确认]`。 |
| 无颌平行免疫 | 海七鳃鳗及近缘 | VLR 系统；B 样细胞在盲道和肾发育；吞噬细胞能内化酵母聚糖和凋亡细胞。部分七鳃鳗 VLRA 可直接识别未加工抗原。 | 近年单细胞支持 VLR 淋巴细胞与吞噬细胞，没有核到经典 cDC 或 FDC。2024 单细胞材料是 *Lampetra morii*。海七鳃鳗专职 DC 样 APC `[待确认]`。用 `lamprey AND dendritic` 检索会被神经树突文献污染。 |
| 软骨鱼真脾脏 | 护士鲨 | 成体脾 T 区有 MHC-II+ DC 网络。2023 年滤泡具备 GC 进化基础；髓系 APC 表达 Irf4/Irf8/Batf3/Cd83，并呈递完整抗原。 | Matz 2023 检查的是能呈递完整抗原的髓系 APC。真正基质 FDC 目前仅见于鸟类与哺乳动物。具体哪一群髓系细胞展示完整抗原 `[待确认]`。My1–My3 检出 Vsig4，没有检出其他补体受体或 IgFc 受体。 |
| 软骨鱼平行种 | 小斑猫鲨、澳洲象鲨 | 猫鲨有 MHC-IIβ 多位点与 TCR/CD3；象鲨缺经典 CD4 模块但仍有多态 MHC-II。 | 两物种脾脏 DC/FDC 单细胞图谱本轮均未核到 `[待确认]`。 |
| 硬骨鱼 DC 程序 | 斑马鱼、虹鳟（对照，本库无本批档案） | 斑马鱼有 MHC-II+ DC 样细胞，跨器官单细胞鉴定 cDC 与 pDC；虹鳟脾可分离 DC，鳃 CD8α+ DC 转录 Batf3、IRF8 等交叉呈递相关分子。 | 斑马鱼脾脏专职交叉呈递 cDC1 `[待确认]`。虹鳟 XCR1/CLEC9A/ZBTB46 `[待确认]`。 |
| 天然敲除 | 大西洋鳕 | 丢失 MHC-II、CD4、Ii。MHC-I 进入内体溶酶体。单细胞可见 DC 样簇。 | 鳕鱼 DC cluster 是否等于 cDC1/cDC2，以及交叉呈递是否已由专职 DC 亚群执行，`[待确认]`。鳕鱼是否存在 FDC 或 XL 样细胞 `[待确认]`。 |
| 脾脏器官缺席 | 线纹海马 *H. erectus* | 解剖无明确脾脏；`tlx1` 同源框 Ala→Thr 与无脾相关。斑马鱼敲入 `tlx1A208T` 所检个体全数无脾。 | 海马脾脏 DC / FDC 图谱本轮未核到 `[待确认]`。Roth 2020：*Hippocampus* 为 CD74 / MHC-II 高度分歧，MHC II 基因丢失只在 *Syngnathus* 成立。 |
| 两栖双功能 | 非洲爪蟾 *X. laevis* | 免疫球蛋白类别转换与体细胞高频突变发生在没有 GC 的条件下。单一 DC 兼具 cDC 与 FDC 属性：高表达 MHC-II，并把天然抗原展示在细胞表面。评论把这群细胞叫做 XL 细胞。Paiola 2022 提出 XL 为造血起源。 | 一手实验种是 *X. laevis*。Flowers 2026：抗原第 16 天仍在表面，第 30 天消失；XL 在体液应答中充当 APC，但不作为维持记忆 B 细胞的长期抗原库。热带爪蟾是否同样具备 `[待确认]`。 |
| 哺乳动物拆分 | 小鼠与人类 | 造血 cDC 与基质 FDC 分成两条谱系，并形成 GC。人脾 DNGR-1+ BDCA3hi DC 能交叉呈递。 | 人脾没有小鼠式连续边缘区；人脾用滤泡周区与鞘毛细血管完成监视。健康人脾空间图谱 `[待确认]`。 |

Neely & Flajnik 2016 提出：FDC 的抗原呈递功能很可能在适应性免疫起源时出现；专职的、来自血管前体的 FDC 是晚近演化创新，并可能支撑了哺乳动物里更强的亲和力成熟。

### 4.4 三线均衡人类临床转化（重点纳入 2022–2026 一手文献）

#### 线 1 · cDC1 交叉呈递与人类肿瘤免疫治疗 / 疫苗设计

cDC1 交叉呈递是抗肿瘤 CD8 应答的保守瓶颈。小鼠 Batf3 / XCR1 / CLEC9A 轴规定交叉呈递 cDC1；人脾存在对应的 DNGR-1+ BDCA3hi DC。虹鳟与斑马鱼提供的是程序保守证据，还不能写成鱼类已有人用 cDC1 疫苗靶点。

2022–2026 转化进展：

- DNGR-1/CLEC9A 促进含死细胞抗原的吞噬/内体腔破裂，使抗原进入 cDC1 的 MHC-I 交叉呈递途径（Henry 2023）。
- 人 cDC1 专一表达 CLEC9A；抗 CLEC9A 抗体可把抗原递送到 cDC1（Lahoud 2022）。Clec9a 在 DC 肿瘤免疫中的用途见 Hussain 2025 综述。
- PU.1、IRF8、BATF3 足以把人和小鼠肿瘤细胞重编程为 cDC1 样肿瘤 APC（Zimmermannova 2023）。
- STING 介导的抗肿瘤免疫依赖 cDC1；人切除肿瘤中 STING 激活的 cDC1 与生存相关（Wang 2024）。
- 瘤内递送 FLT3L 加 CXCL9/CCL5 促进 XCR1+ cDC1 浸润，人源化小鼠中亦可（Gorline 2025）。瘤内 XCR1+ cDC1 浸润与较好预后及免疫治疗反应相关。
- Flt3L 扩增肿瘤 cDC1，依赖 XCR1+ DC 迁到引流淋巴结，增强抗 CTLA-4（Lai 2026）。
- CARM1 选择性抑制 cDC1 的交叉呈递；抑制 CARM1 增强小鼠和人 cDC1 功能（Zhang 2026 *Science*）。
- 如何利用 cDC1 生物学增强免疫治疗，见 Ward 2026 与 Liu 2023 综述。

可写的转化句：当前人类策略集中在扩增、招募、解除抑制 XCR1+/CLEC9A+/BATF3+ cDC1，以及把抗原靶向 CLEC9A。

#### 线 2 · 人类脾脏微解剖分区清除血源荚膜菌与无脾 / 切脾爆发性败血症

脾负责免疫调节和血液过滤。无脾或脾功能低下显著增加侵袭性感染，尤其是荚膜菌 *N. meningitidis*、*S. pneumoniae*、*H. influenzae* type b。解剖破坏和免疫细胞耗竭、尤其是 IgM 记忆 B 细胞减少，被认为是主要临床原因（Lenti 2022）。美国约 100 万人有功能性或解剖性无脾/脾功能低下；风险终身存在，切脾后 40 年仍可发病（Lee 2020）。识别无脾是为了预防 OPSI 或侵袭性肺炎球菌病（Squire 2020）。近年病例包括切脾后复发性肺炎球菌 OPSI（Nishiyama 2025），以及切脾 26 年后致死性迟发 OPSI、血培养为肺炎链球菌（Ramzy 2026）。ICA 患者易发生危及生命的细菌感染；散发 ICA 可以暴发性肺炎球菌脑膜炎起病（Iijima 2017）。热带爪蟾 `RPSA` 模型把这条发育缺陷接到活体胚胎。线纹海马天然无明确脾脏，斑马鱼同源敲入 `tlx1A208T` 把同一器官缺席接到单氨基酸开关；人类 ICA 是否同样由 `TLX1` 编码突变主导，仍 `[待确认]`。

小鼠边缘区血流慢，是血源抗原与病原体首先接触脾免疫细胞的地方。边缘区巨噬细胞上的 SIGN-R1（人同源 DC-SIGN）与 C1q 形成复合物，加速针对肺炎链球菌的非 Ig 经典补体途径（Yang 2019）。边缘区 B 细胞把补体包被抗原交给 FDC；桥接通道 DC 捕获血源颗粒抗原。2026 年机制论文显示，B 细胞经 LTβ 维持边缘区金属嗜性巨噬细胞，再维持 Langerin+ cDC1，支持抗病毒 CD8 应答；该文病原体是病毒。

人脾没有小鼠式连续边缘区。因此人类无脾败血症需要按人脾结构来写：脾是过滤血源荚膜菌的关键器官；滤泡周区巨噬细胞、鞘毛细血管周围淋巴细胞、IgM 记忆 B 细胞与 DC 共同参与早期拦截。具体 DC 亚群在人脾滤泡周区的分工 `[待确认]`。

#### 线 3 · 脾脏 FDC 抗原长期滞留与疫苗记忆、自身免疫病及 HIV 病毒库

FDC 能在滤泡中长时间保留天然抗原。免疫小鼠淋巴结 FDC 上铁蛋白抗原 3 个月后仍在，且只在 FDC 上（Mandel 1981；PubMed XML 无 DOI）。FDC 把完整免疫复合物保存在非降解循环区室，定期展示给 B 细胞。GC 需要持续抗原；中央光区 FDC 是抗原库，不同免疫批次的抗原在此共定位；重复免疫会逐渐饱和，但新抗原可部分置换旧抗原（Martínez-Riaño 2023）。缺乏成熟 FDC 网络时，长期维持较高 IgG 滴度 largely 依赖 FDC，但可转移 B 细胞记忆仍可在无成熟 FDC 时诱导（Karrer 2000）。

疫苗工程 2024–2025：两剂启动增强 GC，第二剂抗原更多被 FDC 捕获（Bhagchandani 2024）；慢释放加滤泡靶向使完整抗原在 FDC 上积累，FDC 上 Cr1/2 缺失则抗原堆积和 GC 应答受损（Rodrigues 2025）；mRNA 疫苗如何指导 DC 促进 Tfh 和 GC 见 Castaño 2025。

同一套长期库也是双刃剑。FDC 处于自身免疫 GC 的中心（Krimpenfort 2024）。FDC 保留抗原数年可造成持续刺激，并与 HIV/AIDS、朊病、慢性炎症和自身免疫有关（Abd El-Aleem 2022）。FDC 表达 NGFR；Ngfr 缺失导致自发 GC、自身抗体增加（Hernández-Barranco 2024）。CXCL13/CXCR5 轴参与多种自身免疫病。自身免疫性肝炎肝内可出现含 CD21+ FDC 的异位 GC（Huard 2024）。

HIV / 病毒库一侧必须把两种储存分开写。淋巴结 FDC 能长期保留抗原和病毒颗粒，构成 HIV/SIV 库，参与低水平病毒血症和停药后反弹（Dave 2018）。FDC 结合的是免疫复合物表面的病毒颗粒。淋巴结迁移性和常驻 DC 在长达 14 年 ART 后仍携带可诱导的复制 competent HIV，属于 DC 胞内库（Banga 2023）。脾、淋巴结、GALT 是组织库；巨噬细胞和 DC 等非 CD4 T 库也参与持续（Banga 2024）。HIV 病毒血症期间肠道 GC B 细胞和 FDC 减少（Cossarini 2024）。脾脏 FDC 在人 HIV 中的定量贡献 `[待确认]`，上列 HIV 论文主要写淋巴结或肠道。

演化对照把长期库的出现时间卡得很紧：护士鲨可有超过 8 年记忆，但 Matz 2023 没有证明其依赖 FDC 长期库；爪蟾 XL 展示天然抗原，但抗原约 30 天内消失。哺乳动物 FDC 的长期库是晚近创新，也是疫苗记忆与慢性抗原病的共同结构基础。

---

## 五、面向人类研究的跨物种选材速查矩阵、开放前沿与溯源

### 5.1 跨物种选材速查矩阵

| 若你要研究的人类问题 | 首选入库物种 | 关键读出 | 必须同时准备的对照 | 不要直接外推的事项 |
|---|---|---|---|---|
| ICA / 脾脏器官发生 | 热带爪蟾；线纹海马（天然 `tlx1` 单位点）；斑马鱼（敲除与同源敲入） | 爪蟾：`Rpsa` 敲低后脾缺失，脾原基 `nkx2-5`/`bapx1`/`pod1`。海马：解剖无明确脾脏。斑马鱼：`tlx1A208T` / `G622A` 与 `tlx1▲` 所检个体全数无脾，`tlx1A207T` 脾脏正常 | 人类 ICA 家系（`RPSA`、`NKX2-5`、`NKX2-3`、`SF-1`–`TLX1`）；斑马鱼 `tlx1` 敲除对照；近缘 *H. comes* 基因组 `GCF_001891065.2` | 把 XL 细胞写成热带爪蟾本种事实。把斑马鱼敲入写成海马活体敲入。把 *Syngnathus* MHC II 基因丢失写成 *Hippocampus* 事实。把 *H. erectus* 写成已有 NCBI 参考组装 |
| `RAG` 起源与受体多样化 | 佛罗里达文昌鱼 | 基因组 `ProtoRAG`；`Artemis` 发夹解开 | 同属 *B. belcheri* 功能实验材料；棘刺光角鮟鱇 RAG 全失 | 把 2016/2019 功能实验写成只在 *B. floridae* 活体完成 |
| 无 MHC 的平行适应性免疫 | 海七鳃鳗 | 盲道、类胸腺、`VLRA/B/C` | 护士鲨 MHC-II+ DC 网络；*Lampetra morii* 单细胞须单独标注物种 | 把 2024 *Lampetra morii* 单细胞写成海七鳃鳗事实 |
| 最早脾脏白髓与 GC 进化基础 | 护士鲨 | 白髓 T/B 分区；滤泡完整抗原；`>8` 年记忆 | 小斑猫鲨发育时序；小鼠/人 FDC | 把护士鲨髓系 APC 写成已鉴定基质 FDC |
| 脾脏出现时序与软骨鱼基因组 | 小斑猫鲨 | 约 4 个月出现脾脏；31 条染色体 | 护士鲨成体脾脏免疫 | 把 `Nkx2-5`/`Tlx1` 原基分子论文写成已核事实 |
| 有 MHC-II、缺经典 CD4 模块 | 澳洲象鲨 | 2014 基因组免疫注释 | 护士鲨/猫鲨；大西洋鳕（MHC-II 与 CD4 一起丢失） | 把「缺少经典 CD4」改写成「没有辅助 T 细胞」 |
| MHC-II / CD4 天然敲除后的补偿 | 大西洋鳕 | MHC-I 内体定位；TI-2 IgM；胞内 TLR | 保留 MHC-II 的斑马鱼；独立丢失 MHC-II 通路的 *Lophius piscatorius* | 把鳕鱼 DC 簇直接命名为 cDC1/cDC2 |
| RAG 介导适应性免疫全失与性寄生 | 棘刺光角鮟鱇 | `rag1`/`rag2` 假基因化；`aicda` 缺失；MHC 退化 | *Haplophryne mollis*；保留 `mhc2` 的 *Ceratias holboelli* | 把 *C. holboelli* 写成 RAG 全失代表；把公开基因组写成已有组装 |
| 红髓储血与缺氧 | 韦德尔氏海豹 | 脾脏相对体重；红细胞扣押与释放 | 北象海豹 MRI；斑海豹浅潜基线；巴瑶族 `PDE10A` | 把未核的血红蛋白跃升数字或「无 EPO」写成定量结论 |
| cDC1 交叉呈递疫苗 / 肿瘤 | 人类与小鼠程序；人脾 DNGR-1+ DC | `BATF3`/`XCR1`/`CLEC9A` | 虹鳟/斑马鱼程序保守证据 | 把鱼类 DC 写成已注册的人用疫苗靶点 |
| 无脾荚膜菌败血症 | 人类 OPSI / ICA 临床；小鼠边缘区机制 | 荚膜菌侵袭；IgM 记忆 B 细胞 | 人脾滤泡周区与鞘毛细血管；热带爪蟾无脾模型；线纹海马天然无脾与斑马鱼 `tlx1A208T` 敲入 | 把小鼠边缘区结构直接画进健康人脾。把海马无脾直接写成人类 ICA 感染队列 |
| FDC 长期抗原库 | 人类与小鼠 FDC | `CR1/2`、滞留时长、GC 应答 | 护士鲨完整抗原；爪蟾 XL 30 天消失 | 把 XL 写成可滞留抗原数月到数年 |

### 5.2 开放前沿问题 `[推测]`

1. 鳕鱼 MHC-I 交叉呈递的细胞执行者是谁？`[推测]` 对照保留完整 MHC-II 的斑马鱼。可检验 Guslund 2020/2022 的 DC 样簇是否承担交叉呈递，或该功能是否转移到巨噬 / B 细胞。鳕鱼是否表达 `XCR1`、`CLEC9A`、`ZBTB46`、`BATF3`，目前文献未提供。
2. 鲨鱼滤泡里展示完整抗原的 APC 是髓系 DC 样细胞、Vsig4+ 细胞，还是尚未识别的基质细胞？`[推测]` 可用 RNAscope 把 PE 信号与 My1–My3 标记、基质标记同时定位。小斑猫鲨、象鲨脾脏单细胞仍缺。
3. 象鲨缺失经典 CD4 模块后，MHC-II+ APC 如何启动辅助应答？`[推测]` 对照护士鲨/猫鲨与鳕鱼，可分开「有 MHC-II 无经典 CD4」和「MHC-II 与 CD4 一起丢失」两种天然敲除。
4. 人 ICA / 切脾后，荚膜菌易感性有多少来自滤泡周区 APC 网络，多少来自 IgM 记忆 B 细胞？`[推测]` 需要人脾 perifollicular zone 的空间转录组。热带爪蟾 `RPSA` 无脾模型可提供发育对照。
5. 哺乳动物 FDC 长期抗原库的最小遗传充分条件是什么？`[推测]` 对照爪蟾 XL（完整抗原展示，约 30 天消失）、护士鲨滤泡完整抗原呈递、小鼠/人 FDC（数月到数年）。候选模块包括 PDGFRβ+ 血管周前体、`LTα1β2–LTβR`、`TNF`、`CR1/CR2`、`FcγR`、`CXCL13`。
6. 佛罗里达文昌鱼活体中 `ProtoRAG` 的转座频率与组织特异性是否与白氏文昌鱼相同？`[推测]` 本种已有染色体级组装 `GCF_000003815.2`。
7. 海七鳃鳗盲道或鳃区是否存在专职 DC 样 APC？无 MHC 条件下，`VLRA`/`VLRC` T 样细胞如何完成选择？`[推测]`
8. 韦德尔氏海豹脾脏收缩的直接影像证据是否已补齐 1986 年留下的缺口？巴瑶族 `PDE10A` 巨脾与海豹红髓储血是否共用同一套红系扩增开关？`[推测]` 「无 EPO 依赖」须回原文核对。
9. 热带爪蟾脾是否具有与非洲爪蟾相同的 XL 细胞？`[推测]`
10. 性寄生鮟鱇在丢失 RAG 之后，靠哪一套残留的 `mhc1z` 与固有免疫维持组织共存？`[推测]` 血管融合细节先回组织学原文。
11. 海马 `tlx1` 同源框 Ala→Thr 当初是否直接造成无脾，还是另有突变先去掉稳定选择？`[推测]` Liu 2022 写明现有数据不能判定。可检验路径是把斑马鱼 `tlx1A208T` 的下游脾原基程序，与 *H. erectus* 胚胎 `tlx1` 原位杂交及 small white organ 转录组对照；海马自身残基编号先回蛋白序列 `[待确认]`。
12. *Hippocampus* 的 CD74 / MHC-II 高度分歧，与 *Syngnathus* 的 MHC II 通路基因丢失，是否分别对应雄性妊娠强度不同的免疫耐受方案？`[推测]` 两属都无明确脾脏且共享 `tlx1` 突变，MHC II 改写必须按属分开检验。

### 5.3 完整一手文献溯源表

DOI 均取自本轮 PubMed XML `ArticleIdList`。无 DOI 者单独注明。

#### 脾脏起源、ICA 与软骨鱼

| 编号 | 文献 | PMID | DOI | 本专题用法 |
|---|---|---|---|---|
| L1 | Bajoghli B et al. 2011. *Nature*. | `21293377` | `10.1038/nature09655` | 七鳃鳗幼体鳃尖 thymoid。摘要未写 *P. marinus* `[待确认]` |
| L2 | Pancer Z et al. 2004. *Nature*. | `15241406` | `10.1038/nature02740` | 七鳃鳗 VLR。摘要未写双名 `[待确认]` |
| L3 | Hirano M et al. 2013. *Nature*. | `23934109` | `10.1038/nature12467` | VLRC/VLRA 在 thymoid 装配；方法写明 *P. marinus* |
| L4 | Ardavín CF et al. 1987. *Dev Comp Immunol*. | `3595947` | `10.1016/0145-305x(87)90010-3` | 幼体 *P. marinus* 盲道与后肾淋巴—造血 |
| L5 | Zia A et al. 2024. *Front Immunol*. | `39170622` | `10.3389/fimmu.2024.1427075` | 海七鳃鳗 VLRB 长读长库 |
| L6 | Timoshevskaya N et al. 2023. *Cell Rep*. | `36930644` | `10.1016/j.celrep.2023.112263` | 改进的海七鳃鳗种系基因组 |
| L7 | Smith JJ et al. 2013. *Nat Genet*. | `23435085` | `10.1038/ng.2568` | 海七鳃鳗基因组 |
| L8 | Huang Y et al. 2024. *Nat Commun*. | `39227584` | `10.1038/s41467-024-51763-2` | 单细胞材料为 *Lampetra morii* |
| L9 | Tanaka Y et al. 1981. *J Morphol*. | `7288887` | `10.1002/jmor.1051700106` | 盲鳗肠道造血巢不宜称为原始脾 |
| L10 | Matz H et al. 2023. *Cell Rep*. | `37342909` | `10.1016/j.celrep.2023.112664` | 护士鲨 GC 样滤泡与髓系 APC；真正 FDC 仅见于哺乳动物和鸟类 |
| L11 | Rumfelt LL et al. 2002. *Scand J Immunol*. | `12121433` | `10.1046/j.1365-3083.2002.01116.x` | 护士鲨脾白髓 MHC-II+ DC 网络 |
| L12 | Eve O et al. 2020. *Dev Comp Immunol*. | `32165114` | `10.1016/j.dci.2020.103674` | 护士鲨免疫记忆 `>8` 年 |
| L13 | Hill TM et al. 2025. *J Immunol*. | `40373270` | `10.1093/jimmun/vkaf091` | 脾脏是最早次级淋巴器官；护士鲨胰腺滤泡 |
| L14 | Tang W et al. 2024. *Int J Mol Sci*. | `39684588` | `10.3390/ijms252312879` | 护士鲨 IgNAR 位点 |
| L15 | Bakke FK et al. 2022. *Front Immunol*. | `35734164` | `10.3389/fimmu.2022.873390` | 护士鲨血浆免疫蛋白组 |
| L16 | Lloyd-Evans P. 1993. *Dev Comp Immunol*. | `8299849` | `10.1016/s0145-305x(05)80006-0` | 猫鲨胸腺、脾脏约 4 个月出现 |
| L17 | Mayeur H et al. 2024. *Mol Biol Evol*. | `39657112` | `10.1093/molbev/msae246` | 小斑猫鲨基因组、转录组与形态整合 |
| L18 | Gaigher A et al. 2023. *Sci Rep*. | `36882519` | `10.1038/s41598-023-30876-6` | 小斑猫鲨 MHC IIβ 多位点 |
| L19 | Pettinello R et al. 2017. *Dev Comp Immunol*. | `28433528` | `10.1016/j.dci.2017.04.015` | 小斑猫鲨 TCR 与 CD3 |
| L20 | Crouch K et al. 2013. *Fish Shellfish Immunol*. | `23439398` | `10.1016/j.fsi.2013.01.025` | 小斑猫鲨抗原特异单体 IgM |
| L21 | Rota A et al. 2025. *Immunogenetics*. | `40164821` | `10.1007/s00251-025-01376-w` | 小斑猫鲨 MHC IIβ 单倍型 |
| L22 | Jia Z et al. 2023. *Front Immunol*. | `37122697` | `10.3389/fimmu.2023.1156219` | 软骨鱼 CD8αα 晶体结构 |
| L23 | Venkatesh B et al. 2014. *Nature*. | `24402279` | `10.1038/nature12826` | 象鲨基因组；缺经典 CD4 模块，仍有多态 MHC-II |
| L24 | Redmond AK et al. 2018. *BMC Evol Biol*. | `30442091` | `10.1186/s12862-018-1290-2` | 软骨鱼 CD4+ 亚群转录程序；实验主体为猫鲨 |
| L25 | Tan YY et al. 2012. *PLoS One*. | `23056606` | `10.1371/journal.pone.0047174` | 象鲨脾脏等组织全长 cDNA |
| L26 | Lane DP et al. 2011. *Cell Cycle*. | `22107961` | `10.4161/cc.10.24.18567` | 象鲨 p53 家族；与脾脏无直接关系 |
| L27 | Griffin JN et al. 2018. *Development*. | `30337486` | `10.1242/dev.166181` | 热带爪蟾 RPSA 无脾模型 |
| L28 | Hellsten U et al. 2010. *Science*. | `20431018` | `10.1126/science.1183670` | 热带爪蟾基因组 |
| L29 | Robert J et al. 2009. *Dev Dyn*. | `19253402` | `10.1002/dvdy.21891` | 爪蟾免疫系统比较与发育综述 |
| L30 | Bolze A et al. 2013. *Science*. | `23579497` | `10.1126/science.1234864` | 人类 ICA 与 RPSA 单倍剂量不足 |
| L31 | Bolze A et al. 2018. *PNAS*. | `30072435` | `10.1073/pnas.1805437115` | RPSA 不完全外显 |
| L32 | Koss M et al. 2012. *Dev Cell*. | `22560297` | `10.1016/j.devcel.2012.02.009` | ICA 家系 NKX2-5 突变 |
| L33 | Kerkhofs C et al. 2020. *Hum Mutat*. | `31498527` | `10.1002/humu.23909` | RPSA 与 NKX2-3 |
| L34 | Zangen D et al. 2014. *J Clin Invest*. | `24905461` | `10.1172/JCI73186` | SF-1 经 TLX1 参与人类脾发育 |
| L35 | Xie L et al. 2019. *Fish Shellfish Immunol*. | `31678534` | `10.1016/j.fsi.2019.10.065` | 斑马鱼 tlx1 先天无脾 |
| L36 | Pancer Z et al. 2005. *PNAS*. | `15964979` | `10.1073/pnas.0503792102` | 盲鳗 VLR |
| L37 | Iijima S et al. 2017. *BMC Infect Dis*. 真源作 Iijima 2017 | `29254492` | `10.1186/s12879-017-2896-5` | 散发 ICA 以暴发性肺炎球菌脑膜炎起病 |

L37 作者名按 Worker C 笔记作 Iijima 2017；本轮专题未再打开该条 PubMed XML 核对作者拼写，作者全名 `[待确认]`，PMID 与 DOI 按真源保留。

#### 海马 `tlx1` 单位点无脾与海龙科免疫（2026-12-25 增补）

| 编号 | 文献 | PMID | DOI | 本专题用法 |
|---|---|---|---|---|
| L172 | Liu Y et al. 2022. *Nat Commun*. 共同第一作者含 Yali Liu；完整作者名单见真源 PubMed AuthorList | `36494371` | `10.1038/s41467-022-35338-7` | 海马 `tlx1` 氨基酸替换与无脾相关；斑马鱼 CRISPR 敲入 `tlx1A208T` / `G622A`。PMC `PMC9734139` |
| L173 | Roth et al. 2020. *PNAS*. 真源未给作者全名 | `32284407` | `10.1073/pnas.1916251117` | *Syngnathus* 丢失 MHC II 通路若干基因；*Hippocampus* 为高度分歧 `CD74`。PMC `PMC7196912`。样本无 *H. erectus* |
| L174 | Lin et al. 2016. *Nature*. 真源未给作者全名 | `27974754` | `10.1038/nature20595` | 虎尾海马 *H. comes* 首个基因组；主题是形态特化，正文未写脾脏 / `tlx1` |
| L175 | Lin et al. 2017. *GigaScience*. 真源未给作者全名 | `28444302` | `10.1093/gigascience/gix030` | *H. erectus* 基因组草案；本轮 NCBI Assembly 仍为 0 |
| L176 | Li et al. 2021. *Nat Commun*. 真源未给作者全名 | `33597547` | `10.1038/s41467-021-21379-x` | *H. erectus* 染色体级组装 420.66 Mb；本轮 NCBI 仍无组装号 |
| L177 | Haase, Roth et al. 2013. *Biol Lett*. 真源未给作者全名 | `23445951` | `10.1098/rsbl.2013.0044` | *Syngnathus typhle* 深度转录组未检出 MHC class IIα/β；物种是海龙，不是海马 |
| L178 | Luo et al. 2016. *Fish Shellfish Immunol*. 真源未给作者全名 | `27697560` | `10.1016/j.fsi.2016.09.057` | *H. erectus* MHC IIα / IIβ 各 1 拷贝；摘要写 lack of spleen and GALT |
| L179 | 真源未给作者全名. 2022. *Front Immunol*. | `35154138` | `10.3389/fimmu.2022.820152` | 实验种 *S. typhle*；摘要写 syngnathids lost the spleen 以及 functional MHC II |
| L180 | 真源未给作者全名. 2022. *Dev Comp Immunol*. | `35276317` | `10.1016/j.dci.2022.104393` | *Nerophis ophidion* 与 *S. typhle* 移植比较；有 / 无功能性 MHC II |
| L181 | 真源未给作者全名. 2022. *Front Immunol*. | `35529860` | `10.3389/fimmu.2022.884417` | 海马育儿袋 hepcidin 共选择；父系免疫保护与雄性妊娠 |
| L182 | 真源未给作者全名. 2023. *Mol Ecol*. | `34951070` | `10.1111/mec.16333` | 四种海龙科妊娠期免疫基因表达；摘要沿用 functional MHC II pathway loss |
| L183 | 真源未给作者全名. 2023. *Ecotoxicol Environ Saf*. | `36868035` | `10.1016/j.ecoenv.2023.114711` | *H. erectus*；摘要写 loss of gut-associated lymphatic tissues and spleen |
| L184 | 真源未给作者全名. 2023. *Front Immunol*. | `37588592` | `10.3389/fimmu.2023.1224698` | 海龙科丢失 TLR1/2/9；OA 正文实验种含 *H. erectus* |
| L185 | 真源未给作者全名. 2023. *Dev Comp Immunol*. | `36738950` | `10.1016/j.dci.2023.104654` | pregnancy-lined seahorse *H. erectus* 溶菌酶与育儿袋免疫 |
| L186 | 真源未给作者全名. 2023. *Mar Life Sci Technol*. | `38045539` | `10.1007/s42995-023-00205-x` | 海龙科比较基因组丢失 `cxcl13`/`cxcr5`，作者关联淋巴器官发育 |
| L187 | 真源未给作者全名. 2023. *Int J Mol Sci*. | `37298663` | `10.3390/ijms24119712` | 海马雄性妊娠与免疫适应综述；非原始实验 |
| L188 | 真源未给作者全名. 2024. *Dev Comp Immunol*. | `38185263` | `10.1016/j.dci.2024.105136` | *H. erectus* 细菌暴露后免疫应答；摘要讨论 MHC II 通路组分，不与 *Syngnathus* 基因丢失混写 |

L173–L188 的作者全名海马真源笔记未给出；PMID 与 DOI 按该笔记保留，作者全名 `[待确认]`。L172 作者名单取自同一笔记转录的 PubMed AuthorList。

#### ProtoRAG、鳕鱼、鮟鱇、红髓储血

| 编号 | 文献 | PMID | DOI | 本专题用法 |
|---|---|---|---|---|
| L38 | Holland LZ et al. 2008. *Genome Res*. | `18562680` | `10.1101/gr.073676.107` | 佛罗里达文昌鱼基因组检索 |
| L39 | Huang S et al. 2016. *Cell*. | `27293192` | `10.1016/j.cell.2016.05.032` | 发现 ProtoRAG；功能主材料 *B. belcheri* |
| L40 | Zhang Y et al. 2019. *Nature*. | `30971819` | `10.1038/s41586-019-1093-7` | ProtoRAG 转座酶结构；材料 *B. belcheri* |
| L41 | Huang S et al. 2025. *PLoS Biol*. | `40245028` | `10.1371/journal.pbio.3003056` | Artemis 解开 ProtoRAG 发夹 |
| L42 | Ren Y et al. 2026. *PNAS*. | `41860958` | `10.1073/pnas.2521280123` | 脊索动物 TLR/NLR/MHC/RAG 演化 |
| L43 | Liu S et al. 2020. *Nat Commun*. | `32908127` | `10.1038/s41467-020-18261-7` | ProtoRAG 功能调控；基因符号对应 *B. belcheri* |
| L44 | Star B et al. 2011. *Nature*. | `21832995` | `10.1038/nature10342` | 鳕鱼丢失 MHC-II、CD4、Ii |
| L45 | Malmstrøm M et al. 2016. *Nat Genet*. | `27548311` | `10.1038/ng.3645` | MHC-II 在鳕形目共同祖先一次丢失 |
| L46 | Bjørnestad SA et al. 2023. *Front Cell Dev Biol*. | `36760361` | `10.3389/fcell.2023.1050323` | 鳕鱼 MHC-I 定位到内体溶酶体 |
| L47 | Bjørnestad SA et al. 2024. *Sci Rep*. | `39455705` | `10.1038/s41598-024-76225-z` | 鳕鱼 MHC-I 区室与潜在交叉呈递 |
| L48 | López-Porras A et al. 2025. *Dev Comp Immunol*. 真源作 López-Porras et al. 2025 | `39892681` | `10.1016/j.dci.2025.105330` | 鳕鱼 TI-2 IgM |
| L49 | Bjørnestad SA et al. 2026. *Front Immunol*. | `42488673` | `10.3389/fimmu.2026.1798290` | 鳕鱼 TLR25 与感染应答 |
| L50 | Jonsson A et al. 2025. *Front Immunol*. 真源作 Jonsson et al. 2025 | `40672951` | `10.3389/fimmu.2025.1579541` | 丢失 MHC-II/CD4 后仍有保护性 IgM |
| L51 | Guslund NC et al. 2026. *Front Immunol*. 真源作 Guslund et al. 2026 | `41869314` | `10.3389/fimmu.2026.1771403` | 鳕鱼疫苗保护机制提问 |
| L52 | Star B et al. 2012. 真源未给期刊全称 | `22499250` | `10.1002/bies.201200005` | MHC-II 缺失与 MHC-I、TLR 增加同时出现 |
| L53 | Guslund NC et al. 2020. *Front Immunol*. | `33154745` | `10.3389/fimmu.2020.559555` | 鳕鱼单细胞找到可能代表 DC 的亚群 |
| L54 | Guslund NC et al. 2022. *Commun Biol*. 真源作脾脏单细胞 | `35821077` | `10.1038/s42003-022-03645-w` | 鳕鱼脾脏 T/B 亚群；开放全文写 DC cluster 1 和 2 |
| L55 | Frenette AP et al. 2021. 真源作 Frenette 2021 | `33260037` | `10.1016/j.molimm.2020.11.011` | 鳕鱼 MHC-I 胞质尾交叉呈递基序可能无功能 |
| L56 | Dubin A et al. 2019. *Biol Lett*. 真源作 Dubin et al. 2019 | `31594494` | `10.1098/rsbl.2019.0594` | *Lophius piscatorius* 丢失 MHC-II 通路 |
| L57 | Swann JB et al. 2020. *Science*. | `32732279` | `10.1126/science.aaz9445` | 角鮟鱇 aicda / rag 丢失；*P. spiniceps* 为 RAG 全失标志种 |
| L58 | Isakov N. 2022. *Life*. 真源作 Isakov 2022 | `35054506` | `10.3390/life12010113` | 鮟鱇交配策略与适应性免疫基因丢失共演化 |
| L59 | Swann JB et al. 2023. *BMC Immunol*. | `37480016` | `10.1186/s12865-023-00557-0` | 鮟鱇目各亚目免疫异常分布 |
| L60 | Brownstein CD et al. 2024. *Curr Biol*. 真源作 Brownstein et al. 2024 | `38788708` | `10.1016/j.cub.2024.04.066` | 永久融合支系趋同退化适应性免疫 |
| L61 | Wainwright PC. 2024. *Curr Biol*. 真源作 Wainwright 2024 评述 | `38834031` | `10.1016/j.cub.2024.04.077` | 鮟鱇免疫系统基因组退化评述 |
| L62 | Qvist J et al. 1986. *J Appl Physiol*. | `3096941` | `10.1152/jappl.1986.61.4.1560` | 韦德尔氏海豹巨脾；摘要种加词拼作 weddelli |
| L63 | Hurford WE et al. 1996. *J Appl Physiol*. | `8847318` | `10.1152/jappl.1996.80.1.298` | 安静扣押约 20.1 升红细胞 |
| L64 | Thornton SJ et al. 2001. *PNAS*. | `11481497` | `10.1073/pnas.151192098` | 北象海豹 MRI 脾收缩 |
| L65 | Ilardo MA et al. 2018. *Cell*. | `29677510` | `10.1016/j.cell.2018.03.054` | 巴瑶族 PDE10A 与脾脏增大 |
| L66 | Ilardo MA et al. 2021. *Front Physiol*. 真源 PMID 对应 2021 论文 | `35177992` | `10.3389/fphys.2021.760851` | PDE10A 与甲状腺激素；确切机制未知 |
| L67 | Noh HJ et al. 2022. *Commun Biol*. 真源作 Noh et al. 2022 | `35177770` | `10.1038/s42003-022-03089-2` | 韦德尔氏海豹基因组；组装 accession `[待确认]` |
| L68 | Schipke JD et al. 2026. *Diving Hyperb Med*. 真源作 Schipke et al. 2026 | `42743578` | `10.28920/dhm56.3.365-370` | 潜水血液学：脾增大与收缩；巴瑶族 PDE10A |

L48、L50、L51、L52、L55、L56、L58、L60、L61、L66、L67、L68 的第一作者全名以真源笔记简写为准；PMID 与 DOI 均来自真源 ArticleIdList。作者全名若需写入正式稿，应再回 PubMed 核对 `[待确认]`。

#### DC / FDC / XL 与人类三线转化

| 编号 | 文献 | PMID | DOI | 本专题用法 |
|---|---|---|---|---|
| L69 | Hildner K et al. 2008. *Science*. | `19008445` | `10.1126/science.1164206` | Batf3 与 CD8α+ DC |
| L70 | Satpathy AT et al. 2012. *J Exp Med*. | `22615127` | `10.1084/jem.20120030` | Zbtb46 标记 cDC |
| L71 | Dorner BG et al. 2009. *Immunity*. | `19913446` | `10.1016/j.immuni.2009.08.027` | XCR1 与小鼠 CD8+ DC |
| L72 | Sancho D et al. 2009. *Nature*. | `19219027` | `10.1038/nature07750` | CLEC9A 识别坏死细胞 |
| L73 | Poulin LF et al. 2010. *J Exp Med*. | `20479117` | `10.1084/jem.20092618` | 人脾 DNGR-1+ BDCA3hi DC |
| L74 | Hambleton S et al. 2011. *NEJM*. | `21524210` | `10.1056/NEJMoa1100066` | 人 IRF8 突变与 DC 免疫缺陷 |
| L75 | Cytlak U et al. 2020. *Immunity*. 真源作 Cytlak 2020 | `32735845` | `10.1016/j.immuni.2020.07.003` | 人 DC 发育对 IRF8 剂量的差异需求 |
| L76 | Bachem A et al. 2012. *Front Immunol*. 真源作 Bachem 2012 | `22826713` | `10.3389/fimmu.2012.00214` | XCR1 标记交叉呈递 DC 谱系 |
| L77 | Suzuki S et al. 2004. *PNAS*. | `15184678` | `10.1073/pnas.0402139101` | IRF-4 与 CD11bhigh cDC |
| L78 | Schlitzer A et al. 2013. *Immunity*. | `23706669` | `10.1016/j.immuni.2013.04.011` | 人 CD1c+ DC 与 IRF4 |
| L79 | Villani AC et al. 2017. *Science*. | `28428369` | `10.1126/science.aah4573` | 人血 CD1C+ DC 亚群 |
| L80 | Bajaña S et al. 2016. 真源作 Bajaña 2016 | `26746189` | `10.4049/jimmunol.1501870` | 肺驻留 cDC2 表型含 SIRPα |
| L81 | Cisse B et al. 2008. *Cell*. | `18854153` | `10.1016/j.cell.2008.09.016` | E2-2/Tcf4 与 pDC |
| L82 | Honda K et al. 2005. *Nature*. | `15800576` | `10.1038/nature03464` | IRF-7 与 pDC I 型 IFN |
| L83 | Tang 2010. 真源未给作者全名 | `20596824` | `10.1007/s11427-010-0045-0` | pDC 选择性表达 TLR7/TLR9 |
| L84 | Esashi 2012. 真源未给作者全名 | `22488361` | `10.1002/eji.201142045` | pDC 经 TLR7/TLR9 产 I 型 IFN |
| L85 | Collin M, Bigley V. 2018. *Immunology*. | `29313948` | `10.1111/imm.12888` | 人 DC 三大亚群 |
| L86 | Guermonprez 2019. 真源未给作者全名 | `31759429` | `10.1016/bs.ircmb.2019.08.002` | 经典 DC 共识标准含 ZBTB46 |
| L87 | Cabeza-Cabrerizo 2021. 真源未给作者全名 | `33481643` | `10.1146/annurev-immunol-061020-053707` | cDC 按 ontogeny 定义 |
| L88 | Krautler NJ et al. 2012. *Cell*. | `22770220` | `10.1016/j.cell.2012.05.032` | FDC 来自 PDGFRβ+ 血管周前体 |
| L89 | Jarjour 2014. 真源未给作者全名 | `24863064` | `10.1084/jem.20132409` | 淋巴结 FDC 来自边缘网状细胞 |
| L90 | Endres R et al. 1999. *J Exp Med*. | `9874572` | `10.1084/jem.189.1.159` | 脾 FDC 依赖 LTβR 与 B 细胞 LTβ/TNF |
| L91 | Martínez-Riaño A et al. 2023. *Nat Immunol*. | `37443283` | `10.1038/s41590-023-01559-1` | FDC 中央细胞作为抗原库 |
| L92 | Aguzzi 2014. 真源未给作者全名 | `24315719` | `10.1016/j.it.2013.11.001` | FDC 捕获免疫复合物 |
| L93 | Kranich 2016. 真源未给作者全名 | `27446069` | `10.3389/fimmu.2016.00225` | FDC 长时间保留天然抗原 |
| L94 | Pan 2022. 真源未给作者全名 | `35309354` | `10.3389/fimmu.2022.850998` | CXCL13 由 FDC 等产生 |
| L95 | Neely HR, Flajnik MF. 2015. *J Immunol*. | `25662995` | `10.4049/jimmunol.1401905` | 小鼠脾白髓形成起始于 CXCL13 |
| L96 | Heesters BA et al. 2013. *Immunity*. | `23770227` | `10.1016/j.immuni.2013.02.023` | FDC 经 CR1/CR2 循环展示完整免疫复合物 |
| L97 | Heesters BA et al. 2014. *Nat Rev Immunol*. | `24948364` | `10.1038/nri3689` | FDC 是动态抗原图书馆 |
| L98 | Muñoz-Fernández 2006. 真源未给作者全名 | `16785523` | 真源未给 DOI | 人 FDC 培养表型；体内命运以 Krautler 2012 为准。DOI `[待确认]` |
| L99 | Han Y et al. 2010. *Dev Comp Immunol*. | `20363248` | `10.1016/j.dci.2010.03.009` | 文昌鱼巨噬细胞样细胞 |
| L100 | He 2018. 真源未给作者全名 | `29875301` | `10.1098/rspb.2018.0438` | 厦门文昌鱼消化道吞噬 |
| L101 | Liu N et al. 2007. *Mol Immunol*. | `17250895` | `10.1016/j.molimm.2006.12.013` | 文昌鱼缺乏 MHC-II 与淋巴细胞 |
| L102 | Holland 2023. 真源未给作者全名 | `37725696` | `10.1086/726774` | 佛罗里达文昌鱼血细胞形态 |
| L103 | Boehm T et al. 2018. *Annu Rev Immunol*. | `29144837` | `10.1146/annurev-immunol-042617-053028` | 七鳃鳗 B 样 / T 样发育分区 |
| L104 | Deng 2010. 真源未给作者全名 | `20616002` | `10.1073/pnas.1005475107` | 部分 VLRA 直接识别未加工抗原 |
| L105 | Fujii 1982. 真源未给作者全名 | `7050396` | `10.1002/jmor.1051730108` | 幼体 typhlosole 细胞组成 |
| L106 | Havixbeck JJ et al. 2014. *PLoS One*. | `24465992` | `10.1371/journal.pone.0086255` | 海七鳃鳗吞噬细胞反应 |
| L107 | Mitchell 2020. 真源未给作者全名 | `33161090` | `10.1016/j.fsi.2020.11.006` | 无颌类原始淋巴组织 |
| L108 | Matz H, Dooley H. 2023. *Front Immunol*. 真源作 Matz & Dooley 2023 | `37638014` | `10.3389/fimmu.2023.1245704` | 典型 GC 见于哺乳动物和部分鸟类 |
| L109 | Bartl 1994. 真源未给作者全名 | `8278377` | `10.1073/pnas.91.1.262` | 护士鲨 MHC-II 克隆 |
| L110 | Criscitiello 2012. 真源未给作者全名 | `21996610` | `10.1016/j.dci.2011.09.008` | 护士鲨 Ii |
| L111 | Wittamer 2011. 真源未给作者全名 | `21406720` | `10.1182/blood-2010-11-321448` | 斑马鱼巨噬与 DC |
| L112 | Lin 2009. 真源未给作者全名 | `19890038` | `10.4049/jimmunol.0803955` | 斑马鱼 DC 样细胞 |
| L113 | Shao T et al. 2015. *Dev Comp Immunol*. | `25445909` | `10.1016/j.dci.2014.11.010` | 斑马鱼 DC 表面 MHC-II、CD83 等 |
| L114 | Shao 2022. 真源未给作者全名 | `35675955` | `10.4049/jimmunol.2100952` | 斑马鱼 Zbtb46 |
| L115 | Zhou Q et al. 2023. *Cell Rep*. | `37453064` | `10.1016/j.celrep.2023.112793` | 斑马鱼 cDC 与 pDC |
| L116 | Rovira 2025. 真源未给作者全名 | `41379882` | `10.7554/eLife.91427` | 斑马鱼脑 DC 依赖 batf3；材料是脑 |
| L117 | Nguyen 2024. 真源未给作者全名 | `38240311` | `10.1242/dev.201829` | 斑马鱼脑 Id2a / Batf3 |
| L118 | Legaspi 2026. 真源未给作者全名 | `42740903` | `10.3389/fimmu.2026.1893026` | 斑马鱼脾 MMC 单细胞；FDC 相关标记尚非功能证明 |
| L119 | Lovy 2008. 真源未给作者全名 | `18286630` | `10.1002/ar.20674` | 鲑鳟脾 DC 样细胞 |
| L120 | Bassity E, Clark TG. 2012. *PLoS One*. | `22427987` | `10.1371/journal.pone.0033196` | 虹鳟 DC 可从脾分离 |
| L121 | Soleto I et al. 2018. *Front Immunol*. | `29422901` | `10.3389/fimmu.2018.00059` | 虹鳟鳃 CD8+ DC 交叉呈递样转录 |
| L122 | Soleto 2019. 真源未给作者全名 | `30959183` | `10.1016/j.fsi.2019.04.001` | 虹鳟肠 CD8α+ DC |
| L123 | Neely HR et al. 2018. *Eur J Immunol*. | `29235109` | `10.1002/eji.201747260` | 爪蟾单一 DC 兼具 cDC 与 FDC 属性 |
| L124 | Robert J. 2018. *Eur J Immunol*. | `29522243` | `10.1002/eji.201747459` | 评论命名 XL cells |
| L125 | Flowers EM et al. 2026. *Mol Immunol*. | `41337938` | `10.1016/j.molimm.2025.11.008` | XL 是 *X. laevis* 髓系 APC；抗原约第 30 天消失 |
| L126 | Paiola 2022. 真源未给作者全名 | `36130129` | `10.4049/jimmunol.2200201` | XL 细胞造血起源与 Flt3 |
| L127 | Neely HR, Flajnik MF. 2016. *Annu Rev Cell Dev Biol*. | `27362646` | `10.1146/annurev-cellbio-111315-125306` | 专职血管来源 FDC 是晚近创新 |
| L128 | Steiniger BS. 2015. *Immunology*. | `25827019` | `10.1111/imm.12469` | 人脾没有小鼠式边缘区 |
| L129 | Steiniger 1997. 真源未给作者全名 | `9415041` | `10.1046/j.1365-2567.1997.00328.x` | 人脾 perifollicular zone |
| L130 | Lewis 2019. 真源未给作者全名 | `30824527` | `10.1126/sciimmunol.aau6085` | 脾脏 APC 与人鼠结构差异综述 |
| L131 | Cinamon 2008. 真源未给作者全名 | `18037889` | `10.1038/ni1542` | 小鼠边缘区 B 细胞把抗原交给 FDC |
| L132 | Yi T, Cyster JG. 2013. *eLife*. | `23682316` | `10.7554/eLife.00757` | 小鼠桥接通道 CD4+ DC |
| L133 | Calabro 2016. 真源未给作者全名 | `27185856` | `10.1084/jem.20151720` | 桥接通道 33D1+ DC |
| L134 | Bangs 2022. 真源未给作者全名 | `35045305` | `10.1016/j.celrep.2021.110266` | CXCR3 与脾桥接通道 DC |
| L135 | Backer 2019. 真源未给作者全名 | `31031751` | `10.3389/fimmu.2019.00741` | 边缘区 Langerin+ CD8+ DC |
| L136 | Alexandre 2025. 真源未给作者全名 | `40465738` | `10.1126/sciadv.adt5939` | 脾 FRC 促使 cDC1 与 CD8+ T 聚集 |
| L137 | Liu 2026. 真源未给作者全名 | `41731129` | `10.1038/s41423-026-01392-0` | 边缘区 Langerin+ cDC1 依赖 CD169+ 巨噬细胞 |
| L138 | Prinz 2003. 真源未给作者全名 | `14562059` | `10.1038/nature02072` | 脾 FDC 与朊病毒神经入侵 |
| L139 | Mundry 2024. 真源未给作者全名 | `39547331` | `10.1016/j.canlet.2024.217321` | 胰腺癌患者脾 IDO-1+ DC；疾病背景 |
| L140 | Dugué 2026. 真源未给作者全名 | `42641607` | `10.1016/j.stem.2026.07.012` | 骨髓纤维化脾；疾病背景 |
| L141 | Henry 2023. 真源未给作者全名 | `36758378` | `10.1016/j.smim.2023.101726` | DNGR-1 与 cDC1 交叉呈递 |
| L142 | Lahoud 2022. 真源未给作者全名 | `33625943` | `10.1080/21645515.2021.1873056` | 抗 CLEC9A 靶向人 cDC1 |
| L143 | Hussain 2025. 真源未给作者全名 | `39920156` | `10.1038/s41541-025-01084-2` | Clec9a 与 DC 肿瘤免疫综述 |
| L144 | Zimmermannova 2023. 真源未给作者全名 | `37418548` | `10.1126/sciimmunol.add4817` | 肿瘤细胞重编程为 cDC1 样 APC |
| L145 | Wang 2024. 真源未给作者全名 | `38363830` | `10.1126/sciimmunol.adj3945` | STING 与 cDC1 抗肿瘤免疫 |
| L146 | Gorline L et al. 2025. *Nat Commun*. | `41469380` | `10.1038/s41467-025-68018-3` | FLT3L + CXCL9/CCL5 促进 XCR1+ cDC1 浸润 |
| L147 | Lai 2026. 真源未给作者全名 | `41667622` | `10.1038/s41590-026-02419-4` | Flt3L 扩增肿瘤 cDC1 并增强抗 CTLA-4 |
| L148 | Zhang X et al. 2026. *Science*. | `42424445` | `10.1126/science.aea1200` | CARM1 抑制 cDC1 交叉呈递 |
| L149 | Ward 2026. 真源未给作者全名 | `42268420` | `10.1084/jem.20241199` | cDC1 与免疫治疗综述 |
| L150 | Liu 2023. 真源未给作者全名 | `37907944` | `10.1186/s13062-023-00430-5` | cDC1 在癌症免疫中的角色 |
| L151 | Lenti MV et al. 2022. *Nat Rev Dis Primers*. | `36329079` | `10.1038/s41572-022-00399-x` | 无脾与荚膜菌侵袭感染 |
| L152 | Lee 2020. 真源未给作者全名 | `33275684` | `10.1182/hematology.2020000117` | 无脾风险终身存在 |
| L153 | Squire 2020. 真源未给作者全名 | `32654693` | `10.1016/j.iac.2020.03.006` | 识别无脾以预防 OPSI |
| L154 | Nishiyama 2025. 真源未给作者全名 | `41015188` | `10.1016/j.jiac.2025.102819` | 切脾后复发性肺炎球菌 OPSI |
| L155 | Ramzy 2026. 真源未给作者全名 | `42519264` | `10.7759/cureus.111184` | 切脾 26 年后致死性迟发 OPSI |
| L156 | Yang SW et al. 2019. *Cell Death Discov*. | `31531231` | `10.1038/s41420-019-0213-3` | 边缘区巨噬细胞与肺炎链球菌补体清除 |
| L157 | Anaya 2021. 真源未给作者全名 | `33858961` | `10.4049/jimmunol.2000899` | 边缘区巨噬细胞减少与肺炎球菌清除受损 |
| L158 | Mandel 1981. 真源未给作者全名 | `7251058` | PubMed XML 无 DOI | FDC 上铁蛋白抗原 3 个月后仍在 |
| L159 | Karrer 2000. 真源未给作者全名 | `10623822` | `10.4049/jimmunol.164.2.768` | 成熟 FDC 与长期 IgG |
| L160 | Bhagchandani 2024. 真源未给作者全名 | `39303017` | `10.1126/sciimmunol.adl3755` | 两剂疫苗与 FDC 捕获 |
| L161 | Rodrigues KA et al. 2025. *Sci Transl Med*. | `40531969` | `10.1126/scitranslmed.adw7499` | FDC Cr1/2 与抗原积累 |
| L162 | Castaño 2025. 真源未给作者全名 | `41406961` | `10.1016/j.cell.2025.11.023` | mRNA 疫苗、DC、Tfh 与 GC |
| L163 | Krimpenfort LT et al. 2024. *Cell Rep*. | `38431843` | `10.1016/j.celrep.2024.113869` | FDC 与自身免疫 GC |
| L164 | Abd El-Aleem 2022. 真源未给作者全名 | `34918359` | `10.1002/jcp.30662` | FDC 长期保留抗原与慢性病 |
| L165 | Hernández-Barranco 2024. 真源未给作者全名 | `38307025` | `10.1016/j.celrep.2024.113705` | FDC NGFR 与自发 GC |
| L166 | Huard 2024. 真源未给作者全名 | `38145857` | `10.1016/j.clim.2023.109876` | 自身免疫性肝炎异位 GC 含 CD21+ FDC |
| L167 | Dave RS et al. 2018. *Front Immunol*. | `29725333` | `10.3389/fimmu.2018.00805` | 淋巴结 FDC 与 HIV/SIV 库 |
| L168 | Hlavacek 2002. 真源未给作者全名 | `11916508` | `10.1016/s0025-5564(02)00091-3` | HIV 在 FDC 上保留的理论模型 |
| L169 | Cossarini 2024. 真源未给作者全名 | `39454027` | `10.1126/sciimmunol.ado0090` | HIV 病毒血症期间肠道 FDC 减少 |
| L170 | Banga R et al. 2023. *Cell Host Microbe*. | `37751747` | `10.1016/j.chom.2023.08.020` | 长期 ART 后淋巴结 DC 仍携带可诱导 HIV |
| L171 | Banga 2024. 真源未给作者全名 | `38547340` | `10.1097/COH.0000000000000851` | 脾、淋巴结、GALT 组织库 |

上表中凡真源只给出姓氏或未给期刊全称的条目，PMID 与 DOI 仍按真源保留；作者全名与期刊全称若要写入正式投稿稿，须再回 PubMed 核对，此处标为文献表著录完整度 `[待确认]`。专题正文引用这些条目时，只使用真源已核到的发现句，不补写未核细节。

### 5.4 图片版权与署名总表

| 编号 | 画面 | 960px URL | 作者 | 许可 | 文件页 |
|---|---|---|---|---|---|
| A1-1 | 同属替补 *B. lanceolatum* | `https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/Branchiostoma_lanceolatum.jpg/960px-Branchiostoma_lanceolatum.jpg` | Hans Hillewaert | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Branchiostoma_lanceolatum.jpg |
| A1-2 | 同属替补 *Branchiostoma* sp. | `https://upload.wikimedia.org/wikipedia/commons/thumb/8/8b/Branchiostoma_%28I1342%29_%2829014085923%29.jpg/960px-Branchiostoma_%28I1342%29_%2829014085923%29.jpg` | Smithsonian Environmental Research Center | CC BY 2.0 | https://commons.wikimedia.org/wiki/File:Branchiostoma_(I1342)_(29014085923).jpg |
| A2-1 | 海七鳃鳗活体 | `https://upload.wikimedia.org/wikipedia/commons/thumb/b/bc/Petromyzon_marinus.001_-_Aquarium_Finisterrae.jpg/960px-Petromyzon_marinus.001_-_Aquarium_Finisterrae.jpg` | Fernando Losada Rodríguez | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Petromyzon_marinus.001_-_Aquarium_Finisterrae.jpg |
| A2-2 | 海七鳃鳗口盘 | `https://upload.wikimedia.org/wikipedia/commons/thumb/7/72/Petromyzon_marinus.002_-_Aquarium_Finisterrae.JPG/960px-Petromyzon_marinus.002_-_Aquarium_Finisterrae.JPG` | Fernando Losada Rodríguez | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Petromyzon_marinus.002_-_Aquarium_Finisterrae.JPG |
| A3-1 | 护士鲨头部 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/a8/Tibur%C3%B3n_nodriza_%28Ginglymostoma_cirratum%29%2C_San_Pedro%2C_Belice%2C_2025-12-18%2C_DD_02.jpg/960px-Tibur%C3%B3n_nodriza_%28Ginglymostoma_cirratum%29%2C_San_Pedro%2C_Belice%2C_2025-12-18%2C_DD_02.jpg` | Diego Delso | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Tiburón_nodriza_(Ginglymostoma_cirratum),_San_Pedro,_Belice,_2025-12-18,_DD_02.jpg |
| A3-2 | 护士鲨全身 | `https://upload.wikimedia.org/wikipedia/commons/thumb/5/53/Ginglymostoma_cirratum_%28tibur%C3%B3n_gata%29_01.jpg/960px-Ginglymostoma_cirratum_%28tibur%C3%B3n_gata%29_01.jpg` | ElasmoGirl | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:Ginglymostoma_cirratum_(tiburón_gata)_01.jpg |
| A4-1 | 小斑猫鲨成体 | `https://upload.wikimedia.org/wikipedia/commons/thumb/9/9b/Ecomare_-_hondshaai_%28hondshaai-zeeaquarium-1108-sd%29.jpg/960px-Ecomare_-_hondshaai_%28hondshaai-zeeaquarium-1108-sd%29.jpg` | Ecomare/Sytske Dijksen | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Ecomare_-_hondshaai_(hondshaai-zeeaquarium-1108-sd).jpg |
| A4-2 | 小斑猫鲨卵鞘胚胎 | `https://upload.wikimedia.org/wikipedia/commons/thumb/b/bb/Ecomare_-_hondshaai_in_eikapsel_%28hondshaai-in-eikapsel-sdw%29.jpg/960px-Ecomare_-_hondshaai_in_eikapsel_%28hondshaai-in-eikapsel-sdw%29.jpg` | Ecomare/Salko de Wolf | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Ecomare_-_hondshaai_in_eikapsel_(hondshaai-in-eikapsel-sdw).jpg |
| A5-1 | 澳洲象鲨活体 | `https://upload.wikimedia.org/wikipedia/commons/thumb/0/03/Callorhinchus_milii_Sunshine.jpg/960px-Callorhinchus_milii_Sunshine.jpg` | Totti | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Callorhinchus_milii_Sunshine.jpg |
| A5-2 | 澳洲象鲨卵鞘 | `https://upload.wikimedia.org/wikipedia/commons/thumb/9/9f/Callorhinchus_milii_104095567.jpg/960px-Callorhinchus_milii_104095567.jpg` | wild_wind | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:Callorhinchus_milii_104095567.jpg |
| A6-1 | 热带爪蟾活体 | `https://upload.wikimedia.org/wikipedia/commons/thumb/b/b9/Western_clawed_frog_%28Xenopus_tropicalis%29_Madden_Haag.jpg/960px-Western_clawed_frog_%28Xenopus_tropicalis%29_Madden_Haag.jpg` | MH Herpetology | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Western_clawed_frog_(Xenopus_tropicalis)_Madden_Haag.jpg |
| A6-2 | 热带爪蟾馆藏 | `https://upload.wikimedia.org/wikipedia/commons/thumb/1/1e/Xenopus_tropicalis-Africa_Museum.jpg/960px-Xenopus_tropicalis-Africa_Museum.jpg` | Ji-Elle | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Xenopus_tropicalis-Africa_Museum.jpg |
| A7-1 | 大西洋鳕全身 | `https://upload.wikimedia.org/wikipedia/commons/thumb/7/77/Atlantic_Cod%2C_Atlantischer_Kabeljau_%28Gadus_morhua%29.jpg/960px-Atlantic_Cod%2C_Atlantischer_Kabeljau_%28Gadus_morhua%29.jpg` | Wilhelm Thomas Fiege | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Atlantic_Cod,_Atlantischer_Kabeljau_(Gadus_morhua).jpg |
| A7-2 | 大西洋鳕头部 | `https://upload.wikimedia.org/wikipedia/commons/thumb/0/08/Cod_at_MacDuff_Aquarium_by_Bruce_McAdam.jpg/960px-Cod_at_MacDuff_Aquarium_by_Bruce_McAdam.jpg` | Bruce McAdam | CC BY-SA 2.0 | https://commons.wikimedia.org/wiki/File:Cod_at_MacDuff_Aquarium_by_Bruce_McAdam.jpg |
| A8-1 | 鮟鱇雌鱼模型 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/2a/Photocorynus_spiniceps_female.jpg/960px-Photocorynus_spiniceps_female.jpg` | Emőke Dénes | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Photocorynus_spiniceps_female.jpg |
| A8-2 | 鮟鱇雄鱼模型 | `https://upload.wikimedia.org/wikipedia/commons/thumb/4/4f/Photocorynus_spiniceps_male.jpg/960px-Photocorynus_spiniceps_male.jpg` | Emőke Dénes | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Photocorynus_spiniceps_male.jpg |
| A9-1 | 韦德尔氏海豹岸上 | `https://upload.wikimedia.org/wikipedia/commons/thumb/e/e1/Fish8743_%2827968121936%29.jpg/960px-Fish8743_%2827968121936%29.jpg` | NOAA Photo Library；摄影师 Amy Van Cise | Public domain | https://commons.wikimedia.org/wiki/File:Fish8743_(27968121936).jpg |
| A9-2 | 韦德尔氏海豹冰面 | `https://upload.wikimedia.org/wikipedia/commons/thumb/8/87/2024_Leptonychotes_weddellii_-_Weddellrobbe_-_by_2eight_-_9SC3673.jpg/960px-2024_Leptonychotes_weddellii_-_Weddellrobbe_-_by_2eight_-_9SC3673.jpg` | Stefan Brending (2eight) | CC BY-SA 3.0 de | https://commons.wikimedia.org/wiki/File:2024_Leptonychotes_weddellii_-_Weddellrobbe_-_by_2eight_-_9SC3673.jpg |
| A9b | 北象海豹对照 | `https://upload.wikimedia.org/wikipedia/commons/thumb/4/49/Mirounga_angustirostris_calling_1_edit.jpg/960px-Mirounga_angustirostris_calling_1_edit.jpg` | Grendelkhan | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Mirounga_angustirostris_calling_1_edit.jpg |
| A10-1 | 线纹海马活体主图 | `https://upload.wikimedia.org/wikipedia/commons/thumb/2/2c/Gfp-lined-seahorse.jpg/960px-Gfp-lined-seahorse.jpg` | Yinan Chen | Public Domain | https://commons.wikimedia.org/wiki/File:Gfp-lined-seahorse.jpg |
| A10-2 | 线纹海马卷尾配图 | `https://upload.wikimedia.org/wikipedia/commons/thumb/b/b7/Boulogne_sur_mer.-_Nausica%C3%A0_%28Hippocampe%29.jpg/960px-Boulogne_sur_mer.-_Nausica%C3%A0_%28Hippocampe%29.jpg` | PIERRE ANDRE LECLERCQ | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Boulogne_sur_mer.-_Nausica%C3%A0_(Hippocampe).jpg |
| B1 | 哺乳动物脾切片 | `https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Spleen_%28254_07%29_Section%3B_mammal.jpg/960px-Spleen_%28254_07%29_Section%3B_mammal.jpg` | Doc. RNDr. Josef Reischig, CSc. | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Spleen_(254_07)_Section;_mammal.jpg |
| B2 | 人类脾脏荧光滤泡 | `https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Human_splenic_symmetrical_and_asymmetrical_secondary_follicles.png/960px-Human_splenic_symmetrical_and_asymmetrical_secondary_follicles.png` | Lettau M, Wiedemann A, Schrezenmeier EV, Giesecke-Thiel C, Dörner T | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:Human_splenic_symmetrical_and_asymmetrical_secondary_follicles.png |
| B3 | NIH 树突状细胞 | `https://upload.wikimedia.org/wikipedia/commons/thumb/f/fa/Dendritic_cell_revealed.jpg/960px-Dendritic_cell_revealed.jpg` | National Institutes of Health (NIH) | Public domain | https://commons.wikimedia.org/wiki/File:Dendritic_cell_revealed.jpg |
| B4 | 成熟髓系 DC 扫描电镜 | `https://upload.wikimedia.org/wikipedia/commons/thumb/0/09/Mature_myeloid_dendritic_cells.png/960px-Mature_myeloid_dendritic_cells.png` | Josef Neumüller, Sylvia Emanuela Neumüller-Guber, Johannes Huber, Adolf Ellinger and Thomas Wagner | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Mature_myeloid_dendritic_cells.png |

本专题未嵌入 B 备用皮肤树突状细胞免疫组化图。A1–A9b 与 B1–B4 的 960px URL 在 2026-12-23 真源核验中 HEAD 返回 HTTP 200。A10-1 与 A10-2 取自 2026-12-25 海马配图笔记，GET 实测 HTTP 200，`Content-Type: image/jpeg`。

### 5.5 本专题仍未闭合的核对清单

- Bajoghli 2011 与 Pancer 2004 全文物种名 `[待确认]`
- 文昌鱼、海七鳃鳗经典 cDC/FDC `[待确认]`
- 护士鲨组装论文、滤泡完整抗原 APC 身份、CR/Fc 同源物 `[待确认]`
- 小斑猫鲨脾原基 `Nkx2-5`/`Tlx1` 与脾脏 DC/FDC 图谱 `[待确认]`
- 象鲨 2022–2026 脾脏/辅助 T 专题论文、脾 APC 鉴定、染色体数 `[待确认]`
- 热带爪蟾 XL 细胞 `[待确认]`
- 人类 ICA 以 `TLX1` 编码突变为主因 `[待确认]`
- 鳕鱼 `CD74` 符号、cDC1/cDC2 对应、交叉呈递功能闭环 `[待确认]`
- 鮟鱇血管共用循环组织学、公开核组装仍为 0
- 海豹血红蛋白定量、无 EPO 表述、2022 论文组装号、脾脏 DC 微解剖 `[待确认]`
- 健康人脾 cDC/FDC 空间图谱、人脾 FDC 在 HIV 库中的定量贡献 `[待确认]`
- Mandel 1981 PubMed XML 无 DOI
- 文献表中部分作者全名与期刊全称著录完整度 `[待确认]`
- 海马自身 Tlx1 蛋白残基编号 `[待确认]`
- Liu 2022 Results / Methods 一处 T→A 与图注、PCR、CRISPR A→T 冲突，原文并列保留
- *H. erectus* 本轮 NCBI Datasets 公开组装数为 0；已发表组装尚未进入 NCBI Assembly
- 海马 `tlx1` 突变是否直接造成无脾，作者写明现有数据不能判定

---

## 阅读路径

1. 先读第一节问题地图，选定你关心的人类难题。  
2. 用图 1 找到对应的自然实验台阶，再用图 2 分清造血 DC 与基质 FDC。  
3. 打开第三节对应物种卡片，进入七级档案或互动生命树。ICA 问题同时读 `3.4` 热带爪蟾、`3.6` 线纹海马，以及文末斑马鱼延伸档案。  
4. 若问题落在肿瘤疫苗、无脾败血症或 FDC 长期库，直接读第四节三线转化。  
5. 选材时用第五节矩阵；所有 `[待确认]` 项在补核之前不要写成定论。

### 延伸免疫闭环（7 科档案直链）

- **紫海胆** *Strongylocentrotus purpuratus*：后口动物无脊椎先天免疫对照。[阅读站内七级档案](../../species/Animalia/Echinodermata/Echinoidea/Camarodonta/Strongylocentrotidae/Strongylocentrotus/Strongylocentrotus_purpuratus/README.md) · [在互动生命树中定位 ↗](https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=strongylocentrotus-purpuratus)
- **蒲氏盲鳗** *Eptatretus burgeri*：与海七鳃鳗构成圆口类 VLR 平行适应性免疫双锚点。[阅读站内七级档案](../../species/Animalia/Chordata/Myxini/Myxiniformes/Myxinidae/Eptatretus/Eptatretus_burgeri/README.md) · [在互动生命树中定位 ↗](https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=eptatretus-burgeri)
- **斑马鱼** *Danio rerio*：`tlx1` 突变造成先天无脾的活体模型。[阅读站内七级档案](../../species/Animalia/Chordata/Actinopterygii/Cypriniformes/Danionidae/Danio/Danio_rerio/README.md) · [在互动生命树中定位 ↗](https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=danio-rerio)
- **原鸡** *Gallus gallus*：法氏囊 B 细胞起源、基因转换抗体多样性与禽类生发中心 FDC（细胞起源仍待确认）。[阅读站内七级档案](../../species/Animalia/Chordata/Aves/Galliformes/Phasianidae/Gallus/Gallus_gallus/README.md) · [在互动生命树中定位 ↗](https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=gallus-gallus)
- **埃及果蝠** *Rousettus aegyptiacus*：马尔堡病毒自然储存宿主与抗病毒耐受。[阅读站内七级档案](../../species/Animalia/Chordata/Mammalia/Chiroptera/Pteropodidae/Rousettus/Rousettus_aegyptiacus/README.md) · [在互动生命树中定位 ↗](https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=rousettus-aegyptiacus)
- **羊驼** *Vicugna pacos*：单域纳米抗体 `VHH`，与护士鲨 `IgNAR` 形成分子趋同。[阅读站内七级档案](../../species/Animalia/Chordata/Mammalia/Artiodactyla/Camelidae/Vicugna/Vicugna_pacos/README.md) · [在互动生命树中定位 ↗](https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=vicugna-pacos)
- **线纹海马** *Hippocampus erectus*：`tlx1` 同源框单位点替换与天然无脾；斑马鱼同源敲入 `tlx1A208T` / `G622A` 所检个体全数无脾。[阅读站内七级档案](../../species/Animalia/Chordata/Actinopterygii/Syngnathiformes/Syngnathidae/Hippocampus/Hippocampus_erectus/README.md) · [在互动生命树中定位 ↗](https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=hippocampus-erectus)
