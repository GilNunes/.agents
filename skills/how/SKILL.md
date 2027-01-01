---
name: how
description: Explain how something in this code works, or where something should live. Use it for "how does X work" and before changing an area that you don't know.
---

# How

Explain it so that a senior engineer who has never seen this area could start working in it. Say in one line how you read the question, and then explore. Change nothing.

1. **Find the way in:** the entry point, the public header, the message, or the test that uses it. A good test shows the intended use faster than the code.
2. **Follow one real case** from its start to its effect, and open each file on the way. Names lie, so read the body. Give a wide search to `explore`, if you can start it.
3. **Collect what the code doesn't say in one place:** who owns the data and how long it lives, which thread or callback runs it, what happens on an error, and what is configured elsewhere. In C++, look also at what the destructor does, and at what the build leaves out with a flag or a target.
4. **Check it.** Each step has its file and line, and you opened them. Mark what you only infer.

Answer:

- **In short:** two or three sentences that somebody could repeat
- **The path:** the steps in their order, each with `file:line`. Draw a small diagram if more than three parts talk to each other
- **Rules to know:** ownership, threads, errors, and the traps
- **Where to change it:** the place for the usual change, and its tests

For "where should this live", name the place, the rule or the neighbour that decides it, and the best alternative with what speaks against it.

Leave out what the reader sees in the file anyway. If they ask for the reasons, use the skill `why`.
