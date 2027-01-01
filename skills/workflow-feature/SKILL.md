---
name: workflow-feature
description: Develop a change from a ticket. Takes the ticket in, writes the verification criteria, runs the Generator and one review by the Verifier, and ends in a pull request with green checks and a review request. Use for /workflow-feature with a ticket ID.
argument-hint: "<ticket ID> [full]"
disable-model-invocation: true
---

# Feature

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says.

## 1. Take the ticket in

Many runs are wasted on a ticket that is vague, already done, or waiting for something. Find that out first.

1. Read all of it with the tool that `commands.json` names: the text, the acceptance criteria, the comments, the attachments, the parent, and the linked tickets. Quote what was asked in every brief, in its author's words. When a comment adds to the request or changes it, quote it too, with its author and date.
2. Check that it is still needed. Search the branches, the pull requests, and the history for the ID and for the change itself. Check that everything it depends on is merged.
3. Compare it with the code. Look for cases that it doesn't mention, claims that the code contradicts, and words that two people would read differently.
4. Keep a gap only if its answer would change the work. When you can undo the choice later, make it, and list it as an assumption. Ask the user only about product direction, with all questions in one message and your recommendation for each.

## 2. Write the brief

- **Criteria.** Turn each acceptance criterion of the ticket, and each thing that its text asks for beyond them, into at least one line that a command can fail. None may get lost, because the Verifier compares the result with the ticket and not with your list. Add the cases you found, and mark those as yours. For a refactoring, the lines say which behaviour stays as it is. For a dependency, they name the uses that the update can break.
- **Units.** Usually one. A person has to review the result in one sitting. If it won't fit, propose how to split the ticket, and start with the first part.
- **Risk.** If the change touches a risk area from `AGENTS.md`, name it in your reply at the end.

Show the goal, the criteria, and the assumptions in a few lines. Then go on without waiting.

## 3. Write it, and review it once

Create the worktree and move this chat into it. This is the code route. Pick the model of the Generator by whether the ticket is clear or hard. It plans, writes the code test first, runs the commands that fit the change, and reviews its own diff. One Verifier then runs the local CI and checks the intent: is every acceptance criterion met and covered by a test, and is there a functional problem or a gap? The Generator fixes each blocker or disputes it, and there is no second review.

## 4. Bring it to a green pull request

As soon as the blockers are settled, open the draft pull request in the template that `commands.json` names, start its pipeline, and stay with it until the checks are green. A red check goes back to the Generator with its log, and the checks prove the fix. Say in it which commands only CI could run. When it is green, the user gets the review request, with the small findings and the disputed ones, in this session.

**A comment on the ticket**, if the user asks for it: what was done, with a link to the pull request, in under 100 words.
