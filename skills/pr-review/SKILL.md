---
name: pr-review
description: Review a pull request at two levels. The level of the checks takes the result of CI, or runs the local CI when CI isn't green, and the intent level compares its logic with the original ticket. Shows every comment before one is posted. Use for /pr-review with a pull request number.
argument-hint: "<pull request number> [full]"
disable-model-invocation: true
---

# Pull request review

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says.

This is the research route. One Researcher does the whole review, at both levels, and delivers a table of comments that are ready to paste.

## 1. Take the pull request in

1. Read its description, commits, checks, and existing comments.
2. Find the original ticket in the branch name, the title, or the description. What counts is **the ticket**, in its author's words, with its comments and the requirements that it links. The description of the pull request only says what the author believes they did. If there is no ticket, or it is only a sentence, use the description too, and say that the intent level is weaker for it.
3. If an agent wrote it, find out on which model. The commit trailers often say so. A GPT model doesn't review its own work, so then the Researcher runs on `gemini-4-neon`.
4. Write one criterion for each thing that the ticket asks for.
5. Create the worktree with `<main>/.agents/worktree.sh --review <number> <base>`, and move this chat into it. It holds the pull request merged with the tip of its base, because that is what CI tests. A conflict is the first finding.

**Then look at the checks of its newest commit.** They are green when every check that has to pass has finished and passed on that commit. A check that doesn't vote doesn't count, and one that CI skipped because of its own conditions is fine. One that failed, still runs, was cancelled, or never started is not green, and neither is a pull request without checks.

- **Green:** CI has done the level of the checks. The brief says so, and the Researcher runs no command of `commands.json`, even if the user typed `full`. Say so in the reply.
- **Not green:** the Researcher runs the local CI for what the change touches. Quote the log of a failed check in the brief, from its first real error on.

Running anything here runs the author's code on this machine. If the pull request comes from a fork, ask the user first.

## 2. Review it

Start one Researcher with this section and section 3 as its guide. It answers two questions, in this order:

| Level | The question |
| --- | --- |
| Intent | Does its logic do what the ticket asked, all of it, and nothing else? |
| Checks | Does it pass what a contribution here must pass, and did it weaken a check? |

For intent, go from each thing that the ticket asks for to the code that does it, and run something that shows it. Then go from the change to its callers, the other implementations, and the configuration, with the inputs that these really produce.

Each finding has to be shown, with an input that you ran or a path that you followed through the code, step by step with file and line. Leave out what you can't show. In a study of 10,191 pull requests, developers rejected 56% of an AI reviewer's comments, mostly for false positives and for missing the intent.

Leave out style, whatever a linter covers, and what somebody has already said. Finding nothing is a normal result.

## 3. The table of comments

- **Intent:** each thing that the ticket asked for, with `done`, `missing`, or `different`, and where. Then each change that nobody asked for. This goes into the basis.
- **Checks:** `CI is green on <commit>, not run here`, or a table of the commands that ran, each failure with its first real error, and what only CI can run. This goes into the basis as well.
- **The comments** are the item, one row for each:

  | # | Where | Weight | Comment |
  | --- | --- | --- | --- |
  | 1 | `src/users.py:41` | must fix, should fix, or question | The exact text that would be posted |

`must fix` is a wrong result, lost data, a security hole, a broken contract, an unmet requirement, or a failed check. `should fix` is a smaller problem that the author would want to know. Each comment names the input that triggers the problem, the wrong result, and the line of the ticket or the check that it breaks. The line has to be one that the pull request shows, because the code host takes no comment on another. Write about the code, and not about its author.

## 4. Show it and ask

Show the table as it came, with the result of both levels in two lines above it. Then ask one question: should you post `all` of them, or only the numbers that they name, and as a comment, an approval, or a request for changes? A local file with the table is the other choice. Without a word about that, it is a comment. Post them as one review, with each comment on its line. Never push to the author's branch.
