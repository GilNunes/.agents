# .agents

Three agents that take a ticket to a verified change, in any repository, from the VS Code Agents window. One model does the work. A model from another vendor has to accept it. Nothing leaves your machine until you accept it too.

![1. You type a command. 2. The Orchestrator reads the ticket and writes criteria that can fail. 3. The Generator does the work. 4. The Verifier runs the gate and compares the result with the ticket. REJECT goes back to step 3, three attempts at most. 5. After ACCEPT the Orchestrator shows every word that would be sent. 6. You accept it or ask for a change. 7. The Orchestrator pushes, opens the pull request, and replies.](docs/images/loop.svg)

This is **Orchestrator-subagent** with a **Generator-verifier** loop inside it. Both are coordination patterns from Anthropic, and [the design record](docs/design.md) says why these two.

| Agent | What it does | Model |
| --- | --- | --- |
| 🔵&nbsp;**Orchestrator** | Leads the ticket: the intake, the criteria, the worktree, and everything that is sent | Claude Opus |
| 🟢&nbsp;**Generator** | Does the work: the code with its tests, the cause of a defect, or drafts of replies | Claude Opus, or Sonnet for mechanical work |
| 🟠&nbsp;**Verifier** | Judges it at two levels. **Gate:** does it pass what a contribution must pass? **Intent:** does it do what the ticket asked, and nothing else? | GPT-6.2 Sol, or Gemini 4 Neon |

A pull request review skips step 3, because the author of the pull request did the work.

## Setup

This repository is generic. `/setup` adds what is specific to one of yours, in its main clone, and the work happens in worktrees beside it.

![1. You type /setup in the main clone. 2. The Orchestrator finds every gate. 3. The Generator writes the facts and scripts of this repository. 4. The Verifier proves them. 5. The Orchestrator shows the gates. 6. You correct them. The result is /home/mainrepo/.agents and /home/mainrepo.worktrees. With dry-run, the repository stays as it is and you get a report.](docs/images/setup.svg)

**Once for each machine**, where the agents run:

- Clone this repository and link its agents. The skills need no link.

  ```bash
  git clone https://github.com/GilNunes/.agents ~/.agents
  mkdir -p ~/.copilot/agents
  ln -sf ~/.agents/agents/*.agent.md ~/.copilot/agents/
  ```

- Connect your tracker in VS Code with **MCP: Add Server**, and sign in to your code host, for example with `gh auth login`.
- Add this to your user settings in VS Code. It makes VS Code ask as well before something is sent.

  ```json
  "chat.tools.terminal.autoApprove": {
    "/^git\\b.*\\bpush\\b/": false,
    "/^(gh|glab)\\b.*\\b(api|close|comment|create|edit|merge|note|review)\\b/": false
  },
  "chat.permissions.assisted.instructions":
    "Ask me before every push, pull request, comment, reply, and ticket change."
  ```

**Once for each repository:**

- Open the main clone, such as `/home/mainrepo`, in the Agents window. Choose **Branch** and the **orchestrator** agent.
- To try it first, type `/setup dry-run`. It leaves the repository as it is, and ends with a report on where this baseline doesn't fit. The report leaves out the names of your project, so that you can paste it into a chat to improve the baseline. Read it before you do.
- Type `/setup`.
- Check the gates that it shows you. Is `dev` what a contributor has to pass there?

### Daily usage

Start one session for each ticket, in the main clone, with **Branch** and the **orchestrator** agent. The Orchestrator creates the worktree and calls it by the ticket ID, while **New Worktree** would make up a name. Any permission level works except **Allow all**, which stops VS Code from asking.

| To | Type |
| --- | --- |
| Develop a ticket | `/feature projdev-123` |
| Find the cause of a defect, and triage it against the known issues | `/defect projdev-124` |
| Do that, and fix it | `/defect projdev-124 fix` |
| Answer the comments on your pull request | `/pr-comments 56` |
| Review a pull request, at the gate level and the intent level | `/pr-review 56` |
| Run every gate, and not only the `dev` ones | the same command with `full` at the end |
| Send what it shows you | `send it`, or `send 1 and 3` |
| Check that it understood you | `/in-your-own-words` |
| Learn how code works, or why it is that way | `/how` or `/why`, and your question |
| Write or review docs | `/technical-writing`, and the file |
| Use the principles in any other chat | `/principles` |

Every reply ends with a table like this one, so that you can see at a glance which session needs you. The mark on the current state says whose turn it is: 🔵 Orchestrator, 🟢 Generator, 🟠 Verifier, ✋ you, ✅ finished.

| projdev-123 | `/feature`, gate `dev` |
| --- | --- |
| State | intake → generating ⇄ verifying → ✋ **ready** → sent |
| Now | The outbox has 2 items: a push and a pull request |
| Last result | ACCEPT by GPT-6.2 Sol on attempt 2 of 3, gate passed |
| Needs you | Yes. Type `send it`, or say what to change |

To update, run `git -C ~/.agents pull`.

## References

- **This setup:** [design record](docs/design.md), [Orchestrator](agents/orchestrator.agent.md), [Generator](agents/generator.agent.md), [Verifier](agents/verifier.agent.md), [what /setup writes](skills/setup/references/contract.md), [how it finds gates](skills/setup/references/gates.md), [the report of a dry run](skills/setup/references/report.md)
- **Patterns:** [Multi-agent coordination patterns](https://claude.com/resources/articles/multi-agent-coordination-patterns), [Building multi-agent systems: when and how to use them](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
- **Principles, autonomy, and the skills `how`, `why`, `in-your-own-words`, and `technical-writing`:** [poteto-mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, [MIT license](LICENSE-pstack.txt)
- **VS Code:** [Agents window](https://code.visualstudio.com/docs/agents/run/agents-window), [custom agents](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference), [subagents](https://code.visualstudio.com/docs/agents/run/subagents), [skills](https://code.visualstudio.com/docs/agent-customization/agent-skills), [worktrees](https://code.visualstudio.com/docs/agents/run/worktrees), [approvals](https://code.visualstudio.com/docs/agents/run/approvals), [automations](https://code.visualstudio.com/docs/agents/run/automations), [MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- **Gates:** Zuul's [project](https://zuul-ci.org/docs/zuul/latest/config/project.html), [job](https://zuul-ci.org/docs/zuul/latest/config/job.html), and [gating](https://zuul-ci.org/docs/zuul/latest/gating.html) documentation
- **Tickets:** [Atlassian's MCP server](https://github.com/atlassian/atlassian-mcp-server) for Jira Cloud
- **Standards:** [Agent Skills](https://agentskills.io)
- **Research:** listed with its results in the [design record](docs/design.md#evidence)
