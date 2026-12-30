---
name: workflow-defect
description: Find the root cause of a defect and triage it against the known issues. Starts from a ticket and its logs, and has another model repeat every proof. Fixes it only when asked. Use for /workflow-defect.
argument-hint: "<ticket ID, log file or job link> [fix] [full]"
disable-model-invocation: true
---

# Defect

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says.

A cause that only sounds right is worse than "unknown", because somebody will build a fix on it. So every cause has a confidence, and it counts proofs, not feelings.

## 1. Take the defect in

Establish what happens, what should happen, the exact error text, the version or commit, the environment, when it started, how often it happens, and for whom. Quote the ticket in every brief.

Get the logs and decode them the way `repo.md` says. Give a long one, such as a DLT trace, to an `explore` subagent. Ask it for the first error, for what happened just before, and for the **log pattern**: the messages that show this defect, in their order, without the parts that change, such as times and counters. The last error is often only an effect.

## 2. Look for known issues

Search three places:

- The known issues that `repo.md` names. Compare the log with the pattern of each entry.
- The tracker, for the same messages and the same component, in open and closed tickets. Do this yourself, because a subagent can't reach the tracker.
- The history, for a fix that was merged after the reported version. Give this to an `explore` subagent.

Put what you find into the brief. **A matching pattern is a lead, not a result.** It is the same issue only when its conditions and its cause hold here as well.

## 3. Run the loop

Create the worktree and move this chat into it. This is one unit of work. The Generator delivers the diagnosis as its reply, and one Verifier repeats its proofs, with `Level: diagnosis` in its brief. Both work in the worktree. They check out the reported version there without a branch, and put the branch back when they finish.

The diagnosis starts with one result. Each result needs its own evidence, as a command or a quote that the Verifier can repeat:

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
- **It reproduces.** One command fails with the reported log pattern on the reported version. It runs without the retries of the gate, because they hide a defect that comes and goes. For such a defect, give the rate, such as 1 in 20 runs. Its test or script is a commit on the ticket's branch, so that the user can run it too.
- **It flips.** Without the cause the symptom is gone. With the cause back, the symptom is back. If it came once in 20 runs, "gone" takes 60 runs without it.
- **It ruled something out.** At least one other explanation fitted the symptom. An experiment that could have confirmed it is shown with its output.
- **It knows the extent:** the commit that introduced it, the versions that have it, and other places with the same fault.

**When the defect can't be reproduced here**, such as one that needs a vehicle, give the reason, and give two of the proofs by trace:

- **It reproduces, by trace.** Each step of the chain shows in the reported trace, with its time and with the line of code that wrote it. And a second, independent trace has the same chain, or a test that puts the component into the state from the trace fails with the reported log pattern.
- **It flips, by trace.** Traces of the same version that reach the same place without the cause don't have the symptom. Name them.

**The confidence is 20% for each proof that the Verifier confirmed, and 10% for one that it confirmed by trace**, because a trace shows what happened together and not what caused it. So a defect that only happens in a vehicle can get to 80%, if everything else holds. Put the five into the brief as criteria. A proof that can't be given at all is left out with its reason, and the Verifier judges that reason. It also looks for an explanation that the diagnosis didn't rule out. A proof that it can't confirm lowers the confidence, and doesn't send the diagnosis back. Only a wrong origin or a wrong result does. For `known`, the confidence is the one of the entry.

Below the threshold, call the cause "suspected" wherever you write about it, and name what would prove it. The threshold is at the top of the known issues. If there is none, it is 80%.

## 4. Fix it, if asked

`fix` in the request adds a second unit in the ticket's worktree. It needs a cause that reproduces and flips, here or by trace. If there is none, stop after the diagnosis and say what is missing. The user can then type `fix anyway`, and the cause stays "suspected". The first criterion of the fix is that the reproduction fails on the base and passes on the commit, and stays in the repository as a test. Without a reproduction here, that is a test that puts the component into the state from the trace. The reply and the pull request then say what only the vehicle can show. Fix the cause where it is, and not where it shows. The Generator runs the gate, and the Verifier checks the intent.

## 5. Reply

Give the result, the root cause in one or two sentences with file and line, the confidence with the proofs that are missing or given by trace, the log pattern, and the workaround.

**The known issue** stays on this machine. From the threshold up, add the entry with its log pattern and its confidence, in the form that the file already has. For an entry that matched, add this ticket and any proof that it lacked. Below the threshold, show the entry in your reply and wait until the user confirms it, such as with `add it`. Only then write it, with the note that they confirmed it.

## 6. Send what the user asks for

- **The comment on the ticket**, in the template for defects that `repo.md` names.
- **The pull request of a fix**, as in `~/.agents/skills/workflow-feature/SKILL.md`.
