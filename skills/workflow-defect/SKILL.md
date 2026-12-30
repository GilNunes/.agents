---
name: workflow-defect
description: Find the root cause of a defect and triage it against the known issues. Starts from a ticket and its logs, and ends in a comment that is ready to paste. Fixes it only when asked. Use for /workflow-defect.
argument-hint: "<ticket ID, log file or job link> [fix] [full]"
disable-model-invocation: true
---

# Defect

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says.

A cause that only sounds right is worse than "unknown", because somebody will build a fix on it. So every cause has a confidence, and it counts proofs, not feelings.

## 1. Take the defect in

Establish what happens, what should happen, the exact error text, the version or commit, the environment, when it started, how often it happens, and for whom. Quote the ticket in every brief.

Get the logs that only you can reach, and give their paths to the Researcher. It decodes them the way `repo.md` says.

## 2. Look for known issues

Search the tracker for the same messages and the same component, in open and closed tickets. Do this yourself, because a subagent can't reach it, and put what you find into the brief. The Researcher searches the other two places: the known issues that `repo.md` names, with the pattern of each entry, and the history, for a fix that was merged after the reported version. **A matching pattern is a lead, not a result.** It is the same issue only when its conditions and its cause hold here as well.

## 3. Analyse it

Create the worktree and move this chat into it. Then start the Researcher, with this section as its guide and the template for defects. It works in the worktree. It checks out the reported version there without a branch, and puts the branch back when it finishes.

In the log, look for the first error, for what happened just before, and for the **log pattern**: the messages that show this defect, in their order, without the parts that change, such as times and counters. The last error is often only an effect.

The diagnosis starts with one result. Each result needs its own evidence, as a command or a quote that the user can repeat:

| Result | What the diagnosis has to show |
| --- | --- |
| `known` | The log pattern, the conditions, and the cause of an entry all hold here. It gives the workaround. |
| `duplicate` | Another ticket has the same cause. It says what this report adds. |
| `fixed` | The commit that removes the cause, the first version that has it, and the reproduction on both sides of it |
| `not a defect` | The place in the specification that asks for this behaviour |
| `new` | A cause with its proofs, as below |
| `needs info` | What was tried, and the one log, version, or answer that would lead to a cause |

These are the five proofs of a cause:

- **It names the origin.** The cause is the first place where the system did something wrong, with file and line, and with the chain from there to the symptom. The part that reports the error is named separately from the part that causes it. Without this proof there is no cause.
- **It reproduces.** One command fails with the reported log pattern on the reported version. It runs without the retries of the gate, because they hide a defect that comes and goes. For such a defect, give the rate, such as 1 in 20 runs. Its test or script stands in the basis, complete, so that the user can run it too.
- **It flips.** Without the cause the symptom is gone. With the cause back, the symptom is back. If it came once in 20 runs, "gone" takes 60 runs without it.
- **It ruled something out.** At least one other explanation fitted the symptom. An experiment that could have confirmed it is shown with its output.
- **It knows the extent:** the commit that introduced it, the versions that have it, and other places with the same fault.

**When the defect can't be reproduced here**, such as one that needs a vehicle, give the reason, and give two of the proofs by trace:

- **It reproduces, by trace.** Each step of the chain shows in the reported trace, with its time and with the line of code that wrote it. And a second, independent trace has the same chain, or a test that puts the component into the state from the trace fails with the reported log pattern.
- **It flips, by trace.** Traces of the same version that reach the same place without the cause don't have the symptom. Name them.

**The confidence is 20% for each proof that stands in the basis with its command and what it printed, and 10% for one by trace**, because a trace shows what happened together and not what caused it. So a defect that only happens in a vehicle can get to 80%, if everything else holds. Nobody repeats the proofs, so before you hand over, run the reproduction once more, and look for an explanation that fits the symptom and that you didn't rule out. A proof that can't be given is left out with its reason, and lowers the confidence. For `known`, the confidence is the one of the entry.

Below the threshold, call the cause "suspected" wherever you write about it, and name what would prove it. The threshold is at the top of the known issues. If there is none, it is 80%.

## 4. Fix it, if asked

`fix` in the request goes on with the code route in the ticket's worktree, as in `~/.agents/skills/workflow-feature/SKILL.md`. The brief of the Generator quotes the complete diagnosis. It needs a cause that reproduces and flips, here or by trace. If there is none, stop after the diagnosis and say what is missing. The user can then type `fix anyway`, and the cause stays "suspected". The first criterion of the fix is that the reproduction fails on the base and passes on the commit, and stays in the repository as a test. Without a reproduction here, that is a test that puts the component into the state from the trace. The reply and the pull request then say what only the vehicle can show. Fix the cause where it is, and not where it shows. The Generator runs the gate, and the Verifier checks the intent.

## 5. Show it and ask

Show the comment for the ticket ready to paste, with the result, the root cause, the confidence with the proofs that are missing or given by trace, and the workaround. Below it comes the basis: each proof with its evidence, and the log pattern. Then ask what to create, as in the research route:

- a. Remote: the comment on the ticket
- b. Local: the entry in the known issues, which you show as well, with its log pattern and its confidence. Say so if it is below the threshold.
- c. Local: the reproduction as a commit on the ticket's branch, if there is one

If the cause reproduces and flips, say that `fix` goes on with the fix. If the user typed `fix` at the start, go on with it, and ask about the rest at the end.

**The known issue** stays on this machine, in the form that the file already has. For an entry that matched, propose to add this ticket and any proof that it lacked. An entry below the threshold gets the note that the user confirmed it.
