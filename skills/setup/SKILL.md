---
name: setup
description: Prepare one repository for the Orchestrator and its agents. Run it once, in the main clone. Finds every command that builds, tests, or checks the code, writes them into commands.json, creates or completes AGENTS.md, writes a worktree script and the templates, and proves that they work. With dry-run it changes nothing there and writes a report without project names, for improving these shared agents. Use for /setup.
argument-hint: "[dry-run] [full] [what to focus on]"
disable-model-invocation: true
---

# Set up a repository

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says, except for its rule about `commands.json`, which you are about to write.

Run this once for each repository, in its main clone and not in a worktree. The shared agents have no scripts and assume no names, because nobody could know what a repository uses before looking at it. Now you look.

Write down what is true here today. Don't change the project's code, and don't improve its process.

If the arguments contain `dry-run`, in any spelling, read "Dry run" at the end of this file before you start.

## What you create

| File | What it is for | How |
| --- | --- | --- |
| `<main>/.agents/commands.json` | Every command that builds, tests, or checks the code, and which ones are the local CI. Also the tools and the templates | `references/commands.md`, and the file of the stack, such as `references/cpp.md` |
| `<main>/AGENTS.md`, created or completed | What somebody has to know to write code here. The only file with rules | `references/agents-md.md` |
| `<main>/CLAUDE.md`, if there was an `AGENTS.md` before | The one line `@AGENTS.md`, so that it can't contradict | `references/agents-md.md` |
| `<main>/.agents/worktree.sh` | Creates and removes worktrees, with the same calls in every repository | `references/worktree.md` |
| `<main>/.agents/templates/` | The texts that other people read | `references/templates.md` |

Create nothing else, and above all no program that decides which commands or tests to run.

Add `/.agents/`, and the path of an `AGENTS.md` or `CLAUDE.md` that you create, to `.git/info/exclude`, so that nothing of this reaches a commit by accident. If the repository already tracks files in `.agents/`, exclude only the files you add. The user decides later whether to share them.

**If `.agents/` exists already**, this is an update: keep what people wrote, and change only what is wrong or missing. An older setup has files that are gone now. Take over what is still true, and then delete them:

| Old file | Where its content goes |
| --- | --- |
| `repo.md` | `AGENTS.md`, and the tools and the paths of the templates into `commands.json` |
| `bin/gate` | The calls in it go into `commands.json`. Its logic goes nowhere |
| `bin/worktree` | `worktree.sh` |
| `known-issues.md` | Nowhere. If it has entries, show them to the user, and delete it after their yes |

## 1. Look

You do this part. Give wide searches to `explore` subagents. When two sources disagree about a command, believe CI. When they disagree about a rule for `AGENTS.md`, don't decide: note the contradiction, and ask the user in step 2.

- **Commands.** Follow `references/commands.md`, and list every one that exists.
- **How code is written here.** Follow "Where to find it" in `references/agents-md.md`. This decides how good the Generator will be, so give it the most time. Read the review comments of the last 30 merged pull requests yourself, because no subagent can reach them.
- **Contribution.** The base branch, the ticket IDs, branch names, sign-off, the changelog, who approves, and how CI starts.
- **Templates.** Follow `references/templates.md` for each text that it lists.
- **Sources.** Where the tickets, pull requests, CI results, and logs are, and which tool in this chat reads each. Read one real item from each, and change nothing. A connection that you haven't tried is not confirmed. No subagent can call these tools, so put into the brief what worked, and one comment on a defect and one reply to a review comment word for word, to show the markup. For a missing connection, name the MCP server or the command line tool that the user has to add. Never open, print, or write down a token.
- **Logs.** What a defect comes with, such as a DLT trace, which tool here reads it, and what its messages have in common that a search can use.

## 2. Ask, and write

**Ask once, before anything is written.** Put all of this into one message:

1. **The local CI:** a table of every command that can run here, with what it does, its minutes in CI, and your proposal. Ask which ones the user wants. They specify it, because the Verifier runs it for every change.
2. **The contradictions**, as in `references/agents-md.md`. Leave this out if there is none.
3. **The change to an `AGENTS.md` or `CLAUDE.md` that people wrote**, as a diff. Leave this out if there is none.

Then this is one unit of work for the Generator. In the brief, `Ticket` is the full path of each file in `references/` that applies, with everything that you found, `Worktree` is the main clone, and `Deliver` is "files, without a commit". It changes nothing but the files of the table above. Tell it to run each command of the local CI once, to measure its time, and to leave the rest of the proof to step 3, so that nothing slow runs twice.

## 3. Prove

The Verifier judges the result with these criteria, at the level setup. Only something that doesn't work or a fact that is wrong is a blocker. It tries the command for reviews on the number of the last merged pull request that has no worktree yet, because that also proves that it can fetch one. Then it checks out the tip of the base in that worktree, without a branch. At the end it removes every worktree and local branch of the trial.

- **`commands.json`** passes section 5 of `references/commands.md`. That is the proof that each default passes on the untouched base and has been seen to fail, that `select` runs the chosen test and no other, and that no job of CI is missing. If a default takes over ten minutes, break and run only a part of it.
- **The commands that aren't a default** were read in their source. They ran only if the user typed `full`, because that can take hours.
- **`worktree.sh`** gives the same folder when it runs twice, and refuses the name `my-feature`. When the worktree of a review is put on an older commit, it brings it back to the newest state. For the ID of a ticket that has a branch on the server, it starts from that branch. An `AGENTS.md` that Git doesn't track is there in the new worktree, and `git status` shows nothing.
- **`AGENTS.md`:** every file and line that it names exists and shows what it says. Every command in it ran. No line contradicts another one, `CLAUDE.md`, or the other files with rules, unless the user left it open. No line is one that an agent would follow anyway, and nothing that people wrote is gone without their yes.
- **Every template** has each rule that its source asks for. Read the source for that, and not the notes about it.
- **No file that Git tracks has changed**, except the ones that the user said yes to.

The tools for the tracker and the pull requests are exempt, because no subagent can call them.

## 4. Show

Tell the user, in this order:

1. **The commands**, as a table with the name, what it does, whether it is in the local CI, and its measured minutes, with the total of the local CI. If it takes longer than they expected, they can turn `default` around in the file.
2. **`AGENTS.md`:** created or completed, what came in, how each contradiction was decided, and the five lines that will change the most. Ask them to read it, because they know what is missing.
3. The contradictions that are still open, and what is out of date in files that you don't change, such as the contributing guide.
4. The templates: the path of each, and whether it comes from this repository's own rules or is a default. They can edit all of them.
5. Each source: connected, or missing and what to add.
6. What you couldn't prove or find out, each with your best guess.
7. That nothing is committed. To share the setup with the team, they replace the line for `.agents/` in `.git/info/exclude` by `/.agents/runs/`, take out the one for `AGENTS.md`, and commit both, without `tools` in `commands.json`. A change to an `AGENTS.md` that Git tracks reaches the others and the worktrees only when it is committed. Until then the agents read it from the main clone.

## Dry run

A dry run looks for the places where these shared files don't fit, and leaves the repository as it is. It ends with a report that the user can paste into a chat to improve them, so it has no names from the project in it. `references/report.md`, in this skill's folder, has its areas, its privacy rules, its format, and its criteria. Read it before you start.

**It takes 45 minutes at most.** It looks for gaps and proves nothing. Note the time when you start, and look at the clock after each step. When the time is up, tell a subagent that is still working to hand over what it has, and write the report. What you didn't get to is `not checked`.

These things are different from a normal run:

1. **Write somewhere else.** Create a scratch folder with `mktemp -d`. Everything that this file puts into `<main>/` goes to the same place in `<scratch>/`. In the brief of each subagent, use the paths of that folder. Leave `<main>/.agents/`, `.git/info/exclude`, and the project's files alone. If `<main>/.agents/` exists, it is one more source to read. Before you start, save what `git status --porcelain`, `git worktree list`, and `git branch` print.
2. **Look further.** In step 1, go through every area in `references/report.md`, and walk through the workflows on finished work.
3. **Try things once** instead of step 3. The Generator gets 20 minutes, and its brief says so. It tries one worktree for a ticket and one for a review, and then each default command. It stops one after five minutes and notes how far it came. It breaks only what a command finds in under a minute. The others are listed and don't run. There is no Verifier for this unit, and no second attempt.
4. **Take notes.** Whenever a shared file is missing something, or is wrong, unclear, or impossible to follow here, note it in the chat at once: the file and section, what is true here, and what you did instead. In the brief of each subagent, ask for the same in its reply.
5. **Don't wait for the user.** Take the most likely answer to a question, and note that you had to guess. Contradictions go into the report.
6. **Write the report** instead of step 4. Write it yourself, because the notes are in this chat. A Verifier then judges it by the criteria in `references/report.md`. Give it the full path of that file and all your notes.
7. **Clean up.** Remove the worktrees of the trial, and check that the three commands from the first point print the same as before. Keep the scratch folder.

Show the user, in this order:

- The complete report in one code block, fenced with four backticks so that it can be copied in one go
- For their eyes only, and marked as not for sharing: the list of commands, what each placeholder in the report stands for, and the path of the scratch folder with everything that `/setup` would have written
- The request to read the report before they share it, because they know best what is confidential
