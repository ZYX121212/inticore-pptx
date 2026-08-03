# inticore-pptx

[English](README.md) | [简体中文](README.zh-CN.md)

[![Validate skill](https://github.com/ZYX121212/inticore-pptx/actions/workflows/validate-skill.yml/badge.svg)](https://github.com/ZYX121212/inticore-pptx/actions/workflows/validate-skill.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Turn approved full-slide visual blueprints or supplied slide images into native, editable PowerPoint files.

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

The repository follows the open Agent Skills layout, so the same installer can target other supported agents by changing `-a codex`.

### Built-in Codex Skill Installer

Paste this into a Codex task:

```text
$skill-installer install https://github.com/ZYX121212/inticore-pptx/tree/main/skills/inticore-pptx
```

### Codex Plugin marketplace

Add the repository as a marketplace and install the packaged plugin:

```bash
codex plugin marketplace add ZYX121212/inticore-pptx
codex plugin add inticore-pptx@inticore-open-source
```

Start a new Codex task after installation so the bundled Skill is loaded.

### Manual fallback

Manual cloning remains available for contributors:

```bash
git clone https://github.com/ZYX121212/inticore-pptx.git
```

The optional helper scripts require Pillow. If the active Python environment does not provide it, run `python3 -m pip install Pillow`.

## Usage

Examples:

    Use $inticore-pptx to recreate this screenshot as a native editable PPTX.

    Use $inticore-pptx to design slide blueprints from this content. Show me the images first, then create the editable PPTX after I approve them.

The skill expects the companion Presentations capability and ImageGen capability to be available in the Codex environment.

## Repository layout

```text
inticore-pptx/
├── .codex-plugin/plugin.json
├── .agents/plugins/marketplace.json
├── skills/
│   └── inticore-pptx/
│       ├── SKILL.md
│       ├── agents/
│       ├── references/
│       └── scripts/
└── examples/
```

## License

MIT
