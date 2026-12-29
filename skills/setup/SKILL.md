---
name: setup
description: Prepare one repository for the Orchestrator, the Generator, and the Verifier. Run it once, in the main clone. Finds every gate, writes the repository's facts and scripts to .agents/, and proves that they work. With dry-run it changes nothing there and writes a report without project names, for improving these shared agents. Use for /setup.
argument-hint: "[dry-run] [what to focus on]"
disable-model-invocation: true
---

# Set up a repository

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says, except for its rule about `repo.md`, which you are about to write.

Run this once for each repository, in its main clone and not in a worktree. The shared agents have no scripts, because nobody could know what a repository uses before looking at it. Now you look. Then the scripts are written in the language that this repository already needs. Every repository ends up with the same two commands, so the agents work the same way everywhere.

Write down what is true here today. Don't change the project's code, and don't improve its process.

If the arguments contain `dry-run`, in any spelling, read "Dry run" at the end of this file before you start.

## What you create

```text
/home/mainrepo/.agents/              everything that is specific to this repository
  repo.md                            facts that an agent can't find in the code
  criteria.md                        the standing criteria of the Verifier
  known-issues.md                    signatures, causes and workarounds, for triage
  bin/gate                           runs the dev or the full gate
  bin/worktree                       creates a worktree named after a ticket or a pull request
  tickets/                           one folder for each ticket
/home/mainrepo.worktrees/            one worktree for each ticket or pull request
```

`references/files.md`, in this skill's folder, has the contract of each file. If `.agents/` already exists, this is an update: keep what people wrote, and change only what is wrong or missing.

Add `/.agents/` to `.git/info/exclude`, so that nothing of this reaches a commit by accident. If the repository already tracks files in `.agents/`, exclude only the files you add. The user decides later whether to share them.

## 1. Look

You do this part. Give wide searches to `explore` subagents. When two sources disagree, believe CI first, then the build files, the contributing guide, the README, and the code. Tell the user about the disagreement.

- **Gates.** Follow `references/gates.md` and list every check that exists, with its level.
- **Contribution.** The base branch, the ticket IDs, the commit format, sign-off, the changelog, the pull request template, and who approves.
- **Sources.** Where the tickets, pull requests, CI results, and logs are, and which tool in this chat reads each. Read one real item from each, and change nothing. A connection that you haven't tried is not confirmed. For a missing one, name the MCP server or the command line tool that the user has to add. Never open, print, or write down a token.
- **Known issues.** Tickets with a label for them, skipped and quarantined tests with their reasons, release notes, and troubleshooting pages.
- **Language for the scripts.** The one that this repository or its CI already needs. Add no dependency.

## 2. Write

This is one unit of work. The record is `<main>/.agents/tickets/setup/`. In its `intent.md`, put this section, the contracts from `references/files.md`, and what you found. In the brief, `Worktree` is the main clone, and `Deliver` is "files in `.agents/`, without a commit". The Generator changes nothing else there.

## 3. Prove

The Verifier judges the intent level with these criteria. It tries the scripts on the number of the last merged pull request that has no worktree yet, because that also proves that it can fetch one. Then it checks out the tip of the base in that worktree, without a branch, and removes the worktree at the end.

- `bin/worktree` gives the same folder when it runs twice, and refuses the name `my-feature`. When the worktree of a review is put on an older commit, `--review` brings it back to the newest state.
- `bin/gate dev` passes on the untouched base, in that fresh worktree.
- Each `dev` gate has been seen to fail, right after it passed. Break one thing for each, such as the format of a file or the expected value in a test, watch that gate go red, and undo it. A check that has never failed proves nothing. One that still passes reads a stale cache, or it sees only commits. Then commit the break, which is safe because the trial worktree is on no branch.
- `bin/gate full` runs, and prints a line for every gate.
- `bin/gate --list` has a row for every job that CI runs on a change. Count both.
- Every fact in `repo.md` was looked up, and every command in it was run.

When the untouched base fails a gate, the repository has a known issue. Record it, and leave out only the failing test, by name and with the date. A gate that is always red teaches everybody to ignore it.

## 4. Show

Tell the user, in this order:

1. The output of `bin/gate --list`, and how long `dev` and `full` took. Ask one question: is `dev` what a contributor has to pass here? To move a gate, they change one word in the table at the top of `bin/gate`.
2. Each source: connected, or missing and what to add.
3. What you couldn't prove or find out, each with your best guess.
4. That nothing is committed. To share the setup with the team, they remove the line from `.git/info/exclude` and commit `.agents/` without `tickets/`.

## Dry run

A dry run goes through the same steps and leaves the repository as it is. It ends with a report on where these shared files didn't fit. The user can paste that report into a chat to improve them, so it has no names from the project in it. `references/report.md`, in this skill's folder, has its areas, its privacy rules, its format, and its criteria. Read it before you start.

These things are different from a normal run:

1. **Write somewhere else.** Create a scratch folder with `mktemp -d`. Everything that this file puts into `<main>/.agents/` goes to `<scratch>/.agents/`, the record included. Leave `<main>/.agents/`, `.git/info/exclude`, and the project's files alone. If `<main>/.agents/` exists, it is one more source to read. Before you start, save what `git status --porcelain`, `git worktree list`, and `git branch` print.
2. **Look further.** In step 1, go through every area in `references/report.md`, and walk through the four workflows on finished work.
3. **Take notes.** Whenever a shared file is missing something, or is wrong, unclear, or impossible to follow here, write it to `notes.md` in the record at once: the file and section, what is true here, and what you did instead. In the brief of each subagent, ask for the same in its reply, and add it to your notes.
4. **Don't stop.** Take the most likely answer to a question, and note that you had to guess. A REJECT, a gate that takes over 30 minutes, and a third failed attempt are findings. Note them and go on.
5. **Write the report** instead of step 4. It is a second unit of work: the Generator writes `report.md` from the notes, and the Verifier judges it by the criteria in `references/report.md`. Give both of them the full path of that file. Then copy it to `~/.agents/reports/<date>-<main language>-<CI system>.md`. Git ignores that folder.
6. **Clean up.** Remove the worktree of the trial, and check that the three commands from the first point print the same as before. Keep the scratch folder.

Show the user, in this order:

- The complete report in one code block, fenced with four backticks so that it can be copied in one go, and the path of the copy
- For their eyes only, and marked as not for sharing: the output of `gate --list`, what each placeholder in the report stands for, and the path of the scratch folder with everything that `/setup` would have written
- The request to read the report before they share it, because they know best what is confidential
