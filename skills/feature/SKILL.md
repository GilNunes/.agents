---
name: feature
description: Develop a change from a ticket. Takes the ticket in, writes the verification criteria, and runs the Generator and the Verifier until the change is accepted. Use for /feature with a ticket ID.
argument-hint: "<ticket ID> [full]"
disable-model-invocation: true
---

# Feature

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says.

## 1. Take the ticket in

Many runs are wasted on a ticket that is vague, already done, or waiting for something. Find that out first.

1. Read all of it with the tool that `repo.md` names: the text, the acceptance criteria, the comments, the attachments, the parent, and the linked tickets. Copy what was asked into `intent.md`, in its author's words. When a later comment changes the request, add it with its author and date.
2. Check that it is still needed. Search the branches, the pull requests, and the history for the ID and for the change itself. Check that everything it depends on is merged.
3. Compare it with the code. Look for cases that it doesn't mention, claims that the code contradicts, and words that two people would read differently.
4. Keep a gap only if its answer would change the work. When you can undo the choice later, make it, and list it as an assumption. Ask the user only about product direction, with all questions in one message and your recommendation for each.

## 2. Write the brief

- **Criteria.** Turn each acceptance criterion of the ticket into at least one line that a command can fail. Add the cases you found, and mark those as yours.
- **Units.** Usually one. A person has to review the result in one sitting. If it won't fit, propose how to split the ticket, and start with the first part.
- **Risk.** If the change touches a risk area from `repo.md`, write that down. It belongs above the outbox.

Show the goal, the criteria, and the assumptions in the chat in a few lines. Then go on without waiting.

## 3. Run the loop

Create the worktree. The Generator delivers commits. The Verifier judges both levels, gate and intent.

## 4. Fill the outbox

1. **Push** the branch.
2. **Pull request**, as a draft, in the repository's own template. The text says why the change exists, what is different for its users, how it was verified, which gates only CI can run, and what the reviewer should look at.
3. **Ticket comment**, if this team writes them: what was done, with a link to the pull request, in under 100 words.
