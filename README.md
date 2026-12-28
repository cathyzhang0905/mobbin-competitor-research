# Mobbin 竞品 UI 调研 · Competitive UI Research

[中文](#中文)　·　[English](#english)　·　[快速试用](#用两张图试一次)　·　[Quick start](#try-it-with-two-screenshots)

## 中文

**把几家产品的截图放在一起，决定下一版先试哪种交互。**

在 Codex 或 Claude Code 里说出你的产品问题。这个 Skill 会用你提供的截图或获授权的 Mobbin 资料，比较各家在同一步的做法，生成一份能离线看的中文 HTML 报告。点开结论看分析，再点局部图核对原图和来源。

### 免费额度用完，要告诉用户什么时候恢复吗？

下面是用虚构界面写的报告节选。

> **建议**　如果恢复时间可预测，先试在升级按钮旁写出具体时间。
>
> | 产品 | 用户看到的提示 | 可见操作 |
> | --- | --- | --- |
> | 甲 | 今日额度已用完 | 升级 |
> | 乙 | 今日额度已用完，明早 9 点恢复 | 升级 |
>
> **判断**　明确时间可能让愿意等的用户更容易安排下一次使用。如果额度会浮动，承诺具体时间可能误导用户。
>
> **验证**　只改提示文案，让两组用户说出何时能继续免费使用。若答对的人没有增加，先不推广。

报告固定分为 **调研结论 → 竞品对比 → 设计分析 → 竞品完整流程**。截图能证实界面写了什么。设计意图和实际效果需要另外验证。

### 用两张图试一次

准备好 Codex 或 Claude Code、Python 3.10+ 和 ffmpeg。只用自己的截图，免装全局 Skill，也无需 Mobbin 账号。

1. 在 GitHub 点 **Code → Download ZIP**，解压。找到包含 `mobbin-competitor-research` 子文件夹的目录，在这里新建 `素材`。
2. 选两个产品，各放一张同一平台、同一状态的脱敏截图。例如 `素材/产品甲（iOS）/01.png` 和 `素材/产品乙（iOS）/01.png`。把产品甲、乙换成实际名称。
3. 在 AI 工具中打开解压目录，复制下面这段话。生成后用浏览器打开 `index.html`，试着从建议找到两张原图。

```text
先读 mobbin-competitor-research/SKILL.md。只用「素材」里的截图，禁止联网搜索。
我们在做 AI 助手。免费额度用完时，要不要写明恢复时间？比较提示原文和可见操作。
只描述有图的状态。给出先试的方案、适用条件和放弃它的标准。
按内置四节模板生成一份中文 HTML 报告，结论能追到原图。
```

**想换题目？** 用浏览器打开解压后的 `使用指南.html`。选「10 家 AI 会员定价」「搜索无结果」或自定义问题，改好后复制指令。指南只在本机生成指令，实际调研在 AI 工具里完成。

<details>
<summary>什么时候用 Mobbin 官方 Skills？</summary>

找页面、查流程或改版一张界面，可以从 [Mobbin 官方 Skills](https://github.com/mobbin/skills) 开始。要把网页、iOS 和 Android 的会员入口放进同一份报告，按任务比较差异并提出验证方案，用这个 Skill。两个项目相互独立。

在线查图需另行接入并授权 [Mobbin MCP](https://docs.mobbin.com/mcp/introduction)。要核对现行价格，请在指南中允许查官方资料。旧截图只说明当时的界面。

</details>

<details>
<summary>如何核对流程、保护隐私？</summary>

每条流程单独建文件夹，按操作顺序编号。平台、版本和不同案例分开存放。比较点击前后时，两种状态都要有图。脚本会检查引用和顺序，仍需人工复核原文、金额和版本。

只用有权使用的资料。交给模型前去掉敏感信息。报告内嵌原图，分享前再检查一次。不要把截图、报告或缓存提交到仓库。

</details>

<details>
<summary>如何长期安装或测试？</summary>

把整个 [mobbin-competitor-research](mobbin-competitor-research/) 文件夹复制到 Codex 的 `~/.agents/skills/` 或 Claude Code 的 `~/.claude/skills/`，有同名目录先备份。重开会话后按名称调用。

[报告字段与最小示例](mobbin-competitor-research/references/report.md)使用虚构数据。在仓库根目录运行 `python3 -m unittest discover -s tests`，完整导入测试需要 ffmpeg。

</details>

---

## English

**Compare the same moment across products and decide which interaction to test first.**

Give Codex or Claude Code a product question and your screenshots, or connect an authorized Mobbin account. The skill produces one offline HTML report **in Chinese**. Follow a finding to the analysis, then open a detail to check the full screen and its source.

### Should a usage limit message say when free access returns?

This translated excerpt uses fictional screens.

> **Recommendation**　If the reset time is predictable, test showing it next to the upgrade button.
>
> | Product | Message | Visible action |
> | --- | --- | --- |
> | A | You’ve used today’s free allowance. | Upgrade |
> | B | You’ve used today’s free allowance. It resets tomorrow at 9 AM. | Upgrade |
>
> **Reasoning**　An exact time may help people plan when to return. If the reset time varies, a precise promise could mislead them.
>
> **Test**　Change only the message. Ask each group when they can use the product for free again. Hold off on rollout if the share of correct answers doesn’t increase.

Every report follows the same order. **Findings → Comparison → Design analysis → Product flows.** Screenshots document what was visible. Design intent and actual impact need separate verification.

### Try it with two screenshots

You’ll need Codex or Claude Code, Python 3.10+, and ffmpeg. With your own screenshots, you can skip global installation and Mobbin sign-in.

1. Select **Code → Download ZIP** on GitHub. Unzip it and create a folder named `素材` next to `mobbin-competitor-research`.
2. Pick two products. Save one redacted screenshot per product showing the same state on the same platform. For example, use `素材/App A (iOS)/01.png` and `素材/App B (iOS)/01.png`. Replace the app names with yours.
3. Open the extracted project in your AI tool and paste the prompt below. Open the resulting `index.html` in a browser and trace the recommendation back to both screens.

```text
Read mobbin-competitor-research/SKILL.md first. Use only the screenshots in 素材. Do not search online.
Our AI assistant has a free limit. Should we show the reset time? Compare the messages and visible actions.
Describe only the states shown. Recommend a test, when to use it, and what would rule it out.
Deliver one Chinese HTML report using the four-section template. Link findings to the original screens.
```

**Have a different question?** Open the extracted `使用指南.html` in a browser and choose **English**. Start with pricing across 10 AI products, an empty search result, or your own question. The guide builds a prompt locally. Paste it into your AI tool to run the research.

<details>
<summary>When should I use the official Mobbin skills?</summary>

For screen references, flow searches, or a redesign, start with the [official Mobbin skills](https://github.com/mobbin/skills). Use this independent skill to compare upgrade paths across web, iOS, and Android in one report and decide what to test.

Online screen search requires an authorized [Mobbin MCP connection](https://docs.mobbin.com/mcp/introduction). To verify current prices, allow official sources in the guide. Older screenshots show what the interface looked like at capture time.

</details>

<details>
<summary>How do I check the evidence and protect private data?</summary>

Keep each flow, platform, version, and example in its own folder. Number screens in order. To compare states before and after a tap, include both. Scripts check references and ordering. Review wording, amounts, and versions yourself.

Use only materials you have permission to use. Redact sensitive details before sharing with a model. Reports embed full screenshots, so check again before sharing. Keep screenshots, reports, and caches out of Git.

</details>

<details>
<summary>How do I install it for reuse or run the tests?</summary>

Copy the entire [mobbin-competitor-research](mobbin-competitor-research/) folder to `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. Back up any existing copy. Start a new session and request the skill by name.

The [report schema and example](mobbin-competitor-research/references/report.md) use fictional data. Run `python3 -m unittest discover -s tests` from the repository root. The full import test needs ffmpeg.

</details>

[中文 ↑](#中文)　·　[English ↑](#english)

### 方法参考 · References

[Mobbin Skills](https://github.com/mobbin/skills) · [NN/g](https://www.nngroup.com/articles/comparison-tables/) · [GOV.UK](https://www.gov.uk/service-manual/user-research/analyse-a-research-session) · [Anthropic Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)
