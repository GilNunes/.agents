# .agents

Give it a ticket, get a reviewed draft PR. Four agents for OpenCode 2 and VS Code, in any repository.

```mermaid
flowchart LR
  ticket([Ticket]) --> prompt["<b>PO</b><br>prompt"]
  prompt --> plan["<b>Coder</b><br>plan"]
  research["<b>Researcher</b><br>answers"] <--> plan
  plan --> code["<b>Coder</b><br>code, tests"]
  code --> review["<b>Reviewer</b><br>review"]
  review --> fix["<b>Coder</b><br>findings"]
  fix --> draft["<b>PO</b><br>draft PR"]
  draft --> you([Your review])

  classDef user fill:#8250DF,stroke:#8250DF,color:#FFFFFF
  classDef po fill:#0969DA,stroke:#0969DA,color:#FFFFFF
  classDef coder fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
  classDef reviewer fill:#BC4C00,stroke:#BC4C00,color:#FFFFFF
  classDef researcher fill:#BF3989,stroke:#BF3989,color:#FFFFFF
  class ticket,you user
  class prompt,draft po
  class plan,code,fix coder
  class review reviewer
  class research researcher
```

| Agent | You can start it | What it does | Model |
| --- | --- | --- | --- |
| **PO** | Yes | Writes the prompt, checks the plan, opens the draft PR, and shows a status table all the way | Claude Opus 5.5 |
| **Coder** | No, the PO does | Plans with one goal, codes, and runs only the affected tests | Claude Opus 5.5 |
| **Reviewer** | Yes | Reviews the coder's work, your branch, or anybody's PR | GPT-6.2 Sol |
| **Researcher** | Yes | Answers questions with sources, for you or the coder | GPT-6.2 Sol |

## Use

Open your repository, and pick the agent: with Shift+Tab in OpenCode, or in the agent menu of a Copilot session in VS Code.

| Agent | Type | You get |
| --- | --- | --- |
| **PO** | `setup` | The repository made ready. Once for each |
| | `PROJ-123`, or your own words | A draft PR with its quality gates running |
| | `fix 2`, or any feedback | A new commit on the PR |
| | `ready`, then `done` | The draft taken away, then the worktree removed |
| **Reviewer** | `56`, `PROJ-123`, or `my branch` | Findings with file and line. You choose what is posted |
| **Researcher** | Any question | An answer, or a report in `~/research/` |
| Any | `/how <question>` | How the code works |
| | `/why <question>` | Why it is that way, from commits, PRs, and tickets |

The PO doesn't stop to ask on the way. Comments on tickets and PRs wait for your yes. Use one session for each ticket, as many at once as you like.

## Good to know

- **First web search in OpenCode:** pick **Choose another provider**. **Allow** sends your searches to a random one.
- **Models:** in OpenCode, change them in **Settings**, **Roles**, and the PO's in `agents/po.md`. In VS Code, they are in `vscode/`. Keep the coder and the reviewer on different vendors.
- **VS Code has no permission rules for an agent.** Keep its question before a command, or trust the instructions.

## Setup

Clone this branch to `~/.agents`, and paste the block for what you use. Running it again is fine.

**OpenCode**

```bash
mkdir -p ~/.config/opencode/agents ~/.config/opencode/commands
find ~/.config/opencode -maxdepth 2 -xtype l -lname '*/.agents/*' -delete
ln -sf ~/.agents/agents/*.md ~/.config/opencode/agents/
ln -sf ~/.agents/commands/*.md ~/.config/opencode/commands/
[ -e ~/.config/opencode/AGENTS.md ] || ln -s ~/.agents/instructions.md ~/.config/opencode/AGENTS.md
opencode api PATCH /api/experimental/config --data '{"agents": {
  "coder":      {"model": "github-copilot/claude-opus-5.5#medium"},
  "reviewer":   {"model": "github-copilot/gpt-6.2-sol#medium"},
  "researcher": {"model": "github-copilot/gpt-6.2-sol#medium"},
  "explore":    {"model": "github-copilot/claude-sonnet-5.5#medium"}
}}'
```

**VS Code**

```bash
mkdir -p ~/.copilot/agents
find ~/.copilot -maxdepth 2 -xtype l -lname '*/.agents/*' -delete
ln -sf ~/.agents/vscode/*.agent.md ~/.copilot/agents/
[ -e ~/.copilot/copilot-instructions.md ] || ln -s ~/.agents/instructions.md ~/.copilot/copilot-instructions.md
```
