---
name: workflow-ticket
description: Write a new ticket from a few words, a log, or a finding. The Researcher checks it against the code and the existing tickets and fills in the template. It is shown ready to paste, and created only when the user says so. Use for /workflow-ticket.
argument-hint: "<what the ticket is about>"
disable-model-invocation: true
---

# Ticket

The Orchestrator runs this workflow. If you aren't the Orchestrator, read `~/.agents/agents/orchestrator.agent.md` first and work as it says.

This is the research route. It changes nothing in the repository, so there is no worktree and no ID yet.

## 1. Take the request in

1. Take the user's words as they are. Ask only if you can't tell what should be different afterwards.
2. Search the tracker for the same thing, in open and closed tickets. If one exists already, show it and stop.
3. Read the parent or the linked ticket, if the user names one.

## 2. Start the Researcher

Quote the user's words and what you found, and name the template for tickets as `Template` and this file, section 3, as `Guide`.

## 3. Write the ticket

1. **Look at the code first:** where it would change, what is there already, and what contradicts the request.
2. **Say what should be different and for whom**, and not how to build it. A solution that the user named goes in as their proposal.
3. **Write acceptance criteria that can fail.** "Works reliably" can't. "A missing email returns 400 and names the field" can. Cover the error case that somebody will really meet.
4. **Keep it small enough for one pull request.** If it isn't, deliver one text for each ticket, and say in which order.
5. **Mark what you assumed**, and list what only the user can answer. Never fill a gap with something that sounds right.
6. For a defect, say what happens, what should happen, how to get there, the version, and the log pattern.

## 4. Show it and ask

Show the text ready to paste, and ask what to create, as in the research route: the ticket in the tracker, or a local file with the text. After a yes, report its link and its ID, or its path. The next step is the user's: `/workflow-feature <ID>`.
