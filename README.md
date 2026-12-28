<h1 align="center">Mobbin 竞品 UI 调研</h1>

<p align="center"><strong>用 Mobbin 或自有截图对比多款产品的交互流程。<br>给出设计建议，点开结论就能查回原图。</strong></p>

<p align="center">Codex · Claude Code ｜ 中文 HTML ｜ <a href="README.en.md">English</a></p>

<p align="center"><a href="#快速开始">快速开始</a> · <a href="#报告结构">报告结构</a> · <a href="#调研示例">示例</a> · <a href="#与官方技能的区别">官方对比</a> · <a href="#安装与常见问题">安装与问答</a></p>

![会员调研报告示意。沿着购买入口、套餐权益、计费周期、付款后继续任务四步，查看设计分析和原图。](assets/report-preview.svg)

## 快速开始

你需要 Codex 或 Claude Code、Python 3.10+ 和 ffmpeg。首次试用无需全局安装。

**1. 打开项目**

[下载 ZIP](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip) 并解压。在 AI 工具里打开能看到 `使用指南.html` 和 `mobbin-competitor-research/` 的那一层目录。

**2. 选择资料来源**

| 来源 | 准备什么 |
| --- | --- |
| 自己的截图 | 无需 Mobbin 账号。新建 `素材` 文件夹。选两款产品，各放一张同平台的会员页截图，如 `素材/产品甲（iOS）/01.png` 和 `素材/产品乙（iOS）/01.png`。 |
| Mobbin | 用有权限的账号在 AI 工具中连接并授权 [Mobbin MCP](https://docs.mobbin.com/mcp/introduction)。 |

**3. 复制指令**

用自己的截图可以直接复制下面这段。用 Mobbin 请跳到 [在线调研示例](#用-mobbin-调研购买入口)。

```text
先读 mobbin-competitor-research/SKILL.md。只用「素材」里的截图，不联网搜索。
我们正在设计 AI 助手的会员页。各家怎样解释升级后能多做什么？
比较权益文案、价格和购买按钮。给出最值得先试的一处改动和验证方法。
生成一份中文 HTML 报告，每条结论都能查回原图。
```

**查看结果**　用浏览器离线打开生成的 `index.html`。选一条结论，进入设计分析，点局部图核对完整页面和来源。

## 报告结构

每次生成一份报告，固定四节。流程有明确顺序时，首节会显示可点击的流程图。

| 章节 | 回答的问题 | 以会员调研为例 |
| --- | --- | --- |
| 01 调研结论 | 先改什么，怎么验证？ | 先改升级提示，验证付费后能继续原任务的用户比例是否提高。 |
| 02 竞品对比 | 哪些产品做法不同？ | 分开对比网页、iOS 和 Android 的入口、价格与计费周期。 |
| 03 设计分析 | 为什么可能这样设计？代价是什么？ | 对照局部图，分析设置里的常驻入口和额度用完时的提示各有什么代价。 |
| 04 竞品完整流程 | 这条判断来自哪张图？ | 按产品、平台和版本核对原图、界面原文、来源及缺失步骤。 |

## 调研示例

### 用 Mobbin 调研购买入口

```text
先读 mobbin-competitor-research/SKILL.md。仅用已授权的 Mobbin 普通搜索。
比较 ChatGPT、Claude、Grok 的会员入口，网页和 iOS 分开看。
用户主动找会员和免费额度用完时，分别在哪里看到升级选项？
结合原图解释两类入口的取舍。缺图就标明，不要跨版本拼接流程。
```

### 换一个产品问题

用浏览器打开下载包里的 `使用指南.html`，选择题目、工具和资料来源，复制生成的指令到 AI 工具。

| 想做的决定 | 可以这样问 |
| --- | --- |
| 会员怎么定价 | 比较 10 款 AI 产品的月付、年付、试用和续费。哪些页面能让人一眼看懂实际扣款？ |
| 搜索无结果怎么处理 | 用户输错关键词时，先让他改词，还是推荐相近内容？对比原词是否保留和重试入口。 |
| 新用户如何开始 | 第一次创建项目时，各家先给空白页还是模板？用户能否跳过并返回？ |

## 与官方技能的区别

| 你要完成的任务 | 推荐使用 |
| --- | --- |
| 找某个页面、搜索完整流程、参考现有界面改版 | [Mobbin 官方 Skills](https://github.com/mobbin/skills) |
| 围绕一个产品决策比较多家做法，交付含原图、设计取舍和验证建议的报告 | 本项目 `mobbin-competitor-research` |

本项目独立开发。在线查图仍需 Mobbin 授权。

## 安装与常见问题

**跨项目安装**　将整个 [mobbin-competitor-research](mobbin-competitor-research/) 文件夹复制到下列位置。先备份同名目录，再重开会话，按技能名调用。

| 工具 | 安装后应能找到 |
| --- | --- |
| Codex | `~/.agents/skills/mobbin-competitor-research/SKILL.md` |
| Claude Code | `~/.claude/skills/mobbin-competitor-research/SKILL.md` |

**只有一张图能分析流程吗？** 一张图只能说明当前状态。要比较操作前后，请按顺序编号，把同一版本、同一次操作的截图放在同一目录。不同平台或版本分开存放。

**能确认当前价格或转化效果吗？** 旧图只说明当时的界面。要查现价，请允许核对当地官网和商店，注明日期。设计动机属于推测，真实转化效果需要数据验证。

**可以分享报告吗？** 报告内嵌原图。交给 AI 前先脱敏，分享前核对授权和遮挡效果。不要将素材、缓存或报告提交到仓库。

[技能说明](mobbin-competitor-research/SKILL.md) · [报告字段](mobbin-competitor-research/references/report.md) · [Mobbin 搜索方法](mobbin-competitor-research/references/mobbin.md) · [测试](tests/test_report.py)
