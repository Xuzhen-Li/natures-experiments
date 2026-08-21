# promo-scroll-world — EVO 宣传试片

Scroll-scrubbed landing shell for **EVO** (evolution novel), using [oso95/scroll-world](https://github.com/oso95/scroll-world).

| 文件 | 说明 |
|------|------|
| [BRIEF.md](BRIEF.md) | 三场分镜 + brand kit + 预算闸 |
| [index.html](index.html) | 挂载页（无素材时显示说明卡） |
| [scrub-engine.js](scrub-engine.js) | 上游引擎副本 |
| [assets/](assets/) | 生成后放入 stills / `vid/` |

## 状态（2026-08-12）

- [x] Cursor skill 已装：`~/.cursor/skills/scroll-world`（亦在 `~/.agents/skills/`）
- [x] 本目录试片壳
- [ ] Monid / Higgsfield CLI + 余额
- [ ] 生成 3 still + 3 dive + 2 connector
- [ ] 接缝验收

## 本地预览

```bash
cd evo-novel/graph/web
python3 -m http.server 8765
# → http://127.0.0.1:8765/promo-scroll-world/
```

## 下一步

1. 安装并登录 [Monid](https://monid.ai) 和/或 [Higgsfield](https://higgsfield.ai) CLI  
2. 对话触发：`按 evolution-novel/.../promo-scroll-world/BRIEF.md 跑 scroll-world`  
3. 生成物写入 `assets/`，刷新页面应自动挂载飞行链  

知识库笔记：[`../../../../../ai-use-note/skills/scroll-world-skill.md`](../../../../../ai-use-note/skills/scroll-world-skill.md)
