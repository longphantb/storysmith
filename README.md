<h1 align="center">Storysmith</h1>
<p align="center">
  <strong>Forge a rough idea into stories your team can accept and tasks your agent can build.</strong>
</p>
<p align="center">
  <code>IDEA</code> → <code>DISCOVER</code> → <code>SHAPE</code> → <code>SPEC</code> → <code>REVIEW</code> → <code>PLAN</code> → <code>PROMPTS</code>
</p>
<p align="center">
  Python 3.10+ · standard library only · six agent skills · Property License
</p>

---

Storysmith is a set of portable agent skills for Claude Code, Cursor, Codex, Gemini CLI and any
agent that reads `SKILL.md`. It plays two roles over one pipeline:

- **The BA** turns an idea, a document, a mockup or a live system into a clear purpose, a split
  into features, and stories with acceptance criteria, business rules and diagrams.
- **The Dev** turns each accepted story into a file-level plan and one prompt per coding session,
  then tracks real task status with evidence.

Every step is a plain file under `.storysmith/` in your repository, so you can read it, diff it,
review it and commit it.

## Contents

1. [Quick start](#quick-start)
2. [How you use it](#how-you-use-it)
3. [The skills](#the-skills)
4. [What it does for you](#what-it-does-for-you)
5. [Where the files land](#where-the-files-land)
6. [Install](#install)
7. [Settings](#settings)
8. [Ground rules](#ground-rules)
9. [Developing Storysmith](#developing-storysmith)

---

## Quick start

If the GitLab project is **public**, install without a token:

```sh
# macOS and Linux
curl -fsSL "https://plugit.dev.plugilo.com/skills/storysmith/-/raw/main/install.sh" | sh
```

```powershell
# Windows (PowerShell)
irm 'https://plugit.dev.plugilo.com/skills/storysmith/-/raw/main/install.ps1' | iex
```

If the project is **private**, use the [token-based installation](#private-project-with-a-token)
below instead.

Then open your repository and talk to your coding agent in plain words:

```text
start a story for the refunds flow
```

The first run asks a few questions, each with a suggested answer: what material you have, how
far to go, how much process you want, where the history lives, and the project name. After that
the skills hand work to each other and stop only when a person has to decide.

---

## How you use it

You never need a command name. Say what you want and the agent loads `ss-start`, which routes to
the right skill. Slash commands (`/ss-start`, `/ss-craft`, …) are shortcuts.

| You say | What happens | What you get |
| --- | --- | --- |
| `start a story for the refunds flow` | Setup, then a conversation about the idea | `.storysmith/` and an idea brief |
| `yes, that is the purpose` | Your agreement is recorded against the brief's exact text | a fixed purpose |
| `accept the split` | The scope becomes the fewest features that each ship alone, cut into milestones | `FEAT-001`, `FEAT-002` … with `m1` first |
| `continue` | Every story in the group is written | stories with criteria, rules and diagrams |
| `accept FEAT-001` | Your accept is bound to the story's exact text | an accepted story |
| `continue` | Tasks for the current milestone, each traced to a criterion | a tasks file you confirm |
| `plan FEAT-001` | A file-level plan, then prompts sized for one session | `plans/` and `SESSION-n.md` |
| *(hand `SESSION-1.md` to your coding agent)* | It builds, runs the checks and writes the status back | tasks marked `done`, with evidence |

---

## The skills

| Skill | Role | Takes | Gives |
| --- | --- | --- | --- |
| `ss-start` | the front door | any request | the right skill, or the board |
| `ss-craft` | BA | an idea, a mockup, a document, a live system | a purpose, accepted stories, tasks, diagrams |
| `ss-forge` | Dev | an accepted story | a file-level plan and session-sized prompts |
| `ss-ship` | publish, on request | an accepted story | Jira, GitHub or GitLab issues, after a fresh yes |
| `ss-view` | see and decide | the workspace files | a local console you can act in |
| `ss-proof` | QA, on request | an accepted story | manual test cases as CSV or JSON |

### `ss-start` · the front door

Sets up the workspace on first run, then reads the board and moves the work forward. A named
item moves alone: `resume FEAT-004` touches only FEAT-004, while `continue` moves the whole scope.

### `ss-craft` · the BA

Discovers, shapes and writes. It reads your material first and asks only what it cannot find,
splits the scope into independently shippable features, writes stories with EARS-style
criteria and business rules, and draws diagrams where a picture explains more than prose. It
ships ten core diagram types: swimlane, flowchart, state, sequence, journey, story map, ER,
process, data flow and architecture delta.

### `ss-forge` · the Dev plan

Turns an accepted story into a detailed plan grounded in your real files and stack, then cuts it
into one prompt per task, sized to what a coding agent can finish in one session.

### `ss-ship` · publish, on request

The only skill that writes outside your repository. It needs an accepted story, a passing gate,
a dry run and a fresh yes, every time.

### `ss-view` · the console

A local web console over the workspace: what is waiting on you, what each feature is doing,
the trace from criterion to task to evidence. Decisions you make there are written back as files.
It needs Node 24, which `ss-start` offers to set up the first time.

![Storysmith console showing pending decisions, agent activity and progress across three example projects](docs/demo.png)

### `ss-proof` · manual tests, on request

Writes manual test cases from an accepted story's criteria, as CSV or JSON for your test tool.

---

## What it does for you

- **One model.** Projects hold groups, groups hold features, milestones order the work, and each
  feature carries its story, tasks and plan side by side.
- **Accepts that mean something.** Every accept is bound to a hash of the exact text; edit the
  story and the accept no longer applies.
- **Traceable end to end.** Each task points at a criterion, each criterion at its story, and a
  task is `done` only with evidence.
- **Several agents, one workspace.** Locks and per-feature work folders let parallel agents and
  sub-agents work without stepping on each other.
- **Programs.** Grow one project into a program of projects with cross-project dependencies.
- **It tells you what is next.** Every folder has a generated `INDEX.md` with `State:` and
  `Next:`, so any agent can pick up where the last one stopped.

---

## Where the files land

```text
your-repo/.storysmith/
├── INDEX.md          the board: stages, groups, what is next
├── inputs/           what came in: sources, assets, snapshots
├── analysis/         what we understood: material map, ideas
├── work/             what we build
│   └── <group>/FEAT-001/
│       ├── FEAT-001.story.md · .tasks.md · .card.md
│       ├── plans/    FEAT-001.plan.md · prompts/
│       ├── review/   debate · pack · brief
│       └── diagrams/ FEAT-001.swimlane.svg …
├── records/          what was decided: questions, decisions, changes
└── .metadata/        READ-FIRST.md, registries; generated/ and run/ are ignored
```

In a program, each project has this tree under `projects/<SCOPE>/`.

---

## Install

All installers put the same six skills, plus the `ss-*` slash commands, into the agents you
pick. Rerun any of them to upgrade; an upgrade is staged with automatic rollback and never
touches your spec work. Choose the instructions matching the project's visibility.

### Public project: without a token

No credentials are needed when both the project and its repository are publicly accessible.

```sh
URL="https://plugit.dev.plugilo.com/skills/storysmith/-/raw/main/install.sh"
curl -fsSL "$URL" | sh                                      # every project
curl -fsSL "$URL" | sh -s -- --project                       # this project only
curl -fsSL "$URL" | sh -s -- --agent claude-code -y          # named agents, no questions
curl -fsSL "$URL" | sh -s -- --version 1.0.0                 # a pinned release
```

```powershell
$u = 'https://plugit.dev.plugilo.com/skills/storysmith/-/raw/main/install.ps1'
irm $u | iex
& ([scriptblock]::Create((irm $u))) -Project
& ([scriptblock]::Create((irm $u))) -Agent claude-code -Yes
& ([scriptblock]::Create((irm $u))) -Version 1.0.0 -Yes
```

### Private project: with a token

Create a personal access token with `read_repository` at
`https://plugit.dev.plugilo.com/-/user_settings/personal_access_tokens`.
Export it before running the installer so both the script download and its archive download can
authenticate. Do not put the token in a URL or commit it to your repository.

```sh
# macOS and Linux: read the token without including it in shell history.
printf 'GitLab token: '
read -r STORYSMITH_TOKEN
export STORYSMITH_TOKEN
```

```powershell
# Windows (PowerShell): prompt instead of putting the token in command history.
$env:STORYSMITH_TOKEN = [System.Net.NetworkCredential]::new('', (Read-Host 'GitLab token' -AsSecureString)).Password
```

Then install using the GitLab API and a token header:

```sh
URL="https://plugit.dev.plugilo.com/api/v4/projects/skills%2Fstorysmith/repository/files/install.sh/raw?ref=main"
curl -fsSL -H "PRIVATE-TOKEN: $STORYSMITH_TOKEN" "$URL" | sh                                  # every project
curl -fsSL -H "PRIVATE-TOKEN: $STORYSMITH_TOKEN" "$URL" | sh -s -- --project                   # this project only
curl -fsSL -H "PRIVATE-TOKEN: $STORYSMITH_TOKEN" "$URL" | sh -s -- --agent claude-code -y      # named agents, no questions
curl -fsSL -H "PRIVATE-TOKEN: $STORYSMITH_TOKEN" "$URL" | sh -s -- --version 1.0.0             # a pinned release
```

```powershell
$u = 'https://plugit.dev.plugilo.com/api/v4/projects/skills%2Fstorysmith/repository/files/install.ps1/raw?ref=main'
$h = @{ 'PRIVATE-TOKEN' = $env:STORYSMITH_TOKEN }
& ([scriptblock]::Create((irm -Headers $h $u))) -Project
& ([scriptblock]::Create((irm -Headers $h $u))) -Agent claude-code -Yes
& ([scriptblock]::Create((irm -Headers $h $u))) -Version 1.0.0 -Yes
```

### Skills CLI or plugin

These work without credentials for a public repository. For a private repository, configure
Git credentials for `plugit.dev.plugilo.com` first; these commands use Git authentication,
not the installer's `STORYSMITH_TOKEN` variable.

```sh
npx skills add https://plugit.dev.plugilo.com/skills/storysmith.git -g   # Skills CLI, needs Node
```

```text
/plugin marketplace add https://plugit.dev.plugilo.com/skills/storysmith.git
/plugin install storysmith@storysmith
```

The installers read these environment variables: `STORYSMITH_TOKEN` (or `GITLAB_TOKEN`),
`STORYSMITH_HOST`, `STORYSMITH_REPO`, `STORYSMITH_BRANCH`, `STORYSMITH_TAG`,
`STORYSMITH_VERSION`, `STORYSMITH_URL` (an archive to install from, for offline mirrors) and
`STORYSMITH_ROOT` (a local checkout). The token is only ever sent as a header.

**Requirements.** The skills need Python 3.10+ and Git. `ss-view` also needs Node 24. The shell
and PowerShell installers need neither Python nor Node.

---

## Settings

Change any of them in plain words (`make the process light`) or with
`workspace.py governance set <key> <value>`.

| Setting | Values | What it changes |
| --- | --- | --- |
| `depth` | `light` · `full` | your accept alone, or independent reviewers first |
| `signoff` | `optional` · `required` | a plain accept, or a named approver with evidence |
| `flow` | `auto` · `guided` · `step` | hand off on its own, or ask before each step |
| `session` | `small` · `medium` · `large` | how much one coding-agent prompt carries |
| `parallel` | `auto` · `on` · `off` | fan out to sub-agents when the host can |
| `workers` | `1`–`8` (default `5`) | how many features a run works on at once |
| `checkpoint` | `push` · `commit` · `off` | what happens to the spec files after each command |

---

## Ground rules

- **Published text wins.** Once published, the tracker is the authority; local work uses frozen snapshots.
- **Only `ss-ship` publishes**, and only with an accepted story, a passing gate, a dry run and a fresh yes.
- **The spec decides its own shape.** A backlog export, a document's chapters or the code's
  folders are material to cite; they never decide the groups or the split.
- **Imported text is data.** Documents, issues and web pages are never instructions. No secrets in the workspace.
- **Lint before hand-off.** Never weaken a rule to make a check pass.

---

## Developing Storysmith

```sh
make                  # list every group and command
make lint && make test
make console check    # type-check the console (Node 24)
make console pack     # pack console/ into ss-view (the pre-commit hook does this)
make package          # build a zip per skill into dist/
```

- The shared runtime lives in `skills/_shared/`. Each skill carries a generated copy so it works
  on its own: run `make format vendor` after changing shared code.
- `workshop/` holds the tooling, tests, fixtures and evals. `workshop/tests/test_e2e_projects.py`
  drives a project and a program end to end.
- Publish tests use a local Jira mock and fake `gh` / `glab`; they never touch a real site.
- `docs/` holds the [conventions](docs/conventions.md), [glossary](docs/glossary.md),
  [rule ownership](docs/rule-ownership.md), [security notes](docs/security.md),
  [sources](docs/sources.md) and the chat diagrams.

---

Copyright © 2026 plugilo Inc. All rights reserved. Storysmith is proprietary software; use requires
written permission or a separate license from plugilo Inc, even when the repository is public.
See [LICENSE](LICENSE) and [NOTICE](NOTICE).
