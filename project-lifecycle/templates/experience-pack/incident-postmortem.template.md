<!-- 用法：复制为项目 docs/experience-pack/incident-postmortem.md。
     项目还没出过事故时：保留模板 + 空登记册即可，不许编造案例充数。 -->
---
doc: incident-postmortem
scope: <适用边界：什么算本项目的「事故」——如产出错误结果、丢数据、生产任务连续失败、错误决策被执行>
no-go: <禁用场景：什么不立案——如一次性的环境抖动已自愈、开发期的普通 bug（那走 debugging-manual）>
links:
  upstream: [../DESIGN.md]
  siblings: [debugging-manual.md, change-control.md, architecture-constraints.md]
readme-division: README 不涉及故障；本文管「翻车后怎么复盘、怎么防复发」。防复发措施若成为硬约束 → 写入 architecture-constraints.md。
---

# 故障复盘 — <项目名>

> 回答一件事：「这次翻车怎么复盘、怎么防复发？」复盘的产出必须落到**机制**（约束/测试/流程），不能落到「下次小心」。

## 单次复盘模板（每次事故复制一份填）

```markdown
### INC-<编号> · <一句话标题> · <YYYY-MM-DD>

**影响**：<坏了什么、影响面、持续多久>
**时间线**：<发现 → 定位 → 止血 → 修复，各自时间点>
**根因**：<真根因，不是表层症状；用 systematic-debugging 的标准——能解释全部现象>
**为什么没被拦住**：<哪道防线（测试/审校/约束）本应拦住但没有>
**修复**：<改了什么，commit/PR>
**防复发（必须至少一条落到机制）**：
- [ ] <新增测试 / 新增 architecture-constraints 条目 / 改 change-control 分级 / 新增 debugging-manual 配方>
**回写**：debugging-manual 症状表已增补？ constraints 已更新？ <是/否+链接>
```

## 事故登记册

| 编号 | 日期 | 标题 | 根因一句话 | 防复发落点 |
|---|---|---|---|---|
| | | | | |

## 复盘纪律

- 24–48h 内写完，拖久了时间线就是编的。
- 无指责（blameless）：问「哪道防线缺失」，不问「谁的错」。
- 同一根因第二次出现 = 上次防复发措施失效，必须升级机制而不是重写一遍。
