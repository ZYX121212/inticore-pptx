# Codex adapter

Use this adapter when the active host is Codex.

1. Use the available Presentations Skill for every PPTX task. Read it completely, including its required artifact-tool, export, rendering, inspection, notes, and overflow instructions.
2. Use Codex ImageGen for Route B when available. Display the generated blueprint and wait for approval before reconstruction.
3. Prefer the bundled workspace presentation runtime and `@oai/artifact-tool` when required by the Presentations Skill.
4. Treat the artifact preview as diagnostic. Render the exported PPTX with the Presentations Skill's authoritative renderer.
5. If bundled dependencies are unavailable, use the portable adapter without weakening the acceptance gate.

The Codex Plugin manifest and marketplace are distribution conveniences only. They do not alter the core reconstruction contract.
