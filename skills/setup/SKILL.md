---
name: setup
description: Prepare a repository for the PO once. Writes the words, commands, and delivery rules of the repository into its AGENTS.md.
---

# Setup

The result is one file, the `AGENTS.md` in the root of the repository. Every agent gets it without asking, in every session, so each line has to earn its place.

Work in the main clone, and not in a worktree. Change no code.

## 1. Look

Give wide searches to `explore`, several at once. When two sources disagree about a command, believe CI.

- **Commands:** the CI configuration, the build files, and the contributing guide. Take the call that CI makes, with its container.
- **Words:** what tickets and people call a thing, and its name in the code. Compare the titles of the last 30 merged PRs with the files that they changed.
- **Habits:** the review comments on those PRs. What comes up three times is a rule that nobody wrote down.
- **Delivery:** base branch, commit message, PR template, labels, and how the quality gates start on a draft.
- **C++:** the standard and the compilers of CI, whether exceptions are allowed, how errors are returned, who owns what, and the project's own library that replaces parts of the standard one. Where `compile_commands.json` is written.
- **Tickets:** which tool in this session reads them. Read one to prove it. If none can, say which one to add.

Keep the rules that people wrote, in their words. An older `.agents/commands.json` is a source too. Leave it where it is.

## 2. Ask once

Put all of it into one question, with your proposal as the first choice:

- which commands the coder runs for a change, with their minutes
- whether it also runs a sanitizer on the affected tests when ownership, buffers, or threads change, with its minutes. Otherwise only the quality gates do
- each contradiction between `AGENTS.md`, `CLAUDE.md`, the contributing guide, and CI

Show the change to a file that people wrote as a diff, in the same message.

## 3. Write

Complete the `AGENTS.md`, or create it. Use 100 lines at most. Leave out what a good engineer would do anyway, what a linter checks, and every section that has nothing to say.

```markdown
# <Repository>: <one sentence on what it is>

## Words

| People say | The code says |
| --- | --- |
| <word> | `<type, folder, or component>` |

## Code

- A new <thing> goes into `<folder>`, and looks like `<file>`.
- <A rule that no tool checks, and where it comes from>
- <A trap: where the code misleads>

## Tests

- The tests of `<folder>` are in `<folder>`, and look like `<file>`.
- From a changed file to its tests: `<how to find them>`

## Commands

| Name | Command | When |
| --- | --- | --- |
| prepare | `<what a new worktree needs, such as submodules>` | in a new worktree |
| check | `<command that compiles one file>` | after each file that was edited |
| build | `<command with its target>` | the code changed |
| test | `<command with <filter>>` | the affected tests only |
| docs | `<command>` | a page changed |
| asan | `<command with <filter>>` | <the affected tests when memory changed, or only when asked for> |

## Deliver

- Tickets: <where>, IDs like `<PROJ-123>`, read with `<tool>`
- Base branch `<name>`. Commit message `<ID>: <what it does>`
- Quality gates start <by themselves, with the label `<name>`, or with the comment `recheck`>, and take <n> minutes. Read a failed job with `<tool>`
```

- **`check` matters most in C++.** OpenCode has no language server, so the coder sees an error only when it compiles. With Ninja, `ninja -C <build> <full path>.cpp^` does it, and only with the full path.
- **A new worktree should not build from nothing.** If the build uses ccache, it gets no hits in another folder until `CCACHE_BASEDIR` names the folder that holds the clone and its worktrees, and `CCACHE_NOHASHDIR=1` is set. Put both into the commands. Debug information can then name the folder that compiled first. If there is no ccache, propose it.
- If Claude reads this repository too, `CLAUDE.md` holds only `@AGENTS.md`.
- If Git doesn't track the file yet, add `/AGENTS.md` and `/.agents/` to `.git/info/exclude`. The user decides whether to commit them.
- Write `.agents/templates/coding-prompt.md` or `pull-request.md` only if this repository needs something else than `~/.agents/templates/`. A PR template that it has already is used as it is.

## 4. Prove

Do this in a fresh worktree: run `prepare`, `check` on one file, `build`, `test` with a filter for one test, and `docs` once, and see them pass. Break one file, and see `check` fail. With ccache, look at `ccache -s` after the build. A command that you couldn't run gets `(not tried)` in the table. Check that each file that you name exists.

Then tell the user in a few lines what came in, what you couldn't prove, and the five lines that they should read. If a ticket is waiting, go on with it.
