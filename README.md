# Mobbin 竞品 UI 调研 · Competitive UI Research

[中文](#中文) · [English](#english)

## 中文

给 Codex 或 Claude Code 一个产品问题，用 Mobbin 或自己的截图比较各家如何完成同一项任务。你会得到一份可离线阅读的中文 HTML 报告。点结论看设计分析，点局部图核对完整界面和来源。

> 我们在做一款 AI 助手。请用 mobbin-competitor-research 比较 ChatGPT、Grok 和 Manus 的会员入口。只用「素材」里的截图，网页和手机分开看。用户用完免费额度时，先试哪种升级提示？为什么？怎么判断它有没有用？

### 第一次使用

1. 下载并解压仓库，在浏览器打开 [使用指南.html](使用指南.html)。填写产品背景、要做的决定和允许的资料来源，复制生成的指令。
2. 如果用自己的截图，在解压目录新建 `素材` 文件夹。每条流程单独建一个子目录，例如 `素材/产品甲（iOS）/01.png`。按实际操作顺序编号，不同版本分开存放。
3. 在 Codex 或 Claude Code 中打开解压目录，粘贴指令。试用无需全局安装。报告生成后打开 `index.html`。

需要 Python 3.10 或更高版本。导入本地截图、拼图和打码需要 ffmpeg。只用自己的截图时无需 Mobbin 账号。在线查图需要自行接入并授权 [Mobbin MCP](https://docs.mobbin.com/mcp/introduction)。这是独立开发的工具，与 Mobbin 官方无隶属关系。

### 报告能回答什么

| 章节 | 关键问题 |
| --- | --- |
| 调研结论 | 优先试什么？什么结果会让我们改变选择？ |
| 竞品对比 | 在同一步，各家做法有什么差异？网页和手机一致吗？ |
| 设计分析 | 每种做法可能解决什么问题？适合谁？代价是什么？ |
| 竞品完整流程 | 哪些步骤有原图支持？哪些还没拍到？ |

各表包含相同的 4 家或更多产品时，可以多选筛查。点击「显示全部」恢复配图。导出 PDF 始终包含全部产品。单张截图只能说明当时可见的状态，历史报价仅供理解当时的交互。脚本检查引用和步骤顺序，原文、版本和设计动机仍需人工判断。

### 重复使用与隐私

- 把整个 [mobbin-competitor-research](mobbin-competitor-research/) 目录复制到 Codex 的 `~/.agents/skills/` 或 Claude Code 的 `~/.claude/skills/`。若有同名目录先备份。重开会话后按名称调用。
- 只用有权使用的资料。交给模型前移除敏感信息。报告内嵌截图，分享前核对授权和遮挡效果。不要将截图、项目资料、缓存或生成报告提交到仓库。
- [字段示例](mobbin-competitor-research/references/report.md)使用虚构数据。在仓库根目录运行 `python3 -m unittest discover -s tests` 即可离线测试。完整导入测试需要 ffmpeg。

[English ↓](#english)

---

## English

Give Codex or Claude Code a product question and compare how different apps handle the same task using Mobbin or your own screenshots. The skill produces one offline HTML report **in Chinese**. Follow a finding to the design analysis, then open a cropped image to see the full screen and its source.

> We’re building an AI assistant. Use mobbin-competitor-research to compare where ChatGPT, Grok, and Manus offer upgrades. Use only the screenshots in the 素材 folder. Compare web and mobile separately. When users reach the free limit, which upgrade prompt should we test first, why, and how would we know it works?

### Quick start

1. Download and unzip the repository. Open [使用指南.html](使用指南.html) in your browser and select **English**. Describe your product, the decision you need to make, and which sources the assistant may use. Copy the generated prompt.
2. For local screenshots, create a folder called `素材` in the extracted directory. Use a separate subfolder for each flow, such as `素材/App A (iOS)/01.png`. Number screenshots in the order the steps occurred and keep versions separate.
3. Open the extracted directory in Codex or Claude Code and paste the prompt. You can try the skill without installing it globally. Open `index.html` when the report is ready.

You need Python 3.10 or later. Importing local screenshots, making contact sheets, and masking sensitive areas require ffmpeg. You can use your own screenshots without a Mobbin account. Online search requires an authorized [Mobbin MCP connection](https://docs.mobbin.com/mcp/introduction). This is an independent project with no affiliation to Mobbin.

### What the report covers

| Section | Questions it answers |
| --- | --- |
| 调研结论 · Findings | What should we test first? What result would change our recommendation? |
| 竞品对比 · Comparison | How do products differ at the same step? What changes between web and mobile? |
| 设计分析 · Design analysis | What problem might each design solve, for whom, and at what cost? |
| 竞品完整流程 · Product flows | Which steps can we verify from the screenshots? What’s missing? |

When the tables cover the same four or more products, you can filter them together. Select **显示全部** to restore the full view with images. PDF exports include all products. A single screenshot supports only the state it shows, and historical prices illustrate the interface at the time of capture. The scripts check references and step order. Review the original wording and version labels yourself, and treat design intent as a hypothesis.

### Reuse and privacy

- Copy the entire [mobbin-competitor-research](mobbin-competitor-research/) directory into `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. Back up any existing copy first. Start a new session and call the skill by name.
- Use materials you have permission to use. Remove sensitive details before sharing them with a model. Reports embed screenshots, so check permissions and redactions before sharing. Keep screenshots, project data, caches, and generated reports out of the repository.
- The [example schema](mobbin-competitor-research/references/report.md) uses fictional data. Run `python3 -m unittest discover -s tests` from the repository root to test offline. The full import test requires ffmpeg.

[中文 ↑](#中文)

---

### 方法参考 · References

[Mobbin Skills](https://github.com/mobbin/skills) · [NN/g](https://www.nngroup.com/articles/comparison-tables/) · [GOV.UK](https://www.gov.uk/service-manual/user-research/analyse-a-research-session) · [Anthropic Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)
