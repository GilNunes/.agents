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

Read the CI configuration, the contributing guide, and the last three merged pull requests with their checks. Then ask, as far as it isn't clear:

- **Check:** what runs here before a push. Offer sets with their minutes, such as "build and the tests of what changed, 8 min" or "only the format check, CI does the rest, 1 min". Documentation gets its own build.
- **Stop after:** 20, 45, or 90 minutes of work, without the wait for CI.
- **CI start:** the label or the comment that starts it on a draft.

Write the answers to `agent.md` in the folder that `git rev-parse --git-common-dir` prints. Git never commits that file, and every worktree finds it. Use the shell, because editors protect that folder. At most 15 lines, and nothing that the repository says itself:

```text
Base: main
Check, code: cmake --build --preset gcc && ctest --preset gcc --no-tests=error -R '<tests of what changed>'
Check, documentation: make docs
CI start: comment "recheck" after each push
CI wait: gh pr checks <number> --watch
Tickets: <the tool that reads them>
Stop after: 45 min
```

## 3. Try it

Run each `Check` once on the untouched base, in a worktree that you remove afterwards, and write its minutes behind it. Read one real ticket and one pull request. If something isn't connected, say which one command connects it.

Close with `agent.md` as it is now, and "Start a new chat, and type a task."
