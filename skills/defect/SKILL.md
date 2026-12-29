---
name: defect
description: Find the root cause of a defect and triage it against the known issues. Starts from a ticket, a log, or a failed job, and proves the cause on two models. Fixes it only when asked. Use for /defect.
argument-hint: "<ticket ID, log file or job link> [fix] [full]"
disable-model-invocation: true
---

# Defect

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says.

A cause that only sounds right is worse than "unknown", because somebody will build a fix on it.

## 1. Take the defect in

Write `intent.md`: what happens, what should happen, the exact error text, the version or commit, the environment, when it started, how often it happens, and for whom. Get logs and traces the way `repo.md` says. Give a long log to an `explore` subagent, and ask for the first error and what happened just before it. The last error is often only an effect.

## 2. Look for known issues

Search three places:

- `<main>/.agents/known-issues.md`
- The tracker, for the same error text and the same component, in open and closed tickets. Do this yourself, because a subagent can't reach the tracker.
- The history, for a fix that was merged after the reported version. Give this to an `explore` subagent.

Write what you find into `brief.md`. **A matching signature is a lead, not a result.** It is the same issue only when its conditions and its cause hold here as well.

## 3. Run the loop

This is one unit of work. The Generator delivers `diagnosis.md`, and the Verifier judges the intent level. Both work in the ticket's worktree. They check out the reported version there without a branch, and put the branch back when they finish.

The diagnosis starts with one result. Each result needs its own evidence, as a command or a quote that the Verifier can repeat:

| Result | What the diagnosis has to show |
| --- | --- |
| `known` | The signature, the conditions, and the cause of an entry all hold here. It gives the workaround. |
| `duplicate` | Another ticket has the same cause. It says what this report adds. |
| `fixed` | The commit that removes the cause, the first version that has it, and the reproduction on both sides of it |
| `not a defect` | The place in the specification that asks for this behaviour |
| `needs info` | What was tried, and the one log, version, or answer that would decide it |
| `new` | A proven cause, as below |

A cause is proven when all of this holds. Put it into `brief.md` as criteria for `new`, and for every defect that gets a fix:

- **It reproduces.** One command fails with the reported error on the reported version. The script or input is in `repro/` in the record.
- **It names the origin.** The cause is the first place where the system did something wrong, with file and line, and with the chain from there to the symptom. The part that reports the error is named separately from the part that causes it.
- **It ruled something out.** At least one other explanation fitted the symptom. An experiment that could have confirmed it is shown with its output.
- **It flips.** Without the cause the symptom is gone. With the cause back, the symptom is back.
- **It knows the extent:** the commit that introduced it, the versions that have it, and other places with the same fault.

The Verifier runs the reproduction and the flip itself, and looks for an explanation that the diagnosis didn't rule out. If the cause can't be proven, the result is `needs info`. That is a valid result, and a guess is not.

## 4. Fix it, if asked

`fix` in the request adds a second unit in the ticket's worktree. Its first criterion is that the reproduction fails on the base and passes on the commit, and stays in the repository as a test. Fix the cause where it is, and not where it shows. The Verifier judges both levels.

## 5. Fill the outbox

1. **Ticket comment**, in under 150 words: the result, the cause, the affected versions, the workaround, a proposed severity with its reason, and the next step.
2. **With a fix:** the push and the pull request, as in `~/.agents/skills/feature/SKILL.md`.

A new entry for `known-issues.md` stays on this machine, so write it without asking.
