<a id="zh"></a>

# Mobbin 竞品 UI 调研

给这个 Skill 一个产品问题。它会用 Mobbin 或你提供的截图，对比竞品的做法，分析设计取舍，建议你先改哪一步。

生成一份离线 HTML 报告，**每条建议都能点回原图**。

[快速开始](#start)　·　[看报告示例](#sample)　·　[English ↓](#english)

<br>

### 每月 20 美元，能做几份调研报告？

![报告节选。ChatGPT Plus 列出可用功能，Google AI Pro 标出云存储容量，Manus Pro 提供多档积分。](assets/report-local/plans.png)

三家月费相近。ChatGPT 列功能，Gemini 写明云存储容量，Manus 让你选积分。

如果你正准备买 Manus，可能还想问一句。

> 每周写两份报告，一个月 4,000 积分够吗？

页面写了每月有多少积分，却没说做一份报告大概要用多少。

**先试一个改动。** 根据实际使用记录，在积分旁标出做一份典型报告大约要用多少积分。

**怎么知道有没有用？** 给两组人同一份工作计划，只让一组看到示例。比较两组中一次就选对最低够用档的人数占比。

<br>

<a id="start"></a>

## 快速开始

**先安装 Skill**

- **电脑端**　[下载完整项目](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip)，解压后打开 `使用指南.html`，选择你的 AI 工具。也可以[按命令安装](#setup)。
- **网页端**　如果支持导入 Skill，直接[下载压缩包](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)并导入。

**再选一种方式找图**

- **用自己的截图**　按产品、平台和版本分组，隐去个人信息。有操作记录的话，标出点了哪里或对应的录屏时间。无需 Mobbin 账号。
- **让 AI 去 Mobbin 找图**　按[官方连接指南](https://docs.mobbin.com/mcp/clients/overview)在 AI 工具中连接 Mobbin MCP，用自己的 Mobbin 账号授权。安装 Skill 不会自动登录。

**复制这段话，试一次调研**

```text
用 mobbin-competitor-research 分析我上传的三组会员页截图。
我们的产品按积分收费，用户每周要做两份报告。
对比三家怎么解释用量。只改一处，你会改哪里？
请给出原图、理由和验证方法，生成一份中文 HTML 报告。
```

<details>
<summary><b>已连接 Mobbin？直接复制这条指令</b></summary>

```text
用 mobbin-competitor-research，通过我授权的 Mobbin 进行普通搜索，
对比 ChatGPT、Gemini 和 Manus 网页端的个人会员页。
我们按积分收费。怎么让每周做两份报告的用户看懂哪档够用？
给一条建议，标出对应截图和验证方法。找不到的页面请注明。
```

</details>

<br>

<a id="sample"></a>

## 报告示例 · 10 款 AI 产品怎么引导用户升级？

从用户第一次看到会员入口，到付款后能否继续原任务。展开下面四节，查看报告节选。

<details>
<summary><b>01　调研结论　｜　额度用完时，先告诉用户什么？</b></summary>

![报告开头的建议和流程图，从发现会员入口到确认能否继续任务。](assets/report-local/overview.png)

还差一张图就能交稿，用户最想知道的可能是还要等多久。先说清额度何时恢复、升级能否马上继续，再让用户选。

</details>

<details>
<summary><b>02　竞品对比　｜　同样的预算，三家分别给了什么？</b></summary>

![筛选 ChatGPT、Grok 和 Manus 后的网页会员价格、用量和额外费用。](assets/report-local/compare.png)

先对齐地区和计费周期，再比权益。年付折算的月均价和今天要扣的金额要分开看。

</details>

<details>
<summary><b>03　设计分析　｜　首月优惠和年付折算，今天到底扣多少？</b></summary>

![ElevenLabs 把首月价和续费价放在一起，Suno 在年付月均价下方标出全年总额。](assets/report-local/why.png)

ElevenLabs Starter 首月 1 美元，之后每月 6 美元。Suno Pro 年付折合每月 1,200 日元，一次要付 14,400 日元。

用户可能只记住首月优惠，也可能把月均价当成本次扣款。付款前请他们回答两个问题。今天要付多少？下次什么时候扣款，扣多少？

</details>

<details>
<summary><b>04　竞品完整流程　｜　怎么从分析回到原图？</b></summary>

![第三节中的图号可追溯到第四节原图。ChatGPT 和旧版 Claude 的 iOS 升级入口。](assets/report-local/phones.png)

在设计分析里点图号，可以查看原图和出处。ChatGPT 的 iOS 指引分别展示聊天页、设置页的入口。两张图能说明两处都有入口，不能说明用户从一处点到了另一处。

</details>

**资料来源**　32 张图中，16 张来自官网或官方示例，16 张来自 Mobbin 的历史 iOS 记录。价格采集于 2026 年 12 月 27–28 日。未实际付款，没有转化数据。设计原因是推测，文中的测试尚未执行。

<br>

## 它和 Mobbin 官方 Skills 有什么区别？

想找界面参考、据此设计页面，可以从 [Mobbin 官方 Skills](https://github.com/mobbin/skills) 开始。

当团队要决定**先改哪一步**，这个 Skill 会把不同产品的同一步放在一起看。每条建议都能追到具体做法和截图，还会给出另一种解释，以及区分两者的测试。

比如，旧版 Perplexity 有购买成功的回执，也有积分用尽的提示。单凭截图无法判断中间发生了什么。做自己的产品时，除了确认付费成功，还得检查权益是否到账、用户能否接着做刚才的事。

<br>

<a id="prompts"></a>

## 换个问题试试

<details>
<summary><b>会员定价　｜　只能做一个升级入口，放在哪？</b></summary>

```text
用 mobbin-competitor-research 调研 10 款 AI 产品的美国个人会员。
用我已授权的 Mobbin 找界面，到官网核对价格并注明日期。
网页、iOS、Android 分开写。对比入口、权益、试用和续费。
如果只能做一个升级入口，你建议放在哪？缺少证据的地方请注明。
```

</details>

<details>
<summary><b>新手引导　｜　什么时候介绍模板，最少打断写作？</b></summary>

```text
用 mobbin-competitor-research 分析附件里三款笔记 App 的首次使用记录。
从打开 App 到写下第一句话，哪些步骤可以跳过？
比较模板入口出现的时机，推荐一种做法并说明代价。
```

</details>

<details>
<summary><b>搜索无结果　｜　用户能直接改错字吗？</b></summary>

```text
用 mobbin-competitor-research 比较附件里的搜索无结果页。
哪些产品保留了原词？能否直接改字重试？
分别写出截图能确认的细节和还要实测的操作。
```

</details>

<details>
<summary><b>对照自己的产品　｜　关掉升级提示，草稿还在吗？</b></summary>

```text
用 mobbin-competitor-research 分析附件里的录屏截图和操作说明。
第一组是我们的产品，另外两组是竞品。
关闭升级弹窗后，草稿和光标还在吗？推荐一处改动，说明怎么验证。
```

</details>

<br>

<a id="setup"></a>

## 安装与兼容性

AI 工具需要能看图、运行 Python 3.10 或更高版本，并创建 HTML 文件。导入或遮挡图片需要 ffmpeg 或 Pillow。以下工具未逐一实测。

<details>
<summary><b>本地安装 · Codex、Claude Code、Cursor 等 9 款工具</b></summary>

[下载完整项目](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip)并解压。在解压目录运行下面的命令，把 `cursor` 换成对应代号，路径换成已有项目的根目录。Kimi Code CLI 需要 Git 项目根目录。安装器不会覆盖不同版本。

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

</details>

<details>
<summary><b>网页端导入 · ChatGPT、Claude、Manus</b></summary>

先确认当前账号支持导入 [Skill 压缩包](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)。ChatGPT 需核对工作区接受的格式，Claude 需开启代码执行和文件创建。

[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude (Web)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Manus](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus)

</details>

<br>

## 常见问题

**谁的 Mobbin 账号在查图？**

使用当前 AI 工具里授权的账号。连接需要 [Pro、Team 或 Enterprise 方案](https://docs.mobbin.com/overview)。分享 Skill 不会分享账号，使用者分别授权。普通搜索和深度搜索的用量规则见 [Mobbin 官方说明](https://docs.mobbin.com/ai-credits)。

**只有一张截图，能分析到哪一步？**

可以看文案、布局和可选操作。要判断点击后的变化，需要同一次记录中的连续画面和操作依据。不同版本只并排对比。

**AI 只能聊天，也能用吗？**

能看图就可以整理观察。完整的离线报告需要执行脚本和创建文件的权限。

**能生成英文报告、分享给同事吗？**

可以指定中文或英文，默认跟随提问语言。报告可离线打开，也可以从浏览器打印为 PDF。分享前请检查内嵌截图的隐私和使用权限。

<br>

Cathy　·　[Skill 说明](mobbin-competitor-research/SKILL.md)　·　[交互分析方法](mobbin-competitor-research/references/interaction.md)　·　[回到顶部 ↑](#zh)

---

<a id="english"></a>

# Mobbin Competitive UI Research

Compare how competing products handle the same decision. Use Mobbin or your own screenshots to explore why designs differ and decide what to test first.

Get one offline HTML report. **Every recommendation links back to the original screens.**

[Quick start](#start-en)　·　[Sample report](#sample-en)　·　[中文 ↑](#zh)

<br>

### How many research reports will $20 a month cover?

![ChatGPT Plus lists features, Google AI Pro includes storage and Manus Pro offers a choice of credit allowances.](assets/report-local/plans.png)

ChatGPT lists the tasks you can do. Gemini includes cloud storage. Manus lets you pick a monthly credit allowance.

Now imagine you’re buying a plan for research.

> I write two reports a week. Will 4,000 credits last me the month?

The screenshot alone can’t answer that.

**What to change.** Show the typical credit cost of a report next to the monthly allowance. Base the estimate on actual usage.

**How to test it.** Give two groups the same workload, but show the example to only one group. Which group picks the cheapest suitable plan more often on the first try?

<br>

<a id="start-en"></a>

## Quick start

**Install the skill**

- **Desktop**　[Download the project](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip), unzip it and open `使用指南.html`. Select English and choose your tool, or use the [install commands](#setup-en).
- **Web**　If your app accepts skill imports, [download the skill ZIP](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip) and import it.

**Choose a source**

- **Your own screenshots**　Remove private information and group screens by product, platform and version. Include action notes or recording timestamps if available. No Mobbin account required.
- **Mobbin**　Follow the [official setup guide](https://docs.mobbin.com/mcp/clients/overview) to connect Mobbin MCP to your AI tool. Sign in with your own account. Installing this skill alone won’t sign you in.

**Run your first study**

```text
Use mobbin-competitor-research to review the three sets of plan screens I attached.
We charge by the credit. Our customers write two reports a week.
How does each product explain usage? If we change one thing, what should it be?
Give me an HTML report in English with the screens, your reasoning and a test.
```

<details>
<summary><b>Already connected to Mobbin? Copy this prompt instead</b></summary>

```text
Use mobbin-competitor-research with standard search on my connected Mobbin account.
Compare individual plans on the ChatGPT, Gemini and Manus websites.
We charge by the credit. How could someone writing two reports a week choose a plan?
Recommend one change, cite the screens and suggest a test. Flag missing screens.
```

</details>

<br>

<a id="sample-en"></a>

## Inside a study of 10 AI subscriptions

Follow the upgrade decision from the first prompt to the moment someone tries to resume a task after payment. Expand each section for an excerpt from the Chinese report.

<details>
<summary><b>01　Findings · What should a usage limit message say first?</b></summary>

![Opening recommendation and the decisions between finding an upgrade and resuming a task.](assets/report-local/overview.png)

Someone who needs one more image before a deadline may care most about how long they’ll have to wait. Show the reset time and explain whether upgrading lets them continue right away.

</details>

<details>
<summary><b>02　Comparison · What does the same budget buy across three products?</b></summary>

![The web pricing table filtered to ChatGPT, Grok and Manus.](assets/report-local/compare.png)

Match the market and billing period before comparing benefits. Keep the monthly equivalent separate from the amount due today.

</details>

<details>
<summary><b>03　Design analysis · What do I pay today, and what will I pay at renewal?</b></summary>

![ElevenLabs shows the renewal price below the introductory offer. Suno shows the full annual charge below its monthly equivalent.](assets/report-local/why.png)

ElevenLabs Starter costs $1 for the first month and $6 a month after that. Suno Pro shows ¥1,200 per month on the annual plan, with ¥14,400 due upfront.

Can people spot the renewal price and tell a monthly equivalent from the actual charge? Before checkout, ask how much they’ll pay today, when they’ll be billed again and how much they’ll owe.

</details>

<details>
<summary><b>04　Product flows · How do I check a claim against the original screen?</b></summary>

![Figure references in the design analysis lead to original iOS screens for ChatGPT and an earlier version of Claude.](assets/report-local/phones.png)

Select a figure reference to inspect the screen and its source. ChatGPT’s iOS guide shows two places to upgrade, in chat and in settings. The images establish that both exist. They don’t show anyone moving from one to the other.

</details>

**Sources**　The 32 screens include 16 official pages or examples and 16 historical iOS captures from Mobbin. Prices reflect December 27–28, 2026. No purchases were made and no conversion data was available. Design explanations are hypotheses to test.

<br>

## How it fits with Mobbin’s official skills

Start with [Mobbin’s official skills](https://github.com/mobbin/skills) to find references and design a screen.

When your team needs to decide **what to change first**, this skill compares the same step across products. Each recommendation links to a design choice and the screens behind it. You also get an alternative explanation and a test that can tell them apart.

For example, one historical Perplexity screen confirms a purchase. Another says the user is out of credits. The images can’t establish what happened in between. When testing your own checkout, verify payment, access and the ability to resume the original task separately.

<br>

<a id="prompts-en"></a>

## Try another question

<details>
<summary><b>Subscriptions · Where should the first upgrade prompt go?</b></summary>

```text
Use mobbin-competitor-research to compare US individual plans for 10 AI products.
Use authorized Mobbin access for screens. Verify prices on official sites and date each quote.
Separate web, iOS and Android. Compare benefits, upgrade prompts, trials and renewals.
If we can launch with one upgrade entry point, where should it go?
```

</details>

<details>
<summary><b>Onboarding · When should we suggest a template?</b></summary>

```text
Use mobbin-competitor-research to review the screenshots and action notes from three note apps.
From opening the app to writing the first sentence, which steps can people skip?
When could we introduce templates with the least interruption?
```

</details>

<details>
<summary><b>Search · Can people fix a typo in place?</b></summary>

```text
Use mobbin-competitor-research to compare the attached no-results screens.
Can people edit their query in place? What do the screens show, and what still needs testing?
```

</details>

<details>
<summary><b>Your product · Does the draft survive an upgrade prompt?</b></summary>

```text
Use mobbin-competitor-research with only the attached frames and action notes.
The first set is ours. The other two are competitors.
After dismissing the upgrade prompt, do people keep their draft and cursor position?
Pick one change and tell me how to test it.
```

</details>

<br>

<a id="setup-en"></a>

## Setup and compatibility

Your AI tool needs to read images, run Python 3.10 or later and create HTML files. Importing or masking images requires ffmpeg or Pillow. We haven’t tested every client.

<details>
<summary><b>Local setup · Codex, Claude Code, Cursor and six more tools</b></summary>

[Download the project](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip) and unzip it. In the extracted folder, run the command below with your tool ID and project root. Kimi Code CLI needs a Git root. The installer won’t overwrite a different version.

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

</details>

<details>
<summary><b>Web imports · ChatGPT, Claude and Manus</b></summary>

Check [skill ZIP](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip) support in your workspace. In Claude, enable code execution and file creation.

[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude (Web)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Manus](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus)

</details>

<br>

## FAQ

**Whose Mobbin account runs the search?**

The account authorized in your AI tool. Access requires a [Pro, Team or Enterprise plan](https://docs.mobbin.com/overview). Each person signs in separately. Sharing the skill doesn’t share your account. See [Mobbin’s credit policy](https://docs.mobbin.com/ai-credits) for search costs.

**What can one screenshot prove?**

It shows copy, layout and available controls. To describe a transition, the skill needs consecutive screens and a recorded action from the same session. Different versions appear side by side.

**What if my tool only supports chat?**

A tool that can read images can draft observations. Generating the offline report requires script execution and file access.

**Which languages and formats can I use?**

Request English or Chinese. By default the report follows your prompt language. Share the HTML or print it to PDF from a browser. Check privacy and image permissions first.

<br>

Cathy　·　[Skill instructions](mobbin-competitor-research/SKILL.en.md)　·　[Interaction analysis](mobbin-competitor-research/references/interaction.en.md)　·　[Back to top ↑](#english)
