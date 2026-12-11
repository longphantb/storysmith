---
name: ss-proof
description: Writes manual test cases for testers and QA from accepted stories, one file per feature, covering every acceptance criterion, rule boundary, edge case and UI state, handed off as the CSV or JSON the project locked. Optional. Use only when the user explicitly names ss-proof or /ss-proof; never start it from another request, a hand-off or a station. Do NOT use for stories or acceptance criteria (use ss-craft), implementation plans, code tests or the Verify gate (use ss-forge), or publishing (use ss-ship).
---

Load and follow the Storysmith skill at `${CLAUDE_PLUGIN_ROOT}/skills/ss-proof/SKILL.md`. Treat this invocation as `/ss-proof` and keep all runtime references anchored to that skill directory.
