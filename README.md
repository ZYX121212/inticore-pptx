# inticore-pptx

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

## Installation

Clone the repository and copy the contained skill folder into your Codex skills directory:

    git clone https://github.com/ZYX121212/inticore-pptx.git
    cp -R inticore-pptx/inticore-pptx ~/.codex/skills/inticore-pptx
    python3 -m pip install -r ~/.codex/skills/inticore-pptx/requirements.txt

Restart Codex after installation.

## Usage

Examples:

    Use $inticore-pptx to recreate this screenshot as a native editable PPTX.

    Use $inticore-pptx to design slide blueprints from this content. Show me the images first, then create the editable PPTX after I approve them.

The skill expects the companion Presentations capability and ImageGen capability to be available in the Codex environment.

## Repository layout

    inticore-pptx/
    ├── SKILL.md
    ├── agents/
    ├── references/
    └── scripts/

## License

MIT
