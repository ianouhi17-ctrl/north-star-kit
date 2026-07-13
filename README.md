# north-star-kit — 让 Claude Code 不跑偏、不虚报"做完了"的工作流全家桶

给长期跟 Claude Code（或任何 agent CLI）协作的人：**四件套**，分别对付 agent 协作里最常见的四种翻车——

| 翻车方式 | 对付它的组件 | 形态 |
|---|---|---|
| 长会话越聊越偏，忘了最初要干嘛 | **charter-system**（North Star 横幅 hook） | UserPromptSubmit hook + 测试 |
| 跑偏了没人发现、没人裁决 | **realign**（对账 skill + CHARTER 模板 + 自主循环配方） | skill |
| agent 说"done"但根本没验证 | **done-contract**（完成契约） | skill |
| 项目烂尾、留不下可维护的沉淀 | **project-lifecycle**（6 阶段生命周期工作流） | skill + 工作流目录 |

四件互相咬合但**可单独用**：done-contract 完全独立；charter-system + realign 是一对；project-lifecycle 独立可用，与前两者在"立项时冻结 North Star"处衔接。

## 核心思想（一分钟版）

1. **每个 track 有且只有一条 North Star**——一句可判定完成的话，写进 `CHARTER.md`，冻结。hook 每轮把它注入会话（横幅），太久没对账就报警。
2. **自检者=漂移者**：判断"我们跑偏了吗"绝不让当前会话自己来——`/realign` spawn 一个**无会话历史的 judge subagent** 盲裁，用户终裁。
3. **"done"是要凭证据的**：done-contract 要求任务开工先写"什么算做完 + 用什么命令证明"，收工时逐条对账，禁止"看起来对了"。
4. **项目的终点是可维护的归档**，不是"代码能跑"：project-lifecycle 用 6 个带过关条件的 Phase 把项目从立项推到 GitHub 归档 + 经验包 + 三路交叉审校（事实/逻辑/可用性，三个互不可见的 agent 并行审）。

## 安装

前置：Claude Code；python3（hook 用）；建议同时安装 [superpowers](https://github.com/obra/superpowers) 技能集（project-lifecycle 的 WORKFLOW 里 `[sp]` 标记的步骤引用它，没有也能读懂流程，只是那些步骤要自己做）。

```bash
git clone <本仓库> ~/north-star-kit
cd ~/north-star-kit

# 1. 安装 skills（拷到你的 Claude Code skills 目录）
cp -r skills/done-contract skills/realign skills/project-lifecycle ~/.claude/skills/

# 2. 把 skill 里的 <KIT_PATH> 占位符替换成本仓库绝对路径
#    （skills/project-lifecycle/SKILL.md 里有两处）
sed -i '' "s|<KIT_PATH>|$HOME/north-star-kit|g" ~/.claude/skills/project-lifecycle/SKILL.md

# 3. 注册横幅 hook：把 charter-system/settings.example.json 的 hooks 段
#    合并进 ~/.claude/settings.json，同样替换 <KIT_PATH>

# 4. 验证 hook
cd charter-system && python3 -m pytest tests/   # 应 18 passed
```

## 使用（典型一天）

- 开新项目 → 对 Claude 说"立项"，project-lifecycle skill 接管，Phase 0 逼你写出目标/成功标准/**kill 条件**/边界。
- 正经干活约 3 轮后 → realign skill 起草 `CHARTER.md`（North Star 一句话 + 完成的定义），绑定后每轮横幅可见：
  `📍 主线(第14轮确认): 验证解析器 v2 全量正确率 ≥99% → SHIP/KILL · 第23轮 · 上次对账 9 轮前`
- 聊了 10 轮没对账 → 横幅自动 ⚠️，说"对账"或 `/realign`，无历史 judge 盲裁 🟢🟡🟠🔴。
- 任何任务收工 → done-contract 强制"证据先于结论"，没跑全量测试不许说 done。
- 工程收尾 → Phase 3 生成经验包 5 件套（变更控制/调试手册/故障复盘/架构约束/验收标准），Phase 4 三路审校，Phase 5 推 GitHub 归档。

## 目录

```
charter-system/          # 横幅 hook（charter_banner.py）+ 18 个测试 + settings 示例
skills/
  done-contract/         # 完成契约 skill（独立可用）
  realign/               # 对账 skill + CHARTER_TEMPLATE.md + LOOP_RECIPE.md（自主循环配方）
  project-lifecycle/     # 生命周期入口 skill（瘦路由）
project-lifecycle/       # 生命周期工作流本体：WORKFLOW.md + 模板 + 三路审校规程
```

## 设计要点（为什么长这样）

- **hook fail-open**：横幅代码任何异常都静默退出 0——横幅可以丢，会话不能断。CHARTER.md 对 hook 严格只读，全部可变状态在独立 sidecar 文件里（原子写）。
- **决策日志 append-only**：换线必须逐字记录旧 North Star + 转向理由；主线死了标 `📕[CLOSED]` 而不是删除——数月后重开目录，看到的是遗迹而不是复活的僵尸目标。
- **自主循环里 North Star 只读**：无人在场时 agent 自改目标是头号事故。judge 判 🟠🔴 → 停机浮出，等用户回来裁决（见 `skills/realign/LOOP_RECIPE.md`）。
- **文档分工契约**：README（是什么/怎么跑）、经验包（怎么改/怎么修）、STATUS（现在什么状态）三者互链不互抄——重复是文档腐烂的第一因。

## 可插拔的留白

本套件从作者的私有工作区抽象而来，两处故意留白、接你自己的东西：

- **领域 playbook**：各处「引用你的领域 playbook」指你所在领域的方法论手册（研究口径、假设开题/闭案纪律等）。没有就忽略这些句子，流程本身域无关。
- **项目注册表**：各处「注册表」指跨项目的状态总览（一个 PROJECTS.md 就够）。没有就只用各项目自己的 STATUS.md。

## License

MIT
