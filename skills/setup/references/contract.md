# What the agents need from a repository

`repo.md` is the only file that the shared agents know by name. They find everything else through it. So you decide what stands beside it, and in which language it is written, from what you found here.

- **Use what is there.** If the repository already has a command, a page, or a template that does the job, `repo.md` points to it and you create nothing.
- **Write a script only where nothing fits**, in the language that this repository or its CI already needs, and without a new dependency.
- **Keep it short.** In a study of repository context files, overviews didn't help agents to succeed, and the files raised the cost by over 20%. So write only what an agent can't find in the code, and remove a line that has no content.
- **Don't guess.** Ask the user for what you couldn't establish.

What you create gets these names, so that the user finds the same things in every repository:

| In `<main>/.agents/` | Create it | What it is for |
| --- | --- | --- |
| `repo.md` | always | The entry point |
| `known-issues.md` | always, and it can be empty | The log pattern, cause, workaround, and confidence of each known issue |
| `templates/commit.md`, `templates/pull-request.md`, `templates/ticket.md`, `templates/defect-comment.md`, `templates/recommendation.md`, `templates/review-comment.md`, `templates/review-reply.md` | each one only if the repository has no file that can be filled in as it is | The texts that other people read |
| `bin/gate` | only if no command of the repository does what it has to do | Runs the `dev` or the `full` gate |
| `bin/worktree` | only if no command of the repository does what it has to do | Creates, updates, and removes worktrees |
| `runs/` | never. The Orchestrator does, at the first ticket | Where each open ticket stands, and `log.md` with one row for each finished one. It stays on this machine |

## repo.md

```markdown
# <repository>

## Commands

`<main>` is the full path of the main clone. Run the gates in the worktree.

- Gate `affected` (the default): `<command> --affected <base>`. It passed locally when <the last line, with `PARTIAL`, and exit code 0>. It builds the documentation when the change touches <paths>. The full proof is CI on the head commit of the draft PR.
- Gate `dev`: `<command>`. It passed when <what it prints or returns then>.
- Gate `full`: `<command>`. It passed when <what it prints or returns then>.
- One gate, while building: `<command>`
- Every gate with its level, and what only CI can run: `<command>`
- Create or find a worktree: `<command, with the branch for a pull request>`. It prints <the path>.
- Create or update a worktree for a review: `<command, with the base of the pull request>`. It prints <the path>.
- Remove a worktree: `<command>`
- CI: how a run starts on a draft PR (by itself, with the label `<name>`, or with a comment such as `recheck`), after it is opened and after each push. How to see that it has started. The CI duration from a recent PR's job times

## Templates

- Commit message: `<file>`, from <the page or check that asks for it, what people do here, or the default>
- Pull request: `<file>`, from <…>. <One line for each kind, if there are several.>
- Ticket: `<file>`, from <…>
- Comment on a defect: `<file>`, from <…>
- Recommendation: `<file>`, from <…>
- Review comment: `<file>`, from <…>
- Reply to a review comment: `<file>`, from <…>

## Facts

- Base branch: `main`
- Ticket IDs: `projdev-<number>`. Worktrees and local branches use exactly this spelling.
- Tickets: <tracker>. Read with <tool>. Comment with <tool>.
- Pull requests: <host>. Read with <tool>. Comment with <tool>.
- CI results: <where>. Read with <tool>.
- Logs for defects: <format, such as DLT>, <where>. Read with <tool>.
- Run the product: <how to start it, how to use it from a script, how to stop it>
- Branch on the server: the ticket ID, or <the pattern that people here follow, with an example>
- After a review: <add new commits, or amend the one commit>
- A pull request also needs: <changelog, labels, sign-off, approvals>
- Update a branch by: <merge or rebase>
- Risk areas: <paths, and what a mistake there costs>
- Traps: <where the code misleads, such as an old pattern that new code must not copy>
- Not connected: <what is missing, and what to do without it>

## Standing criteria

The Generator checks every commit against these before it hands over. The Verifier blocks only if a broken one leads to a gap in the ticket or a functional problem. One line is one check that can fail.

- The gate passes on the commit, on a clean tree.
- Every new or changed behaviour has a test that fails when the change is taken out.
- No gate or test was removed, skipped, or loosened, unless the brief says so and why.
- Every change in behaviour is one that the ticket asks for or needs.
- Every page, requirement, and comment that the change makes wrong is corrected with it. <where the pages or requirements that describe behaviour are>
- The commit messages follow their template.
- The diff has no secret, no token, and no path from somebody's machine.
- <a rule from the contributing guide that no gate checks>

## Known issues

- `known-issues.md`, beside this file
- <the search in the tracker, or the page, that lists more of them>
```

## Known issues

```markdown
# Known issues

Threshold: 80%. An entry with less confidence is added only after the user has confirmed it.

## <what goes wrong, in a few words>

- Confidence: <n>%. <"Confirmed by the user on <date>", if it is below the threshold>
- Log pattern: <the messages that identify it, in their order, without the parts that change. For DLT: application ID, context ID, level, and text>
- Applies when: <version, variant, configuration>
- Cause: <file and line, or component>
- Do: <the workaround, or the version that fixes it>
- Tickets: <ID and date of every defect that had it>
```

`~/.agents/skills/workflow-defect/SKILL.md` says how the confidence is counted. Every entry needs a source, and an empty list is better than a guess. What you take over from the tracker or the documentation follows the same threshold, so collect the entries below it and ask the user.

## The gate commands

A pass has to mean that every gate of the level ran on this commit and none of them failed. If a command of the repository guarantees that already, use it. If not, write one that does this:

| Call | What it does |
| --- | --- |
| `dev` | Runs every gate of the level `dev` |
| `full` | Runs `dev`, and everything else that can run here |
| `dev --affected <base>` | This is the level `affected`. Runs every gate of `dev`, with the slow tests limited to those that the change since `<base>` affects, and builds the documentation if the change touches it (`lessons.md`) |
| `dev <name> …` | Runs only these gates, for use while building |
| `--list` | Prints every gate, and runs nothing |

```text
PASS    format           3s
FAIL    unit            41s
        tests/test_users.py:88: expected 400, got 500
        1 failed, 213 passed
SKIP    format-diff          no C++ file changed
REMOTE  integration          needs the lab nodes, zuul.d/jobs.yaml:12
GATE full FAIL 3f2c9ab71c0de4f5a6b7c8d9e0f1a2b3c4d5e6f7 clean remote=1
```

The last line of an `affected` run that passed, and of one that failed:

```text
GATE affected PARTIAL 3f2c9ab71c0de4f5a6b7c8d9e0f1a2b3c4d5e6f7 clean remote=1
GATE affected FAIL 3f2c9ab71c0de4f5a6b7c8d9e0f1a2b3c4d5e6f7 clean remote=1
```

- **It runs in the checkout that it is called from**, and finds its own files from its own path. So it works in every worktree.
- **One table at the top of the script** holds every gate: its name, level, source, whether it votes, its command, and why it can't run here if that is so. `--list` prints this table.
- **It runs all of them**, the fast ones first, and never stops at the first failure.
- **The last line** is `GATE <level> <result> <full commit> <clean or dirty> remote=<number of gates that only CI can run>`. The level is `affected`, `dev`, or `full`, and `chosen` for a run with names. The result is one of these:

  | Result | Exit code | When |
  | --- | --- | --- |
  | `PASS` | 0 | The complete level ran, and nothing failed. Only `dev` and `full` can say it |
  | `PARTIAL` | 0 | Everything that ran has passed, but the run was `affected` or had chosen names |
  | `FAIL` | 1 | A gate failed, at any level |
  | `ERROR` | 2 | No gate failed, but one couldn't run, such as for a missing tool. It is about the machine and not about the commit |

  For a hand-over, `PARTIAL` counts as passed at the level `affected`, and never at the level `chosen`.
- **A gate that finds nothing to check fails**, such as a test run that collects no tests. A gate that looks only at the change is different: it prints `SKIP` when the change has nothing for it.
- **A gate never passes on old work.** It may start from an earlier result, such as an incremental build, only if it notices every change. Some caches don't. `python -m compileall` passes a file that broke within a second of the last run, unless it gets `-f`. Sphinx misses a reference that broke in a page that didn't change itself, unless it gets `-E`. A report file of the last run looks like a pass, so delete it first.
- **`REMOTE` never counts as passed.** A gate that doesn't vote in CI prints `FAIL (not voting)`, and doesn't change the last line.
- **It only checks.** It never formats or fixes, and it changes no file that Git tracks. Build output goes where the project puts it.
- **It uses what CI uses:** the same commands, the same versions, and the same container if there is one. If you can't find out which version that is, `--list` says so. If this repository has its own way for a developer's machine, `dev` uses that one.
- **In a container, it needs more than the worktree.** The `.git` of a worktree only points to the main clone. So mount the folder that `git rev-parse --git-common-dir` prints as well, at the same path. Fetch what the gate needs from a server before the container starts, so that no login goes into it.
- **It prints what a failed gate printed**, from its first error on and at most 50 lines, and only one line for a gate that passed. It writes no log files.
- **Replace a script with `mv`, and never edit it in place.** Bash reads a script as it goes, so an edit breaks a gate that is running.

## The worktree commands

| Call | What it does |
| --- | --- |
| `projdev-123` | Creates `<main>.worktrees/projdev-123` on the branch `projdev-123`, from the tip of the base on the server. If the branch exists here, it uses that one. If the server has a branch for this ID, it starts from that one, with it as the upstream. |
| `56 [<branch>]` | Creates `<main>.worktrees/56` on the branch of pull request 56 |
| `--review 56 [<base>]` | Creates `<main>.worktrees/56`, or brings it up to date. It holds the newest state of pull request 56, merged into the tip of its base, without a branch. If they conflict, it holds the pull request alone, says so, and exits with 1. |
| `--remove <ID>` | Removes the worktree. It refuses if something in it isn't committed. The branch stays. |

- **It finds the main clone** as the first entry of `git worktree list`, and not from its own path. So it also works from the scratch folder of a dry run.
- **It refuses every other name.** An ID is a ticket ID in the spelling of `repo.md`, or a number.
- **It finds a branch on the server by the ID in its name**, because people write more around it, such as `ab/projdev-123_short-text`. The number has to end there: `projdev-12` is not in `projdev-123`. If two branches fit, it refuses and lists them.
- **It takes the branch and the base of a pull request as arguments**, because Git knows only its commit. The Orchestrator reads both from the host. Without them, it uses the one branch on the server that has this commit, and the default branch as the base.
- **It is safe to run twice**, and gives the same answer each time. If a worktree with a branch exists, it doesn't touch the files, prints the path, and says so when the server has newer commits. If a worktree for a review has changes in it, it refuses. If neither the pull request nor its base has moved, the merge in it stays, because the same merge again is another commit. If the folder holds the other kind, work or review, it refuses. If an earlier call stopped halfway, the next one finishes the job. So a path that it prints is always ready to use.
- **It prepares the checkout**, so that the `dev` gate can run there: dependencies, submodules, and generated files. A new worktree has none of the ignored files. It never copies a secret.
- **It can remove what it created.** Git refuses to remove a worktree that has submodules. So the script looks for changes itself, in the submodules too, and then removes the worktree with `--force`.
- **The last line that it prints** is the full path of the worktree.
- **A new branch has no upstream** (`git worktree add --no-track`). Git would otherwise take the base on the server as its upstream. Then VS Code offers **Sync Changes** instead of **Create PR**, and that pushes the commits straight to the base.
- **It never pushes**, and never changes the main clone's branch or files.

The host decides where the commits of a pull request are: `refs/pull/<n>/head` on GitHub, `refs/merge-requests/<n>/head` on GitLab, and `refs/changes/<last two digits>/<n>/<patch set>` on Gerrit.
