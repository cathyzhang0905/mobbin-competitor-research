# Mobbin 竞品 UI 调研

用 Mobbin 或自己的截图对比产品设计，生成一份能从建议点回原图的中文 HTML 报告。

[English](README.en.md) · [下载示例报告](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/demo.html) · [下载完整项目](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip)

## 免费额度用完了，升级按钮旁要写恢复时间吗？

[![两款虚构产品的升级提示对比，乙助手多写了恢复时间](assets/report-preview.svg)](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/demo.html)

[Mobbin 官方 Skills](https://github.com/mobbin/skills) 可以帮你找页面和流程。这个 Skill 进一步比较各家的取舍，给出建议和验证方法。

## 开始调研

- **本地**　解压完整项目，用 Codex、Cursor 等工具打开项目目录。打开 `使用指南.html`，选工具，复制指令。
- **网页**　[下载技能包](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)，在支持上传的账号中导入，附上已脱敏的截图。

```text
使用 mobbin-competitor-research，只看我提供的两张截图。
比较额度用完时的提示。要不要写恢复时间？怎么验证？
```

<details>
<summary>安装与权限 · 9 款本地工具和 3 个网页端</summary>

需要能看图、运行 Python 3.10+ 和导出 HTML。导入图片需 ffmpeg 或 Pillow。各客户端尚未逐一实测。

**用自己的截图**　网页端直接附图，本地按 `素材/产品名（平台）/01.png` 存放。报告内嵌原图，分享前检查敏感信息。

**用 Mobbin 查图**　先[授权 Mobbin MCP](https://docs.mobbin.com/mcp/clients/overview)，把指令中的截图要求换成「只用已授权的 Mobbin 搜索」。

**网页端**　[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude (Web)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Manus](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus)。ChatGPT 需确认工作区接受此格式，Claude 需开启代码执行。

**安装到已有项目**　在解压目录运行以下命令，替换工具代号和项目路径。Kimi Code CLI 使用 Git 项目根目录。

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
