---
name: workflow-research
description: Research a ticket or a question that needs no code, such as library options or a proof of concept. It ends with a recommendation that is ready to paste, a source for each claim, and a plan for the proof of concept. Use for /workflow-research.
argument-hint: "<ticket ID or question>"
disable-model-invocation: true
---

# Research

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says.

The method is `~/.agents/skills/deep-research/SKILL.md`. Read it first. The result is an answer and not a change, so there is no command to run, no commit, no worktree, and no need for an ID or a `commands.json`. Stay in the folder of this session, and nobody changes a file in it.

## 1. Frame the question

1. Read the ticket with its comments, or take the user's words as the ticket.
2. Do step 1 of the method: the decision, the musts, the wishes, and the parts. Look up in the repository what an option has to fit.
3. Show them in a few lines, and go on without waiting. Ask only if a must is missing that would turn the answer around, such as the allowed licences.

## 2. Start the Researcher

One Researcher does the whole question. The brief has the question, the musts, the wishes, and what you found in the ticket and the tracker, with these two lines:

```text
Guide: ~/.agents/skills/deep-research/SKILL.md
Deliver: the recommendation as one text for the ticket, in its template, and the complete answer of section 4 as the basis
```

It opens the source of each claim that decides the recommendation once more before it hands over, and looks for the strongest reason against it. If it has no tool for the web, search yourself and give it the addresses or the text.

If the answer misses a must, or a cell of the comparison is empty, send that one question back.

## 3. Show it and ask

Show the text ready to paste, and below it the complete answer, because it is the work. Mark what no source settled. Then ask what to create, as in the research route: a comment on the ticket, if there is one, or a local file with the complete answer. The step after that is the user's: `/workflow-feature <ticket>` builds the proof of concept.
