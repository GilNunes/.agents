# .agents

Global agents for the VS Code Agents window and OpenCode that take a ticket, a defect, or a pull request to a verified result in any repository. The pattern is [Orchestrator-subagent with a Generator-verifier loop](https://claude.com/resources/articles/multi-agent-coordination-patterns): the Orchestrator takes a request in and distributes it. Code goes to the Generator, with a Verifier from another vendor, and ends in a draft pull request with green checks before you review it. Everything else goes to the Researcher, who shows you the finished text or the plan. After your review, it is created remotely or locally. Nothing but that draft leaves your machine until you ask for it.

```mermaid
flowchart LR
  intake([Intake]) --> orc[Orchestrator]
  orc --> feature(Feature)
  orc --> ticket(Ticket creation)
  orc --> defect(Defect analysis)
  orc --> replies(Reply to PR comments)
  orc --> review(PR review)
  orc --> html(HTML/POC)
  feature --> gen[Generator]
  gen <--> ver[Verifier]
  ver --> draft([Draft PR])
  draft --> green([Green checks])
  green --> you1([Your review])
  green --> gen
  ticket --> res[Researcher]
  defect --> res
  replies --> res
  review --> res
  html --> res
  res --> paste([Planning ready])
  paste --> you2([Your review])
  you2 --> comment([Remote/local artifact creation])
  classDef user fill:#1F1F1F,stroke:#B180D7,stroke-width:2px,color:#B180D7
  classDef orchestrator fill:#1F1F1F,stroke:#59A4F9,stroke-width:2px,color:#59A4F9
  classDef generator fill:#1F1F1F,stroke:#89D185,stroke-width:2px,color:#89D185
  classDef verifier fill:#1F1F1F,stroke:#D18616,stroke-width:2px,color:#D18616
  classDef researcher fill:#1F1F1F,stroke:#CCA700,stroke-width:2px,color:#CCA700
  classDef type fill:#1F1F1F,stroke:#CCCCCC,stroke-width:1px,color:#CCCCCC
  class intake,you1,you2 user
  class orc,draft,green,paste,comment orchestrator
  class gen generator
  class ver verifier
  class res researcher
  class feature,ticket,defect,replies,review,html type
```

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
| **Researcher** | **GPT-6.2 Sol, medium (default)** | **4%** |
| | Gemini 4 Neon, medium | 19% |
| **`explore`**, only for `/how` and `/setup` | **Claude Sonnet 5.6, medium (default when available)** | **6%** |
| | **Claude Sonnet 5.5, medium (default until then)** | **8%** |
| Reference | Claude Opus 5.6, max | 100% |

The agents run on the default in bold. In VS Code they take the 5.6 models by themselves once your subscription has them. In OpenCode, change the `model:` lines from 5.5 to 5.6 when `opencode models` lists them. The others are for comparison, or step in when a default is refused.

The percentage says how many Copilot credits a task costs, compared with the reference. That takes about 1,160 credits, so 1% is about 12. It is the average cost per task on the [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/leaderboards/models) v5.1, with all tokens at the prices of [Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing), on 30 December 2026. A ticket adds up the runs of all its agents, and `.agents/runs/log.md` has what yours took.

## Setup

Link the files once, with the commands at the [end of this page](#links).

In OpenCode, start `opencode` in the repository, and pick **orchestrator** with Tab. It finds the skills by itself, and the commands below are the same. With another provider, change the `model:` lines. `opencode models` lists what you have. Don't start it with `--auto`, because that answers yes to every question. OpenCode 1 has no web search until you start it with `OPENCODE_ENABLE_EXA=1`, which sends the searches to Exa.

Per repository, in VS Code in a session on `{repo path}/<repo>` with **Branch** and the **orchestrator** agent, like every later session:

- `/setup` completes or creates `AGENTS.md`, and asks you about contradictions. In `{repo path}/<repo>/.agents/` it writes `commands.json` with every command, `worktree.sh`, and `templates/`. You choose which commands are the local CI, which the Verifier runs for every change. Then you correct what is wrong.
- `/setup dry-run` leaves the repository as it is, and ends with a report without project names for improving this baseline.
- Each ticket or PR gets its own worktree in `{repo path}/<repo>.worktrees/`, and the session moves there.

### Daily usage

| Activity | Type | Agent responsible | What you get |
| --- | --- | --- | --- |
| Develop a feature from a ticket | `/workflow-feature <ticket>` | Generator, Verifier | A draft PR with green checks, the small findings, and a table of the timings |
| Take the draft away after your review | `mark it ready` | Orchestrator | A PR that others can review |
| Fix one of the small findings | `fix 2` | Generator, Verifier | A new commit, and green checks again |
| Ask for a change | feedback on a line in **Changes**, or a message | Generator, Verifier | A new commit, and green checks again |
| Write a ticket | `/workflow-ticket <what it is about>` | Researcher | The ticket ready to paste, and then in the tracker |
| Find the root cause of a defect | `/workflow-defect <ticket>` | Researcher | The defect comment ready to paste, with its confidence in percent |
| Find it and fix it | `/workflow-defect <ticket> fix` | Researcher, then Generator and Verifier | The same, and a draft PR as for a feature |
| Fix a defect whose cause isn't proven | `fix anyway` | Generator, Verifier | A draft PR as for a feature |
| Answer the comments on your PR | `/pr-reply <PR>` | Researcher, and after your review Generator and Verifier for the changes | A table with the line and the answer for each comment, and then the changes and the answers on the PR |
| Review a PR against its ticket and its checks | `/pr-review <PR>` | Researcher | A table with the line and the text of each comment |
| Research options, or a POC without code | `/workflow-research <ticket or question>` | Researcher | A recommendation ready to paste, with its sources |
| Make a simple HTML presentation | `/ux <what it shows>` | Researcher | The plan of the page, and then its path |
| Create what was shown | `a`, `all`, or `1 and 3` | Orchestrator | The link or the path |
| Run a command that isn't in the local CI, such as ASAN | code with `with test-asan` | Generator | Its row in the table of commands |
| Run every command that can run here | code with `full` | Generator | The same, for all of `commands.json` |
| Leave out the Verifier | code with `no verify` | Generator | `not verified`, and the question whether to open the draft PR |
| Go on after a lost or closed chat | the same command again | Orchestrator | The state from `.agents/runs/<ticket>.md` |
| See what the loop costs and finds | open `.agents/runs/log.md` | You | One row for each finished ticket |
| Ask how code works | `/how <question>` | Orchestrator, `explore` | An explanation |
| Ask why it is that way | `/why <question>` | Orchestrator | The reasons, from the Git history, PRs, and tickets |
| Research a question without the agents | `/deep-research <question>` | The agent of the chat | An answer with its sources |
| Check what it understood | `/in-your-own-words` | Orchestrator | Your goal in its words |
| Write or review documentation | `/technical-writing <file>` | Orchestrator | Diátaxis, Google style, Simplified Technical English |

## References

- **Patterns:** [Multi-agent coordination patterns](https://claude.com/resources/articles/multi-agent-coordination-patterns), [Building multi-agent systems: when and how to use them](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
- **Principles, autonomy, `/how`, `/why`, `/in-your-own-words`, `/technical-writing`:** [poteto-mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, [MIT license](LICENSE-pstack.txt)
- **`/test-driven-development`, and the judging of comments in `/pr-reply`:** [superpowers](https://github.com/obra/superpowers) by Jesse Vincent, [MIT license](LICENSE-superpowers.txt)
- **VS Code:** [Agents window](https://code.visualstudio.com/docs/agents/run/agents-window), [custom agents](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference), [subagents](https://code.visualstudio.com/docs/agents/run/subagents), [skills](https://code.visualstudio.com/docs/agent-customization/agent-skills), [worktrees](https://code.visualstudio.com/docs/agents/run/worktrees), [approvals](https://code.visualstudio.com/docs/agents/run/approvals), [MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- **CI:** Zuul's [project](https://zuul-ci.org/docs/zuul/latest/config/project.html), [job](https://zuul-ci.org/docs/zuul/latest/config/job.html), and [gating](https://zuul-ci.org/docs/zuul/latest/gating.html) documentation
- **Verification by another model:** [Three Agents Are Not Three Verifiers](https://neurips.cc/virtual/2026/171491), [When Does a Second Model Help?](https://arxiv.org/pdf/2610.01471), [What Do Explanations and Fixes Add to LLM Code Review?](https://arxiv.org/pdf/2611.39209), [Is Agentic Code Review Helpful?](https://arxiv.org/abs/2607.03316)
- **Root cause and context files:** [LLM reasoning failures in cloud root cause analysis](https://uwaterloo.ca/waterloo-intelligent-systems-engineering-lab/projects/llm-reasoning-failures-cloud-root-cause-analysis), [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)
- **Jira and skills:** [Atlassian's MCP server](https://github.com/atlassian/atlassian-mcp-server), [Agent Skills](https://agentskills.io)

## Links

For VS Code:

```bash
mkdir -p ~/.copilot/agents
ln -sf ~/.agents/agents/*.agent.md ~/.copilot/agents/
ln -sf ~/.agents/instructions.md ~/.copilot/copilot-instructions.md
```

For OpenCode, with GitHub Copilot as the provider:

```bash
mkdir -p ~/.config/opencode/agents
ln -sf ~/.agents/opencode/agents/*.md ~/.config/opencode/agents/
ln -sf ~/.agents/instructions.md ~/.config/opencode/AGENTS.md
```
