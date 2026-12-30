---
name: setup
description: Prepare one repository for the Orchestrator, the Generator, and the Verifier. Run it once, in the main clone. Finds the gates, templates, and sources, writes repo.md with everything it points to, and proves that it works. With dry-run it changes nothing there and writes a report without project names, for improving these shared agents. Use for /setup.
argument-hint: "[dry-run] [full] [what to focus on]"
disable-model-invocation: true
---

# Set up a repository

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says, except for its rule about `repo.md`, which you are about to write.

Run this once for each repository, in its main clone and not in a worktree. The shared agents have no scripts and assume no names, because nobody could know what a repository uses before looking at it. Now you look.

Write down what is true here today. Don't change the project's code, and don't improve its process.

If the arguments contain `dry-run`, in any spelling, read "Dry run" at the end of this file before you start.

## What you create

`<main>/.agents/repo.md`. It is the one file that the agents of every workflow read first, and the only name that they know. It says how to run the gates and create a worktree, which templates to follow, what the standing criteria are, and where the known issues are.

What else you create beside it depends on what this repository already has. `repo.md` points to all of it. `references/contract.md`, in this skill's folder, has the form of `repo.md` and what each thing in it must be able to do. If `.agents/` already exists, this is an update: keep what people wrote, and change only what is wrong or missing.

Add `/.agents/` to `.git/info/exclude`, so that nothing of this reaches a commit by accident. If the repository already tracks files in `.agents/`, exclude only the files you add. The user decides later whether to share them.

## 1. Look

You do this part. Give wide searches to `explore` subagents. When two sources disagree, believe CI first, then the build files, the contributing guide, the README, and the code. Tell the user about the disagreement.

- **Gates.** Follow `references/gates.md` and list every check that exists, with its level. Then read `references/lessons.md`: it says what the gate script and `repo.md` must do beyond running the checks, such as the `affected` level, and what to find out about CI.
- **Contribution.** The base branch, the ticket IDs, branch names, sign-off, the changelog, and who approves.
- **Templates.** Follow `references/templates.md` for the commit message, the pull request, the comment on a defect, and the reply to a review comment.
- **Sources.** Where the tickets, pull requests, CI results, and logs are, and which tool in this chat reads each. Read one real item from each, and change nothing. A connection that you haven't tried is not confirmed. No subagent can call these tools, so put into the brief what worked, and one comment on a defect and one reply to a review comment word for word, to show the markup. For a missing connection, name the MCP server or the command line tool that the user has to add. Never open, print, or write down a token.
- **Known issues.** Tickets with a label for them, skipped and quarantined tests with their reasons, release notes, and troubleshooting pages. Search the file names yourself, whatever a subagent says: `git ls-files | grep -iE 'known|issue|limitation|troubleshoot|errata|release.?notes'`.
- **Logs.** What a defect comes with, such as a DLT trace, which tool here reads it, and what its messages have in common that a search can use.
- **Language for the scripts.** The one that this repository or its CI already needs. Add no dependency.

## 2. Write

This is one unit of work. In the brief, `Ticket` is the full path of `references/contract.md`, `references/templates.md` and `references/lessons.md` with everything that you found, `Worktree` is the main clone, and `Deliver` is "files in `.agents/`, without a commit". The Generator changes nothing else there. Tell it to run each `dev` gate once and to leave the rest of the proof to step 3, so that nothing slow runs twice.

## 3. Prove

The Verifier judges the scripts and `repo.md` with these criteria, at the level gate, because here the gate itself is the work. Only a script or a fact that is wrong is a blocker. It tries the command for reviews on the number of the last merged pull request that has no worktree yet, because that also proves that it can fetch one. Then it checks out the tip of the base in that worktree, without a branch. At the end it removes every worktree and local branch of the trial.

- Creating a worktree gives the same folder when it runs twice, and refuses the name `my-feature`. When the worktree of a review is put on an older commit, the command brings it back to the newest state. For the ID of a ticket that has a branch on the server, it starts from that branch.
- The `dev` gate passes on the untouched base, in that fresh worktree.
- The `affected` level selects no slow test for a change that reaches none, exactly one executable's tests when one test source is touched, and the documentation build when a page is touched. A broken reference in that page makes it fail (`references/lessons.md`).
- Each `dev` gate has been seen to fail, right after it passed. Break one thing for each, such as the format of a file or the expected value in a test, watch that gate go red, and undo it. A check that has never failed proves nothing. One that still passes reads a stale cache, or it sees only commits. Then commit the break, which is safe because the trial worktree is on no branch. If a gate takes over ten minutes, run its command on the broken part only, such as one test.
- If the user typed `full`, the `full` gate runs, and prints a line for every gate. That can take hours, so otherwise it doesn't run.
- The list of gates has a row for every job that CI runs on a change. Count both.
- Every template has each rule that its source asks for. Read the source for that, and not the notes about it.
- Every fact in `repo.md` was looked up, every command in it was run, and every file that it points to exists. Two things are exempt: a `full` gate that didn't run, and the tools for the tracker and the pull requests, which no subagent can call.

When the untouched base fails a gate, the repository has a known issue. Record it, and leave out only the failing test, by name and with the date. A gate that is always red teaches everybody to ignore it.

## 4. Show

Tell the user, in this order:

1. The list of gates, how long `dev` took, and which gate took most of it. Say that the gates in `full` haven't run yet, if that is so. Ask one question: is `dev` what a contributor has to pass here? Say where they can move a gate to the other level.
2. The four templates: the path of each, and whether it comes from this repository's own rules or is a default. They can edit all of them.
3. The known issues that are below the threshold, for them to confirm or drop.
4. Each source: connected, or missing and what to add.
5. What you couldn't prove or find out, each with your best guess.
6. What you created beside `repo.md`, and that nothing is committed. To share the setup with the team, they replace the line in `.git/info/exclude` by `/.agents/runs/` and commit the rest of `.agents/`.

## Dry run

A dry run looks for the places where these shared files don't fit, and leaves the repository as it is. It ends with a report that the user can paste into a chat to improve them, so it has no names from the project in it. `references/report.md`, in this skill's folder, has its areas, its privacy rules, its format, and its criteria. Read it before you start.

**It takes 45 minutes at most.** It looks for gaps and proves nothing. Note the time when you start, and look at the clock after each step. When the time is up, tell a subagent that is still working to hand over what it has, and write the report. What you didn't get to is `not checked`.

These things are different from a normal run:

1. **Write somewhere else.** Create a scratch folder with `mktemp -d`. Everything that this file puts into `<main>/.agents/` goes to `<scratch>/.agents/`. In `repo.md` and in the brief of each subagent, use the paths of that folder. Leave `<main>/.agents/`, `.git/info/exclude`, and the project's files alone. If `<main>/.agents/` exists, it is one more source to read. Before you start, save what `git status --porcelain`, `git worktree list`, and `git branch` print.
2. **Look further.** In step 1, go through every area in `references/report.md`, and walk through the four workflows on finished work.
3. **Try things once** instead of step 3. The Generator gets 20 minutes, and its brief says so. It tries one worktree for a ticket and one for a review, and then each `dev` gate. It stops a gate after five minutes and notes how far it came. It breaks only what a gate finds in under a minute. The gates that are only in `full` are listed and don't run. There is no Verifier for this unit, and no second attempt.
4. **Take notes.** Whenever a shared file is missing something, or is wrong, unclear, or impossible to follow here, note it in the chat at once: the file and section, what is true here, and what you did instead. In the brief of each subagent, ask for the same in its reply.
5. **Don't wait for the user.** Take the most likely answer to a question, and note that you had to guess.
6. **Write the report** instead of step 4. Write it yourself, because the notes are in this chat. A Verifier then judges it by the criteria in `references/report.md`. Give it the full path of that file and all your notes.
7. **Clean up.** Remove the worktrees of the trial, and check that the three commands from the first point print the same as before. Keep the scratch folder.

Show the user, in this order:

- The complete report in one code block, fenced with four backticks so that it can be copied in one go
- For their eyes only, and marked as not for sharing: the list of gates, what each placeholder in the report stands for, and the path of the scratch folder with everything that `/setup` would have written
- The request to read the report before they share it, because they know best what is confidential
