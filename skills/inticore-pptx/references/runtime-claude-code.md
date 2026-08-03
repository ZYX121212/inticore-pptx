# Claude Code adapter

Use this adapter when the active host is Claude Code.

1. Inspect installed Skills, MCP servers, shell tools, Node, Python, fonts, and renderers before authoring.
2. Prefer an installed presentation Skill only when it preserves native editability and includes actual-PPTX rendering. Otherwise use the portable adapter.
3. Use an enabled image-generation MCP for Route B. If none exists, use the portable blueprint fallback; do not invent an unavailable image tool.
4. Use task-local dependencies and generated files. Do not install global npm or Python packages.
5. Use `scripts/render_pptx.py` with a fixed LibreOffice/Poppler renderer contract when no stronger host renderer exists.
6. Keep SKILL.md concise and load only the reference files named by the current workflow stage.

Install as a personal Skill under `~/.claude/skills/inticore-pptx/` or as a project Skill under `.claude/skills/inticore-pptx/`.
