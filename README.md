# .agents

Four agents for [OpenCode 2](https://dev.opencode.ai/v2/docs/agents) that take a ticket to a reviewed draft PR, in any repository. You talk to two of them.

```mermaid
flowchart LR
  ticket([Ticket]) --> prompt[PO: prompt]
  prompt --> code[Coder: code and affected tests]
  code <--> research[Researcher]
  code --> review[Reviewer]
  review --> findings[Coder: findings]
  findings --> draft[PO: draft PR]
  draft --> gates[Quality gates]
  gates --> you([Your review])
```

| Agent | Started by | Does | Default model |
| --- | --- | --- | --- |
| `po` | You | Reads the ticket, writes the prompt, opens the draft PR, and keeps the table | Claude Opus 5.5, medium |
| `reviewer` | You, or the PO | Reviews a ticket's commit, your branch, or anybody's PR | GPT-6.2 Sol, medium |
| `coder` | The PO | Writes the code, red-green where it is relevant, and runs only the affected tests | Claude Opus 5.5, medium |
| `researcher` | The coder | Answers one technical question, with its sources | GPT-6.2 Sol, medium |

All of them, and every other OpenCode session, work by the principles in [`instructions.md`](instructions.md).

## Install

Clone this branch to `~/.agents`, and run this once:

```bash
# remove the broken links that another branch left behind
find ~/.config/opencode -maxdepth 2 -xtype l -lname '*/.agents/*' -delete

mkdir -p ~/.config/opencode/agents
ln -sf ~/.agents/agents/*.md ~/.config/opencode/agents/

# the principles, for every agent in every session, unless you have a global AGENTS.md
[ -e ~/.config/opencode/AGENTS.md ] || ln -s ~/.agents/instructions.md ~/.config/opencode/AGENTS.md

# the models of the subagents
opencode api PATCH /api/experimental/config --data '{"agents": {
  "coder":      {"model": "github-copilot/claude-opus-5.5#medium"},
  "reviewer":   {"model": "github-copilot/gpt-6.2-sol#medium"},
  "researcher": {"model": "github-copilot/gpt-6.2-sol#medium"},
  "explore":    {"model": "github-copilot/claude-sonnet-5.5#medium"}
}}'
```

Change a subagent's model later in **Settings**, **Roles**, which the experiment **Model roles** turns on. Keep the reviewer on another vendor than the coder. The model of the PO is in `agents/po.md`. Don't add a `model:` line to the other files, because it would win over the setting without a word.

## Use

Start `opencode` in the main clone of a repository, and pick the agent with Tab.

| Agent | Type | You get |
| --- | --- | --- |
| `po` | `setup` | The `AGENTS.md` of the repository: its words, commands, and delivery rules. Once for each repository |
| `po` | `PROJ-123`, or what you want in your words | The table from start to end, and a draft PR with its gates running |
| `po` | `fix 2`, or any feedback | A new commit on the PR |
| `po` | `ready`, `done` | The draft taken away, the worktree removed |
| `reviewer` | `56`, or a link to a PR | Comments with file and line. You say which ones are posted |
| `reviewer` | `my branch`, or `PROJ-123` | The same table for your own work, before a PR |

- Use one session for each ticket. Each has its own worktree in `<repo>.worktrees/<ticket>`, so several can run at once.
- The PO asks nothing on the way. It pushes the ticket's branch, opens the draft, and starts the gates. Everything else that others see waits for your yes.
- There is one review and one round of findings. If the gates turn red, the coder gets one try.
- To change a template for one repository, put your version into its `.agents/templates/`.

## Credits

The principles are from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the [MIT license](LICENSE-pstack.txt).
