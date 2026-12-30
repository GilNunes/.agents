---
name: workflow-research
description: Research a ticket or a question that needs no code, such as library options or a proof of concept. Generators collect claims with sources, a Verifier checks them, and it ends with a recommendation and a plan for the proof of concept. Use for /workflow-research.
argument-hint: "<ticket ID or question>"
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

Start one Generator for each part, all at once. That is safe here, because they write nothing in the repository. The brief of each one has the question, the musts, its own part, what the others cover, and this:

```text
Guide: ~/.agents/skills/deep-research/SKILL.md, sections 2 and 3
Deliver: the table of claims, and what you couldn't find. No recommendation, no commit.
```

If a Generator has no tool for the web, search yourself and give it the addresses or the text.

Put the tables together. Where two of them disagree, or a cell of the comparison is empty, send that one question back. Then write the answer in the form of section 4.

## 3. Verify

Start one Verifier with `Level: claims`. It gets the ticket, the musts, the complete answer, and the tables of claims. The answer has no commit, so leave out worktree and base.

A REJECT goes back to the Generator of that part. Correct the answer, and start a new Verifier. After three attempts, show the answer with every claim that still fails marked as such.

## 4. Reply

Show the complete answer in the chat, because it is the work. Mark what no source settled. Then comes the status table.

The next step is the user's: `comment on the ticket` posts the recommendation with its sources, and `/workflow-feature <ticket>` builds the proof of concept.
