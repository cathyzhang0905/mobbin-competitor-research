<h1 align="center">Mobbin Competitive UI Research</h1>

<p align="center"><strong>Compare product flows with Mobbin or your own screenshots.<br>Get a design recommendation and trace each finding to its source.</strong></p>

<p align="center">Codex · Claude Code　｜　One offline HTML report in Chinese　｜　<a href="README.md">中文</a></p>

<p align="center"><a href="#quick-start">Quick start</a> · <a href="#report-structure">Report</a> · <a href="#examples">Examples</a> · <a href="#official-mobbin-skills">Official skills</a> · <a href="#installation-and-faq">Install &amp; FAQ</a></p>

![Illustrated Chinese report on subscription flows. Compare entry points, benefits, billing cycles, and the return to the original task after purchase.](assets/report-preview.svg)

## Quick start

You need Codex or Claude Code, Python 3.10+, and ffmpeg. You can try the skill without installing it globally.

**1. Open the project**

[Download the ZIP](https://github.com/cathyzhang0905/mobbin-competitor-research/archive/refs/heads/main.zip) and extract it. In your AI tool, open the folder containing both `使用指南.html` and `mobbin-competitor-research/`.

**2. Choose a source**

| Source | What to prepare |
| --- | --- |
| Your screenshots | No Mobbin account required. Create a folder called `素材`. Save one plan screen per product on the same platform, for example `素材/App A (iOS)/01.png` and `素材/App B (iOS)/01.png`. |
| Mobbin | Connect and authorize [Mobbin MCP](https://docs.mobbin.com/mcp/introduction) in your AI tool using an eligible account. |

**3. Run your first comparison**

Paste the prompt below for local screenshots or jump to the [Mobbin example](#find-upgrade-entry-points-with-mobbin).

```text
Read mobbin-competitor-research/SKILL.md first. Use only the screens in 素材. Do not search online.
We’re designing a subscription page for an AI assistant. How does each product explain what an upgrade unlocks?
Compare benefits, pricing, and purchase buttons. Recommend one change and how to test it.
Deliver one Chinese HTML report with links from findings to the original screens.
```

**Check the result**　Open the generated `index.html` in a browser. Follow a finding to the analysis, then select a detail to check the full screen and source.

## Report structure

Each report has four sections. When the evidence supports an ordered sequence, the first section includes a clickable flowchart.

| Section | Question | Subscription example |
| --- | --- | --- |
| 01 调研结论 · Findings | What should we test first? | Test a revised upgrade prompt. Do more people resume the original task after purchase? |
| 02 竞品对比 · Comparison | Where do products differ? | Compare entry points, prices, and billing cycles separately for web, iOS, and Android. |
| 03 设计分析 · Design analysis | What might explain a design choice? | Compare an upgrade in Settings with a prompt at the usage limit and consider the trade-offs. |
| 04 竞品完整流程 · Product flows | Which screen supports the claim? | Review full screens, wording, sources, and missing steps by product, platform, and version. |

## Examples

### Find upgrade entry points with Mobbin

```text
Read mobbin-competitor-research/SKILL.md first. Use only authorized standard Mobbin search.
Compare ChatGPT, Claude, and Grok. Keep web and iOS separate.
Where do people find upgrades by choice? What appears when they hit the free limit?
Explain the trade-offs with screenshots. Flag missing screens and keep versions separate.
```

### Ask a different product question

Open the downloaded `使用指南.html` in a browser and select **English**. Choose a topic, tool, and sources. Copy the prompt into your AI tool.

| Decision | Example question |
| --- | --- |
| Set subscription prices | Compare monthly and annual plans, trials, and renewals across 10 AI products. Where is the actual charge easiest to understand? |
| Handle an empty search | Should users edit the query or see alternatives first? Compare query retention and retry actions. |
| Start a first project | Do new users see a blank page or templates first? Can they skip the choice and return to it? |

## Official Mobbin skills

| Task | Where to start |
| --- | --- |
| Find a screen or flow, or redesign an existing interface using references | [Official Mobbin skills](https://github.com/mobbin/skills) |
| Compare products around one decision and deliver a report with screenshots, trade-offs, and a proposed test | This project, `mobbin-competitor-research` |

This is an independent skill. Use your own screenshots or connect Mobbin for search.

## Installation and FAQ

**Reuse across projects**　Copy the entire [mobbin-competitor-research](mobbin-competitor-research/) folder into the appropriate skills directory. Back up any existing copy, then start a new session and request the skill by name.

| Tool | Path after installation |
| --- | --- |
| Codex | `~/.agents/skills/mobbin-competitor-research/SKILL.md` |
| Claude Code | `~/.claude/skills/mobbin-competitor-research/SKILL.md` |

**Can one screenshot establish a flow?** One screen documents one state. Number before and after shots from the same session in order. Keep platforms and versions in separate folders.

**Can a screenshot verify current prices or conversion?** Historical screens show past UI. Allow access to official sites and app stores in your region for dated pricing checks. Design intent is a hypothesis. Conversion claims require measured outcomes.

**Can I share a report?** Reports embed full screenshots. Redact sensitive details before sending anything to an AI tool and check permissions before sharing. Keep screenshots, caches, and reports out of Git.

[Skill instructions](mobbin-competitor-research/SKILL.md) · [Report schema](mobbin-competitor-research/references/report.md) · [Mobbin search](mobbin-competitor-research/references/mobbin.md) · [Tests](tests/test_report.py)
