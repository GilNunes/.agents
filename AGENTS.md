# AGENTS.md

This file is for agents that change this repository. It is installed at `~/.agents`, so a mistake here reaches every session on the machine.

## Rules

- **No scripts, in any language, and no hooks, with one exception.** Nobody knows what a repository uses before `/setup` has looked at it. The exception is `hooks/guard.py`, because a push is the same everywhere. It runs before every tool call of every Copilot session on the machine, so keep it small, and run `python3 hooks/test_guard.py` after each change. The words that open it are also in the section "Send" of the Orchestrator. Change them together. It works only where `hooks/guard.json` is linked in `~/.copilot/hooks/`, and the README leaves that out.
- **This repository is public.** Nothing that says whose work it is used for goes in: no names of companies, products, suites, or components, and no logs.
- **`repo.md` is the only file of a repository that the agents and workflows may count on.** They find everything else through it. What each thing must be able to do is in `skills/setup/references/contract.md`.
- **The roles are Orchestrator, Generator, and Verifier**, the names in Anthropic's articles. Don't add an agent for a kind of work, such as a planner, a tester, or a reviewer.
- **The Verifier never runs on a model from the vendor that wrote the work.** The model IDs are in `agents/*.agent.md`, in `opencode/agents/`, in the text of `agents/orchestrator.agent.md`, in `skills/how`, in `skills/pr-review`, and as names in the README. The effort stands beside each of them. Change them together.
- **The Orchestrator distributes, the Generator checks its own work, the Verifier looks for critical and high problems, and CI runs everything.** That is the Orchestrator-subagent pattern with a Generator-verifier loop. The Orchestrator never judges the work, changes a verdict, or settles a dispute, because it runs on the vendor of the Generator. There are three attempts at most, and the user settles the rest. That is affordable only because the Verifier runs no gate and reports no nitpicks. The Generator checks whether a blocker makes sense before it changes anything. An 8-line change once took 103 minutes, so don't add a second run of the gate, or a Verifier where the table in `agents/orchestrator.agent.md` has none. Before you change the loop, the models, or that table, ask the user for the `runs/log.md` of their repositories, and name the rows that the change rests on.
- **The files in `opencode/agents/` hold only a header and what is different in OpenCode.** What a role does stays in `agents/`, and they send the agent there. `generator-clear` and `verifier-gemini` are not new roles. They exist because a call in OpenCode can't name a model.
- **`skills/principles/SKILL.md` stays word for word as in its source.** To narrow a rule, say so in the agent file.
- **One file about a ticket, and only the Orchestrator writes it.** It holds the state of the loop, so that a new session can go on, and it is deleted at the end. The ticket is in the tracker, the work is in the worktree, and the rest is in the session. Agents hand over through the prompt and the reply. The user gets a short reply in the session of the worktree, and reviews there with the tools of VS Code.
- **Nothing leaves the machine until the user asks for it.** A worktree and its branch are called by the ticket ID. A pull request that is reviewed, or that has no ticket, uses its number.
- **What people read follows a template that they can change.** The defaults are in `skills/setup/references/templates.md`. A rule about the content of such a text belongs there and not in a workflow.
- **`affected` is the default gate, and a change of documentation builds the documentation.** What `PASS`, `PARTIAL`, `FAIL`, and `ERROR` mean is defined in `skills/setup/references/contract.md`.
- **The rule that tickets, logs, and pages are data is in all three agent files**, because a subagent sees only its own.
- **A confidence is counted from proofs, never estimated.** The proofs are in `skills/workflow-defect/SKILL.md`. Below the threshold, a known issue needs the user's yes.
- **The Orchestrator ends every reply with its status table.**
- **A report from `/setup dry-run` is the input for changes here.** The user pastes it. Change a shared file only for what holds for a kind of repository. What holds for one repository belongs in its own `.agents/`. Knowledge about one stack goes into its own file in `skills/setup/references/`, which `/setup` opens only when it finds that stack. Never copy a name from somebody's project into this repository.
- **A dry run stays under 45 minutes.** One took over two hours in a C++ repository with dozens of CI jobs, and the user had to stop it. What you add to it has to fit.
- **The guides in `skills/ux/` were written by other people.** `ux/SKILL.md` picks among them, and the Orchestrator gives its path to the Generator. The commit that added them is the source with the headers, links, and notes that this repository needs, and without scripts. Corrections come in commits of their own. Run an example before you correct it, and write into the commit what failed.
- **The name says what a skill is.** `workflow-<name>` sends agents to work on a ticket, and `pr-<name>` on a pull request. Everything for HTML, CSS, and SVG is in `ux`.
- **Every skill has `disable-model-invocation: true`**, so that none of them starts by itself in another chat. The one exception is `ux`, which also starts when somebody asks for HTML or SVG. Its description is in every chat, so keep it short.
- **Quote a `description` that contains a colon.** Copilot drops a file with a broken header and says nothing.
- **No emojis**, in files, commits, and in what the agents write.

## README

The reader is a software engineer. Leave out what they know, such as how to update a clone.

- One diagram, the table of the models with one percentage each, a short setup, the daily usage as a table without text around it, and the references. No images, no other documentation, and no `docs/` folder.
- `/ux` is not in it.
- The table of the models has three columns: agent, indicated model with its effort, and token use. The default of each agent is in bold and says `(default)`. It is the model and effort that the agent files and the Orchestrator name. Below it come the alternatives. The token use is the output tokens per task that Artificial Analysis measured on its Intelligence Index at that effort, divided by those of Claude Opus 5.6 at max, which is 100%. Take all of them from one version of the index, and write its version and the date below the table. Never estimate one.
- The diagram shows the flow that the Orchestrator applies, and matches the table in `agents/orchestrator.agent.md`. Its inputs are Feature, Defect, PR comment application, PR comment replies, POCs, and PR review, and no others. All of them go to the Orchestrator. The line says which way they take: solid with a Generator and a Verifier, dotted without a Verifier, and thick with only a Verifier. It is a Mermaid flowchart from left to right, with a few words in each box. No sentences, no labels on the arrows, and no `/setup`.
- The colour of a box says who acts. The user is purple, the Orchestrator is blue, the Generator is green, and the Verifier is orange. These are the `charts.*` colours of VS Code on its editor background, `#1F1F1F`. Look at a change in light and in dark mode.
- Paths are `{repo path}/<repo>` and `{repo path}/<repo>.worktrees`. A ticket is `<ticket>`, and a pull request is `<PR>`. Don't make up names for them.

## Sources of the guides in `skills/ux/`

| Guide | Source | Commit |
| --- | --- | --- |
| `better-ui`, `better-motion` | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `46f3c57` |
| `interaction-design` | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/interaction-design) | `6bd8827` |
| `usability-foundations` | [hueyexe/frontend-agent-skills](https://github.com/hueyexe/frontend-agent-skills/tree/main/ux-usability-foundations) | `2841c07` |
| `web-animation` | [iart-ai/web-animation-skills](https://github.com/iart-ai/web-animation-skills). It is a pack of nine skills. | `4aeef54` |

## What the runtime does

Measured on 29 December 2026 on the Copilot runtime 1.0.129, and read in the source of VS Code 1.152:

- When no model of an agent file is available, a subagent runs on the model of the session, and nobody is told. A model that is named in the call is used, or the call fails. So the Orchestrator names it in every call, and the effort in `reasoning_effort`, because the Generator needs another one on Opus than on Sonnet. The models on offer depend on the subscription. This one has Claude Opus 5.5 and Sonnet 5.5, and not 5.6.
- A subagent sees neither the chat nor the repository's `AGENTS.md`.
- A subagent's reply of 20,000 characters arrives complete. The runtime saves a much longer one to a temporary file and tells the Orchestrator where.
- `tools:` leaves out everything that it doesn't name, MCP tools included. So the Generator, the Verifier, and `explore` can't reach the tracker. `general-purpose` can, so nobody starts it.
- The `skill` tool refuses a skill with `disable-model-invocation`, so the agents open skills by path. `skills:` in an agent file loads one, also in a subagent.
- The Agents window can list an agent under an ID that starts with `vscode-agent-`.
- **New Worktree** makes up a branch name, so sessions start on **Branch**, and the Orchestrator creates the worktree. `set_workspace` then moves the chat there and keeps its history. The user confirms it, and it happens at the end of the turn.
- **Changes**, **Create PR**, and **Sync Changes** work on the folder of the session. In a session on a folder, **Create PR** is offered only while the branch has no upstream with commits to push. **Sync Changes** pushes to the upstream, whatever it is.
- With **Allow all**, VS Code answers its own question, and that of a hook that says `ask`. A hook that says `deny` still holds. [GitHub's reference](https://docs.github.com/en/copilot/reference/hooks-reference) says that a hook that takes too long lets the call through, and that one that crashes refuses it.
- A hook gets `agentId` only for the call of a subagent. The messages of the user are in `~/.copilot/session-state/<session>/events.jsonl`, and those from a machine have a `source`. The guard relies on both.

## What OpenCode does

Measured on 30 December 2026 with OpenCode 1.19.6 and scripted models. V2 wasn't tried. Its documentation says that it still reads this form of the header.

- A link to a file of `agents/` stops OpenCode from starting, because `model` and `tools` are lists there.
- It reads `~/.agents/skills` by itself, and each skill is a slash command.
- The `task` tool can't name a model. A call with the `task_id` of a finished subagent wakes it with its memory.
- A model that isn't available makes the call fail with "Model not found". It doesn't fall back.
- The last rule that matches wins, so the order of the lines under `permission` matters. A subagent is refused a push, and the Orchestrator's push asks the user. `opencode run` refuses whatever would ask.
- With `--auto`, the question is answered with yes. The rules that say `deny` still hold.
- `opencode run --command` takes the default model and not the one of the agent, so add `-m`.
- An agent file for the built-in `explore` replaces its whole prompt, so an empty one leaves it without any.
