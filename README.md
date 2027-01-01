# .agents

Four agents for [OpenCode 2](https://dev.opencode.ai/v2/docs/agents) that take a ticket to a reviewed draft PR, in any repository. You talk to the PO, the reviewer, and the researcher.

```mermaid
flowchart LR
  ticket([Ticket]) --> prompt[PO: prompt]
  prompt --> gather[Coder: gather]
  gather <--> research[Researcher]
  gather --> plan[Coder: plan with a goal]
  plan --> check[PO: plan against ticket]
  check --> code[Coder: code and affected tests]
  code --> review[Reviewer]
  review --> findings[Coder: findings]
  findings --> draft[PO: draft PR]
  draft --> gates[Quality gates]
  gates --> you([Your review])
```

| Agent | Started by | Does | Default model |
| --- | --- | --- | --- |
| `po` | You | Reads the ticket, writes the prompt, checks the plan, opens the draft PR, and keeps the table | Claude Opus 5.5, medium |
| `reviewer` | You, or the PO | Reviews a ticket's commit, your branch, or anybody's PR | GPT-6.2 Sol, medium |
| `researcher` | You, or the coder | Answers questions about the code or the outside world, each claim with its source | GPT-6.2 Sol, medium |
| `coder` | The PO, always with a prompt | Gathers, plans, implements red-green where it is relevant, and runs only the affected tests | Claude Opus 5.5, medium |

| Skill | Used by | For |
| --- | --- | --- |
| `how`, or `/how` | You, and all agents | How something in the code works, and where something should live |
| `why`, or `/why` | You, and all agents | Why it is that way, from commits, PRs, and tickets |
| `cpp` | Coder, reviewer, researcher | Writing and reviewing C++ |
| `setup` | PO | The `AGENTS.md` of a repository |

All of them, and every other OpenCode session, work by the principles in [`instructions.md`](instructions.md).

## Install

Clone this branch to `~/.agents`, and run this once:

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

Then ask the `researcher` one question that needs the web. The first search asks you for a provider. Pick **Choose another provider**, and then one that may see your queries, because **Allow** takes a random one. OpenCode keeps your choice. If nobody answers, as in a ticket that runs alone, the search is cancelled after a minute, and the researcher works without the web.

Change a subagent's model later in **Settings**, **Roles**, which the experiment **Model roles** turns on. Keep the reviewer on another vendor than the coder. The model of the PO is in `agents/po.md`. Don't add a `model:` line to the other files, because it would win over the setting without a word.

## Use

Start `opencode` in the main clone of a repository, and pick the agent with Shift+Tab.

| Agent | Type | You get |
| --- | --- | --- |
| `po` | `setup` | The `AGENTS.md` of the repository: its words, commands, and delivery rules. Once for each repository |
| `po` | `PROJ-123`, or what you want in your words | The table from start to end, and a draft PR with its gates running |
| `po` | `fix 2`, or any feedback | A new commit on the PR |
| `po` | `ready`, `done` | The draft taken away, the worktree removed |
| `reviewer` | `56`, or a link to a PR | Comments with file and line. You say which ones are posted |
| `reviewer` | `my branch`, or `PROJ-123` | The same table for your own work, before a PR |
| `researcher` | A question | The answer, or for a wide one a report in `~/research/`, from several researchers at once |
| any | `/how <question>`, `/why <question>` | An explanation with file and line, or the reasons with their commits |

- Use one session for each ticket. Each has its own worktree in `<repo>.worktrees/<ticket>`, so several can run at once.
- The PO asks nothing on the way. It pushes the ticket's branch, opens the draft, and starts the gates. Everything else that others see waits for your yes.
- The coder changes nothing before its plan has a goal and the PO has compared it with the ticket.
- There is one review and one round of findings. If the gates turn red, the coder gets one try.
- To change a template for one repository, put your version into its `.agents/templates/`.

## What it is based on

| Choice | Source |
| --- | --- |
| Gather, plan, and only then implement. Go back to the plan when the code proves it wrong | [Research-Plan-Implement and where it fails](https://agentpatterns.ai/workflows/research-plan-implement/) |
| A check that the agent can run, evidence instead of "done", and a fresh reviewer that skips style | [Claude Code best practices](https://code.claude.com/docs/en/best-practices) |
| `check` after each file: missing includes are 57% of the compile errors in C++ from models, and accesses out of bounds 60% of the runtime errors | [Unreliable in Practice?](https://arxiv.org/abs/2608.00661) |
| What a C++ review looks at first: includes, definitions in headers, copies, and missing moves | [AI-generated C++ in production](https://arxiv.org/abs/2608.06640) |
| The C++ rules | [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines) |

The principles, and the idea of `/how` and `/why`, are from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, under the [MIT license](LICENSE-pstack.txt).
