# Quest Design Bible

用于生成和评审游戏任务（Quest/Mission）流程的 Codex Skill。它先确认目标游戏已有的操作与表现形式，再设计任务节点、空间动线、情绪节奏和回溯条件。生成的设计案与评审报告均交付为可离线打开的单个 HTML 文件。

当前版本：**v3.1.0**。本次更新见 [CHANGELOG.md](CHANGELOG.md)。

## 能做什么

- **生成任务设计案**：按“定调 → 元素 → 结构 → 动线 → 节奏 → 工程校验”组织设计。任务流程图以单个 Step（玩家当前目标）或流程 Event（触发到一次状态变化）为单位；Info Event、Challenge Event 和 Act Block 写在节点内部。
- **评审已有方案**：先分别判断任务场景（开放区域或独立关卡）与链接方式（步进型或事件型），再选用适用检查项。报告给出证据、通过/警告/不通过结论，以及可执行的修改建议。
- **校准具体游戏**：挑战只使用该游戏实际具备或明确拟新增的玩法；关键桥段匹配它能承载的对话、动画、镜头和场景状态。未知规则与制作资产会标明为待确认，不从游戏品类直接推定。

技能覆盖任务流程与叙事体验设计，不展开数值平衡、奖励和经济系统设计。

## 文件

```text
SKILL.md                       入口、模式路由与工作流
references/
  design-principles.md         设计原则与 Step/Event 拆分规则
  output-templates.md          对外表达与 HTML 交付规范
  review-checklist.md          按任务场景和链接方式选用的检查项
CHANGELOG.md                   版本更新说明
scripts/package_skill.py       生成可分发的 .skill 压缩包
dist/quest-design-bible-v3.1.0.skill
```

仓库根目录就是 Skill 目录。`dist/` 中的 `.skill` 是 ZIP 格式，内部只包含 `quest-design-bible/SKILL.md` 和三份 `references/` 文件；README、更新记录和打包脚本不进入运行时包。

## 安装

直接从仓库安装到个人技能目录：

```bash
git clone https://github.com/Hammerstein3217/Quest-design-bible-v3-skill.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/quest-design-bible"
```

或者下载仓库中的 [`dist/quest-design-bible-v3.1.0.skill`](dist/quest-design-bible-v3.1.0.skill)，把它作为 ZIP 压缩包解压到 `${CODEX_HOME:-$HOME/.codex}/skills/`。解压后应存在 `quest-design-bible/SKILL.md`。已安装旧版本时，先备份本地修改，再用本仓库文件更新。

## 使用

- “为某款游戏设计一条任务线，并给出流程与关卡动线。”
- “评审这份任务设计，指出规则口径和节点衔接问题。”

生成模式的 HTML 页面首先呈现可点击的 Step/Event 流程图，随后是节点总览与详情、空间动线图和情绪曲线。检查过程只在自检摘要中出现，正文以玩家会看到、听到和操作的内容为主。

## 维护与验证

修改 `SKILL.md` 或 `references/` 后，运行：

```bash
python3 scripts/package_skill.py --version 3.1.0
python3 -m zipfile -t dist/quest-design-bible-v3.1.0.skill
```

Skill 的入口结构可用 Codex 的 `skill-creator` 中 `quick_validate.py` 检查。ZIP 校验只能确认文件完整；实际质量仍需用目标游戏的任务生成和评审案例检验。

## 许可与来源

仅供学习与研究用途。框架理念归原作者所有。本仓库将其整理为供 AI Agent 使用的任务设计与评审流程。
