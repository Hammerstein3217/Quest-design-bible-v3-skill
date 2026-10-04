# Quest Design Bible

用于生成和评审游戏任务（Quest/Mission）流程的 Codex Skill。它先确认目标游戏已有的操作与表现形式，再设计任务节点、空间动线、情绪节奏和回溯条件。生成的设计案与评审报告均交付为可离线打开的单个 HTML 文件。

当前版本：**v3.2.0**。本次更新见 [CHANGELOG.md](CHANGELOG.md)。

## 能做什么

- **生成任务设计案**：按“定调 → 元素 → 结构 → 动线 → 节奏 → 工程校验”组织设计。任务流程图以单个 Step（玩家当前目标）或流程 Event（触发到一次状态变化）为单位；Info Event、Challenge Event 和 Act Block 写在节点内部。
- **自检与独立复核**：框架检查之外，目标玩家角色按实际游玩顺序推演信息、行动、情绪与记忆点，再对照设计目的；工程角色用触发路径核对状态、分支、事件顺序和恢复。主 agent 合并发现、说明取舍并复查修改影响。
- **评审已有方案**：分别判断任务场景与链接方式，选择适用检查项；报告分开呈现框架符合性、体验预期对比和工程风险，不以方法论标签代替玩家体验或工程结论。
- **校准具体游戏**：挑战只使用该游戏实际具备或明确拟新增的玩法；关键桥段匹配它能承载的对话、动画、镜头和场景状态。未知规则与制作资产会标明为待确认，不从游戏品类直接推定。

技能覆盖任务流程与叙事体验设计，不展开数值平衡、奖励和经济系统设计。

## 文件

```text
SKILL.md                       入口、模式路由与工作流
references/
  design-principles.md         设计原则与 Step/Event 拆分规则
  expression-precision.md      视角、操作反馈时序与表现精度校准
  output-templates.md          对外表达与 HTML 交付规范
  review-checklist.md          按任务场景和链接方式选用的检查项
  review-workflow.md           输入交接、双角色分工、合并与修改复查
  player-experience-review.md  目标玩家画像、顺序推演与设计目的对比
  flow-engineering-review.md   状态、可达性、分支与恢复复核
CHANGELOG.md                   版本更新说明
scripts/package_skill.py       生成可分发的 .skill 压缩包
dist/quest-design-bible-v3.2.0.skill
```

仓库根目录就是 Skill 目录。`dist/` 中的 `.skill` 是 ZIP 格式，内部只包含 `quest-design-bible/SKILL.md` 和七份 `references/` 文件；README、更新记录和打包脚本不进入运行时包。两个复核角色的正文已作为参考文件整合，不需要另装两个技能。

## 安装

直接从仓库安装到个人技能目录：

```bash
git clone https://github.com/Hammerstein3217/Quest-design-bible-v3-skill.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/quest-design-bible"
```

或者下载仓库中的 [`dist/quest-design-bible-v3.2.0.skill`](dist/quest-design-bible-v3.2.0.skill)，把它作为 ZIP 压缩包解压到 `${CODEX_HOME:-$HOME/.codex}/skills/`。解压后应存在 `quest-design-bible/SKILL.md`。已安装旧版本时，先备份本地修改，再用本仓库文件更新。

## 使用

- “为某款游戏设计一条任务线，并给出流程与关卡动线。”
- “评审这份任务设计，指出规则口径和节点衔接问题。”
- “从目标玩家的体验角度复核这段任务，按流程推演情绪与记忆点。”

生成模式的 HTML 页面首先呈现可点击的 Step/Event 流程图，随后是节点总览与详情、空间动线图和情绪曲线。检查过程只在自检摘要中出现，正文以玩家会看到、听到和操作的内容为主。

运行环境具备子代理工具并允许委派时，主 agent 可并行安排两个角色检查同一版方案；其他环境由主 agent 顺序切换角色。Skill 定义工作流程，不提供独立的 agent 服务或自动并行运行器。内部角色返回分析，最终 HTML 由主 agent 汇总交付。

已有目标玩家画像优先；有游戏或品类用户参考时可以按需补充资料。没有足够参考与画像时，会请用户提供目标玩家描述。角色扮演的反应是文字推演假设，不冒充实际试玩。

## 维护与验证

修改 `SKILL.md` 或 `references/` 后，运行：

```bash
python3 scripts/package_skill.py --version 3.2.0
python3 -m zipfile -t dist/quest-design-bible-v3.2.0.skill
```

Skill 的入口结构可用 Codex 的 `skill-creator` 中 `quick_validate.py` 检查。ZIP 校验只能确认文件完整；实际质量仍需用目标游戏的任务生成和评审案例检验。
v3.2.0 的两个角色已完成作者 review；本轮完成文件、引用与分发包验证，尚未增加真实任务的行为验证结果。

## 许可与来源

仅供学习与研究用途。框架理念归原作者所有。本仓库将其整理为供 AI Agent 使用的任务设计与评审流程。
