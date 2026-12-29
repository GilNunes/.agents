# AGENTS.md

This file is for agents that change this repository. It is installed at `~/.agents`, so a mistake here reaches every session on the machine.

## Rules

- **No scripts, in any language, and no hooks.** Nobody knows what a repository uses before `/setup` has looked at it.
- **`repo.md` is the only file of a repository that the agents and workflows may count on**, together with the records in `.agents/tickets/`. They find everything else through it. What each thing must be able to do is in `skills/setup/references/contract.md`.
- **The roles are Orchestrator, Generator, and Verifier**, the names in Anthropic's articles. Don't add an agent for a kind of work, such as a planner, a tester, or a reviewer.
- **The Verifier never runs on a model from the vendor that wrote the work.** The model IDs are in `agents/*.agent.md`, in the text of `agents/orchestrator.agent.md`, in `skills/how`, in `skills/pr-review`, and as names in the README. Change them together.
- **`skills/principles/SKILL.md` stays word for word as in its source.** To narrow a rule, say so in the agent file.
- **Nothing leaves the machine before the user accepts it.** A worktree and its branch are called by the ticket ID. A pull request that is reviewed, or that has no ticket, uses its number.
- **What people read follows a template that they can change.** The defaults are in `skills/setup/references/templates.md`. A rule about the content of such a text belongs there and not in a workflow.
- **A confidence is counted from proofs, never estimated.** The proofs are in `skills/defect/SKILL.md`. Below the threshold, a known issue needs the user's yes.
- **The Orchestrator ends every reply with its status table.** The table repeats `state.json`, so change both together.
- **A report from `/setup dry-run` is the input for changes here.** The user pastes it, or it is in `reports/`, which Git ignores. Change a shared file only for what holds for a kind of repository. What holds for one repository belongs in its own `.agents/`. Knowledge about one stack goes into its own file in `skills/setup/references/`, which `/setup` opens only when it finds that stack. Never copy a name from somebody's project into this repository.
- **Every skill has `disable-model-invocation: true`**, so that none of them starts by itself in another chat.
- **Quote a `description` that contains a colon.** Copilot drops a file with a broken header and says nothing.
- **No emojis**, in files, commits, and in what the agents write.

## README

The reader is a software engineer. Leave out what they know, such as how to update a clone.

- One flowchart, the setup in bullets, the daily usage as a table without text around it, and the references. No other documentation and no `docs/` folder.
- In the flowchart, the user is grey, the Orchestrator is blue, the Generator is green, and the Verifier is orange. The names of the agents are Markdown strings, because GitHub shows those in bold. The chart sets its own wrapping width, because versions of Mermaid differ in it. Look at a change at 830 pixels wide, in light and in dark mode.
- It says that `/setup` writes `repo.md`, and nothing about what else it creates, because that depends on the repository.

## What the runtime does

Measured on 29 December 2026 on the Copilot runtime 1.0.129, and read in the source of VS Code 1.152:

- When no model of an agent file is available, a subagent runs on the model of the session, and nobody is told. A model that is named in the call is used, or the call fails. So the Orchestrator names it in every call.
- A subagent sees neither the chat nor the repository's `AGENTS.md`.
- `tools:` leaves out everything that it doesn't name, MCP tools included. So the Generator, the Verifier, and `explore` can't reach the tracker. `general-purpose` can, so nobody starts it.
- The `skill` tool refuses a skill with `disable-model-invocation`, so the agents open skills by path. `skills:` in an agent file loads one, also in a subagent.
- The Agents window can list an agent under an ID that starts with `vscode-agent-`.
- **New Worktree** makes up a branch name, so sessions start on **Branch**, and the Orchestrator creates the worktree.
- Only instructions and the question from VS Code hold back a push. With **Allow all**, only the instructions are left.
