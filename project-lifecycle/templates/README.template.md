<!-- 用法：复制为项目根 README.md，替换所有 <尖括号> 槽位，删除本注释和槽位说明。
     分工契约：README 只管「是什么/怎么装/怎么跑/目录职责」。
     「怎么改/怎么修/什么不能碰」→ docs/experience-pack/，「现在什么状态」→ STATUS.md。别写串了。 -->

# <项目名> — <一句话说明这是什么>

> <2–3 句：解决什么问题、给谁用、核心思路。>
> 状态与下一步 → [STATUS.md](STATUS.md) · 修改/维护指南 → [docs/experience-pack/](docs/experience-pack/)

## 是什么 / 不是什么

- **是**：<它做什么，边界到哪>
- **不是**：<最容易被误认为的 1–2 个邻居，以及为什么不是>

## 安装 / 依赖

```bash
<真实可跑的安装命令——写之前先跑一遍验证>
```

<环境要求：语言版本 / 密钥或凭证放哪（只说位置，不贴内容）/ 外部服务>

## 怎么跑

```bash
<最常用的 1–3 条命令，每条一行注释说明产出什么>
```

<如有多种运行模式，用小节分开；每种给一条最小可跑示例。>

## 目录职责

| 目录/文件 | 职责（一行） |
|---|---|
| `<dir>/` | <只写这个目录管什么，不展开实现> |

## 关联文档

- 怎么改（变更流程）→ `docs/experience-pack/change-control.md`
- 出问题从哪查 → `docs/experience-pack/debugging-manual.md`
- 什么不能碰 → `docs/experience-pack/architecture-constraints.md`
- 什么算 done → `docs/experience-pack/acceptance-criteria.md`
- 立项规格 → `docs/DESIGN.md`
