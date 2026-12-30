---
name: workflow-research
description: Research a ticket or a question that needs no code, such as library options or a proof of concept. It ends with a recommendation, a source for each claim, and a plan for the proof of concept. With verify, a second model checks the claims. Use for /workflow-research.
argument-hint: "<ticket ID or question> [verify]"
disable-model-invocation: true
---

# Research

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says.

The method is `~/.agents/skills/deep-research/SKILL.md`. Read it first. The result is an answer and not a change, so there is no gate, no commit, no worktree, and no need for an ID or a `repo.md`. Stay in the folder of this session, and nobody changes a file in it.

## 1. Frame the question

1. Read the ticket with its comments, or take the user's words as the ticket.
2. Do step 1 of the method: the decision, the musts, the wishes, and the parts. Look up in the repository what an option has to fit.
3. Show them in a few lines, and go on without waiting. Ask only if a must is missing that would turn the answer around, such as the allowed licences.

## 2. Collect

Start one Generator for the whole question. It collects, compares, and recommends. Only when the parts are broad and independent, start one for each part, all at once, and one more that puts their tables together and recommends. That is safe here, because they write nothing in the repository.

The brief has the question, the musts, the wishes, what you found in the ticket and the tracker, and this:

```text
Guide: ~/.agents/skills/deep-research/SKILL.md
Deliver: the complete answer in the form of section 4, and what you couldn't find. No commit.
```

For one part of several, it delivers the table of claims from sections 2 and 3, without a recommendation, and the brief says what the others cover.

If a Generator has no tool for the web, search yourself and give it the addresses or the text.

If the answer misses a must, or a cell of the comparison is empty, send that one question back.

## 3. Check

The Generator checks its own answer before it hands over: it opens the source of each claim that decides the recommendation once more, and looks for the strongest reason against it. Put that into the brief.

There is no Verifier, unless the user typed `verify`. That is worth it for a choice that is hard to take back, such as a library that the product will depend on for years. Then start one with `Level: claims`, the ticket, the musts, the complete answer, and the tables of claims. A REJECT goes to the Generator, as in every loop.

## 4. Reply

Show the complete answer in the chat, because it is the work. Mark what no source settled. Then comes the status table.

The next step is the user's: `comment on the ticket` posts the recommendation with its sources, and `/workflow-feature <ticket>` builds the proof of concept.
