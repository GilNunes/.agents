# .agents

Give it a ticket, get a reviewed draft PR. Four agents for [OpenCode 2](https://dev.opencode.ai/v2/docs/agents) and [VS Code](https://code.visualstudio.com/docs/agents/run/subagents), in any repository.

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

## Install

Clone this branch to `~/.agents`, and run the block for what you use.

**OpenCode**

```bash
# remove the broken links that another branch left behind
find ~/.config/opencode -maxdepth 2 -xtype l -lname '*/.agents/*' -delete

mkdir -p ~/.config/opencode/agents ~/.config/opencode/commands
ln -sf ~/.agents/agents/*.md ~/.config/opencode/agents/
ln -sf ~/.agents/commands/*.md ~/.config/opencode/commands/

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

Then ask the researcher something that needs the web, and pick **Choose another provider** when it asks. **Allow** sends your searches to a random one.

**VS Code**

```bash
# remove the broken links that another branch left behind
find ~/.copilot -maxdepth 2 -xtype l -lname '*/.agents/*' -delete

mkdir -p ~/.copilot/agents
ln -sf ~/.agents/vscode/*.agent.md ~/.copilot/agents/
[ -e ~/.copilot/copilot-instructions.md ] || ln -s ~/.agents/instructions.md ~/.copilot/copilot-instructions.md
```

VS Code has no permission rules for an agent. What the agents may send is only written in their instructions, so keep its question before a command, or trust them.

To change a model in OpenCode, use **Settings**, **Roles** for the coder, reviewer, and researcher, and `agents/po.md` for the PO. In VS Code, it is in `vscode/`. Keep the coder and the reviewer on different vendors.

## Credits

[`instructions.md`](instructions.md) has the principles that every session follows. They and the idea of `/how` and `/why` are from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan ([MIT](LICENSE-pstack.txt)).
