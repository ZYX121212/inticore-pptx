# WorkBuddy adapter

Use this adapter when the active host is Tencent WorkBuddy.

1. Inspect the currently enabled Skills and connectors for `tencent-pptx`, `tencent-local-office-edit`, image generation, filesystem access, shell execution, and image inspection.
2. For Route B, prefer the bundled `tencent-pptx` Skill when enabled. Read its complete SKILL.md and the route-specific references it requires. Use its managed Node runtime, page DSL, validation, and `present_files` preview exactly as documented.
3. A full-slide render produced from the provisional editable PPTX may serve as the Route B approval blueprint. After approval, freeze that render and continue iterating the same native deck against the frozen reference; do not flatten it into a slide image.
4. For Route A or strict pixel reconstruction, use `tencent-pptx` only after a renderer proof shows its page DSL can reproduce every P0/P1 element. Otherwise use the portable PptxGenJS adapter, which gives direct geometry control.
5. Use WorkBuddy's enabled image capability for Route B when the design needs generated photography or illustration. If none is enabled, use the portable blueprint fallback or ask the user to enable a trusted image connector.
6. Keep task files in a user-authorized project directory. Do not write into WorkBuddy application resources or modify its global configuration as part of slide creation.
7. Render with an enabled native presentation renderer when it returns per-slide images from the actual PPTX; otherwise use LibreOffice/soffice and Poppler through `scripts/render_pptx.py`.
8. If a completed deck is edited through `tencent-local-office-edit`, rerender and repeat the full pixel and overflow checks. Never assume a UI edit preserved the contract.
9. Report missing shell, Node, Python, font, or renderer capabilities precisely. Do not label a draft pixel-perfect when the renderer contract cannot be executed.

Install the Skill under `~/.workbuddy/skills/inticore-pptx/` or through the Tencent SkillHub package. Restart or reload Skills after installation when WorkBuddy requires it.
