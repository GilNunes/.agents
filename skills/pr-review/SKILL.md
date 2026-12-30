---
name: pr-review
description: Review one pull request, the user's own or somebody else's, in a chat of its own. Use for /pr-review and for "review 56".
argument-hint: "<number of the pull request>"
---

# Review a pull request

Other chats may be working on the same repository, and even on this pull request. So change no code, push nothing, and stay out of their worktrees. Take 15 minutes at most.

1. **Read** what it should do: the ticket, the description, the comments that are there, and the state of the checks. In a pull request of the user, take nothing for granted because the description says so.
2. **Get the code** in a worktree of its own. On GitHub:

   ```bash
   git fetch origin +refs/pull/56/head:refs/review/56 <base>
   git worktree add --detach ../<repo>.worktrees/review-56 refs/review/56
   git diff origin/<base>...refs/review/56
   ```

3. **Look for what is wrong:** something that the ticket asks for and that is missing or has no test, a wrong result, a crash, lost data, a security hole, a caller that breaks. Follow each change to the code that uses it. Leave out style, and what CI or somebody else said already.
4. **Show each finding** with an input that you ran, or with the path through the code. Without one, it is a question or it stays out. Run a single test if it settles something, and not the whole suite, because CI does that. Never run code from a fork.
5. **Remove** the worktree and `refs/review/56`.

Report the commit that you looked at, one line on whether it does what the ticket asks for, and this table. No finding is a normal result.

| # | Where | Weight | Comment |
| --- | --- | --- | --- |
| 1 | `src/users.py:41` | must fix, should fix, or question | The exact text, ready to post |

Then offer two things, and wait: to post `all` or some numbers on the pull request, or to give them as one block for the chat that wrote it. On the user's own pull request, post them as a comment, because GitHub doesn't let an author approve or request changes.
