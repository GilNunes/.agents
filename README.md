# .agents

Global agents for the VS Code Agents window and OpenCode that take a ticket, a defect, or a pull request to a verified result in any repository. The pattern is [Orchestrator-subagent with a Generator-verifier loop](https://claude.com/resources/articles/multi-agent-coordination-patterns): the Orchestrator distributes the work, Claude does it and checks it, GPT-6.2 Sol looks for critical and high problems in code changes, and nothing leaves your machine until you ask for it.

```mermaid
flowchart LR
  feature([Feature]) --> orc[Orchestrator]
  defect([Defect]) --> orc
  fixes([PR comment application]) --> orc
  replies([PR comment replies]) -.-> orc
  poc([POCs]) -.-> orc
  review([PR review]) ==> orc
  orc --> gen[Generator]
  orc -.-> gen
  orc ==> ver[Verifier]
  gen <--> ver
  gen -.-> you([Your review])
  ver --> you
  you --> pr([PR or comment])
  classDef user fill:#1F1F1F,stroke:#B180D7,stroke-width:2px,color:#B180D7
  classDef orchestrator fill:#1F1F1F,stroke:#59A4F9,stroke-width:2px,color:#59A4F9
  classDef generator fill:#1F1F1F,stroke:#89D185,stroke-width:2px,color:#89D185
  classDef verifier fill:#1F1F1F,stroke:#D18616,stroke-width:2px,color:#D18616
  class feature,defect,fixes,replies,poc,review,you user
  class orc,pr orchestrator
  class gen generator
  class ver verifier
```

Solid: the Generator and the Verifier, in up to three attempts. Dotted: no Verifier. Thick: only the Verifier.

| Agent | Indicated model | Credit use |
| --- | --- | --- |
| **Orchestrator** | **Claude Opus 5.6, medium (default when available)** | **14%** |
| | **Claude Opus 5.5, medium (default until then)** | **25%** |
| | Claude Opus 5.6, low | 12% |
| | Claude Opus 5.5, low | 10% |
| **Generator** | **Claude Opus 5.6, medium (default when available)** | **14%** |
| | **Claude Opus 5.5, medium (default until then)** | **25%** |
| | Claude Sonnet 5.6, medium | 6% |
| | Claude Sonnet 5.5, high | 17% |
| **Verifier** | **GPT-6.2 Sol, medium (default)** | **4%** |
| | Gemini 4 Neon, medium | 19% |
| **`explore`** | **Claude Sonnet 5.6, medium (default when available)** | **6%** |
| | **Claude Sonnet 5.5, medium (default until then)** | **8%** |
| Reference | Claude Opus 5.6, max | 100% |

The agents run on the default in bold. In VS Code they take the 5.6 models by themselves once your subscription has them. In OpenCode, change the `model:` lines from 5.5 to 5.6 when `opencode models` lists them. The others are for comparison, or step in when a default is refused.

The percentage says how many Copilot credits a task costs, compared with the reference. That takes about 1,160 credits, so 1% is about 12. It is the average cost per task on the [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/leaderboards/models) v5.1, with all tokens at the prices of [Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing), on 30 December 2026. A ticket adds up the runs of all its agents, and `.agents/runs/log.md` has what yours took.

## Setup

For VS Code:

```bash
mkdir -p ~/.copilot/agents
ln -sf ~/.agents/agents/*.agent.md ~/.copilot/agents/
```

For OpenCode, with GitHub Copilot as the provider:

```bash
mkdir -p ~/.config/opencode/agents
ln -sf ~/.agents/opencode/agents/*.md ~/.config/opencode/agents/
```

Start `opencode` in the repository, and pick **orchestrator** with Tab. It finds the skills by itself, and the commands below are the same. With another provider, change the `model:` lines. `opencode models` lists what you have. Don't start it with `--auto`, because that answers yes to every push.

Per repository, in VS Code in a session on `{repo path}/<repo>` with **Branch** and the **orchestrator** agent, like every later session:

- `/setup` writes `{repo path}/<repo>/.agents/`, with `repo.md` as the entry point. Then you correct what is wrong.
- `/setup dry-run` leaves the repository as it is, and ends with a report without project names for improving this baseline.
- Each ticket or PR gets its own worktree in `{repo path}/<repo>.worktrees/`, and the session moves there.

### Daily usage

| Activity | Type | Agent responsible | Uses |
| --- | --- | --- | --- |
| Develop a feature from a ticket | `/workflow-feature <ticket>` | Generator, Verifier | Jira ticket, worktree, gate for the affected tests, commit template |
| Find the root cause of a defect and triage it | `/workflow-defect <ticket>` | Generator, Verifier | Jira ticket, DLT log pattern, `known-issues.md`, Git history |
| Triage a defect and fix it | `/workflow-defect <ticket> fix` | Generator, Verifier | The same, plus the reproduction as a test, gate for the affected tests, commit template |
| Research options for a ticket or a POC, without code | `/workflow-research <ticket or question>` | Generator | Web, code, ticket, a source for each claim |
| Answer the comments on your PR | `/pr-reply <PR>` | Generator, and the Verifier if code changed | Open threads, original ticket, worktree, gate for the affected tests, reply template |
| Review a PR at gate and intent level | `/pr-review <PR>` | One Verifier per level | Gate: CI checks, and the local gate only if they aren't green. Intent: original ticket |
| Add or leave out the check by a second model | any of these with `verify` or `no verify` | Verifier | Ticket and acceptance criteria |
| Run every gate, not only the affected tests | any of these with `full` | Generator | All CI jobs that can run here, such as Zuul `check` and `gate` |
| Ask for a change | feedback on a line in **Changes**, or a message | Generator, Verifier | Your words, the same worktree |
| Fix something the Verifier only noted | `fix note 2` | Generator | The note, the same worktree |
| Push, open a draft PR, and wait for CI | `ship` | Orchestrator | PR template, Zuul |
| Create the PR | `create the PR` | Orchestrator | PR template, `git push`, code host |
| Comment on the ticket or answer on the PR | `comment on the ticket`, `reply to 1 and 3` | Orchestrator | Defect comment and reply templates, Jira, code host |
| Fix a defect whose cause isn't proven | `fix anyway` | Generator, Verifier | The diagnosis, the same worktree |
| Go on after a lost or closed chat | the same command again | Orchestrator | `.agents/runs/<ticket>.md`, worktree |
| See what the loop costs and finds | open `.agents/runs/log.md` | You | One row for each finished ticket |
| Confirm a known issue with low confidence | `add it` | Orchestrator | `known-issues.md`, confidence and threshold in percent |
| Ask how code works | `/how <question>` | Orchestrator, `explore` | Code |
| Ask why it is that way | `/why <question>` | Orchestrator | Git history, PRs, tickets |
| Research a question without the loop | `/deep-research <question>` | The agent of the chat | Web, code |
| Check what it understood | `/in-your-own-words` | Orchestrator | This chat |
| Write or review documentation | `/technical-writing <file>` | Orchestrator | Diátaxis, Google style, Simplified Technical English |

## References

- **Patterns:** [Multi-agent coordination patterns](https://claude.com/resources/articles/multi-agent-coordination-patterns), [Building multi-agent systems: when and how to use them](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
- **Principles, autonomy, `/how`, `/why`, `/in-your-own-words`, `/technical-writing`:** [poteto-mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, [MIT license](LICENSE-pstack.txt)
- **VS Code:** [Agents window](https://code.visualstudio.com/docs/agents/run/agents-window), [custom agents](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference), [subagents](https://code.visualstudio.com/docs/agents/run/subagents), [skills](https://code.visualstudio.com/docs/agent-customization/agent-skills), [worktrees](https://code.visualstudio.com/docs/agents/run/worktrees), [approvals](https://code.visualstudio.com/docs/agents/run/approvals), [MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- **Gates:** Zuul's [project](https://zuul-ci.org/docs/zuul/latest/config/project.html), [job](https://zuul-ci.org/docs/zuul/latest/config/job.html), and [gating](https://zuul-ci.org/docs/zuul/latest/gating.html) documentation
- **Verification by another model:** [Three Agents Are Not Three Verifiers](https://neurips.cc/virtual/2026/171491), [When Does a Second Model Help?](https://arxiv.org/pdf/2610.01471), [What Do Explanations and Fixes Add to LLM Code Review?](https://arxiv.org/pdf/2611.39209), [Is Agentic Code Review Helpful?](https://arxiv.org/abs/2607.03316)
- **Root cause and context files:** [LLM reasoning failures in cloud root cause analysis](https://uwaterloo.ca/waterloo-intelligent-systems-engineering-lab/projects/llm-reasoning-failures-cloud-root-cause-analysis), [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)
- **Jira and skills:** [Atlassian's MCP server](https://github.com/atlassian/atlassian-mcp-server), [Agent Skills](https://agentskills.io)
