---
name: setup
description: Connect this machine and the current repository to ~/.agents. Only when the user types /setup.
---

# Setup

The user decides here, so that they don't have to later. Look first, then ask everything at once with the question tool: two to four choices for each question, your recommendation first, and what each one costs in minutes. Never ask what you can find out. Do what is missing, and leave the rest alone. It is safe to run again.

## 1. This machine

For each tool that is installed:

| Tool | Link to `~/.agents/instructions.md` | Merge into |
| --- | --- | --- |
| Copilot, also in VS Code | `~/.copilot/copilot-instructions.md` | `~/.copilot/settings.json`: `{"effortLevel": "medium", "subagents": {"disabledSubagents": ["explore", "general-purpose", "code-review", "research", "security-review"]}}` |
| OpenCode | `~/.config/opencode/AGENTS.md` | `~/.config/opencode/opencode.json`: `{"permission": {"task": "deny"}}` |

If your `task` tool offers other agents, add them to the list. If a file is there already, show it, and ask whether to keep, join, or replace it. Remove links that point to files in `~/.agents` that are gone.

## 2. This repository

Its rules stand in `AGENTS.md` in its root, for every tool and every person who works there. Read it if it exists, with `CLAUDE.md`, `.github/copilot-instructions.md`, the contributing guide, the CI configuration, and the last three merged pull requests with their checks. Then ask, as far as it isn't clear:

- **Check:** what runs here before a push. Offer sets with their minutes, such as "build and the tests of what changed, 8 min" or "only the format check, CI does the rest, 1 min". Documentation gets its own build.
- **CI start:** the label or the comment that starts it on a draft.
- **Contradictions:** one question for each, with both lines as the choices. The answer goes into `AGENTS.md`, and the other file loses its line.
- **How the file gets in:** a draft pull request (recommended, it holds after the merge), or only on this machine, with `/AGENTS.md` in `.git/info/exclude`. A file that Git tracks already changes only by pull request.

Create `AGENTS.md`, or add to it what is missing and keep the rest. Write at most 30 lines of your own, only what an agent has to do differently here, and no overview of the repository. For example:

```markdown
# AGENTS.md

## Check before a push

- Code: `cmake --build --preset gcc && ctest --preset gcc --no-tests=error -R '<tests of what changed>'`, 8 min
- Documentation: `make docs`, 2 min

## Pull requests

- Base: `main`. The branch is called by the ticket ID.
- CI starts with the comment `recheck` after each push. Wait with `gh pr checks <number> --watch`.
```

## 3. Try it

Run each check once on the untouched base, in a worktree that you remove afterwards, and write its minutes behind it. Read one real ticket and one pull request. If something isn't connected, say which one command connects it.

Close with `AGENTS.md` as it is now, the link if it is in a pull request, and "Start a new chat, and type a task."
