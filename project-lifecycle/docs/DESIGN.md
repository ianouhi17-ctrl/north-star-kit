# DESIGN — project-lifecycle 工作流（立项规格）

> 本文是本工作流自己的 Phase 0 产物：目标、边界、结构、验收——吃自己狗粮的示例。

## 目标（一句话）

把「立项 → README/分仓 → 工程 → 批量生成经验包 → 三路交叉审校 → GitHub 归档维护」固化成任何项目都能 follow 的可复用 plan。

## 为什么建（问题陈述）

- 每次开新项目都在重新发明：README 写什么、要不要分仓、经验沉淀成什么形状、怎么防幻觉/防冲突、放哪里供日后读取。

## 成功标准

1. 一个新 session 的 agent 只读本工作流目录（本地或 GitHub）就能把一个新项目从立项走到归档，不需要读本次对话。
2. 经验包 5 件套每件都有：适用边界、禁用场景、文档关联、与 README 的分工声明——模板层面强制，不靠自觉。
3. 本工作流自己通过自己的 Phase 4（三路交叉审校），CRITICAL/IMPORTANT findings 全处置后才推 GitHub。

## Kill 条件

- 连续 2 个新项目立项时绕开了本流程（说明 skill 触发不灵或流程太重）→ 复盘：修 SKILL 触发词或给 WORKFLOW 减负；再犯 → 降级为纯模板库（去掉流程强制，只留 templates/）。
- 维护回路连续 2 次被跳过（改了本地不回推、或推了不审校）→ 同上复盘；证明回路设计脱离实际就重写 Phase 5。

## 边界（是什么 / 不是什么）

- **是**：域无关的流程模板层。项目走到领域专属步骤时，链接你的领域 playbook 不复制。
- **不是**：不是运营状态台账（那是你的注册表/`STATUS.md`），不是通用 SDLC 技能重写（那是 superpowers，只链接），不是任何具体项目的文档。

## 结构

```
project-lifecycle/
├── README.md                    # 是什么/何时用/决策树（不复制模板内容）
├── WORKFLOW.md                  # ★ 主流程：6 阶段可复用 plan，每阶段有产出+过关条件
├── docs/DESIGN.md               # 本文
├── templates/
│   ├── README.template.md
│   ├── STATUS.template.md
│   └── experience-pack/         # 经验包 5 件套模板（frontmatter 强制四要素）
│       ├── change-control.template.md
│       ├── debugging-manual.template.md
│       ├── incident-postmortem.template.md
│       ├── architecture-constraints.template.md
│       └── acceptance-criteria.template.md
└── review/
    └── three-way-review.md      # 三路交叉审校规程 + 每路 agent 任务模板
```

（入口技能源文件在仓库顶层 `skills/project-lifecycle/SKILL.md`，安装到 `~/.claude/skills/project-lifecycle/`。）

## 关键设计决策

1. **防重复的分工契约**（写进 README 和每个模板）：README =「是什么/怎么装/怎么跑」；经验包 =「怎么改/怎么修/怎么验/什么不能碰」；STATUS.md =「现在什么状态/下一步」。三者互链不互抄。
2. **frontmatter 强制四要素**：`scope`（适用边界）/ `no-go`（禁用场景）/ `links`（关联文档）/ `readme-division`（与 README 分工）。缺任何一项 = 可用性审校 CRITICAL。
3. **三路审校独立并行**：事实（防幻觉）/ 逻辑（查冲突）/ 可用性（验触发），三个 agent 互不可见——同一个 agent 顺序跑三路会互相污染。
4. **维护回路**：日后维护 = 从 GitHub pull → 读经验包定位 → 改动走 change-control → 增量审校（只审 diff）→ push。写进 WORKFLOW.md Phase 5。
5. **入口 skill 是瘦路由**：只负责触发和指路（读 WORKFLOW.md），内容全在仓库——skill 几乎不用随仓库演进而更新。

## 验收

- [x] 全部文件建成，frontmatter 四要素齐
- [x] 三路审校跑完，findings 全处置（fixed/skipped 有理由）
- [x] 入口 skill 安装到 `~/.claude/skills/project-lifecycle/`
