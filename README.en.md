# Mobbin Competitive UI Research

Compare designs using Mobbin or your own screenshots. Get one HTML report in Chinese with links from recommendations to the original screens.

[中文](README.md) · [Download the Chinese demo](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/demo.html) · [Download the project](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip)

## Should the upgrade prompt show when free usage resets?

[![Two fictional upgrade prompts. Only the second shows when free usage resets.](assets/report-preview.en.svg)](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/demo.html)

[Mobbin’s official skills](https://github.com/mobbin/skills) help you find screens and flows. This skill compares trade-offs, recommends a design, and suggests how to test it.

## Get started

- **Local**　Unzip the project and open the folder in Codex, Cursor, or another supported tool. Open `使用指南.html`, select English, choose your tool, and copy the prompt.
- **Web**　[Download the skill ZIP](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip), import it if your account supports uploads, and attach redacted screenshots.

```text
Use mobbin-competitor-research with only my two screenshots.
Compare the usage limit messages. Should we show the reset time? How would we test it?
```

<details>
<summary>Setup and permissions · 9 local tools and 3 web apps</summary>

You need image input, Python 3.10+, and HTML export. Screenshot import requires ffmpeg or Pillow. Not all clients have been tested.

**Your screenshots**　Attach them online or save them locally under `素材/App name (platform)/01.png`. Reports embed images. Check for sensitive details before sharing.

**Mobbin search**　[Authorize Mobbin MCP](https://docs.mobbin.com/mcp/clients/overview) and replace the screenshot instruction with “Use only authorized Mobbin search.”

**Web apps**　[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude (Web)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Manus](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus). Check that your ChatGPT workspace accepts this format. Enable code execution in Claude.

**Existing projects**　Run this from the unzipped folder with your tool ID and project path. For Kimi Code CLI use the Git project root.

```bash
python3 install.py cursor --project "/path/to/project"
```

| Official docs | Tool ID | Project directory |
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
