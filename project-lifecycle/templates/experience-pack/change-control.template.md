<!-- 用法：复制为项目 docs/experience-pack/change-control.md，填槽位。
     frontmatter 四要素（scope/no-go/links/readme-division）缺一 = 三路审校 CRITICAL。 -->
---
doc: change-control
scope: <适用边界：本文档管本项目哪些东西的变更——代码/参数/配置/接口/文档，管到哪为止>
no-go: <禁用场景：什么变更不适用本流程——如一次性实验脚本、scratch 目录、尚未冻结的原型期>
links:
  upstream: [../DESIGN.md, ../../README.md]
  siblings: [architecture-constraints.md, acceptance-criteria.md]
readme-division: README 管「怎么跑」；本文管「怎么改」。改完怎么算改对了 → acceptance-criteria.md。
---

# 变更控制 — <项目名>

> 回答一件事：「我要改 X，走什么流程、要重验什么？」

## 变更分级

| 级别 | 定义 | 例子（本项目的） | 流程 |
|---|---|---|---|
| **Class 1 无害** | 不改变任何行为：注释、格式、文档措辞 | <例> | 直接改，commit 说明即可 |
| **Class 2 行为变更** | 改变输出/行为但不破坏对外契约 | <例：调参数、换实现> | 走下方「Class 2 流程」 |
| **Class 3 契约变更** | 破坏接口/数据格式/被依赖的约束 | <例：改 state 文件 schema> | 走下方「Class 3 流程」+ 必须更新 architecture-constraints.md |

## Class 2 流程

1. 改之前：写一行「为什么改 + 预期效果」（commit message 或 notes.md）。
2. 改之后必须重验：<本项目的最小重验集——哪些测试/哪个命令/对比什么输出>
3. <项目特有纪律，如有。研究类项目：参数纪律/no-optimization 引用你的领域 playbook，不复制>

## Class 3 流程

1. 先列出所有依赖方：<本项目谁依赖这个契约——下游脚本/cron/其他仓库>
2. 同步更新 `architecture-constraints.md` 里对应的约束条目。
3. 全量重验：<本项目的全量验证命令/清单>
4. 变更记录追加到下方登记册。

## 冻结项（改这些 = 自动 Class 3）

- <本项目预注册/冻结的参数、schema、接口列表；没有就写「暂无」>

## Class 3 变更登记册

| 日期 | 改了什么 | 为什么 | 重验证据 |
|---|---|---|---|
| | | | |
