<a id="zh"></a>

# Mobbin 竞品 UI 调研

[English ↓](#english)　·　[查看报告](#sample)　·　[快速开始](#start)　·　[下载 Skill](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)

用 Mobbin 或自己的截图对比竞品交互，让 AI 生成一份 HTML 调研报告。**每条建议都能点回原图。**

<a id="sample"></a>

## 01 · 效果展示

### 10 款 AI 产品的会员定价与升级入口

> 我们在做 AI 助手的会员页。每月 20 美元，怎么让用户看懂这笔钱买到了什么？

![报告节选，ChatGPT Plus、Google AI Pro 和 Manus Pro 在相近价位展示的不同权益](assets/report-local/plans.png)

**月费都在 20 美元左右，三家卖点却不同。** ChatGPT 列出可用的模型和工具，Gemini 把云存储放在价格下方，Manus 让用户直接选每月的积分数。

**怎么验证**　如果你的产品也按积分收费，可以在积分数旁标出生成一份报告的预计消耗。让用户按自己一周的工作量选套餐，看他们能否选出最便宜又够用的那一档。

**再看手机端，升级按钮放在哪儿？**

![报告节选，ChatGPT 和 Claude 在 iOS 上的会员入口，以及两种位置的取舍](assets/report-local/phones.png)

ChatGPT 的 iOS 指引展示了聊天页和设置页两个入口。Claude 的历史界面把升级提示放在输入框上方。设置页方便主动查找，输入框上方更接近用户提问的时刻。验证入口位置时，除了点击率，还要看有多少人升级后完成了刚才的任务。

<details>
<summary><b>看设计分析 · 首月优惠和年付折算，用户看得懂这次要扣多少钱吗？</b></summary>

![报告节选，ElevenLabs 首月价与续费价、Suno 年付和月付的界面与取舍](assets/report-local/why.png)

ElevenLabs 把续费价写在首月价下方。Suno 的年付页同时显示月均价和全年总额。可以请用户用自己的话回答「今天扣多少？下次扣多少？」看哪一笔最容易被误读。

</details>

<details>
<summary><b>看对比表 · 从 10 款里单独挑出 ChatGPT、Grok 和 Manus</b></summary>

![筛选后的个人会员价格、用量、年付和额外费用对比表](assets/report-local/compare.png)

</details>

<details>
<summary><b>看调研结论 · 从第一次看到升级入口，到付款后回到原任务</b></summary>

![报告开头的建议和可跳转到各项分析的流程图](assets/report-local/overview.png)

</details>

以上节选来自《AI 产品会员体系与定价》。原报告包含 32 张网页和手机 App 截图。价格以采集时为准，历史截图只用于分析当时的交互。

## 02 · 核心功能

| 你想了解什么 | 报告怎么呈现 |
| --- | --- |
| 该选哪些竞品 | 按用户要完成的任务选样，说明选取理由 |
| 各家有什么不同 | 同一步的界面并排看，网页、桌面端、iOS、Android 分开比较 |
| 点完以后发生什么 | 还原入口、操作、反馈和返回路径，标明哪一步缺少画面 |
| 为什么这样设计 | 从按钮位置、文案或默认选项提出解释，同时考虑其他可能 |
| 自己的产品先改什么 | 给出一项优先建议，写明怎么验证、什么时候该停 |
| 判断依据在哪 | 点流程图看分析，点图号查原图，同一条记录可以前后翻看 |

## 03 · 为什么用这个 Skill

[Mobbin 官方 Skills](https://github.com/mobbin/skills) 适合找设计参考、探索页面和流程。这个 Skill 接着帮你做评审前的比较和判断。

比如，同样是引导升级，入口不同，用户想知道的事也可能不同。

- **主动打开会员页**　多付这笔钱，我能多用哪些功能？
- **写到一半用完了额度**　还要等多久？现在付钱，能接着写吗？

这会影响你把什么放在第一行。会员页可以先列权益，额度提示则值得先试着写清恢复时间和升级后的可用额度。

<a id="start"></a>

## 04 · 安装与配置

1. **选工具。** 本地使用请[下载完整项目](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip)，解压后打开 `使用指南.html`。网页端支持导入时，上传 [Skill 压缩包](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)。
2. **选资料。** 可以直接附上脱敏截图，也可以[连接 Mobbin MCP](https://docs.mobbin.com/mcp/clients/overview) 查找页面和流程。
3. **说清楚要做的决定。** 复制下面的一条指令，换成你的产品和问题。

<details>
<summary>查看 9 款本地工具的安装位置和 3 个网页端的使用条件</summary>

生成完整报告需要看图、运行 Python 3.10+ 和写出 HTML 的能力。导入截图和遮挡敏感信息需要 ffmpeg 或 Pillow。以下是配置指引，尚未逐个客户端实测。

**安装到已有项目**　在解压目录运行下面的命令，按表替换工具代号，填入已有项目路径。安装器保留不同版本的本地文件。Kimi Code CLI 使用 Git 项目根目录。

```bash
python3 install.py cursor --project "/path/to/project"
```

| 官方说明 | 代号 | 安装目录 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `codex` | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude-code` | `.claude/skills/` |
| [Cursor](https://cursor.com/docs/context/skills) | `cursor` | `.cursor/skills/` |
| [GitHub Copilot (VS Code)](https://code.visualstudio.com/docs/agent-customization/agent-skills) | `copilot` | `.github/skills/` |
| [Kimi Code CLI](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills) | `kimi` | `.agents/skills/` |
| [OpenCode](https://opencode.ai/docs/migrate-v1/) | `opencode` | `.opencode/skills/` |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) | `qwen` | `.qwen/skills/` |
| [Antigravity IDE](https://antigravity.google/docs/skills/?tab=ide) | `antigravity` | `.agents/skills/` |
| [Kiro IDE](https://kiro.dev/docs/skills/) | `kiro` | `.kiro/skills/` |

**网页端**　[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude (Web)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Manus](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus)。ChatGPT 需确认工作区接受该格式，Claude 需开启代码执行和文件创建。仅在工具能读图并执行脚本时生成完整报告。

</details>

## 05 · 使用示例

**会员与定价**

```text
用 mobbin-competitor-research 调研 10 款 AI 产品的美国个人会员。
通过已授权的 Mobbin 找界面，去官网核对价格并注明日期。网页和 App 分开写。
比较套餐权益、升级入口、试用与续费。如果首版只能做一个升级入口，你建议放在哪里？
```

**新手引导**

```text
用 mobbin-competitor-research 看这三款笔记 App 的首次使用截图和操作说明。
从打开 App 到写下第一句话，哪些步骤必须完成？哪些可以跳过？我们该在哪一步介绍模板？
```

**单个功能**

```text
用 mobbin-competitor-research 比较附件里的搜索无结果页。
如果用户只是打错了一个字，哪种设计最方便他改完再搜？哪些操作还需要实测？
```

**和自己的产品对比**

```text
用 mobbin-competitor-research，只看附件。第一组是我们的产品，另外两组是竞品。
用户关掉升级提示后还想继续写。比较草稿和光标是否保留，建议一个只改一处就能验证的方案。
```

## 06 · 工作流程

明确问题 → 选择竞品 → 核对原图和操作 → 比较设计取舍 → 提出验证方法 → 生成报告

每次交付一份可以离线打开的 HTML，固定四节。**调研结论 → 竞品对比 → 设计分析 → 竞品完整流程**。

## 07 · 常见问题

**需要 Mobbin 账号吗？** 用自己的截图可以离线完成。在线搜索需要 Mobbin 授权和可用额度。

**怎样提供截图？** 每个产品、平台和版本分组，按操作顺序编号。分析点击或返回时，注明点了哪里，或提供录屏时间点。

**只有一张图能分析吗？** 可以分析看得见的入口、层级和文案。操作后的变化需要同一次记录的连续画面和动作依据。设计原因会标为推测。

**工具只能聊天怎么办？** 可以先整理文字观察。生成完整报告还需要能看图、运行 Python 和创建文件。

**能分享报告吗？** 可以用浏览器打印为 PDF。报告内嵌图片，分享前请检查隐私和使用权限。默认跟随提问语言，也可以指定中文或英文。

Cathy · [Skill 说明](mobbin-competitor-research/SKILL.md) · [交互分析方法](mobbin-competitor-research/references/interaction.md) · [回到顶部 ↑](#zh)

---

<a id="english"></a>

# Mobbin Competitive UI Research

[中文 ↑](#zh)　·　[Sample report](#sample-en)　·　[Quick start](#start-en)　·　[Download skill](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)

Tell your AI which feature you’re designing. It compares competing flows using Mobbin or your screenshots, explains the trade-offs, and delivers **one HTML report with every recommendation linked to its source screens**.

<a id="sample-en"></a>

## 01 · Preview

### Pricing and upgrade prompts across 10 AI products

> We’re designing a $20 monthly plan for an AI assistant. How can we show people what they’re paying for?

![Report excerpt showing how ChatGPT, Gemini and Manus present similarly priced plans](assets/report-local/plans.png)

**About $20 a month buys three very different things.** ChatGPT lists models and tools. Gemini puts storage right under the price. Manus lets people choose a monthly credit allowance.

**What to test**　Show both groups the same plans. Give one group a concrete example of how many credits a report costs. With the same weekly workload, which group is more likely to choose the cheapest plan that covers it?

**Where does the upgrade appear on mobile?**

![Report excerpt comparing upgrade entry points in ChatGPT and a historical Claude iOS screen](assets/report-local/phones.png)

ChatGPT’s iOS guide shows entry points in both chat and settings. An earlier Claude screen places the offer just above the composer. Settings gives people a predictable place to look. The composer puts the offer next to their next question. To test that difference, follow people through the upgrade and check whether they finish the task they started.

<details>
<summary><b>Design analysis · Can users tell what they’ll pay today and at renewal?</b></summary>

![First-month and renewal prices in ElevenLabs, annual and monthly billing in Suno](assets/report-local/why.png)

ElevenLabs places the renewal amount under the introductory price. Suno shows both a monthly equivalent and the full annual charge. Ask people what they’ll pay today and what they’ll pay next time. Their answers tell you which line needs work.

</details>

<details>
<summary><b>Comparison table · Filter 10 products down to ChatGPT, Grok and Manus</b></summary>

![Plans, allowances, annual charges and add-ons for three selected products](assets/report-local/compare.png)

</details>

<details>
<summary><b>Findings · Follow the journey from the upgrade prompt back to the task</b></summary>

![Opening recommendation and flow diagram from the report](assets/report-local/overview.png)

</details>

These excerpts are from a Chinese-language study of AI subscriptions across web and mobile, with 32 screens. Prices reflect the pages at capture time. Historical screens illustrate earlier interactions only.

## 02 · Features

| Question | What the report gives you |
| --- | --- |
| Which products belong in the study? | A sample chosen around a shared task, with reasons for inclusion |
| Where do the designs differ? | Side-by-side views of the same step, separated by platform |
| What happens after a tap? | The entry point, action, feedback, return path and any missing steps |
| Why might it work? | A hypothesis tied to a visible detail and an alternative explanation |
| What should we change first? | One priority, a test and a stopping rule |
| Where’s the evidence? | Links from findings to analysis and original screens, grouped by session |

## 03 · Why this skill

[Mobbin’s official skills](https://github.com/mobbin/skills) help you find design references and explore flows. This skill takes those examples into a product decision.

The same offer can answer different questions depending on when it appears.

- **Browsing plans** — What do I get for the extra money?
- **Hitting a limit mid-task** — How long do I have to wait? If I pay now, can I keep writing?

That changes the first line of copy worth testing. Lead with benefits on the plans page. At the limit, try explaining when access resets and what an upgrade unlocks immediately.

<a id="start-en"></a>

## 04 · Installation

1. **Choose a tool.** For local use, [download the project](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip), unzip it, open `使用指南.html` and select English. For web clients that accept the format, upload the [skill ZIP](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip).
2. **Choose your sources.** Attach redacted screenshots or [connect Mobbin MCP](https://docs.mobbin.com/mcp/clients/overview) to search screens and flows.
3. **Describe the decision.** Adapt one of the prompts below to your product.

<details>
<summary>Setup for 9 local tools and requirements for 3 web clients</summary>

Full reports require image understanding, Python 3.10+ and HTML file output. Importing and masking screens requires ffmpeg or Pillow. These are setup instructions. Individual clients have not all been tested.

**Existing projects**　Run this from the extracted project. Replace the tool ID and project path. The installer preserves differing local copies. Use a Git project root for Kimi Code CLI.

```bash
python3 install.py cursor --project "/path/to/project"
```

| Official guide | Tool ID | Project path |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `codex` | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude-code` | `.claude/skills/` |
| [Cursor](https://cursor.com/docs/context/skills) | `cursor` | `.cursor/skills/` |
| [GitHub Copilot (VS Code)](https://code.visualstudio.com/docs/agent-customization/agent-skills) | `copilot` | `.github/skills/` |
| [Kimi Code CLI](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills) | `kimi` | `.agents/skills/` |
| [OpenCode](https://opencode.ai/docs/migrate-v1/) | `opencode` | `.opencode/skills/` |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) | `qwen` | `.qwen/skills/` |
| [Antigravity IDE](https://antigravity.google/docs/skills/?tab=ide) | `antigravity` | `.agents/skills/` |
| [Kiro IDE](https://kiro.dev/docs/skills/) | `kiro` | `.kiro/skills/` |

**Web clients**　[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude (Web)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Manus](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus). Check package support in your ChatGPT workspace. Enable code execution and file creation in Claude. Full reports depend on image and script access.

</details>

## 05 · Usage

**Membership and pricing**

```text
Use mobbin-competitor-research to compare US individual plans for 10 AI products.
Find screens through authorized Mobbin access. Date and verify prices on official sites.
Separate web and mobile. Compare benefits, upgrade prompts, trials and renewals.
If we can ship one upgrade entry point, where should it go?
```

**Onboarding**

```text
Use mobbin-competitor-research to review these first-run screenshots and action notes from three note apps.
From opening the app to writing the first sentence, what can people skip?
When would you introduce templates?
```

**One feature**

```text
Use mobbin-competitor-research to compare the attached empty search results.
If someone mistyped one letter, which design makes it easiest to correct and retry?
Which actions still need hands-on testing?
```

**Your product and two competitors**

```text
Use mobbin-competitor-research with the attachments only. The first set is ours.
After dismissing the upgrade prompt, can people resume writing?
Compare draft and cursor retention. Suggest a test that changes just one thing.
```

## 06 · How it works

Define the decision → Choose products → Check screens and actions → Compare trade-offs → Design a test → Build the report

One offline HTML file, four sections. **Findings → Comparison → Design analysis → Product flows**.

## 07 · FAQ

**Do I need a Mobbin account?** Your own screenshots work offline. Online search requires authorized access and available quota.

**How should I organize the screens?** Group by product, platform, version and session. Number each step and annotate actions or provide recording timestamps.

**What can one screen tell me?** It shows visible controls, hierarchy and copy. A transition needs consecutive frames and a documented action. Design explanations are hypotheses.

**What if my tool only supports chat?** Start with written observations. A full report requires image understanding, Python and file creation.

**Can I share the report?** Print to PDF in a browser. Review embedded screens for privacy and usage rights first. The report follows your request language unless you specify Chinese or English.

Cathy · [Skill instructions](mobbin-competitor-research/SKILL.en.md) · [Interaction analysis](mobbin-competitor-research/references/interaction.en.md) · [Back to top ↑](#zh)
