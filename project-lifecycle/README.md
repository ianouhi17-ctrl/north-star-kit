# project-lifecycle — 通用项目全生命周期工作流

> 域无关的可复用 plan：**立项 → README/分仓 → 工程 → 经验包 → 三路交叉审校 → GitHub 归档维护**。
> 开任何新项目、或维护任何按此归档的旧项目，从这里进。

---

## 这是什么 / 不是什么

**是**：项目生命周期的**流程模板层**。它回答「一个项目从想法到可维护归档，每一步做什么、产出什么、什么算过关」，并提供拿来即填的文档模板（README、STATUS、经验包 5 件套）和三路审校规程。

**不是**：
- 不是通用 SDLC 技能的重写——TDD/调试/审码/拆计划是 superpowers 的活，WORKFLOW 里只链接。
- 不是任何领域的研究方法论——你的领域如有自己的 playbook，项目走到领域专属步骤时链接它，不复制。
- 不是运营状态台账——项目在哪/什么状态/下一步归你自己的注册表 + 各项目 `STATUS.md`。

## 何时用 / 何时不用

**用**：
- 开一个新的长期项目（build / 工具 / 研究 / 内容），想一次走顺不烂尾。
- 项目工程收尾，要沉淀经验包（变更控制/调试手册/故障复盘/架构约束/验收标准）。
- 维护一个按本流程归档到 GitHub 的旧项目（走 WORKFLOW.md Phase 5 维护回路）。

**不用**：
- 一次性脚本、单文件小实验——直接做，别为 50 行代码走 6 个 Phase。
- 纯研究假设的开题/闭案——那走你的领域 playbook（它该有预注册和 kill-fast，本流程没有）。
- 只是改文档措辞、修 typo——不需要流程。

## 怎么用（决策树）

```
开新项目?          → 读 WORKFLOW.md，从 Phase 0 走起
工程做完要沉淀?    → WORKFLOW.md Phase 3（经验包）+ Phase 4（三路审校）
文档批量产出要验收? → review/three-way-review.md
维护旧项目?        → WORKFLOW.md Phase 5 维护回路
只要模板?          → templates/
```

（本决策树与 SKILL.md 的场景路由表是同一份路由——改任一处必须同步另一处。）

## 目录

| 文件 | 是什么 |
|---|---|
| `WORKFLOW.md` | ★ 主流程：6 阶段可复用 plan，每阶段有产出+过关条件 |
| `templates/README.template.md` | 项目 README 模板（只管「是什么/怎么装/怎么跑」） |
| `templates/STATUS.template.md` | 项目状态页模板（对接你的项目注册表） |
| `templates/experience-pack/` | 经验包 5 件套模板，frontmatter 强制四要素（scope / no-go / links / readme-division） |
| `review/three-way-review.md` | 三路交叉审校规程（事实/逻辑/可用性）+ 每路 agent 任务模板 |
| `docs/DESIGN.md` | 本工作流自己的立项规格（吃自己狗粮的 Phase 0 产物） |

入口技能源文件在仓库 `skills/project-lifecycle/SKILL.md`（安装到 `~/.claude/skills/project-lifecycle/`）。

## 分层契约（本工作流存在的前提，违反即审校 CRITICAL）

| 层 | 归谁 | 本工作流的态度 |
|---|---|---|
| 通用 SDLC 技能（brainstorming/TDD/debugging/review…） | superpowers | 只链接，绝不复制 |
| 领域专属方法论 | 你的领域 playbook（如有） | 项目走到时链接对应章节 |
| 项目运营状态 | 你的注册表 + 各项目 `STATUS.md` | 流程里指定何时登记，不存状态 |
| 文档内部分工 | README vs 经验包 vs STATUS | 见 WORKFLOW.md Phase 1 分工契约表 |

## 维护本工作流

本工作流自己也按自己的流程维护：改 WORKFLOW/模板 = 走 Phase 5 维护回路（pull → 改 → 对 diff 跑三路审校 → push）。模板改了字段，要检查已实例化的项目是否需要跟进（通常不强制回填，新项目用新版）。
