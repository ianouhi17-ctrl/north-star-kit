<!-- 用法：复制为项目 docs/experience-pack/architecture-constraints.md。
     每条约束必须带 why + 违反后果——没有 why 的约束会被后人当作可协商的建议删掉。 -->
---
doc: architecture-constraints
scope: <适用边界：本文档管本项目哪些层面的硬约束——数据口径/接口契约/依赖边界/安全红线>
no-go: <禁用场景：什么不是约束——如个人代码风格偏好、可随时改的默认值（那些归 change-control Class 2）>
links:
  upstream: [../DESIGN.md]
  siblings: [change-control.md, incident-postmortem.md]
readme-division: README 管「怎么用」；本文管「什么不能碰」。想改本文任何一条 = change-control Class 3。
---

# 架构约束 — <项目名>

> 回答一件事：「什么不能碰、为什么、违反了会怎样？」
> 本文的每一条都是**硬约束**：改动它必须走 change-control **Class 3**。来源标注：`[设计决定]`（DESIGN.md 定的）或 `[事故教训]`（复盘 INC-xx 换来的）。

## 约束清单

| # | 约束（一句话，可判定违反与否） | Why | 违反后果 | 来源 |
|---|---|---|---|---|
| C1 | <如：state 文件 schema 字段只增不改不删> | <为什么> | <会坏什么> | [设计决定] DESIGN.md |
| C2 | <如：密钥只从环境变量读，仓库零密钥> | <为什么> | <会坏什么> | [设计决定] |

<每条编号（C1, C2…）供其他文档引用；领域专属的数据/口径约束引用你的领域 playbook，本地只写本项目特有条目。>

## 依赖边界

- **本项目依赖**：<外部服务/库/数据源，各自的假设（版本、可用性、口径）>
- **依赖本项目的**：<下游是谁、依赖哪个契约——这决定 change-control Class 3 的通知面>

## 已知的有意取舍（不是 bug）

- <如：「不支持 X，因为 Y」——写明白，防止后人当缺陷去「修复」>
