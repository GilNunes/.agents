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

| Agent | You can start it | What it does |
| --- | --- | --- |
| **PO** | Yes | Writes the prompt, checks the plan, opens the draft PR, and shows a status table all the way |
| **Coder** | No, the PO does | Plans with one goal, codes, and runs only the affected tests |
| **Reviewer** | Yes | Reviews the coder's work, your branch, or anybody's PR |
| **Researcher** | Yes | Answers questions with sources, for you or the coder |

## Models

| Role | Model | Effort | Quality | Cost |
| --- | --- | --- | --- | --- |
| **PO** | GPT-6.2 Sol | medium | 108% | 17% |
| **Coder**, clear ticket | Claude Sonnet 5.5 | high | 94% | 50% |
| **Coder**, hard ticket | Claude Opus 5.5 | medium | 100% | 100% |
| **Reviewer** | GPT-6.2 Sol | high | 116% | 56% |
| **Researcher** | GPT-6.2 Sol | medium | not compared | not compared |

Claude Opus 5.5 in the same role is 100%. The numbers come from public benchmarks, a different one for each role, so they don't add up to the cost of a ticket. The PO's is a general score, and the reviewer's was measured at medium effort.

The PO picks the coder. On hard tasks Sonnet drops to 75%, and a second try on Opus then costs more than starting there.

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

Installs for VS Code, and for OpenCode if you have it. Run it again after a pull that adds files.

```bash
git clone -b new https://github.com/GilNunes/.agents ~/.agents
~/.agents/install.sh
```
