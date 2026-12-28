<h1 align="center">Mobbin Competitive UI Research</h1>

<p align="center"><strong>Ask a product question. Compare flows with Mobbin or your own screenshots.<br>Trace recommendations to the original screens in one Chinese HTML report.</strong></p>

<p align="center"><a href="README.md">中文</a> · <a href="#report-preview">Preview</a> · <a href="#quick-setup">Choose a tool</a> · <a href="#examples">Prompts</a> · <a href="#faq">FAQ</a></p>

## Report preview

**When users reach the free limit, should the upgrade prompt show the reset time?**

[![Fictional example in Chinese. Follow a recommendation to a comparison, then open a source screen.](assets/report-preview.svg)](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/demo.html)

**See the result**　[Download the demo](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/demo.html) and open it in a browser. Select 提示文案 to compare two fictional products, then click a detail to inspect the full screen.

**Try your own question**　[Download the project](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip), unzip it, and open `使用指南.html`. Choose English, select your tool, and copy the generated prompt.

## Key features

| Four sections in one report | What you can do |
| --- | --- |
| **01 Findings** | Choose a test, review its assumptions and success criteria, and see when to stop. Follow a clickable flowchart for ordered tasks. |
| **02 Comparison** | Compare the same step across web, desktop, and mobile. Filter tables together when they cover the same four or more products. |
| **03 Design analysis** | Inspect details side by side. See where each approach fits and which explanations remain hypotheses. |
| **04 Product flows** | Check full screens, wording, sources, and missing steps. Keep versions, platforms, and sessions separate. |

## Quick setup

### Online

[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude (Web)](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Manus](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus)

[Download the skill-only ZIP](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip). Follow your platform’s instructions above, enable the skill, and attach redacted screens. Claude on the web requires code execution. Manus accepts ZIP uploads. For ChatGPT, check that your workspace allows skill uploads and accepts this format.

The environment needs access to the skill scripts, image input, Python 3.10+, and HTML file export. Screenshot import requires ffmpeg or Pillow. Web clients have not been individually tested. Use a local project if any requirement is missing.

### Local project

Codex · Claude Code · Cursor · GitHub Copilot (VS Code) · Kimi Code CLI · OpenCode · Qwen Code · Antigravity IDE · Kiro IDE

[Download and unzip the project](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip). **For a first run**, open the folder containing `使用指南.html` in one of the tools above and ask it to read `mobbin-competitor-research/SKILL.md` first. For screenshot import use Python 3.10+ and either ffmpeg or Pillow. Choose a vision-capable model and allow project scripts.

<details>
<summary>Install in another project · Commands and paths for 9 tools</summary>

Run this command from the extracted folder. Replace `cursor` with the installer ID and provide an existing project root. The installer copies only skill files and refuses to overwrite a different version.

```bash
python3 install.py cursor --project "/path/to/project"
```

| Tool and official docs | Installer ID | Project directory |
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

Alternatively, copy the entire [mobbin-competitor-research](mobbin-competitor-research/) folder into the listed directory. Reopen your project and request the skill by name. For Kimi Code CLI, use the Git project root. The table covers project installation. Full research runs have not been tested in every client.

</details>

## Examples

**Your own screens**　Attach labeled screenshots online or organize local images as `素材/App name (platform)/01.png`.

```text
Use mobbin-competitor-research with only the screenshots I provide. Do not search online.
Should our AI assistant show the reset time when users hit their free limit?
Compare messages and visible actions. Recommend a test and deliver one Chinese HTML report linked to the screens.
```

**Mobbin search**　[Connect and authorize Mobbin MCP](https://docs.mobbin.com/mcp/clients/overview) separately. Installing the skill does not grant Mobbin access.

```text
Use mobbin-competitor-research with authorized standard Mobbin search only.
Compare ChatGPT, Claude, and Grok on web and iOS separately.
Where do users see upgrades when looking for plans or hitting a usage limit? Flag gaps and keep versions separate.
```

## Official Mobbin skills

Try the [official Mobbin skills](https://github.com/mobbin/skills) for references, flow searches, and redesigns. This independent project helps PMs and designers compare products, explain trade-offs, and plan a test in a single report. You can use your own screenshots alone.

## FAQ

**Can one screen prove a sequence?** It documents one visible state. Include before and after views from the same session and version.

**Can past screens confirm current prices or conversion?** Check dated official sources in the relevant market for prices. Conversion claims need measured outcomes.

**Can I share reports?** Reports embed full screens. Redact sensitive information before sending images to a model. Check permissions and redactions before sharing. Keep real screenshots, caches, and reports out of Git.

[Skill](mobbin-competitor-research/SKILL.md) · [Schema](mobbin-competitor-research/references/report.md) · [Search](mobbin-competitor-research/references/mobbin.md) · [Tests](tests/)
