---
name: project-lifecycle
description: Route any long-term project work to the reusable lifecycle workflow in the north-star-kit repo (project-lifecycle/ 目录). MUST USE when: starting a brand-new project (开新项目/立项/搭个新工程/new project); a project's engineering is done and needs its experience pack (沉淀经验包/写变更控制/调试手册/故障复盘/架构约束/验收标准); a batch of long-lived docs needs the three-way cross-review (三路审校/事实校验/逻辑校验/可用性校验); or maintaining any project archived by this workflow (维护旧项目/从GitHub读取维护). NOT for: one-off scripts, project status sync, pure typo fixes.
---

# project-lifecycle 入口

这是一个**瘦路由**：内容全部在工作流目录里，本技能只负责触发和指路。

## 第一步：拿到工作流目录

安装时把 `<KIT_PATH>` 替换为你 clone north-star-kit 的绝对路径：

1. 本地 `<KIT_PATH>/project-lifecycle/` 存在 → 直接读。
2. 本地不在 → 重新 clone north-star-kit 仓库。

## 第二步：按场景进入

| 用户在做什么 | 读什么 |
|---|---|
| 开新项目 / 立项 | `WORKFLOW.md` 从 Phase 0 走起 |
| 工程收尾要沉淀经验包 | `WORKFLOW.md` Phase 3 + `templates/experience-pack/` |
| 批量文档要验收 | `review/three-way-review.md` |
| 维护按此归档的旧项目 | `WORKFLOW.md` Phase 5 维护回路（先 pull 最新再动手） |
| 只要模板 | `templates/` |

## 边界（本技能不做的 / 与邻居技能的关系）

- 与 `brainstorming` 的关系：开新项目时**本流程包住它**——先进本流程，到 WORKFLOW Phase 0 才调 brainstorming 做需求探索。不要因为「要建东西」就直接 brainstorm 而绕过立项规格/kill 条件/分仓判定。
- 领域专属方法论（研究口径、假设开题/闭案等）→ 你自己的领域 playbook（本工作流是域无关模板层，走到时链接不复制）。
- 项目状态登记/同步 → 你自己的注册表机制（如有）。
- 通用 SDLC 执行（TDD/调试/审码）→ superpowers 对应技能，WORKFLOW 里已标注何时用哪个。

## 铁律

- WORKFLOW 每个 Phase 有过关条件，没过关不进下一阶段；尤其 Phase 4 三路审校不可跳过。
- 维护改动必须走 WORKFLOW.md Phase 5 的维护回路（回路步骤的唯一定义处在那里，本文不重复），不要只改本地不回推。
- 上面的场景路由表与工作流 README 的决策树是同一份路由——改任一处必须同步另一处。
