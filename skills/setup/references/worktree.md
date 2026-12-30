# worktree.sh

`<main>/.agents/worktree.sh` creates, updates, and removes the worktrees. It has the same name and the same calls in every repository, so that nobody has to look them up. Write it in `bash`. If the repository has its own command for worktrees, the script calls that one inside.

| Call | What it does |
| --- | --- |
| `worktree.sh projdev-123` | Creates `<main>.worktrees/projdev-123` on the branch `projdev-123`, from the tip of the base on the server. If the branch exists here, it uses that one. If the server has a branch for this ID, it starts from that one, with it as the upstream. |
| `worktree.sh 56 [<branch>]` | Creates `<main>.worktrees/56` on the branch of pull request 56 |
| `worktree.sh --review 56 [<base>]` | Creates `<main>.worktrees/56`, or brings it up to date. It holds the newest state of pull request 56, merged into the tip of its base, without a branch. If they conflict, it holds the pull request alone, says so, and exits with 1. |
| `worktree.sh --remove <ID>` | Removes the worktree. It refuses if something in it isn't committed. The branch stays. |

- **It finds the main clone** as the first entry of `git worktree list`, and not from its own path. So it also works from the scratch folder of a dry run.
- **It refuses every other name.** An ID is a ticket ID in the spelling of `AGENTS.md`, or a number.
- **It finds a branch on the server by the ID in its name**, because people write more around it, such as `ab/projdev-123_short-text`. The number has to end there: `projdev-12` is not in `projdev-123`. If two branches fit, it refuses and lists them.
- **It takes the branch and the base of a pull request as arguments**, because Git knows only its commit. The Orchestrator reads both from the host. Without them, it uses the one branch on the server that has this commit, and the default branch as the base.
- **It is safe to run twice**, and gives the same answer each time. If a worktree with a branch exists, it doesn't touch the files, prints the path, and says so when the server has newer commits. If a worktree for a review has changes in it, it refuses. If neither the pull request nor its base has moved, the merge in it stays, because the same merge again is another commit. If the folder holds the other kind, work or review, it refuses. If an earlier call stopped halfway, the next one finishes the job. So a path that it prints is always ready to use.
- **It links the rules.** An `AGENTS.md` or `CLAUDE.md` that lies in the root of the main clone and that Git doesn't track is missing in a new worktree. It links it there, unless the commit of the worktree has a file with that name.
- **It prepares the checkout**, so that the default commands can run there: dependencies, submodules, and generated files. A new worktree has none of the ignored files. It never copies a secret.
- **It can remove what it created.** Git refuses to remove a worktree that has submodules. So the script looks for changes itself, in the submodules too, and then removes the worktree with `--force`.
- **The last line that it prints** is the full path of the worktree.
- **A new branch has no upstream** (`git worktree add --no-track`). Git would otherwise take the base on the server as its upstream. Then VS Code offers **Sync Changes** instead of **Create PR**, and that pushes the commits straight to the base.
- **It never pushes**, and never changes the main clone's branch or files.

The host decides where the commits of a pull request are: `refs/pull/<n>/head` on GitHub, `refs/merge-requests/<n>/head` on GitLab, and `refs/changes/<last two digits>/<n>/<patch set>` on Gerrit.
