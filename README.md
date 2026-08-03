# inticore-pptx

[English](README.md) | [简体中文](README.zh-CN.md)

[![Validate skill](https://github.com/ZYX121212/inticore-pptx/actions/workflows/validate-skill.yml/badge.svg)](https://github.com/ZYX121212/inticore-pptx/actions/workflows/validate-skill.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Turn approved full-slide visual blueprints or supplied slide images into native, editable PowerPoint files.

The core workflow is runtime-independent. Codex keeps its native Presentations and ImageGen path; Claude Code, WorkBuddy, Cursor, Gemini CLI, OpenCode, and other filesystem-based agents can use host capabilities or the bundled portable PptxGenJS and LibreOffice fallback.

inticore-pptx uses a two-stage workflow:

1. Generate and approve full-slide visual blueprints when the user starts from content.
2. Reconstruct each approved page with editable PowerPoint text, shapes, tables, timelines, connectors, and charts.

Raster images are retained only for photographs or complex illustrations. They must be split into the smallest semantically complete units so that each asset can be moved, resized, replaced, or removed independently. Complete slide images and composite illustration strips are not embedded in the final PPTX.

## Highlights

- Image or screenshot to editable PPTX
- Content to ImageGen blueprint to editable PPTX
- Exact wording and data preservation
- Native PowerPoint text, tables, diagrams, timelines, borders, and connectors
- Background and crop-matte matching
- Minimum-semantic-unit raster asset policy
- Actual PPTX rendering and overflow validation
- Runtime adapters for Codex, Claude Code, and Tencent WorkBuddy
- Portable PptxGenJS authoring and LibreOffice/Poppler rendering fallback
- Deterministic Skill ZIP packaging for SkillHub and manual import

## Example

The following three-slide quadruped embodied-intelligence report was generated with inticore-pptx. These images are renders of the final PowerPoint file, not full-slide background images.

### 01 — Cover

![Quadruped embodied intelligence cover](examples/quadruped-embodied-intelligence/slide-01-cover.png)

### 02 — Seven-layer system architecture

![Seven-layer quadruped embodied intelligence architecture](examples/quadruped-embodied-intelligence/slide-02-architecture.png)

### 03 — Technology evolution

![Quadruped embodied intelligence technology evolution](examples/quadruped-embodied-intelligence/slide-03-evolution.png)

[Download the native editable PPTX](examples/quadruped-embodied-intelligence/quadruped-embodied-intelligence-editable.pptx)

In the downloadable file, text, cards, timelines, borders, connectors, and labels are native PowerPoint objects. The complex line illustrations are retained as independent minimum-semantic-unit assets rather than one composite image strip.

## Installation

### Universal Agent Skills installer — recommended

Install globally for Codex without cloning the repository:

```bash
npx skills add ZYX121212/inticore-pptx -g -a codex -y
```

Install for another supported agent by changing the target:

```bash
npx skills add ZYX121212/inticore-pptx -g -a claude-code -y
npx skills add ZYX121212/inticore-pptx -g -a cursor -y
npx skills add ZYX121212/inticore-pptx -g -a gemini -y
npx skills add ZYX121212/inticore-pptx -g -a opencode -y
```

Use `-a '*'` to install for every agent detected by the installer.

### Tencent WorkBuddy

The portable package is compatible with WorkBuddy's filesystem-based Skill runtime. Until the public Tencent SkillHub listing is approved, import the Skill directory from GitHub or upload the ZIP produced by the `Validate skill` workflow:

```text
https://github.com/ZYX121212/inticore-pptx/tree/main/skills/inticore-pptx
```

After the SkillHub listing is live, installation will be:

```bash
skillhub install inticore-pptx --dir ~/.workbuddy/skills/
```

### Built-in Codex Skill Installer

Paste this into a Codex task:

```text
$skill-installer install https://github.com/ZYX121212/inticore-pptx/tree/main/skills/inticore-pptx
```

### Codex Plugin marketplace

Add the Inticore marketplace and install the packaged plugin:

```bash
codex plugin marketplace add ZYX121212/inticore
codex plugin add inticore-pptx@inticore
```

Start a new Codex task after installation so the bundled Skill is loaded.

### Manual fallback

Manual cloning remains available for contributors:

```bash
git clone https://github.com/ZYX121212/inticore-pptx.git
```

The helper scripts list their Python dependencies in `skills/inticore-pptx/requirements.txt`. Portable JavaScript authoring uses the pinned `skills/inticore-pptx/package-lock.json`.

## Usage

Examples:

    Use $inticore-pptx to recreate this screenshot as a native editable PPTX.

    Use $inticore-pptx to design slide blueprints from this content. Show me the images first, then create the editable PPTX after I approve them.

The Skill detects the active runtime before authoring. A host presentation or image capability is preferred when available; otherwise it uses the documented portable fallback. Pixel-perfect acceptance always requires an actual-PPTX renderer.

## Repository layout

```text
inticore-pptx/
├── .codex-plugin/plugin.json
├── .agents/plugins/marketplace.json
├── skills/
│   └── inticore-pptx/
│       ├── SKILL.md
│       ├── agents/
│       ├── package.json
│       ├── references/
│       └── scripts/
└── examples/
```

## License

MIT
