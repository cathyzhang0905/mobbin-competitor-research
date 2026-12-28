# Mobbin Competitive UI Research

Give your AI a product question and a set of screens. Get one HTML report with links from recommendations to original screens. Built for product managers and designers deciding which interaction to try next.

[中文](README.md) · [Download the interactive demo](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/examples/demo.en.html) · [Get the project](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip) · [Get the skill](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip)

## 01 · Preview

> When free usage runs out, should the upgrade prompt show the reset time? If I dismiss it, what happens to the message I just wrote?

[![Two fictional assistants. Only B shows the reset time.](assets/report-preview.en.svg)](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/examples/demo.en.html)

**Try it**　Open the downloaded demo in a browser. Select **After dismissal** in the diagram and compare the original screens. Expand **Trade-offs and tests** to see how to distinguish a draft that stays visible from one you can still edit when you return.

The two fictional assistants differ in both timing information and draft retention. Test those changes separately to learn which one matters.

## 02 · Features

| Research step | What you learn |
| --- | --- |
| Select products | Who solves the same problem? Which platforms and versions need separate rows? |
| Trace interactions | Where do people enter? What can they choose? What changes? Can they resume? |
| Compare patterns | Which approaches exist and at what step do choices diverge? |
| Explain design choices | Which visible detail supports the hypothesis? What else could explain it? |
| Recommend a test | What should change first, for whom, and when should the test stop? |
| Review the evidence | Jump to the analysis, open originals and browse screens from one session. |

## 03 · Why this skill

| Your question | Where to start |
| --- | --- |
| Where can I find screens, flows and redesign inspiration? | [Mobbin’s official skills](https://github.com/mobbin/skills) for design references. |
| What should we change in our next iteration? | Compare your current experience against competitors at the same step. Pick one change to test. |
| What supports this recommendation? | Follow a citation to the original screen. Separate observations, hypotheses and effects that need testing. |

## 04 · Installation

**Local**　[Download the project](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip), unzip it and open the folder in your AI tool. Open `使用指南.html` in your browser, select English, pick a tool, topic and sources, then copy the prompt.

**Web**　[Download the skill ZIP](https://github.com/cathyzhang0905/mobbin-competitor-research/raw/refs/heads/main/downloads/mobbin-competitor-research.zip). Import it if your account accepts this format. Attach redacted screenshots.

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

**Sources**　Group your images under `素材/Product (platform, version, session)/01.png`. Annotate actions or include recording timestamps. For online discovery, [connect and authorize Mobbin MCP](https://docs.mobbin.com/mcp/clients/overview).

## 05 · Usage

**Membership and pricing**

```text
Use mobbin-competitor-research to compare US individual plans for 10 leading AI products.
Use authorized Mobbin screens. Date and verify current prices on official sites.
Separate web, desktop, iOS and Android. Compare benefits, monthly prices, annual totals,
trials and renewals. Distinguish voluntary upgrades, usage limits and top-ups.
If we can ship one upgrade entry point, where should it go? Cite screens and propose a test.
```

**Onboarding**

```text
Use mobbin-competitor-research with only the attached first-run sessions from three note apps.
Compare choosing a template with starting a note immediately. What can I skip? What survives an exit?
```

**One feature**

```text
Use mobbin-competitor-research with only my empty search results screens.
Compare keeping the query with suggesting related items. Flag actions that need hands-on testing.
```

**Your product against competitors**

```text
Use mobbin-competitor-research with only the attachments. The first set is ours, the other two are competitors.
People need to resume writing after closing an upgrade offer. Find the most consequential difference.
Design a controlled test that changes just one thing.
```

## 06 · How it works

```mermaid
flowchart LR
  A[Define the decision] --> B[Match tasks] --> C[Check screens and actions]
  C --> D[Compare explanations] --> E[Recommend a test] --> F[Build and review]
```

One blue and white document with four sections. **Findings → Comparison → Design analysis → Product flows**. Recommendations are expanded. Screens appear alongside the analysis and flows.

## 07 · FAQ

**Do I need a Mobbin account?** Your own screens work offline. Online search requires appropriate access and quota.

**What if my tool only supports chat?** Start with verified written observations. File delivery needs the capabilities listed above.

**Can I include my product?** Yes. Identify your screens, the task and where users get stuck.

**How reliable are interaction claims?** A still supports visible states. A transition requires adjacent frames in one session and a documented action. Scripts check structure and citations. Review the images and reasoning yourself.

**What do I get?** One offline HTML file per task. Print to PDF in a browser. The report follows the request language unless you specify Chinese or English. Check embedded screens for privacy and usage rights before sharing.

---

Cathy · [Instructions](mobbin-competitor-research/SKILL.en.md) · [Interaction analysis](mobbin-competitor-research/references/interaction.en.md) · [Mobbin docs](https://docs.mobbin.com/mcp/clients/overview)
