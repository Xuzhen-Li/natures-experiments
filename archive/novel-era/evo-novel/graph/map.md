# 系统发育导航图（2D）

> Canonical Mermaid hub from Fable 5 network design. Solid = descent; dashed = lateral / shared-event. Full coords: [spacetime-map.md](spacetime-map.md).

```mermaid
graph TD
    START([START 新手村]) --> CH001[ch001 熔岩与第一分子<br/>tutorial mol]
    CH001 -->|descent| CH002[ch002 饥荒 恩基<br/>化能 bac]
    CH002 -->|descent| HUB{{hub-luca LUCA 分岔口}}
    HUB -->|fork 细菌主线| CH003[ch003 扩散 stub]
    CH003 -->|descent| CH004[ch004 光合前奏 stub]
    CH004 -->|descent| CH005[ch005 氧气是毒药 图拉<br/>产氧光合 bac]
    CH005 -->|descent| CH006[ch006 氧气是毒 伊辛<br/>厌氧避难 bac]
    CH005 -.->|branch 同事件另一视角| ND014[nd-bac-014 厌氧避难 stub]
    CH005 -.->|shared-event| GOE[[ev-goe 大氧化事件]]
    CH006 -.->|shared-event| GOE
    ND014 -.->|shared-event| GOE
    CH005 -.->|foreshadow 内共生伏笔| EUKPRE[ch006-euk 预留]
    EUKPRE -->|descent| HUBEUK{{hub-eukarya 真核辐射}}
    HUBEUK -.->|shared-event| SNOW[[ev-snowball 雪球]]
    HUBEUK -->|fork 动物支| HUBCAM{{hub-cambrian 寒武}}
    HUBCAM -.->|shared-event| ORD[[ev-ordovician]]
    HUBCAM -->|fork 登陆| HUBLAND{{hub-terrestrial}}
    HUBLAND -.->|shared-event| DEV[[ev-devonian]]
    HUBLAND -->|fork 羊膜| HUBAMN{{hub-amniota}}
    HUBAMN -.->|shared-event| PERM[[ev-permian]]
    PERM -.->|foreshadow| TRI[[ev-triassic]]
    TRI -.->|foreshadow| KPG[[ev-kpg]]
    KPG -->|descent| HUBSURV{{hub-kpg-survivors}}
    HUBSURV -->|fork| HUBMAM{{hub-mammal-radiation}}
    HUBMAM -->|fork| HUBPRI{{hub-primate}}
    HUBPRI -.->|shared-event| ANTH[[ev-anthropocene 争议]]

    classDef tut fill:#eef7ff,stroke:#4a90d9;
    classDef story fill:#eafbea,stroke:#4caf50;
    classDef hub fill:#fff3cd,stroke:#d9a441;
    classDef event fill:#fde2e2,stroke:#d94a4a;
    classDef stub fill:#f5f5f5,stroke:#999,stroke-dasharray: 4 4;
    class CH001 tut;
    class CH002,CH005,CH006 story;
    class HUB,HUBEUK,HUBCAM,HUBLAND,HUBAMN,HUBSURV,HUBMAM,HUBPRI hub;
    class CH003,CH004,ND014,EUKPRE stub;
    class GOE,SNOW,ORD,DEV,PERM,TRI,KPG,ANTH event;
```

> 拓扑与 [`index.json`](index.json) 一致（实线=descent/fork，虚线=branch/shared-event/foreshadow）。`ch001/ch002/ch005` 零重命名。

## 读法

| 轴 | 含义 |
|----|------|
| 向下 | 世系 / 时间推进（descent） |
| 虚线横 | 选线支路、共享事件、内共生伏笔 |

三维坐标与可旋转视图见 [spacetime-map.md](spacetime-map.md) / [viewer/spacetime-3d.html](viewer/spacetime-3d.html) / [../../../../evo-novel/graph/web/index.html](../../../../evo-novel/graph/web/index.html)。
