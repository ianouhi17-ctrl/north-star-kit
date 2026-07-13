<!-- 用法：复制为项目 docs/experience-pack/acceptance-criteria.md。
     每条标准必须可打勾可验证（有命令/有证据），形容词（「足够好」「基本可用」）= 可用性审校 IMPORTANT。 -->
---
doc: acceptance-criteria
scope: <适用边界：本文档定义本项目哪些交付物的 done——功能/发布/文档/数据产出>
no-go: <禁用场景：什么不适用——如探索性 spike（预期就是丢弃）、外部依赖方的验收（以其标准为准）>
links:
  upstream: [../DESIGN.md]
  siblings: [change-control.md]
readme-division: README 管「怎么跑起来」；本文管「跑到什么程度算 done」。变更后的重验清单 → change-control.md 引用本文。
---

# 验收标准 — <项目名>

> 回答一件事：「什么算 done / 可交付？」执行时配合 superpowers `verification-before-completion`：**证据先于结论**，每条打勾必须附运行证据，不接受「应该没问题」。

## 分层定义

| 层 | 含义 | 本项目的判定标准（可验证） | 验证命令/证据 |
|---|---|---|---|
| **L1 可运行** | 最小路径能跑通 | <如：`<命令>` 退出码 0 且产出 X> | `<命令>` |
| **L2 可验证** | 行为被测试/对照锁定 | <如：测试全绿、关键输出与基准对比一致> | `<命令>` |
| **L3 可交付** | 别人/未来的自己能接手 | README+经验包齐且过三路审校；DESIGN.md 成功标准全打勾 | 审校 findings 处置清单 |

<如你的领域在 L2/L3 之上还有更高的门（如可部署/可上生产），引用你的领域 playbook，不复制。>

## DESIGN.md 成功标准回执

| DESIGN.md 的成功标准 | 达成？ | 证据 |
|---|---|---|
| <逐条抄自 DESIGN.md——这是立项承诺的闭环> | | |

<旧项目补沉淀、原本没有 DESIGN.md：先按 WORKFLOW Phase 3「旧项目补沉淀」补建最小 DESIGN.md（按现状回填并标注回填日期），再填本表。>


## 变更后的最小重验集（供 change-control 引用）

- Class 2 变更后：跑 <L1+L2 的哪个子集>
- Class 3 变更后：全量 L1–L3
