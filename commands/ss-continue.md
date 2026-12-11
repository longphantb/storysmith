---
name: ss-continue
description: Resumes Storysmith from saved state. Use when asked to continue, go on, resume, or run the next station; stops for a decision, blocker, or pipeline end.
---

Load and follow the Storysmith skill at `${CLAUDE_PLUGIN_ROOT}/skills/ss-start/SKILL.md`. Treat this invocation as `/ss-start` with the request "continue": run `start.py`, then follow its `handoff` answer (`skills/_shared/references/handoff.md`) for the whole scope, or for the item named in the arguments. Keep all runtime references anchored to that skill directory.
