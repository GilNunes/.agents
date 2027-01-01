---
name: why
description: Find out why this code is the way it is, from commits, PRs, and tickets. Use it for "why does X", and before removing code that looks odd.
---

# Why

Answer from the record and not from the code. The code shows what it does. Only people wrote down the reason.

1. **Find the commits** that brought it in and changed it later:

   ```bash
   git log -L <start>,<end>:<file>          # each change of these lines
   git log -S'<text>' --oneline -- <path>   # when this text came and went
   git blame -w -C -C -C <file>             # ignores whitespace, and follows moved code
   ```

   Go past a commit that only moved or formatted the code.
2. **Read what people wrote:** the message, the PR with its review comments, and the ticket. Read the PR with `gh pr list --search <commit> --state all` and `gh pr view <PR> --comments`. `AGENTS.md` says how to read a ticket.
3. **Look at what came with it:** the test in the same commit often names the case. A revert or a fix soon after shows what went wrong before.
4. **Ask whether the reason still holds.** Is the old compiler, the other component, or the bug still there?

Answer:

- **The reason**, in one or two sentences
- **The record:** date, author, and link or commit for each step that matters, with what they wrote in a few words
- **Does it still hold:** yes, no, or unknown, and how you know
- **What the record doesn't say**

Mark what you infer as your inference. If there is no record, say so. Never make up a reason that sounds right.
