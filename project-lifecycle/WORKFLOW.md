# WORKFLOW — 项目全生命周期主流程（可复用 plan）

> 任何新项目从这里走一遍：**Phase 0 立项 → 1 结构 → 2 工程 → 3 经验包 → 4 三路审校 → 5 归档维护**。
> 每个 Phase 都有「产出」和「过关条件」——没过关不进下一阶段。
> 通用 SDLC 步骤一律引用 superpowers 技能（标 `[sp]`），本文只写流程骨架和判定标准，不重写它们。
> 研究类项目：Phase 0/2/3/4 各自有领域增量，走到时链接你的领域 playbook 对应章节（没有可忽略）。

---

## Phase 0 · 立项（想清楚再动手）

**做什么**
1. 定项目根目录：默认 `<你的项目根>/<项目名>/`（与你的项目注册体系同根；用户另有指定除外），后续所有产出都在此目录下。
2. 先过 `[sp] brainstorming`：目的、约束、成功标准，一次问一个问题想清楚。
3. 写 `docs/DESIGN.md`（立项规格），必须回答四件事：
   - **目标一句话**：这个项目做成了是什么样。
   - **成功标准**：可验证的 2–4 条（能打勾，不是形容词）。
   - **kill 条件**：出现什么信号就停/证伪（没有 kill 条件的项目会烂尾）。
   - **边界**：是什么 / 不是什么（点名它「不是」的最近邻居，防止范围爬行）。
4. 判断项目规模：如果描述里出现多个可独立交付的子系统，先拆子项目，每个子项目独立走本 WORKFLOW。
5. **半路项目接入**（已有 SPEC/设计文档但没走过本流程）：不重写——写一份**薄 DESIGN.md 对照表**：逐项映射 SPEC 对应章节，只补 Phase 0 四件事里缺的（常见缺 kill 条件），并当场核实 SPEC 的关键事实断言（state 文件/路径/数字）——上游 SPEC 自己也可能带假出处（真实案例：一份上游 SPEC 自称的统计种子出处，被三路审校证伪，下游经验包已经照抄了才被抓住）。

**产出**：`docs/DESIGN.md`
**过关条件**：四件事全有；用户对设计说了「可以」。

---

## Phase 1 · 结构（README + 分仓）

**做什么**
1. 用 `templates/README.template.md` 写项目 README —— 只写「是什么/怎么装/怎么跑」，**不写**「怎么改/怎么修」（那是 Phase 3 经验包的活，分工契约见下）。
2. 用 `templates/STATUS.template.md` 建 STATUS.md；如你维护跨项目注册表，同时在注册表登记一行。
3. **分仓判定**——默认单仓多模块，仅当命中以下任一才拆独立仓库：

| 拆仓触发条件 | 例子 |
|---|---|
| 独立部署节奏（一部分天天发版，一部分几乎不动） | 在线服务 vs 数据管道 |
| 独立权限/可见性（有人只能看其中一部分） | 私有核心 vs 可公开工具 |
| 跨项目复用（第二个项目也要用它） | 通用框架、共享模板 |
| 生命周期独立（母项目死了它还要活） | 沉淀出来的库 |

   都不命中 → 单仓，按功能分顶层目录（`src/` `data/` `docs/` `scripts/`），每个目录在 README 里一行说清职责。命中 → 每个子仓自己走一遍本 WORKFLOW（简化规则：Phase 0 可并入母项目 DESIGN.md 一节、Phase 2 按子仓规模裁剪，但 README + 经验包 + 三路审校三件不可省）。

**文档分工契约（防重复的铁律，后面所有 Phase 都遵守）**

| 文档 | 只回答 | 绝不写 |
|---|---|---|
| README.md | 是什么、怎么装、怎么跑、目录职责 | 变更流程、调试配方、内部约束 |
| 经验包 5 件套 | 怎么改、怎么修、怎么验、什么不能碰 | 项目简介、安装步骤 |
| STATUS.md | 现在什么状态、下一步、卡在哪 | 任何会过期写死的方法论 |

**产出**：README.md · STATUS.md · 仓库骨架 ·（可选）注册表登记行
**过关条件**：README 不含「怎么改」内容；分仓判定有明确结论（写在 DESIGN.md 或 README）。

---

## Phase 2 · 工程（写代码/做内容）

**做什么**
1. `[sp] writing-plans`：把 DESIGN.md 拆成带验证点的实现计划。
2. 需要隔离时 `[sp] using-git-worktrees`。
3. 实现循环：`[sp] test-driven-development`（先测后码）→ 卡住了 `[sp] systematic-debugging`（先根因后修）。
4. 阶段收尾：`[sp] verification-before-completion`（证据先于「做完了」）→ `[sp] requesting-code-review` → `[sp] finishing-a-development-branch`。
5. **边做边攒经验包原料**：过程中每次踩坑/发现约束/定下参数，随手记进 `docs/notes.md`（一行一条，带日期）——这是 Phase 3 的原料，避免结项时凭记忆编（编造 = 事实审校最常见 CRITICAL 来源）。

**产出**：可运行、有测试的工程本体 + `docs/notes.md` 原料
**过关条件**：verification-before-completion 过了（有运行证据，不是断言）。

---

## Phase 3 · 经验包（批量生成 5 件套）

**做什么**：工程收尾后，从 `templates/experience-pack/` 批量实例化 5 件套到项目的 `docs/experience-pack/`：

| # | 文档 | 只回答一件事 |
|---|---|---|
| 1 | change-control.md | 「我要改 X，走什么流程、要重验什么？」 |
| 2 | debugging-manual.md | 「出了怪现象 Y，从哪查起？」 |
| 3 | incident-postmortem.md | 「这次翻车怎么复盘、怎么防复发？」（含登记册） |
| 4 | architecture-constraints.md | 「什么不能碰、为什么、违反了会怎样？」 |
| 5 | acceptance-criteria.md | 「什么算 done / 可交付？」 |

**硬性要求（模板 frontmatter 强制，缺一即审校 CRITICAL）**：
- `scope:` 适用边界——本文档管到哪为止。
- `no-go:` 禁用场景——什么情况**禁止**按本文档办（防止规则被套用到不适用处）。
- `links:` 关联文档——`upstream` 只放上游事实源（DESIGN/README），兄弟经验包放 `siblings`，**只链接不复制**。
- `readme-division:` 与 README 的一句话分工声明。

> 本表是四要素的**唯一定义处**——其他文档只引用名字，不重复定义。模板 frontmatter 另带一个 `doc:` 标识键，不属四要素。

**写法纪律**：
- 内容来源 = `docs/notes.md` 原料 + 真实代码/提交记录。**不许凭记忆写具体路径、命令、数字**——写之前去仓库里核一遍（这直接决定 Phase 4 事实审校的通过率）。
- 项目没发生过的事不硬编：postmortem 没有事故就只放模板+空登记册，不编案例。
- **旧项目补沉淀**（项目没走过 Phase 0/2，缺 DESIGN.md / notes.md）：先补一份最小 DESIGN.md（目标/成功标准/kill 条件/边界，按现状回填并标注「回填 <日期>」）；notes.md 原料用 `git log` + 现状盘点代替。缺原料时去挖，不去编。
- 领域专属口径（如研究项目的数据/统计纪律）直接引用你的领域 playbook 对应章节，本地只写本项目特有的部分。

**产出**：`docs/experience-pack/` 5 件套
**过关条件**：5 件 frontmatter 四要素齐；抽查 3 条具体断言能在仓库里找到出处。

---

## Phase 4 · 三路交叉审校（上线前的门）

**做什么**：按 `review/three-way-review.md` 规程（如你的领域 playbook 自带审校规程且含领域事实源，可直接用那份），**并行发 3 个互不可见的 agent**（`[sp] dispatching-parallel-agents`）：

| 路 | 只问一件事 | 抓什么 |
|---|---|---|
| ① 事实校验（防幻觉） | 每个具体断言在真实文件/数据里成立吗？ | 编造的路径/命令/数字；引用不存在的文件 |
| ② 逻辑校验（查冲突） | 文档之间、文档与上位事实源之间有矛盾吗？ | 规则打架、循环引用、口径不一 |
| ③ 可用性校验（验触发） | 新 session 的 agent 照着能触发、能执行吗？ | 触发条件模糊、决策树走不通、四要素缺失、与现有文档重复 |

收敛：主 agent 汇总去重 → 按 `[sp] receiving-code-review` 逐条 RESTATE→VERIFY→EVALUATE→RESPOND → 每条标 **fixed / skipped(附理由) / no-change-needed**。

**产出**：findings 处置清单（可以就写在 PR/commit message 或 docs/notes.md）
**过关条件**：CRITICAL / IMPORTANT 全处置；站不住的 finding 有书面 push-back 理由。

---

## Phase 5 · 归档 + 维护回路（GitHub 仓库）

**首次归档**
```bash
git init && git add -A && git commit
gh repo create <项目名> --private --source=. --push   # 要公开就去掉 --private
```
- 敏感物检查后再推：密钥/token/个人数据不入库（用 .gitignore + 推前 `git diff --staged` 扫一眼）。
- 推完在 STATUS.md 记下 repo URL；如你维护跨项目注册表，同步登记行（保持单一写入口，不多处手改）。

**日后维护回路（每次维护都走这个循环）**
```
1. 取最新: git pull（本地在）/ gh repo clone（本地不在）
2. 定位:   先读 README(是什么) → experience-pack/(怎么改怎么修) → STATUS.md(现在状态)
           —— 不要从裸代码开始逆向
3. 改动:   按 change-control.md 的分级走流程；翻车了按 incident-postmortem.md 复盘
4. 增量审校: 只对本次 diff 涉及的文档跑三路（规模小可合并为单 agent 三问）
5. 回推:   commit + push；状态变了同步 STATUS/注册表
```

**过关条件**：GitHub 上能看到仓库；一个全新 session 只凭 repo URL 能完成一次维护改动。

---

## 快速参考：全流程产出清单

```
docs/DESIGN.md                      ← Phase 0
README.md · STATUS.md · 仓库骨架    ← Phase 1
工程本体 + docs/notes.md            ← Phase 2
docs/experience-pack/ 5 件套        ← Phase 3
findings 处置清单                    ← Phase 4
GitHub 仓库 + 维护回路               ← Phase 5
```
