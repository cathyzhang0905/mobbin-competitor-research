<a id="zh"></a>

# Mobbin 竞品 UI 调研

[English ↓](#english) · [示例报告](#sample) · [快速开始](#start) · [调研指令](#prompts) · [安装指南](#setup) · [下载 Skill](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)

用 Mobbin 或自有截图对比竞品交互，生成离线 HTML 报告。**每条建议都能查回原图**。

<a id="sample"></a>

## 01 · 示例报告

### 10 款 AI 产品如何引导用户升级会员？

> 月费都在 20 美元左右，哪一档够用？

![报告节选，ChatGPT Plus、Google AI Pro 和 Manus Pro 在相近价位展示的不同权益](assets/report-local/plans.png)

ChatGPT 列功能，Gemini 把 AI 和云存储打包，Manus 让用户选每月的积分数。看到「每月 4,000 积分」，用户可能还会问，**这够我做几份报告？**

**怎么验证**　让两组用户按同一份周计划选套餐。只给一组看每份报告预计消耗的积分，看哪组有更多人一次就选中够用又最便宜的那一档。

### 升级入口放在设置页，还是聊天页？

![报告节选，ChatGPT 和 Claude 在 iOS 上的会员入口，以及两种位置的取舍](assets/report-local/phones.png)

ChatGPT 的 iOS 指引里，两处都有入口。旧版 Claude 把升级提示放在输入框上方。设置页方便主动查找，输入框旁的提示更及时，也可能打断写作。

**先测什么**　保留设置入口，比较两种限额提示。一组看到「稍后再试」，另一组看到「下午 4 点恢复」。两组都能升级，也都保留草稿。分别给出下午 3 点和 5 点的交稿时间，看谁能用最低成本按时完成。

<details>
<summary><b>设计分析 · 积分用完了，为什么突出加购？</b></summary>

![旧版 Perplexity 的加购按钮与升档提示，两种设计解释和验证方法](assets/report-local/why.png)

旧版 Perplexity 把加购做成按钮，升级 Max 只在说明里提到。这可能方便偶尔超额的人，也可能只是让人更快点下去。把两个选项做得同样醒目，再看谁能一次选对最省钱的方案、继续完成任务。

</details>

<details>
<summary><b>竞品对比 · 单看 ChatGPT、Grok 和 Manus 的价格与用量</b></summary>

![筛选后的个人会员价格、用量、年付和额外费用对比表](assets/report-local/compare.png)

</details>

<details>
<summary><b>调研结论 · 从看到升级提示到回到原任务</b></summary>

![报告开头的建议和可跳转到各项分析的流程图](assets/report-local/overview.png)

</details>

《AI 产品会员体系与定价》共 32 张图，16 张来自官方页面或示例，16 张来自 Mobbin 的历史 iOS 记录。价格以采集时为准。未实际付款，无转化数据。

## 02 · 与 Mobbin 官方 Skills 的区别

| 你要解决的问题 | 适合用什么 |
| --- | --- |
| 会员页可以怎么设计？ | 用 [Mobbin 官方 Skills](https://github.com/mobbin/skills) 找界面和流程，参考已有设计改版。 |
| 为什么优先改这个入口？ | 用本 Skill 对比各家在同一步的做法，结合原图解释设计取舍，给出验证方案。 |

**为什么要看完整流程？** 旧版 Perplexity 的一张图显示购买成功，另一张提示积分不足。仅凭这两张图，无法确认中间发生了什么。验收时，除了确认扣款成功，还要看用户能否继续刚才的任务。

<a id="start"></a>

## 03 · 快速开始

1. **安装**　本地使用请[下载完整项目](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip)，解压并打开 `使用指南.html`，选择你的工具。支持导入的网页端可用 [Skill 压缩包](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)。[查看安装要求](#setup)
2. **准备资料**　按产品、平台和版本分组附上脱敏截图，注明操作或录屏时间点。也可以[连接 Mobbin MCP](https://docs.mobbin.com/mcp/clients/overview) 找图。
3. **复制指令**　换成你的产品和问题，连同截图一起发给 AI。

```text
用 mobbin-competitor-research，只看附件里的三组会员页截图。
我们按积分收费。用户能看出每月能做几份报告吗？
对比三家怎么解释用量。给出一项优先建议、对应原图和验证方法。
```

<a id="prompts"></a>

## 04 · 调研指令示例

<details>
<summary><b>会员定价</b></summary>

```text
用 mobbin-competitor-research 调研 10 款 AI 产品的美国个人会员。
用已授权的 Mobbin 找界面，去官网核对价格并注明日期。网页和 App 分开写。
比较权益、升级入口、试用和续费。首版只能做一个入口，你建议放在哪？
```

</details>

<details>
<summary><b>新手引导</b></summary>

```text
用 mobbin-competitor-research 分析附件里三款笔记 App 的首次使用截图和操作记录。
从打开 App 到写下第一句话，哪些步骤能跳过？在哪一步介绍模板最少打断写作？
```

</details>

<details>
<summary><b>搜索无结果</b></summary>

```text
用 mobbin-competitor-research 比较附件里的搜索无结果页。
用户能直接修改关键词吗？哪些操作可以从图上确认，哪些还需要实测？
```

</details>

<details>
<summary><b>和自己的产品对比</b></summary>

```text
用 mobbin-competitor-research，只看附件里的录屏截图和操作说明。
第一组是我们的产品，另外两组是竞品。关闭升级弹窗后，草稿和光标还在吗？
只选一处值得改的地方，告诉我怎么验证。
```

</details>

## 05 · 报告结构

报告固定四节。点图号可查看原图。

| 章节 | 能回答什么问题 |
| --- | --- |
| 调研结论 | 先改哪一处？怎么判断有效？什么情况下该停？ |
| 竞品对比 | 为什么选这几家？同一步在不同平台上有何差异？ |
| 设计分析 | 哪个细节可能改变用户的选择？代价是什么？还有别的解释吗？ |
| 竞品完整流程 | 从哪里进入，点了什么，出现什么反馈，能否返回？哪一步缺少证据？ |

<a id="setup"></a>

## 06 · 安装与兼容性

生成完整报告时，AI 工具需要能看图、运行 Python 3.10+ 和创建 HTML 文件。导入和遮挡图片需 ffmpeg 或 Pillow。以下工具未逐一实测。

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

## 07 · 常见问题

**没有 Mobbin 账号能用吗？** 可以。只用自己的截图即可。在线搜索需要 Mobbin 授权和可用额度。

**一张图能看出什么？** 能看入口、文案和布局。要判断点击后的变化，需要同一次操作的连续画面和动作说明。不同版本只做并排对比。

**工具只能聊天怎么办？** 能看图就可以先整理界面观察。无法运行脚本或创建文件时，只能得到文字草稿。

**能出英文报告吗？** 可以。默认跟随提问语言，也可以指定中文或英文。

**能分享给同事吗？** HTML 内嵌截图，也能用浏览器打印成 PDF。分享前请检查隐私和图片使用权限。

Cathy · [Skill 说明](mobbin-competitor-research/SKILL.md) · [交互分析方法](mobbin-competitor-research/references/interaction.md) · [回到顶部 ↑](#zh)

---

<a id="english"></a>

# Mobbin Competitive UI Research

[中文 ↑](#zh) · [Sample report](#sample-en) · [Quick start](#start-en) · [Prompts](#prompts-en) · [Setup](#setup-en) · [Download](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)

Compare competing flows with Mobbin or your own screenshots. Get one offline HTML report with **each recommendation linked to the screens that support it.**

<a id="sample-en"></a>

## 01 · Sample report

### How do 10 AI products encourage upgrades?

> At around $20 a month, how can people tell which plan covers their needs?

![Report excerpt showing how ChatGPT, Gemini and Manus present similarly priced plans](assets/report-local/plans.png)

ChatGPT lists features. Gemini bundles AI with cloud storage. Manus lets people choose a monthly credit allowance. A customer looking at 4,000 credits a month might ask, **“How many reports can I create with that?”**

**What to test** — Give both groups the same weekly workload. Show just one group the estimated cost per report in credits. Which group is more likely to pick the cheapest suitable plan on the first try?

### Where should the upgrade button go?

![Report excerpt comparing upgrade entry points in ChatGPT and a historical Claude iOS screen](assets/report-local/phones.png)

ChatGPT’s iOS guide shows upgrades in settings and chat. An older Claude iOS screen places the offer above the message field. Settings is easy to revisit. A prompt near the cursor may reach people at the right moment or interrupt their writing.

**What to try first** — Compare “Try again later” with “Your limit resets at 4 PM.” Keep the settings link, upgrade button and saved draft in both versions. Give people either a 3 PM or a 5 PM deadline. Who finishes on time at the lowest cost?

<details>
<summary><b>Design analysis · Why make buying more credits the main action?</b></summary>

![An older Perplexity screen with two explanations for its Add credits button and a test to distinguish them](assets/report-local/why.png)

An older Perplexity screen gives “Add credits” a button and mentions Max in the text. That may help people who rarely run out, or it may just make the first click faster. Give both options equal prominence in a second version. Compare how often people pick the cheapest suitable option on the first try and finish their task.

</details>

<details>
<summary><b>Comparison · Plans and allowances for ChatGPT, Grok and Manus</b></summary>

![Plans, allowances, annual charges and add-ons for three selected products](assets/report-local/compare.png)

</details>

<details>
<summary><b>Findings · From the upgrade prompt back to the original task</b></summary>

![Opening recommendation and flow diagram from the report](assets/report-local/overview.png)

</details>

The Chinese report includes 32 screens, 16 from official sources and 16 from historical iOS sessions on Mobbin. Prices are snapshots. No purchases were made and no conversion data was available.

## 02 · How this compares with Mobbin’s official skills

| Your task | Where to start |
| --- | --- |
| Design a subscription page | Use [Mobbin’s official skills](https://github.com/mobbin/skills) to find screens and flows and redesign a page using those references. |
| Decide which upgrade prompt to change first | Use this skill to compare the same step across products, explain trade-offs and propose a test backed by screenshots. |

**Why follow the whole flow?** One historical Perplexity screen shows a purchase confirmation. Another shows an out-of-credits message. We can’t tell what happened in between. When testing checkout, verify both that payment went through and that the user could resume the task.

<a id="start-en"></a>

## 03 · Quick start

1. **Install the skill.** [Download the project](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip), unzip it and open `使用指南.html`. Select English and choose your tool. If your web client supports imports, use the [skill ZIP](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip). [Check requirements](#setup-en)
2. **Add sources.** Group redacted screens by product, platform and version. Note actions or recording timestamps. Or [connect Mobbin MCP](https://docs.mobbin.com/mcp/clients/overview) to find screens.
3. **Send this prompt** with your screenshots. Adapt the product and question.

```text
Use mobbin-competitor-research with only the three sets of plan screenshots I attached.
We charge by the credit. Can customers tell how many reports they can create each month?
Compare how each product explains usage. Recommend one change, cite the screens and suggest a test.
```

<a id="prompts-en"></a>

## 04 · Example prompts

<details>
<summary><b>Pricing</b></summary>

```text
Use mobbin-competitor-research to compare US individual plans for 10 AI products.
Use authorized Mobbin access for screens. Verify prices on official sites and date each quote.
Separate web and mobile. Compare benefits, upgrade prompts, trials and renewals.
If we can launch with one upgrade entry point, where should it go?
```

</details>

<details>
<summary><b>Onboarding</b></summary>

```text
Use mobbin-competitor-research to review the screenshots and action notes from three note apps.
From opening the app to writing the first sentence, which steps can people skip?
When could we introduce templates with the least interruption?
```

</details>

<details>
<summary><b>No search results</b></summary>

```text
Use mobbin-competitor-research to compare the attached no-results screens.
Can people edit their query in place? What do the screens show, and what still needs testing?
```

</details>

<details>
<summary><b>Your product vs. two competitors</b></summary>

```text
Use mobbin-competitor-research with only the attached frames and action notes.
The first set is ours. The other two are competitors.
After dismissing the upgrade prompt, do people keep their draft and cursor position?
Pick one change and tell me how to test it.
```

</details>

## 05 · Inside the report

Each report has four sections. Select a screen reference to see the original.

| Section | Questions it answers |
| --- | --- |
| Findings | What should we change first? How will we know it worked? When should we stop? |
| Comparison | Why these products? How does the same step differ by platform? |
| Design analysis | Which detail might influence a choice? What could go wrong? What else might explain it? |
| Product flows | What changed after each action? Could users return? Which steps are missing? |

<a id="setup-en"></a>

## 06 · Setup and compatibility

Your tool must read images, run Python 3.10+ and write HTML. Importing or masking images requires ffmpeg or Pillow. Not every client has been tested.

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

## 07 · FAQ

**Do I need a Mobbin account?** You can use your own screenshots alone. Searching Mobbin requires authorized access and available quota.

**What can one screenshot show?** Controls, copy and layout. A transition needs consecutive screens and a recorded action from one session. Versions stay separate.

**Chat only?** A tool that can view images can draft observations. It needs script and file access to build the report.

**Can I get an English report?** Yes. Ask for English or Chinese, or let the skill follow your prompt language.

**Can I share it?** Yes, as HTML or a browser-printed PDF. Check privacy and permissions for embedded screenshots first.

Cathy · [Skill instructions](mobbin-competitor-research/SKILL.en.md) · [Interaction analysis](mobbin-competitor-research/references/interaction.en.md) · [Back to top ↑](#english)
