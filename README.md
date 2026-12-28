# Mobbin 竞品 UI 调研

给 Codex 或 Claude Code 一个产品问题和可用的界面素材，生成一份中文 HTML 调研报告。适合比较同一任务的不同做法，例如用户用完免费额度时，哪些入口能帮助他们继续任务。

> 我们在做一款 AI 助手。请使用 mobbin-competitor-research，比较 ChatGPT、Grok 和 Manus 的会员购买入口。网页与手机分开看。只用我放在「素材」里的截图，优先告诉我应该先试哪个入口、为什么、怎么判断有效。

## 第一次用

1. 解压仓库，双击「使用指南.html」，填写产品背景、要做的决定和允许的素材来源。页面只生成指令。
2. 在 Codex 或 Claude Code 中打开解压目录，粘贴指令。只用自己的截图时，无需连接 Mobbin。新建「素材」目录，每条流程用单独的子目录，比如「素材/产品甲（iOS）/01.png」。按实际顺序编号，不同版本分开。
3. 打开生成的「index.html」。点结论看做法，点局部图查原图和来源。导出 PDF 时会包含全部产品。

需要 Python 3.10 或更新版本。导入本机截图、拼图和打码需要 ffmpeg。在线查询需要自己接入并授权 [Mobbin MCP](https://docs.mobbin.com/mcp/introduction)。这是独立工具，与 Mobbin 官方无隶属关系。

## 报告里有什么

| 章节 | 能回答的问题 |
|---|---|
| 调研结论 | 优先试什么，什么结果会改变选择？ |
| 竞品对比 | 同一阶段各家差在哪，跨端是否一致？ |
| 设计分析 | 每种做法可能解决什么问题，要付出什么代价？ |
| 竞品完整流程 | 有哪些原图和可核对的步骤，哪些还没拍到？ |

跨端表格包含相同的 4 家或更多产品时可多选联动。只有单张截图时只分析可见状态。历史报价仅供理解当时的交互，不能代替当前购买页。工具检查引用和顺序，原文、截图版本、设计动机仍需人工判断。

## 长期安装

将整个 [mobbin-competitor-research](mobbin-competitor-research/) 目录放进 Codex 的 `~/.agents/skills/` 或 Claude Code 的 `~/.claude/skills/`，重开会话后按名称调用。已有同名目录时先备份。

## 资料与隐私

- 只使用有权使用的资料。先移除隐私再交给模型。报告内嵌截图，分享前检查授权和遮挡效果。不要上传原图、项目资料、缓存或生成报告。
- [字段示例](mobbin-competitor-research/references/report.md)使用虚构内容。运行 `python3 -m unittest discover -s tests` 可在本机复测，无需联网。完整导入测试需要 ffmpeg。
- 方法参考包括 [Mobbin 官方检索](https://github.com/mobbin/skills)、[NN/g 对比表](https://www.nngroup.com/articles/comparison-tables/)、[GOV.UK 研究分析](https://www.gov.uk/service-manual/user-research/analyse-a-research-session) 和 [Anthropic 的 Skill 评估](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)。
