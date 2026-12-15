# Quest Design Bible

用于生成、打磨和评审游戏任务流程的 Codex Skill。当前版本 **v3.3.0**。保留六层设计框架、玩家体验与工程复核。新版本先设计一段能实际走通的戏，再整理成可连续阅读的任务案。

## 先看一段

[《散场灯》完整示例数据](examples/house-lights.json) 有两条可走的路径。玩家在拆除前夜把老剧场最后一卷胶片送交档案馆，可以直接取片，也可以先替放映员放一场。

> 船钻进桥洞，银幕全黑了。雨声里还能听到机器在转。灯就在手边。
>
> 这时开灯，第三排的白工装先亮起来。老周笑了一声，“我头一回也开早了。”
>
> 如果等一等，尽头的一小块水光会慢慢铺满银幕。船尾挤着一排穿白工装的年轻人，底下才出了第一行字。现在开灯，银幕上的人淡下去，第三排还剩一个。

玩家要判断电影有没有结束。机器声给了依据，场灯和座位给了回应。早开灯不会判失败，直接送走胶片也有对应的对白。制作说明再交代时序、条件和资源替代方案。

在仓库根目录用 Python 3.8 或更新版本生成示例，无需第三方依赖。

```bash
python3 scripts/render_quest.py examples/house-lights.json house-lights.html
```

## 怎么用

- **设计流程**　“根据这张平面图和故事大纲设计十分钟支线。只能用走、看、交谈和拿放，优先让玩家自己发现角色说谎。给完整稿。”
- **局部打磨**　“只改 S03 到 S05，保留结局。现在像连续交三次道具，能不能让第二次交付改变我对委托人的判断？只发改完的段落。”
- **制作交接**　“按这套项目模板补齐提前到达、漏听、重复触发和重进场景的处理，现有美术资产不能增加。”
- **专项复核**　“从后门先拿到关键物品再接任务，会错过哪段信息？请按玩家实际顺序走一遍。”

完整任务案默认导出离线 HTML。流程正文、分支跳转与可折叠制作说明共用节点 ID。按需要追加空间关系、分路径节奏和验证点。指定格式、篇幅与项目模板优先。仅作讨论时直接回复。

已有方案评审先给影响和证据，再给最小修改、代价与验证办法。玩家推演与工程复核可按运行条件分别委派或顺序完成。文字推演不能证明实际试玩效果。技能不展开数值平衡、奖励和经济系统设计。

## 安装

从本版本下载 [quest-design-bible-v3.3.0.skill](dist/quest-design-bible-v3.3.0.skill)。它是 ZIP 格式，解压后将完整的 `quest-design-bible` 文件夹放入 Codex 的技能目录。更新前请保留自定义改动。也可将本版本的仓库根目录作为 Skill 目录。

运行包包含入口、九份参考、HTML 模板与排版脚本。阅读与评审不依赖 Python。样例、测试、版本记录和打包脚本只保留在仓库。

## 目录与验证

- [入口](SKILL.md) 决定范围、工作方式与交付。
- [桥段设计](references/playable-scenes.md) 示范如何将人物、空间、信息差和操作放到同一段流程中。
- [设计原则](references/design-principles.md) 与 [表现精度](references/expression-precision.md) 保留原有框架及项目校准。
- [交付规范](references/output-templates.md) 与 [排版说明](references/rendering.md) 说明阅读层次和可选工具。
- [检查清单](references/review-checklist.md)、[复核流程](references/review-workflow.md)、[玩家体验](references/player-experience-review.md) 和 [工程复核](references/flow-engineering-review.md) 分开检验体验意图与逻辑可达性。
- [行为试题](tests/scenarios.md) 用于在新会话里比较不同版本的实际产物。[更新记录](CHANGELOG.md) 说明版本差异。

```bash
python3 -B -m unittest discover -s tests -v
python3 scripts/package_skill.py --version 3.3.0
python3 -m zipfile -t dist/quest-design-bible-v3.3.0.skill
```

自动检查覆盖数据结构、连接、引用、文本转义与运行包文件清单。它不能判断自然语言条件是否矛盾、操作是否有趣、画面是否可见或时长是否达标。

## 许可与来源

仅供学习与研究用途。框架理念归原作者所有。本仓库将其整理为供 AI Agent 使用的任务设计与评审流程。
