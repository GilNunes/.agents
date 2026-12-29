# What /setup writes

These are contracts. The content and the language of the scripts depend on the repository.

Keep every file short. In a study of repository context files, overviews didn't help agents to succeed, and the files raised the cost by over 20%. So write only what an agent can't find in the code. Remove a line that has no content. If you couldn't establish something, ask the user and don't guess.

## repo.md

```markdown
# <repository>

- Base branch: `main`
- Ticket IDs: `projdev-<number>`. Worktrees and branches use exactly this spelling.
- Tickets: <tracker>. Read with <tool>. Comment with <tool>.
- Pull requests: <host>. Read with <tool>. Comment with <tool>.
- CI results: <where>. Read with <tool>.
- Logs and traces for defects: <where>. Read with <tool or program>.
- Run the product: <how to start it, how to use it from a script, how to stop it>
- Branch on the server: the ticket ID, or <the pattern that the rules here ask for, with an example>
- Commits: <format, with a real example>. <sign-off, if it is needed>
- After a review: <add new commits, or amend the one commit>
- A pull request needs: <template, changelog, labels, approvals>
- Update a branch by: <merge or rebase>
- Risk areas: <paths, and what a mistake there costs>
- Traps: <where the code misleads, such as an old pattern that new code must not copy>
- Not connected: <what is missing, and what to do without it>
```

## criteria.md

```markdown
# Standing criteria

The Verifier holds every commit to these. One line is one check that can fail.

- The gate passes on the commit, on a clean tree.
- Every new or changed behaviour has a test that fails when the change is taken out.
- No gate or test was removed, skipped, or loosened, unless the brief says so and why.
- Every change in behaviour is one that the ticket asks for or needs.
- Every page, requirement, and comment that the change makes wrong is corrected with it. <where the pages or requirements that describe behaviour are>
- The diff has no secret, no token, and no path from somebody's machine.
- <a rule from the contributing guide or the pull request template that no gate checks>
```

## known-issues.md

```markdown
# Known issues

Search for the signature first. A match counts only when the conditions and the cause hold as well.

## <what goes wrong, in a few words>

- Signature: `<the exact text that somebody will search for>`
- Applies when: <version, platform, configuration>
- Cause: <confirmed or suspected>. <file and line, or component>
- Do: <the workaround, or the version that fixes it>
- Ticket: <ID>. Last seen: <date>
```

Every entry needs a source. An empty list is better than a guess.

## bin/gate

It runs in the checkout that it is called from, and finds `.agents/` from its own path. So it works in every worktree.

| Call | What it does |
| --- | --- |
| `gate dev` | Runs every gate of the level `dev` |
| `gate full` | Runs `dev`, and everything else that can run here |
| `gate dev <name> …` | Runs only these gates, for use while building |
| `gate --list` | Prints every gate, and runs nothing |

```text
PASS    format           3s
FAIL    unit            41s  /home/mainrepo/.agents/tickets/projdev-123/logs/unit.log
SKIP    docs                 no matching files changed
REMOTE  integration          needs the lab nodes, zuul.d/jobs.yaml:12
GATE full FAIL 3f2c9ab71c0de4f5a6b7c8d9e0f1a2b3c4d5e6f7 clean remote=1
```

- **One table at the top of the script** holds every gate: its name, level, source, whether it votes, its command, and why it can't run here if that is so. `--list` prints this table.
- **It runs all of them**, the fast ones first, and never stops at the first failure.
- **The last line** is `GATE <level> <PASS or FAIL> <full commit> <clean or dirty> remote=<number of gates that only CI can run>`. With chosen names it says `PARTIAL`, so that nobody can mistake it for a pass.
- **The exit code** is 0 for a pass, 1 when a gate failed, and 2 when a gate couldn't run, such as for a missing tool. A 2 is about the machine and not about the commit. The last line then says `ERROR`.
- **A gate that finds nothing to check fails**, such as a test run that collects no tests. A gate that looks only at the change is different: it prints `SKIP` when the change has nothing for it.
- **A gate never passes on old work.** It may start from an earlier result, such as an incremental build, only if it notices every change. Some caches don't. In a trial of this setup, `python -m compileall` passed a broken file, because the file had changed within a second of the last run. `compileall -f` caught it.
- **`REMOTE` never counts as passed.** A gate that doesn't vote in CI prints `FAIL (not voting)`, and doesn't change the last line.
- **It only checks.** It never formats or fixes, and it changes no file that Git tracks. Build output goes where the project puts it.
- **It uses what CI uses:** the same commands, the same versions, and the same container if there is one. If you can't find out which version that is, `--list` says so.
- **It writes one log for each gate** to `<main>/.agents/tickets/<name of the worktree>/logs/`.

## bin/worktree

It finds the main clone as the first entry of `git worktree list`, and not from its own path. So it also works from the scratch folder of a dry run.

| Call | What it does |
| --- | --- |
| `worktree projdev-123` | Creates `<main>.worktrees/projdev-123` on the branch `projdev-123`, from the tip of the base on the server. If the branch exists here, or on the server under the name that `repo.md` gives, it uses that one. |
| `worktree 56` | Creates `<main>.worktrees/56` on the branch of pull request 56 |
| `worktree --review 56` | Creates `<main>.worktrees/56`, or brings it up to date. It holds the newest state of pull request 56, merged into the tip of its base, without a branch. If they conflict, it holds the pull request alone, says so, and exits with 1. |
| `worktree --remove <ID>` | Removes the worktree. It refuses if something in it isn't committed. The branch stays. |

- **It refuses every other name.** An ID is a ticket ID in the spelling of `repo.md`, or a number.
- **It is safe to run twice**, and gives the same answer each time. If a worktree with a branch exists, it doesn't touch the files, prints the path, and says so when the server has newer commits. If a worktree for a review has changes in it, it refuses. If an earlier call stopped halfway, the next one finishes the job. So a path that it prints is always ready to use.
- **It prepares the checkout**, so that `gate dev` can run there: dependencies, submodules, and generated files. A new worktree has none of the ignored files. It never copies a secret.
- **It can remove what it created.** Git refuses to remove a worktree that has submodules. So the script looks for changes itself, in the submodules too, and then removes the worktree with `--force`.
- **The last line that it prints** is the full path of the worktree.
- **It never pushes**, and never changes the main clone's branch or files.

The host decides where the commits of a pull request are: `refs/pull/<n>/head` on GitHub, `refs/merge-requests/<n>/head` on GitLab, and `refs/changes/<last two digits>/<n>/<patch set>` on Gerrit.
