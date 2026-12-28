# Mobbin 竞品 UI 调研

给 AI 一个产品问题和几组截图，拿到一份能从建议点回原图的 HTML 报告。适合产品经理和设计师在定方案前，比较各家怎么做、为什么这样做、自己该先试什么。

[English](README.en.md) · [下载交互示例](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/examples/demo.html) · [下载完整项目](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip) · [下载 Skill](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)

## 01 · 效果展示

> 免费额度用完，要告诉用户几点恢复吗？如果暂时不升级，关闭弹窗后，刚才写的内容还在吗？

[![两款虚构助手的升级提示，只有乙写了恢复时间](assets/report-preview.svg)](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/examples/demo.html)

**试着点一次**　下载示例，用浏览器打开。点流程图里的「关闭升级提示」，对照两张原图。展开「设计取舍与验证」，看怎么判断草稿只是暂时可见，还是离开再回来也能继续编辑。

示例用两款虚构助手演示。恢复时间和草稿保留分开验证，避免同时改了两处却说不清哪处起作用。

## 02 · 核心功能

| 调研环节 | 报告能回答什么 |
| --- | --- |
| 选择样本 | 谁在解决相同的问题？哪些产品、平台或版本要分开看？ |
| 拆解交互 | 从哪里进入？能选什么？操作后发生了什么？退出后能否继续？ |
| 横向对比 | 各家有哪些做法？差异在哪一步改变了用户的选择？ |
| 分析设计原因 | 哪个界面细节支持这个解释？还有什么可能？如何区分？ |
| 给出建议 | 先试哪一处？适用于谁？观察什么结果，何时停下？ |
| 回看原图 | 点流程图看分析，点图号看原图，同一记录内可逐张翻看。 |

## 03 · 为什么用这个 Skill

| 你要解决的问题 | 从哪里开始 |
| --- | --- |
| 想看看其他产品的页面、流程，或找改版灵感 | [Mobbin 官方 Skills](https://github.com/mobbin/skills)，适合查设计参考。 |
| 已经有自己的界面，想知道下一版该改什么 | 用这个 Skill，把现状和竞品放在同一步比较，给出有依据的改动建议。 |
| 评审时有人问「凭什么这么判断」 | 从建议回到原图，分清可见事实、设计假设和仍需验证的效果。 |

## 04 · 安装与配置

**本地使用**　[下载完整项目](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip)，解压后用 AI 工具打开项目文件夹。双击 `使用指南.html`，选工具、题目和资料来源，复制指令。

**网页使用**　[下载 Skill 压缩包](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)，在支持该格式的账号中导入，附上已脱敏的截图。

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

**准备资料**　自己的截图按 `素材/产品名（平台、版本、记录）/01.png` 分组。涉及点击或返回时，附简短操作说明或录屏时间点。想让 AI 查图，先[连接并授权 Mobbin MCP](https://docs.mobbin.com/mcp/clients/overview)。

## 05 · 使用示例

**会员体系与定价**

```text
用 mobbin-competitor-research 调研 10 款头部 AI 产品的美国个人会员。
用已授权的 Mobbin 查图，查官网核对现价和日期。分开看网页、桌面端、iOS 和 Android。
比较套餐权益、月付与年付总额、试用和续费。区分主动升级、用量耗尽和加购入口。
如果首版只能做一个升级入口，建议放在哪一步？给出原图和验证方法。
```

**新用户引导**

```text
用 mobbin-competitor-research，只看附件中三款笔记 App 的首次使用记录。
比较先选模板和直接写第一条笔记。哪些步骤能跳过？退出再回来保留了什么？
```

**单个功能**

```text
用 mobbin-competitor-research，只看我发的搜索无结果页。
比较保留关键词和推荐相近内容的取舍。只有静态图时，标明哪些操作还要实测。
```

**自己的产品与竞品**

```text
用 mobbin-competitor-research，第一组是我们的界面，另外两组是竞品。只看附件。
用户关掉升级提示后要继续写作。找出最影响继续写作的一处差异，设计一个只改一处的对照测试。
```

## 06 · 工作流程

```mermaid
flowchart LR
  A[明确要做的决定] --> B[选同一任务的样本] --> C[核对原图与动作]
  C --> D[比较做法与原因] --> E[给出建议和验证方法] --> F[生成并检查报告]
```

一份蓝白文档，固定四节。**调研结论 → 竞品对比 → 设计分析 → 竞品完整流程**。建议默认展开，截图放在分析和流程里。

## 07 · 常见问题

**必须有 Mobbin 账号吗？** 用自己的截图可以离线完成。在线查图需要相应权限和额度。

**我的工具只能聊天怎么办？** 可以先整理可核实的文字观察。生成完整文件需要上面列出的运行条件。

**能分析自己的产品吗？** 可以。说明哪一组是自己的界面、用户想完成什么、哪里遇到问题。

**怎么避免看图猜操作？** 单张图只写可见状态。连续交互需要同一记录的相邻画面和操作依据。脚本检查字段与图号，原图含义和设计原因仍需人工复核。

**交付什么文件？** 每次一份可离线打开的 HTML，可通过浏览器打印为 PDF。默认跟随提问语言，也可指定中文或英文。报告内嵌图片，分享前请复查隐私和使用权限。

---

Cathy · [执行说明](mobbin-competitor-research/SKILL.md) · [交互分析方法](mobbin-competitor-research/references/interaction.md) · [Mobbin 文档](https://docs.mobbin.com/mcp/clients/overview)
