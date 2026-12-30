---
name: pr-review
description: Review a pull request at two levels. The gate level takes the result of CI, or runs the gate when CI isn't green, and the intent level compares its logic with the original ticket. Shows every comment before one is posted. Use for /pr-review with a pull request number.
argument-hint: "<pull request number> [full]"
disable-model-invocation: true
---

# Pull request review

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says.

The pull request is the work, and its author is the generator. So this workflow starts Verifiers only.

## 1. Take the pull request in

1. Read its description, commits, checks, and existing comments.
2. Find the original ticket in the branch name, the title, or the description. What counts is **the ticket**, in its author's words, with its comments and the requirements that it links. The description of the pull request only says what the author believes they did. If there is no ticket, or it is only a sentence, use the description too, and say that the intent level is weaker for it.
3. If an agent wrote it, find out on which model. The commit trailers often say so. If they name only a tool, use both models below. They are from two vendors, so at least one of them is not the author's.
4. Write one criterion for each thing that the ticket asks for.
5. Create the worktree with the command for reviews in `repo.md`, and move this chat into it. It holds the pull request merged with the tip of its base, because that is what a gate tests. A conflict is the first finding.

**Then look at the checks of its newest commit.** They are green when every check that has to pass has finished and passed on that commit. A check that doesn't vote doesn't count, and one that CI skipped because of its own conditions is fine. One that failed, still runs, was cancelled, or never started is not green, and neither is a pull request without checks.

- **Green:** CI has done the gate level. Run neither `dev` nor `full` here, even if the user typed `full`, and say so in the reply.
- **Not green:** the gate runs here. For a failed check, read the first real error in its log as well.

Running anything here runs the author's code on this machine. If the pull request comes from a fork, ask the user first.

## 2. Verify both levels

If the checks are green, start only the Verifier for the intent level.

Otherwise start one Verifier for each level, because they need different context. They share the worktree, so run them one after the other. These models are for work by a person or by Claude. For other authors, replace the model of the author's vendor with `claude-opus-5.6`, or with `claude-opus-5.5` if that is refused. All of them run at `medium`.

| Level | Model | The question |
| --- | --- | --- |
| Gate | `gemini-4-neon` | Does it pass what a contribution here must pass, and did it weaken a check? |
| Intent | `gpt-6.2-sol` | Does its logic do what the ticket asked, all of it, and nothing else? |

A blocker in a verdict becomes `must fix`. A note becomes `should fix`, or a question. Put the verdicts together, merge what is in both, and don't add findings of your own.

Each finding has to be shown by the Verifier that raised it, with an input that it ran or a path that it followed through the code. Ask that Verifier for what is missing, and leave the finding out if it can't give it. In a study of 10,191 pull requests, developers rejected 56% of an AI reviewer's comments, mostly for false positives and for missing the intent.

Leave out style, whatever a linter covers, and what somebody has already said. Finding nothing is a normal result.

## 3. Show the review

Report both levels, even when one has no findings:

- **Gate:** `CI is green on <commit>, not run here`, or the last line of the gate, each failure with its first real error, and what only CI can run.
- **Intent:** each thing the ticket asked for, with `done`, `missing`, or `different`, and where. Then each change that nobody asked for.
- **Comments:**

| # | Level | Where | Weight | Comment |
| --- | --- | --- | --- | --- |
| 1 | intent | `file:line` | must fix, should fix, or question | The exact text that would be posted |

`must fix` is a wrong result, lost data, a security hole, a broken contract, an unmet requirement, or a failed gate. Each comment names the input that triggers the problem, the wrong result, and the line of the ticket or the gate that it breaks. Write about the code, and not about its author.

## 4. Send what the user asks for

Post the numbers that they name as one review, with each comment on its line. If they didn't say whether to comment, approve, or request changes, ask. Never push to the author's branch.
