<h1 align="center">Mobbin 竞品 UI 调研</h1>

<p align="center"><strong>告诉 AI 你要做的产品决策。它会用 Mobbin 或你的截图对比各家的做法，<br>生成一份中文 HTML 报告，点开建议就能查到对应原图。</strong></p>

<p align="center"><a href="README.en.md">English</a>　·　<a href="#报告预览">看效果</a>　·　<a href="#快速安装">选工具</a>　·　<a href="#使用示例">复制指令</a>　·　<a href="#常见问题">常见问题</a></p>

## 报告预览

**免费额度用完时，升级按钮旁要不要写明恢复时间？**

[![虚构示例。查看建议、对比两个产品的文案，再点回对应界面。](assets/report-preview.svg)](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/demo.html)

**先看报告**　[下载示例报告](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/demo.html)，用浏览器打开。点「提示文案」看两款虚构产品的设计差异，再点图核对依据。

**自己试一次**　[下载完整项目](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip)，解压后打开 `使用指南.html`，选工具、写问题、复制指令。

## 核心能力

| 一份报告，固定四节 | 可以用它做什么 |
| --- | --- |
| **01 调研结论** | 选出先试的方案，说明适用条件、验证指标和何时放弃。步骤明确时用可点击的流程图串起来。 |
| **02 竞品对比** | 按同一任务分开比较网页、桌面和手机。跨端表覆盖相同的 4 家及以上产品时可联动筛选。 |
| **03 设计分析** | 把几种做法按问题分组，用关键局部图分析各自的好处和代价，标明哪些是推测。 |
| **04 竞品完整流程** | 点开原图查文案、来源和缺失步骤。不同版本、平台和案例分别呈现。 |

## 快速安装

### 在线使用

[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude (Web)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Manus](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus)

[下载只含 Skill 的 ZIP](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)。在有权限的账号中按上方官方说明导入，启用后附上脱敏截图。Claude 网页版需开启代码执行，Manus 支持上传 ZIP。ChatGPT 请先确认工作区有 Skills 上传入口并接受此格式。

生成报告需要能读取技能脚本、看图、运行 Python 3.10+ 和导出 HTML。导入截图需要 ffmpeg 或 Pillow。网页端尚未逐一实测，缺少条件时可改用本地项目。

### 本地使用

Codex · Claude Code · Cursor · GitHub Copilot (VS Code) · Kimi Code CLI · OpenCode · Qwen Code · Antigravity IDE · Kiro IDE

[下载并解压项目](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip)。**第一次使用**只需用上方任一工具打开含 `使用指南.html` 的目录，让它先读 `mobbin-competitor-research/SKILL.md`。导入图片需要 Python 3.10+ 和 ffmpeg 或 Pillow。选择能看图的模型并允许执行项目脚本。

<details>
<summary>安装到其他项目 · 查看 9 款工具的安装命令和目录</summary>

在解压目录运行下面的命令。把 `cursor` 换成表中代号，路径换成已有项目的根目录。安装程序只复制技能文件，遇到已有不同版本会停止。

```bash
python3 install.py cursor --project "/path/to/project"
```

| AI 工具与官方说明 | 安装代号 | 项目内的目录 |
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

也可以手动把整个 [mobbin-competitor-research](mobbin-competitor-research/) 文件夹复制到对应目录。重新打开项目，按技能名调用。Kimi Code CLI 请从 Git 项目根目录加载。表格列的是项目安装方式，尚未逐一实测各客户端的完整调研过程。

</details>

## 使用示例

**已有截图**　在线使用请附图并标注产品和平台。本地使用请按 `素材/产品名（平台）/01.png` 分组。

```text
使用 mobbin-competitor-research，只看我提供的截图，不联网搜索。
我们在做 AI 助手，免费额度用完时，要不要写明恢复时间？
对比各家的提示和可见操作，给出一个可验证的改动。生成一份能查回原图的中文 HTML 报告。
```

**想用 Mobbin 查图**　先在所选工具中[接入并授权 Mobbin MCP](https://docs.mobbin.com/mcp/clients/overview)。安装 Skill 不含 Mobbin 权限。

```text
使用 mobbin-competitor-research，仅用已授权的 Mobbin 普通搜索。
比较 ChatGPT、Claude、Grok 的会员入口，网页和 iOS 分开看。
主动找会员和额度用完时，用户分别在哪里看到升级提示？缺图就标明，不要跨版本拼接。
```

## 与 Mobbin 官方 Skills 的区别

找页面、查流程、参考已有界面改版，可以用 [Mobbin 官方 Skills](https://github.com/mobbin/skills)。这个独立项目面向要做产品决策的 PM 和设计师，重点是用一份报告讲清多家产品的差异、设计取舍和验证方案，也支持只用自有截图。

## 常见问题

**一张图能证明操作流程吗？** 只能证明当时的可见状态。要分析变化，请提供同一版本同一次操作的前后画面。

**历史截图能说明现价或转化效果吗？** 现价需另查当地官网和商店并注明日期。转化效果要靠数据验证。

**可以分享报告吗？** 报告内嵌原图。交给模型前先脱敏，分享前核对授权和遮挡效果。不要把真实截图、缓存或报告提交到仓库。

[技能说明](mobbin-competitor-research/SKILL.md) · [报告字段](mobbin-competitor-research/references/report.md) · [搜索方法](mobbin-competitor-research/references/mobbin.md) · [测试](tests/)
